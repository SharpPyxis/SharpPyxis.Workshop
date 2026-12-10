#!/usr/bin/env python3
"""workshop-setup.py — create a workshop, and stop there.

Reference implementation of `setup/CONTRACT.md`. What it copies lives in `templates/`.

    py -3 <method>/setup/workshop-setup.py <Name> [--repos a b] [--from <framing>] [--dry-run]
    py -3 <method>/setup/workshop-setup.py <Name> --child <node> [--repo | --adopt] [--from <framing>] [--dry-run]

Run it from the framing folder of the workshop you are currently in, or point `--from` at one.
That folder is not decoration: it is what tells the installer the corpus root, the naming
convention of a framing folder, and which instance files this corpus reads unconditionally —
all of which are conventions to be *read*, never guessed.

On a machine whose root holds no workshop yet there is nothing to learn from, and the installer
resolves those same facts from the meta level instead of asking for a flag. That path carries its
own refusals, because the check that guards the ordinary one cannot guard it — see
`Corpus.day_zero`.

⚠ The installer refuses to touch anything that already exists. Creating a wiring is a right,
changing one is not, and the existence of the target is exactly what tells it which of the two
it is being asked to do. See CONTRACT.md § *The one rule that bounds the whole thing*.

`--child` is the one addition to an existing workshop it makes — a node (`tree.md`), from a
session of that workshop. It writes the node's skeleton under the framing's `nodes/`, its card
and its declaration, and nothing that exists at the node's level; the wiring entry it prints.
With `--adopt`, the node's documents are already in place, and only the card and the declaration
are written. See CONTRACT.md § *Adding a node*.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

# The runtime check belongs in the script as much as in `bootstrap.md`: a rule read once, the day
# a workshop was set up, does not catch a machine that changed afterwards.
if sys.version_info < (3, 11):
    sys.exit(
        "This installer needs Python 3.11 or later (found %d.%d).\n"
        "The floor is set by TOML parsing entering the standard library at 3.11 — the method\n"
        "requires a configuration format whose values can carry the reason that holds them.\n"
        "On Windows invoke `py -3`; `python3` there resolves to a store stub that reports an\n"
        "absence on a machine where Python is installed and working."
        % sys.version_info[:2]
    )

import tomllib  # noqa: E402  — after the version guard, which exists to make this import safe

# Same reason as the lint: the report is dense in symbols the corpus itself uses, and a console
# that cannot print them would fail on the message rather than on the work.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, OSError):
            pass


DOTFILES = {"gitignore": ".gitignore", "gitattributes": ".gitattributes", "editorconfig": ".editorconfig"}


# ============================================================================================
# Report
# ============================================================================================


class Report:
    """One line per artefact. A refusal is a normal outcome — every refusal in the contract
    exists because the alternative is a silently wrong workshop."""

    def __init__(self, dry_run: bool) -> None:
        self.dry_run = dry_run

    def did(self, message: str) -> None:
        print("[%s] %s" % ("would" if self.dry_run else " ok  ", message))

    def note(self, message: str) -> None:
        print("[note ] %s" % message)

    def warn(self, message: str) -> None:
        print("[warn ] %s" % message)

    def refuse(self, message: str) -> None:
        sys.exit("[stop ] %s" % message)


# ============================================================================================
# Resolving the corpus — computed, never assumed
# ============================================================================================


def is_meta(path: Path) -> bool:
    """The meta level holds the method and the instance: a folder containing both
    `method/organization.md` and an `instance/`. That pair is the whole test, and nothing here
    depends on what the folder is called.

    ⚠ It is deliberately NOT "the workshop that also hosts the instance". That earlier rule was
    read off the one machine where the method is developed, on which the meta level happens to
    carry a framing folder as well. Nowhere else does it — so the condition was false by
    construction for every adopter, and this installer refused to run against a correct layout."""
    return path.is_dir() and (path / "method" / "organization.md").is_file() and (path / "instance").is_dir()


def find_meta(root: Path):
    """The one meta level directly inside the root. A new workshop is always wired to the received
    copy: the working copy of someone writing the method is not what a consuming workshop reads."""
    try:
        children = sorted(root.iterdir())
    except OSError:
        return None
    for child in children:
        if is_meta(child):
            return child
    return None


class Corpus:
    """The layout is resolved exactly as the lint resolves it, and for the same reason: naming
    any of these folders in the code would break at the first rename, and for everyone who
    adopts the method under other names.

    Built through one of the two constructors below, never directly: which one applies is decided
    by what exists on disk, not by a flag the developer has to know about."""

    def __init__(self, root: Path, meta: Path, framing_name: str, reference) -> None:
        self.root = root
        self.meta = meta
        self.framing_name = framing_name
        # The framing folder we learned from — None on day zero, where there is none to learn from.
        self.reference = reference
        self.instance = meta / "instance"
        self.method = meta / "method"

    @classmethod
    def from_framing(cls, framing: Path, report: Report):
        """The ordinary case: an existing workshop tells us the root and how a framing folder is
        named here. Returns None rather than refusing — the caller decides whether an unresolved
        origin is a mistake to report or a machine with no workshop yet."""
        if not framing.is_dir():
            return None
        root = framing.parent.parent
        meta = find_meta(root)
        if meta is None:
            return None
        return cls(root, meta, framing.name, framing)

    @classmethod
    def day_zero(cls, setup_dir: Path, report: Report):
        """The first workshop on a machine, where the ordinary path has nothing to learn from.

        Both unknowns are still *read*: the root is the parent of the meta level, and the meta
        level is where this implementation lives; the framing folder's name is the name of the
        single folder under `templates/workshop/`. No `--root` flag — a flag would move the
        decision to someone who has less to go on than the corpus does.

        ⚠ What this path loses is the guard that protects the other one. Deriving the meta level
        *from the script* makes "the script must be the one the corpus resolves" compare a thing
        to itself. The three refusals below replace it, and the first is the one that matters: run
        from a working copy of the method, this would otherwise take the workshop containing that
        copy for the corpus root and wire a new workshop inside it."""
        meta = setup_dir.parent.parent
        if not is_meta(meta):
            report.refuse(
                "%s does not hold both method/organization.md and instance/, so this script is not running\n"
                "        from a meta level. There is no workshop to learn from either — nothing here can be\n"
                "        resolved, and a plausible guess is exactly what this installer must not emit."
                % meta
            )
        root = meta.parent
        framing_name = template_framing_name(meta / "method", report)

        # ⚠ The meta level sits directly inside the root, beside the workshops, never within one
        # (`organization.md` § *The meta level is a copy*). A root that is itself a workshop means
        # we are standing in a working copy of the method, one level too deep.
        if (root / framing_name).is_dir():
            report.refuse(
                "%s is itself a workshop — it holds a %s/. The meta level sits beside the workshops, never\n"
                "        inside one, so this is a working copy of the method rather than a received one. Creating\n"
                "        a workshop from here would wire it to files no session will ever read."
                % (root, framing_name)
            )

        existing = [child.name for child in sorted(root.iterdir()) if child.is_dir() and (child / framing_name).is_dir()]
        if existing:
            report.refuse(
                "%s already holds %d workshop(s): %s.\n"
                "        This is not day zero, and the conventions of an existing workshop are read rather than\n"
                "        rebuilt from the templates. Run again with --from <that workshop>/%s."
                % (root, len(existing), ", ".join(existing), framing_name)
            )

        resolved = find_meta(root)
        if resolved is None or resolved.resolve() != meta.resolve():
            report.refuse(
                "%s holds a second meta level (%s), and it is the one the corpus resolves.\n"
                "        Two copies of the method side by side make the choice ambiguous, and this installer\n"
                "        picks neither." % (root, resolved)
            )

        report.note("day zero: no workshop to learn from — root %s, framing folder « %s », both read from the meta level"
                    % (root, framing_name))
        return cls(root, meta, framing_name, None)

    def relative(self, path: Path) -> str:
        """Every path in an editor wiring is relative to the corpus root, forward slashes."""
        return path.resolve().relative_to(self.root.resolve()).as_posix()


def template_framing_name(method: Path, report: Report) -> str:
    """Read, never assumed: `templates/workshop/` holds exactly one folder, and its name is what a
    framing folder is called. Anything else is a template that changed shape without this being
    updated, and guessing past that would silently name the folder every session opens."""
    source = method / "templates" / "workshop"
    found = [child.name for child in sorted(source.iterdir()) if child.is_dir()] if source.is_dir() else []
    if len(found) != 1:
        report.refuse(
            "expected exactly one folder under %s to name the framing folder, found %d%s."
            % (source, len(found), (" (%s)" % ", ".join(found)) if found else "")
        )
    return found[0]


def instance_files(corpus: Corpus, report: Report) -> list:
    """Which instance files are read unconditionally is the instance's business, and the workshop
    repeats it so the lint does not guess. Read it from the workshop we are standing in rather
    than inventing a default: that is the convention already in force in this corpus."""
    if corpus.reference is not None:
        config = corpus.reference / "lint.toml"
        if config.is_file():
            try:
                declared = tomllib.loads(config.read_text(encoding="utf-8")).get("bootstrap", {}).get("instance_files")
            except tomllib.TOMLDecodeError:
                declared = None
            if declared:
                return list(declared)
        report.warn("no instance_files declared in the current workshop — falling back to index.md alone")
        return ["index.md"]

    # ⚠ Day zero. `index.md` is the one name the method guarantees; the identity file beside it is
    # named by the index, and reading a name out of someone's prose is the guess this installer
    # exists not to make.
    #
    # ⚠ This is not the call `[sizes]` makes, and treating them alike is what once shipped that
    # section empty. The test is whether the missing value is knowable elsewhere: an identity
    # file's name lives in one place and only its author can say it, so asking is the only honest
    # move. A threshold on what a reader re-reads at every start holds whatever the project, so it
    # ships with a value.
    report.note("instance_files = [\"index.md\"] — add the identity file your index declares; only the index knows its name")
    return ["index.md"]


# ============================================================================================
# The editor wiring — learned from the corpus, never invented
# ============================================================================================


def read_workspaces(corpus: Corpus) -> list:
    """Sibling wiring files, parsed. Unparseable ones are skipped rather than guessed at: a file
    carrying comments is valid for the editor and not for a JSON reader, and half-reading one
    would produce a convention nobody wrote."""
    found = []
    for path in sorted(corpus.root.glob("*.code-workspace")):
        try:
            found.append(json.loads(path.read_text(encoding="utf-8")))
        except (json.JSONDecodeError, OSError):
            continue
    return found


def consensus(values: list):
    """Most frequent, ties broken by sort order. Determinism matters more than cleverness here —
    the same corpus must always produce the same wiring."""
    if not values:
        return None
    counted = Counter(values)
    top = max(counted.values())
    return sorted(k for k, v in counted.items() if v == top)[0]


class Conventions:
    """What the corpus already shows about how a wiring is written. Reading the corpus is
    deterministic and inspectable; detecting an installed editor is a guess about a machine."""

    def __init__(self, corpus: Corpus, report: Report) -> None:
        self.ok = False
        workspaces = read_workspaces(corpus)
        if not workspaces:
            report.warn("no editor wiring found at %s — writing a minimal one, with plain labels" % corpus.root)
            self.meta_label = "Workshop"
            self.framing_pattern = "{} - Workspace"
            self.icon = ""
            self.instruction_keys = {}
            self.plain_settings = {}
            return

        self.ok = True
        meta_labels, framing_patterns, icons = [], [], []
        for data in workspaces:
            for folder in data.get("folders", []):
                label, path = folder.get("name", ""), folder.get("path", "")
                target = (corpus.root / path.replace("/", os.sep)).resolve()
                match = re.match(r"^([^\w\s]+)\s+", label)
                if match:
                    icons.append(match.group(1))
                if target == corpus.meta.resolve():
                    meta_labels.append(label)
                elif target.name == corpus.framing_name and target.parent.parent == corpus.root.resolve():
                    # « 🗂️ Ledger - Workspace » against workshop Ledger gives the pattern;
                    # a label that never names its workshop is a constant, and stays one.
                    framing_patterns.append(label.replace(target.parent.name, "{}"))

        # ⚠ A sibling still splitting the meta level into `method/` and `instance/` contributes no
        # label here, and that is the intent: the wiring written is the one `bootstrap.md` § *Wiring
        # a workshop* describes, never the older shape read off a neighbour that has not caught up.
        self.icon = consensus(icons) or ""
        self.meta_label = consensus(meta_labels) or "Workshop"
        self.framing_pattern = consensus(framing_patterns) or "{} - Workspace"
        self.plain_settings = self._plain_settings(workspaces)

    def _plain_settings(self, workspaces: list) -> dict:
        """Scalar settings held, with the same value, by a majority of siblings. One that appears
        in a single wiring is that workshop's business — `powershell.cwd`, naming one of its own
        folders, is the case that made this rule explicit."""
        seen = Counter()
        for data in workspaces:
            for key, value in data.get("settings", {}).items():
                if isinstance(value, (str, int, float, bool)):
                    seen[(key, value)] += 1
        return {key: value for (key, value), count in seen.items() if count * 2 > len(workspaces)}

    def label(self, text: str) -> str:
        """Only for labels this installer *builds*. The ones read from the corpus already carry
        their icon, and prepending a second one is how a convention gets copied wrong."""
        return ("%s %s" % (self.icon, text)).strip()

    def describe(self) -> list:
        """⚠ What is learned must be reported. Learning from the corpus reproduces its accidents
        as faithfully as its conventions, and nothing in the reading tells the two apart — so the
        developer is the one who has to see what was copied, at the moment it is copied.
        Observed: instruction-file lists, added to every wiring by an agent nobody had asked, were
        reproduced into a new workshop without a line saying so."""
        if not self.ok:
            return ["no sibling wiring to read from — plain labels, no settings"]
        told = ['meta-level label « %s »' % self.meta_label,
                'framing label pattern « %s »' % self.framing_pattern]
        for key, value in sorted(self.plain_settings.items()):
            told.append("setting %s = %s" % (key, json.dumps(value)))
        return told


def build_wiring(corpus: Corpus, conventions: Conventions, name: str, framing: Path, repos: list) -> dict:
    # One entry for the meta level, not one per folder inside it: the copy is a local tool, and
    # what it holds beyond `method/` and `instance/` is its owner's business (`bootstrap.md`).
    folders = [{"name": conventions.meta_label, "path": corpus.relative(corpus.meta)}]
    for repo in repos:
        folders.append({"name": conventions.label(repo.name), "path": corpus.relative(repo)})
    folders.append({"name": conventions.framing_pattern.format(name), "path": corpus.relative(framing)})

    # ⚠ Folders, and nothing that names a file to read. What reaches an agent is the folder list;
    # a per-tool list of instruction files is a **second starting point**, and one that can win.
    # `bootstrap.md` allows a workshop to keep one deliberately — which is precisely why an
    # installer must not create one on the developer's behalf.
    return {"folders": folders, "settings": dict(conventions.plain_settings)}


# ============================================================================================
# Writing
# ============================================================================================


def substitute(text: str, values: dict) -> str:
    for key, value in values.items():
        text = text.replace("{{%s}}" % key, value)
    return text


def toml_array(values: list) -> str:
    return "[%s]" % ", ".join('"%s"' % v for v in values)


def copy_template(source: Path, target: Path, values: dict, report: Report) -> None:
    """Dotfiles are stored without their dot so that a template cannot act on the repository that
    ships it; the dot is restored here."""
    for path in sorted(source.rglob("*")):
        relative = path.relative_to(source)
        parts = list(relative.parts)
        parts[-1] = DOTFILES.get(parts[-1], parts[-1])
        destination = target.joinpath(*parts)
        if path.is_dir():
            if not report.dry_run:
                destination.mkdir(parents=True, exist_ok=True)
            continue
        if path.name == ".gitkeep":
            if not report.dry_run:
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(b"")
            continue
        if not report.dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(substitute(path.read_text(encoding="utf-8"), values), encoding="utf-8", newline="\n")


def git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo)] + list(args), capture_output=True, text=True)


def init_repository(repo: Path, message: str, report: Report) -> None:
    """One commit, and no remote. Where a repository is pushed is an owner's decision, and
    guessing a host is not a service."""
    if report.dry_run:
        report.did("git init + first commit in %s" % repo)
        return
    result = git(repo, "init", "-b", "main")
    if result.returncode != 0:
        git(repo, "init")
    git(repo, "add", "-A")
    committed = git(repo, "commit", "-m", message)
    if committed.returncode != 0:
        report.warn("%s: initialised but not committed — %s" % (repo.name, committed.stderr.strip().splitlines()[-1:] or "git declined"))
        return
    report.did("%s: repository initialised, one commit, no remote" % repo.name)


# ============================================================================================
# Adding a node — the one modification of an existing workshop (tree.md)
# ============================================================================================

# The folder of the framing that holds its nodes, and nothing else — the same name the lint reads
# (`tree.md`). A node under it cannot collide with the framing's own folders, which is why no node
# name is reserved any more: the list that refused `done` and `memories` lost its reason the day
# the nodes left the root.
NODES_FOLDER = "nodes"


def declare_node(text: str, node: str, declared: list, repository: bool, report: Report) -> str:
    """The node's declaration in `lint.toml`, added to the text of the file.

    ⚠ Textual and additive on purpose. `tomllib` reads and nothing in the standard library writes
    TOML; a rewrite through any serializer would drop every comment, and the comments are what
    carry the reason each threshold holds. So the file is edited as text: the `names` array of
    `[nodes]` is extended on its own line, or the section is appended; a `[nodes.<name>]` table and
    the repository's entry in `[workshop] repositories` are appended or extended the same way. What
    cannot be done that way — a `names` array spread over several lines — is refused, with the line
    to write by hand."""
    quoted = '"%s"' % node
    section = re.search(r"^\[nodes\][ \t]*$(.*?)(?=^\[|\Z)", text, re.M | re.S)
    if section:
        names = re.search(r"^names[ \t]*=[ \t]*\[(.*)\][ \t]*$", section.group(1), re.M)
        if not names:
            report.refuse(
                "[nodes] exists in lint.toml but its names = [...] does not sit on one line — add %s to it by hand."
                % quoted
            )
        inside = ", ".join('"%s"' % n for n in declared + [node])
        body = section.group(1).replace(names.group(0), "names = [%s]" % inside, 1)
        text = text[: section.start(1)] + body + text[section.end(1):]
        report.did("lint.toml: [nodes] names gains %s" % quoted)
    else:
        text = text.rstrip("\n") + (
            "\n\n# Nodes — declared, never discovered; the lint holds this list, nodes.md and the folders in step\n"
            "# (method/tree.md). A node that has measured its own thresholds overrides them in [nodes.<name>.sizes].\n"
            "[nodes]\nnames = [%s]\n" % quoted
        )
        report.did("lint.toml: [nodes] declared, names = [%s]" % quoted)

    if repository:
        repositories = re.search(r"^repositories[ \t]*=[ \t]*\[(.*)\][ \t]*$", text, re.M)
        if repositories:
            current = repositories.group(1).strip()
            extended = "repositories = [%s]" % ((current + ", " + quoted) if current else quoted)
            text = text.replace(repositories.group(0), extended, 1)
            report.did("lint.toml: [workshop] repositories gains %s" % quoted)
        else:
            report.warn("lint.toml: no single-line repositories = [...] — add %s to [workshop] repositories by hand" % quoted)
        text = text.rstrip("\n") + "\n\n[nodes.%s]\nrepository = %s\n" % (node, quoted)
        report.did("lint.toml: [nodes.%s] repository = %s" % (node, quoted))
    return text


def checked_words(config: dict, report: Report) -> dict:
    """The three words of a node's skeleton that the lint reads, taken from the workshop's own
    declaration: the status of its todo's `[SETUP]`, and the two rows of its card.

    A workshop is born with the method's English and its `lint.toml` in the same language, so the
    two agree; a node is born into a workshop that may have translated its vocabulary since, and a
    skeleton written in the template's words then fails the lint on its first run. Measured on a
    framing written in French, at the birth of every node. The prose around them stays as shipped:
    the `[SETUP]` is written to be deleted, and these three words are the ones a check reads.

    The status is the FIRST declared — the template's `lint.toml` says so beside `statuses`."""
    statuses = config.get("todo", {}).get("statuses") or ["active"]
    rows = config.get("nodes", {}).get("card_rows") or ["State", "Open when"]
    if len(rows) != 2:
        report.refuse("[nodes] card_rows must name exactly two rows, the card's state and its trigger — found %d." % len(rows))
    words = {"STATUS": statuses[0], "STATE_ROW": rows[0], "OPEN_WHEN_ROW": rows[1]}
    if (statuses[0], rows[0], rows[1]) != ("active", "State", "Open when"):
        report.note("the words the lint reads, in this workshop's vocabulary: status « %s », card rows « %s » / « %s »" % (statuses[0], rows[0], rows[1]))
    return words


def add_node(corpus: Corpus, name: str, node: str, with_repository: bool, adopt: bool, report: Report) -> int:
    """A node is added to an EXISTING workshop — the reverse of the rule that bounds creation, and
    for the same reason: the folder is inside a framing that already has a session, so no author
    other than that session is possible, and what is written is only what did not exist yet.

    `adopt` declares a node whose content is already in place — moved there from the root, or
    imported by `git subtree add`, which needs an empty prefix and so cannot follow a skeleton. The
    folder is then required instead of refused, nothing inside it is written, and only the card and
    the declaration are. Both real cases measured paid for a skeleton thrown away at once."""
    workshop = corpus.root / name
    framing = workshop / corpus.framing_name
    config_path = framing / "lint.toml"
    if not framing.is_dir() or not config_path.is_file():
        report.refuse(
            "%s is not a workshop of this corpus — no %s/ holding a lint.toml.\n"
            "        A node is added to an existing workshop, from a session of that workshop; to create a\n"
            "        workshop, drop --child." % (workshop, corpus.framing_name)
        )
    if not node or re.search(r"[\\/:*?\"<>|\s`]", node) or node.startswith((".", "_")):
        report.refuse(
            "« %s » is not usable as a node name — a folder name, not starting with a dot or an underscore." % node
        )

    node_dir = framing / NODES_FOLDER / node
    index = framing / "nodes.md"
    repository = workshop / node if with_repository else None
    if adopt:
        if not (node_dir / "atlas.md").is_file():
            report.refuse(
                "%s holds no atlas.md — --adopt declares content already in place.\n"
                "        Move or import the node's documents there first (git mv, git subtree add), then\n"
                "        run this again; to start a node from the template, drop --adopt." % node_dir
            )
    for existing in ([] if adopt else [node_dir]) + ([repository] if repository else []):
        if existing.exists():
            report.refuse(
                "%s already exists.\n"
                "        The installer adds what is not there; what is there belongs to the sessions of this\n"
                "        workshop. See method/setup/CONTRACT.md § Adding a node." % existing
            )
    config_text = config_path.read_text(encoding="utf-8")
    try:
        config = tomllib.loads(config_text)
    except tomllib.TOMLDecodeError as error:
        report.refuse("%s does not parse: %s" % (config_path, error))
    declared = list(config.get("nodes", {}).get("names", []))
    if node in declared:
        report.refuse("« %s » is already declared in [nodes] names of %s." % (node, config_path))
    if index.is_file() and re.search(r"^## `%s/`" % re.escape(node), index.read_text(encoding="utf-8"), re.M):
        report.refuse("nodes.md already carries a card for « %s »." % node)

    today = date.today().isoformat()
    values = dict(
        {"WORKSHOP": name, "NODE": node, "DATE": today,
         "STATE": ("adopted %s — fill in from its atlas" % today) if adopt else ("born %s; `[SETUP]` open" % today)},
        **checked_words(config, report),
    )
    templates = corpus.method / "templates"
    print("workshop  %s" % workshop)
    print("node      %s" % node_dir)
    print()

    if adopt:
        report.note("node %s/ adopted as it stands — nothing inside it written" % corpus.relative(node_dir))
        # `tree.md`: a node's atlas says in its header that it is a node of this root, so a file opened
        # on its own says where it belongs. Content brought from elsewhere was written as a root, and
        # the header's wording is the workshop's language — so the root's name is what is looked for.
        header = "\n".join((node_dir / "atlas.md").read_text(encoding="utf-8").splitlines()[:10])
        if name not in header:
            report.warn("%s/atlas.md: its header does not name %s — say it is a node of that root (tree.md)"
                        % (corpus.relative(node_dir), name))
    else:
        copy_template(templates / "node", node_dir, values, report)
        report.did("node %s/ — atlas, todo, handoff, done/, _planning/" % corpus.relative(node_dir))

    card = substitute((templates / "nodes" / "card.md").read_text(encoding="utf-8"), values)
    if index.is_file():
        rendered = index.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + card
        report.did("nodes.md: card « %s/ » appended — fill in what it is, its state, when to open it" % node)
    else:
        rendered = substitute((templates / "nodes" / "nodes.md").read_text(encoding="utf-8"), values) + "\n" + card
        report.did("nodes.md: created with the first card, « %s/ »" % node)
    if not report.dry_run:
        index.write_text(rendered, encoding="utf-8", newline="\n")

    config_text = declare_node(config_text, node, declared, with_repository, report)
    if not report.dry_run:
        config_path.write_text(config_text, encoding="utf-8", newline="\n")

    if repository:
        if not report.dry_run:
            repository.mkdir(parents=True, exist_ok=True)
        copy_template(templates / "repo", repository, values, report)
        copy_template(templates / "code-repo", repository, dict(values, REPOSITORY=repository.name), report)
        report.did("repository %s/" % repository.name)
        init_repository(repository, "setup: %s — repository skeleton" % repository.name, report)

    print()
    print("Nothing was committed in %s/: this session commits its own framing, at the close." % corpus.framing_name)
    if repository:
        # ⚠ Printed, never written. Adding a folder to an existing wiring is a change, and a wiring is
        # changed last, after the handover — rewriting it while the session runs can end the session
        # (`bootstrap.md` § *Changing a wiring, and from where*).
        conventions = Conventions(corpus, report)
        entry = {"name": conventions.label(repository.name), "path": corpus.relative(repository)}
        print("Add this folder to %s.code-workspace — last, after the handover, never mid-session:" % name)
        print()
        print(json.dumps(entry, indent=2, ensure_ascii=False))
    return 0


# ============================================================================================
# Main
# ============================================================================================


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a workshop, and stop there.")
    parser.add_argument("name", help="the workshop's name — it names the folder and the wiring file alike")
    parser.add_argument("--repos", nargs="*", default=[], help="code repositories to create inside it, each initialised")
    parser.add_argument("--child", default=None, metavar="NODE",
                        help="add a node of that name to the EXISTING workshop <Name>, from a session of it (tree.md)")
    parser.add_argument("--repo", action="store_true", help="with --child: also create the node's code repository, named after it")
    parser.add_argument("--adopt", action="store_true",
                        help="with --child: the node's documents are already under nodes/<NODE>/ — moved or imported; "
                             "write only its card and its declaration")
    parser.add_argument("--from", dest="origin", default=None,
                        help="framing folder of the workshop you are in (default: the current folder, "
                             "or the meta level when the root holds no workshop yet)")
    parser.add_argument("--dry-run", action="store_true", help="report what would be written, write nothing")
    args = parser.parse_args()

    report = Report(args.dry_run)
    setup_dir = Path(__file__).resolve().parent

    # An origin that was given and does not resolve is a mistake to report, never a reason to fall
    # back: day zero is a state of the disk — no workshop to learn from — and silently treating a
    # mistyped path as one would rebuild from templates what an existing workshop already declares.
    corpus = Corpus.from_framing(Path(args.origin if args.origin is not None else ".").resolve(), report)
    if corpus is None:
        if args.origin is not None:
            report.refuse(
                "%s is not the framing folder of a workshop whose corpus resolves — expected a folder whose\n"
                "        grandparent holds a meta level (method/organization.md plus instance/)." % Path(args.origin).resolve()
            )
        corpus = Corpus.day_zero(setup_dir, report)

    # ⚠ Guards the ordinary path only: on day zero the meta level is derived from this very script,
    # so the comparison is true by construction. What replaces it there is in `Corpus.day_zero`.
    if corpus.method.resolve() != setup_dir.parent.resolve():
        report.refuse(
            "this script lives under %s but the corpus resolves its method to %s.\n"
            "        Run the installed one. A new workshop is wired to the received copy, so creating it with a\n"
            "        script from anywhere else would wire it to files it will never read — and on the machine\n"
            "        where the method is written, the working copy is exactly that anywhere else."
            % (setup_dir.parent, corpus.method)
        )

    name = args.name.strip()
    if not name or re.search(r"[\\/:*?\"<>|]", name):
        report.refuse("« %s » is not usable as a folder name" % args.name)

    if args.child is not None:
        if args.repos:
            report.refuse("--child takes --repo, not --repos: a node has at most one repository, named after it.")
        if args.adopt and args.repo:
            report.refuse(
                "--adopt takes no --repo: it writes nothing but a card and a declaration. A repository the\n"
                "        node already has is declared by hand — [nodes.<name>] repository, and its entry in\n"
                "        [workshop] repositories (method/setup/CONTRACT.md § Adding a node)."
            )
        return add_node(corpus, name, args.child.strip(), args.repo, args.adopt, report)
    if args.adopt:
        report.refuse("--adopt goes with --child: it declares a node whose content is already in place.")
    if args.repo:
        report.refuse("--repo goes with --child; a workshop's repositories are given with --repos.")

    # ⚠ The one name the mailbox cannot carry. Case-folded, because where the file system folds
    # case the address and the readme are one file, and the workshop then receives nothing without
    # a sound. Refused here rather than only by the lint because this is where the name is chosen.
    if name.casefold() == "readme":
        report.refuse(
            "« %s » collides with the mailbox's own readme.\n"
            "        instance/messages/ holds one file per workshop, named after it, plus the readme the\n"
            "        method ships there — so this workshop's findings would be delivered to nobody. Any\n"
            "        other name works. See method/tracking.md § Work found for another workshop."
            % args.name
        )

    workshop = corpus.root / name
    wiring_file = corpus.root / ("%s.code-workspace" % name)
    for existing in (workshop, wiring_file):
        if existing.exists():
            report.refuse(
                "%s already exists.\n"
                "        Creating a wiring is a right; changing one is not, and it belongs to a session of that\n"
                "        workshop. See method/setup/CONTRACT.md." % existing
            )

    framing = workshop / corpus.framing_name
    repos = [workshop / repo for repo in args.repos]
    version = (corpus.method / "VERSION").read_text(encoding="utf-8").strip() if (corpus.method / "VERSION").is_file() else "unknown"

    values = {
        "WORKSHOP": name,
        "DATE": date.today().isoformat(),
        "METHOD_VERSION": version,
        "REPOSITORIES": toml_array([corpus.framing_name] + [r.name for r in repos]),
        "INSTANCE_FILES": toml_array(instance_files(corpus, report)),
    }

    print("workshop  %s" % workshop)
    print("method    %s" % corpus.method)
    print("instance  %s" % corpus.instance)
    print()

    templates = corpus.method / "templates"
    copy_template(templates / "workshop" / "_workspace", framing, values, report)
    copy_template(templates / "repo", framing, values, report)
    report.did("framing folder %s/ — atlas, todo, handoff, done/, _planning/, lint.toml" % corpus.relative(framing))
    init_repository(framing, "setup: %s — framing skeleton, created from the method installer" % name, report)

    for repo in repos:
        if not args.dry_run:
            repo.mkdir(parents=True, exist_ok=True)
        # `repo/` is what every repository gets, the framing included; `code-repo/` is what only
        # code gets. ⚠ Neither carries a src/tests/docs skeleton: `organization.md` says the method
        # says nothing about a repository's internals, and the two example repositories in the
        # readme are laid out differently on purpose.
        copy_template(templates / "repo", repo, values, report)
        copy_template(templates / "code-repo", repo, dict(values, REPOSITORY=repo.name), report)
        report.did("repository %s/" % repo.name)
        init_repository(repo, "setup: %s — repository skeleton" % repo.name, report)

    conventions = Conventions(corpus, report)
    wiring = build_wiring(corpus, conventions, name, framing, repos)
    rendered = json.dumps(wiring, indent=2, ensure_ascii=False) + "\n"
    if not args.dry_run:
        wiring_file.write_text(rendered, encoding="utf-8", newline="\n")
    report.did("editor wiring %s — %d folder(s)" % (wiring_file.name, len(wiring["folders"])))
    for line in conventions.describe():
        report.note("read from the corpus: %s" % line)
    if args.dry_run:
        # The wiring is the one artefact worth reading before it is written: it is what an agent
        # will and will not reach, and a wrong path there breaks nothing visible.
        print()
        print(rendered, end="")

    print()
    print("Open « %s » to work in this workshop." % wiring_file.name)
    if conventions.ok:
        # Tool-specific, and deliberately printed rather than written into the method: a wiring
        # opened for the first time is untrusted, and an editor that answers by disabling its
        # extensions looks exactly like an editor that lost them.
        print("It has never been opened, so the editor may hold it in restricted mode until you")
        print("trust it — extensions stay disabled meanwhile, and none of them were uninstalled.")
    print("Nothing was written outside it. Whether this session's handoff mentions the creation is")
    print("yours to decide, in your own words — the installer does not write in a parent workshop.")
    if repos:
        print()
        print("Folder labels for the repositories are the folder names; rename them in the wiring if")
        print("this corpus words them differently.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
