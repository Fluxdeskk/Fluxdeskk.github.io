{
  "path": "docs/install-mac/", "group": "Get started", "crumb": "Install on a Mac", "icon": "box",
  "title": "Remote Desktop for Mac: Install and Permissions | FluxDesk",
  "description": "Install FluxDesk on a Mac with Apple silicon or Intel, open it past the macOS warning, and allow Screen Recording and Accessibility for remote control.",
  "heading": "Install FluxDesk on a Mac",
  "lead": "One app, two permissions. After that, your Mac can be reached from Windows, Linux or another Mac.",
  "related": ["docs/access-mac-from-windows/", "docs/unattended-access/", "docs/updates/"]
}
---
## Which file to take

Open the Apple menu and choose **About This Mac**. If it names a chip such as M1, M2, M3 or M4, take the Apple silicon file. If it names an Intel processor, take the Intel one. The [download page](/download/) offers the right one when the browser tells it which Mac you have, and asks you when it doesn't.

FluxDesk needs macOS 13 or newer. It has been tested most on Apple silicon.

## Install and open

1. Open the ZIP file and move **FluxDesk** to **Applications**.
2. Open it. macOS stops it the first time, because Apple has not checked the app. Choose **Done**.
3. Open **System Settings → Privacy & Security**, scroll down and choose **Open Anyway**.

This command does the same in one step:

```sh
xattr -dr com.apple.quarantine /Applications/FluxDesk.app
```

## Allow Screen Recording and Accessibility

You only need these to **share** this Mac. To control other computers from it, skip them.

| Permission | What it is for | Without it |
|---|---|---|
| Screen Recording | Showing the screen | The viewer sees no picture |
| Accessibility | Keyboard and mouse from the viewer | The viewer can only watch |
| Microphone | Sending your voice, if you turn it on | No sound from your microphone |

macOS asks the first time FluxDesk needs one. You find them later under **System Settings → Privacy & Security**. If a permission is on and FluxDesk still says it is missing, quit FluxDesk and open it again.

## Share this Mac

Open **Share**, pick a display, turn on **Keyboard and mouse** if you want control, and choose **Create invitation**.

![The Share page on a Mac with keyboard and mouse control turned on](share-screen-remote-control-settings "The Share page on a Mac. Control stays off until you turn it on.")

Some apps protect their content, such as films in a streaming app. Those areas appear black for the viewer. That is macOS, not a fault.

## Reach the Mac after you log out

FluxDesk opens in the background when you sign in. You can turn that off under **Settings → Startup and sign-in**. In the same place you can set up access at the login window.

![Startup options on a Mac: open at sign-in and set up access at the login window](start-at-sign-in-login-window-access "Startup and sign-in on a Mac. Login window access needs an administrator once.")

After a restart, a Mac with FileVault shows its unlock screen before any app can start. No remote desktop app can reach that screen, so unlock it there. Login window access is new in 1.0.0 and has had little testing on different Macs.

## Remove FluxDesk

1. Open **Settings → Startup and sign-in** and clear **Open FluxDesk when I sign in**. If you set up login window access, choose **Turn off**.
2. Quit FluxDesk.
3. Move it from **Applications** to the Trash.
