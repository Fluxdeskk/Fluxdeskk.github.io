{
  "path": "docs/privacy-mode/", "group": "Work in a session", "crumb": "Privacy mode", "icon": "hide",
  "title": "Black Out the Remote Screen with Privacy Mode | FluxDesk",
  "description": "Work on your office PC or Mac from home without anyone there seeing it. Privacy mode darkens the screens and blocks the keyboard and mouse.",
  "heading": "Black out the screen of the remote computer",
  "lead": "You work on your office computer from home. People in the office see a dark screen.",
  "related": ["docs/unattended-access/", "docs/access-windows-from-mac/", "docs/remote-support/"]
}
---
Privacy mode darkens every display of the other computer and blocks its keyboard and mouse. You still see and use everything in your session. It works on Windows and Mac hosts and costs nothing.

## Turn it on

First, allow it once on the computer you want to reach:

1. Open **Share** and turn on **Mouse and keyboard**.
2. Turn on **More → Privacy mode**.
3. Choose **Show code**, connect and approve your device. Check **Always let this computer in** to keep the permission for later visits.

![The More menu on the Share page with Privacy mode](privacy-mode-permission "Privacy mode is a permission of its own. This picture is from a Mac.")

Then, in the session, choose **Sessions → Privacy mode**. Choose it again to turn it off.

![The Sessions menu with Privacy mode, Match host colors and Power](session-tools-privacy-power-menu "Privacy mode is in the Sessions menu while you are connected.")

## What people there see

A dark screen that names the connected device. Anyone can hold **Esc** for three seconds to end the session. The computer then locks, so your work stays private even when somebody interrupts you.

It also locks if the connection breaks while the screens are dark. If you turn privacy mode off yourself, it doesn't lock.

## What each system needs

| | Windows | Mac |
|---|---|---|
| Version | Windows 10 version 2004 or newer | macOS 13 or newer |
| Setup | An administrator the first time | Screen Recording and Accessibility, as for control |
| Ctrl+Alt+Del or power button there | Still work | Power button still works |
| If FluxDesk crashes | The computer locks | The screens come back without locking |

Linux hosts don't offer it.

## Know its limits

Privacy mode keeps curious eyes away. It isn't a lock against someone who can open the case.

- Games in exclusive full screen may stay visible on Windows.
- On a Mac, the cover can't hold back keys while a password field is active.
- Someone can always switch the computer off.
- Privacy mode on the Mac is new in 1.0.0. Try it once while you can see the screen before you rely on it.

When you help somebody else, leave the screen on so they can watch. [Remote support](/docs/remote-support/) explains how that works well.
