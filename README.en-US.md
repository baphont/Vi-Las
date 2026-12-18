[繁體中文（台灣）](README.md) · **English (US)** · [日本語](README.ja-JP.md)

# Vi-Las｜JC.WAAKU

Extract frames from the end of a video

The app follows your system display language. It supports Traditional Chinese (Taiwan), US English, and Japanese. Other languages default to English.

![Vi-Las](docs/vi-banner.svg)

Drop a clip into Vi-Las to compare the last few frames side by side. If a subject blinked on the last frame, pick an earlier one to start the next clip. You can save several candidates at once.

**[Download the source code](https://github.com/baphont/Vi-Las/archive/refs/heads/main.zip)**

> [!NOTE]
> **The EXE takes longer to start the first time.** On first launch and after each update, the app extracts the required components to `%LOCALAPPDATA%\JC.WORK\Runtime`. Later launches reuse those local files without extracting them again.
>
> The single-file Windows x64 EXE runs without a separate installation of Python or FreeCAD. Only follow the Python and dependency setup instructions below if you run from source.

## Window controls

Drag the empty space at the top to move the window. Double-click there to maximize or restore it, or right-click for the window menu. Use × to close the app and the buttons at the bottom left to change themes.

| Dark · Original | Light · Hojicha |
| --- | --- |
| ![Vi-Las dark](docs/en-US/preview-dark.png) | ![Vi-Las light](docs/en-US/preview-light.png) |

## Select frames

1. Drop a video into the window. Vi-Las shows the last 30 frames by default.
2. Change the number of frames and refresh the preview. You can reverse the order or change the number of thumbnails per row.
3. Select the frames you want, save the selection, and choose an output folder.

JPEG filenames keep the original frame numbers. Frames 287 and 291 become `frame_287.jpg` and `frame_291.jpg`.

> [!TIP]
> At 30 fps, the last 30 frames cover one second. Increase the count to 60 to see two seconds of motion.

## Run from source

Use a virtual environment in the project folder. The original project recommends Python 3.8 or later.

```bash
python -m pip install -r requirements.txt
python Vi-Las.py
```

To install the dependencies manually, run this command.

```bash
python -m pip install "opencv-python-headless>=4.7.0" "PySide6>=6.5.0"
```

Start with a clip under 30 seconds. If Windows displays a warning when you open an EXE, verify its source before continuing. The JC.WAAKU logo in the lower right opens the author’s links.

[Tori Kira · More tools](https://link.jc-factory.net/)

To build a Windows x64 EXE, install the dependencies above and run

```powershell
python -m pip install "pyinstaller>=6,<7" Pillow
python build.py
```
