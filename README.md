# Team Transfer — a free Claude skill

Moving from a personal **Claude Pro, Max or Ultra** plan to a **Claude Team** account? If both use the
same email, the account move brings your chats, projects, Claude Docs and memory, but it leaves a lot behind: your skills, scheduled tasks,
connected apps, and some artifacts.

This skill finds everything that won't move on its own, asks you what to keep, and packs it into
one zip plus one paste-in line that sets it all up again in your Team account. Nothing in your
personal account is changed.

## How to use it

1. **Download** it: click the green **Code** button above, then **Download ZIP**. (Or grab
   [`team-transfer.skill`](https://github.com/goldstsolutions/team-transfer-skill/raw/main/team-transfer.skill) — either works.)
2. In your **personal** Claude account, open **Plugins** in the left sidebar, click **Add**, choose
   **Upload plugin**, and drop the file in. No need to unzip it.
3. Start a new chat and say: **"move my setup to the team account"**.
4. Answer its questions one at a time. At the end you get `team-transfer.zip` and a line to paste
   into your Team account, plus a checklist for the switch.

Needs **Code execution and file creation** turned on (Settings → Capabilities). If it isn't, the
skill tells you and can walk you through it: send `/team-transfer --setup`.

## What's inside

| File | What it does |
|---|---|
| `SKILL.md` | The workflow: setup check → inventory → interview → collect → package → hand over |
| `references/` | The step-by-step instructions Claude loads at each stage |
| `scripts/package_plugin.py` | Packs your skills, unchanged, into a plugin zip for the Team account |

## Want help rolling Claude out to your team?

Gold St Solutions helps professional services firms set up Claude so the whole team gets
consistent results. Book a free AI audit at [goldstsolutions.com](https://goldstsolutions.com/).

## License

MIT — see [LICENSE](LICENSE).
