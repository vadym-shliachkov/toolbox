# toolbox

A Claude Code and Codex plugin with everyday writing skills, all under one name:

| Command | What it does |
|---|---|
| `/toolbox:html-email` | Turns text and instructions into a polished, self-contained HTML email, with a subject line and preview text, that pastes cleanly into Spark Mail and still renders in Gmail, Outlook and Apple Mail. |
| `/toolbox:human-natural-editor` | Edits a text the way an experienced human editor would: varied rhythm, plain precise wording, real transitions, a clear point, while keeping the meaning, facts and the author's voice. Any language. |

Both skills also trigger on their own when you ask for what they do ("make this an email", "make this sound more natural").

## Requirements

- `html-email`: Python 3 to run the linter (`scripts/lint_email.py`). On Windows, `scripts/copy_html.ps1` copies the result to the clipboard as rich HTML, ready to paste.
- `human-natural-editor`: nothing.

## Install

Claude Code:

```bash
claude plugin marketplace add https://github.com/vadym-shliachkov/toolbox.git
claude plugin install toolbox@toolbox
```

Codex:

```bash
git clone https://github.com/vadym-shliachkov/toolbox.git
codex plugin marketplace add ./toolbox
```

Then enable `toolbox` from the plugin list in the Codex app, or add to `.codex/config.toml`:

```toml
[plugins."toolbox@toolbox"]
enabled = true
```

## Use

```text
/toolbox:html-email Announce the new office hours to our clients: ...
/toolbox:human-natural-editor <paste your draft>
```

In Codex, mention the skill (`$html-email`, `$human-natural-editor`).

## Layout

```text
.claude-plugin/marketplace.json     Claude Code marketplace
.agents/plugins/marketplace.json    Codex marketplace
plugins/toolbox/
  .claude-plugin/plugin.json        Claude Code plugin manifest
  .codex-plugin/plugin.json         Codex plugin manifest
  skills/
    html-email/                     SKILL.md, references/, scripts/
    human-natural-editor/           SKILL.md
```

## License

MIT
