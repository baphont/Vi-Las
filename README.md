# Vi-Las ｜ 影片尾幀擷取

從短片結尾挑出清楚的幾張畫面，一次存成 JPG。接續生成下一段 AI 影片時，可以避開最後一幀的眨眼、模糊或變形。

**[Vi-Las.exe（Google Drive，需存取權）](https://drive.google.com/file/d/1gkMfHIGQtZiiHUHyLMuLkeaMTN4CJfkK/view?usp=drive_link)** · [作者與其他工具](https://linktr.ee/tori.kira)

## 用最後一秒挑圖

1. 把影片拖進視窗。預設讀取最後 30 幀，對 30 fps 的影片來說約一秒。
2. 想再往前找，把「擷取倒數」改成 60，按「刷新」。可切換順向或逆向，並調整每列張數。
3. 點選多張候選畫面，按「儲存選取」，再選輸出資料夾。

輸出檔名沿用原片的幀號，例如 `frame_287.jpg`。處理多部影片時建議分開存放，避免同幀號的圖片互相覆蓋。

## 從原始碼啟動

在專案資料夾開啟終端機，使用同一個 Python 環境執行下列指令。

```sh
python -m pip install -r requirements.txt
python Vi-Las.py
```

選取範圍越大，記憶體用量也越高。高解析度影片建議先從 10 到 30 幀試起。

想讓挑好的片段正放再倒放，可以接著用 [Vi-REW](https://github.com/baphont/Vi-REW)。
