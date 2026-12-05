# DeepSeek-chan Follower for Skyrim SE / AE

<p align="center">
  日本語 · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="docs/images/preview-whiterun.jpg" alt="ホワイトランの広場で笑顔を見せる大肥魚（DeepSeek-chan）フォロワー" width="100%">
</p>

[tegnike/deepseek-chan-vrm](https://github.com/tegnike/deepseek-chan-vrm) の DeepSeek-chan VRM 1.0 モデルを、[VRM2Skyrim 0.15.0](https://github.com/maha0525/VRM2Skyrim) で *Skyrim Special Edition / Anniversary Edition* 向けフォロワー MOD に変換したパッケージです。

> [!NOTE]
> **非公式のファン制作です。** DeepSeek の公式キャラクターではなく、DeepSeek とは関係ありません。DeepSeek の名称とロゴの権利は、それぞれの権利者にあります。

<p align="center">
  <img src="docs/images/combat-melee.jpg" alt="ホワイトラン衛兵と両手武器で戦う大肥魚フォロワー" width="49%">
  <img src="docs/images/combat-frost.jpg" alt="氷の魔法を放つ大肥魚フォロワーの後ろ姿" width="49%">
</p>

---

## 特徴

- **名前**：`大肥魚`（English 版：`DeepSeek-chan` / 简体中文版：`大肥鱼` / 繁體中文版：`大肥魚`）
- **多言語対応（FOMOD）**：MO2 / Vortex の導入画面で **日本語 / English / 简体中文 / 繁體中文** を選択可能（名前・鳴き声字幕・フォロワー会話選択肢が切り替わります。音声は共通です）
- **出会い場所**：ホワイトランの **キナレス聖堂（Temple of Kynareth）** 内部
  - 通常のフォロワー会話（「ついてきてくれ。力を貸してほしい」）で勧誘・待機・解散・荷物交換ができます。
- **表情・リップシンク・まばたき**：VRM 1.0 の表情シェイプキーを Skyrim SE の HeadPart / FaceGeom `.tri` モーフに変換済み
- **物理揺れ（FSMP）**：髪・スカート・クジラのしっぽ・リボンが Faster HDT-SMP で揺れます
- **カスタムボイス**：38 本のカスタム音声（`鯨！` / `哦鯨鯨～` 系）を収録（ElevenLabs `elevenlabs.io` の Voice Library「Anna Su」で生成）
- **MToon トゥーン描画対応（任意）**：別配布のトゥーンシェーダーを導入すると、他の NPC や背景に影響を与えずに本体だけをアニメ調の陰影・輪郭線で描画できます（未導入でも通常の Skyrim ライティングで問題なく動作します）
- **着席時の高さ自動補正**：SKSE64 経由で椅子・ベンチに座ったときの座面高さを自動調整
- **戦闘スタイル**：両手武器系（`csHumanBoss2H`）
  - **シャウト**：フロストブレス、氷晶、激しき力
  - **魔法**：水中呼吸、氷結、アイススパイク
- **衣装**：オリジナルのメイド服一体型（着脱不可）

---

## ダウンロード

[GitHub Releases](https://github.com/maha0525/deepseek-chan-follower-skyrim/releases) から以下のアーカイブをダウンロードしてください。

| ファイル | 必須 / 任意 | 内容 |
| --- | --- | --- |
| `DeepSeek_chan_Follower-VRM2Skyrim-0.15.2.zip` | **必須** | フォロワー MOD 本体（約 161 MB、**FOMOD 多言語インストーラー対応：日本語 / English / 简体中文 / 繁體中文**） |
| `VRM2Skyrim-Toon-Shader-0.15.0.zip` | 任意 | MToon トゥーン描画用シェーダー（約 60 KB、**Bottled Shaders 2.0.7 専用**） |

---

## 前提環境

| 機能 | 必要な環境 | 備考 |
| --- | --- | --- |
| **基本動作（同行・戦闘・表情・カスタムボイス）** | Skyrim SE / AE 本体のみ | トゥーンシェーダーなしでも通常の Skyrim 質感で動作します |
| **物理揺れ・着席高さ補正（推奨）** | **SKSE64** + **Faster HDT-SMP（FSMP）** | `skse64_loader.exe` から起動してください |
| **トゥーン描画（任意）** | **SKSE64** + **Community Shaders（[Bottled Shaders 2.0.7](https://www.nexusmods.com/skyrimspecialedition/mods/192816) / `CommunityShaders.dll` `2.0.0.0`）** + `VRM2Skyrim-Toon-Shader-0.15.0.zip` | 下の注意事項を必ず確認してください |

> [!IMPORTANT]
> **トゥーンシェーダー ZIP の対応バージョンについて**
> `VRM2Skyrim-Toon-Shader-0.15.0.zip` は **Bottled Shaders 2.0.7**（`CommunityShaders.dll` `2.0.0.0`）の `Shaders/Lighting.hlsl` と `Shaders/DeferredCompositeCS.hlsl` を上書きする専用パッチです。
> **バニラ環境・ENB 環境・他のバージョンの Community Shaders / Bottled Shaders 環境には導入しないでください**（描画崩れやエラーの原因になります）。トゥーン描画を使わない場合は本体 ZIP のみを導入してください。

---

## 導入手順

### 基本導入（MO2 / Vortex 共通）

1. `DeepSeek_chan_Follower-VRM2Skyrim-0.15.2.zip` を Mod Organizer 2 または Vortex でインストールし、表示される **FOMOD 画面で言語（日本語 / English / 简体中文 / 繁體中文）を選択**して有効化します。
   - 手動導入する場合は、`common/` の中身と `lang/<言語>/DeepSeek_chan_Follower.esp` を `Data/` フォルダへコピーしてください。
2. プラグイン一覧で **`DeepSeek_chan_Follower.esp`** が有効になっていることを確認します。
3. **`skse64_loader.exe`** から Skyrim を起動し、ホワイトランの **キナレス聖堂** で `大肥魚` に話しかけます。

### トゥーン描画を有効にする場合（任意）

1. **Bottled Shaders 2.0.7** を導入して有効化します。
2. **`VRM2Skyrim-Toon-Shader-0.15.0.zip`** を MOD として追加し、上書き優先順位を **Bottled Shaders 本体より後（優先）** に設定します。
   - **MO2**：左ペインで Bottled Shaders より下に配置
   - **Vortex**：ファイル競合ルールで Bottled Shaders より **After（後）** に設定して **Deploy Mods**
3. **ゲームを終了した状態で**、`Data/ShaderCache` フォルダ（MO2 の `Overwrite/ShaderCache` がある場合も）を別名に退避または削除します。
4. `skse64_loader.exe` から Skyrim を起動します（初回起動時にシェーダーが再コンパイルされます）。

> [!TIP]
> 将来 Community Shaders / Bottled Shaders 本体をアップデートする際は、先に `VRM2Skyrim-Toon-Shader-0.15.0.zip` を無効化してから更新してください。

---

## 既知の仕様・ヒント

- **コンソールで現在位置を調べる場合**：
  `player.placeatme` は使わず（キナレス聖堂に永続リファレンスが配置済みです）、以下のコマンドを使ってください。
  ```text
  help "V2S_DeepSeek_chan_FollowerFollowerREF" 4
  ```
  表示された `ACHR` の FormID を確認して `player.moveto <FormID>` を実行します。
- 新規導入・動作確認にはテストセーブの使用をおすすめします。
- 元のメイド衣装は一体型のため着脱できません。
- ラグドールのコリジョン形状・制約はアバターに合わせて未調整です。
- トゥーンシェーダーを導入してもリアルな陰影のままの場合は、`skse64_loader.exe` からの起動・`Lighting.hlsl` / `DeferredCompositeCS.hlsl` の上書き順・`ShaderCache` の退避を再確認してください。

---

## クレジット

- **原作キャラクター「溟月」**：上善无形（[原作者の投稿](https://www.bilibili.com/opus/1231977657712771073)、CC BY-NC-SA 4.0）
- **メイド版デザイン**：ZipZipPipe（[素材の使用声明](https://t.bilibili.com/1231980045693616162)、CC BY-NC-SA 4.0）
- **3Dモデル（VRM 1.0）**：ニケ（[tegnike/deepseek-chan-vrm](https://github.com/tegnike/deepseek-chan-vrm)、[きゃらくる（Charakuru）](https://github.com/nanocle/Charakuru)使用、CC BY-NC-SA 4.0）
- **カスタムボイス生成**：[ElevenLabs](https://elevenlabs.io)（`elevenlabs.io`、Voice Library: Anna Su）
- **変換ツール**：[VRM2Skyrim 0.15.0](https://github.com/maha0525/VRM2Skyrim)（maha0525）
- **トゥーンシェーダーベース（任意別配布）**：Community Shaders / [Bottled Shaders 2.0.7](https://www.nexusmods.com/skyrimspecialedition/mods/192816)

---

## ライセンス

この MOD パッケージには複数系統の素材が含まれており、コンポーネントごとに適用条件が異なります。詳細は [LICENSE](LICENSE) および [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) をご覧ください。

| 対象 | ライセンス / 条件 |
| --- | --- |
| **3Dモデル・テクスチャ・表情モーフ派生アセット** | **[CC BY-NC-SA 4.0](LICENSE)**（元 VRM からの継承。クレジット必須・非営利・改変物は同一ライセンスで共有） |
| **カスタムボイス（`.fuz` × 38）** | **[ElevenLabs 利用規約](https://elevenlabs.io/terms-of-use) / Voice Library Addendum** に基づく非商用配布（CC BY-NC-SA 4.0 の再配布許諾対象外） |
| **VRM2Skyrim ランタイムスクリプト（`.psc` / `.pex`）** | **MIT License**（Copyright (c) 2026 maha0525 and VRM2Skyrim contributors） |
| **Skyrim ゲーム由来リソース（`skeleton.nif` 等）** | Bethesda / ZeniMax の Skyrim MOD 規約の範囲（CC BY-NC-SA 4.0 対象外） |
| **任意別配布：`VRM2Skyrim-Toon-Shader-0.15.0.zip`** | **GPL-3.0（Community Shaders Modding Exception / Linking Exception 付き）**（シェーダー ZIP 内にライセンス全文を同梱） |
