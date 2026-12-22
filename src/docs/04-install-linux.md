{
  "path": "docs/install-linux/", "group": "Get started", "crumb": "Install on Linux", "icon": "box",
  "title": "Remote Desktop for Linux: X11, Wayland and Flatpak | FluxDesk",
  "description": "Install a free, open-source remote desktop on Ubuntu, Fedora, Debian or Arch with Flatpak, and see what works on X11 and on Wayland.",
  "heading": "Install FluxDesk on Linux",
  "lead": "One Flatpak for every distribution. Full control on X11, view only on Wayland.",
  "related": ["docs/getting-started/", "docs/vnc-viewer/", "docs/self-hosted-server/"]
}
---
Linux support is a preview. Connecting from Linux to another computer works on both X11 and Wayland. Sharing a Linux computer depends on your session.

## X11 or Wayland?

Run this to see what you have:

```sh
echo $XDG_SESSION_TYPE
```

| What you want to do | X11 | Wayland |
|---|---|---|
| Control another computer from Linux | Yes | Yes |
| Let others see this computer | Yes | Yes, you choose the screen each time |
| Let others control this computer | Yes | No, view only |
| Connect when nobody is there | Yes, while signed in | No, someone has to choose the screen |
| Add a virtual screen | Yes, with RandR 1.5 | If your desktop's screen picker offers one |

If you need control and your desktop still has an X11 session, sign out, open the session menu on the sign-in screen and choose the entry with **X11** or **Xorg**. Many recent desktops only come with Wayland.

## Install the Flatpak

This is the easiest way on Ubuntu, Fedora, Debian, Arch, openSUSE and others. [Set up Flatpak](https://flatpak.org/setup/) first if your system doesn't have it.

For Intel and AMD:

```sh
flatpak install --user ./<<linux-x64-flatpak>>
flatpak run io.github.fluxdeskk.FluxDesk
```

For ARM:

```sh
flatpak install --user ./<<linux-arm64-flatpak>>
flatpak run io.github.fluxdeskk.FluxDesk
```

Flatpak gets the runtime from Flathub. Run the command in the folder with the [downloaded file](/download/).

## Or use the tarball

The tarballs are made on Ubuntu 26.04 and use the Qt, OpenSSL and FFmpeg of the system. On another release those versions may not match, so prefer the Flatpak there. You can also [build it yourself](/guides/install/#native-linux).

## Share a Linux computer

Open **Share**, pick a display and choose **Create invitation**, as on [any other system](/docs/getting-started/). On Wayland your desktop asks which screen to share after you accept the viewer. For that it needs PipeWire and a screen capture portal, which GNOME and KDE Plasma bring with them.

![The Share page with display and permission choices](share-screen-remote-control-settings "The Share page is the same on every system. This picture is from a Mac.")

## What doesn't work on Linux yet

- The sign-in screen is out of reach. Use the remote login of your desktop if it has one.
- A Linux host can't send its system sound. Microphones work.
- [Privacy mode](/docs/privacy-mode/) isn't offered.
- In the Flatpak, gamepads and pens can't be passed to this computer, because the sandbox has no access to `/dev/uinput`.

For a server or a small board that already offers VNC, the [built-in VNC viewer](/docs/vnc-viewer/) may be all you need.
