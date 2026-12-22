{
  "path": "docs/ai-agents/", "group": "More tools", "crumb": "AI agents (MCP)", "icon": "code",
  "title": "Remote Desktop MCP Server: Let AI Use a Computer | FluxDesk",
  "description": "Connect Claude Code, Codex, Cursor or VS Code to a remote desktop through MCP. The agent sees the screen, clicks and types, and you can stop it any time.",
  "heading": "Let AI agents use a remote computer",
  "lead": "FluxDesk has an MCP server built in. Your agent can see a screen, click, type and send files on any computer you can reach.",
  "related": ["docs/unattended-access/", "docs/self-hosted-server/", "docs/file-transfer/"]
}
---
The Model Context Protocol (MCP) is how AI agents use tools. With FluxDesk as one of those tools, an agent on your laptop can work on the PC in your office: test an installer on Windows, read a program that has no API, or look at why a machine misbehaves.

It is off until you turn it on.

## Set it up

1. In FluxDesk, open **Settings → Access**, choose **Set up…** beside **AI agents** and turn on **Allow AI agents**.
2. Choose your agent under **Connect an agent** and choose **Copy**.
3. Run the command once in a terminal, or put the text into the file FluxDesk names.

![The AI agents window with a setup command for Claude Code](mcp-server-ai-agents-setup "Your own command holds your key. Keep it private.")

For Claude Code it looks like this:

```sh
claude mcp add --transport http --scope user fluxdesk http://127.0.0.1:23589/mcp --header "Authorization: Bearer fdk_your_key"
```

Codex, Cursor, VS Code, Gemini CLI, Claude Desktop, Windsurf, Zed, GitHub Copilot CLI and opencode have their own entry in the list. An agent that starts a program instead of using an address can run `FluxDesk --mcp`.

## Try it

Save the other computer first, with [unattended access](/docs/unattended-access/), so the agent can connect without a code. Then ask, for example:

- *Connect to Office PC in FluxDesk and tell me which updates are waiting.*
- *Open the installer in Downloads on the test machine and take a screenshot of each step.*
- *Send report.pdf to the Mac mini.*

## What an agent can do

| Area | Tools |
|---|---|
| Computers | `list_computers`, `connect`, `disconnect`, `get_status`, `wait_for` |
| Screen | `screenshot`, `mouse`, `type_text`, `press_keys` |
| Files and clipboard | `send_files`, `clipboard` |
| Sharing this computer | `share_screen`, `approve_connection`, `stop_sharing`, `allowed_devices` |
| Settings and help | `settings`, `session_control`, `search_help`, `read_log` |
| Every other window | `ui_snapshot`, `ui_act`, `ui_screenshot` |

## Stay in control

- The toolbar shows **AI agents on** and the name of the agent while it works. You see each step in the window.
- Turn the switch off and every agent stops at once.
- The server only listens on your own computer. Every request needs the key, and web pages can't reach it.
- **New key** shuts out every agent you set up before.
- The log notes which agent connected and what it changed, not what it typed or saw.

> **Think before you allow it.** An agent can do what you can, on every computer you can reach. Text on a screen can try to mislead it. Give it a test machine or an account with few rights, watch what it does, and keep it away from banking and passwords.

FluxDesk speaks MCP 2026-07-28 and the versions back to 2024-11-05. Not every agent has been tried yet. If yours has trouble, [let us know](https://github.com/Fluxdeskk/FluxDesk/issues).
