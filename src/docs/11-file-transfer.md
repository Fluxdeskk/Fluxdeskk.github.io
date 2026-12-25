{
  "path": "docs/file-transfer/", "group": "Work in a session", "crumb": "File transfer", "icon": "folder",
  "title": "Transfer Files Between Two Computers Remotely | FluxDesk",
  "description": "Send files and folders between Windows, Mac and Linux in a remote session: drag and drop, copy and paste, or share a whole folder as a drive.",
  "heading": "Transfer files between two computers",
  "lead": "Drop a file on the other screen and it is there. Encrypted on the way and checked on arrival.",
  "related": ["docs/remote-printing-usb/", "docs/keyboard-shortcuts/", "docs/access-windows-from-mac/"]
}
---
## Turn it on

Files are on when you select **Use this computer** before you show the code. They go in both directions. The switch is **Share → Copy files both ways**. For a saved device, check **Always let this computer in** at the approval, and files are ready on every later visit.

## Drag and drop

Drag files or folders from your computer onto the remote window, up to 96 at once. They land where you drop them: on the desktop, in an open folder window or on a folder icon. This works in Explorer on Windows, in the Finder on a Mac, and on Linux with X11 on the desktop and in Files. It needs keyboard and mouse control. Where a place can't be used, files go to **Downloads → FluxDesk**.

The session tells you where a file went.

## Drag files out of a session

It works in the other direction too. Drag a file or folder in the remote picture out of its window and drop it on your own desktop, in a folder, or in the window of another session. The original stays where it is. In full screen, hold it against the edge of the screen for a moment and let go there.

This is new in 1.0.1. Both computers need that version, and the session needs keyboard and mouse control.

## Copy and paste

Copy files on your computer, click into the remote window and paste. They arrive as if you had dropped them there. This works from the viewer to the host.

## Send with a shortcut

Press **Ctrl+Alt+F** (**Command+Option+F** on a Mac) or choose **Send file** in the session menu. The person at the host has the same button in the sharing window. For folders, open **Sessions → Session tools → Files → Folder**.

![The Files tab of the session tools with buttons for files, folders and shared drives](remote-file-transfer "Session tools → Files. Both sides have the same buttons.")

Files arrive in **Downloads → FluxDesk** and nobody has to accept them. If you want to choose a place each time, turn on **Ask where to save each file** on the receiving computer.

## Work with your own folder over there

Sending copies back and forth gets tiresome when you edit a file. Share the folder instead:

1. On the viewer, open **Session tools → Files → Share a folder as a drive…**.
2. Choose the folder, and whether the other computer may change files in it.
3. Someone at the host accepts.

It opens there as a network drive in File Explorer, Finder or the Linux file manager, and programs save directly into your folder. It goes away when the session ends. Windows only copies files up to 50 MB from such a drive unless you change its settings.

## Limits

| | |
|---|---|
| One file | Up to 1 TiB. With 1.0.0 on one side, 1 GiB |
| One folder | As many files as it has. With 1.0.0 on one side, 128 MiB and 2,048 entries |
| Files in one drop | 96 |
| Existing files | Never replaced. The copy gets a number, as in `report (1).txt` |

If one computer still has 1.0.0, use a shared folder for anything bigger.

## If the connection breaks

A short interruption doesn't matter. The transfer goes on when the session does. For big files on an unsteady connection, prepare for a full break:

1. On the receiving computer, turn on **Ask where to save each file**.
2. In the Save window, open **More options** and check **Keep a .fluxpart file on disconnect**.
3. After you reconnect, offer the same file again and choose **Resume from partial…**.

## Is the file complete and safe?

FluxDesk compares the SHA-256 of every file before it appears in your folder, so a damaged file never looks finished. It never opens or runs what it receives. Still, treat a file from a stranger as you would treat an attachment.

Text and pictures are faster with [copy and paste](/docs/keyboard-shortcuts/#copy-and-paste-between-computers).
