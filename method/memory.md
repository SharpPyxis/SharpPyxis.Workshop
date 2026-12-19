# Memory — a tool's private store versus shared memory

> **Read when** deciding where a fact should be stored, or wiring a second tool or surface to
> a workshop.
> **Do not read** to write a handoff — that is `tracking.md`.
>
> ⚠ Its unconditional half is in `organization.md` § *Precedence*, which no trigger can carry: a
> memory that answers first is what stops the question from being asked.

---

## Two systems, and only one of them is authoritative

| | Private store | Shared memory |
| --- | --- | --- |
| Where | Inside the tool, keyed by the session's root directory | `_workspace/memories/` |
| Read by | That tool only | Every agent, every surface, and a human |
| Partitioned by workshop | **No** — by root directory, which is not the same thing | **Yes**, by construction |
| Role | Recall cache, tool-specific | **Durable source of truth** |

What matters is not privacy but **reach**: a fact useful to one tool and invisible to the next is
rediscovered, contradicted, or lost.

## The rule

- **Durable, shareable, workshop-scoped → `_workspace/memories/`**, beside the atlas, the todo and
  the handoff: portable, readable by any tool, versioned with the framing.
- **A tool's private store is a disposable session cache.** A source of truth MUST NOT live there.

⚠ A private store keyed by the session's **root directory** is not partitioned by workshop: every
workshop opened from the same first folder shares one key, and what is written there is recalled
while working on something else. If such a store is used at all:

- every entry MUST name the workshop it belongs to, and MUST NOT be applied to another without
  re-verification against that workshop's own files;
- an entry is a **dated observation, not a living fact**: confront it with the code before asserting
  it.

## Structure of the shared memory

| | |
| --- | --- |
| `memories/handoff.md` | Volatile inter-session context — life cycle in `tracking.md` |
| `memories/atlas.draft.md`, `memories/todo.draft.md` | What the session will write in the atlas and the todo, folded in at the close — `tracking.md` § *Drafts* |
| `memories/shared/` | Stable facts useful across several sessions, with an index |
| `memories/sessions/` | Dated notes, when a local convention needs them |

Notes are short, factual and reusable; they do not duplicate the atlas or the todo. The relevant ones
are re-read at the start of a session or before significant work.

⚠ A file of `memories/shared/` MUST be reachable from its index: a memory no index names is read by
nobody.

## Sharing a workshop with another surface

Sharing does not go through a tool's private store, which is empty on every new surface. It goes
through `_workspace/`: point the other surface at the workshop's folder, and it reads the framing
natively.

⚠ Context **pasted** into a tool's own project settings drifts from the repository the moment either
changes. Point at the versioned files instead of copying them.
