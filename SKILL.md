---
name: team-transfer
description: Moves a personal Pro, Max or Ultra Claude setup into a Team account. Interviews the user one topic at a time, then packages everything the account move won't carry into one bundle and one paste-in prompt. Trigger on "move my setup to the team account", "transfer to Claude Team", "migrate my Claude account", "package my skills for the team plan", or with --setup.
---

# Team Transfer

Interviews the user, then hands over one bundle and one prompt that rebuild in the Team account whatever the account move leaves behind.

Runs in the **personal** account. If the user says they're in the Team account, tell them to start this in the personal account, and stop.

## Workflow

1. **Setup check.** Check each piece in [references/setup.md](references/setup.md) without changing anything. A required piece missing: stop with that file's message. A partial piece missing: go on and name what will be skipped. `--setup` in the message: follow that file's guided setup instead of a run.
2. **Inventory.** Read [references/inventory.md](references/inventory.md) and list what's in the account. Read only; sort nothing into "personal" or "team" yet.
3. **Interview.** Read [references/interview.md](references/interview.md). Send its parts one message at a time, in order, and wait for each answer before the next. Skip a part with nothing in it. Never ask a follow-up or recap an answer: use the defaults in that file and move on.
4. **Collect.** Read [references/collect.md](references/collect.md) and write only what the user chose and the account move won't carry, in the layout it gives. A file that looks like it holds a password, API key or token: name it to the user and ask whether to include it before going on.
5. **Package skills.** Pass only the skill folders the user chose in Part 2, never every installed skill; check the count matches what you told them you're packing. For the skills the user called theirs, run `python3 scripts/package_plugin.py <plugin-name> team-transfer/skills/<plugin-name>.zip <skill-folder>...` (`<plugin-name>` is the Package name in interview.md). For the skills the user called team skills, run it again with `team-skills` and `team-transfer/skills/team-skills.zip`. A FAIL: never edit, rename or drop a skill to fix it. Tell the user what failed and ask what to do, then re-run. Skip a run with no skills in it.
6. **Bundle and hand over.** Follow [references/handoff.md](references/handoff.md): one zip, and one closing message with the paste-in line and the checklist. The zip's START-HERE.md runs the Team side on its own: one section per message (apps, skills, artifacts, tasks, memory, projects), no approval stops, since the user already chose everything here.

## Hard rules

- Never change, delete, pause or rename anything in the personal account.
- Never close, move or downgrade any account, or click anything that does. The user moves the account last, after testing.
- Team skills are never installed by the prompt. The owner uploads them for the team in Organization settings.
- Copy skills, task instructions and artifacts exactly. Never edit, rename or "improve" them.
- Never put a password, API key or token in the bundle without the user's yes for that file.
- Don't guess: anything you can't read, list it for the user instead of filling it in.

## Handoff

Done when the user has the bundle, the paste-in line and the checklist. Next: the user opens a new chat in the Team account, uploads the bundle and pastes the line.
