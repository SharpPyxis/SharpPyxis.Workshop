# Restoring a root of workshops from this folder

> **Read this when** a session was opened on this folder to get a root of workshops back — after a
> crash, on a new machine. It is the whole entry point: the method that wrote this folder is not on
> the disk yet, it is in one of the repositories to clone.
>
> Answer the developer in the language they wrote to you in. They may not be a specialist: say what
> each step does in plain words before running it.

---

## What this folder is

A **recovery backup**: everything git does not save of a root of workshops — which repositories,
where, and their addresses (`manifest.json`); the files no repository holds (`files/`); the commits no
remote had yet (`bundles/`). The repositories themselves come back from their remotes.

⚠ **`files/` holds what git ignores, keys and environment files included.** Read in it only what a
step below asks for, and quote nothing from it.

⚠ **Nothing in this folder is deleted or edited**, except `restore-pending.json` in the one case
§ 5 names. This folder is the only copy until the restoration is complete.

## 1. Where the root goes

Read `root` and `updated` in `manifest.json`. Tell the developer when the backup was last updated,
and ask where the root should go — **the former location is the default**. Wait for the answer.

## 2. What the restoration needs

- **Python 3.11 or later**: `py -3 --version` on Windows, `python3 --version` elsewhere. Missing or
  older, **offer** the install and wait for a yes — `winget install --id Python.Python.3.13 -e`,
  `brew install python@3.13`, `sudo apt install python3`;
- **git**: the script checks it, and names the install command if it is missing. Same rule: offered,
  never installed unasked.

Then the check, from this folder — `py -3` on Windows, `python3` elsewhere:

```text
py -3 -B workshop-backup.py restore --root "<the folder chosen>" --dry-run
```

⚠ **Tell the developer first that sign-in windows may open**, one per account on each host
(GitHub, Azure DevOps…), and that this is the moment to sign in. You cannot sign in for them. A
remote reported as not answering after that is either an account they still have to sign in to, or
an address that no longer exists: ask which, and do not go on until they have decided — the
restoration will record that repository as missing.

The check writes nothing. It ends with the plan: each repository and where it comes from, the
bundles, the files.

## 3. The restoration

```text
py -3 -B workshop-backup.py restore --root "<the folder chosen>"
```

It **writes only what does not exist**: a repository is cloned where its folder is absent or empty;
a folder that is already that same repository is left as it is (`already there`); any other folder
in the way is refused, never merged. The files are copied where they are absent. Then the commits
no remote had, then the lint of every workshop.

Running it again is safe, and it is how anything that failed is retried.

## 4. Reading the report

- **`[miss ]`** — something did not come back. Explain each to the developer:
  - *not cloned* — usually the sign-in of § 2; once it is fixed, run § 3 again;
  - *the folder exists and is not this repository* — something is already in the way; the developer
    decides what to do with it, you move nothing;
  - *moved on the remote since the backup* — the branch was pushed to from elsewhere after this
    backup. The backup's commits are kept in `refs/backup/<branch>` of that repository. Offer to
    merge them with the developer, never to force anything; then run § 3 again;
  - *held back* — inside a repository that did not come back; it follows when that one does.
- **The files that name the former root** — listed when the root moved. Go through them with the
  developer: an editor wiring (a `.code-workspace`) usually needs the new path, a note usually not.
- **`[lint ]`** — one line per workshop. A `FAIL` is said, not repaired here: it is that workshop's
  next session that deals with it.

## 5. When it is complete

The script says **`Complete.`** and removes `restore-pending.json`. Until then that file stays, and
the backup update refuses to run: the backup is a mirror, and mirroring a half-restored root would
delete from it what did not come back.

⚠ If something listed there is **given up for good** — a repository nobody needs any more — the
developer may say so, and then, only then, delete `restore-pending.json`.

## 6. Afterwards

The method is on the disk again, in the meta level the manifest names (`meta`, under the root). Tell
the developer:

- each workshop is opened as before — usually from the `.code-workspace` files at the root;
- from now on, sessions start from that meta level's `method/organization.md`, and this file is
  done with;
- the backup goes on being updated where the instance's `backup.toml` says. If this folder was
  moved to get here, that line names the old place: offer to correct it.
