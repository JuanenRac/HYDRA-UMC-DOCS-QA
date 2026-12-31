<!-- =============================================================================
HYDRA-UMC-DOCS-QA - Document search assistant
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/HYDRA_UMC_BANNER.svg" alt="HYDRA-UMC-DOCS-QA banner" width="100%">
</p>

# 🔎 HYDRA-UMC-DOCS-QA

<p align="center"><a href="README.md">🇺🇸 English</a> | <a href="README_spa.md">🇪🇸 Español</a> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 简体中文</a> | 🇯🇵 <b>日本語</b> | <a href="README_por.md">🇵🇹 Português</a></p>

### 🤖 ハードウェア保守とドキュメント向け RAG ベース AI アシスタント

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Method-RAG%20%2F%20Vector%20Search-orange.svg" alt="Method">
  <img src="https://img.shields.io/badge/Platform-Hailo--10-green.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Tests-316%20passing-2ea44f.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.2.5-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-0F6CBD.svg" alt="Maturity">
</p>

---

> **安全性とセキュリティの現状:** このエコシステムは認証された安全システムではありません。ハードウェアの E-STOP 経路、ファームウェアが強制する制限やインターロックはまだありません。動作コマンドで実機が動いたのは 3D プリンターとピックアンドプレース機だけで(CNC やレーザーは未実施)、ここでの停止はいずれも安全機能ではありません。ファームウェアイメージは CRC-32 と Ed25519 署名で検査し、リリースビルドは公開済みの開発用鍵を拒否します(リレーの先の URTC のブートローダーは共有鍵を使わなくなりました。メイン基板が公開鍵の表に対して Ed25519 のレコードを検証し、拡張ボードはメイン基板がそのイメージ自体を確認した場合にだけイメージをインストールします)。TLS と相互 TLS は任意で、既定では無効です。独自基板はまだ実装も試験もされていません。ここに書かれた内容を人の安全のために頼る前に、[セキュリティベースライン](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md)と[脅威モデル](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md)をお読みください。

---

## 📋 ひと目で

| | |
|---|---|
| バージョン | `0.2.5` |
| 成熟度 | 機能する |
| テスト | 316 (`python -m pytest -q tests`) |
| 技術 | Python / TF-IDF lexical retrieval |
| 対象 | HYDRA-UMC セルの Raspberry Pi CM5 |
| 実機での確認 | 対象外：ここにあるものはハードウェア上では動きません |

**移動：** [概要](#-概要) · [アーキテクチャ](#-アーキテクチャ) · [機能](#-機能) · [セキュリティと安全](#-セキュリティと安全) · [インターフェース](#-インターフェース) · [設定](#-設定) · [クイックスタート](#-クイックスタート) · [テスト](#-テスト) · [トラブルシューティング](#-トラブルシューティング) · [リポジトリの構成](#-リポジトリの構成) · [関連プロジェクト](#-関連プロジェクト)

## 🚦 プロジェクトの状況

各行はこのリポジトリの一部分で、信号は今日どこまで進んでいるかを示します。計画ではなく、リポジトリが示せるもの（テスト、ビルド、実行）に基づいて書かれています。

🟢 完了・検証済み · 🟡 動作する（既知の制限あり） · 🟠 一部のみ、または未検証 · 🔴 未実装または動作しない · ⚪ 対象外

| 領域 | 状態 | ここでの意味 |
|---|---|---|
| ソフトウェア | 🟡 | 主な目的では動作します。足りない点はこの README の正直さの確認に書かれています |
| テスト | 🟢 | 自動テスト 316 件。変更のたびに実行されます |
| 実機 | ⚪ | 対象外：ここにあるものはハードウェア上では動きません |
| インターフェースとプロトコル | 🟡 | 提供するルートやメッセージは文書化され、クライアントで試験済みです。すべてのクライアントがまだ使ったわけではありません |
| 連携 | 🟡 | CM5 のテストベンチで他のサービスと一緒に動作し、メッセージは SDK の共通契約に従います |
| セキュリティ | 🟡 | アクセス制御、入力の制限、署名のいずれかは実装されコンピューター上で試験済みですが、プロジェクト外の誰もレビューしていません |
| デプロイ | 🟡 | CM5 のテストベンチにインストーラーとユニット付きのサービスとして導入され、更新のたびに再起動されます |
| 運用 | 🟡 | Prometheus テキスト形式の /metrics と健全性の概要を公開しますが、監視ダッシュボードにはまだ接続していません |
| アップデート | 🟡 | HYDRA-UMC-UPDATER で更新します（署名付きトレイン、バックアップ、ロールバックはコンピューター上で試験済み） |
| ドキュメント | 🟢 | 8 言語の README。変更のたびにマニフェストと照合されます |

## 🎯 概要

**HYDRA-UMC-DOCS-QA** は、現場の技術者や開発者向けに設計された専用の
検索拡張生成（RAG）アシスタントです。HYDRA-UMC エコシステムに関する
技術的な質問に対して、即座に、根拠のある回答を提供します。

`--docs` で渡された Markdown ドキュメントだけを根拠に、ローカルで、インターネット接続なしに回答し、
使用した箇所を必ず引用します。エコシステム全体のマニュアル、回路図ドキュメント、ソースコードを読み込んで
トラブルシューティング、ピン配置の照会、ファームウェアのコンパイルを支援することは目標であり、計画中で、まだ実現していません。

## 🧩 HYDRA-UMC での役割

**HYDRA-UMC-DOCS-QA** はエコシステム自身の文書から質問に答えます。最も合う箇所を見つけ、ファイルとチャンク番号を添えて引用します。Hailo-10 の認知ファミリーに属しますが、現状は言語モデルのない単純な語彙検索（TF-IDF または BM25）で、返すのは引用であり生成された回答ではありません。

> **プラットフォーム：** この README の「CM5」は、現在動作している試験用ベンチを指します。HYDRA-UMC の目標プラットフォームは NVIDIA Jetson Orin NX 16 GB ですが、これは製作も試験もされていない設計です。

## 🏛️ アーキテクチャ

<p align="center">
  <img src="images/architecture.svg" alt="HYDRA-UMC-DOCS-QA architecture" width="100%">
</p>

<details>
<summary>図のテキスト版（Mermaid）</summary>

```mermaid
flowchart LR
    Q["User Question"] --> VEC["Vector Query"]
    DB[("Project Knowledge Base")] --> VEC
    VEC --> CONTEXT["Contextual Snippets"]
    CONTEXT --> LLM["Hailo-10 LLM"]
    LLM --> ANS["Grounded Technical Answer"]
```

</details>

**この作りにした理由**

本リポジトリは Cognitive AI Node ファミリーの**子プロジェクト**です——
親プロジェクトである [HYDRA-UMC-COGNITIVE-NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE) が共有の HydraOS イメージと量子化モデルの重みを保持し、本サービスを他の 3 つの兄弟プロジェクト（VLA-Engine、Voice-UI、Semantic-Planner）とともに `docker-compose.yml` に接続します：

* **本子プロジェクトに独自のハードウェア/ファームウェア/`os/`/`models/` がない理由。** 親プロジェクトが既に保有する CM5 + Hailo-10 M.2 モジュール上で完全に動作します——モデルの重みと HydraOS イメージを 1 か所に集約することで、ファミリー全体で数 GB にも及ぶモデルの重みが 4 つの食い違ったコピーとして存在することを避けられます。
* **`src/` レイアウトを採用した理由。** インストール可能なパッケージ（`hydra_umc_docs_qa`）をリポジトリルートのツール（`bump_version.py`）から分離し、エコシステム内の他のすべての Python プロジェクトで使用されているレイアウトと一致させるためです。
* **裸の呼び出し（サブコマンドなし）が今も身元/バージョン/役割のみを表示する理由。** これはもともとの足場（スキャフォールディング）段階の動作で、まだ実際のロジックが何も存在しなかった頃に、本パッケージが正しくインストール・コンパイルされ、問題なくインポートできることを証明するものでした——今日でも、実際の `query`（TF-IDF 検索）サブコマンドと `serve`（JSON/HTTP API）サブコマンド（その足場が前提条件だったもの）と並んで、「実際にインストールされていて動くか」を素早く確認するデフォルトの手段として残っています。
* **エコシステムの他の部分との関係。** 本アシスタントは、その回答をエコシステム自身のドキュメントに基づかせることで、兄弟プロジェクトである HYDRA-UMC-SEMANTIC-PLANNER に、推論中に照会できる技術知識のソースを提供し、HYDRA-UMC-VOICE-UI とともに現場の技術者にハンズフリーのトラブルシューティング支援を提供します。
* **`index.py` の検索がなぜ埋め込みモデルではなく実際の TF-IDF なのか。** 埋め込みベースの意味検索には実際のモデル依存関係が必要です（理想的には本 README がすでに言及している Hailo-10）——標準ライブラリのみの TF-IDF/コサイン類似度インデックスは実際に動作し、テスト可能で、Python 自体以外何も必要としません。これにより本プロジェクトは、CLI や取り込みステップに触れることなく同じ `search()` 契約の背後に将来の埋め込みベースのインデックスを差し替えられる、実際に機能する検索カーネルを今日すでに持っています。
* **一致しないクエリがフォールバック回答ではなく正直な失敗を返す理由。** v0 には LLM による合成ステップがありません——取り込まれたコーパスと単語が重ならない質問には `No relevant passages found`（`main.py` を参照）が返されるだけで、実際の検索結果を装った捏造やハルシネーションによる回答が返されることは決してありません。
* **許可されていない `--docs` パスが、黙って読み飛ばされたり黙って取り込まれたりするのではなく、拒否される理由。** 「エコシステム自身のドキュメントに基づく」はずの QA アシスタントは、呼び出し元がたまたま指し示したファイルを黙って読み込んで引用してはいけません——存在しないパスや非 Markdown ファイル（迷い込んだ `.env`、ファームウェアのバイナリ）には、実際の、個別の `REJECTED ... : <理由>` という行が返されます（`ingest.py` の `validate_doc_path` を参照）。これは、*なぜ*見つからなかったのかを隠してしまう、まとめられた「何も見つかりませんでした」の代わりです。
* **コサイン類似度が、共有語を合計する前にソートする理由。** `dict.keys() & dict.keys()` は集合（set）であり、CPython における集合の反復順序はプロセスごとの文字列ハッシュのランダム化に依存します——その順序のまま浮動小数点の項を合計すると、スコアが、コーパスとクエリテキストだけでなく、たまたまどのプロセスがクエリを実行したかにも依存してしまいます。先にソートすることで、スコアは実際の入力のみに基づく純粋で再現可能な関数になります。
* **引用がファイル名だけでなく `#index` を伴う理由。** ファイル名だけでは、同じ見出しを共有する 2 つのセクション（あるいは将来的には、同じ名前を共有する 2 つの取り込まれたファイル）を区別できません——`DocChunk.index` は各チャンクの、その出典内での実際の序数位置であり、すべての引用に安定したキーを与えます。呼び出し元はこのキーを使って、同じ一節を決定的に再び取り出すことができます。

## 🖼️ スクリーンショット

テストベンチで架空のサンプルデータを使って撮影したもので、実際の設備は接続されていません。

<p align="center">
  <img src="images/screenshots/query.png" alt="ドキュメント検索" width="100%">
</p>

<p align="center"><em>`query` は質問に答える文書の箇所を、スコアと出典付きで返します。</em></p>

## ✨ 機能

* 🔍 **ローカルベクトル検索（v0）：** ローカルの Markdown ドキュメントに対する、標準ライブラリのみによる実際の TF-IDF 語彙検索。*（実際の語彙検索として実装済み——まだ埋め込みベースの意味検索ではなく、PDF の取り込みと埋め込み類似度は任意で、既定では無効です。次の 2 項目と下記の「ビルドとリリース」を参照）*
* 🔒 **実在するドキュメントのアローリスト：** 実際に存在する `.md`/`.markdown` ファイルのみが取り込まれ、引用されます——それ以外の `--docs` パス（存在しない、または許可されていないファイルタイプ）はすべて、明確で個別の理由とともに出力されて拒否され、黙って読み飛ばされたり、実際のドキュメントであるかのように黙って読み込まれたりすることはありません。*（実装済み）*
* 🔗 **追跡可能な引用：** すべての結果は `source#index` を引用します——取り込まれた正確な一節への安定した、曖昧さのないポインタであり、同じソースを再解析することで決定的に復元できます。*（実装済み）*
* 🎯 **決定的なスコアリング：** ランキングはコーパスとクエリテキストのみに基づく純粋な関数であり、インタプリタのプロセスごとのハッシュシードには依存しません。*（実装済み）*
* 🗄️ **コードを実行できないインデックスキャッシュ：** CLI の `query` は、構築したインデックスをユーザーのキャッシュディレクトリ（`HYDRA_UMC_DOCS_QA_CACHE_DIR`、なければ `XDG_CACHE_HOME`、なければ `~/.cache/hydra-umc-docs-qa`）に、各ドキュメントのパス・サイズ・更新時刻をキーとして保存します。現在は検証済みの JSON ファイルです。以前は `pickle` で、ファイルが持つ任意のコードを実行してしまうため、同じユーザーの他のプロセスがそこにファイルを置き、次の `query` に実行させることができました。置かれた、途切れた、または形の違うファイルは、単なるキャッシュミスになります。*（実装済み）*
* 🌐 **実際の JSON/HTTP API：** `serve` サブコマンドは、同じ TF-IDF 検索を長時間稼働するローカルサービス（デフォルト `127.0.0.1:8110`）として実行し、`GET /query?q=...&top_k=N` と `GET /stats` を提供します——コーパスは起動時に一度だけ取り込まれてインデックス化され、リクエストごとには行われません。実際にキャプチャされた例は [`docs/CLI_REFERENCE.md`](docs/CLI_REFERENCE.md) を参照してください。*（実装済み）*
* 📚 **コーパスマニフェスト、BM25、「回答なし」、再読み込み、確認できる引用:** `--corpus ファイル`(JSON:`roots`、`exclude` パターン、SHA-256 で固定した `documents`)が自由な `--docs` の代わりになります。読み込まれるのはルートだけで、固定した文書のバイトが変わっていれば除外され、固定がある場合はルートに置かれた新しいファイルは誰かが固定するまで引用できません。各セクションはファイルのハッシュを持つので、結果は `ソース#セクション@sha256` を引用します。`--scorer bm25`、`--stem`(慎重な語尾除去)、`--heading-boost N` は短い文章での順位付けを改善します(既定値は索引が従来どおりだったものです)。サービスは回答を拒否できます。`--min-score` と `--min-coverage`(いずれかのセクションが含む質問の語の割合)を設定すると、質問と 1 語しか共有しないセクションの代わりに、`GET /query` が文脈なしで `answerable: false` を返します(リクエストはより厳しくできますが、緩くはできません)。`POST /reload`(ベアラートークン必須、SIGHUP も可)は再起動せずディスクから索引を作り直し、失敗したら以前の索引を保ちます。`GET /stats` はチャンク数、索引の構築時刻、直近の再読み込みエラーを報告します。*(合成と実際の Markdown で試験済み、しきい値は実際の質問での調整が必要)*
* 🤖 **根拠に基づく推論：** 回答は提供されたプロジェクトドキュメントに厳密に基づきます。
* 🎙️ **音声統合：** VOICE-UI と統合され、ハンズフリーの保守サポートを実現。
* 🛠️ **コード認識：** ファームウェアモジュールと CAN プロトコルの詳細を説明できます。
* 👨‍👩‍👧 **認知 AI ノードの子プロジェクト：**
  [HYDRA-UMC-COGNITIVE-NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE) の下で 4 つの兄弟サービスの 1 つとして動作します（VLA-Engine、Voice-UI、Semantic-Planner と並んで）。独自のコピーを保持するのではなく、親プロジェクトの HydraOS イメージとモデルの重みを共有します。
* 📦 **明示的なバージョン引き上げ：** `pyproject.toml` のバージョンを上げるのは明示的な `bump` コマンド（`python tools/hydra_project_tool.py bump`、内部で `bump_version.py` を実行）だけです - ビルドがバージョンを変更することはありません。
* ✂️ **抜粋型の回答(任意):** `query --extractive` と `GET /query?...&extractive=1` は、各箇所について、先頭の文字ではなく、質問の語を最も多く含む文(その箇所の一部であり、生成された文章ではありません)を返します。
* 🔢 **エラーコードのカタログ：** `catalog` はコントローラーのブートローダーのステータスコードと失敗コード、および URTC のツールプロファイルを（読み取り専用で）読み、コードまたはツールごとに 1 セクションの文書として書き出します。`GET /error?code=0x05`（または名前）は出典 `source#section@sha256` 付きで正確に答え、文書化されていないコードではその旨を答えます。各コントローラーコードの意味はカタログに書かれており、推測で作られることはありません。
* 📦 **リリースごとのコーパス：** `bundle --release X` はインデックスを一度作り、各文書のハッシュ付きのファイルとして書き出します。任意で署名できます（鍵ファイルによる HMAC-SHA256）。`serve --bundle` はそれを読み込み、内容または署名が一致しなければ拒否します（署名なしは明示的な `--allow-unsigned-bundle` の場合のみ）。`GET /stats` にリリースが表示されます。CI での作成とイメージでの配布は、これから接続します。
* 🩺 **統一された `GET /health`（既定では閉じています）：** `serve --health-open`（または `HYDRA_UMC_DOCS_QA_HEALTH_OPEN=1`）を指定すると、サービスは `GET /health` に `{"status": "ok", "service": ..., "version": ...}` で応答します。ファミリーのすべてのサービスで同じ本文です。スイッチがなければ、ルートは存在しないルートと同じく `404` を返します。ループバック以外の呼び出し元はサービスのベアラートークンが必要で、本文にはパス・設定・秘密情報は含まれません。
* 🪪 **HYDRA-UMC-SERVER の ID（既定ではオフ）:** `serve --identity-key-file FILE`（または `HYDRA_UMC_DOCS_QA_IDENTITY_KEY_FILE=FILE`）を指定すると、サービスは自身のトークンに加えて、サーバーがログイン時に発行する署名付きトークンを受け付けます。閲覧者は読み取りだけで変更はできず、資格情報のないリクエストはループバックでも拒否されます。スイッチがなければ何も変わりません。
* 📄 **PDF の取り込み（任意、既定では無効）：** `--pdf`（または `HYDRA_UMC_DOCS_QA_PDF=1`）で `.pdf` ファイルも取り込みます。テキストのある各ページが `Page N` というタイトルの 1 セクションになり、他と同じように引用されます。標準ライブラリだけで読み、OCR は行わず（スキャンしたページは何も得られません）、フォントマップも読みません（独自のグリフコードは文字化けまたは空になります）。暗号化ファイルは拒否し、読めるページのない文書はノイズとして索引化せず報告します。*（実装済み。生成した PDF でテスト済みで、実際のマニュアルでは未検証）*
* 🧭 **埋め込み類似度（任意、既定では無効）：** `--embedder SPEC` はランキングに類似度の項を加えます（語彙スコアに、質問とセクションのベクトルのコサインに重みを掛けたものを足します）。`builtin:ngram` はプロジェクトに同梱され、タイプミスや語尾に強いですが、意味的なモデルではありません。`module:callable` は自作の関数（例：インストール済みの文埋め込みモデルのラッパー）を受け取ります。このプロジェクトはモデルに依存しません。類似度だけで見つかったセクションのカバレッジは 0 のままなので、`--min-coverage` は引き続きそれを弱い結果として扱います。*（実装済み。同梱の埋め込みと偽のモデルでテスト済みで、実際のモデルでは未検証）*

## 🔒 セキュリティと安全

| 脅威 | 防御 | 場所 |
|---|---|---|
| 誰でもコーパスを照会・再読み込みできる | 16 文字以上の任意の Bearer トークン（`--token-file` または `HYDRA_UMC_DOCS_QA_TOKEN`）が `GET /query` と `POST /reload` を守ります。サービスは既定で `127.0.0.1:8110` を待ち受けます | `access.py`, `main.py` |
| 巨大な文書、巨大なツリー、悪意のあるファイル | 読むのは `.md` と `.markdown` だけで、1 つ最大 4 MiB、展開は最大 5000 ファイル、深さは 12 階層まで。コーパスのマニフェストは最大 256 KiB で、各文書を SHA-256 で固定できます。拒否したパスは黙って無視せず報告します | `ingest.py`, `corpus.py` |
| 不合理な結果と汚染されたキャッシュ | `top_k` は最大 50。`--min-score` と `--min-coverage`（0〜1）で質問が回答済みとみなされる条件を決めます。インデックスキャッシュは最大 20 件です | `api.py`, `cache.py` |

**絶対にしないこと：** ここでは言語モデルも Hailo-10 も動きません。役割に付いた「Hailo-10」は、このファミリーが想定するハードウェアを指します。

## 🔌 インターフェース

既定は `127.0.0.1:8110` の HTTP とコマンドライン。詳しくは `docs/CLI_REFERENCE.md` を参照してください。

| トピックまたはルート | 内容 |
|---|---|
| `GET /query?q=...&top_k=N` | 最も合う箇所。それぞれ `ファイル#チャンク` として引用 |
| `GET /stats`, `POST /reload` | 稼働状況とインデックスの大きさ、コーパスの再読み込み（トークン設定時は必要） |
| `query QUESTION` | `--docs`、`--top-k 5`、`--scorer tfidf\|bm25`（BM25 k1 1.5、b 0.75）、`--stem`、`--heading-boost 1..10`、`--corpus マニフェスト` |
| `serve` | `--docs ... --addr 127.0.0.1 --port 8110 [--token-file FILE] [--min-score 0.0] [--min-coverage 0.0]` |

## ⚙️ 設定

| 変数 | 既定値 | 設定する内容 |
|---|---|---|
| `HYDRA_UMC_DOCS_QA_TOKEN`, `--token-file` | トークンなし | 任意の Bearer トークン（16 文字以上） |
| `HYDRA_UMC_DOCS_QA_CACHE_DIR` | プラットフォームのキャッシュフォルダー | インデックスキャッシュの場所 |
| `--corpus MANIFEST` | このリポジトリの README と CHANGELOG | コーパスのマニフェスト：ルート、除外、SHA-256 で固定した文書 |
| `--min-score`, `--min-coverage` | `0.0` | 質問が回答済みとみなされる条件（0〜1） |

## 🚀 クイックスタート

Python >= 3.10 が必要です。

```bash
# Linux / macOS / Git Bash
./build.sh   # .venv を作成し、パッケージを（editable モードで）インストールし、インポートを検証します
./run.sh     # エントリポイントを実行します

# Windows (cmd)
build.bat
run.bat
```

`build.sh`/`build.bat` はバージョンを変更せず（上げるのは `python tools/hydra_project_tool.py bump` だけです）、実際のテストスイートを
実行します（`pytest tests/`）。引数なしの `run.sh` の予期される出力：

```text
HYDRA-UMC-DOCS-QA v0.2.5
Docs-QA (Hailo-10) - retrieval-augmented technical assistant grounded in the ecosystem's own documentation.
```

実際の `query` サブコマンドは取り込まれた Markdown を検索します——
`--docs` が指定されない場合、デフォルトで本リポジトリ自身の
`README.md`/`CHANGELOG.md` を使用し、`--docs` で任意の実際のファイルを
渡すこともできます：

```bash
./run.sh query "CAN バス配線" --top-k 3
./run.sh query "ベクトル検索 リトリーバル" --docs docs/manual.md docs/spec.md

# Windows
run.bat query "CAN バス配線" --top-k 3
```

取り込まれたコーパスと単語が重ならない質問には、正直な
`No relevant passages found` が表示されます——v0 は実際の語彙検索であり、
生成的な回答ではありません。

すべての結果は `source#index`（例：`manual.md#1`）を引用します——その正確なチャンクへの安定した、追跡可能なポインタです。存在しない、または `.md`/`.markdown` ではない `--docs` パスは、黙って無視されるのではなく、拒否されて報告されます：

```text
$ ./run.sh query "firmware flashing" --docs manual.md ghost.md secret.env
REJECTED ghost.md: file not found (no source)
REJECTED secret.env: disallowed extension .env - only .markdown, .md are ingested
Top 1 passage(s) for: "firmware flashing"

1. [0.289] manual.md#1 - Firmware Flashing
   Flash URTC firmware over SWD or JTAG using URTC-FLASHER.
```

同じ検索は、`./run.sh serve --docs manual.md`（デフォルト `127.0.0.1:8110`）を通じて、長時間稼働する JSON/HTTP API としても利用できます。すべてのコマンドとエンドポイントの完全なリファレンス（各例は実際の実行から取得）については [`docs/CLI_REFERENCE.md`](docs/CLI_REFERENCE.md) を参照してください。

## 🧪 テスト

`python -m pytest -q tests` で自動テスト 316 件を実行します。取り込み、TF-IDF と BM25 のインデックス、決定性、キャッシュ、コーパスのマニフェスト、悪意ある入力、コマンドライン、HTTP の窓口をカバーし、ハードウェアも外部ネットワークも不要です。

CI は `HYDRA_UMC_CI=1 python tools/ci_validate.py` を実行し、マニフェスト、文書、8 つの README、図を検査します。

## 🏗️ ビルドとリリース

リリースのためにコンパイルするものはありません。`build.sh` / `build.bat` は仮想環境を作り、パッケージを編集可能モードでインストールし、テストを実行します。`build-test` は検査だけです。ビルドでバージョンが変わることはなく、上げるのは `python tools/hydra_project_tool.py bump` だけで、変更履歴も一緒に進めます。パッケージ、マニフェスト、変更履歴のバージョンは一致する必要があり、一致しなければ `ci_validate.py` が失敗します。

## 🩺 トラブルシューティング

* **`python: command not found` / ビルドがステップ 1 で失敗する。** `PATH` 上に Python >= 3.10 が必要です。Windows では [python.org](https://python.org) からインストールし、セットアップ中に「Add to PATH」がチェックされていることを確認してください。Linux/macOS では通常 `python3` という名前が使われます。
* **`build.sh` が venv をアクティブ化できない。** `python3 -m venv .venv` は、プラットフォームごとに異なる場所にアクティベートスクリプトを配置します：Linux/macOS では `.venv/bin/activate`、Windows（Git Bash から使用される Windows Python venv でも同様）では `.venv/Scripts/activate`。`build.sh` は既に両方のパスをチェックしています——それでも失敗する場合は、`.venv/` を削除して `./build.sh` を再実行し、ゼロから再構築してください。
* **`pip install -e .` が失敗する。** 通常は `.venv/` が古くなっていることが原因です。`.venv/` フォルダを削除して `./build.sh`/`build.bat` を再実行し、再作成してください。
* **`import OK` が一度も表示されない。** `python -c "import hydra_umc_docs_qa"` 自体が失敗したことを意味します——venv がアクティブな状態で再実行し、実際のトレースバックを確認してください。

## 📂 リポジトリの構成

<p align="center">
  <img src="images/repository-structure.svg" alt="Repository structure of HYDRA-UMC-DOCS-QA" width="100%">
</p>

<details>
<summary>ツリーのテキスト版</summary>

```text
HYDRA-UMC-DOCS-QA/
├── src/hydra_umc_docs_qa/
│   ├── ingest.py                                Markdown を見出し単位に分割
│   ├── index.py                                 TF-IDF と BM25 による検索
│   ├── corpus.py                                回答の根拠にできる文書
│   ├── cache.py                                 ディスク上のインデックスキャッシュ
│   ├── api.py access.py                         HTTP の窓口と任意のトークン
│   └── main.py highlight.py                     コマンドラインと一致語の強調
├── tests/                                       100 件
├── docs/                                        コマンドラインのリファレンス
├── systemd/                                     CM5 用のサービスユニット
├── tools/                                       ビルド・テスト実行、バージョン引き上げ、CI 検証、README と図の生成・検査
├── images/                                      README のバナーとスクリーンショット
├── .github/                                     CI ワークフローと Issue テンプレート
├── pyproject.toml                               パッケージのメタデータと依存関係
├── hydra-umc.project.json                       マニフェスト：バージョン・成熟度・ファミリー
├── CHANGELOG.md                                 各バージョンの変更点
├── build.sh build.bat                           ビルドスクリプト（バージョンは変えません）
├── build-test.sh build-test.bat                 ビルドスクリプト（バージョンは変えません）
├── test.sh test.bat                             テストを実行
├── Dockerfile                                   コンテナイメージ
├── bump_version.py / bump_manifest_version.py   明示的なバージョン引き上げ
├── run.sh run.bat                               サービスを起動
└── SECURITY.md SUPPORT.md CONTRIBUTING.md CODE_OF_CONDUCT.md LICENSE LICENSE.md
```

</details>

## 🗺️ ロードマップと既知の制限

**現時点の既知の制限**

* **フェーズ 1：** Hailo-10 上での VLA エンジンのデプロイとマルチモーダル入力処理。
* **フェーズ 2：** 意味プランナーと群行動モデルおよび長期記憶の統合。
* **フェーズ 3：** 音声 UI の低遅延ローカル実行と産業用ノイズキャンセリング。
* **フェーズ 4：** QA の回答に連動したインタラクティブな回路図の可視化、およびエッジデバイス向けの RAG 最適化。

## 🌍 言語

この README とリポジトリの文書は、英語・スペイン語・ドイツ語・フランス語・イタリア語・日本語・中国語・ポルトガル語（ポルトガル）の 8 言語で提供されています。8 つのファイルは同時に書かれ、同じ節と同じリンクを持つことを CI が確認します。 このリポジトリには独自の画面もメッセージカタログもないため、翻訳すべきインターフェース文字列はありません。

## 🔗 関連プロジェクト

本プロジェクトは、同じ作者(JuanenRac / Electro Hobby 3D)による HYDRA-UMC ロボティクスエコシステムの一部です。リクエストが実はこの中のどれかについてのものである可能性があるため、知っておく価値があります。

**親プロジェクト**
- **[HYDRA-UMC-COGNITIVE-NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)** — Hailo-10 コグニティブパイプライン(LLM/VLA/音声オーケストレーション)の統合ハブ。本リポジトリは、その自身のコグニティブパイプライン内における特定の段階・消費者として、この親の一部を成す。

**兄弟プロジェクト** —— HYDRA-UMC-COGNITIVE-NODE 自身の Hailo-10 コグニティブパイプラインにおける他の段階・消費者
- **[HYDRA-UMC-VOICE-UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)** — 確認ゲート付きの限定的な Watch リレーを備えた、実際の音声フロントエンド(VAD + 意図解析)。
- **[HYDRA-UMC-SEMANTIC-PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)** — MCU エラーコードに対する、実際のルールベースのタスク分解と意味的エラー復旧。
- **[HYDRA-UMC-VLA-ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)** — Vision-Language-Action モデル向けの、実際のアクショントークンのエンコード/デコードと軌道生成。
- **[HYDRA-UMC-LOCAL-TECHNICIAN](https://github.com/JuanenRac/HYDRA-UMC-LOCAL-TECHNICIAN)** — エコシステム自身のための、ローカルでポリシーゲート付きのAIメンテナンス技術者 — 観察、診断し、修正を提案する;最上位の2つのリスクレベルは意図的にまだ実装されていない。

**エコシステムの他のプロジェクト**

*コアハードウェア&プラットフォーム*
- **[HYDRA-UMC](https://github.com/JuanenRac/HYDRA-UMC)** — ロボットアームのマザーボードの設計——NVIDIA Jetson Orin NX ホスト + デュアルコア STM32H757(CM5 はパイロット試験台として残る)、CAN-OTA/SPI-OTA 経由で最大 8 本のツールアームを統括することを目指す(ファームウェアは初期段階で、実装済みの基板はまだない)。
- **[HYDRA-UMC-OS](https://github.com/JuanenRac/HYDRA-UMC-OS)** — CM5 向けの再現可能な Raspberry Pi OS プロダクト層——読み取り専用エージェント、検証済み設定/プロファイル、WiFi 初回接続プロビジョニング。
- **[HYDRA-UMC-SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)** — すべてのブリッジが自身のコマンドを検証する共有 JSON-Schema 契約とソフトウェアのジョブゲート境界(認証済みの安全機能ではない)。
- **[HYDRA-UMC-CONNECTOR-HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)** — 外部マシン用コネクタのための宣言的アダプターマニフェストのレジストリとバリデーター。SDK 自身の契約という発想を外部マシンにまで拡張し、産業用ゲートウェイ系のプロジェクトを置き換えることはありません。

*コアバックエンド&クライアント*
- **[HYDRA-UMC-SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)** — すべての制御クライアントが実際に通信する、本物のヘッドレスバックエンド(REST/WebSocket)。
- **[HYDRA-UMC-STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)** — リアルタイムのマルチロボット 3D 可視化を備えたウェブ制御ダッシュボード。
- **[HYDRA-UMC-SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)** — 複数のサーバーを同時に扱えるデスクトップ(PySide6)スウォームコマンドセンター、スタンドアロン実行ファイルとしてパッケージ化。
- **[HYDRA-UMC-ANDROID-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)** — 生体認証ログインとペアリングされた Wear OS コンパニオンを備えたネイティブ Android 制御アプリ。
- **[HYDRA-UMC-IOS-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)** — リアルタイム WebSocket 同期を備えた iOS/iPadOS 制御アプリ(SwiftUI)。
- **[HYDRA-UMC-DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)** — 本体搭載の 7 インチ DSI タッチスクリーン向けネイティブタッチ UI、CM5 自体に組み込み。
- **[HYDRA-UMC-EDITOR-URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)** — 完成したモデルを STUDIO 自身のカタログへ送信するデスクトップ用グラフィカル URDF 作成/編集ツール。
- **[HYDRA-UMC-EDITOR-STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)** — HYDRA-UMC-EDITOR-URDF も編集する同じモデルカタログ内で、実在するパーツを変換/置換/削除/追加するデスクトップ STL モデルエディタ。
- **[HYDRA-UMC-BRIDGE-AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)** — VDA 5050 MQTT パブリッシャーによる AGV/AMR フリートの調整境界(エミュレートしたフリートに対してのみテスト済み)。
- **[HYDRA-UMC-BRIDGE-CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)** — GRBL ステータス/制御バイトへのアクセスを持つ、CNC セルの高レベルコーディネーター(エミュレーターに対してのみテスト済み)。
- **[HYDRA-UMC-BRIDGE-DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)** — Boston Dynamics Spot コマンド送信機能を持つ、脚型/ヒューマノイドドロイドの調整境界(エミュレーターに対してのみテスト済み)。
- **[HYDRA-UMC-BRIDGE-LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)** — キー/筐体/インターロックの GPIO 信号 3 系統を読み取るレーザーセルのコーディネーター(模擬チップに対してのみテスト済み。レーザーの武装や発射はできない)。
- **[HYDRA-UMC-BRIDGE-OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)** — OpenPnP ピックアンドプレースの基板フローを安全に統括する高レベルコーディネーター。
- **[HYDRA-UMC-BRIDGE-PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)** — 実際にゲート制御されたジョブコマンドを持つ、Moonraker/Klipper 3D プリンター向けの安全な調整境界。
- **[HYDRA-UMC-BRIDGE-ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)** — 遅延インポートの rclpy ROS 2 トランスポートを持つコーディネーター(ROS 2 環境ではまだ実行していない)。
- **[HYDRA-UMC-BRIDGE-UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)** — MAVLink コマンド送信機能を持つ、カメラ搭載 UAV の調整境界(エミュレーターに対してのみテスト済み)。

*URTC ツールプラットフォーム*
- **[URTC](https://github.com/JuanenRac/URTC)** — 物理的な Universal Robot Tool Controller 基板向けファームウェア、CAN バス経由の 25 以上のツールプロファイル。
- **[URTC-FLASHER](https://github.com/JuanenRac/URTC-FLASHER)** — URTC 基板用のデスクトップ GUI 書き込みツール、CAN-OTA およびフルチップ SWD/JTAG。
- **[URTC-TESTER](https://github.com/JuanenRac/URTC-TESTER)** — URTC 基板向けのデスクトップ CAN バスライブ診断ツール、ツールプロファイルごとに 1 パネル。
- **[URTC-WEB-STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)** — Web Serial API を使ったブラウザベースの URTC-TESTER の代替、ローカルインストール不要。
- **[URTC-GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)** — URTC の CAN バスの前に置くゲートウェイ：許可する識別子のリスト、レート制限、セッション鍵。コンピューター上でテスト済みで、実際のバスではまだ試していません。

*ビジョン AI ノード(Hailo-8)*
- **[HYDRA-UMC-VISION-NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)** — Hailo-8 ビジョンパイプラインの統合ハブ、段階ごとの実際のハードウェア準備状況チェック付き。
- **[HYDRA-UMC-DETECTION-HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)** — Hailo アーキテクチャ/チェックサムによる安全読み込み検証を備えた、実際のコンパイル済みモデルレジストリ。
- **[HYDRA-UMC-VISION-STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)** — 実際の HailoRT 統合境界を持つ、実際の GStreamer パイプライン + MediaMTX 設定生成器。
- **[HYDRA-UMC-VISUAL-SERVOING-API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)** — ゾーン状態を条件に承認する Position-Based Visual Servoing 補正則。カメラによる姿勢推定はまだない。
- **[HYDRA-UMC-SAFETY-ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)** — ファイルから物体位置を受け取る、ゾーン侵入・キャリブレーション鮮度・E-STOP 要求の v0 ロジック。検出器は接続されておらず、物理 E-STOP もまだ配線されていない。

*オーケストレーション&スウォーム*
- **[HYDRA-UMC-ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)** — 実際の gRPC/Protobuf ヘルスレポート契約とミッションステートマシンを持つ統合ハブ。
- **[HYDRA-UMC-JOB-DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)** — 実際の HTTP API 上に構築された、優先度ベースの実際のジョブキュー(重複排除付き)。
- **[HYDRA-UMC-NODE-HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)** — リトライ/バックオフとアイデンティティ不一致検出を備えた、実際の gRPC ベースのフリートヘルスウォッチドッグ。
- **[HYDRA-UMC-PATH-PLANNER-3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)** — 実際の障害物/ワークスペース衝突検証を備えた、実際の RRT ベースの 3D 経路プランナー。
- **[HYDRA-UMC-SWARM-SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)** — 複数セルの収束についてプロパティテストされた、実際の CRDT LWW-Element-Map 状態同期。

*デジタルツイン&シミュレーション*
- **[HYDRA-UMC-TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)** — 実際のバージョン互換性同期契約を持つ、デジタルツインエンジンの統合ハブ。
- **[HYDRA-UMC-HIL-BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)** — シミュレーションと実機の間にソフトウェアの衝突インターロックを備えたハードウェア・イン・ザ・ループのルーター(実機なしでテスト済み)。
- **[HYDRA-UMC-PHYSICS-REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)** — 実際の URDF サブセットに対する、実際の順運動学と関節限界検証。
- **[HYDRA-UMC-SYNTHETIC-DATA-GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)** — YOLO/COCO アノテーションのエクスポート機能を持つ、実際のプロシージャル 2D シーンジェネレーター。

*データ&分析*
- **[HYDRA-UMC-DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)** — 実際の取り込み/クエリ HTTP API を備えた、実際の sqlite3 ベースの時系列ストア。
- **[HYDRA-UMC-ANOMALY-DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)** — ドリフト監視を備えた、実際の FFT + 統計ベースラインによる異常検知器。
- **[HYDRA-UMC-PRODUCTION-REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)** — DATALAKE の履歴に対する実際の OEE/稼働率計算、再現可能な CSV エクスポート付き。
- **[HYDRA-UMC-TELEMETRY-COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)** — シーケンス重複排除機能を備えた、DATALAKE への実際の CAN/WebSocket 取り込みパイプライン。

*産業用ゲートウェイ*
- **[HYDRA-UMC-GATEWAY-INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)** — 実際のコマンド許可リスト/バックプレッシャー層を持つ、産業用プロトコルへ中継する統合ハブ。
- **[HYDRA-UMC-OPCUA-SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)** — 実際のバイナリプロトコルクライアントセッションで検証された、実際の OPC-UA アドレス空間。
- **[HYDRA-UMC-MQTT-BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)** — クライアント単位のオプション認証とトピック ACL を備えた、実際の MQTT ブローカー。
- **[HYDRA-UMC-MTCONNECT-ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)** — 縮退モード出力を備えた、実際の MTConnect `/probe` および `/current` XML エンドポイント。

*補完ツール&エコシステム運用*
- **[HYDRA-UMC-DASHBOARD-AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)** — 誠実な統計フォールバックを備えた、DATALAKE/ANOMALY-DETECTOR 上のスマートサマリーと異常ハイライトパネル。
- **[HYDRA-UMC-TOOL-CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)** — 実際の安定した終了コード契約を持つフリート CLI、HYDRA-UMC-SERVER 自身の API の本物のライブクライアント。
- **[HYDRA-UMC-WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)** — 触覚アラートのパターンとペアリング済みスマートフォンへの音声リレーを備えた WearOS コンパニオンアプリ(物理的なウォッチではまだ実行していない)。
- **[URTC-SMART-RACK](https://github.com/JuanenRac/URTC-SMART-RACK)** — 実際の工具 ID デコードと Smart Idle 予熱ロジックを備えた、基板搭載ラック用ファームウェア。
- **[URTC-VISION-TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)** — サーマル/RGB 検査ツールヘッド向けの、ファームウェアと実際の Python ビジョンコンパニオン。
- **[HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)** — このエコシステム内のすべてのリポジトリを検出・クローン・更新する、管理用デスクトップツール。
- **[HYDRA-UMC-OS-REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)** — エコシステムの最新バージョンをプリロードした、書き込み可能なCM5イメージを構築するWindows/Linuxデスクトップツール。Raspberry Pi Imager方式の初回起動Wi-Fi/ユーザー/SSH設定を備える。
- **[HYDRA-UMC-OPS-AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)** — 保守インシデントコーディネーター: 低権限のエッジ役割がサニタイズされたインベントリ/ヘルスのスナップショットを収集し、コントロールプレーン役割がそれを読み取り専用でレンダリングして AI プロバイダーに診断の提案を依頼します - パッチを適用することも、何かをデプロイすることも決してありません。
- **[HYDRA-UMC-DEV-SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)** — 再現可能な開発ホスト（Raspberry Pi 5 / CM5）。エコシステムのソースコードを保管し、永続キューのもとで境界の明確なビルド/テストタスクを実行する。運用中の CM5 とは明確に異なる、開発専用の役割。

## 📚 ドキュメント

さらに読むには：

* [docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md) - 全コマンドとエンドポイント（実際の実行から取った出力付き）
* [エコシステムのセキュリティ基準](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md)
* [エコシステムの脅威モデル](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md)
* [このリポジトリの変更履歴](CHANGELOG.md)
* [このリポジトリのライセンス](LICENSE.md)

## 🤝 コントリビュートとコミュニティ

* プルリクエストの前に `HYDRA_UMC_CI=1 py -3 tools/ci_validate.py`（または `HYDRA_UMC_CI=1 python3 tools/ci_validate.py`）を実行してください。`CI_VALIDATION=PASS` と表示される必要があります。この確認に `build.sh` や `build.bat` は使わないでください。ビルドは検査ではありません。
* 8 つの README は HYDRA-UMC-DOCS の 1 つのソースから書かれます。手で編集しないでください。ソースを変更し、`tools/make_readmes.py` で書き直します。
* 実行していないことを README に書かないでください。事実であれば「シミュレーションのみ」「実機では未確認」と書きます。
* [CONTRIBUTING.md](CONTRIBUTING.md)、[行動規範](CODE_OF_CONDUCT.md)、[SECURITY.md](SECURITY.md)、[SUPPORT.md](SUPPORT.md) を参照してください。

## 👤 作者

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 ライセンス

GPL-3.0-or-later - [LICENSE](LICENSE).
