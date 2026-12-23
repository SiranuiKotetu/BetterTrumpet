#!/usr/bin/env python3
"""BetterTrumpet 日本語化パッチ (flyout-position-fix ブランチ向け)"""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

TRANS = {
    'AboutDeveloper': '開発: xammen',  'AboutFeedback': 'フィードバックと要望',  'AboutFork': 'EarTrumpet のフォーク（素晴らしい作品に感謝！）',  'AboutGitHub': 'GitHub リポジトリ',
    'AboutReportBug': 'バグを報告',  'AppCategoryDescription': 'バージョン、更新、プライバシー',  'AppCategoryTitle': 'アプリケーション',  'AppDisplayName': 'BetterTrumpet',
    'AppRulesAddButtonText': '追加',  'AppRulesAddHeaderDesc': 'アプリを追加しただけでは動作は設定されません。追加後に必要な動作を選んでください。',  'AppRulesAddHeaderText': 'アプリプロファイルを追加',  'AppRulesAddPlaceholderText': '実行ファイル名（例: steam.exe）',
    'AppRulesAddRuleButtonText': 'ルールを追加',  'AppRulesBrowseButtonText': '参照…',  'AppRulesBrowseDialogFilter': 'アプリケーション (*.exe)|*.exe',  'AppRulesBrowseDialogTitle': 'アプリケーションを選択',
    'AppRulesClearAllButtonText': 'すべて削除',  'AppRulesClearAllConfirmText': '保存されているアプリルールをすべて削除しますか？ミュート中のアプリは解除するまでミュートのままです。',  'AppRulesClearAllConfirmTitle': 'すべてのアプリルールを削除',  'AppRulesEmptyText': 'アプリプロファイルはまだありません。ここで追加するか、フライアウト内のアプリメニューから追加できます。',
    'AppRulesFocusLostColumnText': 'フォーカス喪失',  'AppRulesHardMuteColumnText': 'ミュート維持',  'AppRulesListHeaderDesc': '削除するまでプロファイルは保持されます。以下の各動作を個別に有効にできます。',  'AppRulesListHeaderText': 'アプリプロファイル',
    'AppRulesModeLaunchDesc': '目標音量を一度だけ適用',  'AppRulesModeLaunchText': '起動時に設定',  'AppRulesModeLockDesc': '常に指定した音量を維持',  'AppRulesModeLockText': '固定',
    'AppRulesModeNoneText': '音量ルールなし',  'AppRulesNoActiveActionsText': '有効な動作がありません。削除するまでこのプロファイルは保持されます。',  'AppRulesRemoveButtonText': 'このアプリプロファイルを削除',  'AppRulesSettingsPageSubtitle': 'ミュート・フォーカス喪失・音量の動作を個別に設定できるアプリプロファイル',
    'AppRulesSettingsPageText': 'アプリルール',  'AppRulesSharedExeWarningText': 'ルールは実行ファイル名で管理されるため、同じアプリの複数ウィンドウやタブにまとめて適用されます。',  'AppRulesStatusNotRunningText': '未実行',  'AppRulesStatusRunningText': '実行中',
    'AppRulesTargetVolumeText': '目標音量',  'AppRulesVolumeBehaviorText': '音量の動作',  'AppRulesVolumeColumnText': '音量',  'AppearanceSettingsPageSubtitle': 'デスクトップ上での BetterTrumpet の見た目をカスタマイズ。',
    'AppearanceSettingsPageText': '外観',  'AutoUpdateCheckboxText': '自動で更新を確認する',  'ChangelogContinue': 'OK',  'ChangelogSubtitle': 'バージョン {0} がインストールされました。',
    'ChangelogTitle': 'BetterTrumpet は最新です',  'ChangelogViewReleaseNotes': '更新内容を見る',  'CheckForUpdatesText': '更新を確認',  'CheckingForUpdatesText': '更新を確認中…',
    'ColorLabelFill': '塗り',  'ColorLabelGlow': '発光',  'ColorLabelPeakMeter': 'ピークメーター',  'ColorLabelPreview': 'プレビュー',
    'ColorLabelText': '文字',  'ColorLabelThumb': 'つまみ',  'ColorLabelTrackBg': 'トラック背景',  'ColorLabelWindowBg': 'ウィンドウ背景',
    'CommunitySettingsPageText': 'コミュニティ設定',  'ContextMenuHiddenAppsTitleFormat': '非表示のアプリ項目 ({0})',  'ContextMenuHiddenDevicesTitleFormat': '非表示のデバイス ({0})',  'ContextMenuRestoreAllHiddenApps': '非表示のアプリ項目をすべて復元',
    'ContextMenuRestoreAllHiddenDevices': '非表示のデバイスをすべて表示',  'ContextMenuRestoreHiddenAppsForDeviceFormat': '{0} ({1})',  'CrashDialogDiagnosticPath': '  診断レポートを作成し、そのパスをクリップボードにコピーしました: {0}',  'CrashDialogFatalBody': 'BetterTrumpet で重大なエラーが発生したため終了します。レポートはログに保存されました。詳細: {0}{1}',
    'CrashDialogNonFatalBody': 'BetterTrumpet で問題が発生しました。アプリは続行を試みます。詳細: {0}{1}',  'CrashDialogTitle': 'BetterTrumpet',  'CrashDialogUnknownError': '不明なエラー',  'CustomizationCategoryDescription': 'テーマ、配色、メディアポップアップ、パフォーマンス',
    'CustomizationCategoryTitle': '外観',  'CustomizationSettingsPageText': 'カスタマイズ',  'DefaultDeviceChangedNotificationTitle': '再生デバイス',  'DiagnosticsExportConfirmMessage': '診断レポートには、アプリ名、デバイス名、プロセス ID、Windows 音声エンドポイント ID、設定状態、最近の BetterTrumpet ログが含まれる場合があります。ユーザーフォルダーのパスは環境変数に置き換えられますが、共有前にファイルを確認してください。今すぐレポートを作成しますか？',
    'DiagnosticsExportConfirmTitle': '診断レポートをエクスポート',  'DiagnosticsExportFailedMessage': 'BetterTrumpet は診断レポートを作成できませんでした。詳細: {0}',  'DiagnosticsExportFailedTitle': '診断のエクスポートに失敗しました',  'DiagnosticsExportReviewMessage': '診断ファイルがエクスプローラーで開かれています。確認・編集してから OK をクリックすると zip にまとめられます。キャンセルをクリックすると zip にせず編集を続けられます。',
    'DiagnosticsExportReviewTitle': '診断ファイルを確認',  'DiagnosticsExportStagingKeptMessage': '確認できるよう診断ファイルは zip にまとめられずに残されています: {0} フォルダーのパスはクリップボードにコピーされました。',  'DiagnosticsExportSuccessMessage': 'サポート用バンドルを作成し、そのパスをクリップボードにコピーしました: {0} 共有前に zip の内容を確認してください。アプリ名、デバイス名、プロセス ID、音声構成の情報が含まれる場合があります。',  'DiagnosticsExportSuccessTitle': '診断レポートの準備ができました',
    'FocusLostAppButtonText': 'フォーカス喪失時の動作',  'FocusLostAppMenuDisableText': 'フォーカス喪失時の対象から除外',  'FocusLostAppMenuText': 'フォーカス喪失時の対象に含める',  'FolderVolumeRulesAddButtonText': 'フォルダーを追加',
    'FolderVolumeRulesBrowseButtonText': 'フォルダーを選択',  'FolderVolumeRulesBrowseDialogTitle': 'フォルダーを選択',  'FolderVolumeRulesEmptyText': 'カスタムフォルダーはまだありません。',  'FolderVolumeRulesFolderText': 'フォルダー',
    'FolderVolumeRulesHeaderDesc': 'フォルダーから起動されたアプリの開始音量。',  'FolderVolumeRulesHeaderText': 'フォルダーの既定値',  'FolderVolumeRulesRemoveButtonText': 'フォルダールールを削除',  'FolderVolumeRulesVolumeText': '起動時の音量',
    'ForkAttributionText': 'File-New-Project による EarTrumpet のフォーク',  'GeneralSettingsPageSubtitle': '起動、トレイアイコン、ツールチップ、非表示アプリ。',  'GeneralSettingsPageText': '一般',  'HardMuteAppButtonText': 'このアプリを完全にミュートする',
    'HardMuteAppMenuDisableText': 'ミュートの維持を解除',  'HardMuteAppMenuText': 'ミュートを維持する（再起動後も継続）',  'HiddenAppsOnDeviceTooltip': 'このデバイス上の非表示アプリ項目数',  'HideAppEntryButtonText': 'このアプリ項目を非表示にする',
    'HideDeviceButtonText': 'このデバイスを非表示にする',  'MediaPopupMuteTooltip': 'ミュート / ミュート解除',  'MediaPopupNoMedia': '再生中のメディアがありません',  'MediaPopupRepeatTooltip': 'リピート',
    'MediaPopupSettingsPageSubtitle': 'トレイアイコンにホバーしたときのメディア操作の表示を設定。',  'MediaPopupSettingsPageText': 'メディアポップアップ',  'MediaPopupShuffleTooltip': 'シャッフル',  'MonkeyTickSoundUnlockedDescription': '隠された音量効果音を見つけました。音量が上がるにつれてサルが変化します。',
    'MonkeyTickSoundUnlockedTitle': 'モンキーモード解放！',  'MouseSettingsPageText': 'マウス設定',  'NoUpdatesAvailableText': '最新の状態です！',  'OnboardingAllReady': '準備完了',
    'OnboardingAllReadyDesc': 'タスクバーのアイコンをクリックして音声をミックスしましょう。',  'OnboardingAppearance': '外観',  'OnboardingAppearanceChosen': '外観を選択済み',  'OnboardingAudioOutput': '音声出力',
    'OnboardingAutoUpdates': '自動更新',  'OnboardingBack': '戻る',  'OnboardingContinue': '続行',  'OnboardingCustomTheme': 'カスタム',
    'OnboardingCustomThemeDesc': 'BetterTrumpet のパレットで、より鮮明なスライダーとメーターにします。',  'OnboardingCustomThemeNote': 'BetterTrumpet の色を使用',  'OnboardingDeviceConfigured': '音声デバイスを設定済み',  'OnboardingDone': '完了！',
    'OnboardingIntroDesc': 'BetterTrumpet はタスクバーに常駐し、アプリ・デバイス・テーマ・復元設定をすばやく操作できます。',  'OnboardingIntroMixerDesc': 'アプリごとの音量と出力先をワンクリックで操作できます。',  'OnboardingIntroMixerTitle': '設定を開かずにアプリをミックス',  'OnboardingIntroTitle': 'ミキサーを一度だけ設定します。',
    'OnboardingIntroTrayDesc': '最後のステップで、BetterTrumpet をシステムアイコンの横にピン留めする方法を案内します。',  'OnboardingIntroTrayTitle': 'トレイアイコンを使いやすく',  'OnboardingLaunchAtStartup': '起動時に実行',  'OnboardingLaunchAtStartupDesc': 'Windows と一緒に起動します',
    'OnboardingNoDevices': '音声デバイスが検出されませんでした。',  'OnboardingPinDesc': '非表示メニューから BetterTrumpet アイコンをタスクバーへドラッグすると、ワンクリックで起動できます。',  'OnboardingPinTitle': 'BetterTrumpet をピン留め',  'OnboardingPrivacy': 'プライバシー',
    'OnboardingPrivacyConfigured': 'プライバシーを設定済み',  'OnboardingRecommendedBadge': '推奨',  'OnboardingSetupReadyDesc': 'セットアップの選択内容が適用されました。',  'OnboardingSetupSummaryDesc': 'デバイスを選び、アプリの見た目を決め、プライバシーと起動の設定を確定します。',
    'OnboardingSetupSummaryTitle': 'このセットアップで行うこと',  'OnboardingSkip': 'スキップ',  'OnboardingStepFormat': 'ステップ {0} / {1}',  'OnboardingSubtitleAppearance': 'スタイルを選択します。',
    'OnboardingSubtitleAudio': '音声の出力先を選択します。',  'OnboardingSubtitlePrivacy': 'BetterTrumpet が起動ごとに匿名の利用データを 1 回送信するかどうかを選びます。',  'OnboardingSubtitleWelcome': '音を完全にコントロールしましょう。',  'OnboardingSystemTheme': 'システム',
    'OnboardingSystemThemeDesc': 'Windows に合わせ、控えめな見た目にします。',  'OnboardingTelemetryConfirmDesc': 'この送信はバージョンごとの利用者数を把握するためだけに使われます。設定 > プライバシーから再度オンにできます。',  'OnboardingTelemetryConfirmTitle': '利用データの送信をオフにしますか？',  'OnboardingTelemetryDisableAnyway': '無効にする',
    'OnboardingTelemetryKeepEnabled': '有効のままにする',  'OnboardingTelemetryValueDesc': '起動ごとにランダムなインストール ID、アプリバージョン、Windows バージョンを送信します。クラッシュデータや個人情報は送信しません。',  'OnboardingTelemetryValueTitle': 'アクティブなインストール数の集計に協力',  'OnboardingTrayAccessDesc': 'トレイアイコンからアプリとデバイスの操作をワンクリックで行えます。',
    'OnboardingUpdateAll': 'すべて',  'OnboardingUpdateMinor': 'マイナー',  'OnboardingUpdateNone': 'なし',  'OnboardingUpdateRecommended': '推奨',
    'OnboardingWelcomeTo': 'ようこそ',  'OnboardingWindowTitle': 'BetterTrumpet セットアップ',  'OpenAppsVolume_Windows10_Text': 'アプリの音量とデバイスの設定',  'OpenAppsVolume_Windows11_Text': '音量ミキサー',
    'PeakMeterStyleBars': 'バー',  'PeakMeterStyleBlocks': 'ブロック',  'PeakMeterStyleClassic': 'クラシック',  'PeakMeterStyleDotted': 'ドット',
    'PeakMeterStyleWave': 'ウェーブ',  'PerformanceSettingsPageSubtitle': '更新頻度、アニメーション、バッテリー使用量の調整。',  'PerformanceSettingsPageText': 'パフォーマンス',  'PresetCategoryAccessibility': 'アクセシビリティ',
    'PresetCategoryAll': 'すべて',  'PresetCategoryAtmosphere': '雰囲気',  'PresetCategoryBrands': 'ブランド',  'PresetCategoryDeveloper': '開発者',
    'PresetCategoryMinimal': 'ミニマル',  'PresetCategoryNature': '自然',  'PresetCategoryRetro': 'レトロ',  'PrivacyCheckboxText': '匿名の利用データを送信する',
    'PrivacySettingsPageSubtitle': 'テレメトリ、設定のバックアップ、診断。',  'PrivacySettingsPageText': 'プライバシーとデータ',  'QuickTrumpetAppliedMessage': '{0} を適用しました。アプリ {1} 件、デバイス {2} 台。',  'QuickTrumpetAppliedTitle': 'QuickTrumpet を適用しました',
    'QuickTrumpetRolePlayback': '出力',  'QuickTrumpetRolePlaybackComms': '通話出力',  'QuickTrumpetRoleRecording': 'マイク',  'QuickTrumpetRoleRecordingComms': '通話マイク',
    'QuickTrumpetSettingsPageSubtitle': '既定デバイスと音量をまとめて切り替えます。設定画面、ショートカット、Raycast、bt CLI から利用できます。',  'QuickTrumpetSettingsPageText': 'QuickTrumpet',  'QuickTrumpetSummaryAppOne': '1 件のアプリ',  'QuickTrumpetSummaryAppsFormat': '{0} 件のアプリ',
    'QuickTrumpetSummaryDeviceOne': '1 台のデバイス',  'QuickTrumpetSummaryDevicesFormat': '{0} 台のデバイス',  'QuickTrumpetSummaryEmpty': '空のプリセット',  'QuickTrumpetSummaryMissingFormat': '未接続: {0}',
    'QuickTrumpetSummaryNothing': '変更する項目がありません',  'QuickTrumpetSummaryPlaybackCommsFormat': '通話出力 → {0}',  'QuickTrumpetSummaryPlaybackFormat': '出力 → {0}',  'QuickTrumpetSummaryRecordingCommsFormat': '通話マイク → {0}',
    'QuickTrumpetSummaryRecordingFormat': 'マイク → {0}',  'QuickTrumpetToastTitleFormat': '「{0}」を適用しました',  'RestoreHiddenAppsForDevice': 'このデバイスで非表示にしたアプリ項目を復元',  'RestoreHiddenAppsForDeviceAll': 'このデバイスのすべてを復元',
    'RestoreHiddenDevices': '非表示のデバイスを表示',  'RestoreHiddenDevicesAll': '非表示のデバイスをすべて表示',  'SetAsDefaultDeviceText': '既定のデバイスに設定',  'SettingsAboutSubtitle': 'バージョン情報、テレメトリ、診断。',
    'SettingsAbsoluteVolume': '絶対音量',  'SettingsAbsoluteVolumeDesc': '音量を直接上げ下げするホットキー',  'SettingsAccentGlowColor': 'アクセントの発光色',  'SettingsAnimationSpeed': 'アニメーション速度:',
    'SettingsAnimationSpeedLabel': 'アニメーション速度',  'SettingsAnimations': 'アニメーション',  'SettingsAnimationsDesc': '音量スライダーの切り替え',  'SettingsAppTooltips': 'アイコンのツールチップ',
    'SettingsAppTooltipsDesc': 'トレイやアプリのアイコンにホバーしたときのツールチップを表示/非表示にします。',  'SettingsAutoEcoMode': 'バッテリー駆動時に自動で有効にする',  'SettingsAutoEcoModeTip': 'バッテリー駆動時にエコモードを自動で有効にし、バッテリー持続時間を延ばします。',  'SettingsBlurMax': '最大',
    'SettingsBlurNone': 'なし',  'SettingsBlurRadius': 'ぼかし半径',  'SettingsCategoryAll': 'すべて',  'SettingsCheckUpdate': '確認',
    'SettingsClearSavedVolumes': '保存済みの音量を消去',  'SettingsColorPalette': 'カラーパレット',  'SettingsColorPaletteDesc': '任意の色見本をクリックして色を編集',  'SettingsCopyToClipboard': 'クリップボードにコピー',
    'SettingsCurrentRefreshRate': '現在の更新頻度: ',  'SettingsCustomColors': 'カスタムカラー',  'SettingsCustomColorsDesc': '音量スライダーの見た目をカスタマイズ',  'SettingsDefaultPrefix': '既定: ',
    'SettingsDeleteConfirm': '「{0}」を削除しますか？',  'SettingsDeleteTitle': 'テーマを削除',  'SettingsDeviceChangeNotify': 'デバイスの変更',  'SettingsDeviceChangeNotifyDesc': '既定の再生デバイスが切り替わったときに通知',
    'SettingsDynamicAlbumArt': '動的アルバムアートテーマ',  'SettingsDynamicAlbumArtDesc': '再生中楽曲のアルバムアートに合わせて配色が自動で変化します',  'SettingsDynamicAlbumArtInfo': '有効にすると、BetterTrumpet は数秒ごとにアルバムアートから色を抽出し、スライダーに調和するパレットを生成します。',  'SettingsEcoMode': 'エコモード',
    'SettingsEcoModeDesc': 'ミキサー表示中のみ影響します：ピークメーターは 20 FPS で動作し、一部の行アニメーションが省かれます。ミキサーを閉じている間はほぼ CPU を使わないため、主にバッテリー駆動時に役立ちます。',  'SettingsEcoModeEnable': '常にエコモードを使用（20 FPS）',  'SettingsEcoModeEnableTip': 'ミキサー表示中にピークメーターを 20 FPS で更新し、その間の CPU/GPU 使用量を抑えます。ミキサーを閉じている間は影響しません。',  'SettingsEcoModeOverridden': 'エコモード有効時は上書きされます',
    'SettingsEnableDynamicAlbumArt': '動的アルバムアート配色を有効にする',  'SettingsEnableMediaPopup': 'メディアポップアップを有効にする',  'SettingsExpandedByDefault': '既定で展開',  'SettingsExperimentalBadge': '実験的',
    'SettingsExportBttheme': '.bttheme をエクスポート',  'SettingsExportImport': 'エクスポートとインポート',  'SettingsExportImportDesc': 'すべての設定をバックアップまたは復元',  'SettingsExportSettings': '設定をエクスポート',
    'SettingsFocusLostAllApps': 'すべてのアプリケーション',  'SettingsFocusLostAttenuate': 'バックグラウンド音量（0% でミュート）',  'SettingsFocusLostAttenuateHint': '固定およびミュート維持ルールのアプリは対象外です。再度フォーカスすると元の音量に戻ります。',  'SettingsFocusLostFade': 'フェード時間',
    'SettingsFocusLostFadeHint': '0 ms では即時に切り替わります。元の音量へ戻す際も同じ時間が使われます。',  'SettingsFocusLostScope': '対象アプリケーション',  'SettingsFocusLostSelectedApps': 'アプリルールで選択したアプリケーションのみ',  'SettingsFocusLostSelectedHint': 'アプリルールの「フォーカス喪失」チェックボックス、またはフライアウト内のアプリメニューでアプリを選択します。',
    'SettingsFocusLostVolume': 'フォーカス喪失',  'SettingsFocusLostVolumeDesc': '別のウィンドウが前面にあるときにアプリをミュートまたは音量低下',  'SettingsFpsBalanced': 'バランス',  'SettingsFpsBatterySaver': 'バッテリー節約',
    'SettingsFpsSmoothest': '最も滑らか',  'SettingsFpsUltraSaver': '超省電力',  'SettingsHiddenAppsDesc': 'デバイスごとに重複したアプリ項目を非表示にし、いつでも復元できます。',  'SettingsHiddenAppsNone': '非表示のアプリ項目はありません',
    'SettingsHiddenAppsSummaryFormat': '非表示のアプリ項目: {0}',  'SettingsHiddenAppsTitle': '非表示のアプリ項目',  'SettingsHiddenAppsUnknown': '不明なアプリ項目',  'SettingsHoverDelay': 'ホバー遅延',
    'SettingsImportBttheme': '.bttheme をインポート',  'SettingsImportSettings': '設定をインポート',  'SettingsImportSuccess': '設定をインポートしました。一部の変更は BetterTrumpet の再起動後に反映されます。',  'SettingsImportTitle': 'インポート完了',
    'SettingsInstallUpdate': '更新をインストール',  'SettingsInteraction': '操作',  'SettingsInteractionDesc': 'ホバー遅延とトリガーの動作',  'SettingsLivePreview': 'ライブプレビュー',
    'SettingsLogVolumeDesc': '対数スケールは人間の聴覚に近く、低音量では細かく、高音量では粗く調整できます。',  'SettingsMediaPopup': 'メディアポップアップ',  'SettingsMediaPopupDesc': 'トレイアイコンにホバーしたときにメディア操作を表示',  'SettingsMoreOptions': 'その他のオプション',
    'SettingsMyThemes': 'マイテーマ',  'SettingsMyThemesDesc': '保存済みのカスタム配色',  'SettingsNoSavedThemes': '保存済みテーマはまだありません。現在の配色から作成できます。',  'SettingsNotifyFor': '通知対象:',
    'SettingsNotifyOnDeviceChange': '既定のデバイスが変わったときに通知する',  'SettingsOnlyWhenPlaying': 'メディア再生中のみ表示',  'SettingsPasteFromClipboard': 'クリップボードから貼り付け',  'SettingsPeakMeter': 'ピークメーター',
    'SettingsPeakMeterColor': 'ピークメーターの色:',  'SettingsPeakMeterDesc': '音声レベル表示の更新',  'SettingsPeakMeterStyle': 'ピークメーターのスタイル',  'SettingsPeakMeterStyleDesc': '音声レベルメーターの見た目を選択',
    'SettingsPresetCategories': 'カテゴリー',  'SettingsProfileApply': '適用',  'SettingsProfileDelete': '削除',  'SettingsProfileDeviceCount': '{0} 台のデバイス | {1}',
    'SettingsProfileDeviceCountFormat': '{0} 台のデバイス | {1}',  'SettingsProfileExport': 'エクスポート',  'SettingsProfileImport': 'インポート',  'SettingsProfileSave': '保存',
    'SettingsQuickTrumpetAllDevices': 'このプリセットにすべてのデバイスを含める',  'SettingsQuickTrumpetAppsOnly': 'アプリの音量とミュートのみ適用',  'SettingsQuickTrumpetAppsOnlyDesc': '一致するアプリの音量のみ変更し、デバイスの音量は維持します。',  'SettingsQuickTrumpetConfirmation': 'プリセット適用時に確認を表示',
    'SettingsQuickTrumpetNextHotkey': '次のプリセット',  'SettingsQuickTrumpetPreviousHotkey': '前のプリセット',  'SettingsQuickTrumpetShortcut': 'ショートカット',  'SettingsQuickTrumpetShortcutDesc': 'プリセットと一緒にここで管理するため、Raycast・CLI・キーボードの工作流をまとめて扱えます。',
    'SettingsRandomizeTooltip': '色をランダムに変更',  'SettingsRefreshRate': '更新頻度',  'SettingsRememberAppVolumes': 'アプリの音量を記憶する',  'SettingsRememberAppVolumesDesc': 'アプリ再起動時に音量を自動で復元',
    'SettingsRememberAppVolumesEnable': 'アプリごとに音量を記憶',  'SettingsRememberExpanded': '展開/折りたたみ状態を記憶',  'SettingsResetConfirm': 'すべての色を Windows の既定値に戻しますか？',  'SettingsResetTitle': 'テーマをリセット',
    'SettingsResetToDefault': '既定に戻す',  'SettingsRestoreHiddenApps': '非表示のアプリ項目を復元',  'SettingsRunAtStartup': 'Windows 起動時に実行',  'SettingsSaveCurrentVolumes': '現在の構成を保存',
    'SettingsSaveCurrentVolumesDesc': '現在のデバイスとそのアプリから QuickTrumpet プリセットを作成',  'SettingsSaveTheme': '保存',  'SettingsSavedProfiles': 'QuickTrumpet プリセット',  'SettingsSavedProfilesDesc': 'BetterTrumpet、ホットキー、Raycast、bt CLI から適用できます',
    'SettingsSavedVolumesCount': '保存済み音量:',  'SettingsScrollWheel': 'マウスホイール',  'SettingsScrollWheelDesc': 'マウスホイールで音量を操作',  'SettingsScrollWheelGlobalTip': '修飾キーを押しながら画面上のどこでもホイールで音量を調整できるようにします。',
    'SettingsScrollWheelTrayTip': 'トレイアイコン上でマウスホイールを回すと、システム音量を素早く調整できます。',  'SettingsShowAppTooltips': 'アイコンのツールチップを表示',  'SettingsShowOnlyWhenPlaying': '再生中のみ表示',  'SettingsShowWhenPaused': '一時停止中も操作を表示',
    'SettingsSliderColors': 'スライダーの色',  'SettingsSliderThumbColor': 'つまみの色:',  'SettingsSliderTrackBackgroundColor': 'トラックの背景色:',  'SettingsSliderTrackFillColor': 'トラックの塗り色:',
    'SettingsSmoothVolumeAnimation': '滑らかな音量アニメーション',  'SettingsSmoothVolumeAnimationTip': '有効にすると、音量トラックをクリックした際に瞬間的に飛ぶのではなく、目標音量まで滑らかに変化します。',  'SettingsSpeedFast': '速い',  'SettingsSpeedSlow': '遅い',
    'SettingsStartup': '起動',  'SettingsStartupDesc': 'Windows 起動時に BetterTrumpet を起動',  'SettingsSwitchDevice': '既定デバイスの切替',  'SettingsTabCustom': 'カスタム',
    'SettingsTabDynamic': '動的',  'SettingsTabPresets': 'プリセット',  'SettingsTelemetryDesc': '起動ごとに 1 回、ランダムなインストール ID、アプリバージョン、Windows バージョン、時刻を bettertrumpet.com へ送信します。それ以外は送信されません。',  'SettingsTelemetryDisabled': '無効',
    'SettingsTelemetryEnabled': '有効',  'SettingsTextColor': '文字色',  'SettingsThemeCopied': 'テーマをクリップボードにコピーしました',  'SettingsThemeNamePlaceholder': 'テーマ名…',
    'SettingsTickSound': 'クリック音',  'SettingsTickSoundClassic': 'クラシック',  'SettingsTickSoundCrystal': 'クリスタル',  'SettingsTickSoundDesc': '選択したときに 1 回再生されるため、音を確認できます。',
    'SettingsTickSoundLow': '低音',  'SettingsTickSoundMuffled': 'こもった音',  'SettingsTickSoundSharp': 'シャープ',  'SettingsTrayIcon': 'トレイアイコン',
    'SettingsTrayIconDesc': 'システムトレイアイコンの外観',  'SettingsTrayIconDeviceType': '出力デバイスの種類を表示',  'SettingsTrayIconDeviceTypeDesc': '既定の出力に応じてヘッドホンまたはモニターのアイコンを表示します（ヘッドセットはヘッドホンとして表示）。スピーカーは通常アイコンのままです。元のアイコンでは利用できません。',  'SettingsUpdateChannelAll': 'すべて',
    'SettingsUpdateChannelAllDesc': 'すべての更新',  'SettingsUpdateChannelAllDetail': 'パッチ・マイナー・メジャー（例: 3.0.0 → 3.0.1）',  'SettingsUpdateChannelAllSub': 'パッチ+',  'SettingsUpdateChannelMajor': 'メジャー',
    'SettingsUpdateChannelMajorOnlyDesc': 'メジャーのみ',  'SettingsUpdateChannelMajorOnlyDetail': 'メジャーのみ（例: 3 → 4）',  'SettingsUpdateChannelMajorSub': 'メジャー',  'SettingsUpdateChannelMinor': 'マイナー+',
    'SettingsUpdateChannelMinorMajorDesc': 'マイナーおよびメジャー',  'SettingsUpdateChannelMinorMajorDetail': 'マイナーとメジャーのみ（例: 3.0 → 3.1）',  'SettingsUpdateChannelMinorSub': 'マイナー+',  'SettingsUpdateChannelNone': 'なし',
    'SettingsUpdateChannelNoneDesc': '更新通知なし',  'SettingsUpdateChannelNoneDetail': '更新通知なし',  'SettingsUpdateChannelNoneSub': 'オフ',  'SettingsUpdateStatusAvailable': 'v{0} が利用可能',
    'SettingsUpdateStatusChecking': '確認中…',  'SettingsUpdateStatusDownloading': 'ダウンロード中…',  'SettingsUpdateStatusUpToDate': '最新です',  'SettingsUpdates': '更新',
    'SettingsUpdatesDesc': '新バージョンの通知',  'SettingsUseCustomSliderColors': 'カスタムスライダー色を使用する',  'SettingsUseFocusLostVolume': 'フォーカスを失ったアプリの音量を下げる',  'SettingsUseGlobalMouseWheelHook': 'フライアウト表示中にマウスホイールで音量を変更する',
    'SettingsUseLogarithmicVolume': '対数スケールの音量調整を使用する',  'SettingsUseMonkeyTickSound': 'クリック音の代わりにモンキー音を使用',  'SettingsUseMonkeyTickSoundTip': '音量調整でこの隠し音を有効のままにする',  'SettingsUseScrollWheelInTray': 'トレイアイコン上でマウスホイールによる音量変更を有効にする',
    'SettingsUseSmoothAnimation': '滑らかな音量アニメーションを使用する',  'SettingsVisualEffects': '視覚効果',  'SettingsVisualEffectsDesc': 'アルバムアートのぼかし強度',  'SettingsVolumeScale': '音量スケール',
    'SettingsVolumeScaleDesc': '音量ステップの割り当て方',  'SettingsVolumeTickSound': '音量クリック音',  'SettingsVolumeTickSoundTip': '音量調整時に控えめなクリック音を再生',  'SettingsWindowBgColor': 'ウィンドウの背景',
    'SettingsWindowColors': 'ウィンドウの色',  'SettingsWindowOpacity': 'ウィンドウ背景の不透明度',  'SettingsWindowOpacityDesc': '値を下げるとアクリルぼかしがより見えるようになります',  'ShortcutsPageSubtitle': 'グローバルホットキーを割り当てて音声をすばやく操作します。',
    'TrayOpenSettings': '設定を開く',  'TrayOpenSettingsNew': '設定を開く（ベータ）',  'TrayOpenVolumeMixer': '音量ミキサーを開く',  'TrayShowOnboarding': '初回セットアップを表示',
    'TrayStarProject': 'GitHub でスターを付ける',  'TrayWindowsAudioTools': 'Windows の音声ツール',  'UpdateAvailableText': '更新があります: {0}',  'UpdateContextMenu': '更新 (v{0})',
    'UpdateTextAvailable': '更新があります: v{0}',  'UpdateTextDownloading': '更新をダウンロード中…',  'UpdateTextInstalling': '更新をインストール中…',  'UpdateTextLastChecked': '最終確認: {0}',
    'UpdateTextNeverChecked': '未確認',  'UpdateTextUpToDate': '最新です',  'UpdatesSettingsPageSubtitle': '通知と新バージョンのインストール時期を選択。',  'UpdatesSettingsPageText': '更新',
    'VolumeMouseSettingsPageSubtitle': 'ホイール操作と音量スケール。',  'VolumeMouseSettingsPageText': '音量とマウス',  'VolumeRuleAppButtonText': 'このアプリの音量を記憶する',  'VolumeRuleLaunchButtonText': '起動時の音量を設定',
    'VolumeRuleLockButtonText': '現在の音量で固定する',  'VolumeRuleMenuLaunchText': '起動時に設定',  'VolumeRuleMenuLockText': '固定',  'VolumeRuleMenuNoneText': '音量ルールなし',
    'VolumeRulePercentFormatText': '{0}%',  'VolumeRuleUnlockButtonText': 'このアプリの音量固定を解除',  'VolumeRuleUseCurrentFormatText': '現在の音量 ({0}%)',  'WebSettingsAppHealth': 'アプリの正常性',
    'WebSettingsAppearanceDesc': '統合されたパレットを選び、下で微調整できます。',  'WebSettingsApplied': '適用しました',  'WebSettingsCancel': 'キャンセル',  'WebSettingsCategoryAudio': '音声',
    'WebSettingsCategoryEssentials': '基本',  'WebSettingsCategoryExperience': '使い心地',  'WebSettingsClassicButton': '従来の設定',  'WebSettingsClearShortcut': 'ショートカットを消去',
    'WebSettingsClose': '閉じる',  'WebSettingsCloseNavigation': 'ナビゲーションを閉じる',  'WebSettingsCollapseSidebar': 'サイドバーを折りたたむ',  'WebSettingsConfirmClearAll': 'すべてのルールを消去しますか？',
    'WebSettingsConfirmDelete': '削除しますか？',  'WebSettingsCustomColorsTweakHint': '選択したプリセットがここに反映されます。各チャンネルを調整して自分好みに仕上げてください。',  'WebSettingsCustomTheme': 'カスタム',  'WebSettingsDefaultDeviceBadge': '既定',
    'WebSettingsDeviceShortcutDesc': 'このデバイスに切り替え',  'WebSettingsDeviceShortcuts': 'デバイスのショートカット',  'WebSettingsDeviceShortcutsDesc': 'ショートカット 1 つで既定の再生デバイスを切り替えます。',  'WebSettingsDiagnostics': '診断',
    'WebSettingsDiagnosticsDesc': 'バグ報告に添付するサポート用バンドル（ログとアプリ状態）を作成します。自動送信はされません。',  'WebSettingsDisabledByEco': 'エコモードにより上書きされています',  'WebSettingsEcoActive': 'エコ',  'WebSettingsEffectiveRate': '実際の更新頻度',
    'WebSettingsEffectiveRateHint': '現在の実際の描画頻度です。',  'WebSettingsEmpty': 'まだ何も設定されていません。',  'WebSettingsExpandSidebar': 'サイドバーを展開',  'WebSettingsExportDiagnostics': '診断をエクスポート',
    'WebSettingsHealthGdi': 'グラフィックスオブジェクト (GDI)',  'WebSettingsHealthHint': 'リーク検出に使われる Windows のリソースカウンターです。グラフィックス (GDI) とウィンドウ (USER) オブジェクトは経時的に概ね一定であるべきです。ピークは起動後最大の値です。',  'WebSettingsHealthMemory': 'メモリ',  'WebSettingsHealthPeak': 'ピーク',
    'WebSettingsHealthThreads': 'スレッド',  'WebSettingsHealthUnavailable': '正常性データを取得できません',  'WebSettingsHealthUptime': '稼働時間',  'WebSettingsHealthUser': 'ウィンドウオブジェクト (USER)',
    'WebSettingsHexColor': '16 進カラー',  'WebSettingsHiddenDevices': '非表示のデバイス',  'WebSettingsHotkeyFlyoutDesc': 'どこからでも音量フライアウトを表示します。',  'WebSettingsHotkeyMixerDesc': '音量ミキサーを開きます。',
    'WebSettingsHotkeyNextPresetDesc': '次の QuickTrumpet プリセットを適用します（最後まで行くと先頭に戻ります）。',  'WebSettingsHotkeyPreviousPresetDesc': '前の QuickTrumpet プリセットを適用します（先頭まで行くと最後に戻ります）。',  'WebSettingsHotkeySettingsDesc': 'この設定ウィンドウを開きます。',  'WebSettingsHotkeySwitchDeviceDesc': '次の再生デバイスへ切り替えます。',
    'WebSettingsHotkeyVolumeDownDesc': 'すべての再生デバイスの音量を下げます。',  'WebSettingsHotkeyVolumeUpDesc': 'すべての再生デバイスの音量を上げます。',  'WebSettingsLanguage': '言語',  'WebSettingsLanguageDesc': '次回 BetterTrumpet 起動時に反映されます。',
    'WebSettingsLanguageSystem': 'Windows と同じ',  'WebSettingsLegacyNoticeDescription': '移行中は従来の画面から引き続き利用できます。',  'WebSettingsLegacyNoticeTitle': 'このページは近日公開予定',  'WebSettingsLoadErrorDescription': 'WebView2 が利用できない可能性があります。再試行するか、従来の設定をご利用ください。',
    'WebSettingsLoadErrorTitle': '新しい設定を読み込めませんでした',  'WebSettingsLoading': '設定を読み込み中',  'WebSettingsMediaPopupSection': '表示',  'WebSettingsMinimize': '最小化',
    'WebSettingsNavigation': '設定',  'WebSettingsNoResults': '一致する設定がありません。',  'WebSettingsOpenClassicPage': 'このページを開く',  'WebSettingsOpenFailed': '従来の設定を開けませんでした。もう一度お試しください。',
    'WebSettingsOpenNavigation': 'ナビゲーションを開く',  'WebSettingsPeakStyleBars': 'バー',  'WebSettingsPeakStyleBlocks': 'ブロック',  'WebSettingsPeakStyleClassic': 'クラシック',
    'WebSettingsPeakStyleDotted': 'ドット',  'WebSettingsPeakStyleWave': 'ウェーブ',  'WebSettingsPresetName': 'プリセット名',  'WebSettingsPressShortcut': 'キーを押してください ・ Esc でクリア',
    'WebSettingsPreview': 'プレビュー',  'WebSettingsPrivacyPageSubtitle': '匿名の利用データ送信と設定のバックアップ。',  'WebSettingsPrivacySection': '匿名の利用データ送信',  'WebSettingsPrivacySectionDesc': 'BetterTrumpet が送信する可能性のある情報。',
    'WebSettingsProfileSelected': '選択中',  'WebSettingsQtAddDevice': 'デバイスを追加',  'WebSettingsQtAppsOpenFormat': '現在 {0} 件のアプリが実行中',  'WebSettingsQtChoose': '選択',
    'WebSettingsQtCycleDesc': 'ショートカット 1 つでリスト順にプリセットを巡回します。',  'WebSettingsQtCycleTitle': 'プリセットを順番に切り替え',  'WebSettingsQtDevicesCheckedFormat': '{1} 台中 {0} 台を選択',  'WebSettingsQtDontChange': '変更しない',
    'WebSettingsQtIncludeApps': 'アプリ音量',  'WebSettingsQtIncludeAppsDesc': 'ミキサー内の各アプリの音量とミュート状態。',  'WebSettingsQtIncludeDefaults': '既定デバイス',  'WebSettingsQtIncludeDefaultsDesc': 'Windows が使用する出力とマイクを切り替えます（例: スピーカー＋デスクマイク、ヘッドセット＋ヘッドセットマイク）。',
    'WebSettingsQtIncludeDevices': 'デバイス音量',  'WebSettingsQtIncludeDevicesDesc': 'チェックした出力デバイスの音量とミュート状態。',  'WebSettingsQtLastApplied': '最後に適用した日時',  'WebSettingsQtMuteEntry': 'ミュート',
    'WebSettingsQtNewPreset': '新しいプリセット',  'WebSettingsQtNewPresetDesc': '下でチェックした内容を、現在の状態のまま保存します。',  'WebSettingsQtNoAppEntries': 'アプリ音量は保存されていません。',  'WebSettingsQtNoDevice': '利用可能なデバイスなし',
    'WebSettingsQtNoDeviceEntries': 'デバイス音量は保存されていません。',  'WebSettingsQtNotConnected': '未接続',  'WebSettingsQtNothingSelected': '保存する項目を 1 つ以上選択してください。',  'WebSettingsQtNotificationDuration': '通知の表示時間',
    'WebSettingsQtNotificationDurationDesc': '確認通知が画面に表示される長さです。',  'WebSettingsQtNotificationTitle': '確認通知',  'WebSettingsQtPresetsDesc': 'プリセットでは、既定の出力とマイクの切替、デバイス音量、アプリ音量をまとめて設定できます。設定画面・ショートカット・bt CLI から適用できます。',  'WebSettingsQtRemoveEntry': '削除',
    'WebSettingsQtRouteApps': 'アプリを元のデバイスへ戻す',  'WebSettingsQtRouteAppsDesc': '保存時点で再生していた出力先に各アプリを固定するため、既定デバイスの切替に追従しなくなります。',  'WebSettingsQtUpdateConfirm': '値を上書きしますか？',  'WebSettingsQtUpdateFromCurrent': '現在の構成で更新',
    'WebSettingsQtUpdateFromCurrentDesc': 'このプリセットが保持する項目について、現在の音量と既定デバイスを読み直します。',  'WebSettingsQtUpdated': '更新しました',  'WebSettingsQtWhatToSave': 'このプリセットに保存する項目',  'WebSettingsQuickTrumpetEmptyHint': '現在のミックスを最初のプリセットとして保存しましょう。',
    'WebSettingsRecordShortcut': 'ショートカットを記録',  'WebSettingsRename': '名前を変更',  'WebSettingsRequiresAutoCheck': '自動確認が必要です',  'WebSettingsRequiresModernIcon': 'デバイスの種類を表示するには元のアイコンをオフにしてください。',
    'WebSettingsRequiresSmoothAnimation': '滑らかな音量アニメーションが必要です',  'WebSettingsRestoreAllDevices': 'すべてのデバイスを復元',  'WebSettingsRestoreButton': '復元',  'WebSettingsRetryButton': '再試行',
    'WebSettingsSave': '保存',  'WebSettingsSaved': '保存しました',  'WebSettingsSearchPlaceholder': '設定を検索',  'WebSettingsSearchShortcut': '検索',
    'WebSettingsSeconds': '秒',  'WebSettingsSecondsShort': '秒',  'WebSettingsShortcutsGlobal': 'グローバルショートカット',  'WebSettingsShowDeviceSwitchNotification': 'デバイス切替時に通知を表示',
    'WebSettingsShowDeviceSwitchNotificationDesc': 'デバイスのショートカットで既定デバイスが切り替わったときにトーストを表示します。',  'WebSettingsThemeName': 'テーマ名',  'WebSettingsUpdatesSection': '更新の確認',
}

JA_FIX = {'SettingsFlyoutPositionTaskbarEdge': 'タスクバー付近', 'SettingsFlyoutPositionTrayIcon': 'トレイアイコン付近（既定）'}
EN_FIX = {'SettingsFlyoutPositionTaskbarEdge': 'Near taskbar', 'SettingsFlyoutPositionTrayIcon': 'Near tray icon (default)'}


def replace_value(text, key, new_val):
    pat = re.compile(r'(<data name="' + re.escape(key) + r'"[^>]*>\s*<value>)(.*?)(</value>)', re.S)
    out, n = pat.subn(lambda m: m.group(1) + escape(new_val) + m.group(3), text, count=1)
    assert n == 1, key
    return out


def localize_resx():
    en_p = Path('EarTrumpet/Properties/Resources.resx')
    ja_p = Path('EarTrumpet/Properties/Resources.ja-JP.resx')
    en_text = en_p.read_text(encoding='utf-8-sig')
    ja_text = ja_p.read_text(encoding='utf-8-sig')
    for k, v in EN_FIX.items():
        en_text = replace_value(en_text, k, v)
    for k, v in JA_FIX.items():
        ja_text = replace_value(ja_text, k, v)
    en_keys = [d.get('name') for d in ET.fromstring(en_text.lstrip('\ufeff')).findall('data')]
    ja_keys = set(d.get('name') for d in ET.fromstring(ja_text.lstrip('\ufeff')).findall('data'))
    missing = [k for k in en_keys if k not in ja_keys]
    unknown = [k for k in missing if k not in TRANS]
    assert not unknown, f'Missing translations: {unknown}'
    blocks = [f'  <data name="{k}" xml:space="preserve">\n    <value>{escape(TRANS[k])}</value>\n  </data>' for k in missing]
    body = ja_text.rstrip()
    assert body.endswith('</root>')
    ja_text = body[:-len('</root>')].rstrip('\n') + '\n' + '\n'.join(blocks) + '\n</root>'
    check = {d.get('name') for d in ET.fromstring(ja_text.lstrip('\ufeff')).findall('data')}
    assert check == set(en_keys), 'resx key mismatch'
    en_p.write_text(en_text, encoding='utf-8-sig')
    ja_p.write_text(ja_text, encoding='utf-8-sig')
    print(f'Resources.ja-JP.resx: added {len(missing)} keys (total {len(check)})')


def localize_web_host():
    p = Path('EarTrumpet/UI/Views/WebSettingsWindow.xaml.cs')
    s = p.read_text(encoding='utf-8-sig')
    if '["flyoutPosition0"]' not in s:
        marker = '                ["useGlobalMouseWheelHook"] = R("SettingsUseGlobalMouseWheelHook"), ["useGlobalMouseWheelHookDescription"] = R("SettingsScrollWheelGlobalTip"),'
        assert marker in s, 'host label marker not found'
        addition = """
                ["flyoutPosition"] = R("SettingsFlyoutPosition"),
                ["flyoutPositionDescription"] = R("SettingsFlyoutPositionDesc"),
                ["flyoutPosition0"] = R("SettingsFlyoutPositionTaskbarEdge"),
                ["flyoutPosition1"] = R("SettingsFlyoutPositionTrayIcon"),
                ["flyoutPosition2"] = R("SettingsFlyoutPositionTopLeft"),
                ["flyoutPosition3"] = R("SettingsFlyoutPositionTopRight"),
                ["flyoutPosition4"] = R("SettingsFlyoutPositionBottomLeft"),
                ["flyoutPosition5"] = R("SettingsFlyoutPositionBottomRight"),"""
        s = s.replace(marker, marker + addition, 1)
    dup = """                case "flyoutPosition":
                    App.Settings.FlyoutPosition = (AppSettings.FlyoutPositionMode)Math.Max(0, Math.Min(5, valueElement.GetInt32()));
                    break;
                case "flyoutPosition":
                    App.Settings.FlyoutPosition = (AppSettings.FlyoutPositionMode)Math.Max(0, Math.Min(5, valueElement.GetInt32()));
                    break;
"""
    single = """                case "flyoutPosition":
                    App.Settings.FlyoutPosition = (AppSettings.FlyoutPositionMode)Math.Max(0, Math.Min(5, valueElement.GetInt32()));
                    break;
"""
    s = s.replace(dup, single, 1)
    p.write_text(s, encoding='utf-8-sig')
    print('WebSettingsWindow.xaml.cs: flyout labels localized')


def align_web_fallback():
    p = Path('EarTrumpet/SettingsWeb/src/SettingsPages.tsx')
    s = p.read_text(encoding='utf-8-sig')
    s2 = s.replace('"Near taskbar (default)","Near tray icon"', '"Near taskbar","Near tray icon (default)"')
    if s2 != s:
        p.write_text(s2, encoding='utf-8-sig')
        print('SettingsPages.tsx: default label aligned')


if __name__ == '__main__':
    localize_resx()
    localize_web_host()
    align_web_fallback()
    print('DONE')
