{
  "path": "docs/access-mac-from-windows/", "group": "Connect your computers", "crumb": "Mac from Windows", "icon": "screen",
  "title": "How to Access a Mac from a Windows PC Remotely | FluxDesk",
  "description": "See and control your Mac from a Windows PC, at home or over the internet. Free setup, Mac shortcuts on a PC keyboard, sharp text and file transfer.",
  "heading": "How to access a Mac from a Windows PC",
  "lead": "Your Mac's screen in a window on your PC, with its shortcuts on the keys you know.",
  "related": ["docs/install-mac/", "docs/keyboard-shortcuts/", "docs/virtual-display/"]
}
---
## Set up the Mac

1. [Install FluxDesk on the Mac](/docs/install-mac/) and open it.
2. Open **Share**, choose the display and turn on **Keyboard and mouse**.
3. Allow **Screen Recording** and **Accessibility** when macOS asks. Without Accessibility you see the Mac but can't control it.
4. Choose **Create invitation** and send the link to your PC, for example in a message to yourself.

## Connect from the PC

1. [Install FluxDesk on Windows](/docs/install-windows/) and open it.
2. Paste the link under **Connect**.
3. Compare the six digits. On the Mac, check **Always allow this device to connect** if the PC is yours, then choose **Allow connection**.

![The Mac asks to compare six digits, with Always allow this device to connect checked](always-allow-device-unattended-access "Check the box for your own PC. Next time you connect with one click.")

From now on the Mac is under **Recent computers** on the PC, with a green mark when it is reachable.

![A list of recent computers with a Mac mini marked online](recent-computers-online-status "A green mark means the Mac is on, awake and will let you in.")

## Mac shortcuts on a PC keyboard

You don't have to relearn anything. FluxDesk knows both keyboards and does what you mean.

| You press on the PC | The Mac does |
|---|---|
| Ctrl+C, Ctrl+V, Ctrl+S | Command+C, Command+V, Command+S |
| Ctrl+Left or Ctrl+Right | Jumps a word, as Option does |
| Home and End | Start and end of the line |
| Alt+F4 | Closes one window, not the whole app |
| Ctrl+C in Terminal | Stops the program, or copies when text is selected |

Letters come out as you type them, with accents and AltGr, even if the Mac has another layout. What you copy on one computer is ready to paste on the other. If you use an Apple keyboard on the PC, choose **Sessions → Keyboard → Apple keyboard**.

## Get a sharp picture

A Retina display has many more pixels than most PC monitors. You can shrink the picture, or make the Mac use a size that fits your window.

- **Displays → Resolution → Match this window** picks the mode that fits best. Someone at the Mac has to allow it, unless you permitted display changes for your PC under **Settings → Allowed devices** there.
- **Video settings → Actual pixels** shows every pixel in its real size.

The Mac gets its own resolution back when you disconnect.

## A Mac mini without a monitor

This works, and the picture doesn't have to stay at the size macOS chooses for it. [Add a virtual screen](/docs/virtual-display/) and FluxDesk opens one at 1920 × 1080 in its own window. You don't need a dummy plug.

## Is Screen Sharing enough?

macOS has its own Screen Sharing, which Windows can reach with a VNC app. It fits when both computers are in the same private network.

| | Screen Sharing over VNC | FluxDesk |
|---|---|---|
| Over the internet | Needs a VPN or an open port | Works without either |
| Encryption of the picture | Depends on the VNC app | Always, end to end |
| Files, sound, several displays | Depends on the VNC app | Included |
| Reach the login window | Yes | Yes, when set up, except the FileVault screen |

FluxDesk has a [VNC viewer](/docs/vnc-viewer/) too, so you can use both from one app.

## If it doesn't work

- **A black or empty picture.** Allow Screen Recording on the Mac, then quit and reopen FluxDesk there.
- **You can see but not click.** Allow Accessibility on the Mac, and check that **Keyboard and mouse** was on when you made the link.
- **The Mac shows as offline.** It is asleep, or FluxDesk is closed there. Under **System Settings → Energy**, stop it from sleeping while it should be reachable.

More answers are under [troubleshooting](/docs/troubleshooting/).
