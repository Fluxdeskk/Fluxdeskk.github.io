{
  "path": "docs/ssh/", "group": "More tools", "crumb": "SSH client", "icon": "lock",
  "title": "Free SSH Client That Needs No Open Port | FluxDesk",
  "description": "A free SSH client with terminals, files and tunnels. Reach your saved computers over SSH from anywhere, without port forwarding or a public address.",
  "heading": "SSH to your computers without an open port",
  "lead": "Terminals, files and tunnels in the same app as your remote desktop.",
  "related": ["docs/unattended-access/", "docs/file-transfer/", "docs/no-port-forwarding/"]
}
---
## Connect to any SSH server

Choose **SSH** in the sidebar, or type a command into the field for the code on **Home**:

```sh
ssh -p 2222 -L 8080:intranet:80 me@server.example.org
```

![The SSH page with saved servers and saved FluxDesk computers](ssh-client-saved-computers "Saved servers, FluxDesk computers and the hosts of your SSH configuration.")

FluxDesk also lists the hosts in your `~/.ssh/config`, with their keys, `ProxyJump` and tunnels. It never changes that file.

## Reach a computer at home without opening port 22

A computer you saved in FluxDesk with keyboard and mouse access can also be reached over SSH, through the same encrypted connection as its desktop. It needs no public address, no open port and no VPN.

1. Turn on the SSH server there. On a Mac: **System Settings → General → Sharing → Remote Login**. On Windows: **Optional features → OpenSSH Server**, then start the service. On Linux, install `openssh-server`.
2. Connect to its desktop once with FluxDesk.
3. Choose **SSH**, select the computer and choose **Open terminal** or **Open files**.

You sign in with an account of that computer, as always with SSH.

![An SSH terminal in FluxDesk](ssh-terminal "One connection can hold several terminals.")

**For `ssh`, `scp`, `rsync`, `git` and your editor:** select the computer, choose **More → Copy for other SSH programs** and paste the block into `~/.ssh/config`. From then on they reach it by name.

## Sign in with a key

FluxDesk uses your key agent, the keys in `~/.ssh`, certificates, passwords and authenticator codes. To stop typing a password, choose **More → Sign in with a key from now on**. This adds your public key to the account there.

If the key of a server changed, FluxDesk stops before it sends anything.

## Files and tunnels

![Folders of a server in the SSH file window](ssh-sftp-file-browser "Upload by dropping files on the list.")

- **Files** shows the folders there. Upload, download, rename, delete and change permissions, or drop files on the list.
- **Tunnels → Add** brings a service from the other network to your computer, the other way round, or opens a SOCKS proxy.

## When the connection drops

FluxDesk connects again by itself and opens new shells. If a server stops answering, a notice says so and offers **Connect again**. If a terminal shows odd characters, use **More → Reset terminal**. A command that was running isn't started twice. Use `tmux` or `screen` on the server for work that must go on.

## Shortcuts in the terminal

| Action | Mac | Windows and Linux |
|---|---|---|
| Copy and paste | Command+C, Command+V | Ctrl+Shift+C, Ctrl+Shift+V |
| New terminal | Command+T | Ctrl+Shift+T |
| Find | Command+F | Ctrl+Shift+F |
| Open a link | Command+click | Ctrl+click |

## Limits

Security keys work through an agent, not directly from a file. Kerberos and old methods such as 3DES and DSA aren't supported. SSH to a saved computer works while somebody is signed in there.
