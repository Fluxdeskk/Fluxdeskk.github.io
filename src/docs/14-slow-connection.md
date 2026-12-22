{
  "path": "docs/slow-connection/", "group": "Work in a session", "crumb": "Slow connections", "icon": "gauge",
  "title": "Remote Desktop Slow or Laggy? How to Fix It | FluxDesk",
  "description": "Find out why a remote desktop is slow and fix it: read the delay, choose the right mode, lower the load and get a direct route between computers.",
  "heading": "Fix a slow or laggy remote desktop",
  "lead": "Look at three numbers first. They tell you whether it is the network, the computer or the settings.",
  "related": ["docs/no-port-forwarding/", "docs/remote-gaming/", "docs/troubleshooting/"]
}
---
## Find the cause

Press **Ctrl+Alt+S** (**Command+Option+S** on a Mac) in the session, or choose **Performance** in the menu.

![The performance panel with route, delay, frame rate and encode time](remote-desktop-latency-graph "The panel stays open while you work. The numbers here are examples.")

| Look at | Good | If not |
|---|---|---|
| The route, top right | **Direct** | **Via server** adds a detour. See below. |
| **Network RTT** | Under 50 ms | The network or the distance is the limit. |
| **Encode** and **Decode** | A few ms | A computer is too slow for the settings. Use a lower resolution. |
| **Frame ACK p95** | Close to the RTT | Something on the way is full. Send less. |

## If the network is the limit

1. **Use a cable** on at least one side. Weak Wi-Fi causes more trouble than slow internet.
2. **Stop other traffic**, such as cloud backups and big downloads, on both sides. Upload speed at the host matters most.
3. **Choose Balanced** under **Settings → Picture** on the host. It sends text first and only what changed. Photos and videos arrive a little coarser and become exact when they stand still.
4. **Lower the picture size** to 1080p or 720p and the pictures per second to 30.
5. **Show fewer displays.** Minimize a remote window and it stops using data.
6. **Turn off sound** you don't need.

![Picture settings with what matters most, picture size, pictures per second and speed limit](video-mode-picture-quality-settings "These settings are on the computer that shares its screen, for its next share.")

How much this helps, measured on a simulated line with 1 Mbit/s, 150 ms delay and 2% loss: a typed letter appeared after about 0.1 seconds while a video was playing. All results and how they were measured are on the [speed page](/performance/).

## If it says "Via server"

The computers couldn't reach each other directly. Often this changes by itself in the first seconds. If it stays:

- Try another network on one side, for example a phone hotspot. If that is direct, the first network blocks UDP.
- Two networks behind carrier-grade NAT may never get a direct way.
- Companies can [run their own relay](/docs/no-port-forwarding/#what-a-relay-can-see) close to their people.

## If a computer is the limit

- An older PC does better with the **Lite** package and **Balanced**.
- For video in full screen, use **Full** on both sides and **Smooth**, so the graphics card does the work.
- Close programs that keep the processor busy on the host.

## If the picture stands still

When the other computer stops answering, a notice says that the picture is not live. Your own keyboard and mouse work as usual meanwhile. Wait for **Connection restored**, or choose **Connect again**.

## If only typing feels slow

On a long connection, FluxDesk shows each letter at once and the other computer confirms it a moment later. This starts after a few letters. If it is off, turn on **Sessions → Show letters as you type**. It never shows what you type into a password field.

## What matters most?

| Choice | Best for |
|---|---|
| **Balanced** | Office work, code and slow connections. Text is always exact. |
| **Smooth** | Films, animation and games. |
| **Fine detail** | Fine text that moves. Needs a suitable NVIDIA or Intel graphics chip. |
| **Exact colors** | Exact pixels at every moment, on fast networks. |
