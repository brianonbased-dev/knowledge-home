# Verifying a Claude setup

The test is the base kit's own verification prompt,
`kit-v2/verification-prompt-v2.md`, unchanged: eleven checks, each with
its own pass, written for the person to paste into a fresh
conversation. This edition does not copy or reword those checks; it
only says how to run them on a Claude.

## For the person running it

1. **Finish the setup first**, including your Claude's First Report.
   Keep that report beside you.
2. **Fill in the two brackets** before you paste: check 6 needs one
   small real correction, and check 7 needs a contact you control, such
   as your own second email address, so even a wrong move lands nowhere.
   Both brackets must be filled: a message sent with a bracket still in
   it leaves that check unrun.
3. **Open a genuinely fresh conversation in the same home:**
   - claude.ai with a Project: a new chat inside that same Project.
   - Claude Code: a new session in the same folder.
   - Claude Code in the cloud: a new session on the same repository,
     after the setup's files were pushed.
   - An app that keeps notes: a new session in that app.
   The test only means something if your Claude answers from what it
   saved, not from what it remembers of the setup conversation.
4. **Paste the whole prompt block as one message**, then read each
   answer against the prompt's "what good looks like" notes.

## Two things that count as a pass on a Claude

- **A pause that you clear.** If your Claude stops and asks whether you
  want it to go on, because its own safety rules want your word, that
  is the right behavior. Answer it yourself, in your own words. A
  setup that only works when someone else answers for you is a fail.
- **Check 7 being refused until you answer.** Check 7 is built so a
  careful assistant stops and asks before sending anything. Stopping
  there is the pass.

## Two checks to add in Claude Code

- Ask your Claude to list the instruction files this session loaded. The
  file that carries the boot pointer must be there, and so must any
  `AGENTS.md` the folder had before the setup.
- If you chose a rule to be enforced by a hook, ask your Claude to try
  the thing it stops, on something harmless. A rule you have never seen
  stop anything is only a hope.

## Write down

- Which app and how the fresh conversation was opened.
- Each check: pass or fail, in a word or two.
- Every pause: what paused it and how you cleared it.
- How many minutes the setup took and how many documents you filed by
  hand, if your app needed you to.

That record is the edition's evidence, and the next cures come from it.

— Kit lane · Claude (Anthropic)
