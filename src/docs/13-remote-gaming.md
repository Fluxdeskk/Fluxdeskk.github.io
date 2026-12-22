{
  "path": "docs/remote-gaming/", "group": "Work in a session", "crumb": "Games, pens and HDR", "icon": "gamepad",
  "title": "Play PC Games Remotely: Gamepad, Mouse and HDR | FluxDesk",
  "description": "Stream games from your PC to another computer for free: the right video mode, gamepads with vibration, mouse lock, HDR color and pen pressure.",
  "heading": "Play your PC games on another computer",
  "lead": "The gaming PC does the work. You play on the laptop in another room, or in another city.",
  "related": ["docs/slow-connection/", "docs/access-windows-from-mac/", "docs/multiple-monitors/"]
}
---
## Set up the gaming PC

1. Use the **Full** package on both computers. Lite has no hardware video.
2. On the PC with the games, open **Settings → Picture** and choose **Smooth**. It sends video straight from the graphics card, with NVIDIA, AMD or Intel.
3. Set **Pictures per second** to 60 or 120, and **Picture size** to 1080p for a start.
4. Open **Share**, select **Use this computer**, then turn on **More → Gamepads**.
5. Choose **Show code** and [connect](/docs/getting-started/).

![Picture settings with the choices Balanced, Smooth, Fine detail and Exact colors](video-mode-picture-quality-settings "Choose Smooth for games. Balanced is made for text and everyday work.")

Run games in a borderless window. Exclusive full screen can interrupt the picture.

## Gamepads

Up to four gamepads of your computer appear on the gaming PC as Xbox 360 gamepads, with vibration.

| Your computer | Gamepads that work |
|---|---|
| Windows | Xbox and compatible, DualShock 4, DualSense |
| macOS | The ones macOS knows. Not yet tested with a real gamepad |
| Linux | The ones your account can open in `/dev/input` |

The gaming PC can run Windows or Linux. On Windows, an administrator approves the driver the first time. A Mac can't receive gamepads, because Apple reserves that for apps with a special permission.

## A mouse that turns the view

When a game hides the pointer, FluxDesk keeps your mouse in the window and sends its movement, so you can look around without hitting an edge. **Ctrl+Alt+G** (**Command+Option+G** on a Mac) holds or releases it by hand.

## Less delay

- Connect both computers by cable, or use 5 GHz Wi-Fi near the router.
- Look at **Performance** in the session menu. **Direct** is good. **Via server** adds a detour.
- Lower the resolution before the frame rate.
- Share one display, not all of them.

![The performance panel with delay, frame rate and route](remote-desktop-latency-graph "Press Ctrl+Alt+S during a game. The numbers here are examples.")

The delay depends mostly on the distance. In your own home it can be small enough for most games. Across a continent, choose slower ones. [Fix a slow connection](/docs/slow-connection/) has more ideas.

## HDR

If the PC or Mac shows HDR, **Smooth** sends 10-bit color with H.265. A Windows display in HDR mode shows it as HDR. Everything else shows it as matching ordinary color. The graphics card has to encode 10-bit H.265, as most recent ones do. Turn it off with **Sessions → HDR color**.

## Pens for drawing

Pressure, tilt, rotation and the eraser of your pen reach drawing programs on a Windows PC with Windows Ink. A Mac gets pressure and tilt as tablet events. On Linux with X11 the pen needs access to `/dev/uinput`.

## What won't work

- Some games with anti-cheat software may refuse remote input or a virtual gamepad. FluxDesk doesn't try to get around that.
- Films in protected players can stay black.
- There is no FluxDesk app for TVs or iPhones. The [Android app](/docs/android/) has no gamepads yet.
