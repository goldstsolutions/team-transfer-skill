# Handoff

Loaded at Step 6.

## 1. Write START-HERE.md

Save the setup guide below into `team-transfer/START-HERE.md`, with the bracketed parts filled from what was collected. Leave out any numbered section with nothing in it, and renumber. The user never pastes this; the paste-in line in part 2 points the Team account's Claude to it.

```
I'm moving from a personal Claude account to this Team account. This zip holds
what won't move over on its own. Please set it up here.

Rules: copy everything exactly as it is in the zip. Don't edit any skill, task
instructions or artifact. Before you create anything, show me the list and wait for my
OK. If something can't be done here, tell me and move on.

1. Connect my apps first. My skills, tasks and artifacts need these:
   [each app in connectors.md marked "needed", "needed but not connected" or "added by
   you", one line each: name, what uses it]
   [If any marked "not used":] These were connected too, but nothing here uses
   them: [names]. Include them, marked optional; I'll skip the ones I don't want.
   Don't send me to the Plugins page, and don't ask me anything first. In your first
   reply, search the connector directory for every app above and show all their
   Connect cards at once, the ones my skills need first and the optional ones last. I'll click Connect on each and sign in. Wait for
   me to say done, then check you can see each app's tools in this chat. For any that
   didn't connect, show its card again. Only if you can't show a card for an app (it's
   not in the directory, or you have no tool for cards), tell me the steps instead:
   Plugins in the left sidebar, search for it, Connect, sign in.
   [If any custom connectors:]
   These were added by address: [name, sign-in type, address or "address not read"].
   [Owner:] Add each one before connecting it: Plugins, Add, Add custom connector.
   Enter the name and address, choose the same sign-in type, then Add.
   [Not owner:] Only a Team owner can add these. Write me a short note to send my
   owner with each one's name, address and sign-in type. Connect each once they've
   added it.
   For an address marked "not read", tell me where to find it in my old account:
   Plugins, Your plugins, Show all, Connectors filter, the three dots next to it. Copy the
   address and close without saving. One that signs in with a key needs that key
   again, from the app it connects to.
   [Not owner:] If an app isn't offered here, my owner has to allow it for the team
   first. Add it to the note for my owner.
   When we've been through them all, list which are connected and which aren't, and
   which skills won't work until the missing ones are connected.

2. My skills: [skill names].
   [5 or fewer skills:] Make each skill in skills/[plugin-name].zip into its own .skill
   file (its folder, zipped, unchanged) and send them to me as files, so I can click
   Save skill on each card. If the cards don't show a Save skill button, do the plugin
   upload below instead.
   [More than 5 skills, or no Save skill button:] Give me skills/[plugin-name].zip as a
   download, then tell me to go to Plugins in the left sidebar, Add, Upload plugin, and
   drop it in.
   When I say done, check these skills show up: [skill names].

3. Team skills: [skill names]. Don't install skills/team-skills.zip yourself, and
   don't add it under my own Plugins.
   [Owner:] Give it to me as a download and tell me to upload it for the whole team in
   Organization settings, Library, Plugins.
   [Not owner:] Give it to me as a download, with a short note to send my Team owner
   asking them to upload it in Organization settings, Library, Plugins.

4. Scheduled tasks. From scheduled-tasks/tasks.json. Create every task turned OFF, even
   ones that were on, so they don't run twice while my old account still runs them.
   Tell me which ones were on before, so I can turn them on later:
   Create these yourself; don't hand them to me to set up. Your scheduling tool may
   need loading first: search your tools for one that creates scheduled tasks before
   you decide you can't. Show me the list, wait for my OK, then create them all.
   - "cowork" and "cloud": create each with the same name, instructions word for
     word, frequency, approval mode and model.
   - "cowork" and "this-computer": these need a folder on my computer. If your
     scheduling tool can use my computer and its folders, create each one with that
     folder (ask me to connect the folder if it isn't). Otherwise show me each one's
     name, frequency, instructions and folder to set up in the Claude desktop app.
   Only if no scheduling tool turns up at all, show me each one to add under
   Scheduled, Set up manually.
   - "claude-code": these live at claude.ai/code/routines. Show me each one's name,
     instructions, trigger, repositories, cloud environment, connectors and model,
     then tell me to open that page,
     choose New task, then Create with Claude, and paste it in.

5. Artifacts. Publish each file in artifacts/ as an artifact in this account, keeping its
   title.

6. Memory.
   [Different email:] Save each line of memory.md to your memory of me.
   [Same email:] memory.md is only a backup; my memory comes over with the account move.
   Don't save it now. Just tell me it's there.

7. Then give me a short list of what's set up here, any app that still isn't
   connected, and what's still mine to do from by-hand.md.
```

## 2. Zip and hand over

Zip the whole `team-transfer` folder as `team-transfer.zip`. It's the only download.

Then send one closing message, in this order: the zip as a download, the paste-in line in its own code block so it copies in one click, then the checklist below, filled in. Leave out any checklist line that doesn't apply.

> **Your Team transfer is ready.** Download team-transfer.zip above.
>
> **Your paste-in line.** Copy it now. In your Team account you'll upload the zip and paste this with it:
>
> ```
> I'm moving to this Team account. Set up the attached team-transfer.zip by following its START-HERE.md. Copy everything exactly, and show me each list and wait for my OK before you create anything.
> ```
>
> [the checklist]

## 3. Checklist

> Your Team transfer is packed: [n] of your skills, [n] team skills for review, [n] scheduled tasks, [n] artifacts[, and your memory]. Nothing in this account changed.
>
> **Before you switch**
> 1. **Download** team-transfer.zip above.
> 2. **Save anything else you need** from this account: your Claude Sheets ([names]), entries saved in your artifacts, and files your scheduled tasks made.
>    [Same email] Very large chats and some newer ones (listed as "other chats" on the last screen) don't move and are deleted. Copy anything you need from them.
>    [Any old Claude Design projects] Move your old Claude Design projects into Claude first (Artifacts page, "Move to Claude"). Ones you don't move are left behind.
>    [Uses Personal Finance] Unlink your banks. Personal Finance isn't on Team plans.
>    [Uses Claude Duet] Save any Claude Duet notes you need. They don't move.
> 3. **Back up this account.** Settings, Privacy, Export data. Keep the file; it's your safety net.
>
> **In your Team account**
> 4. **Start a new chat**, upload team-transfer.zip, paste the line above, and follow along.
> 5. **Connect your apps**: click Connect on each app card it shows you and sign in: [needed app names].
> 6. **Set up by hand**: [plugins, computer-only tasks, projects from by-hand.md].
> 7. **Test it**: run one of your skills, open one scheduled task and check its instructions, open one artifact. Don't run a task now: your old account still runs it.
>
> **Last, once it all works**
> 8. [Same email] In the Team account, go to Settings, Account, Close your personal account (if you pay through Apple, look for Move to [your team]). Choose Bring what you can, check the last screen for what will and won't move, then click Move now. Use the web or desktop app; the phone app can't start the move. You'll be signed out everywhere; sign back in with the same email. Your chats, projects, Claude Docs and memory move over, and this account closes for good. This can't be undone, and you can't export from this account afterwards. If the move fails, try again or contact Anthropic support; don't choose Start fresh.
>    [Different email] Your chats and projects can't move to an account with a different email. Copy the projects and any chats you need by hand first, then cancel this plan when you're ready.
> 9. **Turn your scheduled tasks on** in the Team account ([names of tasks that were on]). Do this only after the step above, so they don't run twice.
>    [Same email, memory backup packed] If your memory didn't come over, upload team-transfer.zip in a new chat and ask Claude to save the lines in memory.md.
> 10. [Paid through Apple] Cancel this plan in your Apple ID settings. Apple keeps charging otherwise.
>
> Your team skills ([names]) are packed but not installed. [Owner: "Upload team-skills.zip in Organization settings, Library, Plugins, so the whole team gets them."] [Not owner: "Send team-skills.zip to your Team owner to upload in Organization settings."]
