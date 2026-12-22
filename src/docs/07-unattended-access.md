{
  "path": "docs/unattended-access/", "group": "Connect your computers", "crumb": "Unattended access", "icon": "enter",
  "title": "Unattended Remote Access for Free: Setup Guide | FluxDesk",
  "description": "Reach your own computer when nobody is there: allow a device once, keep it running, get to the Windows lock screen and wake a sleeping PC.",
  "heading": "Set up free unattended remote access",
  "lead": "Allow your device once. After that, connect to your computer from anywhere with one click and no password to remember.",
  "related": ["docs/no-port-forwarding/", "docs/privacy-mode/", "docs/troubleshooting/"]
}
---
Unattended access means you can connect while nobody sits at the other computer. FluxDesk doesn't use a fixed password for this, which could be guessed or leaked. Each device you allow proves itself with its own key.

## 1. Allow your device once

1. On the computer you want to reach, open **Share**, choose the displays, turn on **Keyboard and mouse** and choose **Create invitation**.
2. Connect from your other device with the link.
3. Compare the six digits, check **Always allow this device to connect** and choose **Allow connection**.

![The approval page with Always allow this device to connect checked](always-allow-device-unattended-access "Only check the box for devices that belong to you.")

If you also want files on later visits, turn on **File sharing** before you create the invitation. Sound, microphones and other tools stay off on saved connections.

## 2. Keep FluxDesk running

You don't have to do anything for this. FluxDesk opens by itself when someone signs in to the computer, also after a restart, and waits in the background for the devices you allowed. You can close its window.

Check two things on the computer itself:

- **It must be on and awake.** Change its power settings if it sleeps too early.
- **After a power cut** it should start again. Many PCs have a setting for this in the BIOS or UEFI. On a desktop Mac, it is **System Settings → Energy → Start up automatically after a power failure**.

To stop FluxDesk from opening, clear **Settings → Startup and sign-in → Open FluxDesk when I sign in**.

## 3. Reach it before anyone signs in

After a restart, nobody is signed in and ordinary apps haven't started yet. Each system handles this differently.

| System | What you can do |
|---|---|
| Windows | **Set up access before sign-in** adds a Windows service. Your devices reach the sign-in screen, the lock screen and administrator prompts. |
| Mac | **Set up access at the login window** covers the login window after you log out, or after a restart when FileVault is off. New in 1.0.0 and little tested. |
| Linux | Only while you are signed in, on X11. |

Both options are under **Settings → Startup and sign-in** and ask for an administrator once. They only let in devices you already allowed. If you allow another device later, choose **Update access** in the same place.

![Startup and sign-in options on a Mac](start-at-sign-in-login-window-access "Startup and sign-in on a Mac. On Windows the button reads Set up access before sign-in.")

## 4. Connect

On your device, open **Connect** and choose the computer. A green mark means it is on and will let you in. If it restarts or loses its connection during a session, the viewer keeps trying for 15 minutes and opens the session again by itself.

![Recent computers with online and offline marks](recent-computers-online-status "Online, offline, or no access any more: you see it before you click.")

## Wake a sleeping computer

Wake-on-LAN starts a computer that is asleep or switched off, if its hardware and firmware settings allow it.

1. Turn on Wake-on-LAN in the BIOS or UEFI of the PC and in the settings of its network adapter. A network cable works best.
2. In FluxDesk, open **Computers → Add computer** and enter the **MAC address** of that adapter.
3. Select the computer and choose **Wake on LAN**.

![Saved computers with MAC addresses and the Wake on LAN button](saved-computers-wake-on-lan-vnc "Save the MAC address while the computer is still awake.")

The wake packet only travels inside the local network. From outside, something has to send it there. A [team server](/docs/self-hosted-server/) in the same network can do that. Nothing confirms that a computer woke up, so wait a minute and look for the green mark.

## Remove access again

On the computer you reach, open **Settings → Allowed devices**. Each device has its own entry with **Remove access**. It works at once, even for a lost laptop you no longer have. Here you can also let a trusted device change the resolution or restart the computer without asking.

![Allowed devices with the options for one device and Remove access](allowed-devices-remove-access "Every device that may return is listed here. In a small window the button reads Devices.")

## Is it safe?

Every connection is encrypted end to end, and both computers check each other's keys. The biggest risk is your own device in the wrong hands, so lock it with a password. Use **View only** for a device that never needs control. Read more about [how a session is protected](/security/).

For a whole team, use [unattended support in Teams](/guides/teams/#unattended-support) instead. There, each person has an identity and every visit is logged.
