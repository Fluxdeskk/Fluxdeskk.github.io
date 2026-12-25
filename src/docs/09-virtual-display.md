{
  "path": "docs/virtual-display/", "group": "Work in a session", "crumb": "Virtual screens", "icon": "addscreen",
  "title": "Add a Virtual Monitor or Run a Headless PC | FluxDesk",
  "description": "Add up to four virtual monitors to a remote Windows PC, Mac or Linux computer, and use a headless Mac mini or server without an HDMI dummy plug.",
  "heading": "Add a virtual monitor to a remote computer",
  "lead": "A second screen for a laptop, or the first one for a computer that has none. No dummy plug.",
  "related": ["docs/multiple-monitors/", "docs/access-mac-from-windows/", "docs/unattended-access/"]
}
---
A virtual screen behaves like a real monitor. You can drag windows onto it, and it has its own window on your side. That gives you two uses: more room on a remote laptop, and a proper screen for a computer without a monitor.

## Add a screen

1. Connect with **Use this computer** allowed.
2. Open the session menu and choose **Displays → Add virtual screen**.
3. If you have several monitors, choose the one where the new window should open.

![The Displays menu of a session with Add virtual screen at the top](add-virtual-screen-menu "Add virtual screen is the first entry under Displays.")

With control, nobody has to confirm it at the other computer, so it also works when nobody is there. In a view-only session the host is asked first.

![Two session windows side by side: the original display and a new virtual screen with a code editor](virtual-second-monitor-remote-desktop "The original display on the left, the new virtual screen on the right.")

A session can have up to four. Each opens to the right of the last, in a size that fits your monitor. Remove one under **Displays**, and the windows on it move to the main display. When you disconnect, all of them go away in the same way.

## A headless Mac mini, PC or server

A computer without a monitor often has no usable screen at all, or a small one it chose by itself. People buy HDMI dummy plugs to work around that. A virtual screen does the same without hardware.

- **Mac mini or Mac Studio.** macOS keeps a placeholder screen when no monitor is attached. FluxDesk shows it and lets you add virtual screens beside it. The picture may pause for less than a second when you add the first one.
- **Windows PC.** The first virtual screen needs an administrator once. Do this before you unplug the monitor: **Settings → Access → Startup and sign-in → Set up… → Set up virtual screens**. After that, screens open without a prompt.
- **Linux.** On X11 with RandR 1.5 or newer. A machine that never starts a desktop has nothing to share.

Set up [unattended access](/docs/unattended-access/) while a monitor is still connected. You need to see the approval once.

## What each system needs

| System | Needs | Size |
|---|---|---|
| Windows 10 and 11 | The signed driver that comes with FluxDesk, installed at first use | Fits your monitor, or 1920 × 1080 if the driver lacks that size |
| macOS | Screen Recording permission | Fits your monitor |
| Linux, X11 | RandR 1.5 and room for a larger desktop | Fits your monitor |
| Linux, Wayland | A screen picker that offers a virtual monitor. View only | Your desktop decides |

## If it doesn't open

- **"Virtual screen unavailable".** The other computer has an older version, or its system can't add one.
- **Nothing happens on Windows.** Someone has to approve the administrator prompt there the first time.
- **On Windows, keep the whole folder.** FluxDesk needs `FluxScreen.exe` beside it.
