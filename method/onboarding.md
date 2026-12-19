# Onboarding — when there is no instance yet

> **Read when** `instance/` is missing, or holds no `profile.md`. That is the whole trigger, and
> it fires at most once on a machine.
> **Do not read** otherwise. An instance that answers is an instance that exists, and re-reading
> this file against a working corpus can only produce a second one.

---

## Day zero — how the session reading this got opened

There is no workshop yet, and no editor wiring file. That is expected, and it is worth stating
because everything else in the method assumes both.

**No copy and no clone can deliver the wiring file.** It sits at the corpus root — outside every
repository, which is exactly why `bootstrap.md` says it is outside every history too. So the
first session is opened differently from all the ones that follow: give the agent the folder you
copied, and name the entry point.

```text
I have just copied the method to projects/_workshop/. There is nothing else yet.
Entry point: projects/_workshop/method/organization.md
```

That is enough. Nothing in the reading chain requires a workshop to exist — § *Step 0* needs the
instance, and the map needs itself. The opening gesture in the readme, which names a workshop, is
the **ordinary** one; on day zero there is no workshop to name.

The first workshop is created by the installer like every other one — it resolves the root and the
framing folder's name from the meta level when there is no workshop to learn from
(`setup/CONTRACT.md` § *The first workshop on a machine*).

## The rule that bounds everything below

**Notice, say it in one sentence, offer, and wait.**

An absent instance is discovered at § *Step 0* of `organization.md` — which is to say in the
first seconds of a session that was opened to do something else. Nothing here authorises
interrupting that. The agent states the fact, offers to fix it, and stops:

> There is no instance here yet, so I do not know your language, your register or your
> conventions. Ten minutes of questions and I can write a first one — or I carry on without it
> and we do this later.

If the answer is *later*, carry on **and say so plainly**: working without an instance is
working without the identity rules, and that is a fact the developer should hear once rather
than discover in the tone of the third answer.

⚠ This is the same discipline as offering to install a missing runtime (`bootstrap.md`
§ *A prerequisite the agent resolves*): the offer stays an offer, because the cost falls on
someone else's machine and someone else's session. A file that starts an interview unasked has
become a second starting point that wins over the request — the exact failure this method
removed from per-tool trigger files.

## What the interview is for, and where it stops

It produces **two files**, `profile.md` and `index.md` — and a third if the last question gets an
answer.

The questions are already written, and not by this file — `organization.md` § *Step 0* states
exactly what the instance is read for:

> who is being worked with and how to address them — the language to answer in, the register,
> whether the person works alone or in a team.

**Ask that, and stop there.** Four subjects, a handful of questions, ten minutes.

**Then one last question: where the recovery backup goes.** A root of workshops cannot live in a
synchronized folder, so nothing else on the machine saves what git does not (`backup/CONTRACT.md`).
If the answer is *later*, write nothing for it — every close offers it again (`tracking.md`
§ *Closing a session*).

⚠ **Do not collect conventions.** It is tempting — the corpus is empty, the developer is
available, and asking about their C# habits feels like the same conversation. It is not. A
convention written before its first use is a guess that nobody will contradict, and it arrives
in a file that a trigger will open with full authority. Conventions are written **when a trigger
first fires and the corpus turns out to have nothing to say** — one file, at the moment its
absence is felt.

## What must come out of it

**`profile.md`.** It carries the answers, in the developer's own terms, and opens with a line saying
it was drafted in an onboarding interview and is expected to be corrected. The first version is
always slightly wrong, and a text is easier to fix than to produce.

**`index.md`**, with an empty table, and a header that points to `corpus.md` for adding a file or a
line: on day one the owner has no file of their own to declare. `corpus.md` § *A first index* shows
it.

**`backup.toml`, if the last question was answered** — then the update run once.
`backup/CONTRACT.md` § *When it is updated* has the gestures.

Both `profile.md` and `index.md` are read at every start: writing them is a trigger of `corpus.md`,
which says what they may hold.

⚠ **Show the drafts before writing them.** `profile.md` and the index decide the first sentence of
every future session, and they are written by the party who has known the developer for ten
minutes. Read them out, take the corrections, then write.

## After that

The instance grows one file at a time, and only ever the same way: a trigger fires, the corpus
has nothing to say about it, and that gap is what a new file answers. Each addition is declared
in `index.md` **in the same gesture** — a file no index names is read by nobody, which is not a
figure of speech but a measured outcome. How to write that declaration is `corpus.md`.

There is nothing else to run, and this file is not read again.
