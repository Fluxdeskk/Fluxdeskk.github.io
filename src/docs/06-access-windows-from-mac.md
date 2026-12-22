{
  "path": "docs/access-windows-from-mac/", "group": "Connect your computers", "crumb": "Windows from a Mac", "icon": "screen",
  "title": "How to Control a Windows PC from a Mac | FluxDesk",
  "description": "Use a Windows PC from your Mac, even with Windows Home. Free remote control with Ctrl+Alt+Del, administrator prompts, sound and drag-and-drop files.",
  "heading": "How to control a Windows PC from a Mac",
  "lead": "Run Windows programs on the PC and use them from your MacBook, wherever you are.",
  "related": ["docs/install-windows/", "docs/unattended-access/", "docs/remote-gaming/"]
}
---
## FluxDesk or the Windows App?

Microsoft's Windows App for Mac connects to the Remote Desktop feature of Windows. It is a good choice inside a company network with Windows Pro. FluxDesk covers the other cases.

| | Remote Desktop with Windows App | FluxDesk |
|---|---|---|
| Windows Home as the host | [No](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access) | Yes |
| From another network | Needs a VPN, a gateway or an open port | Works without them |
| The screen at the PC | Locked while you work | Stays on, or dark with [privacy mode](/docs/privacy-mode/) |
| Someone there can watch and help | No | Yes |
| Sign-in | Windows account | A device you allowed, checked by key |

## Set up the PC

1. [Install FluxDesk on Windows](/docs/install-windows/) and open it.
2. Open **Share**, choose the displays and turn on **Keyboard and mouse**. Turn on **System audio** to hear the PC, and **File sharing** to move files.
3. Choose **Create invitation** and send yourself the link.

## Connect from the Mac

1. [Install FluxDesk on the Mac](/docs/install-mac/). To control another computer it needs no Screen Recording or Accessibility permission.
2. Paste the link under **Connect**.
3. Compare the six digits. On the PC, check **Always allow this device to connect** for your own Mac, then choose **Allow connection**.

![A remote computer in a window on a Mac, with the session menu open](remote-session-controls "The session menu with the Mac shortcuts. Command+Option+M opens it.")

## Windows keys on a Mac keyboard

- **Command+C**, **V** and other everyday shortcuts work as **Ctrl+C** and **V** on the PC. **Command+Left** goes to the start of the line and **Option+Left** jumps a word.
- **Command+Tab** switches programs on the PC in full screen, and on your Mac in a window. In full screen this needs Accessibility permission for FluxDesk.
- **Ctrl+Alt+Del** is under **Sessions → Keyboard → Send Ctrl+Alt+Del**. It needs access before sign-in, or a PC that allows it in its startup settings.
- **Command+Option+1** to **9** jumps to a display of the PC.

[Keyboard shortcuts](/docs/keyboard-shortcuts/) lists them all.

## Get past the lock screen and administrator prompts

Windows doesn't let ordinary apps touch the lock screen or its administrator prompts. If you want to reach the PC after a restart, set up **access before sign-in** once while you are there: **Settings → Startup and sign-in → Set up access before sign-in**. Your Mac can then sign in to Windows, answer prompts and use programs that run as administrator. See [unattended access](/docs/unattended-access/).

## Move files between the two

Drag a file from Finder onto the PC's desktop or into an open folder there, and it lands in that place. You can also copy it in Finder and paste it over the PC's window. In the other direction, choose **Send file** on the PC, and it arrives in **Downloads → FluxDesk** on the Mac. [File transfer](/docs/file-transfer/) covers folders and shared drives.

## Give a small MacBook more room

- **F11** or **Full screen** in the menu uses the whole display.
- Several displays of the PC open in separate windows. See [multiple monitors](/docs/multiple-monitors/).
- **Displays → Resolution → Match this window** makes the PC use a size that fits.
