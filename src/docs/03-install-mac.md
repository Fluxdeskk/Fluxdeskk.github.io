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

The first time you choose **Show code**, FluxDesk guides you through this. Choose **Open settings** beside **Show this screen** and beside **Use the mouse and keyboard**, and turn FluxDesk on in the window that opens. FluxDesk notices by itself. Then choose **Continue**.

![One step before you share: the two permissions with a button for each](mac-screen-recording-accessibility-permission "FluxDesk shows what is still missing.")

If macOS offers to quit and reopen FluxDesk, accept it. To share without control, allow only the first one and choose **Only let them watch**. You find both later under **System Settings → Privacy & Security**.

## Share this Mac

On **Home**, choose **Show code** and type the 12 digits on the other computer. [Control another computer](/docs/getting-started/) shows every step. To pick the screens and permissions one by one, choose **Options**.

![The Share page on a Mac with screens and permissions](share-screen-remote-control-settings "The Share page on a Mac.")

Some apps protect their content, such as films in a streaming app. Those areas appear black for the viewer. That is macOS, not a fault.

## Reach the Mac after you log out

FluxDesk opens in the background when you sign in. The switch is **Settings → General → Open when I sign in**. To reach the Mac at its login window, open **Settings → Access** and choose **Set up…** beside **Startup and sign-in**.

![Startup options on a Mac: open at sign-in and set up access at the login window](start-at-sign-in-login-window-access "Startup and sign-in on a Mac. Login window access needs an administrator once.")

After a restart, a Mac with FileVault shows its unlock screen before any app can start. No remote desktop app can reach that screen, so unlock it there. Login window access is new in 1.0.0 and has had little testing on different Macs.

## Remove FluxDesk

1. Turn off **Settings → General → Open when I sign in**. If you set up login window access, choose **Turn off** under **Settings → Access → Startup and sign-in**.
2. Quit FluxDesk.
3. Move it from **Applications** to the Trash.
