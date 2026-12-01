# ふたりの家計簿 1.0.0 提出チェックリスト

App Store 提出（課金テスト可能な状態を含む）までに残っている項目です。`[本人対応]` は本人のアカウント操作・判断・実機確認が必要な項目です。見込み時期は、本人の着手日や Apple 側の審査日数が決まっていないため、根拠を添えて「未確定」としています。

## 残タスク一覧

| 状態 | 区分 | 内容 | 見込み時期・根拠 |
| --- | --- | --- | --- |
| [ ] | 作業者 | **UI批評の残り修正（優先度3〜7）と `ci-shots` 確認**　[real-r1-detail.md](critique/real-r1-detail.md) の優先度3〜7（レシート撮影入口・保存ボタン位置・ホーム合計・補助文字コントラスト・詳細行文言）を直し、GitHub Actions で撮影を通す。精算シートの `settlement-split` 欠落は `List` の画面外遅延読み込みに対してテストがスクロールしていなかったためで、表示順に各行をスクロールして検証するよう修正済み。 | 未確定（優先度2と `settlement-split` スクロール検証は実装済み。GitHub 反映後の `ci-shots` 実行と残り5項目の着手順による） |
| [ ] | `[本人対応]` | **契約・税務・口座登録**　Apple Developer Program に加入し、App Store Connect で有料アプリ契約・税務・口座情報を登録する。[Apple Developer](https://developer.apple.com/account/) · [契約・税務・口座](https://appstoreconnect.apple.com/business) | 未確定（本人の申込・本人確認・Apple 承認待ち日数が未確定） |
| [ ] | `[本人対応]` | **署名・App ID・CloudKit 設定**　本体とウィジェットの App ID、App Group、CloudKit コンテナを登録し、`project.yml` の本番識別子・署名チームを設定する。[識別子](https://developer.apple.com/account/resources/identifiers/list) | 未確定（Developer Program 加入完了後のため未確定） |
| [ ] | `[本人対応]` | **CloudKit スキーマの本番デプロイ**　開発用署名ビルドでスキーマを初期化したあと、[CloudKit Console](https://icloud.developer.apple.com/dashboard/) で本番環境へ「Deploy Schema Changes」を実行する。 | 未確定（署名・テスト用 iCloud 環境の準備後のため未確定） |
| [ ] | `[本人対応]` | **App Store Connect 登録・Pro 2商品作成**　アプリを日本語で新規登録し、下表の2商品（年額のみ14日間無料体験・両商品ファミリー共有有効）と掲載情報・プライバシー回答を登録する。[App Store Connect](https://appstoreconnect.apple.com/apps) | 未確定（有料アプリ契約と App ID 登録の完了後のため未確定） |
| [ ] | `[本人対応]` | **公開 URL・サポート連絡先の確定**　公開リポジトリの GitHub Pages（`/docs`）を有効化し、サポート URL・連絡先を確定して `LEDGER_LEGAL_BASE_URL` に反映する。[Pages の設定手順](https://docs.github.com/ja/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) | 未確定（サポート窓口・連絡先の決定が本人判断のため未確定） |
| [ ] | `[本人対応]` | **アイコン選定・ストア用画像**　[アイコン候補](icon/candidates.md) からアイコンを選んで `AppIcon` に組み込み、App Store 掲載用および課金審査用スクリーンショットを用意する。 | 未確定（アイコン選定と UI 批評の画面確定後のため未確定） |
| [ ] | `[本人対応]` | **TestFlight 実機・Sandbox 課金確認**　署名済み TestFlight ビルドを実機に入れ、別々の Apple Account で招待・相互同期・2商品の Sandbox 購入/復元・ウィジェット表示を確認する。[TestFlight](https://developer.apple.com/testflight/) | 未確定（上記の本番識別子・商品登録・Pages 公開の完了後のため未確定） |
| [ ] | `[本人対応]` | **アーカイブ検証と審査提出**　Xcode Organizer でアーカイブ検証とプライバシーレポート確認を行い、初回ビルドと Pro 2商品をまとめて審査へ提出する。[App Store Connect](https://appstoreconnect.apple.com/apps) | 未確定（TestFlight 確認完了後のため未確定。提出後の Apple 審査日数は案件次第） |

## 登録する課金商品（確定値）

| 商品 | 商品 ID | 日本の価格 |
| --- | --- | --- |
| 月額・自動更新 | `local.futarikakeibo.pro.monthly` | 480円 |
| 年額・自動更新 | `local.futarikakeibo.pro.yearly` | 3,600円 |

2026年11月27日確定。1契約で共有家計簿のふたりとも Pro を利用できます。年額は月額12か月分の5,760円に比べて約37%お得です。ローカルの価格は `FutariKakeibo.storekit` で設定します。

[登録値・公開 URL・提出前の確認手順](release-checklist-detail.md)
