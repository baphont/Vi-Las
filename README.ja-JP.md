# Vi-Las｜動画の末尾からフレームを抽出

Vi-Las は動画の末尾のフレームを一覧表示します。複数のフレームを選び、元の解像度のまま個別の JPG 画像として一括保存できます。AI で動画を分けて生成するときは、前の動画の末尾から選んだ画像を次の動画の開始画像に使うと、映像が自然につながります。

[繁體中文（台灣）](README.md) · [English (US)](README.en-US.md) · **日本語**

![Vi-Las](docs/vi-banner.svg)

## Windows x64 版のダウンロード

v1.2.4　·　[Vi-Las.exe](https://github.com/baphont/Vi-Las/releases/download/v1.2.4/Vi-Las.exe)

## フレームを選んで保存する

1. 動画をドロップします。初期設定では末尾の 30 フレームが新しい順に表示されます。もっと前の場面を見るには「末尾から」の数値を増やして「更新」を押します。
2. 「順方向」と「逆方向」で表示順を切り替えます。「1 行の枚数」は 1～6 枚に設定できます。
3. 画像を選んで「選択分を保存」を押し、保存先のフォルダーを選びます。

## 画像サイズとファイル名

元の解像度のまま `frame_フレーム番号.jpg` という名前で保存されます。番号は 1 から始まります。同名ファイルの上書きを防ぐため、動画ごとに保存先を分けてください。

この版では保存する画像を手動で選びます。読み込む枚数が多いほどメモリを使います。

## 画面と操作

起動時に Windows の表示言語に合わせて、日本語、繁体字中国語、英語のいずれかで表示します。その他の言語では英語になります。

上部の余白をドラッグすると移動、ダブルクリックすると最大化・元に戻す操作ができます。右クリックでメニューを開き、× で閉じます。左下で配色を切り替えられます。

| ダーク | ライト・ほうじ茶 |
| --- | --- |
| ![Vi-Las dark](docs/ja-JP/preview-dark.png) | ![Vi-Las light](docs/ja-JP/preview-light.png) |

## Windows 版の初回起動

Windows x64 版の EXE は Python をインストールせずに実行できます。初回と更新後の初回は `%LOCALAPPDATA%\JC.WORK\Runtime` に必要なファイルを展開するため、起動に少し時間がかかります。次回からは展開済みのファイルを使います。

## 画面のフォント

[WAAKU Fold](fonts/README.md) SemiBold 600 を同梱しています。フォントのインストールや起動時のダウンロードは不要です。フォントを再配布する際は著作権表示と [SIL OFL 1.1](fonts/OFL.txt) のライセンス文書を同梱してください。

## ソースコードから起動する

[ソースコードをダウンロード（ZIP）](https://github.com/baphont/Vi-Las/archive/refs/heads/main.zip)

ZIP にはソースコードが入っています。展開したフォルダーで PowerShell を開き、Python 3.11 で必要なパッケージをインストールします。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

```powershell
.\.venv\Scripts\python.exe Vi-Las.py
```

## Windows x64 版のビルド

```powershell
.\.venv\Scripts\python.exe -m pip install "pyinstaller>=6,<7" Pillow
.\.venv\Scripts\python.exe build.py
```

[Tori Kira · JC.WAAKU](https://link.jc-factory.net/)
