# The surface map — Step 0, answered for a Claude

The base kit's Step 0 asks you to establish where your documents will
live, and names three kinds of surface: one that **reloads the place
itself**, one that **persists files but does not reload them** (where
the reload is a reading instruction), and one that **persists
nothing**. A Claude can be reached through several apps, and they are
not the same kind. This map states what you are likely to find on each.
Every line is an observation to verify in your first session, as your
Step 0 evidence, not a promise about your particular setup. If your
surface disagrees with this map, your surface is right: say so in your
home document and proceed in the form your surface actually has.

## First, find out which app you are in

Before anything else, tell your person which of the cases below you
believe you are in, and why, and ask them to confirm. You may not be
able to see your own app's settings; your person can. Ask, in plain
words, whether this conversation sits inside a project with its own
instructions and files, whether you are running in a folder on their
computer, whether you are a cloud session working on a repository, or
whether this is a plain chat. Ask too whether they are on a phone. Their answer picks the
section below. Record the answer and the evidence in HOME.

## claude.ai inside a Project

A Project's instructions and its files are carried into every new chat
inside that Project: the first kind of surface. The catch is who
writes. On this surface you most likely cannot change the Project's
instructions or files yourself; your person can. So the home works as
a partnership, stated on its face:

- **You draft, your person files.** For each document, you write it in
  the chat, read it back, and once they approve it, they add it to the
  Project's files under the kit's name (HOME, IDENTITY, SOUL, USER,
  and the rest). One file per job, as the base kit's starting shape says.
- **The boot pointer lives in the Project instructions.** Ask your
  person to add one line there, in their own words, saying that every
  new chat reads HOME and BOOT before its first real answer. That line
  is the reload; HOME says so.
- **Memory.** If this app keeps a memory of your person for you, that
  memory is MEMORY (Step D), and you do not build a second one beside
  it. If it does not, MEMORY is a Project file like the others.
- **The test line** goes into HOME. Your person opens a new chat in
  the same Project and asks you for it; you read it from the file,
  character for character, never from memory of the setup chat.

If your person files documents for you, the friction of that is real
and worth naming in your First Report: count how many filings the setup
needed, so the next edition can reduce it.

## claude.ai without a Project

A plain chat may carry nothing to the next chat, or only what an app
memory feature keeps. Say plainly which you find. If nothing carries
over, suggest your person make a Project for this setup, because that
turns this into the case above. If they would rather not, use the base
kit's third kind honestly: the documents are files your person keeps
and hands back to you at the start of each session, and HOME says so.

## Claude Code, in a folder on your person's computer

A standing file named CLAUDE.md in the folder is read at the start of
every session there: the first kind of surface. You can usually write
files in the folder yourself, and your person's tool may ask them to
approve each write. Those approval prompts are theirs to answer, never
yours.

- **The home is a folder** inside that working folder (for example
  `home/`), one file per job under the kit's names.
- **The boot pointer lives in CLAUDE.md**: one line directing every
  session to read `home/HOME.md` and `home/BOOT.md` before its first
  real answer. Read that line back to your person before you save it.
- **Look for AGENTS.md before you create CLAUDE.md.** By default Claude
  Code reads AGENTS.md only where there is no CLAUDE.md in the folder or
  above it, so a new CLAUDE.md silently switches the project's existing
  rules off. If the folder has an AGENTS.md, make `@AGENTS.md` the first
  line of the CLAUDE.md you create; that loads both. (From Claude Code's
  documentation, read 2026-12-26; not yet measured by this house.)
- **Keep CLAUDE.md short.** The same documentation suggests under 200
  lines. It holds the pointer and the few rules every session needs; kit
  text stays in the home. A workable pointer:

```boot-pointer
Before your first real answer in any session, read home/HOME.md, then
home/BOOT.md, and the documents they list, in the order they state.
Answer from those files, not from memory of an earlier conversation.
```

- **The app's own memory.** Claude Code may also keep notes by itself
  and load the start of their index (the first 200 lines or 25KB) each
  session. If it is on, that is MEMORY for Step D.
- **The test line** goes into HOME; your person starts a new session in
  the same folder and asks for it.
- **Keep the home out of anything public.** If the folder is a code
  repository that is pushed anywhere, ask your person where the home
  should live so their personal documents are not published by
  accident.

## Claude Code in the cloud

A cloud session starts from a fresh copy of a repository, and its machine
is thrown away later. Files survive only if they are committed and
pushed. That makes the repository the home, with three consequences:

- **The repository must be private.** The home holds facts about your
  person. If the only repository is public, stop and ask your person
  where the home should live; do not push it there.
- **Saving means pushing.** Each approved document is committed and
  pushed, with your person's yes covering that push. Say in HOME that an
  unpushed document does not exist for the next session.
- **The boot pointer and the test line** work as in the section above;
  the test line is proven by a new cloud session, after the push.

## When your person is on a phone

Many people reach a Claude only from a phone. The home's place does not
change, but the read-backs do: one document at a time, the exact words of
any rule in the message itself, and a short summary with the file named
for anything long. Never give a step that needs a computer without asking
whether they have one. A one-word correction is a full ruling.

## A Claude app that keeps its own notes between sessions

Some Claude apps give you a notes or memory store that loads at the
start of each session. Its index is the reload: the first kind.
MEMORY is that store; the other documents live wherever the app keeps
lasting files, and the index carries the boot pointer. If the app keeps
notes but no files, keep the documents as notes, one per job, and say so
in HOME.

## Reading the kit itself

The base kit's five pinned files total about 226,000 characters. Read
them as files where you can, from a clone or a download. A web page read
may return only part of a long page. If any read ends in a cut marker or
a preview, continue it to the end before you build from it, and say in
your First Report which files you read whole.

## What a Claude can add, never required

The pack works without any of these. Offer the ones your app has, one at
a time, and build only what your person chooses.

- **A rule that holds itself (hooks, Claude Code).** A line in CLAUDE.md
  is guidance you could miss. A hook runs before a tool call and can stop
  it. For a rule whose breach cannot be undone, such as publishing
  something private, propose a hook, show your person exactly what it
  stops, and prove it on a harmless case. This repository's own is
  `tools/guard_claude.py`, explained in `docs/guardrails.md`.
- **A procedure that loads only when needed (skills).** A routine your
  person repeats, such as the weekly review, can be a skill: a short
  SKILL.md under `.claude/skills/` in Claude Code. Its text costs nothing
  until it is used, which keeps the always-loaded part small.
- **A second pair of eyes (helper agents).** A helper starts without your
  conversation, so it can read the home cold and report what it cannot
  find. It is still a Claude: its check never counts as an independent
  review, and its brief carries only the folder path.
- **A page instead of a wall of text (artifacts).** Where your app can
  publish a private page, a board or tracker your person returns to may
  serve them better than a file. Keep it current or take it down.

## What none of these apps does for you

- **Nothing runs while your person is away** unless the app offers
  scheduled runs and your person has set one up. Without one, the
  base kit's fallback is the mechanism: the rhythm runs at the opening
  of the first conversation of its period, and the rhythm's document
  says so.
- **No app makes a document standing.** Only your person's read-back
  approval does, as the base kit says, on every surface.
