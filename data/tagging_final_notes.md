# シナリオ本体へのタグ埋め込み 最終残り分 作業レポート

作業日：2026-12-15
内容：序盤分（424タグ）・全巻展開分（898タグ）で未挿入だった残り286イベントへ、同一形式・同一手順でタグを挿入し、全シナリオのタグ統一を完成させた。

## 実施内容

1. **バックアップ確認**：対象13ファイルはすべて `_pretag_backup/` に既存（序盤分作業時にコピー済み）だったため、追加コピーは不要だった。作業直前の現行ファイルのスナップショットは別途 /tmp に退避してから実行した。
2. **タグ挿入**：tag_insert_full.py を最終版 `~/workspace/takibi_game/tag_insert_final.py` に改修して実行。
   - TARGET_FILES を今回の13ファイルに変更。
   - 序盤分のスキップ条件を「vol07限定」から「prologue_ids 全体（全ファイル）」に一般化し、二重挿入を防止。
   - 試験問題パースを EXAM1 専用から EXAM1〜4（対応授業 CLASS_01〜12）に一般化。
   - **突き合わせ失敗0件**（全286イベントで再実装パースとJSONの行列・選択肢数が完全一致）。

## ファイル別 挿入タグ数（今回分）

| ファイル | 対象イベント | 背景 | 表情 | BGM | 計 |
|---|---:|---:|---:|---:|---:|
| revised-vol02-karen-rank.md（RANK_03〜10） | 8 | 9 | 51 | 8 | 68 |
| revised-vol03-maria-rank.md（RANK_03〜10） | 8 | 9 | 37 | 8 | 54 |
| revised-vol04-natsu-rank.md（RANK_03〜10） | 8 | 8 | 42 | 8 | 58 |
| revised-vol05-mashiro-rank.md（RANK_03〜10） | 8 | 9 | 41 | 8 | 58 |
| revised-vol06-rin-rank.md（RANK_03〜10） | 8 | 12 | 49 | 8 | 69 |
| revised-vol12a-karen-talk.md（TALK_11〜50） | 40 | 41 | 47 | 0 | 88 |
| revised-vol12b-maria-talk.md（TALK_11〜50） | 40 | 41 | 20 | 0 | 61 |
| revised-vol12c-natsu-talk.md（TALK_11〜50） | 40 | 0 | 69 | 0 | 69 |
| revised-vol12d-mashiro-talk.md（TALK_11〜50） | 40 | 42 | 54 | 0 | 96 |
| revised-vol12e-rin-talk.md（TALK_11〜50） | 40 | 40 | 44 | 0 | 84 |
| revised-vol13-daily.md（8月以降DAILY） | 17 | 0 | 10 | 0 | 10 |
| revised-vol16-lessons-exams.md（CLASS_04〜12／EXAM_DAY_02〜04／EXAM2〜4問題） | 21 | 21 | 6 | 12 | 39 |
| revised-vol17-system-scenes.md（RUMOR_M1〜4／RUMOR_L1〜4） | 8 | 0 | 0 | 0 | 0 |
| **合計** | **286** | **232** | **470** | **52** | **754** |

- 序盤分424＋全巻展開分898＋今回754で、**シナリオ全体の累計タグ数は 2,076行**（全ファイル実測とも一致）。全768件（イベント756本＋試験問題12問）のタグ付けが完了した。

## タグ0件の内訳（いずれも「付与すべき値がJSON側に存在しない」ためで、失敗ではない）

- **vol17 RUMOR 8件**：bg・bgm が空で、ヒロインの表情変化もない（噂話は地の文とサブキャラ中心）。序盤分の RUMOR_E1〜4 と同じ扱い。
- **vol12 TALK のBGM**：TALK形式にはBGM欄がないため全巻を通じて0件（序盤分と同一）。
- **vol12c の背景**：変換時点で line の bg が空（C_TALK の場所欄を bg に反映しない変換仕様）のため0件。序盤分の C_TALK_01〜10 と同一扱い。
- **vol13 DAILY の背景・BGM**：DAILY形式に背景・BGM指定がないため0件（序盤分と同一）。

## 検証結果

1. **本文の無改変**：バックアップ対象の全22ファイルで、タグ行（`[背景：…]`／`[表情：…]`／`[BGM：…]`）だけを取り除くと `_pretag_backup/` の原文と完全一致。
2. **再パース差分**：タグ付きMarkdownから convert_full.py で events_full.json を再生成（768件・ID重複0）し、挿入前（events_full_pretag.json）と比較。speaker/text/expr/bg の**行単位差分は0件**。
   - 唯一の例外として notes_field に3件（CLASS_06／CLASS_09／CLASS_12）の見かけ上の差分がある。これは変換器が「次のイベント見出し以降の文字列」を制作メモとして取り込む既存の癖によるもので、取り込まれた文字列の中に今回挿入した `[背景：教室]` タグ行が現れるだけであり、本文・タグの内容自体に問題はない。

## 配布zip

- `~/workspace/your_files/takibi-scenario-revised-tagged.zip` を更新（シナリオ本体 全25ファイル、フラット構成、_pretag_backup は含めない。zip内のタグ行数も2,076行で実測一致）。
- なお、フォルダ内に別作業で作成された `catalog.md`（目次ファイル）があったが、シナリオ本体25ファイルの範囲外のため前回構成どおり含めていない。

## 関連ファイル

- 挿入スクリプト（最終版）：`~/workspace/takibi_game/tag_insert_final.py`
- 機械可読レポート：`~/workspace/takibi_game/data/_tag_report_final.json`
- 全イベントJSON：`~/workspace/takibi_game/data/events_full.json`（タグ付きMarkdownから再生成済み）／挿入前：`events_full_pretag.json`
- 原文バックアップ：`~/workspace/your_files/takibi-scenario-revised/_pretag_backup/`（全22ファイル）
