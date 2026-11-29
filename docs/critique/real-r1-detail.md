# 実画面 vs シェアルー・OsidOri 詳細（第1回）

要約: [real-r1.md](real-r1.md)

## 1. 撮影結果（実行の確認）

- 撮影一覧: <https://raw.githubusercontent.com/YutoNishimura-v2/futari-kakeibo/ci-shots/index.md>（先頭行: **成功 `ad0c625ad11c643eaa34a934e3de4d6841b1b8a9`**）
- 実行: <https://github.com/YutoNishimura-v2/futari-kakeibo/actions/runs/46227859666>（結果: 成功。失敗ではないので原因修正は不要）
- 対象: SHA `ad0c625` は公開リポジトリ上の「fix: home settlement card and list join cleanly and show three recent…」で、作業ツリーの HEAD `3b92bf5`（同じ件名、親 `e3aa3ab`）に当たる。つまり**最新の変更を含む撮影**。
- 先に開いた1つ前の撮影（`e3aa3ab`、実行 46129518281）は、ホームに直近1件・段差ありの旧画面だった。今回の批評には使っていない。
- ホームの「最近の支出」見出しと3行、予算の別カードを撮影で確認した（ライト・ダーク）。

### 新しい版の PNG（12枚、すべて開いて確認。1206x2622）

ベース URL: `https://raw.githubusercontent.com/YutoNishimura-v2/futari-kakeibo/ci-shots/`

| PNG | 画面 | 前回の撮影から |
| --- | --- | --- |
| `home-light.png` / `home-dark.png` | ホーム | **変化あり**（3件・別カード） |
| `entry-light.png` / `entry-dark.png` | 支出入力 | ほぼ同じ |
| `monthly-detail-light.png` / `monthly-detail-dark.png` | 月の明細 | ほぼ同じ |
| `settlement-light.png` / `settlement-dark.png` | 月の精算 | 同じ |
| `budgets-light.png` / `budgets-dark.png` | 費目別予算 | 同じ |
| `paywall-light.png` / `paywall-dark.png` | 購入画面 | ほぼ同じ |

## 2. 比較に使った競合のストア掲載画像（日本のApp Store、取得して開いた）

出典は Apple の公開検索 API（`https://itunes.apple.com/lookup?id=…&country=jp`）の `screenshotUrls`。画像 URL の先頭は `https://is1-ssl.mzstatic.com/image/thumb/`。取得は `tools/critique/build-compare.py`（1290px 幅）。**他社の画像のため公開リポジトリには入れない**（`.gitignore` 済み）。

**シェアルー** <https://apps.apple.com/jp/app/id1475406336>（★4.5・15,246件・無料＋アプリ内購入。画像7枚すべて開いた。横長）

| 画像 | 内容 | 画像 URL（先頭を省略） |
| --- | --- | --- |
| share-1 | 「共有家計簿 120万人」＋支出の円グラフ（中央に合計） | `PurpleSource211/v4/57/ac/74/57ac7487-6efa-83a3-c7a7-118e4453ffa5/ScreenShot_iPhone6.7_v18_resize.001.png` |
| share-2 | 予算タブ（超過を赤字で強調） | `PurpleSource221/v4/1f/e9/f4/1fe9f4b2-617c-13d2-ff67-05cc7fe7892b/ScreenShot_iPhone6.7_v18_resize.002.png` |
| share-3 | ワリカン計算（均等／比率／金額） | `PurpleSource221/v4/c8/39/d2/c839d204-4829-a5cf-fae4-3e4d9f91f015/ScreenShot_iPhone6.7_v18_resize.003.png` |
| share-4 | レシートAI入力「使い放題」 | `PurpleSource211/v4/80/26/36/802636b1-aea9-4843-20f2-b64384523e60/ScreenShot_iPhone6.7_v18_resize.004.png` |
| share-5 | 買い物リスト共有 | `PurpleSource221/v4/c2/c6/0e/c2c60e82-21b8-5361-1e7b-9b5a34675a50/ScreenShot_iPhone6.7_v18_resize.005.png` |
| share-6 | ToDo共有 | `PurpleSource211/v4/a9/6a/ff/a96aff94-35f2-8502-c6a2-32509264b160/ScreenShot_iPhone6.7_v18_resize.006.png` |
| share-7 | 壁紙チェンジ | `PurpleSource211/v4/a6/c9/46/a6c94670-d2df-2126-939a-b10bf57a918b/ScreenShot_iPhone6.7_v18_resize.007.png` |

**OsidOri** <https://apps.apple.com/jp/app/id1473751623>（★4.39・11,202件・無料。画像10枚すべて開いた。縦長）

| 画像 | 内容 | 画像 URL（先頭を省略） |
| --- | --- | --- |
| osid-1 | 「夫婦・同棲カップルの共有家計簿 No.1」 | `PurpleSource211/v4/a4/9a/4c/a49a4c6e-1311-384d-28e3-a450758cd56a/screenshot_01.png` |
| osid-2 | 「90万人突破」＋家族ホーム／個人ホーム | `PurpleSource221/v4/38/51/4d/38514d1e-5404-5765-d550-c111f4a8c49d/screenshot_02.png` |
| osid-3 | 手入力画面（電卓キー・OK）と口座登録 | `PurpleSource221/v4/e0/22/40/e0224039-7265-690a-84cd-9a4b4b255f9a/screenshot_03.png` |
| osid-4 | 精算額 ¥2,000＋わたし／パートナー表＋60:40 | `PurpleSource211/v4/f5/65/80/f56580c9-eff3-979c-10b8-865345846fdf/screenshot_04.png` |
| osid-5 | レシートAI（明細の自動取込） | `PurpleSource221/v4/d7/10/2b/d7102bab-a8b7-049c-fc9a-54644404f0a9/screenshot_10.png` |
| osid-7 | 「多様な機能 40以上」＋資産総額 | `PurpleSource211/v4/7d/e0/e3/7de0e343-7ed7-cc2f-5a79-21acb1cf6890/screenshot_05.png` |
| osid-8 | ライフプラン（将来計画） | `PurpleSource221/v4/2d/6c/26/2d6c2624-5465-2f04-e862-50329cff6da0/screenshot_08.png` |
| osid-6 | ポイントが貯まる | `PurpleSource211/v4/ec/21/45/ec2145c5-ac85-aee6-6260-10a0fde18199/screenshot_10__U00281_U0029.png` |
| osid-9 | 月末レポート（ふたりで評価） | `PurpleSource221/v4/57/75/65/577565f2-dfce-577b-7cfb-b8afe380969a/screenshot_07.png` |
| osid-10 | セキュリティ | `PurpleSource211/v4/7a/f5/11/7af51149-a33c-1bd9-3472-a03486718441/screenshot_06.png` |

**両社とも購入（課金）画面の掲載はない**（全17枚を確認）。購入画面の比較は、有料機能・訴求の見せ方（share-4、osid-7）との比較になる。

## 3. 並べた画像（`docs/critique/compare/`、左＝こちら、右＝競合）

再生成: `python tools/critique/build-compare.py <作業フォルダ> docs/critique/compare`（足りない入力は自分で取得する。撮影は最新の実行のものになる）。高さ900pxに揃え、見出しにアプリ名と出典 URL を入れる。シェアルーの横長画像は、画面部分を切り出した。7枚すべて開いて、文字の欠け・重なりがないことを確認した。

`home-vs-shareroo.png` / `home-vs-osidori.png` / `entry-vs-shareroo.png` / `entry-vs-osidori.png` / `settlement-vs-osidori.png` / `paywall-vs-shareroo.png` / `paywall-vs-osidori.png`

## 4. 7軸の採点（各10点、競合と並べた相対評価。合計 47 / 70）

| 軸 | 点 | 根拠（PNG） |
| --- | ---: | --- |
| 初回画面の情報 | 7 | `home-light.png`: 精算額の大きな一文、「支出を記録」、直近3件、予算の残りが最初の画面に収まる。カードの段差は消えた。弱い点: 今月の支出合計と円グラフは画面の外（`share-1` は円の中央に合計、`osid-2` は収入・支出・収支の3数字が最初に見える）。 |
| 入力の速さ | 8 | `entry-light.png`: 開くとすぐ金額欄にカーソルと数字キー。必須は金額だけで最短2操作。弱い点: 「保存」が右上で親指から遠い。キーが標準で00・OKがない（`osid-3`）。レシート撮影の入口がない（`share-4`・`osid-5`）。 |
| 精算の分かりやすさ | 5 | ホームと月の明細の一文は明快。だが `settlement-light.png` は一文と「精算済みにする」だけで、画面の下の約6割が空白。`osid-4` は支払済み・分担額・精算額・割合を1画面で見せる。 |
| 文言 | 7 | 「あおいから3,110円受け取る」「この操作で送金は行われません。」は誤解がない。入力の「日付・返金・メモ・分け方 折半」は1行に4語で、何が開くか分かりにくい。 |
| 課金画面 | 6 | `paywall-light.png`/`paywall-dark.png`: 「1契約でふたりともPro」「年額14日間無料・実質月300円（1人あたり150円）」は競合にない強み。だが1枚目に購入ボタンが写らない。月額の行が薄く、選べないように見える（ダークでは特に暗い）。機能が文字の列だけ（`share-4`・`osid-7` は画面で見せる）。 |
| 見た目の仕上げ | 7 | ホームは余白・角丸・段落ちが揃った（`home-light.png`/`home-dark.png`）。`budgets-light.png` は超過を文字と色の両方で示す。弱い点: 単色で個性が薄い。競合は色・写真・壁紙で家族らしさを出す（`share-7`・`osid-2`）。 |
| 読みやすさ・操作しやすさ | 7 | 色だけに頼らない（「超過 600円」の文字付き）。主要な文字は大きい。弱い点: 薄い灰色の補助文字（「予算 22,000円」「使用59%」「6月17日 ・ はるが支払い」）が小さく、コントラストが低く見える（数値は未測定）。最大の文字サイズと読み上げは今回の撮影では未確認。 |

## 5. 直せる項目（優先順・合格条件）

| 順 | 項目 | 合格条件（次の撮影で確認） |
| ---: | --- | --- |
| 1 | **精算画面に二人の内訳を出す**: 支払済み・負担額・差引を二人分、分け方（折半・割合）を表示。 | `settlement-light.png`/`-dark.png` に「はる」「あおい」それぞれの支払済みと負担額が出る。二人の支払済みの差の半分が精算額に一致する（デモでは3,110円）。空白が画面の半分未満。 |
| 2 | **課金画面の購入ボタンを最初の画面に出し、月額の行を選べる見た目にする。** | `paywall-light.png`/`-dark.png` の1枚目に購入ボタン（例「14日間無料で始める」）が写る。月額・年額の行の文字コントラストが同じで4.5:1以上。 |
| 3 | **入力画面に「レシートを撮る」入口を足す**（Proの機能として課金画面にも載せる）。今は支出の詳細にレシート写真の欄があるだけ（ソース `ExpenseDetail.swift`）。 | `entry-light.png` に撮影の入口が見え、`paywall-light.png` の機能一覧に載る。撮った写真から金額が入るか、または写真だけ添付かを画面の文言で区別する。 |
| 4 | **金額を入れた状態の入力画面を撮影に追加し、「保存」を親指の届く位置に。** | 新しい撮影に、金額入力後の画面がある。金額が桁区切りと「円」付きで大きく、保存ボタンがキーボードのすぐ上に見える。 |
| 5 | **ホームの最初の画面に今月の支出合計を1回だけ出す**（例: 精算額の下の1行）。 | `home-light.png` に支出合計の数字が1回だけ写る。直近3件・予算カードは最初の画面に残る（今の画面の撮影で3行が見えている状態を保つ）。 |
| 6 | **薄い灰色の補助文字を読みやすく**。 | 「予算 22,000円」「使用59%」「6月17日 ・ はるが支払い」の文字と背景のコントラストを測り、ライト・ダークとも4.5:1以上。測定値を詳細に書く。最大の文字サイズでも欠けない撮影を追加。 |
| 7 | **入力の「日付・返金・メモ・分け方 折半」の行を、開く先が分かる言葉にする**（例: 「詳細（日付・メモ・分け方）」、既定の「折半」は別に右側へ）。 | `entry-light.png` でこの行が1語の見出し＋右側の既定値になる。開いて日付・返金・メモ・分け方が選べることを撮影で示す。 |

ストア用画像（大きな見出し＋実画面）は別の企画として後回し。

## 6. 調べていない部分・留意

- 競合の掲載画像は宣伝用に作られた画像で、実機の全画面ではない。操作の速さ・初回導線・購入画面は実機で未確認（推測）。
- 点は競合との相対評価で、過去の批評（第5〜8回）の点とは基準が違うので、増減の比較には使わない。
- 比較画像は他社画像を含むため `.gitignore` 済みで、リポジトリには入らない。この PC では `C:\ws\app-dev\futari-kakeibo\tmp\task-mx1dout41a20\docs\critique\compare\` にある。作業フォルダが消えたら、上の再生成コマンドで作り直せる。
