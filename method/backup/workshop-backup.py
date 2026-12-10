#!/usr/bin/env python3
"""workshop-backup.py — keep the recovery backup of a root up to date.

Reference implementation of `backup/CONTRACT.md`.

    py -3 <meta>/method/backup/workshop-backup.py update [--dry-run]

`update` is run from the meta level's copy of the method, at the close of a session of any workshop:
it resolves the root from its own location, reads the destination the instance declares in
`backup.toml`, and refreshes the folder there — the manifest, the files no repository holds, the
bundles of the commits no remote has, and the entry point a restoration starts from.

⚠ It writes in the destination and nowhere else. The root is read, never touched; copying the
destination off this machine is the developer's own tool, and nothing here reaches for it.
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

# Same floor as the lint and the installer, for the same reason: the configuration is TOML.
if sys.version_info < (3, 11):
    sys.exit(
        "This script needs Python 3.11 or later (found %d.%d). On Windows invoke `py -3`."
        % sys.version_info[:2]
    )

import tomllib  # noqa: E402  — after the version guard, which exists to make this import safe

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, OSError):
            pass


FORMAT = 1
CONFIG_NAME = "backup.toml"
ENTRY_POINT = "restore.md"
MANIFEST = "manifest.json"
FILES = "files"
BUNDLES = "bundles"

# What regenerates, wherever it sits. A folder of one of these names is skipped whole. `.git` is
# here too: the repositories travel by their remotes and their bundles, never as a copy.
DEFAULT_EXCLUDED = [".git", "bin", "obj", "node_modules", ".vs", "artifacts", "__pycache__"]


# ============================================================================================
# Report
# ============================================================================================


class Report:
    """One line per artefact. A refusal is a normal outcome — every one in the contract exists
    because the alternative is a backup silently different from the root it claims to hold."""

    def __init__(self, dry_run: bool) -> None:
        self.dry_run = dry_run
        self.warnings = 0

    def did(self, message: str) -> None:
        print("[%s] %s" % ("would" if self.dry_run else " ok  ", message))

    def note(self, message: str) -> None:
        print("[note ] %s" % message)

    def warn(self, message: str) -> None:
        self.warnings += 1
        print("[warn ] %s" % message)

    def refuse(self, message: str) -> None:
        sys.exit("[stop ] %s" % message)


def size(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return ("%d %s" % (n, unit)) if unit == "B" else ("%.1f %s" % (n, unit))
        n /= 1024
    return "%d B" % n


# ============================================================================================
# Resolving the root — from this script's own location, as the installer does
# ============================================================================================


def is_meta(path: Path) -> bool:
    """The meta level holds `method/organization.md` and `instance/`. That pair is the whole
    test, and nothing here depends on what the folder is called."""
    return path.is_dir() and (path / "method" / "organization.md").is_file() and (path / "instance").is_dir()


def resolve(report: Report):
    """`<meta>/method/backup/workshop-backup.py`: the meta level is two folders up, and the root is
    its parent. Run from anywhere else — a working copy of the method, or the copy this script
    leaves in a backup folder — it refuses: the root it would back up is not the one that reads it."""
    meta = Path(__file__).resolve().parent.parent.parent
    if not is_meta(meta):
        report.refuse(
            "%s is not a meta level (method/organization.md plus instance/).\n"
            "        Run the copy of this script that lives in the meta level's method/backup/: the root it\n"
            "        backs up is the one that copy is read from." % meta
        )
    templates = meta / "method" / "templates" / "workshop"
    framings = [c.name for c in sorted(templates.iterdir()) if c.is_dir()] if templates.is_dir() else []
    if len(framings) != 1:
        report.refuse("expected exactly one folder under %s to name the framing folder, found %d." % (templates, len(framings)))
    return meta, meta.parent, framings[0]


def read_config(meta: Path, root: Path, report: Report) -> dict:
    path = meta / "instance" / CONFIG_NAME
    if not path.is_file():
        report.refuse(
            "no instance/%s — this machine declares no recovery backup.\n"
            "        Write one line, destination = \"<a folder of yours>\", and declare the file in the\n"
            "        instance's index. See method/backup/CONTRACT.md." % CONFIG_NAME
        )
    try:
        config = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        report.refuse("instance/%s does not parse: %s" % (CONFIG_NAME, error))
    destination = config.get("destination")
    if not destination:
        report.refuse("instance/%s declares no destination." % CONFIG_NAME)
    destination = Path(destination).expanduser().resolve()
    # A backup inside the root would back itself up at every pass; a root inside the backup would be
    # mirrored over by it. Both are refused rather than special-cased.
    if destination == root or root in destination.parents:
        report.refuse("the destination %s lies inside the root %s — it would back itself up." % (destination, root))
    if destination in root.parents:
        report.refuse("the root %s lies inside the destination %s." % (root, destination))
    config["destination"] = destination
    return config


# ============================================================================================
# Exclusions
# ============================================================================================


class Exclusions:
    """Exclusion, not inclusion — `git.md`'s asymmetry read the other way: a file left out by
    mistake is invisible until the day it is needed, a file copied for nothing shows in the size
    the report gives. Three layers: the method's names, anywhere; the root's paths, from
    `backup.toml`; a workshop's paths, from its `lint.toml` under `[backup] exclude`."""

    def __init__(self, root: Path, framing: str, config: dict, report: Report) -> None:
        self.names = set(DEFAULT_EXCLUDED)
        self.paths = {self._norm(p) for p in config.get("exclude", [])}
        for workshop in sorted(root.iterdir()):
            lint = workshop / framing / "lint.toml"
            if not lint.is_file():
                continue
            try:
                declared = tomllib.loads(lint.read_text(encoding="utf-8")).get("backup", {}).get("exclude", [])
            except tomllib.TOMLDecodeError:
                report.warn("%s/%s/lint.toml does not parse — its [backup] exclusions are not applied" % (workshop.name, framing))
                continue
            self.paths |= {self._norm("%s/%s" % (workshop.name, p)) for p in declared}

    @staticmethod
    def _norm(path: str) -> str:
        return path.replace("\\", "/").strip("/")

    def excluded(self, relative: str) -> bool:
        parts = relative.split("/")
        if any(part in self.names for part in parts):
            return True
        return any(relative == p or relative.startswith(p + "/") for p in self.paths)


# ============================================================================================
# Reading the root
# ============================================================================================


def git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo)] + list(args), capture_output=True, text=True, encoding="utf-8")


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


class Survey:
    """What the root holds that its remotes do not: the repositories it contains, and every file
    no repository tracks."""

    def __init__(self, root: Path, exclusions: Exclusions, report: Report) -> None:
        self.root = root
        self.exclusions = exclusions
        self.report = report
        self.repositories = []
        self.files = {}  # relative path -> absolute path

    def walk(self, folder: Path) -> None:
        try:
            entries = sorted(folder.iterdir())
        except OSError as error:
            self.report.warn("%s: unreadable — %s" % (rel(folder, self.root) or ".", error))
            return
        for entry in entries:
            relative = rel(entry, self.root)
            if entry.is_symlink() or self.exclusions.excluded(relative):
                continue
            if entry.is_dir():
                if (entry / ".git").exists():
                    self.repository(entry)
                else:
                    self.walk(entry)
            elif entry.is_file():
                self.files[relative] = entry

    def repository(self, repo: Path) -> None:
        relative = rel(repo, self.root)
        remotes = {}
        for line in git(repo, "remote", "-v").stdout.splitlines():
            parts = line.split()
            if len(parts) >= 3 and parts[2] == "(fetch)":
                remotes[parts[0]] = parts[1]
        identity = {}
        for key in ("user.name", "user.email"):
            value = git(repo, "config", "--local", "--get", key).stdout.strip()
            if value:
                identity[key] = value
        self.repositories.append({
            "path": relative,
            "remotes": remotes,
            "branch": git(repo, "branch", "--show-current").stdout.strip(),
            "identity": identity,
        })
        # What git does not track, ignored and untracked alike — without --exclude-standard, which is
        # what keeps the ignored files in. --directory folds a wholly untracked folder into one entry,
        # walked here with the same exclusions; a repository nested in it is found by that walk.
        listed = git(repo, "ls-files", "--others", "--directory", "-z")
        if listed.returncode != 0:
            self.report.warn("%s: git ls-files failed — %s" % (relative, listed.stderr.strip()))
            return
        for item in filter(None, listed.stdout.split("\0")):
            path = repo / item.rstrip("/")
            item_relative = rel(path, self.root)
            if self.exclusions.excluded(item_relative) or path.is_symlink():
                continue
            if path.is_dir():
                if (path / ".git").exists():
                    self.repository(path)
                else:
                    self.walk(path)
            elif path.is_file():
                self.files[item_relative] = path


# ============================================================================================
# Writing the backup
# ============================================================================================


def same_file(source: Path, target: Path) -> bool:
    """Size and modification time, as an incremental copy judges. copy2 carries the time across,
    and two seconds of tolerance absorb the file systems that store it coarsely."""
    try:
        a, b = source.stat(), target.stat()
    except OSError:
        return False
    return a.st_size == b.st_size and abs(a.st_mtime - b.st_mtime) < 2


def mirror_files(survey: Survey, destination: Path, report: Report) -> dict:
    target_root = destination / FILES
    copied = unchanged = removed = 0
    sizes = {}
    for relative, source in sorted(survey.files.items()):
        top = relative.split("/")[0] if "/" in relative else "(root files)"
        try:
            sizes[top] = sizes.get(top, 0) + source.stat().st_size
        except OSError:
            pass
        target = target_root / relative
        if same_file(source, target):
            unchanged += 1
            continue
        copied += 1
        if not report.dry_run:
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
            except OSError as error:
                report.warn("%s: not copied — %s" % (relative, error))
    # A mirror: what left the root leaves the backup, or a restoration would bring it back.
    if target_root.is_dir():
        for path in sorted(target_root.rglob("*"), reverse=True):
            relative = rel(path, target_root)
            if path.is_file() and relative not in survey.files:
                removed += 1
                if not report.dry_run:
                    path.unlink()
            elif path.is_dir() and not report.dry_run and not any(path.iterdir()):
                path.rmdir()
    report.did("%s/: %d file(s) copied, %d unchanged, %d removed" % (FILES, copied, unchanged, removed))
    return sizes


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def write_bundles(survey: Survey, destination: Path, report: Report) -> None:
    """Every local branch, minus what the remote-tracking references already hold. A repository
    with no remote is bundled whole; one with nothing to save produces none — counted first, since
    git refuses an empty bundle — and loses the one it had. A bundle that did not change is not rewritten, so the
    developer's synchronization does not upload it again at every close."""
    target_root = destination / BUNDLES
    kept = set()
    for repository in survey.repositories:
        repo = survey.root / repository["path"]
        target = target_root / (repository["path"] + ".bundle")
        scratch = target.with_suffix(".bundle.tmp")
        repository["bundle"] = None
        counted = git(repo, "rev-list", "--count", "--branches", "--not", "--remotes")
        if counted.returncode != 0:
            report.warn("%s: commits not counted — %s" % (repository["path"], counted.stderr.strip()))
            continue
        commits = int(counted.stdout.strip() or 0)
        if commits == 0:
            continue
        repository["bundle"] = rel(target, destination)
        repository["unpushed"] = commits
        kept.add(target)
        label = ("%d commit(s), no remote" if not repository["remotes"] else "%d commit(s) no remote has") % commits
        if report.dry_run:
            report.did("%s: bundle (%s)" % (repository["path"], label))
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        result = git(repo, "bundle", "create", str(scratch.resolve()), "--branches", "--not", "--remotes")
        if result.returncode != 0:
            report.warn("%s: bundle not written — %s" % (repository["path"], result.stderr.strip().splitlines()[-1:]))
            if scratch.exists():
                scratch.unlink()
            kept.discard(target)
            repository["bundle"] = None
            continue
        if target.is_file() and digest(target) == digest(scratch):
            scratch.unlink()
            report.note("%s: bundle unchanged (%s)" % (repository["path"], label))
        else:
            os.replace(scratch, target)
            report.did("%s: bundle written (%s), %s" % (repository["path"], label, size(target.stat().st_size)))
    if target_root.is_dir():
        for path in sorted(target_root.rglob("*.bundle")):
            if path not in kept:
                if not report.dry_run:
                    path.unlink()
                report.did("%s: bundle removed — everything in it is on a remote now" % rel(path, target_root))


def copy_entry_points(meta: Path, destination: Path, report: Report) -> None:
    """At the moment of a restoration the method is not on the disk: it is in one of the
    repositories to clone. So the entry point and this script travel with the backup, refreshed at
    every pass to stay in step with the method that wrote it."""
    here = Path(__file__).resolve()
    for source in (here.parent / ENTRY_POINT, here):
        if not source.is_file():
            report.warn("%s not found in the method — the backup cannot be restored from without it" % source.name)
            continue
        if not report.dry_run:
            shutil.copy2(source, destination / source.name)
        report.did("%s copied" % source.name)


def update(report: Report) -> int:
    meta, root, framing = resolve(report)
    config = read_config(meta, root, report)
    destination = config["destination"]
    print("root         %s" % root)
    print("destination  %s" % destination)
    print()
    if not report.dry_run:
        destination.mkdir(parents=True, exist_ok=True)

    exclusions = Exclusions(root, framing, config, report)
    survey = Survey(root, exclusions, report)
    survey.walk(root)

    sizes = mirror_files(survey, destination, report)
    write_bundles(survey, destination, report)
    copy_entry_points(meta, destination, report)

    version = (meta / "method" / "VERSION")
    manifest = {
        "format": FORMAT,
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "root": str(root),
        "meta": rel(meta, root),
        "framing_folder": framing,
        "method_version": version.read_text(encoding="utf-8").strip() if version.is_file() else None,
        "excluded": {"names": sorted(exclusions.names), "paths": sorted(exclusions.paths)},
        "repositories": survey.repositories,
        "not_saved": [
            "what a remote already holds",
            "anything outside the root",
            "the stash",
        ],
    }
    if not report.dry_run:
        (destination / MANIFEST).write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    report.did("%s: %d repositories" % (MANIFEST, len(survey.repositories)))

    print()
    total = sum(sizes.values())
    print("Outside any repository, %s in all:" % size(total))
    for top, n in sorted(sizes.items(), key=lambda kv: -kv[1]):
        print("    %10s  %s" % (size(n), top))
    print()
    print("⚠ The folder holds what git ignores — keys and environment files included. Keep it private.")
    if report.warnings:
        print("%d warning(s) above: the backup is %s, and incomplete where they say."
              % (report.warnings, "not written (dry run)" if report.dry_run else "written"))
    return 0


# ============================================================================================
# Main
# ============================================================================================


def main() -> int:
    parser = argparse.ArgumentParser(description="Keep the recovery backup of a root up to date.")
    commands = parser.add_subparsers(dest="command", required=True)
    up = commands.add_parser("update", help="refresh the backup folder the instance declares")
    up.add_argument("--dry-run", action="store_true", help="report what would be written, write nothing")
    args = parser.parse_args()
    report = Report(args.dry_run)
    if args.command == "update":
        return update(report)
    return 2


if __name__ == "__main__":
    sys.exit(main())
