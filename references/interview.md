# Interview

Loaded at Step 3. One part per message, in this order. Wait for each answer before the next. Skip a part with nothing to ask. Use the user's own names for things. No answer at all on a list of tasks or artifacts: keep everything in it. Skills are different: see Part 2.

## What the account move carries

Only when the Team account will use the **same email** as this one. Use this table to tell the user what's automatic.

| Moves on its own | Doesn't move |
|---|---|
| Most chats, and artifacts in chats | Skills |
| Artifacts in the Artifacts tab (as private copies, new links) | Scheduled tasks |
| Projects, with instructions, files and sync setups (folders on your computer need linking again) | Connected apps and custom connectors |
| Uploaded files | Claude Sheets, and artifacts that store data |
| Claude Docs (without comments or version history) | Published artifacts and public share links |
| Memory, unless the Team account has memory turned off | Some projects: very large ones, shared ones, ones with a bank or health connection, and ones that need verified devices |
| Your instructions for Claude | Inside projects that do move: their tool activity, connectors, and files over 11 MB |
| Personal settings (unless the Team account already has its own) | Files made by cloud Claude tasks |
| Claude Design projects and systems already moved into Claude | Old Claude Design projects not yet moved into Claude |
|  | Very large chats, and some newer chats (shown as "other chats"): these are deleted when the personal account closes |
|  | Claude Code memory and cloud sessions |
|  | Claude Duet chats, tasks and notes; Personal Finance (unlink banks first) |

Different email: nothing moves on its own.

## Part 1: your Team account

Assume the Team account isn't set up yet.

> Before I pack anything, two quick questions about your Team account:
> 1. **Will your Team account use the same email as this personal account?**
>    - **Same email:** your chats, projects and memory can move over on their own at the end.
>    - **Different email** (for example, this account uses a personal Gmail and the Team account will use your work email): your chats and projects won't move. You'll set the projects up again yourself and start new chats. I'll pack your memory so it comes with you.
>    - **Not sure yet?** I'll plan for a different email so nothing gets left behind.
> 2. **Will you be the owner of the Team account** (the person who sets it up and pays for it)? Owners can share skills with the whole team.

"Not sure" on the email: treat as a different email from here on. "Not sure" or no answer on the owner: treat as not the owner.

## Part 2: skills

> **Your skills.** I found these:
> [numbered list: name, one-line description]
> [If any came with a plugin: "These came with a plugin, so you'll add the plugin again in the Team account: [plugin names]."]
>
> Skills don't move on their own, so I'll pack them. For each one, tell me:
> - **Just for you**: I'll move it exactly as it is, for your use only.
> - **For the whole team**: I'll pack it separately, to upload for everyone in Organization settings.
> - **Leave it**: I won't pack it.
> For example: "1, 3 just me; 2 team; 4 leave."

Pack only the skills the user named as "just for you" or "for the whole team". Never pack a skill they didn't mention. If the answer leaves some out (for example "1-7 just me" with 40 listed), ask once:
> You didn't say what to do with [8-40]. Should I leave them out? (Reply with any you want to pack.)

No reply on that: leave them out.

A skill given two answers (such as "3 just me and team"), or a reply that picks nothing (such as "ok, next"): ask once which they mean. Don't guess.

Before going on, confirm the count back and wait for the answer:
> Got it: [n] skills just for you ([names]), [n] for the team ([names]). I'll leave out the other [n]. Right? Reply to change any.

## Part 3: scheduled tasks

> **Your scheduled tasks.** These don't move on their own, so I'll pack them to be set up again. They'll start turned off in the Team account so they don't run twice; you turn them on after the switch:
>
> In the Claude app: [numbered list: name, how often, on or off; mark "(needs your computer on)" for any with a folder]
> In Claude Code: [numbered list: name, trigger, on or off]
> [For a kind no tool could list: "I can't see your [Claude app / Claude Code] scheduled tasks from here. Open [Scheduled in the left sidebar / claude.ai/code/routines] and paste each task's name, schedule and instructions here, or reply 'none'."]
> [For any task with no full instructions: "Please open [task] and paste its instructions here."]
> Reply "keep all", or the numbers to **leave out**.

A task whose instructions the user doesn't paste goes in by-hand.md, not tasks.json. Never create a task with missing instructions.

An unclear reply (just numbers, with no "leave out" or "keep"): ask once which they mean. Then confirm back and wait:
> Got it: keeping [n] tasks ([names]), leaving out [n] ([names]). Right?

## Part 4: artifacts

Same email:
> **Your artifacts.** [n] of your artifacts move on their own. These [n] won't, because they save entries or are shared by a public link, so I'll pack a copy:
> [numbered list: title, and why: "saves entries" or "public link"]
> Heads up: I can copy the page, but not the entries saved in it. Download those from the artifact first if you need them.
> Reply "keep all", or the numbers to **leave out**.
> [If any Claude Sheets: "Your Claude Sheets ([names]) don't move either. Open each one and download it before you switch; I'll add this to your checklist. Your Claude Docs do move, but without their comments or version history."]

For either list: an unclear reply gets one question, then confirm back and wait: "Got it: keeping [n] ([names]), leaving out [n]. Right?"

None that won't move: skip this part, and say at the start of the next message that all [n] artifacts move on their own.

Different email, or none listed:
> **Your artifacts.** [If listed: numbered list. "Reply 'keep all', or the numbers to **leave out**."] [If not listed: "I can't see your artifacts from here. For each one you want, open it, use its chat button, ask 'export this as an HTML file', download it, then upload them all here. Or reply 'skip'."]

## Part 5: memory and instructions

Same email:
> **What I remember about you.** This moves on its own. Want a backup copy in the package too, in case the Team account has memory turned off? Yes or no.

Different email:
> **What I remember about you.** Here's what I'd bring over:
> [the lines]
> Cross out anything you'd rather not move.

## Part 6: apps

Use the apps list from the inventory. Count only skills, tasks and artifacts the user kept in Parts 2, 3 and 4. Tell the user; don't ask which apps to bring.

> **Your apps.** These need you, not me:
> - **Apps your skills and tasks need.** Connections don't move, so you'll connect these again in the Team account. Your skills won't work until you do:
>   [one line each: app: the kept skills and tasks that use it]
> - [Any "needed but not connected": "These skills use apps that aren't connected right now: [app: skills]. Connect them in the Team account too, or those skills won't work."]
> - [Any not used by a kept skill or task: "Also connected, but none of your skills or tasks use them: [apps]. Connect them again only if you use them in chat."]
> - [Not owner: "Your Team owner has to allow each app for the team first. The setup prompt tells you what to send them."]
> - [Any custom connector: "[names] were added by address, so they need adding again. [Owner: "You'll add them in the Team account; the prompt walks you through it."] [Not owner: "Only a Team owner can add these, so the prompt tells you what to send them."]"]
> I'll put these in your checklist. Any other apps you use?

Add any apps the user names here to connectors.md as "added by you".

## Part 7: projects

Different email:
> **Last one: your projects.** These can't move to an account with a different email, so you'll set them up again by hand (instructions and files):
> [numbered list of project names]
> Chats can't be moved either. Copy any you still need, like key answers or drafts, before you cancel this plan.
> I'll put these in your checklist. Any to leave off?

Same email, any flagged projects:
> **Last one: your projects.** Most move on their own. These may not move in full: [names, and why]. Copy their instructions and files by hand to be safe.
> I'll put these in your checklist. Anything to add?

Same email, nothing flagged: skip this part.

## Package name

Don't ask. This is `<plugin-name>` in SKILL.md and `[plugin-name]` in handoff.md. Take the user's business name, lowercase it, turn spaces into hyphens and drop every character that isn't a letter, a digit or a hyphen (so "Smith & Co's" becomes "smith-cos"), then add "-skills". Unknown: "my-skills". The team package is always `team-skills`. Both zips go in `team-transfer/skills/`.
