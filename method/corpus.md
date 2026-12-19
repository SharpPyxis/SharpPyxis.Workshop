# Corpus — writing a trigger, and cutting a set of files by it

> **Read when** adding a file to a corpus read by trigger, splitting, merging or renaming one, or
> writing in the map, the instance's `profile.md` or its `index.md`. The instance is the usual case;
> this method's own files are the other.
> **Do not read** to *use* such a corpus — its index already says when each file is read; nor to
> write in a framing document, which is `tracking.md`.

---

## A trigger is a situation, not a subject

A subject is a shelf: *SQL*, *C#*, *the frontend*. A situation is a moment in a task: *writing a
migration*, *designing a schema*, *laying out a screen*. The question an index answers is **"do I
need this, now, for what I am about to do?"**

A trigger MUST be decidable before the file is opened. A trigger that needs the file read to know
whether it applied is a title.

```text
✗  sql-conventions.md      Database conventions
✓  data.modeling.md        Designing or changing a schema, whatever the engine
✓  data.postgresql.md      Writing PostgreSQL — DDL, a migration, a query
```

Someone about to write a `select` cannot tell whether the first line is meant for them: they read it
for nothing, or skip what they needed.

## Say what it excludes

A trigger SHOULD carry a *do not read*: without it, a file is read defensively, which is the same as
read always.

```text
Read when: writing or changing a web interface — components, layout, styles.
Do not read for a pure C#, SQL, documentation or organisation session: it adds
nothing there and costs context.
```

## One file, one trigger

**Two subjects always read together are one file. One subject read in two distinct situations is two
files.** *Designing a schema* and *writing the DDL for a given engine* are two moments — two files;
*responsive layout* and *container fluidity* are never needed apart — one file.

⚠ **Do not file by conceptual generality.** A portable rule — independent of the language, the
engine, the framework — earns a file only when its own, **wider** trigger can be named: *"writing
application code, in any language"* is one; *"patterns"* is not. A file no situation opens is dead,
however true its contents.

## ⚠ A section's trigger can be wider than its file's

No index catches it, and the file looks coherent from the inside. A section on **monetary rounding**
in a file triggered by *writing C#* binds the SQL that computes the same totals, and is unreachable
from it. **When adding a section, read its own trigger, not its file's.** If they differ, the section
is in the wrong file, or is a file.

## The name says *what*, the index says *when*

Flat, prefixed names; folders only once a prefix passes four or five files. The index is what is
read, not the tree; the 1:1 correspondence between index and files is what keeps a file visible.

```text
data.modeling.md   data.postgresql.md   data.sqlserver.md
code.patterns.md   code.csharp.md       code.persistence.md
ui.responsive.md   ui.wording.md
```

These illustrate the shape: what fills the slot, and what it is called, is the instance's.

## The index is the last gesture, and it is not optional

A new file, a split or a rename is **not finished until the index of its own corpus says so**, in the
same session: an index updated later is updated never.

- the **instance** declares its own files in `instance/index.md`;
- the **method** declares its own in `organization.md` § *Index of the method, by trigger*.

⚠ **Both directions fail.** A file no index names is read by nobody; an index line no file answers
declares what does not exist.

## Every file restates its own trigger

The index says when each file is read, and each file says it again in its header.

- **The header is the authority; the index line is a copy**, held in step by the lint.
- **A file opened for the wrong reason says so on its first lines**, and its *do not read* says what
  not to apply.
- ⚠ **The header saves no context**: an opened file is paid in full. It earns its place by what it
  prevents; the index, read in place of the files, is what saves the budget.

## A first index, and what it looks like later

Day one, after `onboarding.md`, the index declares nothing, and that is a correct index:

```markdown
# Index of the instance

The owner's files, and when each is read. To add a file, or a line here: `method/corpus.md`.

| File | Read only when |
| --- | --- |

*(nothing yet — a file is written the first time its absence is felt)*
```

Later it is the same table, longer. Every addition declares its trigger **in the same gesture** as the
file itself.

## A file read at every start

The map, the instance's `profile.md` and its `index.md` are read at every session start, in every
workshop, and paid for each time. In them:

- a rule MUST be stated, never the history of the decision that made it — that is in the `git log`;
- a fact MUST NOT be dated, unless the date is part of the rule;
- a reason MAY stay, in one clause, where the rule would be overridden without it;
- an index line MUST say when the file is read, never what it holds;
- the index MUST NOT declare a name the method fixes — `profile.md`, `index.md`, `messages/`,
  `backup.toml`, a readme.

The lint reports what they weigh.

## ⚠ Splitting a corpus rewrites every citation

`organization.md` § *Cite by identity* protects against a corpus that **moves**, not one that is
**cut**: in a flat corpus the file name *is* the identity, so every cross-reference breaks at once —
and so does anything outside the corpus that named a file. Count that cost before starting, and check
what cites the corpus from outside before renaming anything inside it.

⚠ **Including the citations that name no file.** A cut turns references inside a file into references
across files, and a search for names cannot find them: *"see § Nullability"*, in an example that
leaves for another file; *"skip § Book theme"*, in a header whose section becomes a file. Read the
**pointers**, not only the names.
