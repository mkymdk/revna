# revna — Streamlit demo baseline

現時点で実アプリの用途は未確定です。Streamlit標準デモを基盤として保持しています。サンプルの内容は製品機能ではありません。

## ローカル起動（Python 3.11）

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run Hello.py
```

Windows PowerShellは `.venv\Scripts\Activate.ps1` を使います。ブラウザで localhost:8501 を開きます。

## ページと検証

- Hello.py: ホーム
- pages/: Animation、Plotting、Mapping、DataFrame の4種の標準デモ
- 新規機能は pages/ に別ファイルを追加し、標準デモと区別する。
- Mapping / DataFrameは実行時に外部データを取得する。オフラインのスモークテストでは合成データに差し替える。

```sh
python -m unittest discover -s tests -v
```

直接依存のバージョンを固定した初期候補です。推移依存は未ロック。更新時はクリーン環境で全テストとブラウザ確認、依存脆弱性チェックを実施してください。元のデモの著作権・ライセンスは各ファイルに保持します。
