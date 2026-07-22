# ペンギンクイズ

ペンギンについての知識を楽しく学べる、Tkinter製の4択クイズアプリです。プログラミング学習を始めて最初に完成させた作品です。

![Python](https://img.shields.io/badge/Python-3.x-blue)

## 特徴

- ペンギンに関する4択クイズを全40問収録（生息地・身体構造・繁殖・捕食・追加雑学の5ジャンル）
- 名前を入力するとオープニングでチュートリアル（操作説明）が流れる
- 出題分野・出題形式（正答/解説の表示タイミング）・制限時間（10〜60秒 または無制限）を自由に選択可能
- 全問終了後、正答数に応じたリザルト（称号）とコメントを表示
- ペンギンのイラストがリアクションしてくれる、あたたかみのあるUI

## デモ

![screenshot](docs/screenshot1.png)
![screenshot](docs/screenshot2.png)
![screenshot](docs/screenshot3.png)
![screenshot](docs/screenshot4.png)
![screenshot](docs/screenshot5.png)
![screenshot](docs/screenshot6.png)
![screenshot](docs/screenshot7.png)

## 動作環境

- Python 3.x
- 標準ライブラリのみ使用（`tkinter`, `random`）※追加インストールは不要です

## 遊び方

1. リポジトリをクローンまたはダウンロードします。

   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   cd <repo-name>
   ```

2. アプリを起動します。

   ```bash
   python penguin_quiz.py
   ```

3. 名前を入力し、案内に従って出題分野・出題形式・制限時間を選択してクイズに挑戦しましょう。

## ファイル構成

```
.
├── penguin_quiz.py        # メインプログラム
├── penguin_image/         # UIで使用するペンギンのイラスト・画像素材
├── docs/
│   └── screenshot.png     # デモ画像（README表示用）
└── README.md
```

## 注意事項

- 実行時は `penguin_image` フォルダをスクリプトと同じ階層に置いてください（画像を相対パスで読み込んでいます）。

## 今後の課題

- クイズの問題数・ジャンルの追加
- スコア履歴の保存機能
- 効果音の追加

## ライセンス

このプロジェクトは学習目的で作成したものです。ライセンスは特に定めていません。
