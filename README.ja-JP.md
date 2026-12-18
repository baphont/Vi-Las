[繁體中文（台灣）](README.md) · [English (US)](README.en-US.md) · **日本語**

# Vi-Las｜JC.WAAKU

動画の末尾からフレームを切り出すツール

起動時にシステムの表示言語に合わせて、日本語、繁体字中国語（台湾）、英語（米国）のいずれかで表示します。その他の言語では英語で表示します。

![Vi-Las](docs/vi-banner.svg)

動画をドラッグすると、末尾のフレームが一覧で表示されます。最後のフレームで人物が目を閉じていたら、少し前のコマを選んで次の動画の開始画像に使えます。候補をまとめて保存することもできます。

**[ソースコードをダウンロード](https://github.com/baphont/Vi-Las/archive/refs/heads/main.zip)**

> [!NOTE]
> **EXE 版は初回の起動に少し時間がかかります。** 初回と更新後の最初の起動時に、必要なファイルを `%LOCALAPPDATA%\JC.WORK\Runtime` に展開します。次回からは展開済みのファイルをそのまま使うため、毎回展開する必要はありません。
>
> Windows x64 版は EXE ファイル 1 つで起動でき、Python や FreeCAD を別途インストールする必要はありません。ソースコードから実行する場合のみ、以下の手順で Python と依存パッケージを用意してください。

## ウィンドウの操作

上部の余白をドラッグして移動、ダブルクリックで最大化・元のサイズに戻す、右クリックでメニューを表示できます。右上の × で閉じます。配色は左下で切り替えられます。

| ダーク（従来色） | ライト（ほうじ茶） |
| --- | --- |
| ![Vi-Las dark](docs/ja-JP/preview-dark.png) | ![Vi-Las light](docs/ja-JP/preview-light.png) |

## フレームを選ぶ

1. 動画をウィンドウにドロップします。初期設定では末尾の 30 フレームが表示されます。
2. 取得するフレーム数を変更してプレビューを更新します。表示順を逆にしたり、1 行の枚数を変えたりできます。
3. 残したいコマを選んで保存ボタンを押し、出力先のフォルダーを指定します。

JPEG ファイルの名前には、元のフレーム番号が入ります。たとえば 287 番と 291 番を選ぶと、`frame_287.jpg` と `frame_291.jpg` が保存されます。

> [!TIP]
> 30 fps の動画では 30 フレームが 1 秒分です。人物が振り向く前後の表情を比べたいときは、60 フレームに増やしてみてください。

## Python で起動する

元のプロジェクトの推奨環境は Python 3.8 以上です。プロジェクトフォルダー内に仮想環境を用意して実行します。

```bash
python -m pip install -r requirements.txt
python Vi-Las.py
```

依存パッケージを個別にインストールする場合は、次のコマンドを使います。

```bash
python -m pip install "opencv-python-headless>=4.7.0" "PySide6>=6.5.0"
```

まずは 30 秒以内の短い動画でお試しください。Windows で EXE の起動時に警告が出たら、入手元を確認してください。右下の JC.WAAKU ロゴから作者のリンク集を開けます。

[Tori Kira · その他のツール](https://link.jc-factory.net/)

Windows x64 で EXE を作成するには、上記の依存パッケージをインストールしてから実行します。

```powershell
python -m pip install "pyinstaller>=6,<7" Pillow
python build.py
```
