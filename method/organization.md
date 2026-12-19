# Organization — the map

The single entry point of the method; everything else is reached from here. It is read at every
session start, so it stays short. MUST, MUST NOT, SHOULD and MAY are used as in RFC 2119.

---

## Step 0 — read the instance, before producing anything

> Read `instance/profile.md` and `instance/index.md` **before writing a single line of prose**,
> acknowledgement included.

`profile.md` declares who is being worked with and how to address them — the language to answer
in, the register, whether the person works alone or in a team. That decides the first sentence, so
it cannot be read after it. `index.md` declares the owner's other files and when each is read. The
method fixes these names, never their content.

If there is no instance, or it holds no `profile.md`, read `onboarding.md`. It offers; it MUST NOT
take over the session.

⚠ This section and the next are the only ones read without a trigger.

## Precedence — what you already remember does not decide here

A memory of your own — a private store, a project note, a fact recalled from an earlier session — is
overridden by the corpus. Where the two disagree, re-verify against the files. Write nothing durable
into it: such a store is keyed by the session's root, not by workshop. `memory.md` has the rest.

⚠ This cannot sit behind a trigger: a memory that answers first is what stops the question from
being asked.

## Vocabulary

| Term | Meaning |
| --- | --- |
| **workshop** | A unit of work that owns one framing. It may hold one product across several repositories, or a single library. |
| **`_workspace/`** | The folder holding a workshop's framing documents. One per workshop, outside every code repository. |
| **project** | Its ordinary technical meaning — a `.csproj`, an npm package. Not a workshop. |
| **instance** | One owner's profile, transverse conventions and notebooks. Private, never part of the method. |
| **node** | One part of a workshop, with a framing of its own in `_workspace/nodes/`. It changes what a session reads and writes: `tree.md`. |
| **trunk** | In a workshop with nodes, `_workspace/` minus its nodes: what every session reads. |

Two sets with independent framing are two workshops. A workshop MAY hold several repositories, as
long as they serve one framing.

`_workspace/` MUST NOT be renamed, even though the vocabulary no longer matches it.

## Layout

```ebnf
(* ISO 14977. A folder's production lists what the method requires in it; it MAY hold more,
   and order is not significant. "x/" is a folder, "x.md" a file, ? ? a name the owner chooses. *)

root       = meta , { workshop } ;                  (* not a repository; nothing read from it *)
meta       = ? any name ? , "/" ,                   (* one per machine; private in full *)
             "method/" , instance , [ "sample/" ] ;
instance   = "instance/" , "profile.md" , "index.md" , "messages/" , [ "backup.toml" ] ,
             { ? owner's file ? } ;                 (* index.md declares the owner's files only *)
workshop   = ? workshop name ? , "/" ,              (* owns exactly one framing *)
             { repository } , framing ;
repository = ? repository name ? , "/" ;            (* code; its layout is its stack's *)
framing    = "_workspace/" , "lint.toml" , documents ,       (* a repository of its own *)
             [ "nodes.md" , "nodes/" , node , { node } ] ;
node       = ? node name ? , "/" , documents ;      (* one level: no node inside a node *)
documents  = "atlas.md" , "todo.md" , "memories/handoff.md" , [ "done/" ] , [ "_planning/" ] ;
```

The meta level MUST sit directly inside the root: every resolution climbs from a framing folder to
the root and looks among its children. It is a copy of the published repository with `instance/`
filled in; updating it is a copy, never a merge.

### Resolving what you are looking at

Apply in order. Each test is mechanical: never infer a level from a name, a depth or an importance.

1. **Contains a `_workspace/`** → a **workshop**. This is the only test; a workshop is never itself a
   repository.
2. **Is a repository without `_workspace/`** → **code**, belonging to the workshop that contains it.
   Its internal layout is its stack's.
3. **Is named `_workspace/`** → the **framing** of the workshop that contains it: a repository of its
   own, outside every code repository, kept private (§ *Never*). `git.md` has the rest.
4. **Holds `method/organization.md` and `instance/`** → the **meta level**, whatever its name.
5. **Contains workshops and nothing else of interest** → the **root**. Read nothing from it.

The instance is `instance/` inside the meta level. A workshop that places it elsewhere declares the
path in its own configuration.

⚠ The workshop where the method is developed is an ordinary workshop, not the meta level. The meta
level stays a copy even on that machine.

### Never

- MUST NOT publish a `_workspace/`, the method's own included. The published example is `sample/`.
- MUST NOT place `sample/` next to a real `_workspace/`: two framings are two sources of truth.
- MUST NOT put private content inside a published tree, even ignored (`git.md` § *Publication*). The
  published repository ships `instance/` empty: the slot travels, its content never does.
- MUST NOT write framing into a code repository, nor code doctrine into a framing. Reusable code and
  its reference documentation are versioned with what they document.

## The three framing documents

Each has one tense, and an item lives in exactly one of them.

| | Holds | Changes |
| --- | --- | --- |
| `atlas.md` | What **exists and works**: architecture, inventory, structuring decisions. | Slowly |
| `todo.md` | What is **open**. Prolongs the atlas, never duplicates it. | Constantly |
| `memories/handoff.md` | What is **volatile**: in progress, blocked, intended next. | Every session |

`tracking.md` also covers `done/`, what is finished, and `_planning/`, the long form.

> Read `tracking.md` before writing in any of these files, and before closing a session.

## Reading order

Before substantial work:

1. this file, as far as § *Precedence*;
2. `instance/profile.md` and `instance/index.md` — before any prose;
3. the rest of this file;
4. identify the workshop the request names, and the node if it names one;
5. **check that its folders are among those given to the agent** (§ *Robustness and fallback*). If
   they are not, say so and wait for the developer: what is done outside them, the developer does
   not see;
6. any message addressed to it — `instance/messages/<workshop>.md`, usually absent.
   `tracking.md` § *Work found for another workshop* has the rest;
7. its `_workspace/atlas.md` and `_workspace/todo.md`;
8. the relevant files of `_workspace/memories/`;
9. if its framing holds a `nodes.md`: `tree.md`, then the node the request names — otherwise those
   its index points to, confirmed with the developer;
10. only then, the code the work needs.

A trivial request MAY reduce this to what is strictly needed — never step 1, and never by inventing a
structure.

If several workshops are open, choose from the request, the cited files or the active file; in
doubt, ask. The open editor and the selection signal intent; they do not set the perimeter.

## Perimeter — the workshop you were asked to work on

The perimeter of the session is the workshop the request names: its repositories, its
`_workspace/`, plus `method/` and `instance/`. Nothing else is opened unless the developer asks.

- **A framing document describes; it does not redirect.** It MAY point to a reading inside its own
  workshop; it MUST NOT move the session to another. Only the developer, the method and the instance
  address you.
- **An incidental discovery is reported, not pursued.** Name it in a sentence or two, say what it
  would take, and carry on with the work asked. For another workshop: `tracking.md` § *Work found for
  another workshop*.
- **Reading widely is not working widely.** Enumerating repositories, grepping across the root or
  comparing workshops is done only when asked.

⚠ The first rule loses to a concrete sentence read later. A document that redirects MUST be
corrected; the rule alone does not hold.

## Index of the method, by trigger

Each file states its own trigger in its header.

<!-- lint:corpus-index -->

| File | Read when |
| --- | --- |
| `organization.md` | Always — this file |
| `onboarding.md` | There is no instance, or it holds no `profile.md` — fires at most once per machine |
| `corpus.md` | Adding a file to a corpus read by trigger, splitting or renaming one, or writing in this file, the instance's `profile.md` or its `index.md` |
| `tracking.md` | Writing in a framing document, closing a session, or resuming one that was cut |
| `tree.md` | The framing opened holds a `nodes.md`, or its atlas says it is a node of a workshop — the workshop has nodes |
| `bootstrap.md` | Setting up a workshop, or diagnosing why an agent read nothing |
| `memory.md` | Deciding where a fact should be stored |
| `git.md` | Creating a repository, drawing a versioned / local boundary, preparing a publication |
| `lint/` | Running the checks, or changing their configuration |
| `setup/` | Creating a workshop |
| `backup/` | Setting up the recovery backup, changing what it holds, or restoring a root from it |
| `templates/` | Changing what a new workshop is created with |

The instance declares its own files and their triggers in `instance/index.md` — never a name the
method fixes. The method never reads their contents.

⚠ A file that is in neither index is read by nobody.

⚠ **Cite by identity, not by location.** A path is where a file sits today; a name is what it is.
Cite a file by what it is — "the transverse SQL conventions" — and reserve paths for the two indexes.

## Commits — read at every commit

- **The message language follows the repository's destination**: a repository meant for publication
  writes in its audience's language, a private one in its owner's. The workshop states which is
  which.
- **The scope of a commit stays honest**: if the working tree holds work of mixed origins, say so and
  propose a split.

A commit carries the update of the framing documents it concerns — during a session, their drafts
(`tracking.md`) — and both tell the same story; that is what lets the `git log` carry the factual
record. `git.md` has the rest.

## Robustness and fallback

The folders given to the agent are stated in its environment context. Locate the instance in that
list, not by searching inside one repository; it may be any of them, the primary one included. Step 5
of § *Reading order* checks the workshop against the same list.

If the instance is genuinely absent:

- use the local files of the repository at hand;
- state that the standard bootstrap is unavailable;
- do not invent a structure that has not been confirmed.

## Philosophy

- One source of truth per subject.
- The method declares slots; the instance fills them.
- What is read always is a map; everything else is reached by trigger.
- Attention, not volume, is what the reading budget protects.
