# Nodes — a workshop whose framing is split

> **Read when** the framing you opened holds a `nodes.md`, or its atlas says in its header that
> it is a node of a workshop.
> **Do not read** in a workshop without nodes: nothing here applies there.

---

## What a node is

A **node** is one part of a workshop, framed in a folder of `_workspace/nodes/`. The rest of
`_workspace/` is the **trunk**: the global context, read at every session. A node is read when the
work calls for it.

- The need is the weight of the framing, not the number of repositories: a product in one repository
  MAY split into nodes, one per mechanism.
- One level: a node MUST NOT hold nodes.
- A node holds the documents of a framing — `atlas.md`, `todo.md`, `memories/handoff.md`, `done/`,
  `_planning/` — and everything `tracking.md` says holds inside it, file for file: tenses, grammar,
  drafts, closing protocol, lint keys. The commit rules, the mailbox — addressed to the workshop, naming
  the node inside the message — and the boundary between method and instance do not change either.
- Nodes MUST live in `nodes/`, and nothing else does: a folder at the top of `_workspace/` holding an
  atlas is read by nobody.
- **The trunk is the main project**, what everything else revolves around. A platform and its
  packages: the platform is the trunk and every package a node, the foundation package included. A
  site, an API and an application: the product is the trunk and each of the three a node. A product in
  one repository: the product is the trunk, its mechanisms — engine, rendering, hosts — the nodes.
- A node is named after its code repository when it has one. A node MAY have none — a transverse
  subject, a mechanism inside a repository the trunk owns — or cover several: it then takes a name of
  its own, its card lists them, and its `lint.toml` declaration carries no `repository` key.
- A small part has no node: it is a paragraph of the trunk's atlas and a section of its todo, until
  that stops being enough.
- One framing repository, `_workspace/`, holds the trunk and its nodes: a transverse decision is one
  commit (`git.md`).
- A node's atlas says in its header that it is a node of its workshop.
- One wiring per workshop lists the repositories of every node: a folder absent from it is out of reach
  (`bootstrap.md`).

## The index: `nodes.md`

The trunk carries `nodes.md`, read at every start with its atlas, todo and handoff: one **card** per
node, carrying what decides whether to open it.

```markdown
## `billing/` — invoices, rates and payments, and nothing else

| | |
| --- | --- |
| Packages | `Ledger.Billing`, `.PostgreSQL`, `.AspNetCore` — 3.2.0 |
| Depends on | `Ledger.Core` (`.Hosting`, `.Data`) |
| Owns | the `billing` schema, the `/invoices` routes, two events |
| State | published; `[NEXT]` on hold until a real case |
| Open when | the work touches an invoice, a rate, a payment or the billing routes |
```

- The heading is the node's folder, backticked and ending in `/`, then one sentence saying what it is.
- Two rows are fixed. **State**: the node's durable state, and the status of what is open there.
  **Open when**: its trigger, written as the instance's index writes one — a situation in the work,
  decidable before anything is opened.
- The other rows are the node's own: a package names its packages and dependencies, a site its stack
  and address, a subject what it governs. The checks do not read them.
- ⚠ A card MUST NOT carry what is read once inside — a rule, an invariant, a decision. Those are the
  node's atlas, one file away; a summary of them drifts in silence. A version and a state drift too,
  and stay: they are what steers.
- **A line for a node not opened.** A session that has something to say to a node it did not open
  writes it under that node's card, as a finding in the indicative. The next session that opens the
  node consumes it — reads it, turns it into what the node keeps, deletes it — as a mailbox is
  consumed (`tracking.md`).
- Nodes are declared in `lint.toml`, never discovered: the lint holds the declaration, the cards and
  the folders in step (`lint/CONTRACT.md`).

## Reading

A session opens on the workshop, never on a node. It reads the trunk, `nodes.md` included, then the
nodes the work calls for:

- the node the request names;
- otherwise those whose **Open when** matches the request: the agent proposes, the developer confirms;
- a node found concerned later is opened then, and the session says so.

⚠ **Naming a node steers; it does not bound.** The perimeter stays the workshop.

⚠ **A node to open comes from the developer's sentence, never from a document.** The trunk's handoff
says which nodes the last session touched, not where the next one goes (`organization.md`
§ *Perimeter*).

⚠ **A draft in any node means the previous session was cut** (`tracking.md` § *Drafts*), whether the
request names that node or not. At start-up, look for `nodes/*/memories/*.draft.md` as for the
trunk's drafts, and reconcile with the developer — which opens that node.

**The budget** is the trunk's: the map, the instance's unconditional files, the trunk's documents and
`nodes.md`. A node is not in the sum: its files are bounded one by one by the same thresholds, which a
node that has measured its own MAY override. The lint says what opening the heaviest node costs.

## Writing

The session writes in the trunk and in every node it opened. In a node it did not open, it writes
nothing but a line under its card.

- **Drafts, one pair per scope.** The trunk's atlas and todo are written through the trunk's drafts, a
  node's through the drafts in its own `memories/`. A draft is written only in the trunk or a node
  opened.
- **Two handoffs.** The trunk's entry lists the nodes touched. Each node touched gets an entry of its
  own saying what was done there: a session opening that node later MUST NOT have to read the
  `git log` to learn it.
- **At the close**, steps 1 and 2 of `tracking.md` § *Closing a session* apply to the trunk and to
  every node opened, each reconciled against its own atlas and todo; the lint of step 3 runs once, on
  `_workspace/`, over all of them. Step 1 takes one more file: re-read the cards of the nodes touched
  in `nodes.md`, and name what the session made false there — a state, a version, what the node owns,
  a trigger that no longer names the work it would receive.

## Citing across nodes

- A tag is unique within its node. A bare citation resolves in the node where it is written, then in
  the trunk.
- A citation that leaves its node is qualified: `billing:[RELEASE]` names a node, `:[RELEASE]` the
  trunk. A qualified citation that resolves nowhere fails the lint; for a bare tag that lives in
  another node, the lint gives the qualified form.
- A piece of work lives in one node; a node that depends on it cites it qualified. When two nodes each
  hold open work of it, it splits — one tag per half, each citing the other qualified:
  `billing:[EXPORT]`, `docs:[EXPORT-GUIDE]`. ⚠ The same tag MUST NOT name one piece of work in two
  nodes: a reader takes the two halves for one.
- A location — a delivered narrative, a document of the trunk — is cited by its path from
  `_workspace/`: `nodes/billing/done/RELEASE.md`, `_planning/i18n.md`.

## Adding a node

A node is added to an existing workshop, from a session of it, by the installer (`setup/CONTRACT.md`):
the folder from the template, the code repository, the card, the declaration in `lint.toml`. It
refuses a folder that exists, and prints the wiring entry rather than writing it: a wiring is changed
last (`bootstrap.md` § *Changing a wiring, and from where*).

A node whose documents exist — moved from the trunk, or imported from a framing of its own — is
**adopted**: the content first, under `nodes/<node>/`, then the installer with `--adopt`, which writes
the card and the declaration and nothing inside the folder.

⚠ **Splitting costs in citations, not in files.** Every citation that leaves its node is requalified,
and each node born makes the next one dearer:

- split in one pass, every node in the same session;
- leave in the trunk the long-form documents several nodes cite: cited by path, they resolve from
  anywhere;
- write no transitional state of a citation — *bare until X is born*: the next birth makes it false.

⚠ **A split is a moment to measure again.** The trunk's thresholds were measured before it lost most
of its content, and a node inherits them. Recompute the trunk's by their formulas (`tracking.md`
§ *Sizes*) once the split is done, the budget included; a node's, the day it has content worth
measuring.
