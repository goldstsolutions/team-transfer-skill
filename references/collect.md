# Collect

Loaded at Step 4. Write only what the user chose and the account move won't carry. Skip a file when nothing goes in it.

```
team-transfer/
├── skills/                       Step 5 puts <plugin-name>.zip and team-skills.zip here
├── scheduled-tasks/tasks.json    one entry per kept task: every field recorded, instructions
│                                 word for word, plus "kind": "cowork" or "claude-code" and
│                                 "runs": "cloud" or "this-computer"
├── artifacts/<title>.html        the full page of each artifact to pack: same email, the kept ones
│                                 that won't move; different email, every kept one
├── memory.md                     different email, or same email and the user wants a backup
├── connectors.md                 every app from the inventory plus any the user added in Part 6,
│                                 one line each: name, status ("needed", "needed but not connected",
│                                 "added by you" or "not used"), the kept skills, tasks and artifacts
│                                 that need it; a custom one also gives its address (if read) and
│                                 sign-in type
└── by-hand.md                    projects, plugins, computer-only tasks, and tasks with missing
                                  instructions, that the user sets up by hand
```

Personal skill folders aren't copied here; Step 5 reads them where they're installed.

Read each artifact's page now, only for the ones being packed. Artifact file names: the artifact's title, lowercase, spaces as hyphens. Two with the same title: add -2, -3.
