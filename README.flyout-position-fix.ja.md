<p align="center">
  <code>♬⋆.˚ ✩°｡⋆⸜ 🎺 ⸝⋆｡°✩ ˚.⋆♬</code>
</p>

<h1 align="center">BetterTrumpet</h1>

<p align="center">
  <a href="https://bettertrumpet.com">
    <img src="https://img.shields.io/badge/website-bettertrumpet.com-trumpet?labelColor=0a0a0a&color=4a9&style=for-the-badge" alt="Website"/>
  </a>
  <a href="https://github.com/xammen/BetterTrumpet/releases/latest">
    <img src="https://img.shields.io/github/v/release/xammen/BetterTrumpet?labelColor=0a0a0a&color=888&style=for-the-badge&label=download" alt="Latest release"/>
  </a>
  <a href="https://www.reddit.com/r/BetterTrumpet/">
    <img src="https://img.shields.io/badge/reddit-r%2FBetterTrumpet-ff4500?labelColor=0a0a0a&style=for-the-badge&logo=reddit&logoColor=ff4500" alt="Reddit"/>
  </a>
</p>

<p align="center">
  <i>Windows のアプリごとの音量調整を、もっと快適に。</i><br/>
  <i>EarTrumpet をベースに、アプリルール・プリセット・メディアポップアップ・テーマ・CLI などを強化したフォークです。</i>
</p>

<p align="center">
  <img src="assets/readme/hero.jpg" alt="BetterTrumpet の音量フライアウト" width="900"/>
</p>

<p align="center">
  <a href="#%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB">インストール</a> ・
  <a href="#%E4%B8%BB%E3%81%AA%E6%A9%9F%E8%83%BD">主な機能</a> ・
  <a href="#cli">CLI</a> ・
  <a href="#%E3%83%97%E3%83%A9%E3%82%A4%E3%83%90%E3%82%B7%E3%83%BC">プライバシー</a> ・
  <a href="#%E3%82%BD%E3%83%BC%E3%82%B9%E3%81%8B%E3%82%89%E3%83%93%E3%83%AB%E3%83%89">ビルド</a> ・
  <a href="#%E3%82%B3%E3%83%9F%E3%83%A5%E3%83%8B%E3%83%86%E3%82%A3">コミュニティ</a>
</p>

---

> **このブランチ（`flyout-position-fix`）について**
> 
> この README は、フォークブランチ `flyout-position-fix` 向けに日本語で追記しています。上流（xammen/BetterTrumpet）本体の公式READMEそのものではありません。

## このブランチでの追加・修正内容

このブランチでは、フライアウト表示位置に関する修正と設定項目を追加しています。

- **フライアウト位置のずれを修正**  
  タスクバー上/下配置時に、表示位置がトレイアイコン位置ではなく作業領域端基準で寄ってしまう問題を修正しました。
- **表示位置オプションを追加**  
  フライアウトの表示位置を設定で選べるようにしました。
  - タスクバー基準（既定）
  - トレイアイコン付近
  - 左上
  - 右上
  - 左下
  - 右下
- **設定UI対応**  
  新しい設定画面（WebView2）と従来設定画面の両方に表示位置設定を追加。
- **日本語リソース追加**  
  追加した表示位置設定の文言を `ja-JP` リソースにも追加。

### 補足（動作）
- 既定は **トレイアイコン付近** です（`FlyoutPosition` の既定値）。
- トレイアイコン座標が取得できない起動経路（キーボード/ショートカットなど）では、タスクバー基準位置にフォールバックします。
- このブランチはローカルビルド済み配布物ではなく、GitHub Actions でビルドして確認する想定です。

## BetterTrumpet とは

Windows 標準の音量ミキサーは操作が深く、設定も保持されにくいことがあります。BetterTrumpet はトレイに常駐し、音量操作をすばやく快適にします。

- **アプリごとの音量をすぐ調整**: トレイアイコンをクリックして、スライダーを動かすだけ。
- **設定を覚える**: アプリ起動時の音量設定、ミュート維持、音量固定などが可能。
- **ワンクリックで環境切り替え**: 出力先・マイク・音量などをプリセットとして保存/復元。
- **ホバーでメディア操作**: トレイアイコン上で再生中メディアを操作可能。
- **Windows 10/11 に馴染むUI**: テーマ変更にも対応。

[EarTrumpet](https://github.com/File-New-Project/EarTrumpet) をベースにしたフォークです。

## インストール

| 方法 | コマンド / リンク |
| --- | --- |
| **インストーラー / ポータブルZIP** | [GitHub Releases](https://github.com/xammen/BetterTrumpet/releases/latest) |
| **Winget** | `winget install --id xmn.BetterTrumpet` |
| **Chocolatey** | `choco install bettertrumpet` |

対応OS: Windows 10（1809以降） / Windows 11  
設定画面（新UI）には Microsoft Edge WebView2 Runtime が必要です（Windows 11 や最新の Windows 10 では通常同梱されています）。

> **Windows Defender / SmartScreen の警告について**  
> 現在の配布物はコード署名が未対応のため、誤検知される場合があります。各リリースには `release-checksums-X.Y.Z.txt`（SHA-256）があるので、必要に応じて検証してください。

## 主な機能

### アプリごとの音量調整

<p align="center">
  <img src="https://github.com/xammen/BetterTrumpet/releases/download/v3.0.11/3.0.11.gif" alt="BetterTrumpet のフライアウト動作" width="420"/>
</p>

- 再生中アプリごとに個別スライダー
- 出力デバイスごとのグループ表示
- アプリを特定の出力先へ送る（例: ゲームはヘッドセット、音楽はスピーカー）
- 不要なアプリ/デバイスの非表示
- `Ctrl+クリック` でソロ化、`Ctrl+Z / Ctrl+Y` で音量変更の取り消し/やり直し、`Ctrl+P` でピン留め
- フライアウト/ミキサー/音量上下/デバイス切替などのグローバルホットキー

### アプリルール

アプリ再起動後や再ログイン後もルールを維持できます。

- **起動時に音量を設定**
- **音量を固定（ロック）**
- **常にミュート**
- **フォルダ単位の既定音量**（ゲームライブラリなどに便利）
- **フォーカス喪失時に音量を下げる（フェード対応）**

### QuickTrumpet（プリセット）

現在の状態をプリセットとして保存し、ホットキーやCLIからすぐ復元できます。  
出力デバイス/マイク/デバイス音量/アプリ音量などをまとめて切り替え可能です。

### メディアポップアップ

<p align="center">
  <img src="assets/readme/media-popup.png" alt="メディアポップアップ" width="300"/>
</p>

トレイアイコンにマウスを乗せると、再生中メディアの操作（再生/停止、スキップ、シーク、シャッフル、リピートなど）ができます。  
展開してカバーアート表示にも対応します。

### 見た目のカスタマイズ

<div align="center">
  <table>
    <tr>
      <td align="center">
        <img src="assets/Windows.png" alt="Windows theme" width="240" />
        <br />
        <sub>Windows テーマ（既定）</sub>
      </td>
      <td align="center">
        <img src="assets/Spotify.png" alt="Spotify theme" width="240" />
        <br />
        <sub>Spotify テーマ</sub>
      </td>
      <td align="center">
        <img src="assets/readme/theme-custom.png" alt="Custom colors" width="180" />
        <br />
        <sub>カスタムカラー</sub>
      </td>
    </tr>
  </table>
</div>

- 12種類の内蔵テーマ（Discord / Nord / Dracula / Catppuccin / 高コントラスト など）
- ウィンドウ透明度、ピークメーター表示スタイルの変更
- 再生中のカバーアートに合わせてスライダー色を変えるアルバムアートモード
- 省エネモード（常時 or バッテリー時のみ）

### 設定画面

検索付きのモダンな設定画面を搭載しています（「mute」「startup」などで項目を検索可能）。  
従来の設定ウィンドウも利用できます。

## CLI

BetterTrumpet には `bt` コマンドがあり、実行中のアプリを操作できます（インストーラーで PATH 追加可）。  
出力は JSON なのでスクリプトにも使いやすいです。

```powershell
bt help                          # コマンド一覧
bt volume discord 40             # アプリ音量を設定
bt toggle-mute spotify           # ミュート切り替え
bt set-default "Headphones"      # 既定の出力デバイスを変更
bt save gaming                   # 現在の構成をプリセット保存
bt gaming                        # プリセットを適用
bt preset next                   # プリセットを順送り
bt doctor                        # 簡易診断
```

詳細は [docs/CLI.md](docs/CLI.md) を参照してください。

## プライバシー

- **匿名の利用Ping**（任意設定）: 起動時にランダムなインストールID、アプリ版、Windows版、時刻を bettertrumpet.com に送信します。初回インストール時に確認されます。EU/UKやポータブル版では既定でオフです。
- **更新チェック**: 6時間ごとに GitHub API へ最新リリースを確認します（別設定）。
- **診断エクスポート**: ユーザーが手動で作成するZIPのみ。自動アップロードはありません。
- それ以外のデータ送信（クラッシュレポート、解析SDKなど）はありません。

詳細は [PRIVACY.md](PRIVACY.md) を参照してください。

## ソースからビルド

必要なもの:
- .NET 8 SDK
- Node.js（設定UIのビルドに使用）

このアプリは x86 ビルドです。

```powershell
git clone https://github.com/xammen/BetterTrumpet
cd BetterTrumpet
dotnet build EarTrumpet\EarTrumpet.csproj -c Release -r win-x86 --self-contained -p:Platform=x86 -p:OutputPath="..\Build\Release"
```

出力先: `Build\Release\BetterTrumpet.exe`

補足:
- `build-portable.ps1` でポータブルZIPを作成できます
- `installer.iss` を [Inno Setup 6](https://jrsoftware.org/isinfo.php) でビルドするとインストーラーを作成できます

## GitHub Actions でビルドする（フォーク向け）

このリポジトリには `.github/workflows/build.yml` があり、手動実行（`workflow_dispatch`）できます。

1. GitHub 上で対象ブランチを開く（例: `flyout-position-fix`）
2. **Actions** → **Build release** を開く
3. **Run workflow** を押し、`Use workflow from` で対象ブランチを選ぶ
4. 完了後、Artifacts から `BetterTrumpet-<version>` をダウンロード

Artifacts には以下が含まれます:
- `BetterTrumpet-<version>-setup.exe`
- `BetterTrumpet-<version>-portable.zip`
- `release-checksums-<version>.txt`

## コード署名ポリシー

[SignPath.io](https://about.signpath.io/) による無料コード署名、証明書は [SignPath Foundation](https://signpath.org/) 提供。

- **Committers and reviewers:** [xammen](https://github.com/xammen)
- **Approvers:** [xammen](https://github.com/xammen)

プライバシー: [PRIVACY.md](PRIVACY.md)

## コミュニティ

- [GitHub Issues](https://github.com/xammen/BetterTrumpet/issues)（バグ報告・機能要望）
- [r/BetterTrumpet](https://www.reddit.com/r/BetterTrumpet/)（雑談・フィードバック）

## クレジット

Built on [EarTrumpet](https://github.com/File-New-Project/EarTrumpet) by David Golden, Rafael Rivera and Dave Amenta.

## ライセンス

[MIT](./LICENSE)

<p align="center">
  <br/>
  <code>♬⋆.˚ ✩°｡⋆⸜ 🎺 ⸝⋆｡°✩ ˚.⋆♬</code>
  <br/>
  <br/>
  <i>made with volume ˚ʚ♡ɞ˚</i>
  <br/>
  <br/>
</p>
