# Backup contract — what a root cannot get back from its remotes

> **Read when** setting up the recovery backup, changing what it holds, restoring a root from it,
> or reimplementing the tool.
> **Do not read** during ordinary work: the close keeps the backup up to date, and the map says when
> it is missing.

This file is the portable part. It states **what** the recovery backup holds, when it is updated,
and what a restoration promises. `workshop-backup.py` is one implementation of it — the reference
one, with `restore.md` beside it.

---

## Why it exists

A root of workshops **cannot live in a synchronized folder**: git and a synchronization client
rewriting the same files is a conflict waiting to happen. So the one folder holding a developer's
work under this method is, by nature, outside the backup that covers everything else on the machine.

The repositories are saved by their remotes. What is not:

- **the tree** — which workshops, which repositories, where;
- **the addresses** of those repositories;
- **everything outside a repository** — the files at the root, the editor wirings among them, the
  folders that are no repository, and what git ignores without its being regenerable: local
  notes, keys, data;
- **the commits no remote has yet** — work committed and not pushed, and any repository with no
  remote at all, such as a framing just created.

The recovery backup is **that, and nothing else**: everything git does not save. It is not a copy
of the repositories, and it is not the external copy either. The method keeps a folder up to date;
**putting that folder somewhere safe is the developer's own tool** — a synchronized folder, a backup
they already run. The method does not reach for it, configure it, or depend on it.

## The backup folder

**Anywhere the developer chooses**, declared in the instance by `backup.toml`:

```toml
# Where the recovery backup is kept up to date. Copying it off this machine is yours to arrange.
destination = "D:/Sync/workshop-backup"
# Paths under the root that regenerate, beyond the method's defaults.
exclude = ["Tools/cache"]
```

The file is declared in the instance's index like any other — the method fixes its name, as it fixes
the name of the mailbox folder, because a tool has to find it without reading prose.

⚠ **The folder is sensitive.** It holds what git ignores, and git ignores keys and environment files
before anything else. It is never shared and never published; the developer who keeps it in a
synchronized folder keeps it in a private one.

It holds:

```text
<backup>/
├── restore.md        the entry point: "read restore.md", and it does the rest
├── workshop-backup.py  the script restore.md runs — copied here, because the method is not on disk yet
├── manifest.json     the tree, the addresses, the local identities, the date of the last update
├── files/            everything outside a repository, mirroring the root, without any .git
├── bundles/          one file per repository holding commits no remote has
└── restore-pending.json  only while a restoration from this folder is incomplete
```

## What is saved

**The manifest.** The root's original location; then every folder under it that is a repository —
its path from the root, its remotes, its current branch, and its git identity **when it sets one
locally**, which a clone does not bring back. The meta level is one of them when it is a repository,
and its content is saved as files when it is not.

**Everything outside a repository, minus what regenerates.** Every file under the root that git does
not track: the files at the root, every folder that is no repository, and inside a repository the
untracked and the ignored files alike. What regenerates is excluded: by default `.git/`, `bin/`,
`obj/`, `node_modules/`, `.vs/`, `artifacts/`, `__pycache__/`; beyond that, the root's own exclusions
in `backup.toml`, and a workshop's in its `lint.toml`, under `[backup] exclude`, as paths from the
workshop folder — what regenerates inside a workshop is that workshop's to say.

⚠ **Exclusion, not inclusion, and the report gives the size.** It is `git.md`'s asymmetry read the
other way: a file left out by mistake is invisible until the day it is needed, a file copied for
nothing shows in a number. The update reports the size saved per workshop, so that what grows is
seen and either kept or declared.

**The commits no remote has.** For each repository, `git bundle create <file> --branches --not
--remotes`: every local branch, minus what the remote-tracking references already hold. A repository
with no remote is bundled whole. A repository with nothing to save produces no bundle — git refuses
an empty one — and its previous bundle is deleted.

**`restore.md` and the script, copied at every update.** At the moment of a restoration the method
is not on the disk: it is in one of the repositories to clone. The entry point has to stand alone,
and copying it each time keeps it in step with the method that wrote the backup.

**What is not saved**, and the backup says so rather than leaving it to be found:

- what a remote already holds — that is the remote's job;
- **anything outside the root** — the agent's configuration and memory, the global git
  configuration: those are the developer's tools;
- **the stash**. A bundle can carry only its latest entry, and saving part of it would be a promise
  the restoration cannot keep. A stash is a draft; finish it or commit it.

## When it is updated

**At the close of every session, of any workshop, over the whole root** — `tracking.md`
§ *Closing a session*. One workshop closing refreshes everyone's backup; it is incremental, so it
costs seconds, and a close that was skipped is caught by the next one. The folder is a **mirror**:
what is deleted from the root is deleted from the backup, or a restoration would bring it back.
Recovering from a mistaken deletion is the external copy's history, not this one's.

**At the start of every session, its presence is checked** — `organization.md` § *Step 0*: an
instance that declares no backup is said in a sentence, the backup is **offered**, and the session
waits for the answer, as for a missing instance. On a new machine the onboarding interview asks the
question last, so the first session makes one offer, not two.

**Accepted, the setup is three gestures**: write `backup.toml` with the destination the developer
named, declare it in the instance's index, and run the update once —
`py -3 -B <meta>/method/backup/workshop-backup.py update` — so that the first close is
not the first backup, and a destination that cannot be written to says so now.

**At the close, the lint checks it**: `backup.toml` declared, its destination reachable, the last
update less than a week old. A `WARN`, never a `FAIL` — a missing backup does not make a framing wrong. The map's
sentence is the rule; the check is the mechanism, since a rule read at start-up loses to the
concrete case hours later.

## Restoring

The developer gets the backup folder back by their own means, opens a session on it, and says:
*"read restore.md"*.

1. **Where does the root go?** The original location is the default; the developer decides.
2. **What is missing to restore?** git, Python 3.11, and an authentication to each host the
   manifest names. They are checked, and what is missing is **offered**, never installed unasked.
   The check asks every remote for an answer, and git's own sign-in opens then: **that is the
   moment to sign in**, before the clones, rather than finding a root with repositories missing.
   ⚠ The authentication is the developer's to give: an agent cannot sign in for them.
3. **The script restores**, and it is creation, so the installer's rule applies: it **writes only
   what does not exist**. Each repository is cloned where the manifest places it, the shallowest
   first; a target that is already that repository — the same remotes — is left as it is, any
   other target that is not empty is refused, never merged. The files outside repositories are
   copied where they are absent, and **held back** under a repository that did not come back, whose
   folder they would otherwise fill. The local identities are set again.
4. **Then the bundles**: verified, fetched into references of their own (`refs/backup/*`), and
   applied **by fast-forward only**, the references deleted once applied. If a remote moved in the
   meantime — pushed from another machine — the fast-forward fails: the script says so, leaves the
   references in place, and forces nothing. A repository with no remote is initialised, then
   filled from its bundle.
5. **The lint of every workshop**, and a report: what came back, what did not, and why; and per
   branch, the commits no remote has, which are on that machine and in the backup only. A root
   restored elsewhere than it was also gets the list of its files, tracked or not, that still name
   the former location — listed, never rewritten. An editor wiring among them fails the lint of
   every workshop, and the report says so.

**Running it again is how a failure is retried**: what is there is left alone, and a bundle already
applied is a no-op.

⚠ **Until a restoration completes, the update refuses to run.** The backup is a mirror: updated over
a half-restored root, it would delete what did not come back. The restoration writes
`restore-pending.json` in the backup folder before anything else, lists in it what is missing, and
removes it only when nothing is; the update stops while it is there. Deleting it by hand is how the
developer gives up for good what it lists.

## Levels

The implementation reports what it did, one line per artefact, and exits non-zero on refusal. A
refusal is a normal outcome: every one in this contract exists because the alternative is a root
silently different from the one that was saved.

An entry the update cannot copy or remove is a **warning**, not a refusal: the pass goes on, and the
bundles and the manifest are still written, since they matter more than one file of the mirror. The
next pass tries again. ⚠ **A read-only attribute is not a reason to fail.** A synchronization client
may set it on every folder it holds, and Windows then refuses to delete a folder even when it is empty.
The update clears the attribute before it overwrites or deletes anything in the backup.
