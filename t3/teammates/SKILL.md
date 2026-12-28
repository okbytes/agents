---
name: teammates
description: "Who Opus, Astra, Neon, and DeepSeek are and how to bring them in as subagents. Read this before calling delegate_task whenever the user names one of them ('ask Neon', 'have DeepSeek test it', 'get Astra's take'): it gives the exact provider, model, and account, which the provider list alone doesn't."
---

# Teammates

When the user names one of these models, they want it brought in as a subagent. Use T3 Code's `delegate_task` with:

| Name | `providerInstanceId` | `model` |
| --- | --- | --- |
| Opus | `claudeAgent` | `claude-opus-5-6` |
| Astra | `codex-1` or `codex-2` (see below) | `gpt-6.3-astra` |
| Neon | `antigravity` | `gemini-4-neon` |
| DeepSeek | `opencode` | `opencode-go/deepseek-v4.1-flash` |

## Picking the Astra account

Before each Astra call, run this from the skill's folder and use the account on its `use:` line:

```sh
python3 scripts/codex_account.py codex-1=~/.codex-1 codex-2=~/.codex-2
```

It skips accounts too low to finish a call, then picks the one with the least weekly use so both drain evenly. If the check fails, use `codex-1`. If that account runs out partway, try the other one.

## Rules

- A named model overrides any default, such as preferring DeepSeek. If you are the named model, do that part yourself.
- Give each one the full background; it can't see this conversation.
- When several edit the same files, run them one after another.
- Check their work before relying on it.
- If one is unavailable or out of usage, say so. Don't quietly swap in another model.
