# Inventory

Loaded at Step 2. Read only. Change nothing. Don't decide yet whose anything is: the interview does that. The user runs this in claude.ai or Cowork.

## Skills

List every skill on the account with its name and one-line description. Leave out skills made by Anthropic that ship with Claude (docx, pdf, pptx, xlsx, skill-creator and the like): every Team account has them. Where the listing says who made a skill, use that; otherwise go by name. A skill that came with an installed plugin: note the plugin's name instead of the skill.

## Scheduled tasks

Find every scheduled task on the account, both kinds, with whatever tool in the chat lists each:

| Kind | Where the user sees it | Record |
|---|---|---|
| Cowork | "Scheduled" in the left sidebar | name, instructions, frequency, approval mode, model, folder, on or off |
| Claude Code | claude.ai/code/routines | name, instructions, trigger, repositories, cloud environment, model, connectors, on or off |

Record every field the tool returns as well, and the instructions word for word. If a listing gives a summary only, read the task on its own with the same tool. Still no full instructions: mark it "ask".

A Cowork task with a folder set runs only while the user's computer is on: mark it "this-computer". Any other task: "cloud". A kind no tool can list: mark it "ask" for the interview.

## Artifacts

If a tool lists the user's artifacts, list each one's title and link. Then sort each one, so the interview only shows the ones that won't move:

- **Won't move:** it saves entries (its read shows a data capability, such as `db`), it's shared by a public link, or it's a Claude Sheet. Claude Docs move on their own.
- **Moves on its own:** everything else.

Take the sort from what the listing or a read of each artifact reports about its sharing and capabilities. Note only the title and those facts. Step 4 reads the page again for each one being packed. No tool lists them: leave artifacts to the interview.

## Connectors

Work out which apps each skill and scheduled task needs. Don't ask the user; read them:

- **Skills:** read each skill's SKILL.md and the files in its folder. Note every app it uses: tool names (such as `mcp__Slack__…` or `slack_send_message`), and apps it names for a step ("save a Gmail draft", "read the Fathom transcript", "post in Slack").
- **Scheduled tasks:** read each one's instructions the same way, and note any connectors the listing gives.
- **Artifacts** that connect to an app: note it the same way.

Then list each connected app or service, with the skills, tasks and artifacts that need it. Mark each one:

- **Needed:** at least one skill, task or artifact uses it.
- **Not used by a skill or task:** connected, but nothing found uses it. The user may still use it in chat.
- **Needed but not connected:** a skill or task uses an app that isn't connected now. List it too.

A custom connector (one the user added by address, not from the directory): note its name, its address if the listing shows it, and its sign-in type (sign-in, no sign-in, or a key).

## Memory and instructions

Write out what you remember about this user and their work, and any standing instructions they've given you, as short plain lines grouped by topic. Keep it for the interview; don't save it anywhere.

## Projects

List each project you can see by name. Flag any that may not move in full: very large, shared, holds files over 11 MB, has a bank or health connection, or needs verified devices. Note why.
