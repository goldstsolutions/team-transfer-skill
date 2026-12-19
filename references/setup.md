# Setup

Loaded at Step 1 only when a piece is missing, for `--setup`, or when a call fails mid-run.

## Pieces

| # | Piece | Present when | Who adds it | Owner words | Kind |
|---|---|---|---|---|---|
| 1 | File creation and code | Claude can write a file and run a command in this chat | Owner: Settings, Capabilities, turn on "Code execution and file creation" | "file creation" | required |
| 2 | Scheduled tasks list | A tool that lists scheduled tasks is in the chat and its listing returns | No one: the interview asks the user to paste them | "your scheduled tasks" | partial |
| 3 | Artifacts list | A tool that lists the user's artifacts is in the chat and its listing returns | No one: the interview asks the user for the artifacts instead | "your artifacts" | partial |

Recognise each tool by what it does, not by its name.

## Messages

Required piece missing (stop before reading anything):

> Your Team transfer didn't start: file creation is turned off, and I need it to build the package. Nothing was read or changed.
> To fix it, send: `/team-transfer --setup`. Or reply "set up" to start now.

Partial piece missing (say once, then go on):

> I can't see your scheduled tasks from here, so I'll ask you for them when we get to them.

For artifacts, say nothing here: the interview asks for them.

## Guided setup (`--setup` or "set up")

Reads no data.

1. Check piece 1. There: "Everything's already set up." and end.
2. One message: what's in place, what's missing, how many steps need the user, "OK to set this up now?"
3. Each missing piece, one message each: "Step n of m", the one action from the table, "Reply 'done' when you've finished."
4. Piece 1 turned on but still not working in this chat: last step is "Step n of n: start a new chat and send `/team-transfer --setup`."
5. Check again. End: "Setup done. To run it now, say 'move my setup to the team account'."

A step fails: say what happened and what to do next, then stop setup.

## Calls that fail mid-run

| What happened | Cause | What to tell the user |
|---|---|---|
| A skill folder can't be read | Built-in or managed skill, not the user's own | "I couldn't open [skill]. It may come with Claude already. I've listed it for you to check." |
| A task's full instructions don't come back | The listing shows a summary only | Ask the user to open that task and paste its instructions. |
| The zip can't be written | Out of space or file creation stopped | "I couldn't save the package. Nothing in your account changed. Try again in a new chat." |
