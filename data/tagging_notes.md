# シナリオ本体へのタグ埋め込み作業レポート

作業日：2026-12-15
対象：改訂版シナリオ Markdown 16ファイル（序盤範囲＝events_prologue.json 収録の237イベント）

## 実施内容

1. **バックアップ**：対象16ファイルを `~/workspace/your_files/takibi-scenario-revised/_pretag_backup/` にコピー（タグなし原文を保全）。変換前JSONも `~/workspace/takibi_game/data/events_prologue_pretag.json` に保存。
2. **突き合わせ**：convert.py のパース規則をファイル行番号つきで再実装（`~/workspace/takibi_game/tag_insert.py`）し、各イベントの本文行が events_prologue.json の lines（speaker/text）と**完全一致**することを確認したイベントにだけタグを挿入した。
3. **タグ形式**（行頭・単独行、本文の直前）：
   - `[背景：教室・夕方]` … 背景が直前の行から変わる行に挿入（値はJSONの bg そのまま。bgが空のイベントには付けない）
   - `[表情：カレン＝smile]` … ヒロインの表情がそのキャラの直前の表情から変わる行に挿入（キャラ状態はイベント単位で管理し、初期状態は normal 前提。キャラ名は短縮名）
   - `[BGM：daily]` … イベント冒頭（本文の先頭）に1行。シナリオのBGM欄を識別子に簡略化（対応は下表）
   - 衣装タグは付けていない（イベント単位で別管理のため）
4. **再生成**：convert.py をタグ対応に改修（タグ行は本文として扱わず、line の expr/bg の確定値として取り込む。背景タグ出現後は地名ヒューリスティクスを無効化し、表情タグは推定より優先）したうえで、タグ付きMarkdownから events_prologue.json を再生成した。

## ファイル別 挿入タグ数

| ファイル | 対象イベント | 背景 | 表情 | BGM |
|---|---:|---:|---:|---:|
| revised-vol01-opening-first-meetings.md | 6 | 10 | 13 | 6 |
| revised-vol02-karen-rank.md | 2 | 2 | 16 | 2 |
| revised-vol03-maria-rank.md | 2 | 3 | 8 | 2 |
| revised-vol04-natsu-rank.md | 2 | 2 | 8 | 2 |
| revised-vol05-mashiro-rank.md | 2 | 3 | 5 | 2 |
| revised-vol06-rin-rank.md | 2 | 2 | 12 | 2 |
| revised-vol12a-karen-talk.md | 10 | 10 | 7 | 0 |
| revised-vol12b-maria-talk.md | 10 | 10 | 6 | 0 |
| revised-vol12c-natsu-talk.md | 10 | 0 | 15 | 0 |
| revised-vol12d-mashiro-talk.md | 10 | 11 | 7 | 0 |
| revised-vol12e-rin-talk.md | 10 | 10 | 10 | 0 |
| revised-vol13-daily.md | 83 | 0 | 22 | 0 |
| revised-vol15-random.md | 27 | 28 | 8 | 27 |
| revised-vol16-lessons-exams.md | 7 | 7 | 2 | 4 |
| revised-vol17-system-scenes.md | 33 | 0 | 2 | 0 |
| vol07-summer-integrated.md | 21 | 38 | 79 | 21 |
| **合計** | **237** | **136** | **220** | **68** |

挿入タグ総数：**424行**。

補足：
- vol12 TALK／vol13 DAILY はシナリオ側にBGM欄がないため BGMタグなし。vol13 DAILY は背景指定自体がないため背景タグなし（表情のみ）。
- vol17（チュートリアル／ライバル／噂）は背景欄が空のイベントが大半で、背景タグは0件。
- vol12c（ナツ通常会話）は背景欄が空で背景タグ0件。
- EXAM1_Q1〜Q3（試験問題）は問題文の直前に `[背景：教室]` のみ挿入。

## BGM識別子の対応

シナリオのBGM欄 → タグ識別子（キーワード優先順で判定）：

| 条件 | 識別子 |
|---|---|
| 「賑やか」「祭」を含む | festival |
| 「緊張」を含む | comic |
| 「コミカル」を含む | comic |
| 「不思議」を含む | night |
| 「静か」を含む | night |
| 「恋愛」を含む | night_tender |
| 「スポーティ」を含む | school |
| 「穏やか」を含む | daily |
| 「日常」を含む | daily |

BGM欄があるのに識別子を付けられなかったイベント：**0件**（対象68イベント全てに付与）。

## 突き合わせ結果

- **失敗した行：0行／失敗したイベント：0件**。全237イベントで、再実装パースの行列（speaker/text）と選択肢数が JSON と完全一致したため、全イベントにタグを挿入できた。
- 本文の無改変も検証済み：タグ付きMarkdownからタグ行だけを取り除くと、バックアップ原文と全16ファイルで完全一致する。

## 再生成JSONの検証結果

タグ付きMarkdownから convert.py（タグ対応版）で再生成した events_prologue.json を、変換前JSON（events_prologue_pretag.json）と比較：

- イベント数：237 → **237**（一致、ID重複0、本文空0件）
- 総行数：4,058 → **4,058**（一致）
- 行単位の差分：speaker/text **0件**、expr **0件**、bg **0件**

つまり、タグはJSONの expr/bg を余すところなく表現しており、タグ付きシナリオが今後の正本として使える（シナリオ側でタグを書き換えれば、再変換でJSON側の expr/bg にそのまま反映される）。

## 対象外の範囲

- events_prologue.json に含まれないイベント（vol02〜06の RANK_03以降、vol07の8月以降、vol12の TALK_11以降、vol16の CLASS_04以降・第2回以降の試験、vol17の対象外 RUMOR 等、vol13の8月以降 DAILY 17件）はタグを付けず原文のまま。
- 上記範囲に後からタグを付けたい場合は、JSON側に対象イベントを追加してから tag_insert.py を再実行すればよい（ただし再実行前にタグ付きファイルへ二重挿入しないよう、_pretag_backup からの復元が前提）。

## 関連ファイル

- 挿入スクリプト：`~/workspace/takibi_game/tag_insert.py`
- 機械可読レポート：`~/workspace/takibi_game/data/_tag_report.json`
- 変換前JSON：`~/workspace/takibi_game/data/events_prologue_pretag.json`
- 原文バックアップ：`~/workspace/your_files/takibi-scenario-revised/_pretag_backup/`
