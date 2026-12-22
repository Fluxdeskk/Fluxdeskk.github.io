{
  "path": "docs/install-windows/", "group": "Get started", "crumb": "Install on Windows", "icon": "box",
  "title": "Free Remote Desktop for Windows 10 and 11, Even Home | FluxDesk",
  "description": "Set up a free remote desktop on Windows 10 or 11, including Home editions: which file to take, the first start, and access before sign-in.",
  "heading": "Install FluxDesk on Windows 10 and 11",
  "lead": "A ZIP file to unpack and open. It works on Windows Home too.",
  "related": ["docs/getting-started/", "docs/access-windows-from-mac/", "docs/unattended-access/"]
}
---
## What you need

- Windows 11, or Windows 10 version 2004 or newer.
- An Intel or AMD processor, or an ARM one such as Snapdragon.
- No product key, account or server.

**Windows Home is fine.** The Remote Desktop feature inside Windows [can't be a host on Home editions](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access). FluxDesk doesn't use that feature, so every edition can share its screen and be controlled.

## Which file to take

The [download page](/download/) suggests one for the computer you are on.

| Your computer | File |
|---|---|
| Intel or AMD, most PCs | `<<windows-x64-full>>` |
| Intel or AMD, older or slow | `<<windows-x64-lite>>` |
| ARM, such as Snapdragon | `<<windows-arm64-full>>` |

**Lite** is smaller and leaves out hardware video and HDR. Everything else is the same, and Full and Lite connect to each other. To check the processor, open **Settings → System → About** and read **System type**.

## Install and open

1. Right-click the ZIP file and choose **Extract All**.
2. Move the folder to a place where it can stay, for example your user folder. Keep all files in it together.
3. Open **FluxDesk** in that folder.

FluxDesk isn't signed by a publisher Windows knows yet, so Windows may say that it protected your PC. Choose **More info**, then **Run anyway**. If you want to be sure the file is genuine, compare its SHA-256 with the one on the download page first:

```powershell
Get-FileHash .\<<windows-x64-full>>
```

## Share this PC

On **Home**, choose **Show code** and type the code on the other computer. [Control another computer](/docs/getting-started/) shows every step.

![The Home page of FluxDesk with Show code and a field for a code](connect-to-remote-computer "Home looks the same on every system. This picture is from a Mac.")

## Reach the sign-in screen

An ordinary share ends when you lock the PC. To connect to a locked PC, or after a restart, open **Settings → Access**, choose **Set up…** beside **Startup and sign-in**, then **Set up access before sign-in**, and approve the Windows prompt as an administrator. FluxDesk then adds a Windows service, and only devices you allowed before can use it. [Unattended access](/docs/unattended-access/) has the details.

## Programs that run as administrator

Windows keeps remote input away from installers, Device Manager and other programs with administrator rights. During a session the viewer can choose **Sessions → Request administrator access…**. Someone at the PC allows it, for that session only. With access before sign-in you don't need to ask.

## Drivers that come with it

Two signed drivers are in the folder: one for [virtual screens](/docs/virtual-display/) and one for [gamepads](/docs/remote-gaming/). Windows installs each one the first time you use that feature, after asking an administrator.

## Start and updates

FluxDesk opens in the background when you sign in to Windows, so your own devices can reach the PC. Turn this off with **Settings → General → Open when I sign in** if you don't want it. New versions install from inside the app. See [updates](/docs/updates/).

## Remove FluxDesk

1. Turn off **Settings → General → Open when I sign in**. If you set up access before sign-in, choose **Turn off** under **Settings → Access → Startup and sign-in**. This removes the service and its firewall rule.
2. Quit FluxDesk from its icon near the clock.
3. Delete the folder.
