# 完成版アーキテクチャ移行計画（レビュー案）

調査基準: main `811bf95b1134dec0c4f4801a00c4f6baad4a90d6`、[#72](https://github.com/kkismd/galactic-exodus/issues/72)、[#73](https://github.com/kkismd/galactic-exodus/issues/73)。本書は移行作業の指示ではなく、設計レビュー用の提案である。ゲーム仕様の正本は [docs/specs/](../specs/README.md)。[設計](architecture.md)・[台帳](migration_inventory.md)と共にレビューし、差異・未決事項を解消して承認し main に反映するまで子実装 issue は着手保留とする。#74 の正式 baseline は本調査の実行記録と別に固定する。

## 今回の参考実行結果

- Python 3.12.3、`python -m unittest discover tests`: 732件成功。同じ discovery のテストIDは732件・重複0件。
- `python replay_phase1_reference.py --fixtures fixtures/phase1_reference.json`: 終了0、12件。正式baselineではない。
- `python -m srs.run_fixture` を `phase2_reference.json` 以外の41件に各々実行: 37件終了0、4件は `fixture_id` 不在で拒否。4件は `test_generate.py` 用の生成fixtureでありrunner形式ではない。`phase2_reference.json` も別形式。標準suiteでそれらの関連テストは成功したが、同じrunnerで全42件を再生したとは扱わない。
- 仕様と現状の差: セクター再訪の保存・復元などは仕様にあるが現行統合実装で未完了。移行で先取りせず対応issueで扱う。仕様索引には旧 `experiments/galactic_exodus/` パス表記が残るため現行の `docs/specs/` と区別する。
- 追跡176ファイルを機械列挙。個別責務・実呼出・仕様根拠・テスト保証の人手確認は未完了であり、[台帳](migration_inventory.md) の候補は承認や削除根拠ではない。

## 移行期間限定の Git 運用提案

次の専用 branch 名と限定例外の方針は #73 でユーザー承認済み。ただし **文書 PR の main merge および #74 正式 baseline 完了前には適用しない**。それまでは現行 AGENTS.md の main 基点が適用される。#73 文書 PR 自体は main 向けとする。

1. #74 で設計承認後の最新 main SHA を取得し、環境と比較資料を固定する。その SHA を起点に `codex/72-src-migration` を作る。保存した SHA と基準結果を #72 に記録する。移行専用 branch は最終統合後も明示指示なく削除しない。
2. #75–#80 は各前提の merge 後、移行 branch の最新 head から `codex/<issue>-<short-name>` を分岐し、PR は `base=codex/72-src-migration`, `head=codex/<issue>-<short-name>` とする。各 PR は対応 issue と採用済み仕様・実 base SHA・対象外・テストを記載し、段階別ゲートと着手前レビューを記録する。親 branch を直接 commit せず、各 PR merge はその都度ユーザーの明示指示を必要とする。各 issue の close も同様に無断で行わない。
3. #81 で `base=main`, `head=codex/72-src-migration` の最終 PR を作成し、移行全体の差分と baseline をレビューする。子 PR の merge は main への反映を意味しない。最終 merge も明示指示まで行わない。#81 の主 PR は `Closes #81` を含めるか、issue の完了条件とユーザー指示を照合して決定する。自動 close を意図しない子 PR は参照形式を使う。
4. 移行中は競合するゲーム実装を停止し、設計・調査は並行可能。#69/#71 と共有文書を変更する場合は直列化する。main に緊急変更が入ったら内容・影響・baseline 更新要否を評価し、必要な取り込みを通常の merge commit で移行 branch 上に提案・検証する。履歴改変や force push はしない。base と head を取り直して差分確認する。
5. 問題のある子 PR は merge 前なら修正して再検証、merge 後なら移行 branch に revert PR を作る。基準 SHA と旧コードは Git 履歴および移行中 `obsolete/` に残す。最終 main merge 後にロールバックが必要なら影響と復元対象を示す revert PR を用い、無断で実施しない。

`obsolete/` は #75 の退避元 SHA と対応台帳を固定し、一時的な参照元としてのみ使う。現役コードの import、`sys.path` 追加や実行時依存を禁止する。旧テストの発見から消えたことを移植完了としない。現行 `replay_phase1_reference.py` と `test_phase1_reference_fixtures.py` は `archive/evaluation/phase1_lrs/validate_phase1_spec.py` に直接依存するため、#76 で現行 fixture 契約の検証を独立化し、12 件と schema 負例の同等性を確認する。#80 ではこの依存の解消を含め、対象ごとの保証・データ・利用者を照合し、旧評価 19 Python ファイルおよび obsolete の逆依存がゼロ、必要な履歴リンクが固定 SHA で残り、#65/#70 の判断と全回帰が確認できるまで削除しない。削除は #80 のレビュー対象に含める。

## 段階と比較ゲート

| 順序 | 担当 | 開始条件 | 終了ゲート |
|---|---|---|---|
| 0 | #73 | 調査可能 | 設計・台帳・運用をレビューし、重要判断を承認、文書 PR を main に merge |
| 1 | #74 | 0 | 環境・SHA・テスト件数/結果・fixture・代表 seed・ログ・CLI を記録し、既知差分の扱いを承認 |
| 2 | #75 | 1 | 分岐・退避の再現可能性、package と discovery の骨格、未移植一覧 |
| 3 | #76 → #77 → #78 → #79 | 直前の PR merge と再レビュー | 対象と対応テストの同時移植、契約別差分比較、未移植保証の台帳更新 |
| 4 | #80 | #79 merge、#65/#70 の調査・選別確定 | 全体回帰・配布・依存監査・obsolete 削除の条件を満たす |
| 5 | #81 | #80 merge | 最終 PR の main merge、main で再検証、既存 issue ごとの契約更新・着手前再レビュー |

各 PR で `git diff --check`、ステージ済みなら `git diff --cached --check`、取得済み実 base に対する `git diff --check <base>...HEAD` を実行する。#81 は最新 `origin/main...HEAD` で確認する。部分移行時は新構造で移植済み領域の単体・回帰テストと対応 fixture を実行し、未移植の件数・保証・実行不能理由を PR に列挙する。旧 suite は参照用に固定 SHA から独立環境で実行し、新 suite の代替や両方を加算した完了件数としない。#79 以降は `python -m unittest discover tests` を全現役テストの重複なし収集で実行する。前段の失敗や欠落を成功扱いせず、対象 issue へ追跡する。

正式 baseline には Python/OS・依存・コマンド・exit code・収集テスト ID と件数・結果・出力および生成物の hash を記録する。たとえば現行ルートで以下を用いる。統合 CLI は標準入力と終了方法を固定した transcript も採る。

```bash
python -m unittest discover tests
python integrated_play.py --seed 42
python replay_phase1_reference.py --fixtures fixtures/phase1_reference.json
python -m srs.run_fixture srs/fixtures/resource_cache_single_9x9.json
```

上記 SRS の 1 件だけを全 fixture の比較としない。#74 で対象一覧を固定し各 fixture を個別実行・期待結果と照合する。LRS は 12 件と schema v1、GameLog schema v3 の正常・負例を比較する。SRS は契約 JSON 4 ファイルの内容、seed、RNG 消費順、fixture 成功/失敗、状態・イベントを比較する。実行結果と正本との不一致は別 issue に残し、移行中にゲームルールを決め直さない。

### #76・#77 の fixture 依存閉包と段階別 test ID

| 段階 | 移植する依存閉包 | 必須の基準 test ID / 対応先 | 未移植として別記する範囲 |
|---|---|---|---|
| #75 | package と discovery の骨格だけ | #74 の全 ID を固定し、実際に移植できた ID は別記 | 全ゲーム保証と fixture replay |
| #76 | LRS model/engine/generate/topology/log、`tools.replay_phase1_reference`、現行 schema 検証に必要な `validate_phase1_spec` の部分と `ValidationError`、LRS reference JSON、テスト支援 | `test_phase1_reference_fixtures.Phase1ReferenceReplayTests` の全8件、`test_engine` と `test_simulate` の現役 LRS 各 ID を `tests/unit/lrs` または `tests/regression` へ対応付け。旧評価 CLI の2件は #65 に従い別管理 | SRS、game、統合 CLI と各支援。#65 の評価専用 ID は維持・代替・削除理由が確定するまで未移管に計上 |
| #77 | SRS model/contracts/generate/engine/log/encounter の移植後モジュール、4 JSON、`tools.srs.run_fixture`、`render_known_map` とその純粋な呼出閉包、SRS fixture とテスト支援 | `srs.test_fixtures`、`srs.test_fixture_regression`、`srs.test_generate` の各 ID および SRS engine/model/contracts/log/encounter の現役 ID を `tests/unit/srs`・`tests/regression` に対応付け | game、統合 CLI、HUD、残りの display/イベント書式と manual evaluation。SRS 旧評価テストの未選別保証は明示 |
| #78 | 統合 game と必要な支援 | 統合状態・遷移の各 ID を `tests/unit/game`・`tests/integration` に対応付け | CLI・残りの表示とツールの ID |
| #79 | CLI・残表示・manual evaluation 等 | #74 の維持対象全 ID を新 ID に対応、#65 の削除・代替 ID は assertion の根拠と対応先を記録 | 実行不能・未移管の現役 ID はゼロが条件 |

ID は元 ID → 新 ID → 維持/分割/統合/代替/除外 → 保証・結果・理由を記録する。#74 が取得する完全な ID 集合を母集団とし、表のクラス・モジュール指定はその全メソッドを意味する。各 PR で収集結果と台帳を照合し、移植済み集合と未移植集合の和が母集団に一致すること、各現役保証が一度だけ収集されることを検証する。削除予定でも実際の削除・代替証拠が揃うまでは未移管に含め、単純な件数一致を保証の証拠としない。

現行 `replay_phase1_reference.py` は `engine`, `simulate`, archive validator を使い、`test_phase1_reference_fixtures.py` は同 validator と `test_support.REPOSITORY_ROOT` を直接 import する。#76 は schema 検証を開発支援へ移し、テストは新 validator と `tests/support` を参照し、12 fixture および schema mismatch、invalid map、生成差分・turn 差分、generation error、燃料境界を実行する。旧 CSV/仕様文書検証は移さない。archive と obsolete は import しない。

現行 `srs/run_fixture.py` は `contracts`, `encounter`, `engine`, `generate`, `log`, `model` と `srs.render.render_known_map` を直接 import し、最終状態の描画を summary/expectation と照合する。`render_known_map` は `_render_known_map` → `_render_position` → `_known_cell_symbol` と記号表・model に依存するため、その閉包と必要な純粋描画テストを #77 で新 `cli.srs_render` に同時移植する。runner はその公開関数を使い、エンジンから CLI に逆依存させない。`srs/test_fixtures.py` の `srs.test_engine_movement.make_state` は `tests/support` に移しテスト間 import を廃止する。#79 は統合 CLI・残りの表示・イベント書式・manual evaluation を担当し、#77 の描画を二重実装しない。#77 のテストは render の正負例も含む。

`srs/test_render.py` は `display_reference` と `render_display_map` 等をモジュール先頭でimportするため、ファイル全体を #77 の描画テストとして移すと未移植の #79 責務を要求する。#77 は `test_known_render_*`、`test_render_top_row_is_internal_north_row`、`test_render_bottom_row_is_internal_south_row`、`test_known_render_row_widths_are_stable` を `tests/unit/srs/test_known_render.py` へ分割し、`render_known_map`、`render_row_for_internal_y` とSRS modelのみを使用する。`render_row_for_internal_y` とテスト内 `_row_for_internal_y` / `_replace_cell` もこの段階で移す。元case IDと新case IDを対応付け、未発見地形を隠す負例、物体・消費済み・warp記号、行順・幅を保持する。`make_state`、`replace_cell_terrain`、`place_object`、`reveal_positions` と、それらが使う `_clear_objects` / `_build_map` を `tests/support/srs_state.py` に先行移管し、生成・契約・modelの #77 実装のみを使う。test module間import、旧 `srs.test_engine_movement`、`display_reference`、未移植のdisplay APIに依存させない。`test_spaced_known_render_*`、座標変換、`test_display_map_*` と `srs/test_display_snapshot.py` は #79 で残りの描画・`display_reference` から移した支援と一緒に移す。#77 の runner 自体は `render_known_map` のみを要求する。

部分移行でのinstallと入口: #75 の `galactic_exodus/__init__.py` は領域・game・CLIを先行importせず、#77 の `cli/__init__.py` は `cli.main` やgameをimportしない。#75–#78 の `python -m pip install -e .` は console entry のメタデータを登録できるが、ビルド・install時に未移植 `cli.main` のimportを要求しない。`python -c 'import galactic_exodus'` は各段階で終了0、#77 以降は `python -c 'import galactic_exodus.cli.srs_render'` も終了0を確認する。各段階で対象のテストとrunnerを実行し、obsolete/旧モジュールをimportしない。未実装 `galactic-exodus` / `python -m galactic_exodus` の実行成功は #75–#78 の要件ではなく、実行未対応をPRに記録する。#79 で `cli.main` と `__main__` を移して初めて両コマンドをseed 42で実行する。実装前に成功を装うstubを置かない。

採用済みの開発用配置はリポジトリ直下 `tools/`、製品 wheel に含めない。editable install 後、開発ツールの module 発見のため明示的にリポジトリルートで実行し、fixture は明示 path で渡す。ゲーム package import と資源探索は cwd 推測や `sys.path` 書換えに依存しない。移植先はLRSを `tests/fixtures/lrs/phase1_reference.json`、SRSを `tests/fixtures/srs/` に固定する。前提 PR と不一致なら各 issue の着手前レビューに戻す。

```bash
python -m pip install -e .
python -m tools.replay_phase1_reference --fixtures tests/fixtures/lrs/phase1_reference.json
python -m unittest discover -s tests/unit/lrs -p 'test_*.py'
python -m unittest discover -s tests/unit/srs -p 'test_*.py'
python -m unittest discover -s tests/regression -p 'test_*.py'
python -m tools.srs.run_fixture tests/fixtures/srs/resource_cache_single_9x9.json
```

#76 では LRS の上記 replay が終了0で12件、移植済み LRS unit/regression が成功し、#74 の期待状態・ログと一致すること。#77 では上記 SRS unit/regression の成功に加え、#74 が確定した runner 用 fixture 一覧の各 path を上記 module に個別に渡し、各終了0と期待状態・イベント・描画を比較する。現行参考値は runner 用37件、生成専用4件、別形式 `phase2_reference.json` 1件であり、後者5件を runner の成功件数に混ぜない。生成専用4件は `test_generate` の対応 ID を実行する。別形式は現行 `srs.test_fixtures.SrsFixtureTests.test_all_fixture_json_loads` の JSON 読込対象であり、旧 `srs.test_validate_phase2_results` と archive validator の検査対象でもある。#65/#70 で現役保証と履歴専用部分を選別し、旧評価の成功をゲーム仕様と誤認しない。fixture ごとの終了コード・出力・未実行理由を記録し、全現役対象に対する成功を求める。上記は設計コマンドであり現時点の実行結果ではない。

## #74–#81 本文への具体化案

次の内容は現行 issue への反映候補であり、まだ実装許可ではない。各 issue は前提 PR merge 後に実際の API と台帳を再照合し、確認 main / 実 base SHA・残る前提・着手可否を本文に記録する。共通対象外は仕様値変更、未実装機能、他段階の先取り、無断 merge/close。詳細 API の名前・所有・失敗保証は承認済み設計を参照し、齟齬があれば再設計する。

### #74 baseline 固定（#73 merge 後）

- 対象: `engine.py`, `simulate.py`, `integrated_play.py`, `srs/` の実行結果、全現行 test ID、LRS/SRS fixture、実行時 4 JSON、表示 snapshot、seed と環境。公式値と不整合を識別して別 issue に記録する。
- API/回帰点: `engine.create_game`, `apply_command`, `run_commands`、SRS fixture runner と統合 CLI の現行動作・失敗状態・イベント payload。生成失敗や invalid command を含め、stdout/stderr と終了コードも固定。
- 受け入れ/検証: 上記 baseline コマンド、全 SRS fixture と schema 負例、代表操作 transcript、再現手順と結果をレビュー可能に保存し承認。未取得があれば #75 に進まない。対象外はコード移植や #73 調査結果を正式 baseline と見なすこと。

### #75 構造と退避（#74 完了後）

- 対象: 採用済み最低 Python 3.12、`setuptools.build_meta`、src discovery と package data を用いる `src/galactic_exodus/`、package 設定、tests/unit・integration・regression・fixtures・support の発見方式、専用 branch 上の旧コード・テスト退避と対応表。ゲーム実装は移植しない。
- API/回帰点: package discovery と入口は構造の検証のみ。未実装操作が成功したと見せない。現役から `obsolete/` への import、working directory や `sys.path` の書き換えに依存する暫定稼働は禁止。
- 受け入れ/検証: 固定 SHA から退避差分を照合し復元可能、追跡ファイル全件の所属を台帳と照合、発見可能な新テストの ID と未移植 ID を別記し重複ゼロを確認。editable install と package import が未移植CLIなしで成功し、未実装 entry point の起動は未検証と記載する。部分構造を main に単独 merge しない。

### #76 LRS（#75 merge 後、#66/#68 の実装先）

- 対象: `engine.py` の LRS 状態・コマンド・ログ、`simulate.py` の現役型・生成・経路・入力検証、`tools.replay_phase1_reference` と現行 fixture validator・支援。対応テストと 12 fixture を同時移植。旧分析 CLI/旧 evaluator を移さない。
- API/回帰点: `create_game`、`apply_command`、`run_commands` 相当の引数・返値・失敗時状態、実マップと既知情報、seed・RIFT・生成再試行、GameLog v3、reference schema v1。旧 validator の決定 CSV/旧仕様文書検証は移植しない。
- 受け入れ/検証: baseline の生成・経路・コマンド・イベント・12 fixture と schema 負例が一致。archive validator の現役依存を切り離し、#65 の旧評価 assertion は保証ごとに移管または根拠付き除外。差分の件数と証拠を PR に示す。
- [LRS選別](migration_lrs_coverage.md) の旧policy/集計・validator別分類に従い、予定の重複fixture名・逆順edge・resource_count=0生成の負例/境界を実装し、現役IDとの対応と #74 の結果を比較する。旧policyの選択順・旧CSVは履歴とする。
- #65/#68/#73 の採用済み判断Bに従い、旧simulate分析CLIと `MAP ID`・分析値・verdict等の専用出力は固定SHAの履歴とする。`test_simulate.py` は [台帳](migration_inventory.md) に従い現役生成・経路・入力検証を #76 へ移し、製品CLI起動・引数・終了は #79 で検証する。後者を旧分析出力の同一性と扱わない。削除前後の比較は #74 baseline に基づき #76–#80 で取得し、現行回帰を失わない。

### #77 SRS（#76 merge 後）

- 対象: `srs/model.py`, `engine.py`, `contracts.py`, `generate.py`, `encounter.py`, `log.py` の現役責務と対応テスト、4 JSON、runner と既知 map 描画の依存閉包・支援テスト。統合連携は #78、その他の描画と CLI は #79。
- API/回帰点: 既存モデル・コマンド・観測・移動・生成・戦闘・遭遇・イベントの入力/出力と失敗状態、legacy 単体戦闘と統合戦闘の違い。LRS への直接依存禁止。JSON は値を変えず `importlib.resources` で default 読込し、明示 Path loader を維持。
- 受け入れ/検証: fixture・seed と RNG 順、戦闘 phase、占有、可視性、境界値・invalid input の状態、イベント payload を baseline と比較。`cli.srs_render` と分割した純粋描画テストが未移植CLI/helperなしで実行できることを確認。#65 の validator は runtime が消費する項目の正負例を正式テストへ移管し、旧 profile の値を仕様と扱わない。wheel から JSON を読めることも検証する。
- [SRS評価選別](migration_srs_evaluation_coverage.md) と [validator選別](migration_srs_validator_coverage.md) の各ID・追加予定の正負例・event/state比較を実施し、旧評価固有の規則と現行保証を混同しない。旧fixture schemaを現行runnerの拒否仕様に格上げしない。

### #78 game 統合（#77 merge 後）

- 対象: `integrated_play.py` のゲーム状態・コマンド・LRS/SRS 遷移、共有状態と統合戦闘呼び出しの責務。文字列生成と入出力は #79。#15/#19/#30/#35 の未実装仕様は対象外。
- API/回帰点: 統合状態と command 実行の公開契約・所有者・失敗時状態、既知情報と実マップの境界、RNG とイベント順、SRS への入退場と共有値の同期。CLI から LRS 状態を直接変更しない形に移し、表示内容は保持する。
- 受け入れ/検証: 統合操作・遷移の正常/異常・再訪・seed・イベントを baseline と比較。CLI 非依存のテストで所有と状態保証を検証、未実装機能を増やさない。

### #79 CLI・ツール（#78 merge 後）

- 対象: `integrated_play.py` の parser・I/O、`display.py`, `hud.py`, `event_format.py`, #77 の純粋描画を除く `srs/render.py`, `srs/event_format.py`、manual evaluation・snapshot 補助と残る tests/support。#7/#8 の未実装機能は対象外。fixture runner は #76/#77 で移植済み。
- API/回帰点: コマンド構文、stdout/stderr、終了コード、割り込み、表示と snapshot、fixture の path・schema。エンジンは CLI に依存しない。旧 CLI 入口・ルート import は最終統合で廃止し恒久 shim を設けず、README・実行例・利用テストを同期する。
- 受け入れ/検証: baseline transcript、表示 snapshot、エラー・終了・fixture runner と支援ツールを比較。editable install 後に `python -m galactic_exodus --seed 42` と `galactic-exodus --seed 42`、標準 unittest discovery で全現役 test ID が重複なく発見されることを確認。

### #80 全体回帰・削除（#79 merge、#65/#70 の選別確定後）

- 対象: #67 の obsolete と旧評価 Python 19 件削除、現役 import・subprocess・動的ロード・文書リンクの逆依存、履歴の固定 SHA 参照、README/AGENTS の実パス同期、配布物。4 runtime JSON と fixture は保護する。
- API/回帰点: 正式 baseline との状態・RNG・イベント・CLI・schema、インストール後 resource 読み込み、旧評価の各 assertion の維持/除外根拠。評価結果は #70 が根拠と利用先を確認するまで削除しない。
- 受け入れ/検証: 全 suite・全対象 fixture・代表 seed・CLI の比較、旧依存ゼロ、リンク検査、wheel を別環境・別 cwd に install して入口と 4 JSON を検証。旧テストの消失だけで保証維持としない。削除前後の内容・件数差と未解決事項を PR に記録。

### #81 最終統合・再開（#80 merge 後）

- 対象: 最終 PR の実 base/head・全差分と main 変更の確認、baseline・全検証・残課題・rollback を提示。main merge は明示指示後。merge 後の main を再検証する。
- API/回帰点: 全公開契約・旧入口方針・データ・テスト発見と台帳の整合。#7/#8/#15/#19/#22/#23/#27/#30/#32/#35/#36/#40、実測 #41 の旧着手許可は移行後に持ち越さない。
- 受け入れ/検証: main で全 suite・fixture・入口・配布物・差分を再検証し、各既存 issue を新パスと実 API・依存に基づいて再具体化し着手前レビュー。個別に着手可能となるまで通常開発を再開しない。設計調査のみの #3/#26/#37 は #72 に従って並行可能。

## 判断・保留事項

- 子 PR の merge と最終 merge は各時点の明示指示が必要。ユーザーによる今回の文書 PR 作成指示は移行 PR の merge 許可ではない。
- #65 の assertion 単位の選別、#70 の各データの保存要否と逆依存、正本との矛盾は完了証拠が揃うまで #80 の削除ブロッカー。#69/#71 の文書変更は別責務として直列化する。
- #74 の baseline は設計採用後の最新 main を対象とする。main が当初 SHA から変わった場合、差分・対象・基準を更新し再レビューする。
- LRS/SRS のイベント型・log schema は独立維持し共通 `events/` は作らない。共有船体は #15、run 保存・復元は #35/#36 で設計し空 `persistence/` を作らない。Python 3.12 以上、setuptools、旧入口廃止、validator 移管と branch 名も #73 の採用済み判断である。具体的な API・責務と test ID の対応表のレビューを残し、未承認部分を実装指示に昇格させない。
