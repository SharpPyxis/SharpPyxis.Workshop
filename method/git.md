# Git — repositories, boundaries, publication

> **Read when** creating a repository, writing or changing a `.gitignore`, deciding whether a
> file should be tracked, or preparing a publication.
> **Do not read** to commit normally — the two frequent rules, message language and honest
> scope, are in the map (`organization.md` § *Commits*).

---

## Creating a repository

Two files at creation, every time, plus a global `core.autocrlf=false` — each covers a hole the
others leave, and without them a clone on another platform rewrites every line:

- **`.gitattributes`** with `* text=auto eol=lf`, so the checkout writes LF whatever the cloner's
  configuration. Command scripts that require CRLF are the exception and are listed explicitly.
- **`.editorconfig`** with `end_of_line = lf`, respected by editors for new files.

## A framing folder is a repository

A `_workspace/` MUST be versioned: the method delegates the factual record to the `git log`. The
handoff, the atlas and the todo never say what changed and when; without the history, one of them
grows back into a journal.

- It is a repository **of its own**, never a folder inside a code repository: otherwise the framing
  rides along in code commits and is invisible from a sibling repository.
- **One repository for the whole framing, nodes included** (`tree.md`): a decision that touches the
  trunk and three nodes is one commit. A commit that touches a node **names it** in its message, the
  way a message names a `[TAG]` — `billing: …`; one spanning several nodes names them all. A node's
  code repository is a repository of the workshop like any other.
- ⚠ **A remote is optional; keeping it private is not.** Whether and where a framing is pushed is
  the owner's decision. If it goes anywhere, it goes somewhere private: a framing carries names,
  decisions and session context. A `_workspace/` is never published (`organization.md` § *Never*),
  this method's own included.
- ⚠ A remote is a **backup**, not the tracking. A framing without one works as well, unbacked — and
  its todo says so.

## The `.gitignore` is authoritative

It decides the versioned / local boundary; the name of a folder does not. A folder called `local/` is
not excluded unless this file says so.

**Every entry, or group of entries, says why it is ignored**: secret, build artefact, local tooling,
machine configuration. A readable `.gitignore` prevents case-by-case judgement, by a human as much as
by an agent.

### The criterion is "can this rule be wrong?"

An unanchored ignore rule is a decision taken in advance about cases nobody has seen. **A file wrongly
ignored is invisible; a file wrongly tracked is obvious at once.** A dependency directory nobody would
ever version is safe unanchored; a name as common as `dist/` is not — one, written for a stack the
repository did not use, silently dropped a vendored library from every clone.

A rule that protects nothing is deleted rather than anchored. When its case arrives, it arrives with
its own rule, anchored to its own folder.

## Publication

### A boundary drawn by structure, not by a rule

Private content MUST NOT sit inside a published tree, **not even ignored**. An ignore entry holds as
long as the rule is respected; what is not in the tree cannot be pushed, whatever is typed. The
declared version is lost:

- by `git clean -xdf`, which deletes ignored content — a nested repository and its history included;
- by one edited line in the `.gitignore`, with no signal;
- in silence: `git status` never shows what changes under an ignored path.

One level up, **visibility is safer carried by the host than by a setting**: public and private
repositories on separate hosts cannot be confused by a toggle. Vigilance wears out; a separation does
not.

### Untracking does not erase history

`git rm --cached` removes a file from tracking, **not from the history**: whoever clones gets it. The
fix is to restart or rewrite the history, and its cost grows with every commit; **after the first push
it is permanent.** A repository meant for publication is checked *before its first push*.

### The commit header is a public surface too

Every commit carries an author name and address, published with it. Set the identity **local to the
repository** — a no-reply address where the host provides one — and, where the host offers it, the
setting that makes a push **fail** when it would expose a real address: a local identity protects one
repository, and the next inherits the global default.

### Publication files

A repository meant for publication carries a readme, a license, and a notice of the third-party
components it redistributes with their licenses. **Coherence is checked at commit time, not at release
time**: the commit that adds a dependency updates the notices, and a notable change of surface
re-reads the readme. A missing file is created, not deferred.

### The private-to-public pass

Opening a repository is a **dedicated pass**: review the `.gitignore`, the tracked content, the
history and the commit identities, and decide what must not become public. Deciding it file by file,
over months, is how something is missed.
