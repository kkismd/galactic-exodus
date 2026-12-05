# 移行前 baseline の実行記録

issue #74 / 親 #72 の比較証拠。ゲーム仕様の正本は [`docs/specs/`](../../specs/README.md) であり、この資料は実装の観測値を記録する。基準実行 SHA は `7dc2c844e02097c4846b38f7ee977354b84883b1`。実行前に clean checkout と origin/main の一致を確認した。成果文書の merge SHA と #75 の分岐基点は未確定で、merge 後に文書のみの差分を確認し承認する必要がある。

実行環境は Ubuntu 24.04.3 LTS、WSL2 Linux 6.18.33.2 x86_64、CPython 3.12.3、システム環境。インストール済み Python package は `environment-pip-freeze.stdout.txt` に記録した。標準コマンドと fixture runner は追加インストールなしで実行した。実行方法と機械可読出力の採取コードは [reproduce.md](reproduce.md)、生成物の一覧・SHA-256 は [SHA256SUMS](SHA256SUMS)。`results.json` は入力 fixture・runtime JSON のパスと SHA-256、各 runner の終了コードを持つ。

## 標準 suite

`python -m unittest discover tests` は終了コード 0、732 件成功、失敗・error・skip は 0。標準出力・標準エラーを `unittest-standard.*.txt` に保存。追加の `python -m unittest discover tests -v` も 732 件成功、終了コード 0。全元 test ID と結果は `unittest.stderr.txt`、同 stdout は空。ID の重複は 0。時間は環境依存であり比較対象から除く。

## LRS

`python replay_phase1_reference.py --fixtures fixtures/phase1_reference.json` は終了コード 0、stdout/stderr は空。schema v1、GameLog v3 の 12 fixture 全件を検証した。`lrs-logs.json` は各 replay の実 GameLog で、実マップ、既知情報、位置・燃料・turn・イベントと payload、生成失敗を保持する。`seed42-lrs.json` は seed 42、入力コマンドなしの初期マップとログ。

生成は seed 1→1（再試行 0）、seed 31→32（再試行 1）。`unknown_rift_failure`、`known_rift_retry`、補給・再訪、燃料 0 到着、燃料不足、turn limit と seed overflow の生成失敗はそれぞれ同名の記録を比較する。schema 負例は `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_fixture_schema_mismatch_is_rejected`、生成失敗は同 `test_generation_error_fixture_replays_with_injected_generation_path`、map 不一致は同 `test_generated_actual_map_mismatch_is_rejected` を参照する。全 test ID は上記 verbose 記録にある。

## SRS と JSON 契約

`srs/fixtures/*.json` は 42 件。ファイルごとの hash は `results.json`。そのうち runner 形式 37 件は、それぞれ `python -m srs.run_fixture srs/fixtures/<名前>.json` で終了コード 0。`srs-<名前>.stdout.txt` に summary と描画、同 `.stderr.txt` に標準エラー、`srs-results.json` に `fixture_result_to_jsonable` が公開する最終状態の要約・イベント payload・描画等を保存した。これは完全な state snapshot ではなく、詳細状態は既存テストと下記の追加観測で別に確認する。

生成専用 `normal_minimal_9x9`、`base_minimal_9x9`、`resource_minimal_9x9`、`rift_n_blocked_9x9` は runner 形式ではない。`python -m unittest srs.test_generate -v` は成功し、同名の `srs.test_generate.SrsGenerateTests.test_fixture_*` 4 件も成功した（`generation.stderr.txt`）。`phase2_reference.json` は別形式で、`python archive/evaluation/srs/validate_phase2_results.py srs/fixtures/phase2_reference.json` は 19 cases、終了コード 0（`phase2-validator.*.txt`）。関連負例は `srs.test_validate_phase2_results.Phase2ReferenceValidationTests` の各 ID を参照。

4 runtime JSON は `srs/phase2_initial_values.json`, `srs/phase2_srs_elements.json`, `srs/phase2_srs_generation.json`, `srs/phase2_srs_movement.json`。`load_default_contracts` が全件を読み込み、相互検証に成功した結果を `runtime-contracts.json` に保存した。ハッシュは `results.json`。

runner の未知 expect field の現行挙動は #77 に引き継ぐ。`nebula_observation_3x3_9x9` の `expect.discovered_count` に 999 を追加しても runner は受理し、実観測値は 9（`unknown-expect.json`）。旧 phase2 validator の `final_expect` に対する検証とは別契約であり、同 validator は未知 field および既知 field の不一致を拒否する（`srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_final_expect_unknown_field_is_rejected` と `test_nebula_discovered_count_mismatch_is_rejected`）。この差を修正せず #77 の F3/F4 に引き継ぐ。

## 統合 CLI・状態

`python integrated_play.py --seed 42` に `HELP`, `LOOK`, `STATUS`, `INVALID`, `MOVE N`, `Q` を順に改行入力した transcript は `cli-seed42.*.txt`、終了コード 0。初期 LRS/SRS と HUD、表示順、コマンド、移動後の LAST を保持する。INVALID は拒否、MOVE N は SRS=(1,2) への成功。引数なしは help を stderr に表示して 0、不正 seed は argparse error で 2、seed 42 での EOF は 0（`cli-no-args.*.txt`, `cli-invalid.*.txt`, `cli-eof.*.txt`）。

閲覧用 `cli-seed42.stdout.txt` と `cli-eof.stdout.txt` は最終 prompt の末尾空白を除き改行を補っている。元の stdout は対応する `.stdout.json` の JSON 文字列に無変更で保存した。

`integrated-observations.json` は `selected-tests.stderr.txt` に列挙した既存 test ID の入力を用い、各コマンド前後の状態と結果、呼び出された SRS イベントを記録する。EXIT 成功・拒否、INTERACT 成功・拒否、生成例外時の状態保持と成功再試行、および統合戦闘の WAIT・移動・phase 失敗を含む。これらはテスト用の状態注入・例外注入によるケースであり、seed 42 transcript で到達した操作ではない。戦闘は `srs.test_integrated_combat.IntegratedCombatTests` の統合戦闘 API のケースで、現行 CLI に戦闘コマンドがあることを意味しない。

追加観測と `runtime-contracts.json` の mapping は `__mapping_entries__` のキー・値ペア配列であり、キーは型付き表現、集合と mapping の要素は正規 JSON 順に整列する。未知の型はエラーとする。採取コードと、異なる `PYTHONHASHSEED` を用いた別プロセスでの比較手順は [reproduce.md](reproduce.md) を参照。固定 base の archive で seed 1 と 777 を実行し、統合観測 17 件（SHA-256 `2e5b1c71a4bba36ce4329af6c0e747cbc9254c92b22fec22072df44850107100`）および runtime 契約（`6628912ecc602607dcd78421b1f5122e70bb43065bcd05629c66224a1169229b`）がバイト単位で一致した。キー型の区別と未知型の拒否も個別に確認した。

## 差異とゲート

上記の実行に失敗はない。既知の runner と旧 validator の違いは #77 が追跡する。出力は比較証拠であって仕様判断や全仕様の適合証明ではない。成果 PR のレビュー・merge 後、文書のみの main 差分と実行 SHA を確認し、分岐基点を別途承認する。merge、issue close、#75 の実行はこの記録の範囲外。
