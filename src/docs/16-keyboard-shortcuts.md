{
  "path": "docs/keyboard-shortcuts/", "group": "Work in a session", "crumb": "Shortcuts and clipboard", "icon": "keyboard",
  "title": "Send Ctrl+Alt+Del and Shortcuts in Remote Desktop | FluxDesk",
  "description": "How to send Ctrl+Alt+Del to a remote computer, use Alt+Tab and Mac shortcuts across systems, and copy and paste text, pictures and files.",
  "heading": "Ctrl+Alt+Del, shortcuts and copy and paste",
  "lead": "Every key in one place, for Windows, Mac and Linux.",
  "related": ["docs/multiple-monitors/", "docs/file-transfer/", "docs/access-mac-from-windows/"]
}
---
## Send Ctrl+Alt+Del

Your own Windows keeps this combination for itself, so it never reaches the other computer. Use the menu instead: **Sessions → Keyboard → Send Ctrl+Alt+Del**.

Windows only accepts it from trusted programs. The entry is there when the PC you control has one of these:

- [Access before sign-in](/docs/unattended-access/#3-reach-it-before-anyone-signs-in) is set up. This is the usual way.
- Its administrator permits it and **Allow Ctrl+Alt+Del with keyboard control** is on under **Settings → Access → Startup and sign-in**.

If the remote computer itself shows another Remote Desktop window, click into that window and choose **Ctrl+Alt+Del in Remote Desktop**. Only need the Task Manager? Right-click the taskbar of the remote computer and choose it there.

## Shortcuts of FluxDesk

| Action | Windows and Linux | Mac |
|---|---|---|
| Session menu | Ctrl+Alt+M | Command+Option+M |
| Full screen | F11 | F11 |
| Send a file | Ctrl+Alt+F | Command+Option+F |
| Go to a display | Ctrl+Alt+1 to 9 | Command+Option+1 to 9 |
| Show all displays | Ctrl+Alt+0 | Command+Option+0 |
| Performance | Ctrl+Alt+S | Command+Option+S |
| Hold or release the mouse in games | Ctrl+Alt+G | Command+Option+G |
| Find a tool or setting | Ctrl+K | Command+K |
| Help | F1 | F1 |

**Esc** goes to the other computer, also in full screen. Use **F11** to leave full screen.

![Quick find with the results File sharing and Session options](quick-find-tools "Ctrl+K finds every tool, setting and saved computer.")

## Alt+Tab and the Windows key

In full screen, **Alt+Tab**, the **Windows key** and **Command+Tab** go to the other computer. In a window, they stay on yours. Change this under **Sessions → Keyboard → Alt+Tab, Windows key and Command+Tab**. **Ctrl+Alt+Del** and **Windows+L** always act on your own PC.

On a Mac, FluxDesk needs Accessibility permission for this. Wayland desktops keep their own shortcuts.

## Between Mac and Windows

The keyboard sets itself up. FluxDesk knows which computer and keyboard is on each side and does what you mean.

| You press | On the other computer |
|---|---|
| Ctrl+C, Ctrl+V on a PC, with a Mac | Command+C, Command+V |
| Home and End on a PC, with a Mac | Start and end of the line |
| Command+Left on a Mac, with Windows or Linux | Home |
| Option+Left on a Mac, with Windows or Linux | Ctrl+Left, one word back |
| A letter the other layout doesn't have | That letter, also with accents and AltGr |

- With an Apple keyboard on a PC, or a PC keyboard on a Mac, choose the right one under **Sessions → Keyboard**.
- To exchange two keys, use **Sessions → Keyboard → Swap keys on this display**.
- To type Japanese or Chinese with the input method of your own computer, turn on **Sessions → Use local keyboard layout for text**.

## Copy and paste between computers

Copy text or a picture on one computer and paste it on the other. There is nothing to set up.

- **Text** can have up to 4 MiB, and **pictures** up to 40 megapixels.
- **Files** you copy on your computer can be pasted into the remote window, if files are allowed. See [file transfer](/docs/file-transfer/).
- **Several computers** at once work too. Copy on one remote computer and paste on another.
- **Passwords** from a password manager are only sent when you paste them, not when you copy them. FluxDesk can't recognize every secret, so turn off **Sync new text both ways** in the session tools before you copy something private by hand.

To leave the clipboard out of a share completely, clear **Clipboard text and images** under **Share → Session options**.

![Session options with chat, clipboard, files, recording and limits](session-options-limits-watermark "Session options decide what a share may do.")

## When keys seem stuck

If the connection drops for a moment, FluxDesk releases all held keys on the other side. If a key still seems to be down, press and release it once.
