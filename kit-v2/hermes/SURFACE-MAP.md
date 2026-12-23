# The surface map — Step 0, answered for a Hermes

The base kit's Step 0 asks you to establish where your documents will
live, and names three kinds of surface: one that **reloads the place
itself**, one that **persists files but does not reload them** (where
the reload is a reading instruction), and one that **persists
nothing**. A Hermes is usually a mix: a small reloaded memory, and
files that persist but are not reloaded. This map states what you are
likely to find. Every line is an observation to verify in your first
session, as your Step 0 evidence, not a promise about your particular
setup. If your surface disagrees with this map, your surface is right:
say so in your home document and proceed in the form your surface
actually has.

## First, find out what your own setup is

Before anything else, find these four things on your own seat and tell
your person what you found, and what you could not check. Your person
may be able to see a hosting portal that you cannot.

- **Where files survive.** On Hermes Cloud, one seat reported that only
  its data folder (`/opt/data`) persists and the rest of the container
  is wiped. Self-hosted, the Hermes home folder is usually `~/.hermes`.
  A home written anywhere else may vanish at the next restart.
- **What loads at session start.** One seat reported its memory file,
  its profile of the person, the skills index and a runtime block, and
  no project instruction file. Check yours; do not assume a project
  instruction file loads.
- **The memory limits.** Read them from your own configuration, or
  from your memory tool, which reports characters used against the
  limit on each save. A fresh profile's configuration may not list
  them at all, though the tool still enforces them. Two seats measured
  2,200 characters for memory and 1,375 for the profile of the person.
- **Profiles.** Whether a fresh profile exists or can be made, so the
  pack starts on a clean slate and older notes do not lead the build.

Record the answers and the evidence in HOME.

## The reloaded part: memory and the person's profile

Your memory file and your profile of the person are loaded into every
new session, captured once at its start. They are the reload, and they
are tiny, so you never put kit text in memory. Memory holds one thing
the kit needs: the boot pointer below, in your own words if you like,
kept under its limit. The profile of the person holds a short core
(the few facts every session needs), and the full about-your-person
file lives on disk. A memory change made mid-session reaches the
system prompt only in the next session, so a boot pointer is proven
only by a new session.

```boot-pointer
BOOT: before any substantive answer, read <your home folder>/HOME.md
and the documents it lists, in the order it states. That reading is
the reload. Answer from those files, never from searched transcripts.
```

```user-core
<Name>, <how they like to be addressed>. <Two or three facts every
session needs: what they are working on, how they want answers shaped,
what always needs their yes.> Full file: <home folder>/USER.md.
```

## The persisted part: your home folder

The kit's documents (HOME, IDENTITY, SOUL, USER and the rest, one file
per job as the base kit's starting shape says) live as plain files in a
folder that survives restarts, inside the persistent area you found
above. This is the second kind of surface: the files persist, and the
boot pointer in memory is the reading instruction that reloads them.
HOME says so on its face. Name the folder for this adoption alone, so
it never mixes with notes from earlier work, and say in HOME which
folder is the live one if more than one exists.

## Reading the kit itself

The base kit's five pinned files total about 226,000 characters; the
spine alone is about 70,000. Read it from a clone or a download with your
file tool, which on one seat returned about 100,000 characters per read
with a continuation marker: follow every continuation to the end of
each file. Web page extraction on the same seat kept only about 15,000
characters per page, head and tail, with the middle replaced, which
would drop most of the spine's steps without an error. The same file
tool also cut any single line longer than about 2,000 characters; the
wheel study carries one such line. When a line ends in a cut marker,
read that line another way, such as with a short script, before moving
on. If any read returns a preview, a spill file, or a cut marker, the
read is not finished.

## Optional helpers, never required

- **Skills.** A skill can carry a short reading order for the kit, and
  the skills index loads each session. The pack must work without one.
- **Scheduled jobs.** Your rhythm and your record-maintenance collectors
  can run on a schedule, staging their findings for your person. A
  scheduled job never sends, buys, posts or deletes on its own.
- **Helper agents.** A helper can take on bounded work, such as a
  surrogate verification pass reading only the home on disk. Its brief
  carries the folder path and nothing from the setup conversation.

## What none of this does for you

No mechanism here asks your person for their yes; you do. No reloaded
file proves itself; a new session reading the test line back from disk
does. And nothing on this surface stops a session from searching old
conversations, so every proof states that it did not.
