**繁體中文（台灣）** · [English (US)](README.en-US.md) · [日本語](README.ja-JP.md)

# Vi-Las｜JC.WAAKU

影片尾幀擷取

啟動時會依系統的顯示語言選用繁體中文（台灣）、美式英文或日文，其他語言使用英文。

![Vi-Las 影片尾幀擷取](docs/vi-banner.svg)

把短片拖進 Vi-Las，就能並排比較片尾的畫面。如果最後一幀剛好眨眼，可以往前挑幾張，一次存成圖片，留作下一段影片的起始圖。

**[下載 Vi-Las 原始碼](https://github.com/baphont/Vi-Las/archive/refs/heads/main.zip)**

> [!NOTE]
> **EXE 版首次執行會比較緩慢。** 第一次開啟或更新版本後首次啟動時，程式會將必要元件解壓到 `%LOCALAPPDATA%\JC.WORK\Runtime`。之後會直接使用本機已解壓的元件，不必每次重新解壓。
>
> Windows x64 單檔 EXE 可直接執行，無需另裝 Python 或 FreeCAD。從原始碼執行時，才需要依下方說明安裝 Python 和相依套件。

## 無標題列介面

拖曳頂端空白處移動視窗，雙擊可最大化或還原。右鍵開啟視窗選單，按右上角 × 關閉。左下角可切換配色。

| 深色 · 原配色 | 淺色 · 焙茶 |
| --- | --- |
| ![Vi-Las dark](docs/preview-dark.png) | ![Vi-Las light](docs/preview-light.png) |

## 從片尾挑出想要的那一張

| 步驟 | 在視窗裡這樣做 |
| --- | --- |
| ① 載入短片 | 拖入影片，預設顯示倒數 30 幀。 |
| ② 比較畫面 | 調整「擷取倒數」後按「刷新」。切換順向或逆向，也可以調整每列張數。 |
| ③ 批次匯出 | 點選想保留的畫面，按「儲存選取」，選擇輸出資料夾。 |

圖檔會保留原片的幀號。例如選了第 287、291 幀，就會得到 `frame_287.jpg` 和 `frame_291.jpg`，之後可以回到原片核對。

> [!TIP]
> 30 fps 的影片，倒數 30 幀約是一秒。想比較人物轉頭前後的表情，可以改抓 60 幀。除了 AI 影片接續，也適合挑動態背景素材、逐格分析動作。

<details>
<summary><strong>用 Python 執行 · 安裝與啟動</strong></summary>

原專案建議 Python 3.8 以上。請在專案資料夾內使用獨立虛擬環境。

```bash
python -m pip install -r requirements.txt
python Vi-Las.py
```

若需手動安裝套件，請執行下列指令。

```bash
python -m pip install "opencv-python-headless>=4.7.0" "PySide6>=6.5.0"
```

</details>

建議先用 30 秒內的短片。Windows 開啟 EXE 時可能顯示安全提示，請先確認檔案來源。有問題可從程式右下角的 JC.WAAKU 連結詢問。

---

[**Tori Kira** · 作者與其他工具 ↗](https://link.jc-factory.net/)

在 Windows x64 從原始碼打包，先安裝上述相依套件，再執行

```powershell
python -m pip install "pyinstaller>=6,<7" Pillow
python build.py
```
