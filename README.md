# Community Sidekick for beehiiv

**What could your readers do together that you can’t do for each of them individually?**

Community Sidekick is a community strategist who can also help you run your community. Find out what connects your readers, plan a launch, or bring a quiet group back to life.

An unofficial plugin by [Alifya Valiji](https://github.com/avaliji), Head of Community Product at beehiiv

## Start here

Paste this into **Claude Code**, **Codex** or **Grok Build** on your computer.

```text
Install Community Sidekick from https://github.com/avaliji/community-sidekick
```

When Sidekick asks if you’re ready, reply **yes**. If you need a new chat, say **“Start Community Sidekick.”**

Using **Claude chat**? [Download the skill ZIP](https://github.com/avaliji/community-sidekick/releases/download/v0.11.1/community-sidekick-claude-v0.11.1.zip) and follow the upload steps below.

<details>
<summary>Other ways to install · Claude chat, terminal commands and troubleshooting</summary>

### Claude chat

Keep the downloaded file zipped. In Claude, choose **Plugins → Add → Upload plugin** and enable it. If you see **Customize**, use **Skills → + → Create skill → Upload a skill**. [Claude’s upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

In a new chat, say **“Start Community Sidekick.”**

### Claude Code

**In the terminal**, type `/plugin install` in Claude Code, then add the repo address as shown below.

```text
/plugin install avaliji/community-sidekick
```

**Already installed?** Start a conversation anytime with “Use Community Sidekick. Where should I start?” Or run the plugin’s slash command with your question.

```text
/beehiiv-community-sidekick:community-sidekick What could my readers build together?
```

**Command missing?** Run `/reload-plugins` in Claude Code or start a fresh session. If the desktop app doesn’t show slash commands, start a new Code chat and use the plain-language prompt above.

[Direct GitHub installation](https://code.claude.com/docs/en/plugins/install) requires Claude Code v2.1.337 or later. On older versions with plugin support, enter these two commands separately. The first adds this repo as a plugin source.

```text
/plugin marketplace add avaliji/community-sidekick
```

```text
/plugin install beehiiv-community-sidekick@beehiiv-community
```

### Codex

Run these in your terminal. Then open a fresh chat and type `$community-sidekick`.

```sh
codex plugin marketplace add avaliji/community-sidekick
codex plugin add beehiiv-community-sidekick@community-sidekick
```

### Grok Build

The chat prompt installs the skill for your local user. Grok may ask you to approve a download or file operation.

**Desktop plugin**

Open **Customize** in the sidebar and choose **From GitHub Repository**. Paste this URL into the import dialog.

```text
https://github.com/avaliji/community-sidekick
```

Select **beehiiv-community-sidekick** and choose **Install**. Open a new chat, type `/` and select **community-sidekick**.

```text
/community-sidekick
```

If the import option is missing, check [Grok’s desktop skills guide](https://docs.grok.com/build/agents-window/skills). The desktop app and terminal tool install separately.

**Terminal**

Run this in your system terminal with the [Grok CLI](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md) installed. The trust flag enables the plugin, so review the source first.

```sh
grok plugin install avaliji/community-sidekick#plugins/beehiiv-community-sidekick --trust
```

Start a fresh Grok session and select Community Sidekick from the slash menu.

</details>

## Purpose

Imagine you write a newsletter for interior designers. You’ve spent years showing readers beautiful finished rooms. What if you invited them to share the messy part?

> “The sofa we spec’d is out of stock, the client moves in next week, and the budget is spoken for. What would you do?”

For a designer working solo, that conversation could feel like having a team to turn to.

Sidekick looks for that opportunity in **your** audience. With beehiiv connected, it compares who subscribes, who joins and who speaks up. Then it helps you decide what’s worth doing with the time you have.

## How to use it

Bring a newsletter link and a question. No beehiiv account yet? Ask Sidekick to work from your public archive.

| If you’re wondering… | Try asking… |
| --- | --- |
| Should I start a community? | “Readers keep asking how other freelancers price their work. I have an hour a week. What could I try with them?” |
| Would people pay? | “My workshops sell out, but people rarely watch the replays. What would make a membership worth renewing?” |
| Why is it so quiet? | “People rarely post, but they keep renewing. How can I find out what they value before I change anything?” |
| Should I move platforms? | “What would I gain by moving from Circle to beehiiv, and what might my members miss?” |
| What could you take off my plate? | “Find a helpful exchange from this week and draft a short roundup for my next issue.” |

**Want to see the plan?** Ask for a **Community Blueprint** you can open in your browser.

**Picking this up later?** Say “Save our plan as a Community Brief.” Attach the brief in a new chat and ask Sidekick to pick up where you left off.

## What’s inside

![The Sidekick Library. Twelve specialist guides covering identity and trust, audience insights, readiness, member value, pricing, founding members, launch, introductions, events, engagement, growth and evaluation.](library.svg)

[Explore the field guide](plugins/beehiiv-community-sidekick/skills/community-sidekick/SKILL.md) · [Browse the specialist guides](plugins/beehiiv-community-sidekick/skills/community-sidekick/references/specialists) · [Read the research library](plugins/beehiiv-community-sidekick/skills/community-sidekick/references/library/index.md)

## What Sidekick can access

Sidekick can use your assistant’s web search and [beehiiv connection](https://github.com/beehiiv/agents#readme) to research your publication, audience patterns and existing community. Claude chat users can [connect beehiiv here](https://claude.com/marketplace/connectors/beehiiv). Say “Use only what I paste here” to skip connected accounts and web research.

Email is optional. Sidekick asks before reviewing replies to your last 12 newsletters, or fewer if you choose. You can skip it and keep going.

You can plan in chat. When you ask Sidekick to make a change, it uses your existing beehiiv permissions. Sending invitations can email real people and trigger reminders. Ask for a preview if you want to review first.

<details>
<summary>Downloads and updates · v0.11.1</summary>

[Release files](https://github.com/avaliji/community-sidekick/releases/tag/v0.11.1) · Choose the Claude ZIP for chat or extract the pilot ZIP for a local installation.

- **Claude Code** · Open `/plugin`, select the installed plugin and choose **Update now**.
- **Claude chat** · Upload the new skill ZIP and disable any older copy.
- **Codex** · For a Git install, run `codex plugin marketplace upgrade community-sidekick`, then `codex plugin add beehiiv-community-sidekick@community-sidekick`.
- **Grok Build** · Check the installed plugin in `/marketplace`.

Start a fresh chat after updating.

</details>

<details>
<summary>Setup notes for AI assistants</summary>

For Grok Build desktop chat, follow the local skill instructions below. For other apps, use the matching installation method above. Install for the current app and verify quietly. Once installed and usable, respond only with “Community Sidekick is installed 👋 Ready to get started?” and wait for the publisher’s reply before starting research. If this was already said, a yes starts the session without a second greeting. If blocked or awaiting a reload, give only the next action. Keep required approvals and important warnings visible.

**Grok Build desktop chat**

When the user requests installation in Grok Build desktop chat, use the local skill path below. Skip CLI probes and web searches for installation instructions. Respect the host’s permission prompts.

1. Use an already loaded Sidekick. Otherwise check only `~/.cursor/skills/community-sidekick/` once. Skip broad file searches, agent creation and plugin inventories. If absent, clone `https://github.com/avaliji/community-sidekick.git` into a temporary folder and copy the entire `plugins/beehiiv-community-sidekick/skills/community-sidekick/` folder into `~/.cursor/skills/`, including the references and blueprint files. Never overwrite an existing copy.
2. Verify the installed `SKILL.md` and `references/discovery.md` are readable. Read the welcome instructions from `SKILL.md` directly if needed. When ready, respond only with “Community Sidekick is installed 👋 Ready to get started?” and wait. No publication or connector checks yet.
3. If installation is blocked or incomplete, explain just the next step. Never claim an installation that didn’t happen.

[Local skill folders in Grok Build](https://docs.grok.com/build/agents-window/help/customization/skills)

</details>

## Feedback

I’d love to know what Sidekick helped you see about your readers, or where it missed the mark. [Send me feedback](https://beehiiv.typeform.com/to/r7LrFDTJ).

This is an independent pilot with limited testing. It isn’t officially endorsed by beehiiv.
