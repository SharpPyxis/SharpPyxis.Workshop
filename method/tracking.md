# Tracking — life cycle of the framing documents

> **Read when** writing in a framing document, or closing a session.
> **Do not read** to answer a question or write code — the map (`organization.md`) already
> says what each document holds.

Four tenses and one format. An item lives in exactly one **tense**; the format holds whatever is too
long for a line, whatever its tense. Most drift in a framing folder is one document taking on the job
of another.

In a workshop with nodes, every document below exists once per node: `tree.md` says what changes
there.

---

## `atlas.md` — what exists and works

- Architecture, inventory, structuring decisions — **decision level, not implementation level**: the
  code and the commits say how.
- Evolves slowly. A closed, significant piece of work earns a few lines, not a session report.
- During a session, written through its draft (§ *Drafts*).
- It MUST let a reader understand the state of the system **without reading the history**.
- It is the index of the workshop: the repositories it frames, and where they are hosted.

**Factual and imperative, never a chronicle.** Three questions sort it:

- *what is, or must be?* — it stays, in the imperative;
- *how did we get here?* — it goes, to `done/` or the `git log`: a superseded state reads as live
  context to the next session;
- *is it already written in a document that has authority?* — then cite it. A rule living in two
  places drifts in silence; check this one rather than assume it.

⚠ **A reason stays when it explains why a rule is counter-intuitive; it goes when it recounts the
incident.** A rule stripped of that reason is the first one skipped.

## `todo.md` — what is open

Prolongs the atlas, never duplicates it. A finished item **leaves**: a notable one becomes an atlas
line, a minor one disappears. During a session, written through its draft (§ *Drafts*).

- **A guard-rail that must outlive its work belongs in the atlas**: left in the todo, it leaves with
  its section. One that need not outlive the work is an execution precaution, and belongs in the code,
  as a comment. Exception: the guard-rail of a component **not yet born** stays in the todo until the
  component's reference exists, and becomes its first content.
- **An item MUST stand on its own**: it carries its meaning, or cites the document that does. An
  allusion to a past conversation is opaque three weeks later — so pruning a todo can make it grow.

### Grammar

Work is grouped under a `[TAG]` in capitals — a stable key, reused by the delivered narrative and by
commit messages. Each group opens with a `> status:` line: active, on hold, or blocked, and by what.

| Prefix | Means |
| --- | --- |
| ⬜ | To do |
| ⚠ | A guard-rail, or a fact that must be read before acting |
| ❓ | An open decision, deliberately not guessed — including *whether this becomes work at all* |
| 💡 | An idea, not committed to |
| ✅ | Done — and therefore on its way out of this file |

⚠ ✅ is a transition, not a resting state: a checked item left in the todo was never moved to the
atlas or the narrative.

⚠ **The vocabulary is closed.** Choose from the table; never invent a sign. An extra sign is an
insertion, cheaper than confronting the table, and its uses scatter over the existing values.
Refusing it does not stop an item being filed under a declared but wrong prefix — no check sees that,
§ *Closing a session*, step 1, does.

## `done/` — what is finished

A closed piece of work leaves the todo; its story — why that way, what was tried, what was rejected —
goes to `done/<TAG>.md`, one file per `[TAG]`. The atlas keeps the result in a few lines, the narrative
the account, the todo neither.

## `_planning/` — the long form, at any stage

Not a tense: a **format**. A subject whose reasoning does not fit on a line gets a document of its own;
it may enter before anything is decided, and leaves when it has shrunk to a few lines of atlas.

Each document MUST carry a `> status:` header — valid, superseded, pending, in development. That
supplies the tense, and lets a later pivot be assessed document by document.

⚠ **A todo item citing a planning document is the normal case**: the item cites the document that
carries its meaning. Only duplication between them is drift.

⚠ **No loose `.md` at the root of a framing folder.** It is a planning document, in `_planning/` with a
status header, or its content belongs in a tensed document. The lint enforces this.

## `memories/handoff.md` — what is volatile

- Carries **short-lived context** between two sessions: what was in progress, where it is stuck, what
  was intended next.
- MUST NOT become a journal: the atlas holds the state, the todo the next steps, the `git log` what
  changed.
- **One entry per session**, enriched as the session goes.
- ⚠ **If an entry carries a date, that date comes from the repository, never from the entry above
  it.** Several sessions in one day are **numbered**, never spread over consecutive days. A date ahead
  of the commits reads as a sequence to continue, and every later session extends it.
- ⚠ **It MAY state that work has moved; it MUST NOT say where the session goes** (`organization.md`
  § *Perimeter*). That sentence gets written the day one workshop gives birth to another: check the
  parent's handoff that day.
- **Keep the recent sessions only**, three to five, and archive the rest in a companion file, read on
  explicit request and never at start-up.
- ⚠ **What the close hands to the developer does not belong here** — what is left to push, deploy or
  publish is false the next time this file is read. Record what the **session** leaves in progress,
  never what the **developer** was handed. **If the disk can answer it, do not assert it**: a push
  state, a tag, a clean tree are re-established in seconds. What the disk cannot answer — an upload, a
  page published — is written as **unverified**, as § *Record what left no trace* requires. A state a
  rule tells you to say out loud is not thereby a state to write down.

A file that grows indefinitely is re-read at every resumption: pruning it is ordinary maintenance.

## Drafts — what the session will write in the atlas and the todo

During a session, the atlas and the todo MUST NOT be written directly. What the session would add,
change or remove there goes to a draft — `memories/atlas.draft.md`, `memories/todo.draft.md` — written
as it would read in the document, the todo's under its `[TAG]`. At the close, step 1 reads both
documents in full and folds the drafts in; then the drafts are deleted.

- A line written when it seems useful is an insertion, made against a memory of the document; folded
  in after a full reading, it is a confrontation. That is what keeps redundancy and contradiction out.
- The drafts are committed with the rest: a cut session loses nothing.
- ⚠ **A draft present at start-up means the previous session was cut before its close.** Reconcile it
  with the developer before anything else (§ *Resuming a session that was cut*).
- A draft line MAY say which line of the document it replaces or makes false, when the session
  already knows.
- A session whose work is the atlas or the todo itself — a reconciliation — writes them directly,
  having read them in full.
- The lint reports a draft waiting, as a `WARN`: a commit in mid-session carries drafts.

## `nodes.md` — which nodes exist, and when to open each

Only in a workshop with nodes: `tree.md` § *The index*.

## Sizes

Thresholds are declared **per workshop**: eighteen open subjects and three do not share a floor. The
method ships generous defaults, so the guard-rail is armed from the first session.

Replace them with measured ones once the workshop has content, and write the **formula** beside each —
a todo's floor is roughly *open subjects × cost per subject + header*, in characters. A threshold
posted bare gets raised to silence the lint.

In a workshop with nodes: `tree.md`.

## Work on a transverse corpus does not belong to a workshop

The instance is read by every workshop and owned by none. **Open work on it lives in it**, declared by
its own index — never in a workshop's todo, however it started there.

*That a corpus of transverse conventions exists, read by trigger* is the method's; **what it says** is
the instance's. A workshop that improves the first has work of its own; once what remains is only the
second, the work is no longer its own.

- **Any session can then do it**, from any workshop: `organization.md` § *Perimeter* puts the instance
  in every perimeter.
- ⚠ **Moving a piece of work leaves dead citations that stay plausible.** Sweep every citation of the
  tag in the same gesture — the todo, the handoff, the delivered narratives, **and the mailbox**, the
  most exposed, since a message cites rather than copies — and name the work in plain words where it
  is only referred to. An enumeration listing three surfaces out of four reads as exhaustive.

## Work found for another workshop

A session finds work belonging to a workshop it is not in: a fix to carry to a sibling, a convention a
neighbor has not applied, a page made stale by a change here. Nothing is ever written into a neighbor's
framing, and left in the finder's todo it steers work nobody reading that todo will do.

**It travels as a message.** An item is stored and maintained; a message is delivered, read once,
turned into what the receiving workshop keeps, and deleted. A mailbox that accumulates has become a
second todo.

The mailbox is `instance/messages/`, named by the method so that a session, a check and later tooling
find it without reading prose. **One file per target workshop, named exactly as its folder**: the name
is the address. It holds nothing but messages, so everything in it is meant to leave.
`organization.md` § *Reading order* says when it is looked up.

In a workshop with nodes, a finding for a node the session did not open is not a message:
`tree.md` § *The index*. A message from outside that concerns a node is addressed to the workshop and
names the node.

Four rules:

- **The receiving session consumes the message**: it reads it, records in its own framing what it
  decides — an item, an atlas line, or nothing — and deletes the file. A message left in place is an
  item sitting where items do not belong.
- **A message carries a finding, not an instruction.** What becomes of it is the receiving workshop's
  call (`organization.md` § *Perimeter*).
- **It cites rather than copies.** A summary of what already lives elsewhere is a second version that
  nobody maintains.
- **Consuming a message does not entitle you to answer it.** A finding travels one way. A new fact that
  consuming produces is deposited as a **new finding**, standing **without citing the message that
  prompted it**. The test: *would you deposit this if the first message had never existed?* A mailbox
  emptied and refilled in the same commit is a channel, not a deposit.

⚠ **A finding is deposited; a proposal is asked for.** A finding was true before the session opened:
not depositing it loses it, and depositing it commits nobody. A proposal for content commissions work
from a neighbor, which is the developer's to give. An idea for a neighbor is said in the session, and
travels only if the developer sends it.

⚠ **A finding is written in the indicative, never the imperative.** *"The same gesture is still to be
done here"* is an instruction; *"The shared part is extracted into X, and the site's charter is reduced
to what belongs to it"* leaves the conclusion to the reader.

⚠ **The address is resolved, never inferred.** *The site* or *the app* is not an address. Resolve it
from the request, then from this workshop's framing; confirm the spelling against the root. In doubt,
ask.

⚠ **The exact case is a dependency.** A message addressed to `ledger` when the folder is `Ledger` is
delivered to nobody on a file system that tells them apart. The check: every file in the mailbox names
an existing workshop, case for case.

⚠ **One workshop name is refused: `README`**, case-folded. The mailbox ships a readme, so a workshop of
that name would be addressed by the one file every reader exempts. The installer refuses the name at
creation; the check refuses it afterwards.

## Gestures a workshop declares

Some workshops carry an operation due when something is touched: a folder to mirror, an index to
regenerate, a file to rebuild. The method knows none of them, but says where they are written and
**when they fire**.

A workshop declares them in its atlas, one line each: **the trigger, the gesture, and the reason that
holds it.** The trigger is a condition — most often a path touched — not a moment in the session.

⚠ **Do not fold them into the closing checklist by default.** A gesture postponed to the close is the
one a cut session skips. If missing it costs anything between the moment it becomes due and the close,
the trigger is the action.

⚠ **A declared gesture is not a guaranteed one**: read at start-up, it comes due hours later and loses
to the concrete case. Where missing it costs, the workshop adds a mechanism — a hook, a failing check —
and says which it relies on, a rule or a machine.

## Resuming a session that was cut

**Read this when a session ended between an act and its recording** — the developer says so, a draft
is present (§ *Drafts*), or the framing's working tree is dirty at start-up. ⚠ A clean tree without a
draft proves nothing: a session cut after its commits but before its handover looks finished.

1. **Establish the state from the disk**, mechanically: list the folders, run the checks, read
   `git status`, diff what the workshop keeps in two places. This gives what was done.
2. ⚠ **Then look for a trace of the session itself**, before concluding the reasons are lost. Most
   tools keep one; how to reach it is theirs to say. The disk says what was done, never why.
3. **Do not replay the work**: it produces a second plausible state, and nothing marks which of the
   two the corpus was built on.

## Closing a session

In order:

1. **Reconcile the atlas and the todo.** Read both in full, then fold the drafts in: for each line,
   say whether it adds, or which **existing** line it renders wrong, superseded or redundant. *None*
   is a valid answer; it is not a valid silence. A closed piece of work leaves for its narrative in
   `done/`, a durable decision for the atlas or the documentation. Refresh the header dates of the
   files touched, then delete the drafts.
2. **Write the session's handoff entry** — volatile only: what was done in brief with
   pointers, what is in progress, blocked, or next. Reference the commits; do not paraphrase
   them. Then prune the handoff per the workshop's rule.
3. **Run the workshop's lint**; fix every FAIL before committing. No draft is left.
4. **Commit each repository touched**, then list what is left to push.
5. **Update the recovery backup** — `py -3 -B <meta>/method/backup/workshop-backup.py update`, over
   the whole root whichever workshop closes, and last, so that it holds this session's commits.
   `backup/CONTRACT.md` has the rest. If the instance declares no backup, say so, offer to set it
   up, and wait for the answer.

In a workshop with nodes, steps 1 and 2 also apply to every node opened: `tree.md` § *Writing*.

⚠ If a workshop's atlas defines a more precise closing checklist, **it prevails**: it adds the local
tooling, sites and scripts. What belongs there is what is due *at the close*; anything due earlier is
declared under § *Gestures a workshop declares*.

⚠ **Step 1 reads in full because vigilance does not work.** By the close, the atlas read at start-up
is a degraded memory, and lines added against it are each correct and jointly redundant or
contradictory. Reading the documents, then naming what each line makes false, turns writing into
examining.

⚠ The lint holds what a machine can: a draft left, a framing file or a piece of work that only grows
(`lint/CONTRACT.md`). Whether a folded line contradicts another, no machine sees.

### ⚠ Record what left no trace

Two outcomes modify no file, so neither the lint nor the `git log` can carry them, and both are the
most expensive things to redo — redoing them means covering the same ground to reconfirm the same
nothing.

- **What was checked and found empty**, with its date. *"Compared, nothing active left in it"* is a
  result. Written down, it closes the question for good; left out, the next session re-reads the
  same folder to reach the same conclusion.
- **What was proposed and not answered.** An unanswered proposal is a normal state, not a failure:
  signalling rather than deciding is the contract. What is not normal is recording it as though it
  had never been made — the next session then reads an untouched item and cannot tell an analysis
  that concluded from one that never happened. Write the finding, then write that the action was
  proposed and is unconfirmed.

⚠ One case cannot be recorded at all: a proposal accepted in the closing minutes and carried out
**after** the last commit. The session is over when the action happens. Only the next session
asking closes it — so ask, rather than infer a state from an untouched checkbox. Asking costs a
sentence; assuming costs the whole verification again.
