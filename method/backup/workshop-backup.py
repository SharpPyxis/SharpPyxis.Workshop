#!/usr/bin/env python3
"""workshop-backup.py — keep the recovery backup of a root up to date, and restore a root from it.

Reference implementation of `backup/CONTRACT.md`.

    py -3 <meta>/method/backup/workshop-backup.py update [--dry-run]
    py -3 <backup>/workshop-backup.py restore [--root <folder>] [--dry-run]

`update` is run from the meta level's copy of the method, at the close of a session of any workshop:
it resolves the root from its own location, reads the destination the instance declares in
`backup.toml`, and refreshes the folder there — the manifest, the files no repository holds, the
bundles of the commits no remote has, and the entry point a restoration starts from.
⚠ It writes in the destination and nowhere else. The root is read, never touched; copying the
destination off this machine is the developer's own tool, and nothing here reaches for it.

`restore` is run from the copy `update` leaves in the backup folder, which is the only copy on the
disk when the root is gone. It writes only what does not exist, and in the backup folder only the
marker that keeps `update` from mirroring an incomplete root over it.
"""

import argparse
import hashlib
import json
import os
import shutil
import stat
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
# Present in the backup folder while a restoration from it is incomplete. `update` refuses to run
# while it is there: the backup is a mirror, and mirroring a half-restored root would delete from it
# exactly what did not come back.
PENDING = "restore-pending.json"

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


def writable(path: Path) -> None:
    """Clear the read-only attribute, where the file system has one. A synchronization client may set
    it on every folder it holds — OneDrive does, a few seconds after the folder appears — and Windows
    then refuses to delete the folder even empty. copy2 carries it too, from a read-only file in the
    root to its copy, which the next pass could then neither overwrite nor delete."""
    try:
        attributes = getattr(path.lstat(), "st_file_attributes", 0)
    except OSError:
        return
    if attributes & stat.FILE_ATTRIBUTE_READONLY:
        os.chmod(path, stat.S_IWRITE)


def delete(path: Path, label: str, report: Report) -> bool:
    """Remove a file or an empty folder of the backup. A failure is a warning, not a stop: the rest of
    the pass — the bundles, the manifest — matters more than one entry the mirror could not drop."""
    try:
        writable(path)
        if path.is_dir():
            path.rmdir()
        else:
            path.unlink()
    except OSError as error:
        report.warn("%s: not removed — %s" % (label, error))
        return False
    return True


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
                writable(target)
                shutil.copy2(source, target)
            except OSError as error:
                report.warn("%s: not copied — %s" % (relative, error))
    # A mirror: what left the root leaves the backup, or a restoration would bring it back.
    if target_root.is_dir():
        for path in sorted(target_root.rglob("*"), reverse=True):
            relative = rel(path, target_root)
            label = "%s/%s" % (FILES, relative)
            if path.is_file() and relative not in survey.files:
                if report.dry_run or delete(path, label, report):
                    removed += 1
            elif path.is_dir() and not report.dry_run and not any(path.iterdir()):
                delete(path, label, report)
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
                if report.dry_run or delete(path, "%s/%s" % (BUNDLES, rel(path, target_root)), report):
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
    pending = destination / PENDING
    if pending.is_file():
        report.refuse(
            "a restoration from %s is incomplete — %s says what did not come back.\n"
            "        Updating now would delete it from the backup. Run restore again from that folder once\n"
            "        the cause is fixed; delete the file only if what it lists is given up for good." % (destination, PENDING)
        )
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
# Restoring — from the copy `update` leaves in the backup folder
# ============================================================================================


class Restoration:
    """What came back and what did not. Anything recorded by `miss` keeps the pending marker in the
    backup folder; `held` names the repositories not restored, under which nothing is written — a
    file copied into a folder whose clone failed would make that folder non-empty, and the next run
    would refuse the clone."""

    def __init__(self, backup: Path, root: Path, manifest: dict, report: Report) -> None:
        self.backup = backup
        self.root = root
        self.manifest = manifest
        self.report = report
        self.missing = []
        self.held = set()
        self.counts = {"cloned": 0, "there": 0, "bundles": 0}

    def miss(self, message: str) -> None:
        self.missing.append(message)
        print("[miss ] %s" % message)

    def under_held(self, relative: str) -> bool:
        return any(relative == h or relative.startswith(h + "/") for h in self.held)


def run(*args: str, cwd: Path = None) -> subprocess.CompletedProcess:
    return subprocess.run(list(args), capture_output=True, text=True, encoding="utf-8", cwd=cwd)


def last_line(result: subprocess.CompletedProcess) -> str:
    """git's own diagnosis is its `fatal:` or `error:` line; what follows is advice — the last line of
    a failed clone reads "and the repository exists."."""
    lines = [l.strip() for l in (result.stderr or result.stdout or "").splitlines() if l.strip()]
    told = [l for l in lines if l.startswith(("fatal:", "error:"))]
    return (told or lines or ["exit code %d" % result.returncode])[0 if told else -1]


def primary_remote(remotes: dict) -> str:
    return "origin" if "origin" in remotes else sorted(remotes)[0]


def read_manifest(backup: Path, report: Report) -> dict:
    path = backup / MANIFEST
    if not path.is_file():
        report.refuse(
            "no %s beside this script — restore runs from the copy that lives in a backup folder,\n"
            "        the one `update` writes." % MANIFEST
        )
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if manifest.get("format") != FORMAT:
        report.refuse("%s is format %s; this script reads format %d." % (MANIFEST, manifest.get("format"), FORMAT))
    return manifest


def check_prerequisites(manifest: dict, report: Report) -> int:
    """git, and an answer from every remote. The check is where signing in happens: git may open a
    window per host account, and that is the moment for it — a root restored with half its
    repositories missing for want of a password surprises more than a prompt does."""
    if not shutil.which("git"):
        report.refuse(
            "git is not installed.\n"
            "        Windows        winget install --id Git.Git -e\n"
            "        macOS          xcode-select --install\n"
            "        Debian/Ubuntu  sudo apt install git"
        )
    print("git          %s" % run("git", "--version").stdout.strip())
    unreachable = 0
    seen = {}
    for repository in manifest["repositories"]:
        remotes = repository["remotes"]
        if not remotes:
            continue
        url = remotes[primary_remote(remotes)]
        if url not in seen:
            seen[url] = run("git", "ls-remote", "--heads", url)
        if seen[url].returncode != 0:
            unreachable += 1
            report.warn("%s: %s does not answer — %s" % (repository["path"], url, last_line(seen[url])))
    print("remotes      %d checked, %d unreachable" % (len(seen), unreachable))
    print()
    return unreachable


def bundle_heads(bundle: Path) -> list:
    listed = run("git", "bundle", "list-heads", str(bundle))
    heads = []
    for line in listed.stdout.splitlines():
        sha, _, ref = line.partition(" ")
        if ref.startswith("refs/heads/"):
            heads.append((sha, ref[len("refs/heads/"):]))
    return heads


def resolves(repo: Path, ref: str) -> str:
    return git(repo, "rev-parse", "--verify", "--quiet", ref + "^{commit}").stdout.strip()


def apply_bundle(rest: Restoration, repo: Path, repository: dict) -> None:
    """Fetched into `refs/backup/*`, applied by fast-forward only. A branch the remote moved in the
    meantime is left alone, with the backup's commits kept beside it for the developer to merge."""
    relative = repository["path"]
    bundle = rest.backup / repository["bundle"]
    if not bundle.is_file():
        rest.miss("%s: %s is named by the manifest and absent" % (relative, repository["bundle"]))
        return
    verified = git(repo, "bundle", "verify", str(bundle))
    if verified.returncode != 0:
        rest.miss("%s: the bundle does not verify — %s" % (relative, last_line(verified)))
        return
    fetched = git(repo, "fetch", "--no-tags", str(bundle), "+refs/heads/*:refs/backup/*")
    if fetched.returncode != 0:
        rest.miss("%s: the bundle could not be fetched — %s" % (relative, last_line(fetched)))
        return
    current = git(repo, "branch", "--show-current").stdout.strip()
    diverged, moved = [], []
    for sha, branch in bundle_heads(bundle):
        local = resolves(repo, "refs/heads/" + branch)
        if not local:
            tracking = next((r for r in sorted(repository["remotes"]) if resolves(repo, "refs/remotes/%s/%s" % (r, branch))), None)
            if tracking:
                git(repo, "branch", "--quiet", "--track", branch, "%s/%s" % (tracking, branch))
                local = resolves(repo, "refs/heads/" + branch)
        if not local:
            git(repo, "update-ref", "refs/heads/" + branch, sha)
            moved.append(branch)
        elif git(repo, "merge-base", "--is-ancestor", sha, local).returncode == 0:
            pass
        elif git(repo, "merge-base", "--is-ancestor", local, sha).returncode == 0:
            forwarded = (git(repo, "merge", "--ff-only", "--quiet", sha) if branch == current
                         else git(repo, "update-ref", "refs/heads/" + branch, sha, local))
            if forwarded.returncode != 0:
                diverged.append("%s (%s)" % (branch, last_line(forwarded)))
                continue
            moved.append(branch)
        else:
            diverged.append(branch)
            continue
        git(repo, "update-ref", "-d", "refs/backup/" + branch)
    if diverged:
        rest.miss(
            "%s: %s moved on the remote since the backup — its commits are kept in refs/backup/, nothing\n"
            "        was forced. Merge or rebase them, then run restore again." % (relative, ", ".join(diverged))
        )
        return
    rest.counts["bundles"] += 1
    if moved:
        rest.report.did("%s: bundle applied to %s" % (relative, ", ".join(moved)))
    else:
        rest.report.note("%s: bundle already in" % relative)


def restore_repository(rest: Restoration, repository: dict) -> None:
    report = rest.report
    relative = repository["path"]
    target = rest.root / relative
    remotes = repository["remotes"]
    if rest.under_held(relative):
        rest.held.add(relative)
        rest.miss("%s: held back — the repository that contains it did not come back" % relative)
        return
    exists = target.is_dir() and any(target.iterdir())
    if exists:
        actual = {}
        if (target / ".git").exists():
            for line in git(target, "remote", "-v").stdout.splitlines():
                parts = line.split()
                if len(parts) >= 3 and parts[2] == "(fetch)":
                    actual[parts[0]] = parts[1]
        if (target / ".git").exists() and actual == remotes:
            rest.counts["there"] += 1
            report.note("%s: already there" % relative)
        else:
            rest.held.add(relative)
            rest.miss("%s: the folder exists and is not this repository — refused, nothing merged" % relative)
            return
    elif report.dry_run:
        report.did("%s: %s" % (relative, "clone from " + remotes[primary_remote(remotes)] if remotes else "initialise, no remote"))
        if repository.get("bundle"):
            report.did("%s: then its bundle (%s commit(s))" % (relative, repository.get("unpushed", "?")))
        return
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        if remotes:
            name = primary_remote(remotes)
            cloned = run("git", "clone", "--quiet", "--origin", name, remotes[name], str(target))
            if cloned.returncode != 0:
                rest.held.add(relative)
                rest.miss("%s: not cloned — %s" % (relative, last_line(cloned)))
                return
            for other in sorted(set(remotes) - {name}):
                git(target, "remote", "add", other, remotes[other])
                fetched = git(target, "fetch", "--quiet", other)
                if fetched.returncode != 0:
                    report.warn("%s: remote %s not fetched — %s" % (relative, other, last_line(fetched)))
        else:
            created = run("git", "init", "--quiet", str(target))
            if created.returncode != 0:
                rest.held.add(relative)
                rest.miss("%s: not initialised — %s" % (relative, last_line(created)))
                return
        rest.counts["cloned"] += 1
        report.did("%s: %s" % (relative, "cloned" if remotes else "initialised, no remote"))

    if report.dry_run:
        if repository.get("bundle"):
            report.did("%s: apply its bundle (%s commit(s))" % (relative, repository.get("unpushed", "?")))
        return
    for key, value in sorted(repository.get("identity", {}).items()):
        if not git(target, "config", "--local", "--get", key).stdout.strip():
            git(target, "config", "--local", key, value)
    unborn = not resolves(target, "HEAD")
    if repository.get("bundle"):
        apply_bundle(rest, target, repository)
    if exists:
        return  # the developer's checkout, not ours to move
    # A repository born empty — no remote, or an empty one — has its branch created under an empty
    # work tree: populate it before any checkout, which would otherwise carry the whole tree over as
    # deleted.
    if unborn and resolves(target, "HEAD"):
        git(target, "reset", "--hard", "--quiet")
    branch = repository.get("branch")
    if branch and git(target, "branch", "--show-current").stdout.strip() != branch:
        switched = git(target, "checkout", "--quiet", branch)
        if switched.returncode != 0:
            report.warn("%s: branch %s not checked out — %s" % (relative, branch, last_line(switched)))


def restore_files(rest: Restoration) -> list:
    """Copied where absent, never over a file that is there."""
    report = rest.report
    source_root = rest.backup / FILES
    copied, present, held = [], 0, {}
    if not source_root.is_dir():
        report.note("%s/ absent — no file outside a repository was saved" % FILES)
        return copied
    for source in sorted(source_root.rglob("*")):
        if not source.is_file():
            continue
        relative = rel(source, source_root)
        if rest.under_held(relative):
            top = next(h for h in rest.held if relative == h or relative.startswith(h + "/"))
            held[top] = held.get(top, 0) + 1
            continue
        target = rest.root / relative
        if target.exists():
            present += 1
            continue
        if not report.dry_run:
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
            except OSError as error:
                rest.miss("%s: not copied — %s" % (relative, error))
                continue
        copied.append(target)
    for top, n in sorted(held.items()):
        rest.miss("%s: %d file(s) held back with the repository" % (top, n))
    report.did("%s/: %d file(s) copied, %d already there" % (FILES, len(copied), present))
    return copied


def old_root_mentions(rest: Restoration) -> bool:
    """A root restored elsewhere leaves behind every absolute path to where it was — in the files the
    backup held, and in tracked files too. Searched over the whole restored root, with the backup's
    exclusions; listed, never rewritten: which of them still matter is the developer's to judge.
    Returns whether an editor wiring is among them, since one fails the lint of every workshop."""
    original = rest.manifest["root"]
    if os.path.normcase(original) == os.path.normcase(str(rest.root)):
        return False
    forms = {original, original.replace("\\", "/"), original.replace("\\", "\\\\")}
    fold = os.path.normcase("A") == "a"
    if fold:
        forms = {f.lower() for f in forms}
    names = set(rest.manifest["excluded"]["names"])
    paths = set(rest.manifest["excluded"]["paths"])
    found = []
    for folder, subfolders, files in os.walk(rest.root):
        here = Path(folder)
        subfolders[:] = sorted(d for d in subfolders
                               if d not in names and rel(here / d, rest.root) not in paths)
        for name in sorted(files):
            path = here / name
            try:
                if path.stat().st_size > 1 << 20:
                    continue
                data = path.read_bytes()
            except OSError:
                continue
            if b"\0" in data:
                continue  # binary
            text = data.decode("utf-8", errors="ignore")
            if fold:
                text = text.lower()
            if any(f in text for f in forms):
                found.append(rel(path, rest.root))
    if not found:
        return False
    print()
    print("These files name the former root, %s:" % original)
    for relative in found:
        print("    %s" % relative)
    wiring = any(f.endswith(".code-workspace") for f in found)
    if wiring:
        print("An editor wiring among them fails the lint of every workshop until it is corrected.")
    return wiring


def lint_workshops(rest: Restoration, wiring: bool) -> None:
    lint = rest.root / rest.manifest["meta"] / "method" / "lint" / "workshop-lint.py"
    if not lint.is_file():
        rest.report.warn("the lint is not where the manifest places the meta level (%s) — not run" % lint)
        return
    framing = rest.manifest["framing_folder"]
    print()
    for workshop in sorted(rest.root.iterdir()):
        if not (workshop / framing).is_dir():
            continue
        result = run(sys.executable, "-B", str(lint), "--no-color", str(workshop / framing))
        summary = next((l for l in reversed(result.stdout.splitlines()) if "FAIL" in l and "·" in l), last_line(result))
        print("[lint ] %-36s %s" % (workshop.name, summary.strip()))
        if result.returncode != 0:
            rest.report.warn("%s: the lint reports a FAIL — %s" % (workshop.name,
                             "correct the wiring above first, then run the lint again" if wiring
                             else "run it in that workshop to read it"))


def local_only(rest: Restoration) -> None:
    """What came back from the bundles is now on this disk and in the backup, and nowhere else. Said
    per branch, since a bundle may fill a branch that is not the one checked out."""
    lines = []
    for repository in rest.manifest["repositories"]:
        repo = rest.root / repository["path"]
        if repository["path"] in rest.held or not (repo / ".git").exists():
            continue
        branches = []
        for branch in git(repo, "for-each-ref", "--format=%(refname:short)", "refs/heads").stdout.split():
            count = git(repo, "rev-list", "--count", branch, "--not", "--remotes").stdout.strip()
            if count and count != "0":
                branches.append("%s (%s)" % (branch, count))
        if branches:
            lines.append("    %-36s %s%s" % (repository["path"], ", ".join(branches),
                                             "" if repository["remotes"] else "  — no remote"))
    if lines:
        print()
        print("Commits no remote has, on this machine and in the backup only:")
        print("\n".join(lines))


def restore(report: Report, root_arg: str) -> int:
    backup = Path(__file__).resolve().parent
    manifest = read_manifest(backup, report)
    root = Path(root_arg or manifest["root"]).expanduser().resolve()
    if root == backup or backup in root.parents or root in backup.parents:
        report.refuse("the root %s and the backup folder %s must not contain each other." % (root, backup))
    print("backup       %s  (updated %s, method %s)" % (backup, manifest["updated"], manifest.get("method_version")))
    print("root         %s%s" % (root, "" if os.path.normcase(str(root)) == os.path.normcase(manifest["root"]) else "  (saved from %s)" % manifest["root"]))
    unreachable = check_prerequisites(manifest, report)

    rest = Restoration(backup, root, manifest, report)
    pending = backup / PENDING
    if not report.dry_run:
        root.mkdir(parents=True, exist_ok=True)
        pending.write_bytes((json.dumps({"root": str(root), "missing": ["the restoration did not finish"]}, indent=2) + "\n").encode("utf-8"))

    # Shallowest first: a repository nested in another's untracked folder is cloned after it.
    for repository in sorted(manifest["repositories"], key=lambda r: (r["path"].count("/"), r["path"])):
        restore_repository(rest, repository)
    copied = restore_files(rest)

    if report.dry_run:
        print()
        print("Dry run: nothing written. %d repositories in the manifest, %d remote(s) unreachable." % (len(manifest["repositories"]), unreachable))
        return 1 if (unreachable or rest.missing) else 0

    wiring = old_root_mentions(rest)
    lint_workshops(rest, wiring)
    local_only(rest)
    print()
    print("%d repositories cloned, %d already there, %d bundle(s) applied, %d file(s) copied."
          % (rest.counts["cloned"], rest.counts["there"], rest.counts["bundles"], len(copied)))
    if rest.missing:
        pending.write_bytes((json.dumps({"root": str(root), "missing": rest.missing}, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
        print("Incomplete: %d item(s) above did not come back. %s stays in the backup folder, and update" % (len(rest.missing), PENDING))
        print("refuses to run until a restoration completes — run restore again once the cause is fixed.")
        return 1
    pending.unlink()
    print("Complete.")
    return 0


# ============================================================================================
# Main
# ============================================================================================


def main() -> int:
    parser = argparse.ArgumentParser(description="Keep the recovery backup of a root up to date.")
    commands = parser.add_subparsers(dest="command", required=True)
    up = commands.add_parser("update", help="refresh the backup folder the instance declares")
    up.add_argument("--dry-run", action="store_true", help="report what would be written, write nothing")
    down = commands.add_parser("restore", help="rebuild a root from the backup folder this script sits in")
    down.add_argument("--root", help="where the root goes — by default, where it was")
    down.add_argument("--dry-run", action="store_true", help="check git and every remote, report the plan, write nothing")
    args = parser.parse_args()
    report = Report(args.dry_run)
    if args.command == "update":
        return update(report)
    if args.command == "restore":
        return restore(report, args.root)
    return 2


if __name__ == "__main__":
    sys.exit(main())
