{
  "path": "docs/multiple-monitors/", "group": "Work in a session", "crumb": "Multiple monitors", "icon": "screens",
  "title": "Remote Desktop with Multiple Monitors | FluxDesk",
  "description": "Open every monitor of a remote computer in its own window, spread them over your screens, switch with a shortcut and change the remote resolution.",
  "heading": "Use a remote desktop with multiple monitors",
  "lead": "Each remote display gets its own window. Put them on your monitors as they stand on the desk there.",
  "related": ["docs/virtual-display/", "docs/keyboard-shortcuts/", "docs/slow-connection/"]
}
---
## Share more than one display

On the host, choose every display you want under **Share → Screens** before you show the code. The viewer gets one window for each. A saved device sees the same displays on every visit.

If a display is later unplugged or changes its size, the host turns the saved device away and asks for a new code. This way nobody sees a screen you didn't choose.

## Arrange the windows

All of this is under **Displays** in the session menu.

| You want | Choose | Shortcut |
|---|---|---|
| Each display on its own monitor | **Spread across monitors** | |
| All displays on one monitor | **Tile on this screen** | Ctrl+Alt+0 |
| Only one display | Its entry in the list | Ctrl+Alt+1 to 9 |
| Hide or show some | **Show or hide displays** | |
| Move one window | **Move this window to** | |
| Fill the monitor | **Full screen** | F11 |

On a Mac, use Command+Option instead of Ctrl+Alt.

![The Displays menu with options to add, move and select displays](add-virtual-screen-menu "With several displays, each one has an entry here.")

To always open sessions on the same monitor, choose it under **Settings → General → Open windows on**.

## Move windows between displays

Drag a window from one display to another as if you sat there: out of one FluxDesk window and into the other. If the other display is hidden, drag past the side where it is. In full screen, hold the window against that edge for half a second.

If the displays are in the wrong order, open **Displays → Arrange displays…**, drag them to where they belong and choose **Apply**. This works with control of a Windows PC or a Mac.

![Arrange displays: two displays that can be dragged to their place](arrange-remote-displays "Drag the displays to where they stand. Here, a virtual screen sits to the right.")

## Put several computers side by side

Connected to more than one computer? Open **Sessions → Arrange all screens…** and drag the screens of all of them to where you want them. In full screen, the pointer then goes from one to the next at the edge where they meet, also from one computer to another, and the keyboard goes along. New in 1.0.1.

## Change the resolution of the other computer

A 4K display in a small window is hard to read. Open **Displays → Resolution** and choose a mode, or **Match this window** for the one that fits best.

![The resolution menu lists the modes of the remote display](change-remote-resolution "The modes come from the other computer's display.")

The person there is asked first. For your own devices, turn on **Allow display changes** on the host, under **Settings → Access → Change**. The old mode comes back when the session ends.

You can also leave the resolution alone and change only the view: **Fit entire display**, **Fill window** or **Actual pixels** under **Video settings**.

![Video settings with the choices Fit entire display, Fill window and Actual pixels](fit-fill-actual-pixels "These change only your view, not the other computer.")

## Only one monitor on your side?

Keep the displays as separate windows and switch with **Ctrl+Alt+1**, **2** and so on. Windows you minimize stop using data until you open them again, which also helps on a [slow connection](/docs/slow-connection/).

## Only one monitor on the other side?

Give it more. [Virtual screens](/docs/virtual-display/) add up to four displays that exist only for your session.

## Several computers at once

**Sessions → New connection** opens another computer beside the first. **Tile all sessions here** and **Spread all sessions across monitors** arrange them. **Mirror keyboard and mouse** sends what you type to all of them at once, so check the windows before you use it.
