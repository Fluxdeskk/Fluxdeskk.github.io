{
  "path": "docs/troubleshooting/", "group": "More tools", "crumb": "Troubleshooting", "icon": "again",
  "title": "Remote Desktop Black Screen and Other Fixes | FluxDesk",
  "description": "Fix a black screen, a mouse that does nothing, a computer that shows as offline and links that don't work in FluxDesk on Windows, Mac and Linux.",
  "heading": "Fix common remote desktop problems",
  "lead": "Find what you see, then try the steps in order.",
  "related": ["docs/slow-connection/", "docs/unattended-access/", "docs/install-mac/"]
}
---
Two things help in most cases: use the same version of FluxDesk on both computers, and restart it on both.

## The screen is black

| Where | Why | What to do |
|---|---|---|
| All of it, from a Mac | Screen Recording is off | Allow it under **System Settings → Privacy & Security**, then quit and reopen FluxDesk |
| All of it, from a Mac or PC | [Privacy mode](/docs/privacy-mode/) is on, or the display sleeps | Turn off **Sessions → Privacy mode**, or move the mouse to wake the display |
| One window only | The app protects its content, such as films | Nothing can be done from outside |
| After you switched displays | The display changed or was unplugged | Share again with a new code |
| A computer without a monitor | There is no real display | [Add a virtual screen](/docs/virtual-display/) |

## I can see, but the mouse and keyboard do nothing

1. **Was control allowed?** The session menu says **Control** or **View only** at the top. For control, the host selects **Use this computer** and shows a new code.
2. **On a Mac host,** allow Accessibility under **Privacy & Security**.
3. **On a Linux host with Wayland,** only viewing is possible. Use an [X11 session](/docs/install-linux/#x11-or-wayland).
4. **Only in one Windows program?** It runs as administrator. Choose **Sessions → Request administrator access…**.
5. **On the Windows lock screen?** You need [access before sign-in](/docs/unattended-access/#3-reach-it-before-anyone-signs-in).
6. **Is the Viewers panel open on the host?** Input waits until it is closed.

## The computer shows as offline

- It is off or asleep. Change its power settings, or [wake it](/docs/unattended-access/#wake-a-sleeping-computer).
- FluxDesk is closed there, or nobody has signed in since the last restart. See [unattended access](/docs/unattended-access/#3-reach-it-before-anyone-signs-in).
- It is already in a session. It serves one saved device at a time.
- It has no internet, or **Settings → Connection → Connect over the internet** is off. **Check now** in the same place [tells you more](/docs/no-port-forwarding/#check-your-connection).

**No access** means the computer removed your device. **Displays changed** means a shared display is gone or has another size. Choose **Enter new code** and use a new code from that computer.

## The code doesn't work

| FluxDesk says | What to do |
|---|---|
| **This code has a typo.** | Compare it with the other screen. |
| **No computer shows that code right now.** | Check that the code is still on the other screen, or choose **Show code** there again. |
| **Nothing on this network shows that code.** | Connections over the internet are off, so both computers must be in the same network. |
| **This computer has no internet connection** | Connect to a network, then choose **Try again**. |

A code ends after ten minutes, or when someone chooses **Cancel**. At most four people can use one code at the same time. If you use a link instead, copy all of it, because some chat apps cut it.

## The six digits are different

Choose **Decline** and show a new code. If they differ again, somebody may be in between. Don't connect over this network.

## It is slow, or the picture stutters

See [fix a slow or laggy remote desktop](/docs/slow-connection/).

## Windows or macOS won't open FluxDesk

The packages aren't signed by a known publisher yet, so both systems stop them once. The steps are under [Windows](/docs/install-windows/#install-and-open) and [Mac](/docs/install-mac/#install-and-open).

## No sound

- **Use this computer** includes sound. The switch is **Share → Sound from this computer**. A Linux host can't send its system sound.
- Saved devices connect without sound. Use a code when you need it.
- Check that **Mute audio** isn't on in the session menu.

## Still stuck?

Press **F1** in the app and type your question. It searches the full guides without the internet.

![Help in FluxDesk with search results from the guides](offline-help-search "The help searches both guides on your own computer.")

**Help → Show log files** opens the folder with the log. It never holds passwords, links or what you typed, but it does contain names of computers and files, and IP addresses. Look through it, then [describe the problem on GitHub](https://github.com/Fluxdeskk/FluxDesk/issues) and attach the part that matters.
