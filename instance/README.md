# instance/ — the half you write

This folder ships **empty**. In your copy of this repository it holds your own corpus, and the
method reads it from step 0 of every session.

> **The method declares slots; the instance fills them.** *That there is a corpus of transverse
> technical conventions, read on demand before writing that kind of code* is method. What that
> corpus says is instance.

## You do not have to write the first one alone

Nothing works before this folder has a `profile.md` and an `index.md` — so the first session that
finds them missing **offers to build them with you**: a handful of questions
about your language, your register and how you work, and it writes both. Say yes, or say later
and it carries on without them, telling you so rather than guessing.

It offers and waits. A session you opened to do something else is not taken over by this.

## What goes here

| | |
| --- | --- |
| `profile.md` | **Named by the method.** Who you are and how you want to be addressed — the language to answer in, the register, whether you work alone. Read before an agent writes a single line of prose, acknowledgement included. |
| `index.md` | **Named by the method.** Your own files and, for each, *when* it is read. It never declares a name the method fixes. |
| `messages/` | **Named by the method.** What a session found for a workshop it was not in, waiting for a session of that workshop to read it and delete it. It ships holding nothing; its own readme says how it works. |
| `backup.toml` | **Named by the method**, once you set up the recovery backup: where it is kept. |
| Your technical conventions | One file per **situation of work**, not per shelf: writing C#, designing a schema, writing an interface. Each declares its own trigger, and `index.md` names it. |
| Your notebooks | Backlogs, dated observations, anything transverse to every workshop and belonging to none. |

## Writing the index

The index answers one question: **"do I need this, now, for what I am about to do?"** A line names a
situation of work, decidable before the file is opened — never a shelf, never a summary of the file.

| | |
| --- | --- |
| ✗ | `sql-conventions.md` — *Database conventions* |
| ✓ | `data.modeling.md` — *Designing or changing a schema, whatever the engine* |

⚠ **A file that `index.md` does not name is read by nobody.** Adding a file and declaring it are one
gesture.

The rest — what a line excludes, where to cut, what a file read at every start may hold — is the
method's `corpus.md`, which an agent reads whenever it writes here. The examples show the shape; what
your corpus holds, and what its files are called, is yours.

## Nothing here travels back

This folder is filled in a copy, and a copy is downstream. Updating the method means copying a
newer `method/` over yours — **never** this folder, which is the one thing an update must leave
alone. There is no push and no remote toward the published repository, so no command can send
what you wrote here anywhere.

⚠ This readme is an exception to the index rule above — with the one in `messages/`, and those two
only: both are addressed to you, on the day you open the folder, and neither is part of what an
agent reads. Delete them once your `index.md` exists, or keep them — nothing depends on either way.
