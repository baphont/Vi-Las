# Vi-Las | Extract the last frames of a video

Vi-Las shows the last frames of a video side by side. You can select several at once and save each as a full-resolution JPG. When generating an AI video in segments, use a frame from the end of one clip as the starting image for the next to help the scenes match.

[繁體中文（台灣）](README.md) · **English (US)** · [日本語](README.ja-JP.md)

![Vi-Las](docs/vi-banner.svg)

## Windows x64 downloads

v1.2.3　·　[Vi-Las.exe](https://github.com/baphont/Vi-Las/releases/download/v1.2.3/Vi-Las.exe)

## Choose and save frames

1. Drop a video into the window. The last 30 frames appear in reverse order. To see earlier frames, enter a larger number in **Last** and click **Refresh**.
2. Switch between **Forward** and **Reverse** to change the order. **Per row** shows one to six frames per row.
3. Click **Save selected** and choose a destination folder.

## Image size and filenames

The app saves each frame at its original resolution as `frame_NUMBER.jpg`. Frame numbers start at 1. Use a separate folder for each video to avoid overwriting files with matching numbers.

You choose the frames manually in this version. Loading more frames uses more memory.

## Window controls and previews

At startup, the app uses your Windows display language. It supports Traditional Chinese, English and Japanese. Other languages default to English.

Drag the top bar to move the window, double-click to maximize or restore it, or right-click for the window menu. Click × to close. Switch themes at the bottom left.

| Dark | Light · Hojicha |
| --- | --- |
| ![Vi-Las dark](docs/en-US/preview-dark.png) | ![Vi-Las light](docs/en-US/preview-light.png) |

## First launch on Windows

Open the Windows x64 EXE directly. It includes Python. The first launch after each download or update can take a moment while the app unpacks its files to `%LOCALAPPDATA%\JC.WORK\Runtime`. Later launches reuse those files.

## Interface font

[WAAKU Fold](fonts/README.md) SemiBold 600 is bundled with the app. It works offline without a separate font installation. Keep the copyright notice and [SIL OFL 1.1 license](fonts/OFL.txt) with the font when redistributing it.

## Run from source

[Download source ZIP](https://github.com/baphont/Vi-Las/archive/refs/heads/main.zip)

The ZIP contains source files. Extract it, open PowerShell in the project folder and use Python 3.11 to install the dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

```powershell
.\.venv\Scripts\python.exe Vi-Las.py
```

## Build the Windows x64 EXE

```powershell
.\.venv\Scripts\python.exe -m pip install "pyinstaller>=6,<7" Pillow
.\.venv\Scripts\python.exe build.py
```

[Tori Kira · JC.WAAKU](https://link.jc-factory.net/)
