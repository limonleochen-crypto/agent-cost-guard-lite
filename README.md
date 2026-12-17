# Agent Cost Guard Lite (Free)

**Your AI agents are spending money while you sleep. Do you know how much?**

A tiny, zero-dependency Python script that logs token usage locally and
warns you at 80% and 100% of your monthly budget. No account, no cloud,
no subscription — your data never leaves your machine.

## Quick start

```bash
# Log one call: model, input tokens, output tokens
python3 cost_guard_lite.py log claude-sonnet 120000 8000
# → logged $0.4800
# → This month: $0.48 / budget $50 (1%)

# Set your monthly budget (USD)
python3 cost_guard_lite.py budget 100

# Check where you stand
python3 cost_guard_lite.py report
```

Built-in price table covers common models (GPT-4o / 4o-mini, Claude
Sonnet / Haiku, Gemini Flash); edit `PRICES` in the script for your own
providers. Usage is stored in `~/.agent-cost-guard-lite.json`.

## Want the full version?

**[Agent Cost Guard — €29 one-time](https://superlistskills.gumroad.com/l/agent-cost-guard)**
adds the agent skill integration (drop it into your AI agent's skills
folder so logging and budget checks happen as part of its workflow),
setup guide, and updates. Buy once — comparable observability tools
charge $19–79/month.

More practical tools for AI workflows and cross-border trade:
**[superlistskills.gumroad.com](https://superlistskills.gumroad.com)**

## 中文

本地记账的 AI 成本守卫：一条命令记录 token 用量，月预算用到
80%/100% 自动提醒。零依赖、数据不出机器。

```bash
python3 cost_guard_lite.py log claude-sonnet 120000 8000
python3 cost_guard_lite.py budget 100
python3 cost_guard_lite.py report
```

完整版（含 Agent 技能集成与更新）€29 买断：
https://superlistskills.gumroad.com/l/agent-cost-guard

## License

MIT — free to use, modify, and share.
