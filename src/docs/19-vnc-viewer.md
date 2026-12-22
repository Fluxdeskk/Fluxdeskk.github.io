{
  "path": "docs/vnc-viewer/", "group": "More tools", "crumb": "VNC viewer", "icon": "eye",
  "title": "Free VNC Viewer for Windows, Mac and Linux | FluxDesk",
  "description": "Connect to a VNC server from Windows, macOS or Linux with a free, open-source viewer. It uses TLS where possible and warns you when nothing is encrypted.",
  "heading": "A free VNC viewer, built in",
  "lead": "For the Linux server, the Raspberry Pi and the Mac with Screen Sharing that will never run FluxDesk.",
  "related": ["docs/install-linux/", "docs/access-mac-from-windows/", "docs/unattended-access/"]
}
---
VNC is an old and simple way to share a screen, and many devices speak it. FluxDesk can open those too, so you need only one app.

## Connect to a VNC server

1. Open **Computers**. Under **Computers without FluxDesk**, choose **Add computer**.
2. Enter a name and the address, such as `192.168.1.20`. Add a port if it isn't 5900, as in `192.168.1.20:5901`.
3. Select it and choose **Open with → VNC**.
4. Enter the VNC password, or the account name and password if the computer asks for one. FluxDesk doesn't save them.

![The list of computers without FluxDesk with the button Open with](saved-computers-wake-on-lan-vnc "Computers without FluxDesk. VNC needs nothing installed from us on the other side.")

A port below 100 counts as a display number, so `192.168.1.20:1` means port 5901.

![A remote desktop in the VNC viewer with the options View only, Share clipboard and Ctrl+Alt+Del](vnc-viewer-remote-desktop "The VNC window with its controls at the top.")

The window has **View only**, **Actual size**, **Ctrl+Alt+Del** and **Share clipboard**. Text you copy on one computer can be pasted on the other. Turn off **Share clipboard** to stop that, and FluxDesk remembers it for this computer.

## Is it encrypted?

Plain VNC isn't. Anyone in the network can read along. FluxDesk uses encryption when the server offers it, and tells you when it doesn't.

| What the server offers | What you see |
|---|---|
| VeNCrypt with TLS and a trusted certificate | It connects |
| A certificate or RSA key FluxDesk doesn't know | A fingerprint to compare once. Later it must be the same |
| TLS without a certificate | A note that the other side isn't proven |
| Nothing, as with macOS Screen Sharing | A warning first, then the banner **Not encrypted** |

Once a computer has used encryption, FluxDesk refuses to connect to it without.

For a server without encryption, stay inside your own network or a VPN, or use an SSH tunnel:

```sh
ssh -L 5900:127.0.0.1:5900 you@192.168.1.20
```

Then connect to `127.0.0.1`.

## Set up a server with TLS on Linux

[TigerVNC](https://tigervnc.org/) offers TLS and is in most distributions. Choose the `X509Vnc` security type and give it a certificate. This prints the fingerprint to compare:

```sh
openssl x509 -noout -fingerprint -sha256 -in cert.pem
```

## VNC or FluxDesk?

If you can install FluxDesk on the other computer, do. It is [encrypted in every case](/security/), works [without opening a port](/docs/no-port-forwarding/) and sends sound and files. VNC is for the machines where you can't.

The viewer was tested with TigerVNC. Other servers, such as macOS Screen Sharing, x11vnc, wayvnc and RealVNC, should work through the common protocol but have not been tested yet. RealVNC's own encryption isn't supported.

## And RDP?

For the Remote Desktop feature of Windows, **Open with → Windows Remote Desktop app** opens the one of your system. FluxDesk also has an RDP client of its own, which the finished packages leave out. You can [include it in your own build](/guides/install/#optional-built-in-rdp-client).
