# Changelog

What each version changes, and **what updating to it requires of you**. That second half is what
the version number promises here — see § *Versions and updates* in the readme.

This file ships inside the archive, which is the point: a copy has no git history to consult.

---

## 0.11.0 — a start-up load halved, and the atlas written through drafts

**Updating from `0.10.0`**: copy the new `method/` over yours. Your instance may need two small edits,
and the lint names both. The method now fixes the identity file's name: if yours is not `profile.md`,
rename it — the lint fails without one. The index declares only your own files: a line for
`profile.md`, `index.md`, `messages/` or `backup.toml` draws a `WARN`, and can go. An `instance_files`
key left in a `lint.toml` is ignored, and can go too. Nothing in a framing has to change; a workshop
with nodes keeps its own words.

⚠ **The point of this version is the start-up load.** The map and the instance's two files are read at
every start, by every workshop, and no workshop can prune them. On the author's root they came to
35 451 characters — more than half of one workshop's start-up reading, once its own framing had been
reconciled. They now come to 18 914:

- **the map**, 20 356 → 11 123, rewritten as rules in RFC 2119 terms, without the history of how each
  was decided — that lives in the git history. This half ships with the version;
- **the instance**, 15 095 → 7 791, pruned by its owner against two rules this version adds: the index
  declares only the owner's files, and a file read at every start states rules, not their history
  (`corpus.md`). This half is yours to take: hold your instance against the same rules.

Off the start-up path, `tracking.md`, read at almost every close, goes from 34 530 to 17 338.

### Added

- **Drafts** (`tracking.md` § *Drafts*): during a session the atlas and the todo are not written
  directly, but through `memories/atlas.draft.md` and `memories/todo.draft.md`, written as they would
  read in the document. The close opens by reading both documents in full and folding the drafts in,
  naming for each line what it renders wrong, superseded or redundant — *none* is a valid answer, not a
  valid silence. A line written when it seemed useful was an insertion against a memory of the
  document; folded in after a full reading, it is a confrontation. The drafts are committed with the
  rest, so a cut session loses nothing, and a draft present at start-up means the previous session was
  cut. The lint reports a draft waiting, as a `WARN`, and does not read drafts as framing documents.
  In a workshop with nodes, one pair per scope (`tree.md`).
- **A stop at start-up**: step 5 of the reading order checks that the workshop the request names is
  among the folders given to the agent. If it is not, the agent says so and waits — what it would do
  there, the developer does not see, and cannot push from the editor.
- **`corpus.md` § *A file read at every start***: an index line says when a file is read, never what it
  holds, and a file read at every start states rules, not their history. Its trigger now covers
  writing in the map, the instance's index or its identity file — an existing instance can be held
  against it.
- **The readme in French**, `README.fr.md`, rewritten rather than translated; a language line at the
  top of each points to the other. `method/`, `sample/` and this changelog stay in English.

### Changed

- **The map**, `organization.md`, rewritten as rules. The layout is an EBNF grammar instead of a
  drawing: what is required, optional or repeated. The names that form the instance's structure are
  fixed there — `profile.md`, `index.md`, `messages/`, `backup.toml`; the onboarding no longer asks
  for the identity file's name, and the installer no longer asks you to declare it.
- **The backup is offered at the close, not at the start** — step 5 of `tracking.md` § *Closing a
  session*, when the instance declares none; the `0.10.0` entry above said the first session after the
  update offered it. The close has five steps: the former third, naming what the session renders
  wrong, is absorbed into the first.
- **"Root" names only the folder holding the meta level and the workshops.** In a workshop with nodes,
  `_workspace/` minus its nodes is the **trunk**, a new line of the map's vocabulary. The `:[TAG]`
  syntax, the `root_files` key and the backup's `root` key are unchanged; the lint's "framing root"
  becomes "framing folder".
- **`tracking.md`, `tree.md`, `corpus.md`, `git.md`, `memory.md`** rewritten in the map's style; every
  example that teaches how to apply a rule is kept, and the headings cited elsewhere are unchanged.
  What holds only for nodes moves from `tracking.md` to `tree.md`.

### Fixed

- **The lint counted as drift a CRLF the repository asks for.** A file declared `eol=crlf` — a `.cmd`
  script, which cmd.exe wants that way — is CRLF on disk because git wrote it so at checkout, and drew
  a `WARN` on every run. Only CRLF that no attribute asks for is reported now.

## 0.10.0 — nodes, and the recovery backup

**Updating from `0.9.0`**: copy the new `method/` over yours. A workshop without nodes changes nothing
and sees one new line in its report, *nodes: none declared*. The first session after the update offers
the recovery backup: one line in a new `instance/backup.toml`, declared in your index — or *later*, and
the lint says so at every close. The folder protects nothing until you copy it off the machine — the
readme says why. Nothing in `lint.toml` is required; the template carries a commented `[nodes]` block
for the day a workshop splits. If you translated `[todo] statuses`, keep the active one first: the
installer writes it into every node it adds.

### Added

- **Nodes**, a framing split in one level (`tree.md`): a workshop too large for one framing carries the
  same documents once per node under `nodes/`, and a `nodes.md` at the root, one card per node saying
  what it is, its state and when to open it. The root is read at every start, a node when the work calls
  for it — named in the request, or settled with the developer from the index. A node may have one
  repository, several, or none — a product whose code is one repository splits by mechanism, and the
  need is the weight of the framing, not the number of repositories. A session opens on the workshop,
  never on a node. One wiring per workshop, one framing repository, nodes included. Tags are unique per
  node, qualified when a citation leaves it; a bare citation falls back to the root. A piece of work
  lives in one node, and splits into one tag per half when two nodes each hold part of it. The lint
  holds declaration, cards and folders in step, runs the socle per node, resolves citations across
  nodes — a narrative or a root document by its path from the framing root —, names the qualified form
  to write for a bare tag that lives in a sibling, and says what opening the heaviest node costs; a node
  overrides any section of the root's configuration, `[nodes.<name>.<section>]`. The installer adds a
  node to an existing workshop (`--child`, `--repo`) and prints the wiring entry, or adopts one whose
  documents are already in place — moved from the root, or imported by `git subtree add` — writing only
  its card and its declaration (`--adopt`); the words of the skeleton the lint reads — the status of its
  `[SETUP]`, the two rows of its card — are the workshop's own, taken from its `lint.toml`, so a node
  born into a translated framing passes the lint. Templates `node/` and `nodes/`.
- **The recovery backup** (`backup/`): a root of workshops cannot live in a synchronized folder, so what
  git does not save — the tree and its remotes, the files outside the repositories, the commits no
  remote has, as bundles — is kept up to date in a folder the developer chooses, declared in
  `instance/backup.toml`. Updated at every close, over the whole root; offered at start when the
  instance declares none, and asked last by the onboarding. A root is rebuilt from that folder alone:
  `restore.md` in it is the entry point, and `workshop-backup.py restore` writes only what does not
  exist, applies the saved commits by fast-forward only, and keeps the update from running until a
  restoration is complete. The lint reports a backup undeclared, unreachable, pending or a week old —
  always a `WARN`.

### Changed

- **For nodes** — `organization.md` (vocabulary, layout, a node under the third resolution test, step 8
  of the reading order, one sentence of perimeter, the index), `tracking.md` (a section for `nodes.md`,
  tags per node, narratives by path, two handoffs, the close over root and nodes opened, a split as a
  moment to measure the thresholds again), `bootstrap.md` (one wiring listing the nodes' repositories,
  the budget stays the root's), `git.md` (one framing repository, commits name the node),
  `lint/CONTRACT.md` § *Nodes*, `setup/CONTRACT.md` § *Adding a node*, `templates/README.md`, the
  repository readme.
- **Outside nodes** — a todo prefix recognized by its Unicode category, `So` and `Sm` both, and a
  bootstrap load that says its transverse share, the map and the instance, which no workshop can prune.
- **For the backup** — `organization.md` § *Step 0* (the offer), `tracking.md` § *Closing a session*
  (step 6), `onboarding.md` (the last question, and a day-one index of two lines, `messages/`
  included), `lint/CONTRACT.md` (the check), the repository readme (what the folder does and does not
  protect, and the sentence that restores a root).

## 0.9.0 — checks that went quiet without saying so

**Updating from `0.8.0`**: copy the new `method/` over yours. If you import `workshop-lint.py` as a
module, also take the repository's root `.gitignore` from the archive. Running the lint with
`--fix` adds the one new `lint.toml` key, `growth_min_cut`; it has a default, so the check is armed
either way. Two new lines appear in every report — the declared checks that are off, and the meta
level's line endings — and two WARNs may appear that were silent before, both the checks saying
what they used to skip.

⚠ **All four were found by using the lint on real workshops**, not by re-reading the contract —
and the first is a defect the contract already condemned in its own words.

### Added

- **A declared check that is off says so.** The checks a workshop declares for itself stay off
  unless configured, but each returned at once when its key was absent, so removing a key made the
  check vanish from the report — the silence `lint/CONTRACT.md` already rejects for the long-form
  folder. One `OK` line now names the ones that are off.
- **The meta level's line endings are checked**, when it is a Git repository, under the existing
  `line_endings` key. It belongs to no workshop, so no workshop declares it among its repositories
  and nothing ever looked: five of its files were measured CRLF on disk for five weeks, git silent
  throughout since it normalises at staging. A meta level that is not versioned says so in one line.
  Its push state stays out on purpose — declaring it among a workshop's repositories would make one
  workshop the owner of what belongs to none.
- **The root `.gitignore` ignores `__pycache__/`.** Importing the lint as a module, to reuse its
  measuring logic, makes Python write its cache beside the source. The header said *nothing is
  ignored here*; what it meant, and now says, is that nothing **private** is. The entry takes effect
  in every copy, which is where the folder was first seen.

### Changed

- **Pruning has a declared minimum: `growth_min_cut`, 200 characters by default.** Any decrease
  used to count, and a thirteen-character trim of a section heading was measured silencing
  `check_growth` with nothing pruned. The default sits just under the smallest item measured in a
  real todo (229 characters, median 448). Absolute rather than relative: what pruning removes is an
  item, and an item's size does not scale with its piece of work. The WARN now states the minimum
  instead of claiming *never shorter*.
- **`lint/CONTRACT.md` § *Growth without pruning* states the two limits that stay**: a renamed tag
  restarts its series, and the sliding window lets in a subject nobody touched. Both make the
  report noisy rather than wrong, and a reader tells them apart at a glance.

### Fixed

- **A roadmap heading declared but found in no todo was skipped in silence.** It is a
  configuration drifting from its framing, and is now a WARN naming the key to restore or remove.

## 0.8.0 — a vocabulary check that never checked the vocabulary, and the close that lets a document only grow

**Updating from `0.7.0`**: copy the new `method/` over yours. Two things may then turn red that
were green before, and both are the checks finally doing what they always claimed. If your todo
uses an item marker outside `[todo] item_prefixes`, the lint now **fails** on it — either declare
it or move those items onto a declared prefix; ❓ has been widened to cover *whether something
becomes work at all*, which is what most undeclared markers turn out to mean. And a framing
document that has never been pruned now draws a **WARN**, never a FAIL. Running with `--fix` adds
the three new `lint.toml` keys, all of which have defaults, so the check is armed either way.

⚠ **Both defects were found by using the tools, not by re-reading the rules** — one of them in
`--fix`, shipped by `0.7.0` itself.

### Added

- **`tracking.md` § *Grammar* — the item vocabulary is stated to be closed, and ❓ says so.**
  ❓ now reads *an open decision, deliberately not guessed — including whether this becomes work at
  all*. A sixth prefix meaning *noted, not yet triaged* was measured in use thirty-nine times in one
  workshop; of the nine in its todo, seven fell on a prefix already declared, spread over three of
  the four values. A vocabulary missing a value produces uses that cluster on it; writing that never
  re-opens the table produces uses that scatter. The section also records what refusing a sign does
  **not** buy: the same session then files the item under a declared but wrong prefix, which no
  check can see.
- **`lint/CONTRACT.md` § *Growth without pruning*, and `check_growth` implementing it.** A framing
  document that has only ever grown has never been pruned — measurable where the drift behind it is
  not. Per piece of work for the todo, keyed on the `[TAG]` this method already defines as stable;
  per file for the atlas, whose headings are prose and get renamed. WARN only, above a declared
  floor, over a declared window of recent commits. No stored state: the history is in the
  repository. New `[checks]` keys `growth_window`, `growth_floor`, `growth_whole_file`, all with
  defaults.

### Changed

- **`tracking.md` § *Closing a session*, step 3 — name what this session makes false, before
  writing.** "Update the atlas" is an **insertion**, achievable without confronting anything: the
  atlas was read at start-up, far back in the context and outweighed by every hour of work since.
  Lines then get added that are each correct on their own and jointly redundant, or contradictory,
  with what is already there. Measured on a framing folder re-read in full — and the session that
  had written them found each one at once when asked to *examine* instead of to *write*. The step
  now asks for an artifact: *none* is a valid answer, not a valid silence. ⚠ The entry states
  plainly that this is a better rule, not a mechanism; `check_growth` is the half that depends on
  nobody remembering.
- **`lint/CONTRACT.md` § *Todo grammar* — the declared set is a whitelist, and the reserved list
  does not stand in for it.** `check_item_prefixes` only hunted `forbidden_prefixes`, so anything
  nobody had thought to reserve passed while the success line named `item_prefixes` — asserting what
  it had never looked at. A marker is now recognised by its Unicode category, `So` **and** `Sm`.
  ⚠ `Sm` is not optional: the sign that prompted the rewrite is U+29D7, category `Sm`, and its
  look-alike U+23F3 is `So` — an implementation reading "a marker is an emoji" would have been green
  on exactly the prefix it was written to catch.

### Fixed

- **`--fix` could write a `lint.toml` the lint can no longer load.** It located the end of a
  `[section]` with `^\[\w+\]`, which does not match a dotted table header such as
  `[checks.publication_files]` — so the new key was inserted past the sub-table and became one of
  its own. That table's check then read an integer where it expects a list and the run stopped on a
  type error. Any table header now ends a section.
- **`--fix` filed a new key under the comment block of the next table.** In this corpus a comment
  sits above the key it documents, so a comment run closing a section belongs to what comes next.
  Insertion now happens after the last **declaration** of the section.

## 0.7.0 — a stale-version WARN that only said an update was due, now writes what it can

**Updating from `0.6.0`**: copy the new `method/` over yours. If `workshop-lint.py` warns your
`method_version` stamp is behind, run it with `--fix` afterward — it writes whatever `lint.toml`
keys the reference template declares and your framing lacks, then move the stamp by hand.

⚠ **Found on real workshops, not from re-reading the rules — including the one `0.6.0` itself
shipped.** Five downstream workshops had copied `method/` exactly as that entry asked and still
lacked `handoff_session_heading`: the key lives in `lint.toml`, which `method/` never touches, so
nothing carried it there on its own.

### Added

- **`workshop-lint.py` — a stale `method_version` now names the missing `lint.toml` keys, and
  `--fix` can write them.** `report_lint_toml_drift` compares the framing's `lint.toml` against
  `templates/workshop/_workspace/lint.toml`, key for key — `[sizes]` excepted, since those keys
  are the workshop's own tracked filenames rather than a fixed vocabulary — and lists what is
  missing whenever the version stamp is behind or undeclared. `--fix` writes the ones it safely
  can: additive only (never a key already present), bare (no template commentary carried over, so
  a workshop's own language is never overwritten with English prose), and never a field whose
  template value is an unresolved `{{PLACEHOLDER}}` — `name`, `repositories`, `instance_files`
  carry workshop-specific data only `workshop-setup.py` has a right to choose. Same shape as
  `propagate-copy.py --apply`: reports by default, writes only on the flag.

## 0.6.0 — a session count a check assumed instead of declared

**Updating from `0.5.0`**: copy the new `method/` over yours. Nothing in an instance has to change.

⚠ **The defect came from a mechanism failing against itself, on a real workshop's framing** — the
same provenance this changelog has recorded before, not from re-reading the rules.

### Added

- **`workshop-lint.py` — the handoff heading is workshop-declared, not assumed.** `check_handoff`
  matched entries on a literal `^## Session` regex (the space after it included), with no key in
  `lint.toml` — unlike `[todo] statuses` and `item_prefixes`, which a workshop can already translate.
  A framing whose title form diverged was silently counted as **zero sessions** instead of failing:
  a green that meant nothing. Measured on a real workshop whose entries did not match the hard-coded
  pattern. `handoff_session_heading` now carries the recognized prefix, declared in the template and
  read by the check; `CONTRACT.md` documents the full form, including the numbering for a second
  session on the same day.

## 0.5.0 — a memory that answers before the question is asked

**Updating from `0.4.0`**: copy the new `method/` over yours. Nothing in an instance has to change.
⚠ **Two checks are stricter, so a framing that was green may now FAIL** — in both cases on a real
defect rather than a new demand: a `[TAG]` cited as a section of the todo while it lives on in the
delivered narrative alone, and a reference to a narrative that no longer exists, now caught wherever
it is cited rather than in the todo only. Correct the citation; nothing else moves.

⚠ **The three clauses came from one workshop's mechanisms failing against themselves**, and reached
this one as findings. None came from re-reading the rules.

### Added

- **`organization.md` § *Precedence* — what you already remember does not decide.** An agent that
  carries a memory of its own is told, unconditionally, that the corpus overrides it and that
  nothing durable is written there. ⚠ **It is the second section of the whole method to sit outside
  a trigger**, and what earns that place is narrow: not that a rule is important, but that a
  competing source **removes the condition** under which its file would be read. `memory.md` held
  the rule already, behind *deciding where a fact should be stored* — which is exactly the question
  a cache that answers first stops anyone from asking. Measured on one such store: three rules
  applied from it without the corpus being opened once, one of them a convention the corpus carried
  better, two of them missing from it and seen by nobody.
- **`tracking.md` — a handoff entry is dated from the repository, never from the entry above it.** A
  corpus dated a day ahead reads as a sequence to be continued, so the next session extends the
  drift rather than contradict it, and every session after inherits it. The `git log` settles it,
  and several sessions in one day are numbered. Measured: two consecutive entries a day ahead of
  every commit they described, the second written by a session that had noticed the contradiction
  with the clock, said so, and extended the sequence anyway.
- **The check — a citation that names a location resolves against that location.** `todo.md § [X]`
  asserts that `X` is a piece of work in the todo; only the tag's existence was verified, so the
  citation went on resolving while `X` lived on in the delivered narrative alone. **A rename produces
  that state mechanically** — the todo is corrected, the narrative keeps its original name, and every
  citation of the old address survives it. Measured: two such citations outlived a rename by fifteen
  days, through a pass hunting for exactly that residue which found four others.

### Changed

- **The check — references to a delivered narrative are verified across the whole framing**, not
  from the todo alone. The long-form folder is where they are cited most, and a reference stranded
  there by a deletion dangles exactly as one in the todo does.
- **`memory.md` says where its unconditional half went.** Its trigger is unchanged and still right;
  what no trigger can carry now sits in the map.

---

## 0.4.0 — what a close hands over, one name the mailbox cannot carry, and a copy that can ask

**Updating from `0.3.0`**: copy the new `method/` over yours. Nothing in an instance has to change.
⚠ **One exception, and it is checkable in a second**: if a workshop of yours is named `README` — in
any case — the name is now refused, and you have to rename that folder. It could never have worked:
its address in the mailbox was indistinguishable from the mailbox's own readme, so it received
nothing, silently. Everything else is a copy.

⚠ **Two of the three clauses came from a mechanism failing against itself**, and the third from a
neighbouring workshop reading this repository's own readme. None came from re-reading the rules.

### Added

- **`tracking.md` — what the close hands to you is spoken, not recorded.** The closing protocol ends
  by listing what is left to push, deploy or publish. That list is addressed to someone who acts on
  it within the hour, so it is already false the next time the handoff is read — and it escapes the
  pruning rule, because the entry carrying it is the most recent one there is. The test is
  mechanical: **if the disk can answer it, do not assert it.** A push state, a tag on a remote, a
  clean tree are re-established in seconds by the next session; a reason, a blocker, an intent are
  not, and those are what the file is for. Measured here: *"the received copy has 3 unpushed
  commits"*, written at one close and still read as current two sessions after the commits had gone.
- **`tracking.md`, the installer and the check — a workshop may not be named `README`.** It would be
  addressed by exactly the file every reader of the mailbox has to exempt. The refusal falls on the
  name rather than on the readme, and the asymmetry is the argument: the readme travels into every
  copy and belongs to the method, the name belongs to one workshop. **Case-folded**, which is the
  half that matters — where the file system folds case, `Readme.md` and `README.md` are one file, so
  the exemption swallows the address and nothing reports it.
- **`corpus.md` — why each file restates a trigger the index already gives.** Four reasons, and the
  last assumes no agent, no index and no check, which is why it is the one to keep if the others
  stop holding. With the warning that prevents the wrong reason being read into it: a header saves
  no context, since a file is paid for the moment it is opened.
- **`workshop-lint.py --check-updates`** — compares your `method/VERSION` to the latest published
  release and says whether a newer one exists. A warning and nothing more: no download, no write, no
  step towards updating. It is the only check that reads a remote, behind a flag so the others stay
  offline, and **silence is never read as agreement** — no network, a rate limit, a moved repository
  each end in *could not check*, never in *up to date*.

### Changed

- **The readme situates the method against the layer under it.** A new § *Where it sits* names three
  layers — the model, the harness, the method — and states that the third adds no capability to act
  and depends entirely on the second. The opening no longer claims an agent starts every session
  knowing nothing: agent tooling already keeps a notebook and re-reads an instructions file, and
  what remains yours is deciding what goes in them and knowing they are reached.
- **The readme states that workshops are watertight.** A session reads the framing it was opened on
  and leaves the others closed. The mailbox is the consequence of that boundary rather than a
  convenience beside it — which was visible in the arithmetic: more situations described than
  mechanisms answering them, and the one with no answer was a piece of work polluted by a
  neighbour's conventions.
- **§ *Status* separates the machine from the operating system.** The four steps have now been
  walked by somebody other than the author, on their own machine, from an empty root and the
  published archive. What is still untested is a **case-sensitive file system**: every run so far has
  been on Windows, where a path whose case is wrong loads anyway.

---

## 0.3.0 — a mailbox that answered itself, and a cut that broke what no search could find

**Updating from `0.2.0`**: copy the new `method/` over yours. Nothing in an instance or a workshop
has to change, and no check behaves differently.

⚠ **Every clause here was produced by using the mechanisms, in one day, and none by re-reading
them.** Three came from the mailbox and one from re-cutting a corpus of a dozen files into nineteen.
That is worth knowing before adopting either: both are young, both work, and both had gaps that only
appeared under real traffic.

⚠ **One clause has an effect you can check today.** If a message is waiting in your mailbox and you
have renamed anything in the corpus it cites, it is already broken — a message cites rather than
copies, so its content depends on names it does not control.

### Added

- **`tracking.md` — consuming a message does not entitle you to answer it.** The mailbox had three
  rules, all describing what a receiving session must *do* and none what it may *produce*. So every
  consumption was a licence to deposit, and nothing declared an exchange over. The counter-example is
  the mechanism's own: a workshop received a finding, consumed it, answered; the answering session
  consumed that answer and deposited its own — emptying the mailbox and refilling it in the same
  commit. Three hops, with the payload thinning at each. A mailbox whose emptying is simultaneous
  with its refilling is a channel rather than a deposit, and that defeats the cost the mechanism was
  accepted on, which was one listing per session. The fourth rule closes it, with a test that is
  decidable before writing: *would you deposit this if the first message had never existed?*
- **`tracking.md` — a finding is written in the indicative, never the imperative.** The two existing
  tests catch what a message says and where it comes from; neither catches its mood. *"The same
  gesture is still to be done here"* names the gesture. The same information, stated as what is
  rather than what to do, leaves the conclusion to the reader — which is the whole rule. Mood is
  mechanically checkable where intent is not.
- **`corpus.md` — a cut breaks citations that name no file at all.** Splitting a corpus turns
  *intra*-file references into cross-file ones, and no search for names can find them, because they
  carry none: *"see § Nullability"* inside an example that leaves for another file, *"skip § Book
  theme"* in a header whose section becomes a file of its own. Two were measured on a real cut, and
  both would have shipped.

### Changed

- **`tracking.md` — the mailbox joins the surfaces to sweep when a piece of work moves.** The
  enumeration listed the todo, the handoff and the delivered narratives. It is the mailbox that is
  most exposed of the four, and by design, since a message cites rather than copies: a pending one
  can be broken by a rename it never saw. Measured — a waiting message cited two files that a re-cut
  renamed, one of them a section that became a file. An enumeration listing three surfaces out of
  four is more dangerous than one listing none, because it reads as exhaustive.

---

## 0.2.0 — the checks that were promised, and one that verified nothing

**Updating from `0.1.0`**: copy the new `method/` over yours. Nothing in an instance or a workshop
has to change. One optional gesture is worth the minute it costs — see § *Your `lint.toml`* below.

⚠ **Take this one for the fix**, not for the additions. A check that had been reporting success
since it was written was in fact verifying nothing, on exactly the systems where it is the only
thing standing between a corpus and a name that loads nothing elsewhere.

### Fixed

- **The exact-case check verified nothing on Windows or macOS.** `exists_exact_case` resolved the
  path before comparing it, and resolving canonicalises the case — so it compared the name on disk
  with itself and returned success for exactly the input it exists to reject. On a case-sensitive
  file system the preceding existence test fails first, so the result was right there, by accident;
  everywhere else the check was inert. This affected the editor-workspace check, whose report said
  *exact case* without having established it. Measured on the author's corpus after the fix: the
  22 declared paths do resolve, case for case — the green was accurate, and nothing could have
  shown that beforehand.

### Added

- **Index coverage, in both directions.** Every document of a corpus read by trigger is named by
  that corpus's index, and every index line is answered by something on disk, in exact case. Two
  corpora are covered, the instance's and the method's own. `corpus.md` carried the rule; nothing
  enforced it, and both directions had already failed in the field.
- **The mailbox is checked.** Every file in `instance/messages/` names an existing workshop, case
  for case, because the name *is* the address. A misspelled address is delivered to nobody and
  fails silently on the file systems that tell case apart.
- **The method's version is read.** The installer has stamped it into every workshop it creates
  since it existed, and nothing had ever compared it to `method/VERSION` — which is how that number
  sat at `0.1.0-draft` for some forty commits. The check now tells a framing that is merely old
  from one a major version apart, which is where copying stops being enough.
- **`tracking.md` — a finding is deposited, a proposal is asked for.** The mailbox rule said a
  message carries a finding rather than an instruction, which treats its form and lets its origin
  through: a perfectly descriptive message can still have no business being there, because its
  subject did not exist until a session invented it. What parts them is written now.

### Changed

- **A new workshop ships with size thresholds instead of empty ones.** They were left blank on the
  principle that a template must declare no number — while the same template shipped three, a
  bootstrap budget among them, and nobody thought those wrong. The line that actually holds is
  narrower: a template may declare a **reader's capacity**, never a **workshop's size**. What is
  re-read at every session start bounds any reader, whatever the project.

  The cost of the old rule was measured rather than argued. On a workshop created and closed by an
  agent following every written instruction, the thresholds stayed empty, the per-file guard-rail
  never ran, and the close left behind an obligation to post them that should never have existed.
  The instruction it followed — *post them at the first session close* — was itself wrong: on a
  workshop created and closed the same day there is nothing to measure, and a threshold read off an
  empty workshop is crossed by the second session and raised to silence the lint.

  Existing workshops are untouched. Only the ones created from now on carry the defaults, and each
  says in its own comment that it holds the method's numbers rather than a measurement of itself.

### Your `lint.toml`

Workshops created before the installer existed have no `method_version` key, and the new check
reports that rather than passing over it. Declaring it under `[workshop]` clears the warning and
gives the number something to be compared against:

```toml
[workshop]
method_version = "0.2.0"
```

⚠ It records what you have **reconciled to**, not when the workshop was born: take a version, do
whatever its entry here asks, then move the number. A warning that can never be cleared is one that
gets silenced rather than discussed.

## 0.1.0 — first release

The first tagged version. The repository was made public a few hours before it, at `0.1.0-draft`,
which is the only state anyone could hold that this release supersedes.

**Updating from `0.1.0-draft`**: copy the new `method/` over yours. Nothing in an instance or a
workshop has to change.

### What this version is

A tracking method for one developer working with AI agents: what an agent must read before it can
be useful, and what a session must leave behind so the next one starts informed. `method/` holds
the rules, one entry point and the rest behind triggers; `sample/` is a worked example of a
framing; `instance/` is the half you write, and ships empty.

### Added since the repository was made public

- **Messages between workshops.** A session that finds work belonging to a workshop it is not in
  leaves a message in `instance/messages/`, one file per target workshop named exactly as that
  workshop's folder. It is read once, turned into whatever the receiving workshop keeps, and
  deleted. The folder ships with its own readme and no message in it.
- **The reading order gained a step**: any message addressed to the workshop being opened, which
  costs one listing.
- **`What you have to say`** in this readme — the sentences that trigger something, collected in
  one place for the first time. Two in the ordinary life of a session, four cases that arise only
  when they do, two offers that are answered rather than triggered.
- **A contribution policy**, and a link to the site that describes the method in prose.
