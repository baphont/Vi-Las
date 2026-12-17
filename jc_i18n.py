"""UI language only. Keep file paths, media and saved preferences independent."""
import os as _os
import sys as _sys

def _language():
    tag = _os.environ.get("JC_UI_LANG", "").strip()
    if not tag and _sys.platform == "win32":
        try:
            import ctypes
            # The Windows display language can differ from date/number formats.
            code = ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3ff
            if code:
                return {4: "zh-TW", 17: "ja-JP"}.get(code, "en-US")
        except (AttributeError, OSError):
            pass
    if not tag:
        try:
            from PySide6.QtCore import QLocale
            tag = next(iter(QLocale.system().uiLanguages()), "")
        except ImportError:
            tag = _os.environ.get("LANG", "")
    return {"zh": "zh-TW", "ja": "ja-JP"}.get(tag.lower().replace("_","-").split("-")[0], "en-US")

LANG = _language()

def tr(zh, en, ja):
    return zh if LANG == "zh-TW" else ja if LANG == "ja-JP" else en

def msg(text):
    if LANG == "zh-TW":
        return text
    return MESSAGES[text][LANG == "ja-JP"]


MESSAGES = {
    '儲存失敗: {}': ('Could not save: {}', '保存できませんでした：{}'),
    '儲存選取': ('Save selected', '選択分を保存'),
    '刷新': ('Refresh', '更新'),
    '取消全選': ('Deselect all', '選択解除'),
    '已選取 0 張': ('0 selected', '選択中：0 枚'),
    '已選取 {} 張': ('{} selected', '選択中：{} 枚'),
    '幀': ('frames', 'フレーム'),
    '成功儲存 {} 張圖片！': ('Images saved: {}', '画像を {} 枚保存しました。'),
    '拖曳影片檔案至此以開始(全域皆可)\n輸出圖檔會以幀數自動命名\n若有問題可從下方連結詢問': ('Drop a video anywhere in this window.\nImages are named by frame number.\nFor help, use the link below.', 'ウィンドウに動画をドロップしてください。\n画像名にはフレーム番号が付きます。\nお問い合わせは下部のリンクからどうぞ。'),
    '擷取倒數': ('Last', '末尾から'),
    '每列張數': ('Per row', '1 行の枚数'),
    '準備就緒': ('Ready', '準備完了'),
    '無法開啟影片': ('Could not open the video.', '動画を開けません。'),
    '處理中...': ('Processing…', '処理中…'),
    '處理完成': ('Done', '処理完了'),
    '請選擇儲存位置': ('Choose a destination', '保存先を選択'),
    '逆向': ('Reverse', '逆方向'),
    '錯誤: {}': ('Error: {}', 'エラー：{}'),
    '錯誤: 幀數必須是數字': ('Enter a numeric frame count.', 'フレーム数は数値で入力してください。'),
    '錯誤: 未選取任何圖片': ('No images selected.', '画像が選択されていません。'),
    '錯誤: 請先拖曳一個影片檔案': ('Drop a video first.', '先に動画をドロップしてください。'),
    '順向': ('Forward', '順方向'),
}
