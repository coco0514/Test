# シナリオ本体へのタグ埋め込み 全展開作業レポート

作業日：2026-12-15
内容：序盤分（16ファイル・424タグ）で確立した形式・手順を、残りの対象ファイルへ統一展開した。

## 実施内容

1. **バックアップ**：新規対象6ファイル（revised-vol10、revised-vol11、revised-vol14a、revised-vol14b、vol08、vol09）を `~/workspace/your_files/takibi-scenario-revised/_pretag_backup/` に追加コピー（既存16ファイル分は上書きしていない。バックアップ総数22ファイル）。
2. **全イベント変換**：convert.py を全イベント版に拡張した `~/workspace/takibi_game/convert_full.py` を作成し、全ファイルから **768件（イベント756本＋試験問題12問）** を `~/workspace/takibi_game/data/events_full.json` に変換した。
   - 索引（vol00-index-revised）の改訂版合計 **756本** と一致。ID重複0件、本文空0件。
   - 序盤237件は events_prologue.json とレコード単位で完全一致（差分0件）を確認。
   - vol14b（プレゼント反応60本）は標準形式と異なる専用形式（`**ID：**` 等）のため専用パーサを追加。その他は既存パーサの対象範囲フィルタを外す形で対応。
   - 変換直後のJSONは `events_full_pretag.json` に保全。
3. **タグ挿入**：tag_insert.py の全展開版 `~/workspace/takibi_game/tag_insert_full.py` で、対象7ファイルに挿入。**突き合わせ失敗0件**（全イベントで再実装パースとJSONの行列・選択肢数が完全一致したイベントのみ挿入する方式は序盤分と同一）。
   - vol07 は序盤分21件を明示的にスキップし、二重挿入を防止した。
4. **BGM補完**：vol09 の FLOW_GRAD_POST1 はBGM欄が「しっとり」で序盤分の対応表に無く未付与だったため、対応ルール「しっとり→night_tender」を追加し、当該イベントへ `[BGM：night_tender]` を1行手挿入した（夜・しっとり系＝night_tender の既存運用に準拠）。

## ファイル別 挿入タグ数（今回分）

| ファイル | 対象イベント | 背景 | 表情 | BGM | 計 |
|---|---:|---:|---:|---:|---:|
| revised-vol10-dates-birthdays.md | 15 | 17 | 94 | 15 | 126 |
| revised-vol11-endings.md | 23 | 26 | 62 | 23 | 111 |
| revised-vol14a-phone.md | 30 | 30 | 34 | 30 | 94 |
| revised-vol14b-gifts.md | 60 | 0 | 35 | 0 | 35 |
| vol07-summer-integrated.md（残り：8月分） | 20 | 27 | 22 | 20 | 69 |
| vol08-autumn-integrated.md | 51 | 72 | 137 | 51 | 260 |
| vol09-winter-integrated.md | 46 | 63 | 94 | 46（手挿入1含む） | 203 |
| **合計** | **245** | **235** | **478** | **185** | **898** |

- 序盤分424タグと合わせて、シナリオ全体のタグ総数は **1,322行**。
- vol14b はシナリオ側に背景・BGM欄がない形式のため、背景・BGMタグは0件（表情のみ）。序盤分の vol13 DAILY 等と同じ扱い。

## 検証結果

1. **本文の無改変**：対象7ファイルすべてで、タグ行だけを取り除くと `_pretag_backup/` の原文と完全一致（vol09 は手挿入後も再確認済み）。
2. **再パース差分ゼロ**：タグ付きMarkdownから convert_full.py で events_full.json を再生成し、挿入前（events_full_pretag.json）と比較。全768件で speaker/text/expr/bg の行単位差分 **0件**、その他のフィールド差分も0件。タグがJSONの expr/bg を完全に表現できている。

## 配布zip

- `~/workspace/your_files/takibi-scenario-revised-tagged.zip`（全25ファイル、_pretag_backup は含めない。旧配布zipと同じくファイル名のみのフラット構成）
- 内容一覧：implementation-notes.md / spec-v2.md / vol00-index-revised.md / revised-vol01〜06 / revised-vol10 / revised-vol11 / revised-vol12a〜e / revised-vol13-daily.md / revised-vol14a-phone.md / revised-vol14b-gifts.md / revised-vol15-random.md / revised-vol16-lessons-exams.md / revised-vol17-system-scenes.md / vol07-summer-integrated.md / vol08-autumn-integrated.md / vol09-winter-integrated.md

## 今回の対象外（events_full.json には収録済みだがタグ未挿入）

指示された対象ファイルの範囲外のため、以下286件はJSON化のみでタグ挿入はしていない。必要になれば同じ手順（tag_insert_full.py の TARGET_FILES 追加）で展開できる。

- vol02〜06：RANK_03〜10（40件）
- vol12a〜e：TALK_11〜50（200件）
- vol13：8月以降の DAILY（17件）
- vol16：CLASS_04〜12／EXAM_DAY_02〜04／EXAM2〜4の問題（21件）
- vol17：序盤分以外の RUMOR 等（8件）

## 関連ファイル

- 変換スクリプト（全イベント版）：`~/workspace/takibi_game/convert_full.py`
- 挿入スクリプト（全展開版）：`~/workspace/takibi_game/tag_insert_full.py`
- 全イベントJSON：`~/workspace/takibi_game/data/events_full.json`／挿入前：`events_full_pretag.json`
- 機械可読レポート：`~/workspace/takibi_game/data/_tag_report_full.json`
- 原文バックアップ：`~/workspace/your_files/takibi-scenario-revised/_pretag_backup/`（全22ファイル）
