{
  "path": "docs/unattended-access/", "group": "Connect your computers", "crumb": "Unattended access", "icon": "enter",
  "title": "Unattended Remote Access for Free: Setup Guide | FluxDesk",
  "description": "Reach your own computer when nobody is there: allow a device once, keep it awake, get to the Windows lock screen and wake a sleeping PC.",
  "heading": "Set up free unattended remote access",
  "lead": "Allow your device once. After that, connect to your computer from anywhere with one click and no password to remember.",
  "related": ["docs/no-port-forwarding/", "docs/privacy-mode/", "docs/troubleshooting/"]
}
---
Unattended access means you can connect while nobody sits at the other computer. FluxDesk doesn't use a fixed password for this, which could be guessed or leaked. Each device you allow proves itself with its own key.

## 1. Allow your device once

1. On the computer you want to reach, open **Home**, select **Use this computer** and choose **Show code**.
2. On your other device, type the code and choose **Connect**.
3. Compare the six digits, check **Always let this computer in** and choose **Allow**.

![The question on the host with Always let this computer in checked](always-allow-device-unattended-access "Only check the box for devices that belong to you.")

**Use this computer** includes files, so you can copy them on later visits too. The clipboard is shared. Sound, microphones and other tools stay off on saved connections.

## 2. Keep it running and awake

You don't have to do much for this. FluxDesk opens by itself when someone signs in to the computer, also after a restart, and waits in the background for the devices you allowed. You can close its window.

- **Sleep.** While the computer is plugged in, FluxDesk keeps it awake for your devices. The screen may still turn off. The switch is **Settings → Access → Keep this computer awake for them**.
- **After a power cut** it should start again. Many PCs have a setting for this in the BIOS or UEFI. On a desktop Mac, it is **System Settings → Energy → Start up automatically after a power failure**.

To stop FluxDesk from opening, turn off **Settings → General → Open when I sign in**.

## 3. Reach it before anyone signs in

After a restart, nobody is signed in and ordinary apps haven't started yet. Each system handles this differently.

| System | What you can do |
|---|---|
| Windows | **Set up access before sign-in** adds a Windows service. Your devices reach the sign-in screen, the lock screen and administrator prompts. |
| Mac | **Set up access at the login window** covers the login window after you log out, or after a restart when FileVault is off. New in 1.0.0 and little tested. |
| Linux | Only while you are signed in, on X11. |

Open **Settings → Access**, and choose **Set up…** beside **Startup and sign-in**. Both options ask for an administrator once. They only let in devices you already allowed. If you allow another device later, choose **Update access** in the same place.

![Startup and sign-in options on a Mac](start-at-sign-in-login-window-access "Startup and sign-in on a Mac. On Windows the button reads Set up access before sign-in.")

## 4. Connect

On your device, open **Home** and choose **Connect** on the card of the computer. A filled mark with **Online** means it is there and will let you in. If it restarts or loses its connection during a session, the viewer keeps trying for 15 minutes and opens the session again by itself. If your own device restarts, the sessions you had open come back when FluxDesk starts.

![Cards for saved computers with online and offline marks](recent-computers-online-status "Online, offline, or no access any more: you see it before you click.")

You can do the same from an [Android phone](/docs/android/).

## Wake a sleeping computer

Wake-on-LAN starts a computer that is asleep or switched off, if its hardware and firmware settings allow it.

1. Turn on Wake-on-LAN in the BIOS or UEFI of the PC and in the settings of its network adapter. A network cable works best.
2. In FluxDesk, open **Computers**. Under **Computers without FluxDesk**, choose **Add computer** and enter the **MAC address** of that adapter.
3. Select the entry and choose **Wake up**.

![Saved computers with MAC addresses and the button Wake up](saved-computers-wake-on-lan-vnc "Save the MAC address while the computer is still awake.")

The wake packet only travels inside the local network. From outside, something has to send it there. A [team server](/docs/self-hosted-server/) in the same network can do that. Nothing confirms that a computer woke up, so wait a minute and look for **Online**.

## Remove access again

On the computer you reach, open **Settings → Access**. **Computers that can connect anytime** lists every device and what it may do. Choose **Change → Remove access**. It works at once, even for a lost laptop you no longer have. Under **Change** you can also let a trusted device change the resolution or restart the computer without asking.

![The Access settings with the computers that can connect anytime](allowed-devices-remove-access "Every device that may return is listed here.")

## Is it safe?

Every connection is encrypted end to end, and both computers check each other's keys. The biggest risk is your own device in the wrong hands, so lock it with a password. Choose **Only watch** for a device that never needs control. Read more about [how a session is protected](/security/).

For a whole team, use [unattended support in Teams](/guides/teams/#unattended-support) instead. There, each person has an identity and every visit is logged.
