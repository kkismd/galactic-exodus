# #65 LRS旧評価テストの移管設計

基準 `811bf95b1134dec0c4f4801a00c4f6baad4a90d6`。対象は `test_evaluate_policies.py`、`test_fuel_metrics.py`、`test_validate_phase1_spec.py` の全テストである。下表は各行の対象テスト内の**全assertion**の処置を示す。行内の「履歴」は該当assertionをGit固定SHAに残して製品テストへ移さないこと、「既存」は現行の類似保証であり移植先での成功を意味しない。「予定」は追加予定テストIDであり現在は存在しない。個別assertion式と行は [原表](migration_inventory_raw.md)、全体は [移植台帳](migration_inventory.md) を参照。方針B採用により旧分析CLI・評価policy・集計は製品へ移植しない。#40の将来評価は現行の独立issueで設計する。

## policy評価器

`test_evaluate_policies.py` 内のcase名は該当classを含む。`PolicySelectionTests` の5件は `choose_*` 評価器自身の仮説で、ゲームengineが自動移動やpolicyを提供する契約ではない。`docs/specs/lrs_gameplay.md` §5・§8・§21 は既知情報と評価の境界を示す。旧 evaluator の入力や選択と、現行ゲーム状態の変化を混同しない。

| 対象assertion・ケース | 分類・正本・既存/予定テスト・担当と検証条件 |
|---|---|
| `PolicySelectionTests.test_goal_greedy_prefers_direction_order_on_equal_goal_distance` の `N`、`test_goal_greedy_skips_out_of_bounds_and_known_rifts` の `E`、`test_goal_greedy_can_choose_known_high_cost_cell_when_it_is_closest` の `E` | 履歴: 旧policyの選択順・評価目的。現役の盤外拒否とknown riftは §7–8、既存 `test_engine.ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged`、`test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` を #76 で移管し、同じ結果・状態・eventをbaseline比較。policyの `N/E` を追加しない。 |
| `PolicySelectionTests.test_supply_aware_targets_known_supply_when_fuel_is_low` の `N` と `test_supply_aware_ignores_used_resource_and_falls_back_to_goal_greedy` の `N` | 履歴: evaluator独自の目標選択。§5・§11の現役保証は `test_engine.ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit`、`test_used_resource_can_be_revisited_without_refueling` と `test_display.DisplayTests.test_used_resource_uses_lowercase_r_only_when_known` を #76/#79 で保持。旧policyの目標や燃料閾値を新仕様にしない。 |
| `EvaluatePolicyRunTests.test_evaluate_policy_run_reports_generation_error_with_blank_numeric_fields` のoutcome・2つの空CSV値 | outcome表現と空CSV値は旧評価出力なので履歴。§13・§16の実ゲーム生成失敗は既存 `test_engine.RunCommandsTests.test_run_commands_reports_generation_error_separately`、`test_game_log_serializes_structured_generation_error` と `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_generation_error_fixture_replays_with_injected_generation_path` を #76 で保持し、requested seed、attempts、reasonとlog schema v3を比較。旧policy CSV の空欄を移管しない。 |
| `EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_no_candidate_action_exists` と `test_evaluate_policy_run_aborts_when_policy_repeats_non_progressing_move` の各outcome・turn_count | 評価器が行動候補なし/無進行を検出して出す abort と回数は履歴。§7・§12・§16の拒否時状態とcommand枯渇は `test_engine.ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged`、`test_engine.RunCommandsTests.test_run_commands_aborts_when_commands_run_out` を #76 で移管し、位置・燃料・turn・event/outcomeをそれぞれbaselineと比較。前者と後者がpolicy停止判定まで同等とは扱わない。 |
| `EvaluatePolicyRunTests.test_evaluate_policy_run_continues_after_unknown_rift_changes_state` の非abort・turn>0 | policyの継続判定は履歴。§8の未知RIFT発見後の既知route更新・燃料/turnと既知RIFT再試行は `test_engine.ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` を #76 で移管。eventと状態をbaselineと比較し旧policy自動継続を要求しない。 |
| `SummaryTests.test_summarize_policy_runs_computes_required_metrics` の全16個（総数・WON・失敗数・分位点・補給・RIFT・reroll分布）、`test_summary_document_preserves_policy_order` の順序・schema | すべて旧評価集計と文書schemaであり履歴。§16–18の `GameLog` と別物。`test_engine.RunCommandsTests.test_game_log_schema_and_summary_are_stable`、`test_run_state_commands_preserves_existing_state_metadata` を #76 で維持して現行event/summaryの形を比較。集計値・policy順を製品仕様としない。 |
| `MainTests.test_main_writes_sorted_csv_and_summary` の終了値・CSV順序・summary schema | モック結果を書き出す旧評価CLIの契約であり履歴。製品CLIの起動/引数/終了は #79 で `test_integrated_play.IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42`、`test_missing_seed_prints_help_without_starting_game`、`test_invalid_seed_exits_with_argparse_error` を新入口へ移し、同じstdout/stderr/exitを検証する。旧CSVやsummaryを期待しない。 |

## fuel metrics

`test_fuel_metrics.py` は `archive.evaluation.phase1_lrs.fuel_metrics` と旧 `simulate.FuelAnalysis` の実行可能性の分析結果を対象とする。§21では評価根拠をゲーム仕様と分ける。以下はすべて #65 の履歴分類であり、実際の削除は #80 の移管ゲート後。各列挙caseの全assertionを包含する。

| 対象case | 分類・関連する現行保証・検証条件 |
|---|---|
| `ParseTests.test_parse_csv_lists_and_seed_range`、`test_parse_csv_rejects_empty_items`、`ConfigurationTests.test_build_configurations_deduplicates_and_sorts`、`test_build_configurations_for_low_initial_run_has_108_items` | 旧集計引数・空要素例外・組合せ順/件数は履歴。製品CLIの引数は上記 #79 テストで検証、リスト形式や108件は移さない。 |
| `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations`、`SummaryTests.test_summary_counts_ratios_and_distributions`、`test_conditional_ratios_are_none_when_denominators_are_zero`、`test_summarize_configurations_computes_delta_vs_resource_zero`、`test_summarize_configurations_requires_resource_zero_baseline`、`test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` | 旧分析の救済flag・比率・分布・集計基準の全assertionは履歴。§10–12の現行補給と勝敗は `test_engine.ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit`、`test_resource_supply_can_apply_after_arriving_with_zero_fuel`、`test_arriving_at_home_with_zero_fuel_is_a_win`、`test_actual_map_controls_lost_fuel_detection` の移管で個別確認。集計結果が同等と主張しない。 |
| `CollectionAndCsvTests.test_resource_count_zero_produces_stable_resource_metrics` | 3件取得・旧 `fuel_feasible_via_resource`・`best_cost_via_resource` は旧分析表現で履歴。現行 §13 のresource_count=0生成は #76 の予定 `tests.unit.lrs.test_generate.LrsGenerationTests.test_zero_resource_count_generates_no_resource_cells` でseed固定・R位置空・セル数/到達可能性を確認。現在の `test_engine.CreateGameTests.test_create_playable_map_rerolls_until_reachable_candidate` はゼロ資源mapを使うが生成器自体のゼロ個保証とはみなさない。予定テストが通るまで当該保証の移管未完。 |
| `CollectionAndCsvTests.test_csv_columns_and_row_order_are_deterministic`、`test_build_reproduction_command_preserves_low_initial_candidates`、`test_format_markdown_report_includes_comparison_sections` | CSV列・行順・旧再現コマンド・比較見出しは履歴。#70は評価結果と既知リンクを保護し、#80は固定SHAで再現できる参照を確認。新CLIへ旧CSVやmarkdownを追加しない。 |

## LRS fixture validator

`test_validate_phase1_spec.py` の `Phase1SpecValidationTests` は旧決定CSV・旧文書・fixtureを同一validatorで扱う。正本 `lrs_gameplay.md` §20 は fixture schema v1、§16 は GameLog v3。#76 はfixtureに必要な部分だけ `tools/` に移して archive 依存を断つ。旧finding・旧文書の形式を現役契約に格上げしない。

| 対象assertion | 分類・移管先・検証条件 |
|---|---|
| `test_validate_all_accepts_valid_artifacts` の無例外成功 | 分割: CSV/spec検査は履歴、fixture正常系は既存 `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_all_twelve_fixtures_replay_successfully` を #76 の `tests/regression` へ移す。12件・schema v1・GameLog v3のreplay結果を #74 baselineと比較。旧 `validate_all` のCSV/spec検査を移さない。 |
| `test_deferred_decision_requires_issue` の `deferred_issue` 例外、`test_missing_finding_is_rejected` の `findings not processed` 例外 | ともに旧decision CSVの検査で履歴。現行ゲーム・fixture APIがこの文言で拒否する契約ではない。旧CSVの保存/リンクは #70/#80 で確認する。 |
| `test_duplicate_fixture_name_is_rejected` の duplicate例外 | fixture schemaの負例。予定 `tests.regression.test_lrs_fixture_validation.LrsFixtureValidationTests.test_duplicate_fixture_name_is_rejected` を #76 で追加し、旧入力と同じ重複を拒否・正常な12件を受理する。現行の `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_fixture_schema_mismatch_is_rejected` は別負例で代替済みではない。 |
| `test_unsorted_rift_edge_is_rejected` の `lexicographically sorted` 例外 | fixture edge正規形の負例。予定 `tests.regression.test_lrs_fixture_validation.LrsFixtureValidationTests.test_unsorted_rift_edge_is_rejected` を #76 で追加し、逆順edge拒否・正規順受理を比較する。`test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_invalid_actual_map_is_rejected` は別負例で代替済みではない。 |

## 完了ゲート

#74で旧test ID、実行環境、12件replayとschemaを固定し、#76/#79の各PRで各現行ID→新ID・assertionと予定の負例・差分を照合する。旧評価器を通すためのゲーム変更はしない。#80は予定テストの実行結果、除外理由、固定SHA履歴参照、未移管保証ゼロを確認してから削除する。上表は設計時の分類と検証条件であり、移植・削除の実行証拠ではない。外部利用等が未判定の評価資産は現位置に保持する。
