{
  "path": "docs/remote-printing-usb/", "group": "Work in a session", "crumb": "Printing and USB", "icon": "print",
  "title": "Remote Desktop Printing and USB Redirection | FluxDesk",
  "description": "Print from a remote computer on the printer beside you, and lend a USB device such as a scanner or license dongle to the other computer.",
  "heading": "Print and use USB devices over remote desktop",
  "lead": "The document is on the other computer, the printer is beside you. FluxDesk brings them together.",
  "related": ["docs/file-transfer/", "docs/troubleshooting/", "docs/getting-started/"]
}
---
## Print on the printer beside you

1. On the host, select **Use this computer** before you show the code. This includes files, which printing needs.
2. On the viewer, open **Session tools → Files → Offer my printers…** and confirm.
3. The person at the host agrees to add a printer named **FluxDesk – your computer**.
4. In any program there, print to that printer.

![The Files tab of the session tools with the button Offer my printers](remote-file-transfer "Offer my printers… is on the Files tab.")

Each document arrives on your computer as a PDF and opens in a preview, where you choose the real printer. Turn on **Print without asking on my default printer** to skip the preview for people you trust.

The printer disappears from the other computer when the session ends.

| Host | What it needs |
|---|---|
| Windows | An administrator, to add the printer |
| macOS | An administrator account |
| Linux | The CUPS tools, and an account in the `lpadmin` group |

A document can have up to 12 pages and 20 MiB. For a longer one, save it as a PDF and [send the file](/docs/file-transfer/). Printing is new. It has been tested with a real print queue on macOS, and not yet on Windows and Linux.

## Lend a USB device

The other computer can use a USB device that is plugged into yours, such as a scanner, a smart card reader or a license dongle. Your own computer can't use it meanwhile.

1. On the host, turn on **Share → More → USB devices** before you show the code.
2. On the viewer, open **Session tools → USB devices** and choose **Share** beside the device.
3. The person at the host chooses **Use it** and then **Attach now**, or runs the command FluxDesk shows.

FluxDesk installs no USB drivers. It uses the USB/IP tools of each system.

| System | As the host, using the device | As the viewer, lending it |
|---|---|---|
| Linux | `usbip` and the `vhci-hcd` module | `usbip bind` first |
| Windows | [usbip-win2](https://github.com/vadimgrn/usbip-win2) | [usbipd-win](https://github.com/dorssel/usbipd-win), `usbipd bind` first |
| macOS | Not possible | Only in builds with libusb |

## What to expect

- Keyboards, mice and Bluetooth adapters are blocked, because they could type on the other computer.
- A security key that also types a code counts as a keyboard.
- USB drives work but are slow over the internet. [Send the files](/docs/file-transfer/) instead.
- USB sharing has only been tested with simulated devices so far. If yours doesn't work, [tell us which one](https://github.com/Fluxdeskk/FluxDesk/issues).
