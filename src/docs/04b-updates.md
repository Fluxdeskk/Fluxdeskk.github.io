{
  "path": "docs/updates/", "group": "Get started", "crumb": "Updates", "icon": "down",
  "title": "How to Update FluxDesk on Windows, Mac and Linux | FluxDesk",
  "description": "Update FluxDesk with one click on Windows, macOS and Linux. What stays, how each update is checked, and how to turn off the automatic check.",
  "heading": "Update FluxDesk",
  "lead": "One click, one restart. Your settings and saved devices stay.",
  "related": ["docs/unattended-access/", "docs/troubleshooting/", "docs/install-windows/"]
}
---
## Install an update

FluxDesk looks for a new version a few times a day. When there is one, **Update available** appears at the top of the window.

1. Choose **Update available**, or open **Settings → Updates**. The window shows what is new.
2. Choose **Update now**. You can keep working and stay connected meanwhile.
3. FluxDesk restarts once, as soon as no session is open. **Restart now** doesn't wait.

![The updates window in FluxDesk](update-remote-desktop-app "The updates window shows what is new before you install it. The text here is an example.")

Computers with [saved access](/docs/unattended-access/) connect again by themselves after a few seconds. Someone who came with an invitation needs a new one. Update both computers, because new features need the same version on each side.

## How each system handles it

| Your copy | What happens |
|---|---|
| Windows ZIP, Linux tarball | The files change in the same folder. If the folder needs an administrator, your system asks once. |
| Mac app | It changes in place. A copy in Downloads or on the Desktop moves to **Applications** first. |
| Flatpak | FluxDesk downloads the bundle and opens it in your software center. |
| Built from source | FluxDesk tells you about the new version. You update it yourself. |

If you set up access before sign-in, or at the login window of a Mac, choose **Finish update** afterwards. An administrator then updates that copy too.

## If something goes wrong

- A download that stops continues where it was.
- A file that doesn't match its checksum is never installed.
- If the new version doesn't start, the earlier one comes back by itself and tells you.

## Turn off the check

Clear **Check automatically** in the updates window. GitHub sees your IP address and your version when FluxDesk looks for updates, as with any download.

## Usage statistics are your choice

At the first start, FluxDesk asks whether it may count you. If you agree, it reports the version, the system and the processor type, at most once a day. It never sends names, computers, files or anything about your sessions. If you don't agree, it sends nothing. Change your answer under **Settings → Share anonymous usage statistics**.
