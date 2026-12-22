{
  "path": "docs/no-port-forwarding/", "group": "Connect your computers", "crumb": "No port forwarding", "icon": "globe",
  "title": "Remote Desktop Without Port Forwarding or a VPN | FluxDesk",
  "description": "Connect to a computer behind a router or CGNAT without opening ports or a VPN. How direct and relayed connections work, and how to stay local only.",
  "heading": "Remote desktop without port forwarding or a VPN",
  "lead": "FluxDesk finds a way between two networks by itself. Your router keeps its ports closed.",
  "related": ["docs/unattended-access/", "docs/slow-connection/", "docs/self-hosted-server/"]
}
---
Classic remote desktop waits for connections on a fixed port. To use it from outside, you open that port in your router, and everyone on the internet can knock on it. A VPN avoids that but has to be set up on both sides. FluxDesk needs neither, because both computers connect outward.

## How two computers find each other

1. You type a code, or paste a link. Both computers work out a shared secret from it and know which relay to meet at. No server keeps a list of codes.
2. Both computers contact that relay from the inside, as a browser contacts a website. No port has to be open for this.
3. They try to reach each other directly, on the local network first and then through both routers.
4. If a direct way exists, the session uses it. If not, the relay passes the encrypted data on.

This also works behind carrier-grade NAT, as on many mobile and fiber connections where port forwarding isn't possible at all. There, sessions use the relay more often.

Terminals and file copies can take the same way. See [SSH without an open port](/docs/ssh/).

## Direct or through a server?

The session menu shows the way at the top. For more, open **Performance** or press **Ctrl+Alt+S**.

![The performance panel shows Direct as the route, with delay and frame rate](remote-desktop-latency-graph "Direct means nothing sits in between. The numbers here are examples.")

| Shown | Meaning |
|---|---|
| **Direct** | The computers talk to each other. This is the fastest way. |
| **Via server** | A relay passes the data on. It can't read it, but the detour can add delay. |

Sessions often start through the relay and switch to direct a moment later. You can keep working.

## What a relay can see

It sees IP addresses, times and the amount of data. It can't see your screen, your keys or your files, because only the two computers have the keys. See [security](/security/).

FluxDesk uses the public relays of the iroh project unless you choose others. They are shared and limited in speed. For a company, run your own and set it on both computers before starting FluxDesk:

```powershell
$env:FLUXDESK_RELAY_URL = 'https://relay1.example.org,https://relay2.example.org'
./FluxDesk.exe
```

With your own list, only those servers are used, even if they fail.

## Choose the way yourself

Under **Share → How they connect** you decide how a code or link may be used.

| Choice | Use it when |
|---|---|
| **Any network (recommended)** | You want it to work everywhere. This is the default. |
| **Same network only** | Both computers are in one network, or have no internet at all. Nothing leaves the network. |
| **Only over the internet** | You don't want your local addresses in the link. |

To rule out the internet completely, turn off **Settings → Connection → Connect over the internet**.

## Check your connection

Choose **Settings → Connection → Check now**. FluxDesk finds out whether other computers can reach this one, and what is in the way if not. Do this on both sides if they don't find each other.

![The connection check with its result](check-remote-connection "The check says in plain words what works. Here, internet connections are turned off.")

| Result | Meaning |
|---|---|
| **Everything is ready** | Other computers can reach this one from any network. |
| **Ready, over a relay** | It works, but this network blocks direct connections. It may be a little slower. |
| **Ready on this network only** | The internet didn't answer. Computers in the same network can still connect. |
| **This network wants you to sign in** | Open a web page and sign in first, as in a hotel. |

## When a network blocks it

Some offices and hotels block UDP, which direct connections need. The session then uses the relay over HTTPS and is slower. If the relay is blocked as well, ask the network's administrator, or use a phone hotspot.

If you already have a VPN such as WireGuard or Tailscale, you can use it with FluxDesk too. Choose **Only through** and the VPN's adapter under **How they connect** if it is listed.
