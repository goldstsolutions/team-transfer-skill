# Handoff

Loaded at Step 6.

## 1. Write START-HERE.md

Save the guide below as `team-transfer/START-HERE.md`. Fill in only the two choices on the "About me" line. Copy the rest as it is: the Team account's Claude reads the other files in the zip itself, and skips any section whose file isn't there.

```
# START HERE

I'm moving from a personal Claude account to this Team account. This folder holds
what didn't move over on its own. Set it up for me.

About me: I use the [same / a different] email as my old account. I [am / am not]
the Team owner.

## How to run this

- I already picked everything in this folder. Don't ask me to approve lists or
  confirm before you create things. Just do the work.
- Go one section at a time, in order. Start each message with the section's name.
- When a section is done, say in one or two lines what you did, then go straight on
  to the next one.
- Stop only when I have to click or sign in. Say exactly what to click, then wait
  for me to say "done".
- Copy everything exactly. Never edit, rename or improve a skill, task or artifact.
- If something can't be done here, say so in one line, add it to my to-do list for
  the end, and keep going.
- Skip any section whose file isn't in the folder.

## 1. Apps (connectors.md)

Search the connector directory for every app in connectors.md and show all their
Connect cards in one message. Put the ones marked "not used" last, as optional.
Tell me to click Connect on each, sign in, and say "done". Then check you can see
each app's tools. Show the card again once for any that didn't connect. After that,
add it to my to-do list with the skills that need it.
- No card for an app: tell me Plugins in the left sidebar, search for it, Connect.
- Apps with an address (custom connectors): if I'm the owner, walk me through
  Plugins, Add, Add custom connector, with its name, address and sign-in type. If
  I'm not, put them in one short note for my Team owner, along with any app this
  account doesn't offer. If the address says "not read", tell me where to copy it
  from my old account: Plugins, Your plugins, Show all, Connectors filter, the three
  dots next to it.

## 2. Skills (skills/)

My skills are in the zip that isn't team-skills.zip.
- 5 or fewer: turn each skill folder into its own .skill file (the folder, zipped,
  unchanged) and send them, so I can click Save skill on each card.
- More than 5, or the cards have no Save skill button: send me the zip and tell me
  Plugins, Add, Upload plugin.
Wait for "done", then check each skill shows up.

Team skills (team-skills.zip): never install these yourself, and don't add them
under my own Plugins. Send the zip as a download. If I'm the owner, tell me to
upload it in Organization settings, Library, Plugins. If I'm not, add it to the
note for my owner.

## 3. Artifacts (artifacts/)

Publish each file as an artifact, keeping its title. Then list them.

## 4. Scheduled tasks (scheduled-tasks/tasks.json)

Create every task yourself, turned OFF, even ones that were on, so nothing runs
twice while my old account still runs it. Your scheduling tool may need loading
first: search your tools for one that creates scheduled tasks before you decide
you can't.
- "cowork" and "cloud": same name, instructions word for word, frequency, approval
  mode and model.
- "cowork" and "this-computer": create it with its folder if your tool can use my
  computer (ask me to connect the folder if it isn't). If it can't, add it to my
  to-do list with its name, frequency, instructions and folder.
- "claude-code": these can't be made here. Add each to my to-do list with its name,
  instructions, trigger, repositories, cloud environment, connectors and model, to
  set up at claude.ai/code/routines (New task, Create with Claude).
- No scheduling tool at all: add every task to my to-do list, to set up under
  Scheduled, Set up manually.
Then name the tasks that were on before. I'll turn those on after the move.

## 5. Memory (memory.md)

Different email: save each line to your memory of me. Same email: it's only a
backup, and my memory comes over with the account move. Don't save it; just say
it's there.

## 6. Projects (by-hand.md)

Don't set these up. Remind me which projects (and anything else in by-hand.md) are
mine to do by hand, and that I should copy their instructions and files from my
old account.

## Done

One short message: what's set up, any app still not connected and the skills that
need it, the note for my owner (if there is one), and my to-do list.
```

## 2. Zip and hand over

Zip the whole `team-transfer` folder as `team-transfer.zip`. It's the only download.

Then send one closing message, in this order: the zip as a download, the paste-in line in its own code block so it copies in one click, then the checklist below, filled in. Leave out any checklist line that doesn't apply.

> **Your Team transfer is ready.** Download team-transfer.zip above.
>
> **Your paste-in line.** Copy it now. In your Team account you'll upload the zip and paste this with it:
>
> ```
> I'm moving to this Team account. Set up the attached team-transfer.zip by following its START-HERE.md.
> ```
>
> [the checklist]

## 3. Checklist

> Packed: [n] of your skills, [n] team skills, [n] scheduled tasks, [n] artifacts[, and your memory]. Nothing in this account changed.
>
> **Before you switch**
> 1. **Download** team-transfer.zip above.
> 2. **Save anything else you need** from this account: your Claude Sheets ([names]), entries saved in your artifacts, and files your scheduled tasks made.
>    [Same email] Very large chats and some newer ones (listed as "other chats" on the last screen) don't move and are deleted. Copy anything you need from them.
>    [Any old Claude Design projects] Move your old Claude Design projects into Claude first (Artifacts page, "Move to Claude"). Ones you don't move are left behind.
>    [Uses Personal Finance] Unlink your banks. Personal Finance isn't on Team plans.
>    [Uses Claude Duet] Save any Claude Duet notes you need. They don't move.
> 3. **Back up this account.** Settings, Privacy, Export data. Keep the file.
>
> **In your Team account**
> 4. **Start a new chat**, upload team-transfer.zip and paste the line above. Claude sets things up one section at a time and only stops when you need to click Connect or Save.
> 5. **Test it**: run one skill, open one scheduled task, open one artifact. Don't run a task yet: your old account still runs them.
>
> **Last, once it all works**
> 6. [Same email] In the Team account, go to Settings, Account, Close your personal account (if you pay through Apple, look for Move to [your team]). Choose Bring what you can, check the last screen, then click Move now. Use the web or desktop app; the phone app can't start the move. Sign back in with the same email. Your chats, projects, Claude Docs and memory move over, and this account closes for good. This can't be undone, and you can't export from this account afterwards. If the move fails, try again or contact Anthropic support; don't choose Start fresh.
>    [Different email] Your chats and projects can't move to a different email. Copy the projects and any chats you need first, then cancel this plan when you're ready.
> 7. **Turn your scheduled tasks on** in the Team account ([names of tasks that were on]). Only after the step above, so they don't run twice.
>    [Same email, memory backup packed] If your memory didn't come over, upload team-transfer.zip in a new chat and ask Claude to save the lines in memory.md.
> 8. [Paid through Apple] Cancel this plan in your Apple ID settings. Apple keeps charging otherwise.
