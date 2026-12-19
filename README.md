**繁體中文（台灣）** · [English (US)](README.en-US.md) · [日本語](README.ja-JP.md)

# Vi-Las｜JC.WAAKU

Vi-Las 會自動列出影片最後幾幀，方便逐張比較。選中的畫面可以一次存成多張 JPG，保留原始解析度。

![Vi-Las 影片尾幀擷取](docs/vi-banner.svg)

## 挑選與儲存

1. 把影片拖進視窗。預設會從最後一幀往前顯示 30 幀。想看更早的畫面，在「擷取倒數」輸入較大的幀數，再按「刷新」。
2. 用「順向」或「逆向」切換排列順序。「每列張數」可調成 1 到 6 張。
3. 選好畫面後按「儲存選取」，再選輸出資料夾。

## 圖片與檔名

圖片會保留原始畫面尺寸。檔名為 `frame_幀號.jpg`，幀號從 1 開始。不同影片可能產生同名圖檔，建議分開資料夾儲存，以免覆蓋。

這個版本由你手動挑選畫面。一次擷取越多幀，使用的記憶體也越多。

## 介面與預覽

介面會在啟動時跟隨 Windows 顯示語言。支援繁體中文、英文和日文，其他語言顯示英文。

拖曳視窗頂端的空白處可移動視窗，雙擊可放大或還原。按右鍵開啟視窗選單，按 × 關閉。左下角可切換深淺色。

| 深色 | 焙茶淺色 |
| --- | --- |
| ![Vi-Las dark](docs/preview-dark.png) | ![Vi-Las light](docs/preview-light.png) |

## Windows 執行檔與首次啟動

Windows x64 的單檔 EXE 可直接開啟，免裝 Python。首次啟動或更新後第一次開啟時，程式會把元件解壓到 `%LOCALAPPDATA%\JC.WORK\Runtime`，需要稍等。之後會沿用已解壓的元件。

## 介面字型

內建 [WAAKU Fold 方折體](fonts/README.md) SemiBold 600，免安裝，啟動時不需連網下載字型。字型採 [SIL OFL 1.1](fonts/OFL.txt) 授權，散布時請保留版權與授權文件。

## 下載與執行原始碼

[下載原始碼 ZIP](https://github.com/baphont/Vi-Las/archive/refs/heads/main.zip)

ZIP 內是原始碼。解壓後在專案資料夾開啟 PowerShell，用 Python 3.11 安裝套件。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

```powershell
.\.venv\Scripts\python.exe Vi-Las.py
```

## 自行打包 Windows x64 版

```powershell
.\.venv\Scripts\python.exe -m pip install "pyinstaller>=6,<7" Pillow
.\.venv\Scripts\python.exe build.py
```

[Tori Kira · JC.WAAKU](https://link.jc-factory.net/)
