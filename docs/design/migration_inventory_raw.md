# 移植台帳（調査用・未承認）

**機械抽出の原表・旧版スナップショット:** 以下の移植先・issue・分類・未承認表記は初期抽出時の推定であり現行の採用判断を反映しない。レビューと移行先の判断は [意味的台帳](migration_inventory.md)、[設計](architecture.md)、[移行計画](migration_plan.md) を参照する。

対象: `811bf95b1134dec0c4f4801a00c4f6baad4a90d6` の `git ls-files`。この文書はゲーム仕様ではなく設計レビュー用の提案。列の「推定」は機械抽出であり、人手による個別確認を経ていない。移植先・分類は候補であり、削除の許可でも後続 issue の着手許可でもない。

**重要な未完了:** 各識別子の責務・正本・実際の呼出関係・対応テストと、各 assertion の仕様適合性・重複・矛盾・削除可否は未レビュー。特に #65 対象は assertion ごとのレビューと移管先の証明が必須であり、下の抽出一覧だけで削除しない。動的 dispatch・別名・文字列・subprocess・外部利用を静的名前検索では証明できない。担当 issue と移植先はファイル単位の暫定候補であり、分割の個別確定ではない。

## ファイル全件

| 現行ファイル | 責務・分類候補 | 移植先候補 | 担当候補 |
|---|---|---|---|
| `.gitignore` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `AGENTS.md` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `README.md` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `archive/README.md` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `archive/evaluation/README.md` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/manual_sessions/README.md` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/manual_sessions/create_manual_sessions_csv.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/manual_sessions/evaluate_manual_sessions.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/manual_sessions/run_manual_sessions.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/manual_sessions/test_run_manual_sessions.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/phase1_lrs/evaluate_policies.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/phase1_lrs/fuel_metrics.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/phase1_lrs/metrics.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/phase1_lrs/play.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/phase1_lrs/test_play.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/phase1_lrs/validate_phase1_spec.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/phase1_lrs/validate_phase1b_results.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/srs/evaluate_policies.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/srs/validate_phase2_decisions.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/srs/validate_phase2_initial_model.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/srs/validate_phase2_results.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/srs/validate_phase2_srs_elements.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/srs/validate_phase2_srs_generation.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/srs/validate_phase2_srs_movement.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `archive/evaluation/srs/validate_phase2_srs_spec.py` | 履歴・削除条件未確認 | 履歴固定参照を提案（現役依存解消が先） | #67 / #80 |
| `display.py` | LRS表示 | src/galactic_exodus/cli/lrs_render.py | #79 |
| `display_reference.py` | snapshotテスト支援 | tests/support/ | #79 |
| `docs/archive/README.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/archive/phase1_reference_fixture_plan.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/archive/phase1_spec.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/archive/phase2_initial_model.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/archive/phase2_srs_elements.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/archive/phase2_srs_generation.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/archive/phase2_srs_movement.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/archive/phase2_srs_spec.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/design/galactic_exodus_display_samples.md` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `docs/evaluations/README.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/evaluations/phase1_fuel_comparison_low_initial_seed_1_1000.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/evaluations/phase1_fuel_comparison_seed_1_1000.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/evaluations/phase1_prototype_playtest.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/evaluations/phase2_srs_playtest.md` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `docs/project-instructions.md` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `docs/python_inventory.md` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `docs/spec_traceability.md` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `docs/specs/README.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/completion_evaluation.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/display.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/gameplay.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/integrated_cli.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/lrs_gameplay.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/run_save.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/sector_persistence.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/ship_state.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/srs_combat.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/srs_encounter.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/srs_generation_profile.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/srs_map_generation.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/srs_movement.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/srs_objects.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `docs/specs/srs_warp.md` | 仕様正本・保持 | 現位置を維持 | #69 / #80 |
| `engine.py` | LRS状態と遷移 | src/galactic_exodus/lrs/model.py, engine.py, log.py | #76 |
| `event_format.py` | LRSイベント表示 | src/galactic_exodus/cli/lrs_event_format.py | #79 |
| `fixtures/phase1_reference.json` | 現役LRS fixture・保護 | tests/fixtures/lrs/ | #76 / #79 |
| `hud.py` | HUD表示 | src/galactic_exodus/cli/hud.py | #79 |
| `integrated_play.py` | 統合・UI混在 | src/galactic_exodus/game/, cli/ | #78 / #79 |
| `phase1_decisions.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `replay_phase1_reference.py` | 現役fixture replay・保護 | tools/ と現役validator | #76 / #79 |
| `results/fuel_comparison_low_initial_seed_1_1000.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `results/fuel_comparison_seed_1_1000.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `results/prototype_findings.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `results/prototype_manual_sessions.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `results/prototype_policy_runs.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `results/prototype_policy_summary.json` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `simulate.py` | LRS生成・経路と分析CLI | src/galactic_exodus/lrs/model.py, generate.py, topology.py | #76 |
| `srs/__init__.py` | SRS公開import | src/galactic_exodus/srs/__init__.py | #77 |
| `srs/contracts.py` | SRS runtime設定 | src/galactic_exodus/srs/contracts.py | #77 |
| `srs/encounter.py` | SRS遭遇 | src/galactic_exodus/srs/encounter.py | #77 |
| `srs/encounter_balance_notes.md` | 文書・設定・分類要確認 | 現位置維持を基本に個別判断 | #70 / #80 |
| `srs/engine.py` | SRS遷移・行動 | src/galactic_exodus/srs/engine.py, movement.py, combat.py, objects.py, observation.py, geometry.py | #77 |
| `srs/event_format.py` | SRSイベント表示 | src/galactic_exodus/cli/srs_event_format.py | #79 |
| `srs/fixtures/base_minimal_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/base_upgrade_defense_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_attack_blocked_los_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_attack_clear_los_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_attack_out_of_range_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_core_state_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_counterattack_salvage_drop_object_tier2_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_encounter_spawn_cap_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_encounter_wait_base_docked_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_encounter_wait_nebula_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_enemy_counterattack_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_enemy_counterattack_fallback_energy_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_enemy_defend_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_enemy_movement_tiebreak_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_energy_pressure_danger3_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_energy_pressure_danger4_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_phaser_attack_damage_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_salvage_drop_object_tier3_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_salvage_drop_occupied_cell_skip_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_salvage_drop_then_interact_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_salvage_no_drop_tier1_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/combat_torpedo_destroy_no_counterattack_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/discovered_cells_restore_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/move_route_basic_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/move_to_known_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/nebula_observation_3x3_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/normal_minimal_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/phase2_reference.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/resource_cache_single_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/resource_minimal_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/revisit_resource_consumed_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/rift_blocked_n_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/rift_n_blocked_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/salvage_placeholder_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/salvage_recover_energy_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/salvage_recover_photon_torpedo_ammo_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/salvage_reject_recover_durability_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/shared_fuel_cost_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/station_refuel_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/turn_only_cost_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/warp_exit_rejected_no_flag_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/fixtures/warp_exit_s_9x9.json` | 現役SRS fixture・保護 | tests/fixtures/srs/ | #77 / #79 |
| `srs/generate.py` | SRS生成 | src/galactic_exodus/srs/generate.py | #77 |
| `srs/log.py` | SRSイベント | src/galactic_exodus/srs/log.py | #77 |
| `srs/model.py` | SRS型 | src/galactic_exodus/srs/model.py | #77 |
| `srs/phase2_decisions.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `srs/phase2_initial_values.json` | 実行時契約・保護 | src/galactic_exodus/data/ に内容を維持 | #77 |
| `srs/phase2_questions.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `srs/phase2_srs_elements.json` | 実行時契約・保護 | src/galactic_exodus/data/ に内容を維持 | #77 |
| `srs/phase2_srs_generation.json` | 実行時契約・保護 | src/galactic_exodus/data/ に内容を維持 | #77 |
| `srs/phase2_srs_movement.json` | 実行時契約・保護 | src/galactic_exodus/data/ に内容を維持 | #77 |
| `srs/render.py` | SRS表示 | src/galactic_exodus/cli/srs_render.py | #79 |
| `srs/results/phase2_findings.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `srs/results/policy_runs.csv` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `srs/results/policy_summary.json` | 評価根拠・履歴・要判断 | 維持または固定SHA参照を検討 | #70 / #80 |
| `srs/run_fixture.py` | SRS fixture runner・保護 | tools/ と現役fixture API | #77 / #79 |
| `srs/run_manual_eval.py` | SRS手動評価・保護 | tools/ または cli/ | #79 |
| `srs/test_contracts.py` | 現役テスト・保持候補 | tests/unit/srs/test_contracts.py | #77 / #79 |
| `srs/test_display_snapshot.py` | 現役テスト・保持候補 | tests/unit/srs/test_display_snapshot.py | #77 / #79 |
| `srs/test_encounter.py` | 現役テスト・保持候補 | tests/unit/srs/test_encounter.py | #77 / #79 |
| `srs/test_encounter_balance.py` | 現役テスト・保持候補 | tests/unit/srs/test_encounter_balance.py | #77 / #79 |
| `srs/test_engine_combat.py` | 現役テスト・保持候補 | tests/unit/srs/test_engine_combat.py | #77 / #79 |
| `srs/test_engine_interaction.py` | 現役テスト・保持候補 | tests/unit/srs/test_engine_interaction.py | #77 / #79 |
| `srs/test_engine_movement.py` | 現役テスト・保持候補 | tests/unit/srs/test_engine_movement.py | #77 / #79 |
| `srs/test_engine_warp.py` | 現役テスト・保持候補 | tests/unit/srs/test_engine_warp.py | #77 / #79 |
| `srs/test_evaluate_policies.py` | 旧評価候補・要個別検討 | 対応現役テストに必要保証を移管後に選別 | #65 / #76–#80 |
| `srs/test_event_format.py` | 現役テスト・保持候補 | tests/unit/srs/test_event_format.py | #77 / #79 |
| `srs/test_fixture_regression.py` | 現役テスト・保持候補 | tests/unit/srs/test_fixture_regression.py | #77 / #79 |
| `srs/test_fixtures.py` | 現役テスト・保持候補 | tests/unit/srs/test_fixtures.py | #77 / #79 |
| `srs/test_generate.py` | 現役テスト・保持候補 | tests/unit/srs/test_generate.py | #77 / #79 |
| `srs/test_integrated_combat.py` | 現役テスト・保持候補 | tests/unit/srs/test_integrated_combat.py | #77 / #79 |
| `srs/test_integrated_combat_payload.py` | 現役テスト・保持候補 | tests/unit/srs/test_integrated_combat_payload.py | #77 / #79 |
| `srs/test_integrated_combat_reactions.py` | 現役テスト・保持候補 | tests/unit/srs/test_integrated_combat_reactions.py | #77 / #79 |
| `srs/test_log.py` | 現役テスト・保持候補 | tests/unit/srs/test_log.py | #77 / #79 |
| `srs/test_model.py` | 現役テスト・保持候補 | tests/unit/srs/test_model.py | #77 / #79 |
| `srs/test_observation.py` | 現役テスト・保持候補 | tests/unit/srs/test_observation.py | #77 / #79 |
| `srs/test_render.py` | 現役テスト・保持候補 | tests/unit/srs/test_render.py | #77 / #79 |
| `srs/test_run_manual_eval.py` | 現役テスト・保持候補 | tests/unit/srs/test_run_manual_eval.py | #77 / #79 |
| `srs/test_sector_exit_contract.py` | 現役テスト・保持候補 | tests/unit/srs/test_sector_exit_contract.py | #77 / #79 |
| `srs/test_validate_phase2_results.py` | 旧評価候補・要個別検討 | 対応現役テストに必要保証を移管後に選別 | #65 / #76–#80 |
| `srs/test_validate_phase2_srs_generation.py` | 旧評価候補・要個別検討 | 対応現役テストに必要保証を移管後に選別 | #65 / #76–#80 |
| `srs/test_validate_phase2_srs_movement.py` | 旧評価候補・要個別検討 | 対応現役テストに必要保証を移管後に選別 | #65 / #76–#80 |
| `test_display.py` | 現役テスト・保持候補 | tests/unit/test_display.py | #76 / #78 / #79 |
| `test_display_snapshot.py` | 現役テスト・保持候補 | tests/unit/test_display_snapshot.py | #76 / #78 / #79 |
| `test_engine.py` | 現役テスト・保持候補 | tests/unit/test_engine.py | #76 / #78 / #79 |
| `test_evaluate_policies.py` | 旧評価候補・要個別検討 | 対応現役テストに必要保証を移管後に選別 | #65 / #76–#80 |
| `test_event_format.py` | 現役テスト・保持候補 | tests/unit/test_event_format.py | #76 / #78 / #79 |
| `test_fuel_metrics.py` | 旧評価候補・要個別検討 | 対応現役テストに必要保証を移管後に選別 | #65 / #76–#80 |
| `test_hud.py` | 現役テスト・保持候補 | tests/unit/test_hud.py | #76 / #78 / #79 |
| `test_integrated_play.py` | 現役テスト・保持候補 | tests/unit/test_integrated_play.py | #76 / #78 / #79 |
| `test_phase1_reference_fixtures.py` | 現役テスト・保持候補 | tests/unit/test_phase1_reference_fixtures.py | #76 / #78 / #79 |
| `test_simulate.py` | 現役テスト・保持候補 | tests/unit/test_simulate.py | #76 / #78 / #79 |
| `test_support.py` | 現役テスト・保持候補 | tests/unit/test_support.py | #76 / #78 / #79 |
| `test_validate_phase1_spec.py` | 旧評価候補・要個別検討 | 対応現役テストに必要保証を移管後に選別 | #65 / #76–#80 |
| `tests/__init__.py` | 現行discovery・置換候補 | tests/ 内の標準discovery | #75 / #80 |
| `tests/test_suite.py` | 現行discovery・置換候補 | tests/ 内の標準discovery | #75 / #80 |

### 保護・削除のゲート

- `srs/contracts.py` が4 JSONを実行時に読む。内容を変更せず package resource として配布し、wheel を別 cwd で検証する。
- `fixtures/phase1_reference.json` の12件、GameLog schema v3、reference fixture schema v1、SRS fixture 契約を維持する。
- `srs/fixtures/` の42 JSONのうち、41件の `*_9x9.json` は一律に runner 対象ではない。`base_minimal_9x9.json`、`normal_minimal_9x9.json`、`resource_minimal_9x9.json`、`rift_n_blocked_9x9.json` は生成テスト用の形式で `fixture_id` を持たず、`run_fixture` は拒否する。他の37件は runner で再生できる。`phase2_reference.json` は別形式として契約を維持する。
- `replay_phase1_reference.py` は現状 `archive/evaluation/phase1_lrs/validate_phase1_spec.py` に依存。#66 / #76 は現役 fixture の schema・負例を切り出す。旧決定CSVや旧仕様 validator の全移植はしない。
- #65: 対象7ファイルと `test_simulate.py` 内の旧 metrics/fuel_metrics CLI 2件は選別対象。現行契約や fixture に必要な保証を移管・比較し、個別根拠が確定するまで削除しない。旧 policy evaluator を現行ゲーム仕様にしない。
- #65 選別の手掛かり: `test_evaluate_policies.py` と `test_fuel_metrics.py`、`srs/test_evaluate_policies.py` は旧 policy/集計/出力と現役に関係し得る状態・経路の assertion が混在する。policy 自体を移植せず、実際のゲーム API が保証する部分だけを現行正本と照合する。`test_validate_phase1_spec.py` の重複 fixture 名・RIFT edge の検証は #66 の現役 validator に必要か対照し、旧決定CSVや findings の書式は履歴専用として扱う候補。`srs/test_validate_phase2_results.py` の fixture 存在・期待値・実再生に必要な検証は現役 fixture テストとの対応を確認し、結果文書形式は履歴候補。generation/movement validator の多数の具体的数値・構造 assertion は旧 JSON の形式検査であり、runtime が実際に消費する項目のみ現行仕様と `srs/contracts.py` に照らし肯定・否定例を再構成する。これらはレビューの入口であり、個別 assertion の分類完了を意味しない。
- #67 / #80: archive/evaluation の Python 19件と obsolete の削除には、実行時・テスト・ツール・文書の逆依存を解消し、現役保証を移管し、履歴参照を固定 SHA にすることが必要。
- #70: 評価結果・CSV・履歴文書は個々の参照と保存価値を要調査。上表は暫定分類で削除判断ではない。
- `display_reference.py` は `test_engine` と `srs.test_engine_movement` の helper を import。既存のテスト間 import を `tests/support/` に集約し、標準 discovery が現役テストを一回のみ収集することを検証する。

## Python 識別子の機械抽出

下記の名前は AST のクラス・関数・メソッドとモジュール直下代入定数候補。`_` は private 候補、それ以外は公開**候補**であり、実際の公開契約を意味しない。ファイル欄の責務・移植先・担当候補を継承する。各行はすべて「移植/分割/統合の要レビュー」（archive は履歴、旧評価は選別保留）である。参照元は同名 `Name` / `Attribute` の存在するファイルであり、誤検出・欠落がある。依存先は関数本体の参照名で、import の名前解決や呼出関係を確定しない。対応仕様・テストは未判定。

### `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 8 | `EXPECTED_SCHEMA_VERSION` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_results.py` | 未判定 |
| 9 | `FIELDNAMES` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py` | 未判定 |
| 19 | `SUBJECTIVE_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 21 | `LogValidationError` | 型 / 公開候補 | 静的同名なし | `ValueError` |
| 24 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `argparse`, `int`, `p` |
| 34 | `req_obj` | 関数 / 公開候補 | 静的同名なし | `Any`, `LogValidationError`, `dict`, `isinstance`, `label`, `str`, `value` |
| 39 | `req_int` | 関数 / 公開候補 | 静的同名なし | `Any`, `LogValidationError`, `bool`, `dict`, `int`, `isinstance`, `key`, `label`, `obj`, `str`, `value` |
| 45 | `req_str` | 関数 / 公開候補 | 静的同名なし | `Any`, `LogValidationError`, `dict`, `isinstance`, `key`, `label`, `obj`, `str`, `value` |
| 51 | `load_row` | 関数 / 公開候補 | 静的同名なし | `EXPECTED_SCHEMA_VERSION`, `FileNotFoundError`, `LogValidationError`, `Path`, `SUBJECTIVE_FIELDS`, `dict`, `exc`, `expected_seed`, `field`, `int`, `json`, `path`, `payload`, `player_id`, `req_int`, `req_obj`, `req_str`, `requested`, `root`, `row`, `schema`, `str`, `summary` |
| 89 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `FIELDNAMES`, `LogValidationError`, `args`, `csv`, `exc`, `f`, `int`, `len`, `load_row`, `parse_args`, `print`, `range`, `rows`, `seed`, `sys`, `writer` |

### `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 14 | `EXPECTED_SCHEMA_VERSION` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_results.py` | 未判定 |
| 15 | `FIELDNAMES` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py` | 未判定 |
| 43 | `OBJECTIVE_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 55 | `SCORE_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 71 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 75 | `reject_replacement_character` | 関数 / 公開候補 | 静的同名なし | `ValidationError`, `label`, `str`, `value` |
| 82 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `argparse`, `argv`, `int`, `list`, `parser`, `str` |
| 107 | `require_mapping` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/run_manual_sessions.py` | `Any`, `ValidationError`, `dict`, `isinstance`, `label`, `str`, `value` |
| 113 | `require_int` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/run_manual_sessions.py` | `Any`, `ValidationError`, `bool`, `dict`, `int`, `isinstance`, `key`, `label`, `mapping`, `str`, `value` |
| 120 | `require_nonempty_string` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValidationError`, `dict`, `isinstance`, `key`, `label`, `mapping`, `str`, `value` |
| 127 | `parse_row_int` | 関数 / 公開候補 | 静的同名なし | `ValidationError`, `ValueError`, `dict`, `exc`, `int`, `key`, `label`, `raw`, `row`, `str` |
| 137 | `load_csv_rows` | 関数 / 公開候補 | 静的同名なし | `FIELDNAMES`, `FileNotFoundError`, `Path`, `ValidationError`, `csv`, `dict`, `exc`, `file`, `list`, `path`, `reader`, `str` |
| 148 | `validate_row_shape` | 関数 / 公開候補 | 静的同名なし | `FIELDNAMES`, `SCORE_FIELDS`, `ValidationError`, `dict`, `expected_seed`, `expected_session_id`, `field`, `int`, `label`, `parse_row_int`, `reject_replacement_character`, `requested_seed`, `row`, `row_index`, `score`, `str` |
| 183 | `load_log_summary` | 関数 / 公開候補 | 静的同名なし | `EXPECTED_SCHEMA_VERSION`, `FileNotFoundError`, `Path`, `ValidationError`, `dict`, `exc`, `expected_seed`, `final_summary`, `int`, `json`, `path`, `payload`, `requested_seed`, `require_int`, `require_mapping`, `require_nonempty_string`, `root`, `schema_version`, `str` |
| 233 | `compare_row_to_log` | 関数 / 公開候補 | 静的同名なし | `OBJECTIVE_FIELDS`, `ValidationError`, `dict`, `field`, `int`, `isinstance`, `label`, `log_summary`, `log_value`, `parse_row_int`, `row`, `row_index`, `row_value`, `str` |
| 254 | `validate_manual_sessions` | 関数 / 公開候補 | 静的同名なし | `Path`, `ValidationError`, `compare_row_to_log`, `csv_path`, `enumerate`, `expected_seed`, `expected_seeds`, `index`, `int`, `len`, `list`, `load_csv_rows`, `load_log_summary`, `log_path`, `log_summary`, `range`, `row`, `rows`, `seed_end`, `seed_start`, `validate_row_shape`, `zip` |
| 278 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `ValidationError`, `args`, `argv`, `exc`, `int`, `list`, `parse_args`, `print`, `row_count`, `str`, `sys`, `validate_manual_sessions` |

### `archive/evaluation/manual_sessions/run_manual_sessions.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 29 | `EXPECTED_SCHEMA_VERSION` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_results.py` | 未判定 |
| 31 | `FIELDNAMES` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py` | 未判定 |
| 60 | `SCORE_QUESTIONS` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/test_run_manual_sessions.py` | 未判定 |
| 111 | `NOTE_QUESTIONS` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/test_run_manual_sessions.py` | 未判定 |
| 120 | `SessionError` | 型 / 公開候補 | 静的同名なし | `RuntimeError` |
| 124 | `sanitize_text` | 関数 / 公開候補 | 静的同名なし | `UnicodeEncodeError`, `repaired`, `str`, `value` |
| 142 | `sanitize_row` | 関数 / 公開候補 | 静的同名なし | `dict`, `int`, `isinstance`, `key`, `row`, `sanitize_text`, `str`, `value` |
| 151 | `feedback_path_for` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/test_run_manual_sessions.py` | `Path`, `log_path` |
| 155 | `save_feedback` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/test_run_manual_sessions.py` | `Path`, `answers`, `dict`, `int`, `json`, `key`, `path`, `payload`, `sanitize_text`, `seed`, `str`, `temporary`, `value` |
| 176 | `load_feedback` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/test_run_manual_sessions.py` | `Path`, `answers`, `dict`, `int`, `isinstance`, `json`, `key`, `path`, `payload`, `sanitize_text`, `seed`, `str`, `value` |
| 196 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `argparse`, `int`, `parser`, `sys` |
| 243 | `load_existing_rows` | 関数 / 公開候補 | 静的同名なし | `FIELDNAMES`, `Path`, `SessionError`, `TypeError`, `ValueError`, `csv`, `dict`, `exc`, `file`, `int`, `path`, `reader`, `row`, `rows`, `seed`, `str` |
| 270 | `row_is_complete` | 関数 / 公開候補 | 静的同名なし | `SCORE_QUESTIONS`, `all`, `bool`, `dict`, `key`, `required`, `row`, `str` |
| 277 | `write_rows` | 関数 / 公開候補 | 静的同名なし | `FIELDNAMES`, `Path`, `csv`, `dict`, `file`, `int`, `path`, `rows_by_seed`, `sanitize_row`, `seed`, `sorted`, `str`, `temporary`, `writer` |
| 293 | `run_game` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/test_run_manual_sessions.py` | `Path`, `SessionError`, `command`, `completed`, `int`, `log_path`, `play_script`, `print`, `python_executable`, `seed`, `str`, `subprocess` |
| 332 | `require_mapping` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py` | `Any`, `SessionError`, `dict`, `isinstance`, `label`, `str`, `value` |
| 338 | `require_int` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py` | `Any`, `SessionError`, `bool`, `dict`, `int`, `isinstance`, `key`, `label`, `mapping`, `str`, `value` |
| 345 | `require_str` | 関数 / 公開候補 | 静的同名なし | `Any`, `SessionError`, `dict`, `isinstance`, `key`, `label`, `mapping`, `str`, `value` |
| 352 | `load_objective_values` | 関数 / 公開候補 | 静的同名なし | `EXPECTED_SCHEMA_VERSION`, `Path`, `SessionError`, `dict`, `exc`, `expected_seed`, `final_summary`, `int`, `json`, `log_path`, `payload`, `requested_seed`, `require_int`, `require_mapping`, `require_str`, `root`, `schema_version`, `str` |
| 437 | `prompt_score` | 関数 / 公開候補 | 静的同名なし | `input`, `label`, `print`, `raw`, `str` |
| 450 | `prompt_nonempty` | 関数 / 公開候補 | 静的同名なし | `input`, `label`, `print`, `sanitize_text`, `str`, `value` |
| 458 | `collect_subjective_values` | 関数 / 公開候補 | 静的同名なし | `NOTE_QUESTIONS`, `Path`, `SCORE_QUESTIONS`, `answer`, `answers`, `dict`, `enumerate`, `feedback_path`, `index`, `int`, `key`, `list`, `load_feedback`, `note_answers`, `print`, `prompt_nonempty`, `prompt_score`, `question`, `save_feedback`, `seed`, `str`, `subjective` |
| 505 | `build_row` | 関数 / 公開候補 | 静的同名なし | `FIELDNAMES`, `Path`, `SessionError`, `dict`, `int`, `log_path`, `missing`, `name`, `objective`, `player_id`, `row`, `seed`, `str`, `subjective` |
| 528 | `confirm` | 関数 / 公開候補 | 静的同名なし | `answer`, `bool`, `input`, `print`, `prompt`, `str` |
| 538 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `KeyboardInterrupt`, `OSError`, `SessionError`, `args`, `build_row`, `collect_subjective_values`, `confirm`, `dict`, `exc`, `existing`, `feedback_path`, `feedback_path_for`, `int`, `key`, `load_existing_rows`, `load_objective_values`, `log_path`, `objective`, `parse_args`, `print`, `range`, `redo_seeds`, `reuse_existing_log`, `row`, `row_is_complete`, `rows`, `run_game`, `seed`, `seeds`, `set`, `str`, `subjective`, `sys`, `value`, `write_rows` |

### `archive/evaluation/manual_sessions/test_run_manual_sessions.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 14 | `make_log` | 関数 / 公開候補 | 静的同名なし | `Path`, `effective_seed`, `int`, `json`, `log_path`, `payload`, `requested_seed` |
| 44 | `complete_answers` | 関数 / 公開候補 | 静的同名なし | `answers`, `dict`, `enumerate`, `index`, `key`, `run_manual_sessions`, `str` |
| 51 | `RunManualSessionsTests` | 型 / 公開候補 | 静的同名なし | `Path`, `answers`, `argparse`, `args`, `complete_answers`, `csv`, `enumerate`, `exit_code`, `feedback_path`, `file`, `index`, `json`, `len`, `list`, `loaded`, `log_dir`, `log_path`, `make_log`, `output_path`, `patch`, `payload`, `question`, `root`, `rows`, `run_game`, `run_manual_sessions`, `self`, `tempfile`, `tmp_dir`, `unittest` |
| 52 | `RunManualSessionsTests.test_save_feedback_and_load_feedback_round_trip_partial_answers` | メソッド / 公開候補 | 静的同名なし | `Path`, `answers`, `feedback_path`, `loaded`, `run_manual_sessions`, `self`, `tempfile`, `tmp_dir` |
| 65 | `RunManualSessionsTests.test_save_feedback_replaces_unpaired_surrogate_for_utf8_safety` | メソッド / 公開候補 | 静的同名なし | `Path`, `answers`, `feedback_path`, `json`, `payload`, `run_manual_sessions`, `self`, `tempfile`, `tmp_dir` |
| 77 | `RunManualSessionsTests.test_main_reuses_existing_log_and_saved_feedback_without_replaying` | メソッド / 公開候補 | 静的同名なし | `Path`, `argparse`, `args`, `complete_answers`, `csv`, `enumerate`, `exit_code`, `feedback_path`, `file`, `index`, `len`, `list`, `log_dir`, `log_path`, `make_log`, `output_path`, `patch`, `question`, `root`, `rows`, `run_game`, `run_manual_sessions`, `self`, `tempfile`, `tmp_dir` |

### `archive/evaluation/phase1_lrs/evaluate_policies.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 26 | `POLICY_GOAL_GREEDY` | 代入・定数候補 / 公開候補 | `test_evaluate_policies.py` | 未判定 |
| 27 | `POLICY_SUPPLY_AWARE` | 代入・定数候補 / 公開候補 | `test_evaluate_policies.py` | 未判定 |
| 28 | `POLICY_ORDER` | 代入・定数候補 / 公開候補 | `test_evaluate_policies.py` | 未判定 |
| 29 | `DIRECTION_ORDER` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py` | 未判定 |
| 31 | `CSV_FIELDNAMES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 50 | `SUMMARY_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 93 | `PolicyView` | 型 / 公開候補 | `test_evaluate_policies.py` | `dataclass`, `dict`, `int`, `set`, `simulate`, `str` |
| 103 | `PolicyRun` | 型 / 公開候補 | `test_evaluate_policies.py` | `CSV_FIELDNAMES`, `dataclass`, `dict`, `format_csv_value`, `getattr`, `int`, `key`, `self`, `str` |
| 121 | `PolicyRun.to_csv_row` | メソッド / 公開候補 | `test_evaluate_policies.py` | `CSV_FIELDNAMES`, `dict`, `format_csv_value`, `getattr`, `key`, `self`, `str` |
| 128 | `format_csv_value` | 関数 / 公開候補 | 静的同名なし | `object`, `str`, `value` |
| 134 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `argparse`, `argv`, `int`, `list`, `parser`, `str` |
| 156 | `validate_seed_range` | 関数 / 公開候補 | 静的同名なし | `ValueError`, `int`, `seed_end`, `seed_start` |
| 161 | `validate_schema_version` | 関数 / 公開候補 | 静的同名なし | `ValueError`, `engine` |
| 166 | `policy_view_from_state` | 関数 / 公開候補 | 静的同名なし | `PolicyView`, `dict`, `engine`, `set`, `state` |
| 177 | `choose_goal_greedy_action` | 関数 / 公開候補 | `test_evaluate_policies.py` | `PolicyView`, `choose_step_toward_target`, `str`, `view` |
| 181 | `choose_supply_aware_action` | 関数 / 公開候補 | `test_evaluate_policies.py` | `PolicyView`, `choose_goal_greedy_action`, `choose_step_toward_target`, `choose_supply_target`, `str`, `target`, `view` |
| 189 | `choose_supply_target` | 関数 / 公開候補 | 静的同名なし | `PolicyView`, `candidates`, `engine`, `int`, `item`, `list`, `manhattan_distance`, `min`, `position`, `simulate`, `symbol`, `tuple`, `view` |
| 202 | `choose_step_toward_target` | 関数 / 公開候補 | 静的同名なし | `DIRECTION_ORDER`, `PolicyView`, `attempted`, `candidates`, `direction`, `edge`, `engine`, `enumerate`, `index`, `int`, `list`, `manhattan_distance`, `min`, `simulate`, `str`, `target`, `tuple`, `view` |
| 217 | `manhattan_distance` | 関数 / 公開候補 | 静的同名なし | `abs`, `int`, `left`, `right`, `simulate` |
| 221 | `evaluate_policy_run` | 関数 / 公開候補 | `test_evaluate_policies.py` | `PolicyRun`, `action`, `after_key`, `before_key`, `build_policy_run`, `engine`, `int`, `max_turns`, `policy`, `policy_fn`, `policy_view_from_state`, `progress_key_for_state`, `requested_seed`, `resolve_policy`, `settings`, `simulate`, `state`, `str`, `view` |
| 267 | `build_policy_run` | 関数 / 公開候補 | 静的同名なし | `PolicyRun`, `engine`, `int`, `len`, `max`, `outcome`, `policy`, `requested_seed`, `state`, `str` |
| 293 | `progress_key_for_state` | 関数 / 公開候補 | 静的同名なし | `engine`, `object`, `sorted`, `state`, `tuple` |
| 311 | `resolve_policy` | 関数 / 公開候補 | 静的同名なし | `Callable`, `POLICY_GOAL_GREEDY`, `POLICY_SUPPLY_AWARE`, `PolicyView`, `ValueError`, `choose_goal_greedy_action`, `choose_supply_aware_action`, `policy`, `str` |
| 319 | `evaluate_policy_range` | 関数 / 公開候補 | 静的同名なし | `POLICY_ORDER`, `PolicyRun`, `engine`, `evaluate_policy_run`, `int`, `list`, `max_turns`, `policy`, `range`, `requested_seed`, `runs`, `seed_end`, `seed_start`, `settings`, `validate_schema_version`, `validate_seed_range` |
| 335 | `summarize_policy_runs` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/test_evaluate_policies.py`, `test_evaluate_policies.py` | `PolicyRun`, `SUMMARY_FIELDS`, `ValueError`, `at_least`, `count_outcome`, `count_runs`, `dict`, `distribution_counts`, `field`, `len`, `list`, `max`, `max_reroll_count`, `median_or_none`, `object`, `outcome_counts`, `p90_or_none`, `policies`, `policy_runs`, `positive`, `ratio`, `reroll_distribution`, `rift_attempt_distribution`, `run`, `str`, `summary`, `total_runs`, `turn_counts`, `win_remaining_fuel`, `zero` |
| 409 | `count_outcome` | 関数 / 公開候補 | 静的同名なし | `PolicyRun`, `int`, `list`, `outcome`, `policy_runs`, `run`, `str`, `sum` |
| 413 | `count_runs` | 関数 / 公開候補 | 静的同名なし | `Callable`, `PolicyRun`, `bool`, `int`, `list`, `policy_runs`, `predicate`, `run`, `sum` |
| 417 | `ratio` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py` | `count`, `float`, `int`, `total` |
| 421 | `median_or_none` | 関数 / 公開候補 | 静的同名なし | `float`, `int`, `list`, `series`, `sorted`, `statistics` |
| 427 | `p90_or_none` | 関数 / 公開候補 | 静的同名なし | `int`, `list`, `metrics`, `series`, `sorted` |
| 433 | `distribution_counts` | 関数 / 公開候補 | 静的同名なし | `counts`, `dict`, `int`, `key`, `series`, `sorted`, `str`, `value` |
| 443 | `positive` | 関数 / 公開候補 | 静的同名なし | `bool`, `int`, `value` |
| 447 | `zero` | 関数 / 公開候補 | 静的同名なし | `bool`, `int`, `value` |
| 451 | `at_least` | 関数 / 公開候補 | 静的同名なし | `bool`, `int`, `threshold`, `value` |
| 455 | `build_summary_document` | 関数 / 公開候補 | `test_evaluate_policies.py` | `POLICY_ORDER`, `PolicyRun`, `by_policy`, `dict`, `engine`, `int`, `list`, `max_turns`, `object`, `policy`, `policy_runs`, `run`, `seed_end`, `seed_start`, `str`, `summarize_policy_runs` |
| 478 | `write_policy_runs_csv` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/test_evaluate_policies.py` | `CSV_FIELDNAMES`, `Path`, `PolicyRun`, `csv`, `file`, `list`, `ordered_runs`, `output_path`, `policy_runs`, `run`, `sorted`, `writer` |
| 487 | `write_summary_json` | 関数 / 公開候補 | 静的同名なし | `Path`, `dict`, `json`, `object`, `payload`, `str`, `summary_path` |
| 492 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `ValueError`, `args`, `argv`, `build_summary_document`, `evaluate_policy_range`, `exc`, `int`, `list`, `parse_args`, `policy_runs`, `print`, `str`, `summary`, `sys`, `write_policy_runs_csv`, `write_summary_json` |

### `archive/evaluation/phase1_lrs/fuel_metrics.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 21 | `FuelMetricConfiguration` | 型 / 公開候補 | `test_fuel_metrics.py` | `dataclass`, `float`, `int` |
| 30 | `SeedFuelMetrics` | 型 / 公開候補 | `test_fuel_metrics.py` | `bool`, `dataclass`, `int` |
| 51 | `FuelMetricSummary` | 型 / 公開候補 | `test_fuel_metrics.py` | `FuelMetricConfiguration`, `dataclass`, `float`, `int`, `metrics` |
| 90 | `InitialFuelDelta` | 型 / 公開候補 | 静的同名なし | `FuelMetricSummary`, `dataclass`, `float` |
| 99 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `argparse`, `int`, `parser` |
| 146 | `validate_seed_start` | 関数 / 公開候補 | 静的同名なし | `ValueError`, `int`, `seed_start` |
| 151 | `validate_seed_count` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py` | `ValueError`, `int`, `seed_count` |
| 156 | `parse_csv_ints` | 関数 / 公開候補 | `test_fuel_metrics.py` | `ValueError`, `exc`, `int`, `list`, `name`, `parse_csv_values`, `parsed`, `raw`, `str`, `value`, `values` |
| 167 | `parse_csv_floats` | 関数 / 公開候補 | `test_fuel_metrics.py` | `ValueError`, `exc`, `float`, `list`, `name`, `parse_csv_values`, `parsed`, `raw`, `str`, `value`, `values` |
| 178 | `parse_csv_values` | 関数 / 公開候補 | 静的同名なし | `ValueError`, `any`, `list`, `name`, `part`, `raw`, `str`, `value`, `values` |
| 185 | `build_configurations` | 関数 / 公開候補 | `test_fuel_metrics.py` | `FuelMetricConfiguration`, `base_supplies`, `base_supply`, `float`, `initial_fuel`, `initial_fuels`, `int`, `list`, `resource_count`, `resource_counts`, `resource_supply`, `rift_densities`, `rift_density`, `set`, `simulate`, `sorted` |
| 218 | `seed_range` | 関数 / 公開候補 | `test_fuel_metrics.py` | `int`, `range`, `seed_count`, `seed_start`, `validate_seed_count`, `validate_seed_start` |
| 224 | `derive_seed_metrics` | 関数 / 公開候補 | `test_fuel_metrics.py` | `SeedFuelMetrics`, `analysis`, `base_only_rescue`, `both_supply_options`, `fuel_feasible_any`, `int`, `rescued_by_base`, `rescued_by_resource`, `resource_only_rescue`, `seed`, `simulate`, `still_infeasible` |
| 257 | `collect_seed_metrics` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py`, `test_fuel_metrics.py` | `FuelMetricConfiguration`, `SeedFuelMetrics`, `analysis`, `cache_key`, `collected`, `configuration`, `configurations`, `derive_seed_metrics`, `dict`, `float`, `galactic_map`, `int`, `list`, `map_cache`, `seed`, `seed_count`, `seed_range`, `seed_start`, `seeds`, `simulate`, `tuple` |
| 284 | `summarize_configuration` | 関数 / 公開候補 | `test_fuel_metrics.py` | `FuelMetricConfiguration`, `FuelMetricSummary`, `SeedFuelMetrics`, `ValueError`, `any_feasible_count`, `any_feasible_ratio_delta_vs_r0`, `base_only_rescue_count`, `both_supply_options_count`, `configuration`, `count_true`, `direct_failure_count`, `direct_feasible_count`, `entry`, `float`, `int`, `len`, `list`, `metrics`, `ratio_or_none`, `rescued_by_base_count`, `rescued_by_resource_count`, `rescued_count`, `resource_only_rescue_count`, `seed_count`, `seed_metrics`, `seed_start`, `still_infeasible_count`, `still_infeasible_ratio_delta_vs_r0`, `total_runs`, `via_base_feasible_count`, `via_resource_feasible_count` |
| 355 | `summarize_configurations` | 関数 / 公開候補 | `test_fuel_metrics.py` | `FuelMetricConfiguration`, `FuelMetricSummary`, `SeedFuelMetrics`, `ValueError`, `base_summary`, `baseline_any_ratio`, `baseline_key`, `baseline_ratios`, `baseline_still_ratio`, `collected`, `configuration`, `dict`, `finalized`, `float`, `int`, `list`, `replace`, `seed_count`, `seed_start`, `sorted`, `summaries_without_delta`, `summarize_configuration`, `summary`, `tuple` |
| 395 | `count_true` | 関数 / 公開候補 | 静的同名なし | `SeedFuelMetrics`, `entry`, `field_name`, `getattr`, `int`, `list`, `seed_metrics`, `str`, `sum` |
| 399 | `ratio_or_none` | 関数 / 公開候補 | 静的同名なし | `denominator`, `float`, `int`, `numerator` |
| 405 | `format_ratio` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py` | `float`, `str`, `value` |
| 411 | `summary_to_row` | 関数 / 公開候補 | 静的同名なし | `FuelMetricSummary`, `configuration`, `dict`, `distribution_row`, `float`, `int`, `optional_number`, `row`, `str`, `summary` |
| 457 | `distribution_row` | 関数 / 公開候補 | 静的同名なし | `dict`, `float`, `int`, `metrics`, `optional_number`, `prefix`, `stats`, `str` |
| 468 | `optional_number` | 関数 / 公開候補 | 静的同名なし | `float`, `int`, `str`, `value` |
| 474 | `write_csv` | 関数 / 公開候補 | `test_fuel_metrics.py` | `FuelMetricSummary`, `Path`, `csv`, `fieldnames`, `handle`, `list`, `path`, `rows`, `summaries`, `summary`, `summary_to_row`, `writer` |
| 484 | `format_text_summary` | 関数 / 公開候補 | 静的同名なし | `FuelMetricSummary`, `format_ratio`, `lines`, `list`, `metrics`, `str`, `summaries`, `summary` |
| 519 | `build_initial_fuel_deltas` | 関数 / 公開候補 | `test_fuel_metrics.py` | `FuelMetricSummary`, `InitialFuelDelta`, `deltas`, `grouped_summaries`, `list`, `previous_summary`, `summary` |
| 547 | `group_summaries` | 関数 / 公開候補 | 静的同名なし | `FuelMetricSummary`, `dict`, `float`, `grouped`, `grouped_summaries`, `int`, `key`, `key_fn`, `list`, `sorted`, `summaries`, `summary`, `tuple` |
| 561 | `format_initial_fuel_sections` | 関数 / 公開候補 | 静的同名なし | `FuelMetricSummary`, `base_supply`, `build_initial_fuel_deltas`, `delta`, `format_ratio`, `group_summaries`, `grouped`, `grouped_summaries`, `lines`, `list`, `resource_count`, `rift_density`, `str`, `summaries`, `summary` |
| 605 | `format_base_supply_sections` | 関数 / 公開候補 | 静的同名なし | `FuelMetricSummary`, `format_ratio`, `group_summaries`, `grouped`, `grouped_summaries`, `initial_fuel`, `lines`, `list`, `metrics`, `resource_count`, `rift_density`, `str`, `summaries`, `summary` |
| 647 | `format_resource_count_sections` | 関数 / 公開候補 | 静的同名なし | `FuelMetricSummary`, `base_supply`, `format_ratio`, `group_summaries`, `grouped`, `grouped_summaries`, `initial_fuel`, `lines`, `list`, `metrics`, `rift_density`, `str`, `summaries`, `summary` |
| 688 | `format_markdown_report` | 関数 / 公開候補 | `test_fuel_metrics.py` | `FuelMetricSummary`, `command`, `format_base_supply_sections`, `format_configuration_block`, `format_initial_fuel_sections`, `format_resource_count_sections`, `format_text_summary`, `lines`, `list`, `str`, `summaries`, `summary` |
| 723 | `format_configuration_block` | 関数 / 公開候補 | 静的同名なし | `FuelMetricSummary`, `configuration`, `format_distribution_block`, `format_ratio`, `list`, `str`, `summary` |
| 755 | `format_distribution_block` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py` | `list`, `metrics`, `name`, `stats`, `str` |
| 767 | `build_reproduction_command` | 関数 / 公開候補 | `test_fuel_metrics.py` | `argparse`, `args`, `parts`, `str` |
| 785 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `SystemExit`, `ValueError`, `args`, `base_supplies`, `build_configurations`, `build_reproduction_command`, `collect_seed_metrics`, `collected`, `configurations`, `exc`, `format_markdown_report`, `format_text_summary`, `initial_fuels`, `int`, `parse_args`, `parse_csv_floats`, `parse_csv_ints`, `print`, `reproduction_command`, `resource_counts`, `rift_densities`, `summaries`, `summarize_configurations`, `write_csv` |

### `archive/evaluation/phase1_lrs/metrics.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 21 | `SeedMetrics` | 型 / 公開候補 | 静的同名なし | `bool`, `dataclass`, `int`, `str` |
| 31 | `DistributionStats` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py`, `test_fuel_metrics.py` | `dataclass`, `float`, `int` |
| 41 | `BatchSummary` | 型 / 公開候補 | 静的同名なし | `DistributionStats`, `dataclass`, `dict`, `float`, `int`, `str` |
| 58 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `argparse`, `float`, `int`, `parser`, `simulate` |
| 77 | `validate_seed_count` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py` | `ValueError`, `int`, `seed_count` |
| 82 | `percentile_nearest_rank` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/srs/evaluate_policies.py` | `ValueError`, `float`, `int`, `len`, `list`, `math`, `percentile`, `rank`, `series`, `sorted` |
| 91 | `build_distribution_stats` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py` | `DistributionStats`, `excluded_count`, `int`, `len`, `list`, `percentile_nearest_rank`, `present_values`, `series`, `sorted`, `statistics`, `value` |
| 113 | `collect_seed_metrics` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py`, `test_fuel_metrics.py` | `SeedMetrics`, `analysis`, `collected`, `float`, `galactic_map`, `int`, `list`, `range`, `resource_count`, `rift_density`, `seed`, `seed_count`, `seed_start`, `simulate`, `validate_seed_count` |
| 135 | `summarize_seed_metrics` | 関数 / 公開候補 | 静的同名なし | `BatchSummary`, `Counter`, `SeedMetrics`, `ValueError`, `advantage_counter`, `advantage_counts`, `advantage_ratios`, `build_distribution_stats`, `classify_advantage`, `cost_stats`, `count`, `float`, `int`, `label`, `len`, `list`, `mandatory_count`, `metric`, `resource_count`, `rift_density`, `seed_count`, `seed_metrics`, `seed_start`, `simulate`, `step_stats`, `sum`, `validate_seed_count`, `verdict`, `verdict_counter`, `verdict_counts`, `verdict_ratios` |
| 189 | `classify_advantage` | 関数 / 公開候補 | 静的同名なし | `int`, `str`, `value` |
| 199 | `format_ratio` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py` | `float`, `ratio`, `str` |
| 203 | `format_number` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py` | `float`, `int`, `isinstance`, `str`, `value` |
| 211 | `format_distribution_block` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py` | `DistributionStats`, `format_number`, `list`, `name`, `stats`, `str` |
| 223 | `format_summary` | 関数 / 公開候補 | 静的同名なし | `BatchSummary`, `format_distribution_block`, `format_ratio`, `label`, `lines`, `simulate`, `str`, `summary`, `verdict` |
| 262 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `SystemExit`, `ValueError`, `args`, `collect_seed_metrics`, `exc`, `format_summary`, `int`, `parse_args`, `print`, `seed_metrics`, `summarize_seed_metrics`, `summary` |

### `archive/evaluation/phase1_lrs/play.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 17 | `ABORTED_BY_USER` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 18 | `KNOWN_TERRAIN_SYMBOLS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 19 | `DIRECTION_ORDER` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py` | 未判定 |
| 22 | `CliArgumentParser` | 型 / 公開候補 | `integrated_play.py` | `TextIO`, `argparse`, `kwargs`, `message`, `object`, `self`, `stderr`, `str`, `super` |
| 23 | `CliArgumentParser.__init__` | メソッド / private候補 | `engine.py`, `integrated_play.py` | `TextIO`, `kwargs`, `object`, `self`, `stderr`, `super` |
| 27 | `CliArgumentParser._print_message` | メソッド / private候補 | `integrated_play.py` | `TextIO`, `message`, `self`, `str`, `super` |
| 31 | `build_parser` | 関数 / 公開候補 | `integrated_play.py` | `CliArgumentParser`, `Path`, `TextIO`, `argparse`, `int`, `parser`, `stderr` |
| 45 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Sequence`, `SystemExit`, `TextIO`, `any`, `argparse`, `argument`, `argv`, `build_parser`, `parser`, `stderr`, `str` |
| 55 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `Sequence`, `SystemExit`, `TextIO`, `args`, `argv`, `build_generation_error_log`, `build_session_log`, `effective_argv`, `effective_stderr`, `effective_stdin`, `effective_stdout`, `engine`, `event`, `events`, `exc`, `initial_state`, `int`, `isinstance`, `line`, `list`, `parse_args`, `print_generation_error`, `render_event`, `render_state`, `state`, `stderr`, `stdin`, `stdout`, `str`, `sys`, `write_json_log` |
| 103 | `render_state` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py` | `CompactHudContext`, `TextIO`, `engine`, `format_blocked_directions`, `format_last_supply_status`, `format_position`, `format_status`, `format_used_resources`, `output`, `render_compact_hud`, `render_lrs_border_light_map`, `state` |
| 122 | `board_lines` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py` | `display_symbol`, `engine`, `list`, `range`, `rows`, `simulate`, `state`, `str`, `symbols`, `x`, `y` |
| 130 | `display_symbol` | 関数 / 公開候補 | 静的同名なし | `KNOWN_TERRAIN_SYMBOLS`, `engine`, `position`, `simulate`, `state`, `str`, `symbol` |
| 143 | `render_event` | 関数 / 公開候補 | 静的同名なし | `TextIO`, `engine`, `event`, `format_event_messages`, `line`, `output`, `state` |
| 150 | `format_event_messages` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py` | `engine`, `event`, `event_format`, `format_position`, `format_supply_message`, `list`, `messages`, `state`, `str`, `supply_message` |
| 171 | `format_supply_message` | 関数 / 公開候補 | 静的同名なし | `ValueError`, `engine`, `event`, `format_position`, `fuel_after`, `source`, `state`, `str` |
| 202 | `direction_for_event` | 関数 / 公開候補 | 静的同名なし | `KeyError`, `ValueError`, `delta_map`, `dx`, `dy`, `engine`, `event`, `exc`, `str` |
| 219 | `format_position` | 関数 / 公開候補 | `simulate.py` | `position`, `simulate`, `str` |
| 223 | `format_status` | 関数 / 公開候補 | 静的同名なし | `ValueError`, `engine`, `status`, `str` |
| 233 | `format_last_supply_status` | 関数 / 公開候補 | 静的同名なし | `engine`, `format_supply_source`, `state`, `str` |
| 239 | `format_supply_source` | 関数 / 公開候補 | 静的同名なし | `engine`, `format_position`, `source`, `str` |
| 243 | `format_used_resources` | 関数 / 公開候補 | 静的同名なし | `engine`, `format_position`, `position`, `sorted`, `state`, `str` |
| 249 | `format_blocked_directions` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py` | `DIRECTION_ORDER`, `blocked`, `delta`, `direction`, `edge`, `engine`, `list`, `neighbor`, `simulate`, `state`, `str` |
| 262 | `build_generation_error_log` | 関数 / 公開候補 | 静的同名なし | `engine`, `exc`, `int`, `requested_seed` |
| 278 | `build_session_log` | 関数 / 公開候補 | 静的同名なし | `ABORTED_BY_USER`, `dict`, `engine`, `events`, `final_outcome`, `initial_state`, `int`, `list`, `object`, `requested_seed`, `state`, `str` |
| 298 | `print_generation_error` | 関数 / 公開候補 | 静的同名なし | `TextIO`, `engine`, `exc`, `last_candidate_seed`, `output`, `str` |
| 310 | `write_json_log` | 関数 / 公開候補 | 静的同名なし | `Path`, `engine`, `log`, `path` |

### `archive/evaluation/phase1_lrs/test_play.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 19 | `PlayCliTests` | 型 / 公開候補 | 静的同名なし | `Path`, `__file__`, `actual_map`, `argv`, `base_event`, `base_state`, `blocked_edge`, `blocked_event`, `cells`, `create_game`, `engine`, `exit_code`, `filled_cells`, `first`, `goal_state`, `insufficient_event`, `insufficient_state`, `int`, `io`, `json`, `known_event`, `list`, `log_path`, `make_actual_map`, `make_state`, `patch`, `payload`, `play`, `rendered`, `resource_event`, `resource_state`, `result`, `rift_state`, `second`, `self`, `simulate`, `start_state`, `state`, `stderr`, `stdin_text`, `stdout`, `str`, `subprocess`, `tempfile`, `tmp_dir`, `tuple`, `unittest` |
| 20 | `PlayCliTests.test_script_entrypoint_starts_with_seed_42` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `result`, `self`, `subprocess` |
| 34 | `PlayCliTests.run_cli` | メソッド / 公開候補 | `test_integrated_play.py` | `argv`, `exit_code`, `int`, `io`, `list`, `play`, `stderr`, `stdin_text`, `stdout`, `str`, `tuple` |
| 49 | `PlayCliTests.test_missing_seed_prints_help_without_starting_game` | メソッド / 公開候補 | 静的同名なし | `create_game`, `engine`, `exit_code`, `patch`, `self`, `stderr`, `stdout` |
| 58 | `PlayCliTests.test_invalid_seed_does_not_start_game` | メソッド / 公開候補 | 静的同名なし | `create_game`, `engine`, `exit_code`, `patch`, `self`, `stderr`, `stdout` |
| 67 | `PlayCliTests.test_seed_equals_syntax_is_accepted` | メソッド / 公開候補 | 静的同名なし | `exit_code`, `self`, `stderr`, `stdout` |
| 74 | `PlayCliTests.test_quit_command_exits_without_changing_state` | メソッド / 公開候補 | 静的同名なし | `exit_code`, `self`, `stdout` |
| 83 | `PlayCliTests.test_eof_exits_without_changing_state` | メソッド / 公開候補 | 静的同名なし | `exit_code`, `self`, `stdout` |
| 91 | `PlayCliTests.test_lowercase_and_surrounding_whitespace_are_accepted` | メソッド / 公開候補 | 静的同名なし | `exit_code`, `self`, `stdout` |
| 98 | `PlayCliTests.test_invalid_input_leaves_state_unchanged` | メソッド / 公開候補 | 静的同名なし | `exit_code`, `self`, `stdout` |
| 106 | `PlayCliTests.test_renderer_hides_unknown_cells_bases_resources_and_terrain` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `cells`, `filled_cells`, `make_actual_map`, `make_state`, `play`, `rendered`, `self`, `state` |
| 117 | `PlayCliTests.test_goal_is_visible_from_start_and_player_has_priority` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `cells`, `filled_cells`, `goal_state`, `make_actual_map`, `make_state`, `play`, `self`, `simulate`, `start_state` |
| 131 | `PlayCliTests.test_blocked_line_uses_known_adjacent_rifts` | メソッド / 公開候補 | 静的同名なし | `blocked_edge`, `engine`, `filled_cells`, `make_actual_map`, `make_state`, `play`, `self`, `simulate`, `state` |
| 140 | `PlayCliTests.test_turn_messages_cover_outcomes` | メソッド / 公開候補 | 静的同名なし | `blocked_edge`, `blocked_event`, `cells`, `engine`, `filled_cells`, `insufficient_event`, `insufficient_state`, `known_event`, `make_actual_map`, `make_state`, `play`, `rift_state`, `self`, `simulate` |
| 167 | `PlayCliTests.test_turn_messages_cover_supply_results` | メソッド / 公開候補 | 静的同名なし | `base_event`, `base_state`, `engine`, `filled_cells`, `make_actual_map`, `make_state`, `play`, `resource_event`, `resource_state`, `self` |
| 191 | `PlayCliTests.test_generation_error_is_reported_separately` | メソッド / 公開候補 | 静的同名なし | `engine`, `exit_code`, `patch`, `self`, `stderr`, `stdout` |
| 212 | `PlayCliTests.test_same_seed_and_input_produce_same_output` | メソッド / 公開候補 | 静的同名なし | `first`, `second`, `self` |
| 218 | `PlayCliTests.test_json_log_writes_schema_version_3` | メソッド / 公開候補 | 静的同名なし | `Path`, `engine`, `exit_code`, `json`, `log_path`, `payload`, `self`, `stderr`, `stdout`, `str`, `tempfile`, `tmp_dir` |
| 236 | `PlayCliTests.test_state_panel_uses_fixed_supply_fields` | メソッド / 公開候補 | 静的同名なし | `engine`, `filled_cells`, `io`, `make_actual_map`, `make_state`, `play`, `rendered`, `self`, `state`, `stdout` |
| 252 | `PlayCliTests.test_render_state_uses_border_light_map` | メソッド / 公開候補 | 静的同名なし | `filled_cells`, `io`, `make_actual_map`, `make_state`, `play`, `rendered`, `self`, `state`, `stdout` |
| 263 | `PlayCliTests.test_render_state_includes_hud_after_map_and_keeps_legacy_lines` | メソッド / 公開候補 | 静的同名なし | `filled_cells`, `io`, `make_actual_map`, `make_state`, `play`, `rendered`, `self`, `state`, `stdout` |

### `archive/evaluation/phase1_lrs/validate_phase1_spec.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 14 | `DECISION_FIELDS` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_decisions.py`, `test_validate_phase1_spec.py` | 未判定 |
| 26 | `VALID_STATUSES` | 代入・定数候補 / 公開候補 | `srs/run_manual_eval.py` | 未判定 |
| 27 | `EXPECTED_FINDINGS` | 代入・定数候補 / 公開候補 | `test_validate_phase1_spec.py` | 未判定 |
| 28 | `REQUIRED_FIXTURES` | 代入・定数候補 / 公開候補 | `srs/test_fixtures.py`, `test_validate_phase1_spec.py` | 未判定 |
| 42 | `ISSUE_PATTERN` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_decisions.py` | 未判定 |
| 43 | `DECISION_ID_PATTERN` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 44 | `POSITION_KEYS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 47 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 51 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `__doc__`, `argparse`, `argv`, `list`, `parser`, `str` |
| 59 | `load_decisions` | 関数 / 公開候補 | 静的同名なし | `DECISION_FIELDS`, `FileNotFoundError`, `Path`, `ValidationError`, `csv`, `dict`, `exc`, `file`, `list`, `path`, `reader`, `rows`, `str` |
| 73 | `split_semicolon` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py` | `item`, `set`, `str`, `value` |
| 77 | `validate_decisions` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_decisions.py`, `test_validate_phase1_spec.py` | `DECISION_FIELDS`, `EXPECTED_FINDINGS`, `ISSUE_PATTERN`, `Path`, `VALID_STATUSES`, `ValidationError`, `blocked`, `decision_id`, `decision_ids`, `deferred_issue`, `enumerate`, `field`, `finding_id`, `findings`, `index`, `label`, `list`, `load_decisions`, `missing`, `path`, `row`, `rows`, `set`, `sorted`, `split_semicolon`, `status`, `str` |
| 118 | `require_object` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValidationError`, `dict`, `isinstance`, `label`, `str`, `value` |
| 124 | `validate_position` | 関数 / 公開候補 | 静的同名なし | `Any`, `POSITION_KEYS`, `ValidationError`, `bool`, `coordinate`, `int`, `isinstance`, `key`, `label`, `position`, `require_object`, `set`, `str`, `value` |
| 136 | `position_key` | 関数 / 公開候補 | 静的同名なし | `Any`, `dict`, `int`, `str`, `tuple`, `value` |
| 140 | `validate_injected_map` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValidationError`, `abs`, `actual_map`, `cell`, `cells`, `edge`, `edge_obj`, `edges`, `enumerate`, `expected_keys`, `first`, `index`, `int`, `isinstance`, `item`, `key`, `label`, `len`, `list`, `normalized`, `normalized_edges`, `position`, `position_key`, `require_object`, `resource_keys`, `resources`, `second`, `seen_positions`, `set`, `sorted`, `str`, `symbol`, `tuple`, `validate_position`, `value` |
| 197 | `validate_fixtures` | 関数 / 公開候補 | `replay_phase1_reference.py`, `test_validate_phase1_spec.py` | `FileNotFoundError`, `Path`, `REQUIRED_FIXTURES`, `ValidationError`, `all`, `bool`, `command`, `enumerate`, `exc`, `expected_setting_keys`, `fixture`, `fixture_value`, `fixtures`, `generation_stub`, `index`, `int`, `isinstance`, `item`, `json`, `list`, `missing`, `missing_names`, `name`, `names`, `path`, `payload`, `position_key_name`, `reachable_sequence`, `require_object`, `required`, `root`, `set`, `settings`, `sorted`, `str`, `validate_injected_map`, `validate_position` |
| 282 | `validate_spec` | 関数 / 公開候補 | 静的同名なし | `DECISION_ID_PATTERN`, `FileNotFoundError`, `Path`, `ValidationError`, `decision_ids`, `exc`, `path`, `referenced`, `required_sections`, `section`, `set`, `sorted`, `str`, `text`, `unknown` |
| 302 | `validate_all` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_results.py`, `test_validate_phase1_spec.py` | `Path`, `decision_ids`, `decisions`, `fixtures`, `spec`, `validate_decisions`, `validate_fixtures`, `validate_spec` |
| 308 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `EXPECTED_FINDINGS`, `REQUIRED_FIXTURES`, `ValidationError`, `args`, `argv`, `exc`, `int`, `len`, `list`, `load_decisions`, `parse_args`, `print`, `str`, `sys`, `validate_all` |

### `archive/evaluation/phase1_lrs/validate_phase1b_results.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 15 | `EXPECTED_SCHEMA_VERSION` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/srs/validate_phase2_results.py` | 未判定 |
| 16 | `EXPECTED_POLICIES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 17 | `EXPECTED_OUTCOMES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 24 | `FINDING_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 34 | `SEVERITIES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 35 | `RATE_COUNT_PAIRS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 53 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 57 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `__doc__`, `argparse`, `argv`, `list`, `parser`, `str` |
| 66 | `load_csv` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_decisions.py` | `FileNotFoundError`, `Path`, `ValidationError`, `csv`, `dict`, `exc`, `file`, `list`, `path`, `reader`, `str`, `tuple` |
| 77 | `load_json` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py` | `Any`, `FileNotFoundError`, `Path`, `ValidationError`, `dict`, `exc`, `isinstance`, `json`, `path`, `str`, `value` |
| 89 | `parse_int` | 関数 / 公開候補 | 静的同名なし | `ValidationError`, `ValueError`, `dict`, `exc`, `field`, `int`, `label`, `raw`, `row`, `str` |
| 97 | `validate_manual` | 関数 / 公開候補 | 静的同名なし | `Path`, `ValidationError`, `enumerate`, `fields`, `index`, `len`, `list`, `load_csv`, `parse_int`, `path`, `range`, `required`, `row`, `rows`, `seeds`, `set`, `sorted` |
| 109 | `validate_runs` | 関数 / 公開候補 | 静的同名なし | `Counter`, `EXPECTED_OUTCOMES`, `EXPECTED_POLICIES`, `Path`, `ValidationError`, `counts`, `defaultdict`, `dict`, `enumerate`, `fields`, `index`, `len`, `list`, `load_csv`, `outcomes`, `parse_int`, `path`, `policy`, `policy_rows`, `range`, `required`, `row`, `rows`, `rows_by_policy`, `seeds`, `set`, `sorted`, `str`, `tuple`, `unknown` |
| 139 | `require_number` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValidationError`, `bool`, `dict`, `float`, `int`, `isinstance`, `key`, `label`, `mapping`, `str`, `value` |
| 146 | `validate_summary` | 関数 / 公開候補 | 静的同名なし | `Counter`, `EXPECTED_POLICIES`, `EXPECTED_SCHEMA_VERSION`, `Path`, `RATE_COUNT_PAIRS`, `ValidationError`, `count`, `count_key`, `data`, `dict`, `expected_rate`, `int`, `isinstance`, `key`, `load_json`, `math`, `outcome`, `outcome_keys`, `path`, `policies`, `policy`, `rate`, `rate_key`, `require_number`, `run_counts`, `str`, `sum`, `summary`, `summary_count`, `total`, `tuple` |
| 188 | `validate_findings` | 関数 / 公開候補 | 静的同名なし | `FINDING_FIELDS`, `Path`, `SEVERITIES`, `ValidationError`, `blocker_count`, `covered_questions`, `enumerate`, `expected_id`, `expected_questions`, `field`, `fields`, `ids`, `index`, `int`, `label`, `load_csv`, `missing`, `part`, `path`, `question`, `range`, `row`, `rows`, `set`, `sorted`, `str` |
| 224 | `validate_all` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/srs/validate_phase2_results.py`, `test_validate_phase1_spec.py` | `Path`, `findings`, `int`, `manual`, `run_counts`, `runs`, `summary`, `validate_findings`, `validate_manual`, `validate_runs`, `validate_summary` |
| 231 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `ValidationError`, `args`, `argv`, `blocker_count`, `exc`, `int`, `list`, `parse_args`, `print`, `str`, `sys`, `validate_all` |

### `archive/evaluation/srs/evaluate_policies.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 49 | `EvaluationCaseError` | 型 / 公開候補 | `srs/test_evaluate_policies.py` | `ValueError` |
| 53 | `InitialRevealMode` | 型 / 公開候補 | `srs/test_evaluate_policies.py` | `Enum`, `str` |
| 59 | `RevisitMode` | 型 / 公開候補 | `srs/test_evaluate_policies.py` | `Enum`, `str` |
| 65 | `_DIRECTION_ORDER` | 代入・定数候補 / private候補 | `hud.py` | 未判定 |
| 66 | `_REVISIT_CONSUMED_OBJECT_TYPES` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 67 | `_KNOWN_IMPASSABLE_TERRAINS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 68 | `_KNOWN_IMPASSABLE_OBJECT_TYPES` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 69 | `EXIT_GREEDY_POLICY_NAME` | 代入・定数候補 / 公開候補 | `srs/test_evaluate_policies.py` | 未判定 |
| 70 | `EXPLORE_THEN_EXIT_POLICY_NAME` | 代入・定数候補 / 公開候補 | `srs/test_evaluate_policies.py` | 未判定 |
| 71 | `OBJECT_GREEDY_POLICY_NAME` | 代入・定数候補 / 公開候補 | `srs/test_evaluate_policies.py` | 未判定 |
| 72 | `_OBJECT_GREEDY_PRIORITY` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 77 | `_EXPLORE_THEN_EXIT_MIN_UNKNOWN_FRONTIER_COUNT` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 78 | `_EXPLORE_THEN_EXIT_MAX_EXPLORE_STEPS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 79 | `DEFAULT_MAX_SRS_TURN` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 80 | `DEFAULT_MAX_COMMANDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 81 | `_VALUE_OBJECT_TYPES` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 88 | `POLICY_RUNS_CSV_FIELDNAMES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 110 | `_POLICY_SUMMARY_METRIC_KEYS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 130 | `POLICY_NAME_ORDER` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 135 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 138 | `_freeze_mapping` | 関数 / private候補 | `srs/contracts.py`, `srs/encounter.py`, `srs/model.py` | `Any`, `Mapping`, `MappingProxyType`, `dict`, `mapping`, `str` |
| 142 | `iter_known_cardinal_neighbors` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Direction`, `Position`, `_DIRECTION_ORDER`, `_step_position`, `direction`, `position`, `tuple` |
| 149 | `is_known_passable_cell` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Any`, `Mapping`, `Position`, `SrsCell`, `_KNOWN_IMPASSABLE_OBJECT_TYPES`, `_KNOWN_IMPASSABLE_TERRAINS`, `bool`, `cell`, `known_cells`, `object_state`, `objects`, `position`, `str` |
| 169 | `route_on_known_cells` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Any`, `Direction`, `Mapping`, `Position`, `SrsCell`, `_reconstruct_route`, `came_from`, `current`, `deque`, `dict`, `direction`, `frontier`, `is_known_passable_cell`, `iter_known_cardinal_neighbors`, `known_cells`, `next_position`, `objects`, `start`, `str`, `target`, `tuple` |
| 201 | `first_known_route_step` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Any`, `Direction`, `Mapping`, `Position`, `SrsCell`, `known_cells`, `objects`, `route`, `route_on_known_cells`, `start`, `str`, `target` |
| 214 | `choose_known_target_step` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Any`, `Direction`, `Iterable`, `Mapping`, `Position`, `SrsCell`, `_choose_known_target_route`, `choice`, `known_cells`, `objects`, `start`, `str`, `targets`, `tuple` |
| 232 | `_choose_known_target_route` | 関数 / private候補 | 静的同名なし | `Any`, `Direction`, `Iterable`, `Mapping`, `Position`, `SrsCell`, `_DIRECTION_ORDER`, `best_choice`, `choice`, `int`, `known_cells`, `len`, `objects`, `route`, `route_on_known_cells`, `start`, `str`, `target`, `targets`, `tuple` |
| 260 | `choose_exit_greedy_command` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Direction`, `SrsCommand`, `SrsGameState`, `cell`, `choice`, `choose_known_target_step`, `current_cell`, `first_step`, `known_cells`, `position`, `selected_exit_edge`, `state`, `targets`, `tuple` |
| 298 | `choose_explore_then_exit_command` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Direction`, `SrsCommand`, `SrsGameState`, `_EXPLORE_THEN_EXIT_MAX_EXPLORE_STEPS`, `_EXPLORE_THEN_EXIT_MIN_UNKNOWN_FRONTIER_COUNT`, `_build_unknown_frontier_candidates`, `_choose_unknown_frontier_step`, `best_choice`, `candidate`, `choice`, `choose_exit_greedy_command`, `direction`, `frontier_candidates`, `int`, `len`, `position`, `route`, `route_on_known_cells`, `selected_exit_edge`, `state`, `tuple`, `unknown_neighbor_count` |
| 349 | `_build_unknown_frontier_candidates` | 関数 / private候補 | 静的同名なし | `Position`, `SrsGameState`, `_count_unknown_cardinal_neighbors`, `candidate`, `candidates`, `int`, `is_known_passable_cell`, `known_cells`, `list`, `position`, `state`, `tuple`, `unknown_neighbor_count` |
| 369 | `_count_unknown_cardinal_neighbors` | 関数 / private候補 | 静的同名なし | `Mapping`, `Position`, `SrsCell`, `_is_within_map_bounds`, `int`, `iter_known_cardinal_neighbors`, `known_cells`, `map_height`, `map_width`, `neighbor`, `position`, `sum` |
| 383 | `_choose_unknown_frontier_step` | 関数 / private候補 | 静的同名なし | `Direction`, `Mapping`, `Position`, `SrsCell`, `_DIRECTION_ORDER`, `_is_within_map_bounds`, `_selected_exit_preferred_direction`, `candidates`, `direction`, `int`, `iter_known_cardinal_neighbors`, `known_cells`, `map_height`, `map_width`, `min`, `neighbor`, `position`, `preferred_direction`, `selected_exit_edge` |
| 408 | `_selected_exit_preferred_direction` | 関数 / private候補 | 静的同名なし | `Direction`, `selected_exit_edge` |
| 417 | `_is_within_map_bounds` | 関数 / private候補 | 静的同名なし | `Position`, `bool`, `int`, `map_height`, `map_width`, `position` |
| 427 | `ObjectGreedyCandidate` | 型 / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `dataclass`, `str`, `tuple` |
| 434 | `_known_interaction_positions_for_object` | 関数 / private候補 | 静的同名なし | `Any`, `EvaluationCaseError`, `Mapping`, `Position`, `SrsCell`, `SrsContracts`, `SrsObjectState`, `contract`, `contracts`, `interaction_range`, `is_known_passable_cell`, `isinstance`, `iter_known_cardinal_neighbors`, `known_cells`, `object_state`, `objects`, `position`, `str`, `tuple` |
| 458 | `_is_object_greedy_candidate` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `SrsObjectState`, `SrsObjectType`, `bool`, `frozenset`, `fuel`, `int`, `max_fuel`, `object_state`, `player`, `rejected_object_ids`, `state`, `str` |
| 484 | `build_object_greedy_candidates` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Iterable`, `ObjectGreedyCandidate`, `SrsContracts`, `SrsGameState`, `_OBJECT_GREEDY_PRIORITY`, `_is_object_greedy_candidate`, `_known_interaction_positions_for_object`, `candidates`, `cell`, `contracts`, `frozenset`, `interaction_positions`, `list`, `object_id`, `object_state`, `position`, `rejected`, `rejected_object_ids`, `state`, `str`, `tuple` |
| 530 | `choose_object_greedy_command` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Direction`, `Iterable`, `ObjectGreedyCandidate`, `SrsCommand`, `SrsContracts`, `SrsGameState`, `_OBJECT_GREEDY_PRIORITY`, `_choose_known_target_route`, `best_choice`, `build_object_greedy_candidates`, `candidate`, `choice`, `choose_exit_greedy_command`, `contracts`, `int`, `len`, `rejected_object_ids`, `route`, `route_choice`, `selected_exit_edge`, `state`, `str`, `tuple` |
| 578 | `EvaluationCase` | 型 / 公開候補 | `srs/test_evaluate_policies.py` | `Any`, `CostMode`, `Direction`, `EDGE_POSITIONS`, `EvaluationCaseError`, `InitialRevealMode`, `Mapping`, `Position`, `RevisitMode`, `SectorDescriptor`, `SectorType`, `SrsContracts`, `SrsGameState`, `SrsModelError`, `ValueError`, `_DIRECTION_ORDER`, `_apply_initial_reveal`, `_apply_revisit_mode`, `_freeze_mapping`, `_sorted_directions`, `blocked_edges`, `contracts`, `cost_mode`, `create_sector`, `dataclass`, `direction`, `edge`, `entry_edge`, `exc`, `frozenset`, `initial_reveal_mode`, `int`, `object`, `replace`, `revisit_mode`, `sector_type`, `selected_exit_edge`, `self`, `state`, `str`, `tuple`, `validate_sector_descriptor` |
| 593 | `EvaluationCase.__post_init__` | メソッド / private候補 | 静的同名なし | `CostMode`, `Direction`, `EvaluationCaseError`, `InitialRevealMode`, `RevisitMode`, `SectorType`, `ValueError`, `blocked_edges`, `cost_mode`, `edge`, `entry_edge`, `exc`, `frozenset`, `initial_reveal_mode`, `object`, `revisit_mode`, `sector_type`, `selected_exit_edge`, `self`, `str` |
| 614 | `EvaluationCase.build_sector_descriptor` | メソッド / 公開候補 | `srs/test_evaluate_policies.py` | `Direction`, `EDGE_POSITIONS`, `SectorDescriptor`, `frozenset`, `self` |
| 625 | `EvaluationCase.build_initial_state` | メソッド / 公開候補 | `srs/test_evaluate_policies.py` | `SrsContracts`, `SrsGameState`, `_apply_initial_reveal`, `_apply_revisit_mode`, `contracts`, `create_sector`, `replace`, `self`, `state` |
| 633 | `EvaluationCase.metadata` | メソッド / 公開候補 | `srs/engine.py`, `srs/model.py`, `srs/test_evaluate_policies.py`, `srs/test_generate.py`, `srs/test_model.py` | `Any`, `Mapping`, `_freeze_mapping`, `_sorted_directions`, `edge`, `self`, `str` |
| 661 | `EvaluationCase.open_exit_edges` | メソッド / 公開候補 | `srs/test_evaluate_policies.py` | `Direction`, `_DIRECTION_ORDER`, `direction`, `self`, `tuple` |
| 668 | `EvaluationCase._validate` | メソッド / private候補 | 静的同名なし | `EvaluationCaseError`, `SrsModelError`, `exc`, `self`, `str`, `validate_sector_descriptor` |
| 698 | `build_default_evaluation_cases` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `CostMode`, `Direction`, `EvaluationCase`, `InitialRevealMode`, `Position`, `RevisitMode`, `SectorType`, `frozenset`, `tuple` |
| 816 | `PolicyRunOutcome` | 型 / 公開候補 | `srs/test_evaluate_policies.py` | `Enum`, `str` |
| 825 | `PolicyRunResult` | 型 / 公開候補 | `srs/test_evaluate_policies.py` | `EvaluationCase`, `PolicyRunOutcome`, `SrsCommand`, `SrsGameState`, `SrsTurnEvent`, `dataclass`, `int`, `str`, `tuple` |
| 835 | `summarize_policy_runs` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `srs/test_evaluate_policies.py`, `test_evaluate_policies.py` | `Any`, `CostMode`, `Iterable`, `PolicyRunOutcome`, `PolicyRunResult`, `SectorType`, `ValueError`, `_POLICY_COMMAND_GENERATORS`, `_build_summary_metrics`, `_count_by_group`, `_exit_rate_for_cost_mode`, `_failure_rate_delta`, `_summaries_by_group`, `cost_mode`, `dict`, `outcome`, `policy_runs`, `run`, `runs`, `sector_type`, `shared_fuel_exit_rate`, `str`, `summary`, `tuple`, `turn_only_exit_rate` |
| 893 | `build_policy_summary_document` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Any`, `Iterable`, `PolicyRunResult`, `_POLICY_SUMMARY_METRIC_KEYS`, `dict`, `key`, `policy_runs`, `str`, `summarize_policy_runs`, `summary` |
| 910 | `write_policy_runs_csv` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `srs/test_evaluate_policies.py` | `Iterable`, `POLICY_RUNS_CSV_FIELDNAMES`, `Path`, `PolicyRunResult`, `_policy_run_csv_row`, `_policy_run_csv_sort_key`, `csv`, `file`, `ordered_runs`, `output_path`, `policy_runs`, `run`, `sorted`, `writer` |
| 919 | `write_policy_summary_json` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `Iterable`, `Path`, `PolicyRunResult`, `build_policy_summary_document`, `json`, `payload`, `policy_runs`, `summary_path` |
| 925 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `__doc__`, `argparse`, `argv`, `list`, `parser`, `str` |
| 942 | `evaluate_default_policies` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `POLICY_NAME_ORDER`, `PolicyRunResult`, `SrsContracts`, `build_default_evaluation_cases`, `contracts`, `evaluation_case`, `list`, `policy_name`, `run_policy_evaluation_case`, `runs`, `tuple` |
| 956 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `OSError`, `REPO_ROOT`, `ValueError`, `args`, `argv`, `evaluate_default_policies`, `exc`, `int`, `list`, `load_default_contracts`, `parse_args`, `policy_runs`, `print`, `str`, `sys`, `write_policy_runs_csv`, `write_policy_summary_json` |
| 968 | `_policy_run_csv_sort_key` | 関数 / private候補 | 静的同名なし | `Any`, `PolicyRunResult`, `run`, `tuple` |
| 979 | `_policy_run_csv_row` | 関数 / private候補 | 静的同名なし | `Any`, `PolicyRunResult`, `_acquired_value_object_ids`, `_blocked_edge_attempt_count`, `_discovered_value_object_ids`, `_has_acquired_salvage`, `_has_used_resource_cache`, `_has_used_station`, `_observation_counts`, `dict`, `final_state`, `int`, `len`, `objects_acquired`, `objects_discovered`, `observation_counts`, `run`, `str` |
| 1008 | `_build_summary_metrics` | 関数 / private候補 | 静的同名なし | `Any`, `PolicyRunOutcome`, `PolicyRunResult`, `_attempted_blocked_edge`, `_count_runs`, `_has_acquired_salvage`, `_has_acquired_value_object`, `_has_discovered_value_object`, `_has_used_resource_cache`, `_has_used_station`, `_median_or_none`, `_p90_or_none`, `_rounded_ratio`, `dict`, `len`, `run`, `run_count`, `runs`, `sorted`, `srs_turn_counts`, `str`, `tuple` |
| 1037 | `_count_by_group` | 関数 / private候補 | 静的同名なし | `Callable`, `PolicyRunResult`, `counts`, `dict`, `int`, `key`, `key_fn`, `list`, `ordered_keys`, `preferred_keys`, `run`, `runs`, `sorted`, `str`, `tuple` |
| 1051 | `_summaries_by_group` | 関数 / private候補 | 静的同名なし | `Any`, `Callable`, `PolicyRunResult`, `_build_summary_metrics`, `dict`, `grouped`, `key`, `key_fn`, `list`, `ordered_keys`, `preferred_keys`, `run`, `runs`, `sorted`, `str`, `tuple` |
| 1070 | `_count_runs` | 関数 / private候補 | 静的同名なし | `Callable`, `Iterable`, `PolicyRunResult`, `bool`, `int`, `predicate`, `run`, `runs`, `sum` |
| 1074 | `_rounded_ratio` | 関数 / private候補 | 静的同名なし | `count`, `float`, `int`, `round`, `total` |
| 1080 | `_median_or_none` | 関数 / private候補 | 静的同名なし | `float`, `int`, `list`, `series`, `statistics` |
| 1086 | `_p90_or_none` | 関数 / private候補 | 静的同名なし | `int`, `list`, `metrics`, `series` |
| 1092 | `_exit_rate_for_cost_mode` | 関数 / private候補 | 静的同名なし | `CostMode`, `PolicyRunOutcome`, `PolicyRunResult`, `_count_runs`, `_rounded_ratio`, `cost_mode`, `float`, `len`, `matched_runs`, `run`, `runs`, `tuple` |
| 1105 | `_failure_rate_delta` | 関数 / private候補 | 静的同名なし | `float`, `round`, `shared_fuel_exit_rate`, `shared_fuel_failure_rate`, `turn_only_exit_rate`, `turn_only_failure_rate` |
| 1117 | `_has_discovered_value_object` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `_discovered_value_object_ids`, `bool`, `run` |
| 1121 | `_discovered_value_object_ids` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `_VALUE_OBJECT_TYPES`, `cell`, `final_state`, `object_state`, `run`, `sorted`, `str`, `tuple` |
| 1137 | `_acquired_value_object_ids` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `_VALUE_OBJECT_TYPES`, `_object_matches_type`, `final_state`, `object_id`, `run`, `sorted`, `str`, `tuple` |
| 1155 | `_observation_counts` | 関数 / private候補 | 静的同名なし | `OBSERVATION_UPDATED`, `PolicyRunResult`, `Position`, `SrsTerrainType`, `center`, `counts`, `dict`, `event`, `final_state`, `int`, `isinstance`, `len`, `list`, `position`, `run`, `size`, `terrain` |
| 1173 | `_blocked_edge_attempt_count` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `WARP_EXIT_REJECTED`, `event`, `int`, `run`, `sum` |
| 1181 | `_object_matches_type` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `SrsObjectType`, `bool`, `expected_types`, `final_state`, `frozenset`, `object_id`, `object_state`, `str` |
| 1191 | `_has_acquired_value_object` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `_acquired_value_object_ids`, `bool`, `run` |
| 1195 | `_has_used_station` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `SrsObjectType`, `_persistent_object_match`, `bool`, `run` |
| 1203 | `_has_used_resource_cache` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `SrsObjectType`, `_persistent_object_match`, `bool`, `run` |
| 1211 | `_has_acquired_salvage` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `SrsObjectType`, `_persistent_object_match`, `bool`, `run` |
| 1219 | `_persistent_object_match` | 関数 / private候補 | 静的同名なし | `Iterable`, `PolicyRunResult`, `SrsObjectType`, `bool`, `expected_type`, `final_state`, `object_id`, `object_ids`, `object_state`, `run`, `str` |
| 1237 | `_attempted_blocked_edge` | 関数 / private候補 | 静的同名なし | `PolicyRunResult`, `_blocked_edge_attempt_count`, `bool`, `run` |
| 1241 | `_POLICY_COMMAND_GENERATORS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 1248 | `_REJECTED_RUN_EVENT_TYPES` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 1251 | `run_policy_evaluation_case` | 関数 / 公開候補 | `srs/test_evaluate_policies.py` | `DEFAULT_MAX_COMMANDS`, `DEFAULT_MAX_SRS_TURN`, `EvaluationCase`, `EvaluationCaseError`, `PolicyRunOutcome`, `PolicyRunResult`, `SrsCommand`, `SrsContracts`, `SrsModelError`, `SrsTurnEvent`, `ValueError`, `_build_policy_run_result`, `_classify_run_outcome`, `_command_was_rejected`, `action_sequence`, `apply_srs_command`, `choose_policy_command`, `command`, `contracts`, `current_state`, `evaluation_case`, `events`, `int`, `len`, `list`, `max_commands`, `max_srs_turn`, `outcome`, `policy_name`, `rejected_commands`, `rejected_object_ids`, `result`, `set`, `str` |
| 1348 | `choose_policy_command` | 関数 / 公開候補 | 静的同名なし | `Direction`, `EvaluationCaseError`, `Iterable`, `OBJECT_GREEDY_POLICY_NAME`, `SrsCommand`, `SrsContracts`, `SrsGameState`, `_POLICY_COMMAND_GENERATORS`, `contracts`, `generator`, `policy_name`, `rejected_object_ids`, `selected_exit_edge`, `state`, `str` |
| 1369 | `_build_policy_run_result` | 関数 / private候補 | 静的同名なし | `EvaluationCase`, `Iterable`, `PolicyRunOutcome`, `PolicyRunResult`, `SrsCommand`, `SrsGameState`, `SrsTurnEvent`, `action_sequence`, `evaluation_case`, `events`, `final_state`, `len`, `outcome`, `policy_name`, `str`, `tuple` |
| 1390 | `_classify_run_outcome` | 関数 / private候補 | 静的同名なし | `Iterable`, `PolicyRunOutcome`, `SrsTurnEvent`, `WARP_EXIT_ACCEPTED`, `_contains_resource_depleted_event`, `event`, `event_types`, `events` |
| 1399 | `_contains_resource_depleted_event` | 関数 / private候補 | 静的同名なし | `Iterable`, `PolicyRunOutcome`, `SrsTurnEvent`, `any`, `bool`, `event`, `events` |
| 1406 | `_command_was_rejected` | 関数 / private候補 | 静的同名なし | `Iterable`, `SrsTurnEvent`, `_REJECTED_RUN_EVENT_TYPES`, `bool`, `event`, `events` |
| 1412 | `_apply_initial_reveal` | 関数 / private候補 | 静的同名なし | `EvaluationCase`, `EvaluationCaseError`, `InitialRevealMode`, `SectorType`, `SrsContracts`, `SrsGameState`, `SrsTerrainType`, `_replace_player_cell_terrain`, `case`, `contracts`, `reveal_full_observation`, `reveal_observation`, `state` |
| 1429 | `_apply_revisit_mode` | 関数 / private候補 | 静的同名なし | `EvaluationCase`, `EvaluationCaseError`, `RevisitMode`, `SrsGameState`, `SrsObjectType`, `_REVISIT_CONSUMED_OBJECT_TYPES`, `activated_object_ids`, `case`, `consumed_object_ids`, `frozenset`, `object_id`, `object_state`, `persistent`, `replace`, `restore_srs_state`, `state`, `str` |
| 1468 | `_replace_player_cell_terrain` | 関数 / private候補 | 静的同名なし | `SrsCell`, `SrsGameState`, `SrsTerrainType`, `actual_map`, `current`, `list`, `position`, `replace`, `row`, `rows`, `state`, `terrain`, `tuple` |
| 1489 | `_sorted_directions` | 関数 / private候補 | 静的同名なし | `Direction`, `_DIRECTION_ORDER`, `direction`, `directions`, `frozenset`, `tuple` |
| 1493 | `_reconstruct_route` | 関数 / private候補 | `srs/engine.py` | `Direction`, `EvaluationCaseError`, `Mapping`, `Position`, `came_from`, `current`, `direction`, `list`, `previous`, `route`, `start`, `target`, `tuple` |
| 1511 | `_step_position` | 関数 / private候補 | `hud.py`, `srs/engine.py`, `srs/test_engine_movement.py` | `Direction`, `Position`, `deltas`, `direction`, `dx`, `dy`, `position` |

### `archive/evaluation/srs/validate_phase2_decisions.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 12 | `DECISION_FIELDS` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `test_validate_phase1_spec.py` | 未判定 |
| 24 | `VALID_STATUS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 25 | `CLASSIFICATIONS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 26 | `REQUIRED_TOPICS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 46 | `ISSUE_PATTERN` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py` | 未判定 |
| 49 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 53 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `__doc__`, `argparse`, `argv`, `list`, `parser`, `str` |
| 59 | `load_csv` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1b_results.py` | `DECISION_FIELDS`, `FileNotFoundError`, `Path`, `ValidationError`, `csv`, `dict`, `exc`, `file`, `list`, `path`, `reader`, `str` |
| 70 | `validate_decisions` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `test_validate_phase1_spec.py` | `CLASSIFICATIONS`, `DECISION_FIELDS`, `ISSUE_PATTERN`, `Path`, `REQUIRED_TOPICS`, `VALID_STATUS`, `ValidationError`, `classification`, `counts`, `decision_id`, `dict`, `enumerate`, `field`, `follow_up_issue`, `index`, `int`, `label`, `load_csv`, `missing_topics`, `path`, `row`, `rows`, `seen_ids`, `seen_topics`, `set`, `sorted`, `str`, `topic` |
| 123 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `CLASSIFICATIONS`, `ValidationError`, `args`, `argv`, `counts`, `exc`, `int`, `key`, `list`, `parse_args`, `print`, `sorted`, `str`, `sys`, `validate_decisions` |

### `archive/evaluation/srs/validate_phase2_initial_model.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 22 | `QUESTION_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 33 | `EXPECTED_QUESTIONS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 34 | `EXPECTED_COMPARISONS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 35 | `EXPECTED_MAP_SIZES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_generation.py` | 未判定 |
| 36 | `EXPECTED_SECTOR_TYPES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_generation.py` | 未判定 |
| 45 | `EXPECTED_DIRECTIONS` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_movement.py` | 未判定 |
| 46 | `EXPECTED_TERRAIN_TYPES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_generation.py` | 未判定 |
| 57 | `EXPECTED_OBJECT_TYPES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_generation.py` | 未判定 |
| 58 | `EXPECTED_ACTOR_TYPES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 59 | `EXPECTED_MOVEMENT_RULES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_movement.py` | 未判定 |
| 60 | `EXPECTED_PATH_INPUT_MODES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 61 | `EXPECTED_CONTRACT_REFERENCES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 66 | `EXPECTED_MOVEMENT_RULE_REFERENCE` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 67 | `REQUIRED_BASELINE_KEYS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 83 | `REQUIRED_PERSISTENT_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 98 | `FORBIDDEN_ROOT_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 107 | `REQUIRED_MODEL_TOKENS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 142 | `LEGACY_BOUNDARY_TOKENS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 154 | `LEGACY_SUBSTRING_TOKENS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 163 | `Q17_TO_Q20_EXPECTATIONS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 226 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 230 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `__doc__`, `argparse`, `argv`, `list`, `parser`, `str` |
| 240 | `split_semicolon` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py` | `item`, `set`, `str`, `value` |
| 244 | `load_json` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py` | `Any`, `FileNotFoundError`, `Path`, `ValidationError`, `dict`, `exc`, `isinstance`, `json`, `path`, `str`, `value` |
| 256 | `require_exact_set` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_generation.py` | `Any`, `Path`, `ValidationError`, `actual`, `data`, `dict`, `expected`, `key`, `path`, `set`, `sorted`, `str` |
| 262 | `validate_values` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_ACTOR_TYPES`, `EXPECTED_COMPARISONS`, `EXPECTED_CONTRACT_REFERENCES`, `EXPECTED_DIRECTIONS`, `EXPECTED_MAP_SIZES`, `EXPECTED_MOVEMENT_RULES`, `EXPECTED_OBJECT_TYPES`, `EXPECTED_PATH_INPUT_MODES`, `EXPECTED_SECTOR_TYPES`, `EXPECTED_TERRAIN_TYPES`, `FORBIDDEN_ROOT_FIELDS`, `Path`, `REQUIRED_BASELINE_KEYS`, `REQUIRED_PERSISTENT_FIELDS`, `ValidationError`, `baseline`, `baseline_keys`, `comparisons`, `data`, `dict`, `extra_baseline`, `field`, `int`, `isinstance`, `load_json`, `missing_baseline`, `movement_points`, `path`, `persistent`, `require_exact_set`, `set`, `sorted`, `str` |
| 336 | `validate_generation` | 関数 / 公開候補 | 静的同名なし | `Any`, `Path`, `ValidationError`, `__file__`, `dict`, `exc`, `generation`, `generation_validator`, `isinstance`, `json`, `load_json`, `os`, `path`, `removed_contracts`, `repo_root`, `sanitized`, `str`, `temp_dir`, `temp_path` |
| 360 | `validate_question_row` | 関数 / 公開候補 | 静的同名なし | `Any`, `Path`, `QUESTION_FIELDS`, `ValidationError`, `dict`, `field`, `label`, `path`, `row`, `sectors`, `set`, `sorted`, `split_semicolon`, `str`, `unknown_comparisons`, `values` |
| 381 | `validate_fixed_question_contracts` | 関数 / 公開候補 | 静的同名なし | `Path`, `Q17_TO_Q20_EXPECTATIONS`, `ValidationError`, `actual`, `dict`, `expected`, `field`, `path`, `question_id`, `row`, `rows_by_id`, `split_semicolon`, `str`, `token` |
| 393 | `validate_questions` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_QUESTIONS`, `Path`, `QUESTION_FIELDS`, `ValidationError`, `csv`, `dict`, `file`, `ids`, `int`, `len`, `list`, `path`, `question_id`, `row`, `rows`, `rows_by_id`, `set`, `sorted`, `str`, `validate_fixed_question_contracts`, `validate_question_row`, `value`, `values` |
| 408 | `validate_model` | 関数 / 公開候補 | 静的同名なし | `Path`, `REQUIRED_MODEL_TOKENS`, `ValidationError`, `path`, `text`, `token` |
| 417 | `sanitize_for_legacy_scan` | 関数 / 公開候補 | 静的同名なし | `Any`, `Path`, `dict`, `isinstance`, `json`, `name`, `path`, `payload`, `sanitized` |
| 429 | `assert_no_legacy_tokens` | 関数 / 公開候補 | 静的同名なし | `Any`, `LEGACY_BOUNDARY_TOKENS`, `LEGACY_SUBSTRING_TOKENS`, `Path`, `ValidationError`, `isinstance`, `json`, `list`, `path`, `paths_and_payloads`, `payload`, `re`, `sanitize_for_legacy_scan`, `scan_payload`, `str`, `text`, `token`, `tuple` |
| 441 | `validate_cross_file` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_MAP_SIZES`, `EXPECTED_MOVEMENT_RULE_REFERENCE`, `ValidationError`, `dict`, `elements`, `generation`, `objects`, `reachability`, `set`, `str`, `terrain`, `values` |
| 466 | `validate_all` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_results.py`, `test_validate_phase1_spec.py` | `Path`, `assert_no_legacy_tokens`, `elements`, `elements_path`, `generation`, `generation_path`, `load_json`, `model_path`, `questions`, `questions_path`, `validate_cross_file`, `validate_generation`, `validate_model`, `validate_questions`, `validate_values`, `values`, `values_path` |
| 490 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `ValidationError`, `args`, `argv`, `assert_no_legacy_tokens`, `elements`, `exc`, `generation`, `int`, `len`, `list`, `load_json`, `parse_args`, `print`, `questions`, `str`, `sys`, `validate_cross_file`, `validate_generation`, `validate_model`, `validate_questions`, `validate_values`, `values` |

### `archive/evaluation/srs/validate_phase2_results.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 21 | `EXPECTED_SCHEMA_VERSION` | 代入・定数候補 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py` | 未判定 |
| 22 | `REQUIRED_CASE_IDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 43 | `ALLOWED_EXPECT_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 70 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 75 | `ReferenceCase` | 型 / 公開候補 | 静的同名なし | `Any`, `Path`, `dataclass`, `dict`, `str`, `tuple` |
| 83 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `__doc__`, `argparse`, `argv`, `list`, `parser`, `str` |
| 94 | `load_reference` | 関数 / 公開候補 | 静的同名なし | `Any`, `FileNotFoundError`, `Path`, `ValidationError`, `dict`, `exc`, `isinstance`, `json`, `path`, `payload`, `str` |
| 106 | `validate` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `engine.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_engine.py` | `Any`, `FIXTURES_DIR`, `Path`, `REPO_ROOT`, `_parse_reference`, `_validate_base_station_recovery`, `_validate_base_upgrade`, `_validate_case_expectations`, `_validate_encounter_payload`, `_validate_enemy_counterattack`, `_validate_enemy_drop_object`, `_validate_enemy_drop_pickup`, `_validate_known_map_secrecy`, `_validate_nebula_observation`, `_validate_persistent_restore`, `_validate_revisit_persistent_state`, `_validate_salvage_energy_pickup`, `_validate_salvage_photon_pickup`, `_validate_salvage_reject_pickup`, `_validate_turn_only_vs_shared_fuel`, `case`, `cases`, `comparison`, `dict`, `len`, `load_reference`, `payload`, `reference_path`, `results`, `run_fixture`, `str` |
| 134 | `_parse_reference` | 関数 / private候補 | 静的同名なし | `Any`, `EXPECTED_SCHEMA_VERSION`, `Path`, `REQUIRED_CASE_IDS`, `ReferenceCase`, `ValidationError`, `_parse_case`, `any`, `case`, `case_ids`, `cases`, `comparison`, `comparisons`, `dict`, `isinstance`, `item`, `len`, `list`, `missing`, `payload`, `raw_case`, `raw_cases`, `reference_path`, `schema_version`, `sorted`, `spec_refs`, `str`, `tuple` |
| 166 | `_parse_case` | 関数 / private候補 | 静的同名なし | `Any`, `Path`, `ReferenceCase`, `ValidationError`, `_parse_expect`, `_require_str`, `any`, `case_id`, `coverage_tags`, `dict`, `final_expect`, `fixture_path`, `fixture_rel`, `initial_expect`, `isinstance`, `list`, `raw_case`, `reference_path`, `str`, `tag`, `tuple` |
| 206 | `_parse_expect` | 関数 / private候補 | 静的同名なし | `ALLOWED_EXPECT_FIELDS`, `Any`, `Path`, `ValidationError`, `case_id`, `dict`, `field_name`, `isinstance`, `raw_expect`, `reference_path`, `set`, `sorted`, `str`, `unknown` |
| 215 | `_validate_case_expectations` | 関数 / private候補 | 静的同名なし | `ReferenceCase`, `SrsFixtureRunResult`, `_compare_expectations`, `_snapshot`, `case`, `result` |
| 220 | `_snapshot` | 関数 / private候補 | 静的同名なし | `Any`, `SrsFixtureRunResult`, `_enemy_durabilities`, `_enemy_positions`, `bool`, `combat_state`, `dict`, `event`, `len`, `result`, `sorted`, `state`, `str`, `summary`, `use_final` |
| 250 | `_enemy_positions` | 関数 / private候補 | 静的同名なし | `Any`, `combat_state`, `dict`, `enemy`, `enemy_id`, `int`, `list`, `sorted`, `str` |
| 259 | `_enemy_durabilities` | 関数 / private候補 | 静的同名なし | `Any`, `combat_state`, `dict`, `enemy`, `enemy_id`, `int`, `sorted`, `str` |
| 268 | `_compare_expectations` | 関数 / private候補 | 静的同名なし | `Any`, `ValidationError`, `actual`, `actual_value`, `case_id`, `dict`, `expected`, `expected_value`, `field_name`, `phase`, `str` |
| 275 | `_validate_known_map_secrecy` | 関数 / private候補 | 静的同名なし | `Position`, `SrsFixtureRunResult`, `ValidationError`, `any`, `case_id`, `discovered`, `known_positions`, `len`, `position`, `range`, `render_row_for_internal_y`, `rendered`, `result`, `row`, `rows`, `set`, `state`, `str`, `x`, `y` |
| 301 | `_validate_turn_only_vs_shared_fuel` | 関数 / private候補 | 静的同名なし | `Any`, `SrsFixtureRunResult`, `ValidationError`, `actual_delta`, `comparison`, `dict`, `event`, `expected_fuel_delta`, `int`, `isinstance`, `results`, `shared_fuel`, `shared_fuel_case_id`, `str`, `turn_only`, `turn_only_case_id` |
| 325 | `_validate_nebula_observation` | 関数 / private候補 | 静的同名なし | `Position`, `SrsFixtureRunResult`, `ValidationError`, `center`, `discovered`, `expected`, `len`, `range`, `result`, `x`, `y` |
| 339 | `_validate_persistent_restore` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `final`, `initial`, `result` |
| 350 | `_validate_revisit_persistent_state` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `result` |
| 357 | `_validate_base_station_recovery` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `payload`, `result` |
| 369 | `_validate_base_upgrade` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `payload`, `result` |
| 379 | `_validate_salvage_reject_pickup` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `payload`, `result` |
| 389 | `_validate_salvage_energy_pickup` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `payload`, `result` |
| 399 | `_validate_salvage_photon_pickup` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `payload`, `result` |
| 411 | `_validate_encounter_payload` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `payload`, `result` |
| 423 | `_validate_enemy_counterattack` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `dict`, `event_actions`, `isinstance`, `len`, `reaction`, `result`, `tuple` |
| 436 | `_validate_enemy_drop_object` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `dict`, `isinstance`, `payload`, `result`, `salvage_drop` |
| 451 | `_validate_enemy_drop_pickup` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `ValidationError`, `result` |
| 458 | `_require_str` | 関数 / private候補 | 静的同名なし | `Any`, `Path`, `ValidationError`, `dict`, `field_name`, `isinstance`, `mapping`, `path`, `str`, `value` |
| 465 | `validate_all` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `test_validate_phase1_spec.py` | `Any`, `Path`, `dict`, `reference`, `str`, `validate` |
| 469 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `ValidationError`, `args`, `argv`, `exc`, `int`, `list`, `parse_args`, `print`, `str`, `summary`, `sys`, `validate_all` |

### `archive/evaluation/srs/validate_phase2_srs_elements.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 12 | `EXPECTED_TERRAINS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 23 | `EXPECTED_SECTORS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 24 | `EXPECTED_OBJECTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 25 | `IMPASSABLE` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 28 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 32 | `load` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_generation.py` | `Any`, `FileNotFoundError`, `Path`, `ValidationError`, `data`, `dict`, `exc`, `isinstance`, `json`, `path`, `str` |
| 44 | `validate` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `engine.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_engine.py` | `Any`, `EXPECTED_OBJECTS`, `EXPECTED_SECTORS`, `EXPECTED_TERRAINS`, `IMPASSABLE`, `Path`, `ValidationError`, `allowed`, `any`, `bool`, `constraints`, `costs`, `data`, `deferred`, `dict`, `expected_observation`, `forbidden`, `gravity_invariants`, `horizontal`, `isinstance`, `k`, `key`, `list`, `load`, `map`, `obj`, `object_id`, `object_matrix`, `objects`, `observation`, `optional`, `path`, `profile`, `required`, `role`, `roles`, `sector`, `sector_matrix`, `set`, `str`, `terrain`, `terrain_id`, `terrains`, `v`, `vertical`, `warp` |
| 207 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `__doc__`, `argparse`, `argv`, `list`, `parser`, `str` |
| 213 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `ValidationError`, `args`, `argv`, `exc`, `int`, `list`, `parse_args`, `print`, `str`, `sys`, `validate` |

### `archive/evaluation/srs/validate_phase2_srs_generation.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 12 | `EXPECTED_MAP_SIZES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py` | 未判定 |
| 13 | `EXPECTED_SECTOR_TYPES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py` | 未判定 |
| 22 | `EXPECTED_TERRAIN_TYPES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py` | 未判定 |
| 33 | `EXPECTED_OBJECT_TYPES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py` | 未判定 |
| 34 | `FORBIDDEN_TERMS` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_movement.py` | 未判定 |
| 35 | `EXPECTED_GENERATION_ORDER` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 48 | `EXPECTED_REQUIRED_TARGETS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 54 | `EXPECTED_REPORT_FIELDS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 62 | `EXPECTED_CLUSTERED_TERRAINS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 70 | `EXPECTED_WARP_FLAGS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 71 | `SIZE_KEYS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 73 | `EXPECTED_PLANET_RANGES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 77 | `EXPECTED_VALUE_OBJECT_RANGES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 122 | `EXPECTED_SECTOR_OPTIONAL_OBJECTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 131 | `EXPECTED_SECTOR_REQUIRED_OBJECTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 140 | `EXPECTED_TERRAIN_COUNT_RANGES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 208 | `EXPECTED_SPECIAL_TERRAIN_LIMITS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 286 | `EXPECTED_CONSTRAINT_DEFINITIONS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 362 | `EXPECTED_PLACEMENT_CONSTRAINTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 423 | `EXPECTED_SEED_ENCODING` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 449 | `EXPECTED_ATTEMPT_SEED` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 453 | `EXPECTED_DERIVED_SEED_ENCODING` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 459 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 463 | `require` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_movement.py` | `ValidationError`, `bool`, `condition`, `message`, `str` |
| 468 | `load` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_elements.py` | `Any`, `FileNotFoundError`, `Path`, `ValidationError`, `data`, `dict`, `exc`, `isinstance`, `json`, `path`, `str` |
| 480 | `require_exact_list` | 関数 / 公開候補 | 静的同名なし | `Any`, `actual`, `expected`, `list`, `message`, `require`, `str` |
| 484 | `require_exact_set` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py` | `Any`, `actual`, `expected`, `isinstance`, `list`, `message`, `require`, `set`, `str` |
| 489 | `validate_no_forbidden_terms` | 関数 / 公開候補 | 静的同名なし | `Any`, `FORBIDDEN_TERMS`, `context`, `data`, `dict`, `enumerate`, `index`, `isinstance`, `key`, `list`, `require`, `str`, `validate_no_forbidden_terms`, `value` |
| 501 | `validate_range_object` | 関数 / 公開候補 | 静的同名なし | `Any`, `bool`, `dict`, `int`, `isinstance`, `maximum`, `message_prefix`, `minimum`, `range_obj`, `require`, `set`, `str` |
| 528 | `validate_sector_range_tables` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_TERRAIN_COUNT_RANGES`, `SIZE_KEYS`, `dict`, `isinstance`, `profile`, `range_obj`, `range_tables`, `require`, `sector_type`, `set`, `size_key`, `str`, `table`, `terrain_name`, `validate_range_object` |
| 545 | `validate_required_optional_forbidden` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_TERRAIN_TYPES`, `SIZE_KEYS`, `dict`, `forbidden`, `forbidden_set`, `isinstance`, `list`, `optional`, `optional_set`, `profile`, `range_obj`, `range_tables`, `require`, `required`, `required_set`, `sector_type`, `set`, `size_key`, `str`, `table`, `terrain_name`, `validate_range_object` |
| 605 | `validate_special_limits` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_SPECIAL_TERRAIN_LIMITS`, `SIZE_KEYS`, `counted`, `dict`, `impassable`, `int`, `isinstance`, `limit`, `list`, `mode`, `profile`, `require`, `sector_type`, `set`, `size_key`, `size_limit`, `str` |
| 656 | `validate_object_contracts` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_PLANET_RANGES`, `EXPECTED_SECTOR_OPTIONAL_OBJECTS`, `EXPECTED_SECTOR_REQUIRED_OBJECTS`, `EXPECTED_VALUE_OBJECT_RANGES`, `SIZE_KEYS`, `allowed`, `count_ranges`, `dict`, `expected_range`, `isinstance`, `object_name`, `per_size`, `planet`, `profile`, `require`, `sector_type`, `set`, `size_key`, `star`, `str` |
| 694 | `validate_constraint_definitions` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_CONSTRAINT_DEFINITIONS`, `definitions`, `dict`, `require`, `str` |
| 701 | `validate_global_contract` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_ATTEMPT_SEED`, `EXPECTED_CLUSTERED_TERRAINS`, `EXPECTED_DERIVED_SEED_ENCODING`, `EXPECTED_GENERATION_ORDER`, `EXPECTED_PLANET_RANGES`, `EXPECTED_REPORT_FIELDS`, `EXPECTED_REQUIRED_TARGETS`, `EXPECTED_SEED_ENCODING`, `EXPECTED_WARP_FLAGS`, `arrival`, `asteroid`, `celestial`, `clustering`, `contract`, `corners`, `dict`, `expected_count`, `flag_generation`, `gravity`, `movement_reference`, `nebula`, `reachability`, `report`, `require`, `require_exact_list`, `reserved`, `resolution`, `retry`, `seed`, `set`, `size_key`, `str`, `terrain_role`, `value_objects`, `warp` |
| 861 | `validate_sector_profiles` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_PLACEMENT_CONSTRAINTS`, `EXPECTED_SECTOR_TYPES`, `dict`, `isinstance`, `profile`, `profiles`, `require`, `sector_type`, `set`, `str`, `validate_object_contracts`, `validate_required_optional_forbidden`, `validate_sector_range_tables`, `validate_special_limits` |
| 875 | `validate` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `engine.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_engine.py` | `Any`, `EXPECTED_MAP_SIZES`, `EXPECTED_OBJECT_TYPES`, `EXPECTED_SECTOR_TYPES`, `EXPECTED_TERRAIN_TYPES`, `Path`, `data`, `dict`, `load`, `path`, `require`, `require_exact_set`, `str`, `validate_constraint_definitions`, `validate_global_contract`, `validate_no_forbidden_terms`, `validate_sector_profiles` |
| 891 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `__doc__`, `argparse`, `argv`, `list`, `parser`, `str` |
| 897 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `ValidationError`, `args`, `argv`, `exc`, `int`, `list`, `parse_args`, `print`, `str`, `sys`, `validate` |

### `archive/evaluation/srs/validate_phase2_srs_movement.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 13 | `EXPECTED_DIRECTIONS` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py` | 未判定 |
| 14 | `EXPECTED_DIAGONALS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 15 | `EXPECTED_MOVEMENT_RULES` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py` | 未判定 |
| 16 | `EXPECTED_EVENTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 28 | `EXPECTED_METRICS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 48 | `FORBIDDEN_TERMS` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_generation.py` | 未判定 |
| 61 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_spec.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `Exception` |
| 65 | `load_json` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_initial_model.py` | `Any`, `Path`, `ValidationError`, `dict`, `exc`, `isinstance`, `json`, `path`, `payload`, `str` |
| 75 | `require` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_srs_generation.py` | `ValidationError`, `bool`, `condition`, `message`, `str` |
| 80 | `validate_forbidden_terms` | 関数 / 公開候補 | 静的同名なし | `Any`, `FORBIDDEN_TERMS`, `ValidationError`, `json`, `payload`, `sorted`, `term`, `text` |
| 87 | `validate_baseline` | 関数 / 公開候補 | 静的同名なし | `Any`, `baseline`, `dict`, `expected`, `isinstance`, `key`, `payload`, `require`, `str`, `value` |
| 103 | `validate_cost_units` | 関数 / 公開候補 | 静的同名なし | `Any`, `cost`, `dict`, `isinstance`, `payload`, `require`, `str` |
| 118 | `validate_turn_rules` | 関数 / 公開候補 | 静的同名なし | `Any`, `dict`, `isinstance`, `payload`, `require`, `str`, `turn` |
| 130 | `validate_movement_rules` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_DIRECTIONS`, `EXPECTED_MOVEMENT_RULES`, `angle`, `dict`, `endpoint`, `isinstance`, `move_to`, `payload`, `points`, `require`, `rules`, `set`, `str`, `thrust`, `vector` |
| 168 | `validate_collision` | 関数 / 公開候補 | 静的同名なし | `Any`, `collision`, `diagonal`, `dict`, `first`, `isinstance`, `partial`, `payload`, `require`, `str` |
| 190 | `validate_observation` | 関数 / 公開候補 | 静的同名なし | `Any`, `dict`, `isinstance`, `local`, `obs`, `payload`, `require`, `set`, `str` |
| 204 | `validate_interaction` | 関数 / 公開候補 | 静的同名なし | `Any`, `dict`, `interaction`, `isinstance`, `payload`, `require`, `resource`, `salvage`, `station`, `str` |
| 233 | `validate_warp_exit` | 関数 / 公開候補 | 静的同名なし | `Any`, `dict`, `isinstance`, `payload`, `require`, `str`, `warp` |
| 243 | `validate_game_log` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_EVENTS`, `dict`, `events`, `fields`, `isinstance`, `list`, `log`, `payload`, `require`, `required`, `set`, `str` |
| 255 | `validate_metrics` | 関数 / 公開候補 | 静的同名なし | `Any`, `EXPECTED_METRICS`, `dict`, `isinstance`, `list`, `metrics`, `payload`, `require`, `set`, `str` |
| 261 | `validate` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `engine.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_engine.py` | `Any`, `EXPECTED_DIAGONALS`, `EXPECTED_DIRECTIONS`, `Path`, `coordinate`, `dict`, `isinstance`, `load_json`, `payload`, `payload_or_path`, `refs`, `require`, `str`, `validate_baseline`, `validate_collision`, `validate_cost_units`, `validate_forbidden_terms`, `validate_game_log`, `validate_interaction`, `validate_metrics`, `validate_movement_rules`, `validate_observation`, `validate_turn_rules`, `validate_warp_exit` |
| 294 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `Path`, `ValidationError`, `argparse`, `args`, `argv`, `exc`, `int`, `len`, `list`, `parser`, `payload`, `print`, `str`, `sys`, `validate` |

### `archive/evaluation/srs/validate_phase2_srs_spec.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 6 | `ValidationError` | 型 / 公開候補 | `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_phase1_reference_fixtures.py`, `test_validate_phase1_spec.py` | `ValueError` |
| 10 | `_REQUIRED_SNIPPETS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 29 | `validate` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `engine.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_engine.py` | `FileNotFoundError`, `OSError`, `Path`, `ValidationError`, `_REQUIRED_SNIPPETS`, `exc`, `path`, `snippet`, `text` |

### `display.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 5 | `_OUTER_BORDER` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 6 | `_X_AXIS_LABEL` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 9 | `render_lrs_border_light_map` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py`, `test_display.py`, `test_display_snapshot.py`, `test_integrated_play.py` | `_OUTER_BORDER`, `_X_AXIS_LABEL`, `_render_cell_row`, `_render_horizontal_edge_row`, `engine`, `lines`, `range`, `simulate`, `state`, `str`, `y` |
| 22 | `_render_cell_row` | 関数 / private候補 | 静的同名なし | `_has_known_vertical_rift`, `_lrs_cell_symbol`, `engine`, `int`, `list`, `position`, `range`, `segments`, `simulate`, `state`, `str`, `x`, `y` |
| 32 | `_render_horizontal_edge_row` | 関数 / private候補 | 静的同名なし | `_has_known_horizontal_rift`, `_has_known_vertical_rift`, `content`, `engine`, `int`, `list`, `lower_edge`, `range`, `simulate`, `start`, `state`, `str`, `upper_edge`, `x`, `y` |
| 52 | `_has_known_vertical_rift` | 関数 / private候補 | 静的同名なし | `bool`, `edge`, `engine`, `position_a`, `position_b`, `simulate`, `state` |
| 61 | `_has_known_horizontal_rift` | 関数 / private候補 | 静的同名なし | `bool`, `edge`, `engine`, `position_a`, `position_b`, `simulate`, `state` |
| 70 | `_lrs_cell_symbol` | 関数 / private候補 | 静的同名なし | `engine`, `position`, `simulate`, `state`, `str`, `symbol` |

### `display_reference.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 21 | `make_lrs_display_snapshot_state` | 関数 / 公開候補 | `test_display.py`, `test_display_snapshot.py` | `actual_map`, `cells`, `engine`, `filled_cells`, `horizontal_rift`, `known_cells`, `make_actual_map`, `make_lrs_state`, `simulate`, `vertical_rift` |
| 62 | `expected_lrs_display_snapshot` | 関数 / 公開候補 | `test_display.py`, `test_display_snapshot.py` | `str` |
| 87 | `make_lrs_dense_rift_snapshot_state` | 関数 / 公開候補 | `test_display_snapshot.py` | `actual_map`, `cells`, `edge`, `engine`, `filled_cells`, `hidden_edge`, `known_cells`, `known_edges`, `make_actual_map`, `make_lrs_state`, `range`, `simulate`, `x`, `y` |
| 115 | `expected_lrs_dense_rift_snapshot` | 関数 / 公開候補 | `test_display_snapshot.py` | `str` |
| 140 | `make_srs_display_snapshot_state` | 関数 / 公開候補 | `srs/test_display_snapshot.py`, `srs/test_render.py` | `Direction`, `Position`, `SrsCombatState`, `SrsEnemyTier`, `SrsObjectType`, `SrsTerrainType`, `_replace_srs_cell`, `barrier_positions`, `create_enemy_combat_state`, `enemy`, `floor_positions`, `frozenset`, `known_positions`, `make_srs_state`, `place_object`, `position`, `range`, `replace`, `reveal_positions`, `set`, `state`, `warp_positions`, `x`, `y` |
| 207 | `expected_srs_display_snapshot` | 関数 / 公開候補 | `srs/test_display_snapshot.py`, `srs/test_render.py` | `str` |
| 225 | `make_srs_symbol_contract_snapshot_state` | 関数 / 公開候補 | `srs/test_display_snapshot.py` | `Direction`, `Position`, `SrsCombatState`, `SrsEnemyTier`, `SrsObjectType`, `SrsTerrainType`, `_replace_srs_cell`, `consumed`, `create_enemy_combat_state`, `discovered`, `enemy_position`, `frozenset`, `hidden_position`, `make_srs_state`, `object_id`, `object_type`, `place_object`, `player_position`, `position`, `range`, `replace`, `reveal_positions`, `state`, `visible_enemy`, `visible_objects`, `warp_cells`, `warp_flags`, `x`, `y` |
| 316 | `expected_srs_symbol_contract_snapshot` | 関数 / 公開候補 | `srs/test_display_snapshot.py` | `str` |
| 334 | `_replace_srs_cell` | 関数 / private候補 | 静的同名なし | `Position`, `SrsCell`, `current`, `list`, `object_id`, `position`, `replace`, `row`, `rows`, `state`, `terrain`, `tuple`, `warp_flags` |

### `engine.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 10 | `SCHEMA_VERSION` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `replay_phase1_reference.py` | 未判定 |
| 11 | `MAX_GENERATION_ATTEMPTS` | 代入・定数候補 / 公開候補 | `test_engine.py` | 未判定 |
| 12 | `MIN_INT64` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 13 | `MAX_INT64` | 代入・定数候補 / 公開候補 | `test_engine.py` | 未判定 |
| 15 | `GAME_STATUS_IN_PROGRESS` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `test_engine.py`, `test_event_format.py` | 未判定 |
| 16 | `GAME_STATUS_WON` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | 未判定 |
| 17 | `GAME_STATUS_LOST_FUEL` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | 未判定 |
| 19 | `OUTCOME_MOVED` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `event_format.py`, `test_engine.py` | 未判定 |
| 20 | `OUTCOME_BLOCKED_UNKNOWN_RIFT` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `event_format.py`, `test_engine.py` | 未判定 |
| 21 | `OUTCOME_REJECTED_KNOWN_RIFT` | 代入・定数候補 / 公開候補 | `event_format.py`, `test_engine.py` | 未判定 |
| 22 | `OUTCOME_REJECTED_INSUFFICIENT_FUEL` | 代入・定数候補 / 公開候補 | `event_format.py`, `test_engine.py` | 未判定 |
| 23 | `OUTCOME_INVALID_COMMAND` | 代入・定数候補 / 公開候補 | `event_format.py`, `test_engine.py` | 未判定 |
| 24 | `OUTCOME_OUT_OF_BOUNDS` | 代入・定数候補 / 公開候補 | `event_format.py`, `test_engine.py` | 未判定 |
| 26 | `FINAL_OUTCOME_WON` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 27 | `FINAL_OUTCOME_LOST_FUEL` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 28 | `FINAL_OUTCOME_ABORTED_TURN_LIMIT` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `test_engine.py` | 未判定 |
| 29 | `FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `test_engine.py`, `test_evaluate_policies.py` | 未判定 |
| 31 | `ROUTE_OPEN` | 代入・定数候補 / 公開候補 | `integrated_play.py`, `test_display.py`, `test_engine.py`, `test_integrated_play.py` | 未判定 |
| 32 | `ROUTE_RIFT` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `display.py`, `display_reference.py`, `test_evaluate_policies.py`, `test_integrated_play.py` | 未判定 |
| 34 | `RESOURCE_CELL` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `display.py` | 未判定 |
| 35 | `BASE_CELL` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py` | 未判定 |
| 36 | `HOME_CELL` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 38 | `SUPPLY_RESULT_NONE` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `event_format.py`, `test_event_format.py` | 未判定 |
| 39 | `SUPPLY_RESULT_BASE_REFUELED` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | 未判定 |
| 40 | `SUPPLY_RESULT_BASE_ALREADY_FULL` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | 未判定 |
| 41 | `SUPPLY_RESULT_RESOURCE_REFUELED` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | 未判定 |
| 42 | `SUPPLY_RESULT_RESOURCE_ALREADY_FULL` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | 未判定 |
| 43 | `SUPPLY_RESULT_RESOURCE_ALREADY_USED` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | 未判定 |
| 45 | `COMMAND_DELTAS` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py` | 未判定 |
| 52 | `VALID_CELL_SYMBOLS` | 代入・定数候補 / 公開候補 | `display.py` | 未判定 |
| 54 | `CandidateGenerator` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 55 | `ReachabilityPredicate` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 59 | `GameSettings` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/test_play.py`, `replay_phase1_reference.py`, `test_engine.py` | `ValueError`, `dataclass`, `float`, `int`, `self`, `simulate` |
| 70 | `GameSettings.validate` | メソッド / 公開候補 | `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `replay_phase1_reference.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_engine.py` | `ValueError`, `self`, `simulate` |
| 86 | `DEFAULT_SETTINGS` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | 未判定 |
| 90 | `ActualMap` | 型 / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `dataclass`, `simulate`, `tuple` |
| 98 | `SupplySource` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `test_engine.py` | `dataclass`, `dict`, `object`, `position_to_dict`, `self`, `simulate`, `str` |
| 102 | `SupplySource.to_dict` | メソッド / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `dict`, `object`, `position_to_dict`, `self`, `str` |
| 110 | `DiscoveredCell` | 型 / 公開候補 | `event_format.py`, `test_engine.py` | `dataclass`, `dict`, `object`, `position_to_dict`, `self`, `simulate`, `str` |
| 114 | `DiscoveredCell.to_dict` | メソッド / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `dict`, `object`, `position_to_dict`, `self`, `str` |
| 122 | `GameState` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `display.py`, `display_reference.py`, `hud.py`, `integrated_play.py`, `test_display.py`, `test_engine.py` | `ActualMap`, `GameSettings`, `SupplySource`, `dataclass`, `dict`, `field`, `int`, `list`, `set`, `simulate`, `str` |
| 147 | `GenerationErrorInfo` | 型 / 公開候補 | 静的同名なし | `dataclass`, `dict`, `int`, `object`, `self`, `str` |
| 155 | `GenerationErrorInfo.to_dict` | メソッド / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `dict`, `object`, `self`, `str` |
| 167 | `TurnEvent` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `event_format.py`, `test_event_format.py` | `DiscoveredCell`, `SupplySource`, `bool`, `cell`, `dataclass`, `dict`, `int`, `object`, `optional_position_to_dict`, `optional_supply_source_to_dict`, `position_to_dict`, `self`, `simulate`, `str`, `tuple` |
| 187 | `TurnEvent.to_dict` | メソッド / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `cell`, `dict`, `object`, `optional_position_to_dict`, `optional_supply_source_to_dict`, `position_to_dict`, `self`, `str` |
| 211 | `FinalSummary` | 型 / 公開候補 | 静的同名なし | `SupplySource`, `dataclass`, `dict`, `int`, `object`, `optional_supply_source_to_dict`, `position`, `position_to_dict`, `positions_to_sorted_dicts`, `self`, `set`, `simulate`, `str`, `tuple` |
| 226 | `FinalSummary.to_dict` | メソッド / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `dict`, `object`, `optional_supply_source_to_dict`, `position`, `position_to_dict`, `positions_to_sorted_dicts`, `self`, `set`, `str` |
| 245 | `SupplyResolution` | 型 / 公開候補 | 静的同名なし | `SupplySource`, `dataclass`, `int`, `str` |
| 254 | `GameLog` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `replay_phase1_reference.py` | `FinalSummary`, `GameSettings`, `GenerationErrorInfo`, `TurnEvent`, `dataclass`, `dict`, `event`, `int`, `json`, `object`, `self`, `settings_to_dict`, `str`, `tuple` |
| 265 | `GameLog.to_dict` | メソッド / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `dict`, `event`, `object`, `self`, `settings_to_dict`, `str` |
| 278 | `GameLog.to_json` | メソッド / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_engine.py` | `json`, `self`, `str` |
| 282 | `GenerationError` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `replay_phase1_reference.py`, `test_engine.py`, `test_evaluate_policies.py` | `GenerationErrorInfo`, `ValueError`, `attempts`, `int`, `last_candidate_seed`, `message`, `reason`, `requested_seed`, `self`, `str`, `super` |
| 283 | `GenerationError.__init__` | メソッド / private候補 | `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py` | `attempts`, `int`, `last_candidate_seed`, `message`, `reason`, `requested_seed`, `self`, `str`, `super` |
| 298 | `GenerationError.to_info` | メソッド / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `replay_phase1_reference.py` | `GenerationErrorInfo`, `self`, `str` |
| 309 | `validate_actual_map` | 関数 / 公開候補 | `test_engine.py` | `ActualMap`, `BASE_CELL`, `GameSettings`, `HOME_CELL`, `RESOURCE_CELL`, `VALID_CELL_SYMBOLS`, `ValueError`, `abs`, `actual_map`, `actual_positions`, `base_cells`, `edge`, `expected_positions`, `extra_positions`, `goal`, `len`, `missing_positions`, `normalized`, `normalized_rift_edges`, `position`, `range`, `resource_cells`, `resource_positions`, `set`, `settings`, `simulate`, `sorted`, `start`, `symbol`, `tuple`, `x`, `y` |
| 368 | `create_game_from_actual_map` | 関数 / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `ActualMap`, `DEFAULT_SETTINGS`, `GAME_STATUS_IN_PROGRESS`, `GameSettings`, `GameState`, `actual_map`, `determine_game_status`, `effective_seed`, `int`, `requested_seed`, `reroll_count`, `reveal_neighborhood`, `set`, `settings`, `state`, `validate_actual_map` |
| 406 | `create_game` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `integrated_play.py`, `test_engine.py` | `ActualMap`, `DEFAULT_SETTINGS`, `GameSettings`, `GameState`, `actual_map`, `create_game_from_actual_map`, `create_playable_map`, `dict`, `effective_seed`, `galactic_map`, `int`, `requested_seed`, `reroll_count`, `settings`, `tuple` |
| 424 | `run_commands` | 関数 / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `DEFAULT_SETTINGS`, `GameLog`, `GameSettings`, `GenerationError`, `Iterable`, `SCHEMA_VERSION`, `commands`, `create_game`, `exc`, `int`, `max_turns`, `requested_seed`, `run_state_commands`, `settings`, `simulate`, `state`, `str` |
| 449 | `run_state_commands` | 関数 / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION`, `FINAL_OUTCOME_ABORTED_TURN_LIMIT`, `GAME_STATUS_IN_PROGRESS`, `GameLog`, `GameState`, `Iterable`, `StopIteration`, `TurnEvent`, `apply_command`, `build_game_log`, `command`, `command_iter`, `commands`, `events`, `final_outcome_for_status`, `initial_state`, `int`, `iter`, `list`, `max_turns`, `next`, `simulate`, `snapshot_state`, `state`, `str` |
| 495 | `apply_command` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `test_engine.py`, `test_event_format.py` | `COMMAND_DELTAS`, `GAME_STATUS_IN_PROGRESS`, `GameState`, `OUTCOME_BLOCKED_UNKNOWN_RIFT`, `OUTCOME_INVALID_COMMAND`, `OUTCOME_MOVED`, `OUTCOME_OUT_OF_BOUNDS`, `OUTCOME_REJECTED_INSUFFICIENT_FUEL`, `OUTCOME_REJECTED_KNOWN_RIFT`, `ROUTE_OPEN`, `ROUTE_RIFT`, `SUPPLY_RESULT_NONE`, `TurnEvent`, `ValueError`, `attempted_position`, `command`, `destination_symbol`, `determine_game_status`, `discovered_cells`, `edge`, `from_position`, `fuel_before`, `fuel_cost`, `is_inside_board`, `is_rift_edge`, `maybe_apply_supply`, `move_position`, `normalized_command`, `reveal_neighborhood`, `route_state`, `simulate`, `state`, `str`, `supply_resolution` |
| 687 | `create_playable_map` | 関数 / 公開候補 | `replay_phase1_reference.py`, `test_engine.py` | `CandidateGenerator`, `GameSettings`, `GenerationError`, `MAX_GENERATION_ATTEMPTS`, `ReachabilityPredicate`, `add_seed_offset`, `attempt`, `candidate_seed`, `galactic_map`, `generate_candidate`, `int`, `is_goal_reachable`, `is_reachable`, `last_candidate_seed`, `range`, `requested_seed`, `settings`, `simulate`, `tuple` |
| 718 | `add_seed_offset` | 関数 / 公開候補 | `test_engine.py` | `GenerationError`, `MAX_INT64`, `MIN_INT64`, `candidate`, `int`, `last_candidate_seed`, `offset`, `seed` |
| 732 | `is_goal_reachable` | 関数 / 公開候補 | 静的同名なし | `bool`, `galactic_map`, `set`, `simulate` |
| 744 | `maybe_apply_supply` | 関数 / 公開候補 | 静的同名なし | `BASE_CELL`, `GameState`, `RESOURCE_CELL`, `SUPPLY_RESULT_NONE`, `SupplyResolution`, `apply_base_supply`, `apply_resource_supply`, `destination_symbol`, `position`, `simulate`, `state`, `str` |
| 762 | `apply_base_supply` | 関数 / 公開候補 | `test_engine.py` | `BASE_CELL`, `GameState`, `SUPPLY_RESULT_BASE_ALREADY_FULL`, `SUPPLY_RESULT_BASE_REFUELED`, `SupplyResolution`, `SupplySource`, `fuel_before_supply`, `position`, `simulate`, `source`, `state`, `supply_amount` |
| 791 | `apply_resource_supply` | 関数 / 公開候補 | `test_engine.py` | `GameState`, `RESOURCE_CELL`, `SUPPLY_RESULT_RESOURCE_ALREADY_FULL`, `SUPPLY_RESULT_RESOURCE_ALREADY_USED`, `SUPPLY_RESULT_RESOURCE_REFUELED`, `SupplyResolution`, `SupplySource`, `fuel_before_supply`, `min`, `position`, `simulate`, `source`, `state`, `supply_amount` |
| 833 | `reveal_neighborhood` | 関数 / 公開候補 | `integrated_play.py` | `DiscoveredCell`, `GameState`, `cell`, `center`, `discovered`, `int`, `is_inside_board`, `list`, `position`, `radius`, `range`, `simulate`, `sorted`, `state`, `symbol`, `tuple`, `x`, `y` |
| 852 | `determine_game_status` | 関数 / 公開候補 | `integrated_play.py`, `test_engine.py` | `GAME_STATUS_IN_PROGRESS`, `GAME_STATUS_LOST_FUEL`, `GAME_STATUS_WON`, `GameState`, `can_continue`, `simulate`, `state`, `str` |
| 860 | `can_continue` | 関数 / 公開候補 | 静的同名なし | `GameState`, `bool`, `edge`, `is_rift_edge`, `neighbor`, `simulate`, `state`, `terrain_symbol` |
| 871 | `is_rift_edge` | 関数 / 公開候補 | 静的同名なし | `GameState`, `bool`, `edge`, `simulate`, `state` |
| 875 | `move_position` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py` | `delta`, `int`, `position`, `simulate`, `tuple` |
| 879 | `is_inside_board` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py`, `test_integrated_play.py` | `bool`, `position`, `simulate`, `x`, `y` |
| 884 | `final_outcome_for_status` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py` | `FINAL_OUTCOME_LOST_FUEL`, `FINAL_OUTCOME_WON`, `GAME_STATUS_LOST_FUEL`, `GAME_STATUS_WON`, `ValueError`, `status`, `str` |
| 892 | `build_game_log` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/play.py` | `FinalSummary`, `GameLog`, `GameSettings`, `GameState`, `SCHEMA_VERSION`, `TurnEvent`, `dict`, `events`, `final_outcome`, `initial_state`, `int`, `list`, `object`, `requested_seed`, `settings`, `sorted`, `state`, `str`, `tuple` |
| 928 | `snapshot_state` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/play.py` | `GameState`, `actual_map_to_dict`, `dict`, `known_cells_to_dict`, `known_routes_to_dict`, `object`, `optional_supply_source_to_dict`, `position_to_dict`, `positions_to_sorted_dicts`, `state`, `str` |
| 951 | `settings_to_dict` | 関数 / 公開候補 | 静的同名なし | `GameSettings`, `dict`, `object`, `position_to_dict`, `settings`, `str` |
| 965 | `actual_map_to_dict` | 関数 / 公開候補 | 静的同名なし | `ActualMap`, `actual_map`, `cells_to_sorted_rows`, `dict`, `edge`, `edge_to_dict`, `object`, `position`, `position_to_dict`, `sorted`, `str` |
| 977 | `known_cells_to_dict` | 関数 / 公開候補 | 静的同名なし | `dict`, `known_cells`, `list`, `object`, `position`, `position_to_dict`, `simulate`, `sorted`, `str` |
| 987 | `known_routes_to_dict` | 関数 / 公開候補 | 静的同名なし | `dict`, `edge`, `edge_to_dict`, `known_routes`, `list`, `object`, `simulate`, `sorted`, `str` |
| 997 | `cells_to_sorted_rows` | 関数 / 公開候補 | 静的同名なし | `cells`, `dict`, `list`, `object`, `position`, `position_to_dict`, `simulate`, `sorted`, `str` |
| 1007 | `positions_to_sorted_dicts` | 関数 / 公開候補 | 静的同名なし | `dict`, `int`, `list`, `position`, `position_to_dict`, `positions`, `set`, `simulate`, `sorted`, `str` |
| 1011 | `position_to_dict` | 関数 / 公開候補 | 静的同名なし | `dict`, `int`, `position`, `simulate`, `str` |
| 1018 | `optional_position_to_dict` | 関数 / 公開候補 | 静的同名なし | `dict`, `int`, `position`, `position_to_dict`, `simulate`, `str` |
| 1024 | `optional_supply_source_to_dict` | 関数 / 公開候補 | 静的同名なし | `SupplySource`, `dict`, `object`, `source`, `str` |
| 1030 | `edge_to_dict` | 関数 / 公開候補 | 静的同名なし | `dict`, `edge`, `object`, `position_to_dict`, `simulate`, `str` |

### `event_format.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 8 | `format_lrs_event_summary` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `test_event_format.py` | `_direction_for_event`, `_format_position`, `engine`, `event`, `str` |
| 28 | `format_lrs_debug_event` | 関数 / 公開候補 | `test_event_format.py` | `_format_discovered_cells`, `_format_position`, `engine`, `event`, `len`, `str`, `tokens` |
| 57 | `_direction_for_event` | 関数 / private候補 | 静的同名なし | `delta_map`, `dx`, `dy`, `engine`, `event`, `str` |
| 71 | `_format_position` | 関数 / private候補 | 静的同名なし | `position`, `simulate`, `str` |
| 75 | `_format_discovered_cells` | 関数 / private候補 | 静的同名なし | `Iterable`, `_format_position`, `cell`, `cells`, `engine`, `str` |

### `hud.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 12 | `_SRS_CONTRACTS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 14 | `_DIRECTION_ORDER` | 代入・定数候補 / private候補 | `archive/evaluation/srs/evaluate_policies.py` | 未判定 |
| 21 | `_LRS_SYMBOL_TO_SECTOR_TYPE` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 33 | `_REWARD_LABELS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 41 | `CompactHudContext` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py`, `srs/run_manual_eval.py`, `test_hud.py` | `dataclass`, `engine`, `srs_model`, `str` |
| 49 | `render_compact_hud` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py`, `srs/run_manual_eval.py`, `test_hud.py` | `CompactHudContext`, `_render_combat_line`, `_render_fuel_line`, `_render_last_line`, `_render_player_line`, `_render_reward_line`, `_render_sector_line`, `_render_turn_line`, `_render_warp_line`, `context`, `lines`, `str` |
| 64 | `_render_sector_line` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `_lrs_coordinate_text`, `_pad`, `_sector_type_text`, `_sensor_range_text`, `_srs_coordinate_text`, `context`, `lrs_coord`, `sector_type`, `sensor`, `srs_coord`, `str` |
| 77 | `_render_turn_line` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `_cost_mode_text`, `_pad`, `context`, `cost_mode`, `lrs_turn`, `srs_turn`, `str` |
| 88 | `_render_fuel_line` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `_fuel_text`, `_pad`, `_status_text`, `context`, `fuel`, `status`, `str` |
| 94 | `_render_player_line` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `_pad`, `context`, `player`, `str` |
| 106 | `_render_combat_line` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `_display_position_text`, `_select_enemy`, `combat_state`, `context`, `enemy`, `enemy_position`, `str` |
| 119 | `_render_warp_line` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `_warp_summary_text`, `context`, `str`, `summary` |
| 124 | `_render_reward_line` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `_reward_summary_text`, `context`, `str`, `summary` |
| 129 | `_render_last_line` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `context`, `str` |
| 133 | `_lrs_coordinate_text` | 関数 / private候補 | 静的同名なし | `engine`, `state`, `str` |
| 139 | `_sector_type_text` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `_LRS_SYMBOL_TO_SECTOR_TYPE`, `context`, `str`, `symbol` |
| 150 | `_srs_coordinate_text` | 関数 / private候補 | 静的同名なし | `_display_position_text`, `srs_model`, `state`, `str` |
| 156 | `_sensor_range_text` | 関数 / private候補 | 静的同名なし | `_SRS_CONTRACTS`, `cell`, `size`, `srs_engine`, `srs_model`, `state`, `str` |
| 166 | `_cost_mode_text` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `context`, `str` |
| 172 | `_fuel_text` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `context`, `str` |
| 180 | `_status_text` | 関数 / private候補 | 静的同名なし | `CompactHudContext`, `context`, `str` |
| 188 | `_select_enemy` | 関数 / private候補 | 静的同名なし | `combat_state`, `iter`, `next`, `srs_model`, `target_id` |
| 195 | `_warp_summary_text` | 関数 / private候補 | 静的同名なし | `_direction_text`, `_display_position_text`, `_visible_blocked_direction`, `blocked_direction`, `cell`, `directions`, `srs_model`, `state`, `str` |
| 208 | `_visible_blocked_direction` | 関数 / private候補 | 静的同名なし | `_DIRECTION_ORDER`, `_step_position`, `direction`, `neighbor`, `player`, `srs_model`, `state`, `str` |
| 223 | `_reward_summary_text` | 関数 / private候補 | 静的同名なし | `_reward_detection_text`, `_visible_reward_object`, `abs`, `candidates`, `cell`, `item`, `list`, `min`, `player`, `player_cell`, `player_reward`, `position`, `reward`, `srs_model`, `state`, `str` |
| 254 | `_visible_reward_object` | 関数 / private候補 | 静的同名なし | `_REWARD_LABELS`, `object_id`, `object_state`, `srs_model`, `state`, `str` |
| 268 | `_reward_detection_text` | 関数 / private候補 | 静的同名なし | `_REWARD_LABELS`, `_display_position_text`, `label`, `object_state`, `srs_model`, `str` |
| 273 | `_display_position_text` | 関数 / private候補 | `srs/event_format.py` | `display_x`, `display_y`, `position`, `srs_model`, `str`, `to_display_position` |
| 278 | `_direction_text` | 関数 / private候補 | 静的同名なし | `_DIRECTION_ORDER`, `direction`, `directions`, `frozenset`, `srs_model`, `str` |
| 282 | `_step_position` | 関数 / private候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/engine.py`, `srs/test_engine_movement.py` | `deltas`, `direction`, `dx`, `dy`, `position`, `srs_model` |
| 296 | `_pad` | 関数 / private候補 | 静的同名なし | `int`, `len`, `max`, `min_width`, `str`, `value` |

### `integrated_play.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 33 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 34 | `SRS_CONTRACTS` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 37 | `COMMAND_LOOK` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 38 | `COMMAND_STATUS` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 39 | `COMMAND_HELP` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 40 | `COMMAND_QUIT` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 41 | `COMMAND_MOVE` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 42 | `COMMAND_INTERACT` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 43 | `COMMAND_EXIT` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 44 | `COMMAND_UNKNOWN` | 代入・定数候補 / 公開候補 | `test_integrated_play.py` | 未判定 |
| 46 | `_COMMAND_DIRECTIONS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 47 | `_SRS_START_POSITION` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 48 | `_DEFAULT_SRS_FUEL` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 49 | `_DEFAULT_SRS_MAX_FUEL` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 50 | `_DIRECTION_ENUM` | 代入・定数候補 / private候補 | `test_integrated_play.py` | 未判定 |
| 56 | `_LRS_DIRECTION_DELTAS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 59 | `CliArgumentParser` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/play.py` | `TextIO`, `argparse`, `kwargs`, `message`, `object`, `self`, `stderr`, `str`, `super` |
| 60 | `CliArgumentParser.__init__` | メソッド / private候補 | `archive/evaluation/phase1_lrs/play.py`, `engine.py` | `TextIO`, `kwargs`, `object`, `self`, `stderr`, `super` |
| 64 | `CliArgumentParser._print_message` | メソッド / private候補 | `archive/evaluation/phase1_lrs/play.py` | `TextIO`, `message`, `self`, `str`, `super` |
| 69 | `IntegratedCommand` | 型 / 公開候補 | `test_integrated_play.py` | `dataclass`, `str`, `tuple` |
| 76 | `IntegratedCommandResult` | 型 / 公開候補 | `test_integrated_play.py` | `bool`, `dataclass`, `str`, `tuple` |
| 86 | `IntegratedGameState` | 型 / 公開候補 | `test_integrated_play.py` | `bool`, `dataclass`, `lrs_engine`, `srs_model`, `str` |
| 93 | `CommandInputInterrupted` | 型 / 公開候補 | 静的同名なし | `Exception` |
| 97 | `build_parser` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/play.py` | `CliArgumentParser`, `TextIO`, `argparse`, `int`, `parser`, `stderr` |
| 106 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Sequence`, `SystemExit`, `TextIO`, `any`, `argparse`, `argument`, `argv`, `build_parser`, `parser`, `stderr`, `str` |
| 114 | `parse_integrated_command` | 関数 / 公開候補 | `test_integrated_play.py` | `COMMAND_EXIT`, `COMMAND_HELP`, `COMMAND_INTERACT`, `COMMAND_LOOK`, `COMMAND_MOVE`, `COMMAND_QUIT`, `COMMAND_STATUS`, `COMMAND_UNKNOWN`, `IntegratedCommand`, `_COMMAND_DIRECTIONS`, `_normalize_command_text`, `len`, `normalized`, `raw`, `str`, `tokens`, `tuple` |
| 137 | `create_integrated_game` | 関数 / 公開候補 | `test_integrated_play.py` | `IntegratedGameState`, `_create_srs_for_sector`, `int`, `lrs_engine`, `lrs_state`, `seed`, `srs_state` |
| 147 | `execute_integrated_command` | 関数 / 公開候補 | `test_integrated_play.py` | `COMMAND_EXIT`, `COMMAND_HELP`, `COMMAND_INTERACT`, `COMMAND_LOOK`, `COMMAND_MOVE`, `COMMAND_QUIT`, `COMMAND_STATUS`, `COMMAND_UNKNOWN`, `IntegratedCommand`, `IntegratedCommandResult`, `IntegratedGameState`, `_execute_exit_command`, `_execute_interact_command`, `_execute_move_command`, `command`, `state` |
| 189 | `render_integrated_response` | 関数 / 公開候補 | `test_integrated_play.py` | `CompactHudContext`, `IntegratedCommandResult`, `IntegratedGameState`, `blocks`, `render_compact_hud`, `render_display_map`, `render_lrs_border_light_map`, `result`, `state`, `str` |
| 216 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `CommandInputInterrupted`, `IntegratedCommandResult`, `Sequence`, `SystemExit`, `TextIO`, `_read_command_line`, `args`, `argv`, `command`, `create_integrated_game`, `effective_argv`, `effective_stderr`, `effective_stdin`, `effective_stdout`, `exc`, `execute_integrated_command`, `initial_result`, `initial_summary`, `int`, `isinstance`, `line`, `list`, `parse_args`, `parse_integrated_command`, `render_integrated_response`, `result`, `state`, `stderr`, `stdin`, `stdout`, `str`, `sys` |
| 258 | `_normalize_command_text` | 関数 / private候補 | 静的同名なし | `raw`, `re`, `str`, `stripped` |
| 263 | `_clean_command_input` | 関数 / private候補 | `test_integrated_play.py` | `character`, `cleaned`, `list`, `ord`, `str`, `text` |
| 276 | `_read_command_line` | 関数 / private候補 | 静的同名なし | `CommandInputInterrupted`, `TextIO`, `UnicodeDecodeError`, `_clean_command_input`, `exc`, `line`, `stdin`, `str` |
| 286 | `_all_directions` | 関数 / private候補 | 静的同名なし | `Sequence`, `_COMMAND_DIRECTIONS`, `all`, `bool`, `str`, `token`, `tokens` |
| 290 | `_execute_move_command` | 関数 / private候補 | 静的同名なし | `COMMAND_MOVE`, `IntegratedCommand`, `IntegratedCommandResult`, `IntegratedGameState`, `SRS_CONTRACTS`, `_DIRECTION_ENUM`, `_all_directions`, `_format_summary_lines`, `_movement_result_accepted`, `command`, `direction`, `previous_position`, `result`, `route`, `srs_engine`, `srs_model`, `state`, `summary`, `summary_lines`, `tuple` |
| 327 | `_execute_interact_command` | 関数 / private候補 | 静的同名なし | `COMMAND_INTERACT`, `IntegratedCommandResult`, `IntegratedGameState`, `SRS_CONTRACTS`, `_display_srs_position`, `_find_interaction_target_object_id`, `_format_summary_lines`, `_interaction_result_accepted`, `combat`, `result`, `srs_engine`, `srs_model`, `state`, `summary`, `summary_lines`, `target_object_id`, `tuple` |
| 372 | `_format_summary_lines` | 関数 / private候補 | 静的同名なし | `Sequence`, `event`, `events`, `list`, `srs_event_format`, `srs_model`, `str`, `summary_lines` |
| 379 | `_movement_result_accepted` | 関数 / private候補 | 静的同名なし | `bool`, `result`, `srs_engine`, `srs_model` |
| 385 | `_interaction_result_accepted` | 関数 / private候補 | 静的同名なし | `bool`, `result`, `srs_engine`, `srs_model` |
| 391 | `_find_interaction_target_object_id` | 関数 / private候補 | `test_integrated_play.py` | `_interaction_range_for_object`, `_object_is_interactable_from_player`, `candidates`, `int`, `interaction_range`, `list`, `object_id`, `object_state`, `player_position`, `priority`, `srs_model`, `state`, `str`, `tuple` |
| 415 | `_interaction_range_for_object` | 関数 / private候補 | 静的同名なし | `Mapping`, `SRS_CONTRACTS`, `contract`, `interaction_range`, `isinstance`, `object_type`, `srs_model`, `str` |
| 427 | `_object_is_interactable_from_player` | 関数 / private候補 | 静的同名なし | `abs`, `bool`, `dx`, `dy`, `interaction_range`, `object_position`, `player_position`, `srs_model`, `str` |
| 442 | `_execute_exit_command` | 関数 / private候補 | 静的同名なし | `COMMAND_EXIT`, `IntegratedCommand`, `IntegratedCommandResult`, `IntegratedGameState`, `SRS_CONTRACTS`, `_COMMAND_DIRECTIONS`, `_DIRECTION_ENUM`, `_apply_lrs_exit_move`, `_create_srs_for_sector`, `_display_lrs_position`, `_display_srs_position`, `_exit_destination`, `_normalize_lrs_edge`, `_opposite_direction`, `_warp_exit_rejected_summary`, `_warp_exit_result_accepted`, `command`, `copy`, `destination_srs`, `direction`, `edge`, `entered_sector_type`, `lrs_engine`, `lrs_state`, `moved_position`, `new_lrs_position`, `next_lrs`, `old_lrs_position`, `old_position`, `previous_srs_position`, `srs_engine`, `srs_model`, `state`, `summary`, `summary_lines`, `warp_result` |
| 526 | `_warp_exit_result_accepted` | 関数 / private候補 | 静的同名なし | `bool`, `result`, `srs_engine`, `srs_model` |
| 532 | `_warp_exit_rejected_summary` | 関数 / private候補 | 静的同名なし | `_display_srs_position`, `direction`, `position`, `srs_model`, `str` |
| 539 | `_apply_lrs_exit_move` | 関数 / private候補 | 静的同名なし | `_exit_destination`, `_normalize_lrs_edge`, `direction`, `edge`, `int`, `lrs_engine`, `new_position`, `old_position`, `state`, `str`, `tuple` |
| 557 | `_exit_destination` | 関数 / private候補 | `test_integrated_play.py` | `_LRS_DIRECTION_DELTAS`, `direction`, `int`, `lrs_engine`, `position`, `str`, `tuple` |
| 561 | `_normalize_lrs_edge` | 関数 / private候補 | `test_integrated_play.py` | `goal`, `int`, `lrs_engine`, `start`, `tuple` |
| 568 | `_opposite_direction` | 関数 / private候補 | `test_integrated_play.py` | `direction`, `opposites`, `str` |
| 578 | `_display_lrs_position` | 関数 / private候補 | 静的同名なし | `int`, `position`, `str`, `tuple` |
| 582 | `_display_srs_position` | 関数 / private候補 | 静的同名なし | `position`, `srs_model`, `str` |
| 586 | `_sector_descriptor` | 関数 / private候補 | `srs/run_fixture.py`, `test_integrated_play.py` | `_DIRECTION_ENUM`, `_SRS_START_POSITION`, `_exit_destination`, `_normalize_lrs_edge`, `allowed`, `board`, `direction`, `entry_direction`, `frozenset`, `int`, `lrs_engine`, `mapping`, `name`, `neighbor`, `position`, `rifts`, `set`, `srs_generate`, `srs_model`, `state`, `str`, `symbol`, `tuple` |
| 620 | `_create_srs_for_sector` | 関数 / private候補 | `test_integrated_play.py` | `SRS_CONTRACTS`, `_DEFAULT_SRS_FUEL`, `_DEFAULT_SRS_MAX_FUEL`, `_sector_descriptor`, `descriptor`, `entry_direction`, `generated`, `int`, `lrs_engine`, `position`, `replace`, `source`, `srs_engine`, `srs_generate`, `srs_model`, `state`, `str`, `tuple` |

### `replay_phase1_reference.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 9 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 18 | `load_fixture_file` | 関数 / 公開候補 | `test_phase1_reference_fixtures.py` | `Any`, `FileNotFoundError`, `Path`, `ValueError`, `dict`, `exc`, `fixture_path`, `isinstance`, `json`, `path`, `payload`, `str` |
| 31 | `settings_from_dict` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValueError`, `dict`, `engine`, `expected_keys`, `float`, `int`, `isinstance`, `position_from_dict`, `set`, `settings`, `sorted`, `value` |
| 62 | `actual_map_from_dict` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValueError`, `cell_value`, `cells`, `cells_value`, `dict`, `edge_value`, `engine`, `enumerate`, `expected_keys`, `goal`, `index`, `isinstance`, `len`, `list`, `position`, `position_from_dict`, `position_value`, `resource_positions`, `resource_positions_value`, `rift_edges`, `rift_edges_value`, `set`, `simulate`, `sorted`, `start`, `str`, `symbol`, `tuple`, `value` |
| 111 | `replay_fixture` | 関数 / 公開候補 | `test_phase1_reference_fixtures.py` | `Any`, `AssertionError`, `ValueError`, `actual_initial_map`, `actual_map`, `actual_map_from_dict`, `actual_turns`, `all`, `assert_partial_match`, `build_actual_final`, `command`, `commands`, `dict`, `effective_seed`, `engine`, `event`, `exc`, `fixture`, `generation_stub`, `int`, `isinstance`, `list`, `log`, `max_turns`, `mode`, `name`, `replay_generation_error_fixture`, `requested_seed`, `reroll_count`, `settings`, `settings_from_dict`, `state`, `str`, `type` |
| 170 | `assert_partial_match` | 関数 / 公開候補 | 静的同名なし | `Any`, `AssertionError`, `actual`, `assert_partial_match`, `dict`, `enumerate`, `expected`, `expected_item`, `expected_value`, `index`, `isinstance`, `key`, `len`, `list`, `path`, `str`, `type` |
| 198 | `replay_all` | 関数 / 公開候補 | `test_phase1_reference_fixtures.py` | `Path`, `fixture`, `fixture_path`, `fixtures`, `load_fixture_file`, `path`, `payload`, `replay_fixture`, `str`, `validate_phase1_spec` |
| 207 | `position_from_dict` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValueError`, `bool`, `dict`, `int`, `isinstance`, `label`, `set`, `simulate`, `str`, `value`, `x`, `y` |
| 219 | `build_actual_final` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValueError`, `dict`, `engine`, `final`, `log`, `str` |
| 229 | `replay_generation_error_fixture` | 関数 / 公開候補 | 静的同名なし | `Any`, `ValueError`, `actual_map`, `all`, `bool`, `commands`, `dict`, `effective_seed`, `engine`, `exc`, `float`, `galactic_map`, `generate_candidate`, `generation_stub`, `index`, `int`, `is_reachable`, `isinstance`, `item`, `len`, `list`, `max_turns`, `min`, `reachable_sequence`, `requested_seed`, `reroll_count`, `resource_count`, `rift_density`, `sequence_index`, `settings`, `simulate`, `state`, `str`, `tuple` |
| 293 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `Path`, `argparse`, `argv`, `list`, `parser`, `str` |
| 299 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `simulate.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `AssertionError`, `ValueError`, `args`, `argv`, `exc`, `int`, `list`, `parse_args`, `print`, `replay_all`, `str`, `sys`, `validate_phase1_spec` |

### `simulate.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 13 | `WIDTH` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `display.py`, `engine.py`, `test_engine.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | 未判定 |
| 14 | `HEIGHT` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `display.py`, `engine.py`, `test_engine.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | 未判定 |
| 15 | `DEFAULT_SEED` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 16 | `DEFAULT_RESOURCE_COUNT` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py`, `engine.py` | 未判定 |
| 17 | `DEFAULT_RIFT_DENSITY` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py`, `engine.py` | 未判定 |
| 18 | `DEFAULT_INITIAL_FUEL` | 代入・定数候補 / 公開候補 | `engine.py` | 未判定 |
| 19 | `DEFAULT_BASE_SUPPLY` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 20 | `DEFAULT_RESOURCE_SUPPLY` | 代入・定数候補 / 公開候補 | `engine.py` | 未判定 |
| 21 | `TOTAL_UNDIRECTED_EDGES` | 代入・定数候補 / 公開候補 | `test_simulate.py` | 未判定 |
| 23 | `SPECIAL_S` | 代入・定数候補 / 公開候補 | `engine.py`, `test_engine.py`, `test_simulate.py` | 未判定 |
| 24 | `SPECIAL_H` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py`, `engine.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_simulate.py` | 未判定 |
| 25 | `CENTRAL_B_CANDIDATES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 26 | `TERRAIN_SYMBOLS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 27 | `TERRAIN_WEIGHTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 28 | `TERRAIN_COSTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 39 | `Position` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `display.py`, `display_reference.py`, `engine.py`, `event_format.py`, `hud.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/encounter.py`, `srs/engine.py`, `srs/event_format.py`, `srs/generate.py`, `srs/model.py`, `srs/render.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixture_regression.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `srs/test_sector_exit_contract.py`, `test_engine.py`, `test_hud.py`, `test_integrated_play.py`, `test_simulate.py` | 未判定 |
| 40 | `Cells` | 代入・定数候補 / 公開候補 | `engine.py`, `replay_phase1_reference.py`, `test_engine.py`, `test_simulate.py` | 未判定 |
| 41 | `Edge` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `engine.py`, `replay_phase1_reference.py`, `test_engine.py`, `test_simulate.py` | 未判定 |
| 42 | `CostFunction` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 46 | `GalacticMap` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py`, `engine.py`, `replay_phase1_reference.py`, `test_engine.py`, `test_simulate.py` | `Cells`, `Edge`, `Position`, `dataclass`, `float`, `int`, `list`, `tuple` |
| 57 | `PathResult` | 型 / 公開候補 | `test_simulate.py` | `dataclass`, `int` |
| 63 | `PathAnalysis` | 型 / 公開候補 | 静的同名なし | `bool`, `dataclass`, `int` |
| 76 | `CostContributionAnalysis` | 型 / 公開候補 | `test_simulate.py` | `dataclass`, `int` |
| 85 | `FuelAnalysis` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py`, `test_fuel_metrics.py` | `Position`, `bool`, `dataclass`, `int` |
| 99 | `LegCost` | 型 / 公開候補 | 静的同名なし | `Position`, `dataclass`, `int`, `property`, `self` |
| 105 | `LegCost.total_cost` | メソッド / 公開候補 | 静的同名なし | `int`, `property`, `self` |
| 109 | `VERDICT_REJECT_TOO_HARD` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 110 | `VERDICT_REJECT_BASE_MANDATORY` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 111 | `VERDICT_ACCEPT` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 112 | `VERDICT_PRIORITY_ORDER` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py` | 未判定 |
| 117 | `ACCEPT_NOTE` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 120 | `parse_args` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_evaluate_policies.py`, `test_simulate.py` | `DEFAULT_BASE_SUPPLY`, `DEFAULT_INITIAL_FUEL`, `DEFAULT_RESOURCE_COUNT`, `DEFAULT_RESOURCE_SUPPLY`, `DEFAULT_RIFT_DENSITY`, `DEFAULT_SEED`, `argparse`, `float`, `int`, `parser` |
| 156 | `validate_resource_count` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `engine.py` | `CENTRAL_B_CANDIDATES`, `HEIGHT`, `ValueError`, `WIDTH`, `available_cells`, `int`, `len`, `resource_count` |
| 164 | `validate_rift_density` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `engine.py` | `ValueError`, `float`, `rift_density` |
| 169 | `validate_non_negative` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `engine.py` | `ValueError`, `int`, `name`, `str`, `value` |
| 174 | `generate_map` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `engine.py`, `replay_phase1_reference.py`, `test_engine.py`, `test_simulate.py` | `CENTRAL_B_CANDIDATES`, `DEFAULT_RIFT_DENSITY`, `GalacticMap`, `HEIGHT`, `SPECIAL_H`, `SPECIAL_S`, `WIDTH`, `b_position`, `cells`, `dict`, `float`, `int`, `pos`, `position`, `r_positions`, `random`, `range`, `reserved`, `resource_candidates`, `resource_count`, `rift_density`, `rift_edges`, `rng`, `sample_rift_edges`, `seed`, `sorted`, `str`, `tuple`, `validate_resource_count`, `validate_rift_density`, `weighted_terrain`, `x`, `y` |
| 214 | `weighted_terrain` | 関数 / 公開候補 | 静的同名なし | `TERRAIN_SYMBOLS`, `TERRAIN_WEIGHTS`, `cumulative`, `random`, `rng`, `roll`, `str`, `symbol`, `weight`, `zip` |
| 224 | `terrain_cost` | 関数 / 公開候補 | `engine.py`, `test_simulate.py` | `KeyError`, `TERRAIN_COSTS`, `ValueError`, `exc`, `int`, `str`, `symbol` |
| 231 | `plain_movement_cost` | 関数 / 公開候補 | `test_simulate.py` | `int`, `str`, `symbol`, `terrain_cost` |
| 236 | `neighbors` | 関数 / 公開候補 | `engine.py`, `test_simulate.py` | `HEIGHT`, `Position`, `WIDTH`, `adjacent`, `list`, `next_x`, `next_y`, `position`, `x`, `y` |
| 245 | `normalize_edge` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `display.py`, `display_reference.py`, `engine.py`, `integrated_play.py`, `test_display.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_integrated_play.py`, `test_simulate.py` | `Edge`, `Position`, `goal`, `start` |
| 249 | `undirected_adjacent_edges` | 関数 / 公開候補 | `test_simulate.py` | `Edge`, `HEIGHT`, `WIDTH`, `edges`, `list`, `neighbor`, `position`, `range`, `x`, `y` |
| 260 | `rift_count_for_density` | 関数 / 公開候補 | `test_simulate.py` | `TOTAL_UNDIRECTED_EDGES`, `float`, `int`, `rift_density`, `round`, `validate_rift_density` |
| 265 | `eligible_rift_edges` | 関数 / 公開候補 | `test_simulate.py` | `Cells`, `Edge`, `cells`, `edge`, `list`, `undirected_adjacent_edges` |
| 273 | `sample_rift_edges` | 関数 / 公開候補 | `test_simulate.py` | `Cells`, `Edge`, `ValueError`, `cells`, `edges`, `eligible_rift_edges`, `float`, `int`, `len`, `random`, `rift_count`, `rift_count_for_density`, `rift_density`, `rng`, `seed`, `selected`, `sorted`, `tuple` |
| 286 | `shortest_path` | 関数 / 公開候補 | `engine.py`, `test_simulate.py` | `Cells`, `CostFunction`, `Edge`, `PathResult`, `Position`, `ValueError`, `best`, `blocked`, `blocked_edges`, `candidate`, `cells`, `cost`, `cost_function`, `dict`, `forbidden`, `forbidden_nodes`, `goal`, `heapq`, `int`, `list`, `neighbor`, `neighbors`, `normalize_edge`, `position`, `previous`, `queue`, `set`, `start`, `steps`, `terrain_cost`, `tuple` |
| 327 | `shortest_path_cost` | 関数 / 公開候補 | 静的同名なし | `Cells`, `Edge`, `Position`, `SPECIAL_H`, `blocked_edges`, `bool`, `cells`, `forbid_home_on_route`, `forbidden_nodes`, `goal`, `int`, `result`, `set`, `shortest_path`, `start` |
| 346 | `route_remaining_fuel` | 関数 / 公開候補 | 静的同名なし | `initial_fuel`, `int`, `supply`, `total_cost` |
| 350 | `leg_costs_to_resource_positions` | 関数 / 公開候補 | 静的同名なし | `Edge`, `GalacticMap`, `LegCost`, `SPECIAL_H`, `SPECIAL_S`, `blocked_edges`, `cost_to_goal`, `cost_to_stop`, `galactic_map`, `leg_costs`, `list`, `position`, `set`, `shortest_path_cost`, `sorted` |
| 378 | `analyze_fuel` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/fuel_metrics.py`, `test_simulate.py` | `FuelAnalysis`, `GalacticMap`, `SPECIAL_H`, `SPECIAL_S`, `base_supply`, `best_remaining_resource_leg`, `best_resource_leg`, `blocked_edges`, `cost_base_to_goal`, `cost_to_base`, `direct_cost`, `feasible_resource_legs`, `fuel_feasible_direct`, `fuel_feasible_via_base`, `fuel_feasible_via_resource`, `galactic_map`, `initial_fuel`, `int`, `leg`, `leg_costs_to_resource_positions`, `list`, `max`, `min`, `remaining_candidates`, `remaining_fuel_at_goal`, `remaining_fuel_direct`, `remaining_fuel_via_base`, `remaining_fuel_via_resource`, `required_supply`, `resource_leg_costs`, `resource_supply`, `route_remaining_fuel`, `set`, `shortest_path_cost`, `supply_candidates`, `validate_non_negative`, `value` |
| 489 | `analyze_paths` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py`, `test_simulate.py` | `GalacticMap`, `PathAnalysis`, `SPECIAL_H`, `SPECIAL_S`, `advantage`, `base_is_mandatory`, `base_to_goal`, `best_route`, `blocked_edges`, `galactic_map`, `set`, `shortest_path`, `to_base`, `via_base`, `without_base` |
| 522 | `analyze_cost_contributions` | 関数 / 公開候補 | `test_simulate.py` | `CostContributionAnalysis`, `GalacticMap`, `SPECIAL_H`, `SPECIAL_S`, `full_cost`, `full_route`, `galactic_map`, `plain_cost`, `plain_movement_cost`, `plain_route`, `rift_detour_cost`, `set`, `shortest_path`, `terrain_extra_cost`, `terrain_only_cost`, `terrain_only_route` |
| 558 | `format_position` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/play.py` | `Position`, `position`, `str` |
| 562 | `render_map` | 関数 / 公開候補 | `test_simulate.py` | `Cells`, `HEIGHT`, `WIDTH`, `cells`, `list`, `range`, `row`, `rows`, `str`, `x`, `y` |
| 570 | `terrain_distribution` | 関数 / 公開候補 | 静的同名なし | `Cells`, `Counter`, `TERRAIN_SYMBOLS`, `cells`, `counts`, `ordered`, `str`, `symbol`, `value` |
| 576 | `format_optional_metric` | 関数 / 公開候補 | 静的同名なし | `int`, `str`, `value` |
| 580 | `format_yes_no` | 関数 / 公開候補 | 静的同名なし | `bool`, `str`, `value` |
| 584 | `format_optional_position` | 関数 / 公開候補 | 静的同名なし | `Position`, `format_position`, `position`, `str` |
| 588 | `build_map_id` | 関数 / 公開候補 | 静的同名なし | `GalacticMap`, `galactic_map`, `str` |
| 596 | `classify_verdict` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/metrics.py`, `test_simulate.py` | `PathAnalysis`, `VERDICT_ACCEPT`, `VERDICT_REJECT_BASE_MANDATORY`, `VERDICT_REJECT_TOO_HARD`, `analysis`, `str` |
| 604 | `format_output` | 関数 / 公開候補 | `test_simulate.py` | `ACCEPT_NOTE`, `DEFAULT_BASE_SUPPLY`, `DEFAULT_INITIAL_FUEL`, `DEFAULT_RESOURCE_SUPPLY`, `GalacticMap`, `HEIGHT`, `SPECIAL_H`, `SPECIAL_S`, `VERDICT_PRIORITY_ORDER`, `WIDTH`, `analysis`, `analyze_cost_contributions`, `analyze_fuel`, `analyze_paths`, `base_supply`, `build_map_id`, `classify_verdict`, `cost_contributions`, `format_optional_metric`, `format_optional_position`, `format_position`, `format_yes_no`, `fuel_analysis`, `galactic_map`, `initial_fuel`, `int`, `len`, `lines`, `position`, `render_map`, `resource_positions`, `resource_supply`, `str`, `terrain_distribution`, `verdict` |
| 686 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `SystemExit`, `ValueError`, `args`, `exc`, `format_output`, `galactic_map`, `generate_map`, `int`, `parse_args`, `print`, `validate_non_negative` |

### `srs/__init__.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 3 | `__all__` | 代入・定数候補 / private候補 | `tests/test_suite.py` | 未判定 |
| 15 | `__getattr__` | 関数 / private候補 | 静的同名なし | `AttributeError`, `getattr`, `import_module`, `name`, `render_module`, `run_fixture_module`, `str` |

### `srs/contracts.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 13 | `SrsContractError` | 型 / 公開候補 | `srs/test_contracts.py` | `ValueError` |
| 17 | `_freeze_mapping` | 関数 / private候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/encounter.py`, `srs/model.py` | `Any`, `Mapping`, `MappingProxyType`, `dict`, `mapping`, `str` |
| 22 | `InitialValuesContract` | 型 / 公開候補 | 静的同名なし | `CostMode`, `MovementRule`, `ObservationMode`, `dataclass`, `int` |
| 33 | `SrsElementsContract` | 型 / 公開候補 | 静的同名なし | `Any`, `Mapping`, `_freeze_mapping`, `dataclass`, `int`, `object`, `self`, `str` |
| 37 | `SrsElementsContract.__post_init__` | メソッド / private候補 | 静的同名なし | `_freeze_mapping`, `object`, `self` |
| 42 | `SrsGenerationContract` | 型 / 公開候補 | 静的同名なし | `Any`, `Mapping`, `_freeze_mapping`, `dataclass`, `int`, `object`, `self`, `size`, `str`, `tuple` |
| 47 | `SrsGenerationContract.__post_init__` | メソッド / private候補 | 静的同名なし | `_freeze_mapping`, `object`, `self`, `size`, `tuple` |
| 53 | `SrsMovementContract` | 型 / 公開候補 | 静的同名なし | `Any`, `CostMode`, `Direction`, `Mapping`, `MovementRule`, `ObservationMode`, `_freeze_mapping`, `dataclass`, `int`, `object`, `self`, `str`, `tuple` |
| 68 | `SrsMovementContract.__post_init__` | メソッド / private候補 | 静的同名なし | `_freeze_mapping`, `object`, `self`, `tuple` |
| 78 | `SrsContracts` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/engine.py`, `srs/generate.py`, `srs/run_fixture.py` | `InitialValuesContract`, `SrsElementsContract`, `SrsGenerationContract`, `SrsMovementContract`, `dataclass` |
| 85 | `_load_json` | 関数 / private候補 | 静的同名なし | `Any`, `FileNotFoundError`, `OSError`, `Path`, `SrsContractError`, `dict`, `exc`, `isinstance`, `json`, `path`, `payload`, `str` |
| 99 | `_enum` | 関数 / private候補 | 静的同名なし | `Enum`, `SrsContractError`, `ValueError`, `enum_type`, `exc`, `field_name`, `item`, `str`, `type`, `value` |
| 106 | `_reject_legacy_observation_mode` | 関数 / private候補 | 静的同名なし | `SrsContractError`, `str`, `value` |
| 111 | `_require_equal` | 関数 / private候補 | 静的同名なし | `Any`, `SrsContractError`, `actual`, `expected`, `field_name`, `str` |
| 116 | `load_initial_values` | 関数 / 公開候補 | `srs/test_contracts.py` | `CostMode`, `InitialValuesContract`, `MovementRule`, `ObservationMode`, `Path`, `SrsContractError`, `_enum`, `_load_json`, `_reject_legacy_observation_mode`, `_require_equal`, `baseline`, `dict`, `isinstance`, `observation_mode`, `path`, `payload` |
| 152 | `load_srs_elements` | 関数 / 公開候補 | `srs/test_contracts.py` | `Path`, `SrsElementsContract`, `_load_json`, `_require_equal`, `path`, `payload` |
| 158 | `load_srs_generation` | 関数 / 公開候補 | `srs/test_contracts.py` | `Path`, `SrsGenerationContract`, `_load_json`, `_require_equal`, `path`, `payload`, `size`, `tuple` |
| 169 | `load_srs_movement` | 関数 / 公開候補 | `srs/test_contracts.py` | `CostMode`, `Direction`, `MovementRule`, `ObservationMode`, `Path`, `SrsContractError`, `SrsMovementContract`, `_enum`, `_load_json`, `_reject_legacy_observation_mode`, `_require_equal`, `baseline`, `cost_units`, `dict`, `isinstance`, `observation`, `observation_mode`, `path`, `payload`, `tuple`, `value` |
| 224 | `load_default_contracts` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `hud.py`, `integrated_play.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_observation.py` | `Path`, `SrsContractError`, `SrsContracts`, `base`, `contracts`, `load_initial_values`, `load_srs_elements`, `load_srs_generation`, `load_srs_movement`, `root` |

### `srs/encounter.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 24 | `SrsEncounterError` | 型 / 公開候補 | 静的同名なし | `ValueError` |
| 28 | `EncounterRollDisposition` | 型 / 公開候補 | `srs/run_fixture.py`, `srs/test_encounter.py` | `Enum`, `str` |
| 37 | `EncounterCompositionOption` | 型 / 公開候補 | 静的同名なし | `SrsEncounterError`, `SrsEnemyTier`, `dataclass`, `int`, `object`, `self`, `tuple` |
| 41 | `EncounterCompositionOption.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsEncounterError`, `object`, `self`, `tuple` |
| 50 | `FixedEncounterRoll` | 型 / 公開候補 | `srs/run_fixture.py` | `SrsEncounterError`, `SrsEnemyTier`, `dataclass`, `int`, `object`, `self`, `str`, `tuple`, `validate_fixed_encounter_composition` |
| 55 | `FixedEncounterRoll.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsEncounterError`, `object`, `self`, `str`, `tuple`, `validate_fixed_encounter_composition` |
| 73 | `_freeze_mapping` | 関数 / private候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/contracts.py`, `srs/model.py` | `Mapping`, `MappingProxyType`, `dict`, `mapping`, `object` |
| 77 | `_TIER_ORDER` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 84 | `EXPECTED_SRS_TURNS` | 代入・定数候補 / 公開候補 | `srs/test_encounter.py` | 未判定 |
| 85 | `ENCOUNTERS_PER_LRS_STEP` | 代入・定数候補 / 公開候補 | `srs/test_encounter.py` | 未判定 |
| 86 | `BASE_ENCOUNTER_CHANCE_PER_SRS_TURN` | 代入・定数候補 / 公開候補 | `srs/test_encounter.py` | 未判定 |
| 88 | `ENEMY_GROUP_COSTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 97 | `ENEMY_SALVAGE_DROP_CHANCES` | 代入・定数候補 / 公開候補 | `srs/test_encounter.py` | 未判定 |
| 106 | `ENCOUNTER_GROUP_BUDGETS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 116 | `ENCOUNTER_COMPOSITION_TABLE` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 147 | `enemy_group_cost` | 関数 / 公開候補 | `srs/test_encounter.py` | `ENEMY_GROUP_COSTS`, `SrsEnemyTier`, `int`, `tier` |
| 151 | `enemy_salvage_drop_chance` | 関数 / 公開候補 | `srs/test_encounter.py` | `ENEMY_SALVAGE_DROP_CHANCES`, `SrsEnemyTier`, `float`, `tier` |
| 155 | `resolve_enemy_salvage_drop` | 関数 / 公開候補 | `srs/test_encounter.py` | `Mapping`, `SrsEncounterError`, `SrsEnemyTier`, `bool`, `chance`, `drop_salvage`, `enemy_salvage_drop_chance`, `float`, `object`, `roll`, `str`, `tier`, `tuple` |
| 175 | `terrain_encounter_modifier` | 関数 / 公開候補 | `srs/test_encounter.py` | `SrsTerrainType`, `float`, `terrain` |
| 181 | `actual_encounter_chance` | 関数 / 公開候補 | `srs/test_encounter.py` | `BASE_ENCOUNTER_CHANCE_PER_SRS_TURN`, `SrsGameState`, `float`, `state`, `terrain`, `terrain_encounter_modifier` |
| 186 | `encounter_group_budget_range` | 関数 / 公開候補 | `srs/test_encounter.py` | `ENCOUNTER_GROUP_BUDGETS`, `_validated_danger_score`, `danger_score`, `int`, `tuple` |
| 190 | `encounter_composition_options` | 関数 / 公開候補 | `srs/test_encounter.py` | `ENCOUNTER_COMPOSITION_TABLE`, `EncounterCompositionOption`, `_validated_danger_score`, `danger_score`, `int`, `tuple` |
| 194 | `validate_fixed_encounter_composition` | 関数 / 公開候補 | 静的同名なし | `Counter`, `Sequence`, `SrsEncounterError`, `SrsEnemyTier`, `budget`, `budget_max`, `budget_min`, `composition`, `danger_score`, `encounter_composition_options`, `encounter_group_budget_range`, `enemy_group_cost`, `int`, `normalized`, `option`, `requested_counts`, `sum`, `tier`, `tuple` |
| 214 | `spawn_candidate_points` | 関数 / 公開候補 | `srs/test_encounter.py`, `srs/test_encounter_balance.py` | `Position`, `SrsGameState`, `_position_sort_key`, `_warp_point_positions`, `abs`, `candidates`, `list`, `player_position`, `position`, `sorted`, `state`, `tuple` |
| 224 | `apply_spawn_cap` | 関数 / 公開候補 | 静的同名なし | `Sequence`, `SrsEncounterError`, `SrsEnemyTier`, `_tier_asc_sort_key`, `_tier_desc_sort_key`, `int`, `kept`, `planned_enemies`, `sorted`, `spawn_cap`, `strongest_first`, `tuple` |
| 235 | `spawn_enemies_for_encounter` | 関数 / 公開候補 | `srs/test_encounter.py`, `srs/test_encounter_balance.py` | `Sequence`, `SrsEnemyCombatState`, `SrsEnemyTier`, `SrsGameState`, `_enemy_salvage_drop_rng`, `apply_spawn_cap`, `candidates`, `composition`, `create_enemy_combat_state`, `danger_score`, `debug_payloads`, `drop_salvage`, `enumerate`, `index`, `int`, `len`, `payload`, `planned_enemies`, `position`, `resolve_enemy_salvage_drop`, `rng`, `selected_tiers`, `spawn_candidate_points`, `state`, `tier`, `tuple`, `validate_fixed_encounter_composition`, `zip` |
| 276 | `combat_state_from_fixed_encounter` | 関数 / 公開候補 | `srs/run_fixture.py` | `Sequence`, `SrsCombatState`, `SrsEnemyTier`, `SrsGameState`, `base_combat_state`, `composition`, `danger_score`, `enemies`, `enemy`, `int`, `player_attack_target_id`, `spawn_enemies_for_encounter`, `state`, `str` |
| 304 | `encounter_roll_disposition` | 関数 / 公開候補 | `srs/run_fixture.py`, `srs/test_encounter.py` | `EncounterRollDisposition`, `SrsGameState`, `_enemy_presence`, `command_type`, `is_base_docked`, `next_state`, `previous_state`, `str` |
| 321 | `resolve_fixed_encounter_roll` | 関数 / 公開候補 | `srs/run_fixture.py` | `BASE_ENCOUNTER_CHANCE_PER_SRS_TURN`, `ENCOUNTER_ROLLED`, `FixedEncounterRoll`, `SrsGameState`, `actual_encounter_chance`, `chance`, `combat_state_from_fixed_encounter`, `command_type`, `enemy`, `make_turn_event`, `object`, `roll`, `sorted`, `state`, `str`, `terrain`, `terrain_encounter_modifier`, `tier`, `tuple`, `updated_combat_state`, `updated_state` |
| 399 | `_validated_danger_score` | 関数 / private候補 | 静的同名なし | `ENCOUNTER_GROUP_BUDGETS`, `SrsEncounterError`, `danger_score`, `int` |
| 405 | `is_base_docked` | 関数 / 公開候補 | `srs/test_generate.py` | `SectorType`, `SrsGameState`, `SrsObjectType`, `_is_adjacent`, `bool`, `object_state`, `state` |
| 416 | `_warp_point_positions` | 関数 / private候補 | 静的同名なし | `Position`, `SrsGameState`, `SrsObjectType`, `SrsTerrainType`, `cell`, `enumerate`, `list`, `object_type`, `positions`, `row`, `state`, `tuple`, `x`, `y` |
| 432 | `_position_sort_key` | 関数 / private候補 | `srs/engine.py` | `Position`, `int`, `position`, `tuple` |
| 436 | `_tier_asc_sort_key` | 関数 / private候補 | 静的同名なし | `SrsEnemyTier`, `_TIER_ORDER`, `int`, `tier` |
| 440 | `_tier_desc_sort_key` | 関数 / private候補 | 静的同名なし | `SrsEnemyTier`, `_tier_asc_sort_key`, `int`, `tier` |
| 444 | `_enemy_salvage_drop_rng` | 関数 / private候補 | 静的同名なし | `Sequence`, `SrsEnemyTier`, `SrsGameState`, `composition`, `composition_token`, `danger_score`, `int`, `random`, `seed`, `state`, `tier` |
| 459 | `_enemy_presence` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `bool`, `state` |
| 463 | `_is_adjacent` | 関数 / private候補 | 静的同名なし | `Position`, `a`, `abs`, `b`, `bool`, `max` |

### `srs/engine.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 58 | `SrsObservationError` | 型 / 公開候補 | 静的同名なし | `ValueError` |
| 62 | `SrsMovementError` | 型 / 公開候補 | `srs/test_engine_movement.py` | `ValueError` |
| 66 | `SrsInteractionError` | 型 / 公開候補 | 静的同名なし | `ValueError` |
| 70 | `SrsCombatError` | 型 / 公開候補 | `srs/test_integrated_combat.py` | `ValueError` |
| 74 | `_PLAYER_ATTACK_WEAPONS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 78 | `_ENEMY_PATH_TIEBREAK_DIRECTIONS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 84 | `_RESOURCE_CACHE_FUEL_RESTORE` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 85 | `_SALVAGE_BASE_VALUE` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 86 | `_SUPPORTED_SALVAGE_RECOVERY_CHOICES` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 93 | `_SALVAGE_BASE_RECOVERY` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 98 | `_SALVAGE_DROP_VALUES` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 104 | `_SALVAGE_DROP_RECOVERY` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 126 | `_BASE_UPGRADE_COSTS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 134 | `_ENEMY_DROP_REWARD_SOURCE` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 135 | `_MAP_PICKUP_REWARD_SOURCE` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 136 | `_ENEMY_DROP_SKIP_OCCUPIED_CELL` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 137 | `_ENEMY_DROP_SKIP_OBJECT_ID_COLLISION` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 140 | `observation_size_for_terrain` | 関数 / 公開候補 | `hud.py`, `srs/test_observation.py` | `Mapping`, `SrsContracts`, `SrsObservationError`, `SrsTerrainType`, `_validated_observation_size`, `contracts`, `default_size`, `int`, `isinstance`, `nebula_size`, `observation`, `terrain` |
| 156 | `observation_area` | 関数 / 公開候補 | `srs/test_observation.py`, `test_integrated_play.py` | `Position`, `SrsActualMap`, `SrsObservationError`, `_validated_observation_size`, `actual_map`, `center`, `frozenset`, `int`, `positions`, `radius`, `range`, `size`, `x`, `y` |
| 174 | `reveal_observation` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/run_fixture.py`, `srs/test_observation.py`, `test_integrated_play.py` | `Position`, `SrsContracts`, `SrsGameState`, `SrsKnownState`, `SrsObservationError`, `bool`, `center`, `contracts`, `dict`, `discovered_cells`, `frozenset`, `known_cells`, `known_state`, `mark_visited`, `observation_area`, `observation_size_for_terrain`, `persistent_state`, `position`, `replace`, `revealed_positions`, `size`, `state`, `terrain`, `visited_cells` |
| 212 | `reveal_full_observation` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/run_fixture.py`, `srs/test_engine_movement.py`, `srs/test_observation.py` | `SrsGameState`, `SrsKnownState`, `_iter_positions`, `discovered_cells`, `frozenset`, `known_cells`, `known_state`, `persistent_state`, `position`, `replace`, `state` |
| 236 | `known_cell_at` | 関数 / 公開候補 | `srs/test_observation.py` | `Position`, `SrsCell`, `SrsGameState`, `position`, `state` |
| 243 | `snapshot_srs_state` | 関数 / 公開候補 | `srs/test_observation.py` | `SrsGameState`, `SrsPersistentState`, `replace`, `state` |
| 252 | `_current_player_state` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `SrsPlayerCombatState`, `state` |
| 258 | `_replace_player_state` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `SrsPlayerCombatState`, `player_state`, `replace`, `state`, `updated_state` |
| 271 | `restore_srs_state` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/run_fixture.py`, `srs/test_observation.py` | `Direction`, `Mapping`, `Position`, `SectorDescriptor`, `SrsActualMap`, `SrsGameState`, `SrsKnownState`, `SrsModelError`, `SrsObjectState`, `SrsObjectType`, `SrsPersistentState`, `SrsTerrainType`, `_apply_persistent_object_flags`, `_has_floor_square`, `_iter_positions`, `_validate_positions_within_map`, `actual_flags`, `actual_map`, `bool`, `cell`, `descriptor`, `dict`, `direction`, `discovered_cells`, `flag_directions`, `flags`, `frozenset`, `getattr`, `known_cells`, `name`, `normalized_objects`, `obj`, `objects`, `on_edge`, `on_rift`, `persistent`, `player_position`, `position`, `spawn_cell`, `str`, `touching`, `validate_sector_descriptor` |
| 351 | `movement_raw_cost_for_step` | 関数 / 公開候補 | 静的同名なし | `Direction`, `SrsCell`, `SrsContracts`, `SrsMovementError`, `_orthogonal_step_raw_cost`, `contracts`, `destination`, `direction`, `int` |
| 362 | `_orthogonal_step_raw_cost` | 関数 / private候補 | 静的同名なし | `SrsCell`, `SrsContracts`, `SrsMovementError`, `SrsTerrainType`, `_movement_raw_cost_denominator`, `contracts`, `destination`, `int`, `multiplier`, `terrain_multipliers` |
| 382 | `is_impassable_cell` | 関数 / 公開候補 | `srs/test_generate.py` | `Position`, `SrsGameState`, `SrsObjectType`, `SrsTerrainType`, `bool`, `cell`, `object_type`, `position`, `state` |
| 403 | `bresenham_line` | 関数 / 公開候補 | `srs/test_engine_combat.py` | `Position`, `abs`, `dx`, `dy`, `end`, `err`, `err_twice`, `line`, `list`, `start`, `sx`, `sy`, `tuple`, `x0`, `x1`, `y0`, `y1` |
| 432 | `combat_range_distance` | 関数 / 公開候補 | 静的同名なし | `Position`, `abs`, `attacker`, `int`, `max`, `target` |
| 439 | `has_clear_line_of_sight` | 関数 / 公開候補 | `srs/test_engine_combat.py`, `srs/test_integrated_combat_reactions.py` | `Position`, `SrsCombatError`, `SrsGameState`, `attacker`, `bool`, `bresenham_line`, `is_impassable_cell`, `position`, `state`, `target` |
| 456 | `is_attackable_position` | 関数 / 公開候補 | `srs/test_engine_combat.py` | `Position`, `SrsCombatError`, `SrsGameState`, `SrsWeaponType`, `attacker`, `bool`, `combat_range_distance`, `default_weapon_profiles`, `has_clear_line_of_sight`, `state`, `target`, `weapon_profile`, `weapon_profiles`, `weapon_type` |
| 473 | `enemy_attackable_positions` | 関数 / 公開候補 | `srs/test_engine_combat.py` | `Position`, `SrsGameState`, `SrsWeaponType`, `_iter_positions`, `_position_sort_key`, `attackable_positions`, `is_attackable_position`, `is_impassable_cell`, `player_position`, `position`, `sorted`, `state`, `tuple` |
| 493 | `resolve_move_route` | 関数 / 公開候補 | 静的同名なし | `Direction`, `Position`, `Sequence`, `SrsContracts`, `SrsGameState`, `_step_position`, `blocked_position`, `contracts`, `current`, `destination`, `direction`, `entered_cells`, `frozenset`, `int`, `is_impassable_cell`, `list`, `movement_raw_cost_for_step`, `next_position`, `occupied`, `raw_cost`, `route`, `state`, `step_cost`, `tuple` |
| 523 | `route_to_known_target` | 関数 / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsGameState`, `SrsMovementError`, `_reconstruct_route`, `_step_position`, `came_from`, `current`, `deque`, `dict`, `direction`, `directions`, `frontier`, `is_impassable_cell`, `next_position`, `start`, `state`, `target`, `tuple` |
| 556 | `apply_srs_command` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/run_fixture.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_observation.py`, `test_integrated_play.py` | `CostMode`, `SrsCommand`, `SrsCommandResult`, `SrsContracts`, `SrsGameState`, `_apply_combat_step`, `_apply_interact`, `_apply_move_route`, `_apply_move_to`, `_apply_wait`, `_apply_warp_exit`, `_normalize_cost_mode`, `_rejected_movement_result`, `command`, `contracts`, `cost_mode`, `resolved_cost_mode`, `state` |
| 584 | `visible_combat_enemy_ids` | 関数 / 公開候補 | `srs/test_integrated_combat.py` | `SrsGameState`, `combat`, `enemy`, `enemy_id`, `state`, `str`, `tuple` |
| 593 | `_integrated_rejected` | 関数 / private候補 | 静的同名なし | `COMBAT_REJECTED`, `SrsCommandResult`, `SrsGameState`, `command_type`, `make_turn_event`, `outcome`, `payload`, `state`, `str` |
| 601 | `_integrated_state_error` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `combat`, `enemy`, `len`, `positions`, `set`, `state`, `str` |
| 615 | `finish_integrated_combat_movement` | 関数 / 公開候補 | `srs/test_integrated_combat.py` | `COMBAT_REJECTED`, `SrsCombatError`, `SrsCombatPhase`, `SrsCommand`, `SrsCommandResult`, `SrsContracts`, `SrsGameState`, `_PLAYER_ATTACK_WEAPONS`, `_apply_combat_step`, `_integrated_rejected`, `_integrated_state_error`, `combat`, `contracts`, `enemy`, `enemy_id`, `error`, `is_attackable_position`, `profile`, `replace`, `result`, `state`, `target`, `visible_combat_enemy_ids`, `weapon`, `working` |
| 647 | `apply_integrated_combat_command` | 関数 / 公開候補 | `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py` | `COMBAT_REJECTED`, `CostMode`, `MOVE_REJECTED`, `SrsCombatError`, `SrsCombatPhase`, `SrsCommand`, `SrsCommandResult`, `SrsContracts`, `SrsGameState`, `SrsPlayerAttackAction`, `_apply_combat_step`, `_apply_move_route`, `_apply_wait`, `_integrated_rejected`, `_integrated_state_error`, `advance`, `allowed`, `bool`, `combat`, `command`, `common_invalid`, `contracts`, `enemy`, `enemy_id`, `error`, `finish_integrated_combat_movement`, `frozenset`, `invalid`, `movement`, `phase`, `reaction`, `replace`, `result`, `set`, `state`, `str`, `target_enemy_id`, `visible`, `visible_combat_enemy_ids`, `working` |
| 708 | `run_srs_commands` | 関数 / 公開候補 | `srs/test_engine_combat.py`, `srs/test_engine_movement.py` | `Any`, `CostMode`, `Sequence`, `SrsCommand`, `SrsCommandResult`, `SrsContracts`, `SrsGameState`, `_normalize_cost_mode`, `all_events`, `apply_srs_command`, `command`, `commands`, `contracts`, `cost_mode`, `current_state`, `list`, `resolved_cost_mode`, `result`, `state`, `tuple` |
| 725 | `_validated_observation_size` | 関数 / private候補 | 静的同名なし | `SrsObservationError`, `bool`, `field_name`, `int`, `isinstance`, `object`, `str`, `value` |
| 731 | `_iter_positions` | 関数 / private候補 | 静的同名なし | `Position`, `SrsActualMap`, `actual_map`, `enumerate`, `row`, `x`, `y` |
| 737 | `_validate_positions_within_map` | 関数 / private候補 | 静的同名なし | `Position`, `SrsActualMap`, `SrsObservationError`, `actual_map`, `context`, `frozenset`, `position`, `positions`, `str` |
| 748 | `_apply_move_route` | 関数 / private候補 | 静的同名なし | `CostMode`, `MOVE_ACCEPTED`, `OBSERVATION_UPDATED`, `Position`, `STOPPED_BEFORE_IMPASSABLE`, `SrsCommand`, `SrsCommandResult`, `SrsContracts`, `SrsGameState`, `_movement_event`, `_movement_outcome`, `_movement_turn_cost`, `_position_to_list`, `_rejected_movement_result`, `all`, `blocked_position`, `center`, `command`, `contracts`, `cost_mode`, `current_state`, `direction`, `entered_cells`, `event`, `frozenset`, `fuel_after`, `fuel_before`, `fuel_delta`, `fuel_delta_for_movement_raw_cost`, `len`, `list`, `make_turn_event`, `max`, `movement_event`, `movement_event_type`, `movement_raw_cost`, `next_turn`, `observation_events`, `observation_updates`, `occupied`, `outcome`, `previous_count`, `replace`, `resolve_move_route`, `result_state`, `reveal_observation`, `state`, `total_count`, `tuple` |
| 860 | `_apply_move_to` | 関数 / private候補 | 静的同名なし | `CostMode`, `SrsCommand`, `SrsCommandResult`, `SrsContracts`, `SrsGameState`, `SrsMovementError`, `_override_move_to_event`, `_rejected_movement_result`, `apply_srs_command`, `command`, `contracts`, `cost_mode`, `movement_event`, `result`, `route`, `route_to_known_target`, `state`, `target` |
| 927 | `_rejected_movement_result` | 関数 / private候補 | 静的同名なし | `CostMode`, `Direction`, `MOVE_REJECTED`, `Position`, `Sequence`, `SrsCommandResult`, `SrsGameState`, `_movement_event`, `command_type`, `cost_mode`, `event`, `outcome`, `resolved_route`, `state`, `str`, `target_position` |
| 957 | `_apply_interact` | 関数 / private候補 | 静的同名なし | `SrsCommand`, `SrsCommandResult`, `SrsContracts`, `SrsGameState`, `SrsInteractionError`, `SrsObjectType`, `_apply_resource_cache_interaction`, `_apply_salvage_interaction`, `_apply_station_interaction`, `_interaction_contract_for_object_type`, `_is_consumed_object`, `_is_valid_interaction_range`, `_rejected_interaction_result`, `command`, `contracts`, `interaction_contract`, `object_state`, `state`, `target_object_id` |
| 1024 | `_apply_wait` | 関数 / private候補 | 静的同名なし | `SrsCommandResult`, `SrsGameState`, `WAIT_ACCEPTED`, `_position_to_list`, `make_turn_event`, `next_turn`, `replace`, `state` |
| 1048 | `_apply_warp_exit` | 関数 / private候補 | 静的同名なし | `SrsCommand`, `SrsCommandResult`, `SrsGameState`, `SrsMovementError`, `WARP_EXIT_ACCEPTED`, `WARP_EXIT_REJECTED`, `_warp_exit_event`, `command`, `current_cell`, `exit_direction`, `next_turn`, `replace`, `start_position`, `state` |
| 1134 | `_apply_combat_step` | 関数 / private候補 | 静的同名なし | `Any`, `COMBAT_REJECTED`, `COMBAT_TRANSITIONED`, `Mapping`, `SrsCombatError`, `SrsCombatPhase`, `SrsCommand`, `SrsCommandResult`, `SrsContracts`, `SrsGameState`, `_next_combat_phase`, `_player_target_is_attackable`, `_recover_player_energy`, `_resolve_enemy_action_phase`, `_resolve_player_attack_phase`, `bool`, `combat_state`, `combat_turn_after`, `command`, `contracts`, `enemy_actions`, `enemy_states`, `exc`, `integrated`, `make_turn_event`, `phase_from`, `phase_to`, `player_action`, `player_after`, `player_attack_target_id`, `player_before`, `replace`, `state`, `str`, `target_attackable`, `tuple`, `updated_state` |
| 1243 | `_resolve_player_attack_phase` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsCombatError`, `SrsCommand`, `SrsEnemyCombatState`, `SrsGameState`, `SrsPlayerAttackAction`, `SrsPlayerCombatState`, `_spawn_enemy_drop_salvage_object`, `action`, `combat_state`, `command`, `dict`, `is_attackable_position`, `payload`, `player`, `remaining_durability`, `replace`, `salvage_drop`, `state`, `str`, `target_enemy`, `target_enemy_id`, `tuple`, `updated_enemies`, `weapon_profile` |
| 1322 | `_player_target_is_attackable` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `_PLAYER_ATTACK_WEAPONS`, `any`, `available_profiles_only`, `bool`, `combat_state`, `enemy`, `is_attackable_position`, `state`, `weapon_type` |
| 1342 | `_next_combat_phase` | 関数 / private候補 | 静的同名なし | `SrsCombatError`, `SrsCombatPhase`, `SrsGameState`, `bool`, `combat_state`, `state`, `target_attackable` |
| 1359 | `_recover_player_energy` | 関数 / private候補 | 静的同名なし | `SrsPlayerCombatState`, `min`, `player`, `replace` |
| 1366 | `_resolve_enemy_attack_reaction` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsCombatError`, `SrsCommand`, `SrsEnemyCombatState`, `SrsEnemyReaction`, `SrsGameState`, `SrsPlayerCombatState`, `SrsWeaponType`, `_counterattack_available`, `ceil`, `combat_state`, `command`, `counterattack_available`, `counterattack_damage`, `damage_to_player`, `dict`, `enemy`, `max`, `phaser_profile`, `player`, `reaction_payload`, `remaining_enemy_durability`, `replace`, `resolved_reaction`, `selected_reaction`, `state`, `str`, `tuple`, `updated_enemy` |
| 1420 | `_counterattack_available` | 関数 / private候補 | 静的同名なし | `SrsCombatError`, `SrsEnemyCombatState`, `SrsGameState`, `SrsWeaponType`, `bool`, `combat_state`, `enemy`, `is_attackable_position`, `phaser_profile`, `state` |
| 1441 | `_resolve_enemy_action_phase` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsCombatError`, `SrsCommand`, `SrsContracts`, `SrsGameState`, `SrsPlayerCombatState`, `_resolve_enemy_action`, `action`, `actions`, `attackable_positions`, `bool`, `combat_state`, `command`, `contracts`, `dict`, `enemy`, `enemy_attackable_positions`, `enemy_id`, `integrated`, `player`, `replace`, `state`, `str`, `tuple`, `updated_enemies`, `updated_enemy`, `updated_state`, `working_state` |
| 1491 | `_resolve_enemy_action` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `Position`, `Sequence`, `SrsCombatError`, `SrsCommand`, `SrsContracts`, `SrsEnemyCombatState`, `SrsGameState`, `SrsPlayerCombatState`, `SrsWeaponType`, `_position_to_list`, `_resolve_enemy_attack_reaction`, `_select_enemy_path_to_attack_position`, `_spawn_enemy_drop_salvage_object`, `attackable_positions`, `bool`, `can_attack_after_move`, `can_attack_before_move`, `combat_state`, `command`, `contracts`, `dict`, `e`, `enemy`, `enemy_after`, `final_position`, `frozenset`, `integrated`, `is_attackable_position`, `moved_path`, `movement_cost`, `planned_path`, `planned_target`, `player_after`, `position`, `reaction`, `replace`, `salvage_drop`, `state`, `str`, `tuple`, `updated_enemy` |
| 1570 | `_select_enemy_path_to_attack_position` | 関数 / private候補 | 静的同名なし | `Position`, `Sequence`, `SrsCombatError`, `SrsContracts`, `SrsGameState`, `_dijkstra_enemy_paths`, `_position_sort_key`, `attackable_positions`, `best_cost`, `best_path`, `best_paths`, `best_target`, `best_target_key`, `candidate`, `candidate_cost`, `candidate_path`, `contracts`, `frozenset`, `int`, `occupied`, `start`, `state`, `target`, `target_key`, `tuple` |
| 1604 | `_dijkstra_enemy_paths` | 関数 / private候補 | 静的同名なし | `Mapping`, `Position`, `SrsContracts`, `SrsGameState`, `_ENEMY_PATH_TIEBREAK_DIRECTIONS`, `_orthogonal_step_raw_cost`, `_position_sort_key`, `_step_position`, `best_paths`, `candidate`, `contracts`, `cost`, `current_cost`, `current_path_key`, `current_position`, `dict`, `direction`, `existing`, `frontier`, `frozenset`, `heappop`, `heappush`, `int`, `is_impassable_cell`, `list`, `next_path`, `next_path_key`, `next_position`, `occupied`, `path`, `position`, `recorded_cost`, `recorded_path`, `recorded_path_key`, `start`, `state`, `step_cost`, `tuple` |
| 1650 | `_apply_resource_cache_interaction` | 関数 / private候補 | 静的同名なし | `Any`, `INTERACT_ACCEPTED`, `Mapping`, `OBJECT_CONSUMED`, `SrsCommandResult`, `SrsGameState`, `SrsObjectState`, `_RESOURCE_CACHE_FUEL_RESTORE`, `_accepted_interaction_state`, `_interaction_event`, `_rejected_interaction_result`, `events`, `fuel_after`, `fuel_before`, `fuel_delta`, `interaction_contract`, `make_turn_event`, `min`, `next_turn`, `object_state`, `replace`, `state`, `str`, `updated_state` |
| 1702 | `_apply_station_interaction` | 関数 / private候補 | 静的同名なし | `Any`, `INTERACT_ACCEPTED`, `Mapping`, `STATION_ACTIVATED`, `SrsBaseUpgrade`, `SrsCommandResult`, `SrsGameState`, `SrsInteractionError`, `SrsObjectState`, `_BASE_UPGRADE_COSTS`, `_accepted_interaction_state`, `_apply_base_upgrade_choice`, `_current_player_state`, `_interaction_event`, `_rejected_interaction_result`, `_replace_player_state`, `applied_upgrade`, `available_upgrades`, `base_upgrade_choice`, `cost`, `events`, `fuel_after`, `fuel_before`, `fuel_delta`, `interaction_contract`, `make_turn_event`, `next_turn`, `object_state`, `player_after_recovery`, `player_after_upgrade`, `player_before`, `replace`, `salvage_spent`, `state`, `str`, `updated_state`, `upgrade` |
| 1798 | `_spawn_enemy_drop_salvage_object` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsEnemyCombatState`, `SrsGameState`, `SrsObjectState`, `SrsObjectType`, `_ENEMY_DROP_REWARD_SOURCE`, `_ENEMY_DROP_SKIP_OBJECT_ID_COLLISION`, `_ENEMY_DROP_SKIP_OCCUPIED_CELL`, `_SALVAGE_DROP_VALUES`, `_enemy_drop_object_id`, `_position_to_list`, `_state_with_added_object`, `cell`, `enemy`, `object_id`, `object_state`, `payload`, `state`, `str`, `tuple` |
| 1838 | `_enemy_drop_object_id` | 関数 / private候補 | 静的同名なし | `enemy_id`, `str` |
| 1842 | `_state_with_added_object` | 関数 / private候補 | 静的同名なし | `SrsActualMap`, `SrsCell`, `SrsGameState`, `SrsObjectState`, `actual_map`, `current_cell`, `dict`, `known_cells`, `list`, `object_state`, `replace`, `row`, `rows`, `state`, `tuple` |
| 1874 | `_salvage_reward_profile` | 関数 / private候補 | 静的同名なし | `Mapping`, `SrsEnemyTier`, `SrsObjectState`, `SrsSalvageChoice`, `_ENEMY_DROP_REWARD_SOURCE`, `_MAP_PICKUP_REWARD_SOURCE`, `_SALVAGE_BASE_RECOVERY`, `_SALVAGE_BASE_VALUE`, `_SALVAGE_DROP_RECOVERY`, `enemy_tier`, `int`, `object_state`, `reward_source`, `salvage_value`, `str`, `tuple` |
| 1885 | `_apply_salvage_interaction` | 関数 / private候補 | 静的同名なし | `Any`, `INTERACT_ACCEPTED`, `Mapping`, `OBJECT_CONSUMED`, `SrsCommandResult`, `SrsGameState`, `SrsInteractionError`, `SrsObjectState`, `SrsSalvageChoice`, `_accepted_interaction_state`, `_apply_salvage_reward_to_player`, `_current_player_state`, `_interaction_event`, `_rejected_interaction_result`, `_replace_player_state`, `_resolve_salvage_choice`, `_salvage_reward_profile`, `events`, `exc`, `interaction_contract`, `make_turn_event`, `next_turn`, `object_state`, `player_after`, `player_before`, `recovery_amounts`, `replace`, `resolved_choice`, `reward_source`, `salvage_choice`, `salvage_reward`, `salvage_value`, `state`, `str`, `updated_state` |
| 1951 | `_apply_salvage_reward_to_player` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsPlayerCombatState`, `SrsSalvageChoice`, `ammo_before`, `durability_before`, `energy_before`, `int`, `min`, `player`, `recovery_amount`, `recovery_amounts`, `replace`, `resolved_choice`, `salvage_value`, `source`, `str`, `tuple`, `updated_player` |
| 1998 | `_resolve_salvage_choice` | 関数 / private候補 | 静的同名なし | `SrsCombatError`, `SrsInteractionError`, `SrsSalvageChoice`, `_SUPPORTED_SALVAGE_RECOVERY_CHOICES`, `choice`, `error_type`, `type` |
| 2010 | `_apply_base_upgrade_choice` | 関数 / private候補 | 静的同名なし | `SrsBaseUpgrade`, `SrsInteractionError`, `SrsPlayerCombatState`, `_BASE_UPGRADE_COSTS`, `cost`, `int`, `player`, `replace`, `str`, `tuple`, `updated_player`, `upgrade` |
| 2044 | `_accepted_interaction_state` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `SrsObjectState`, `activated_object_id`, `activated_object_ids`, `consumed_object_id`, `consumed_object_ids`, `dict`, `frozenset`, `fuel_after`, `int`, `next_turn`, `object_state`, `objects`, `persistent_state`, `replace`, `set`, `state`, `str` |
| 2075 | `_rejected_interaction_result` | 関数 / private候補 | 静的同名なし | `INTERACT_REJECTED`, `SrsCommandResult`, `SrsGameState`, `SrsObjectState`, `_interaction_event`, `event`, `object_id`, `object_state`, `outcome`, `state`, `str` |
| 2096 | `_interaction_event` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsObjectState`, `SrsPlayerCombatState`, `_position_to_list`, `dict`, `event_type`, `extra_payload`, `fuel_after`, `fuel_before`, `fuel_delta`, `int`, `interaction_contract`, `make_turn_event`, `object_id`, `object_state`, `outcome`, `payload`, `player_after`, `player_before`, `resolved_object_id`, `srs_turn`, `str` |
| 2144 | `_interaction_contract_for_object_type` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsContracts`, `SrsInteractionError`, `SrsObjectType`, `contract`, `contracts`, `isinstance`, `object_type`, `str` |
| 2157 | `_is_valid_interaction_range` | 関数 / private候補 | 静的同名なし | `Position`, `SrsInteractionError`, `abs`, `bool`, `distance`, `interaction_range`, `object`, `object_position`, `player_position` |
| 2166 | `_is_consumed_object` | 関数 / private候補 | 静的同名なし | `SrsGameState`, `SrsObjectState`, `bool`, `object_state`, `state` |
| 2170 | `_apply_persistent_object_flags` | 関数 / private候補 | 静的同名なし | `Mapping`, `SrsObjectState`, `SrsPersistentState`, `dict`, `normalized`, `object_id`, `object_state`, `objects`, `persistent`, `replace`, `str` |
| 2185 | `_warp_exit_event` | 関数 / private候補 | 静的同名なし | `Direction`, `Position`, `SrsGameState`, `_position_to_list`, `d`, `event_type`, `exit_direction`, `int`, `make_turn_event`, `outcome`, `srs_turn`, `start_position`, `state`, `str` |
| 2212 | `_movement_event` | 関数 / private候補 | 静的同名なし | `CostMode`, `Direction`, `MovementRule`, `Position`, `Sequence`, `_position_to_list`, `blocked_position`, `command_type`, `cost_mode`, `direction`, `end_position`, `entered_cells`, `event_type`, `fuel_after`, `fuel_before`, `fuel_delta`, `int`, `make_turn_event`, `movement_raw_cost`, `observation_updates`, `outcome`, `payload`, `position`, `resolved_route`, `srs_turn`, `start_position`, `str`, `target_position` |
| 2256 | `_movement_outcome` | 関数 / private候補 | 静的同名なし | `Direction`, `Position`, `Sequence`, `blocked_position`, `entered_cells`, `len`, `route`, `str` |
| 2269 | `_movement_turn_cost` | 関数 / private候補 | 静的同名なし | `SrsContracts`, `SrsMovementError`, `bool`, `contracts`, `int`, `isinstance`, `turn_cost` |
| 2276 | `fuel_delta_for_movement_raw_cost` | 関数 / 公開候補 | `srs/test_engine_movement.py` | `CostMode`, `SrsContracts`, `SrsMovementError`, `_movement_raw_cost_denominator`, `bool`, `contracts`, `cost_mode`, `denominator`, `int`, `isinstance`, `movement_raw_cost` |
| 2295 | `_normalize_cost_mode` | 関数 / private候補 | 静的同名なし | `CostMode`, `SrsContracts`, `SrsMovementError`, `ValueError`, `contracts`, `cost_mode`, `exc`, `normalized`, `raw_cost_mode` |
| 2310 | `_movement_raw_cost_denominator` | 関数 / private候補 | 静的同名なし | `SrsContracts`, `SrsMovementError`, `bool`, `contracts`, `denominator`, `int`, `isinstance` |
| 2317 | `_reconstruct_route` | 関数 / private候補 | `archive/evaluation/srs/evaluate_policies.py` | `Direction`, `Mapping`, `Position`, `SrsMovementError`, `came_from`, `current`, `direction`, `list`, `previous`, `route`, `start`, `target`, `tuple` |
| 2335 | `_step_position` | 関数 / private候補 | `archive/evaluation/srs/evaluate_policies.py`, `hud.py`, `srs/test_engine_movement.py` | `Direction`, `Position`, `deltas`, `direction`, `dx`, `dy`, `position` |
| 2346 | `_position_sort_key` | 関数 / private候補 | `srs/encounter.py` | `Position`, `int`, `position`, `tuple` |
| 2350 | `_position_to_list` | 関数 / private候補 | `srs/run_fixture.py` | `Position`, `int`, `list`, `position` |
| 2354 | `_override_move_to_event` | 関数 / private候補 | 静的同名なし | `Direction`, `Position`, `Sequence`, `_position_to_list`, `dict`, `direction`, `event`, `make_turn_event`, `payload`, `resolved_route`, `target_position` |

### `srs/event_format.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 11 | `format_srs_event_summary` | 関数 / 公開候補 | `srs/test_event_format.py` | `event`, `format_srs_event_summary_lines`, `lines`, `log`, `str` |
| 17 | `format_srs_debug_event` | 関数 / 公開候補 | `srs/test_event_format.py` | `_compact_payload_tokens`, `_debug_position_tokens`, `dict`, `event`, `log`, `payload`, `str`, `tokens` |
| 26 | `format_srs_event_summary_lines` | 関数 / 公開候補 | `integrated_play.py`, `srs/run_manual_eval.py`, `srs/test_event_format.py` | `_format_combat_transitioned`, `_format_encounter`, `_format_interact_accepted`, `_format_interact_rejected`, `_format_move_accepted`, `_format_object_consumed`, `_format_observation`, `_format_rejected`, `_format_station_activated`, `_format_stopped`, `_format_warp_accepted`, `_format_warp_rejected`, `dict`, `event`, `event_type`, `list`, `log`, `payload`, `str` |
| 60 | `_format_move_accepted` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_display_position_text`, `_route_text`, `destination`, `parts`, `payload`, `route`, `str` |
| 77 | `_format_rejected` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_reason_text`, `payload`, `prefix`, `reason`, `str` |
| 84 | `_format_stopped` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_display_position_text`, `payload`, `position`, `str`, `terrain` |
| 96 | `_format_observation` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_observation_size_text`, `list`, `payload`, `size`, `str`, `update_line` |
| 110 | `_format_interact_accepted` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_display_position_text`, `_interaction_identity`, `identity`, `payload`, `position`, `result`, `str` |
| 117 | `_interaction_identity` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `key`, `payload`, `str` |
| 121 | `_format_interact_rejected` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_format_rejected`, `_interaction_identity`, `identity`, `payload`, `result`, `str` |
| 127 | `_format_object_consumed` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_display_position_text`, `_with_capacity`, `after`, `all`, `choice`, `delta`, `float`, `fuel_after`, `fuel_capacity`, `fuel_delta`, `int`, `isinstance`, `key`, `label`, `object_type`, `parts`, `payload`, `position`, `recovery`, `salvage_after`, `salvage_before`, `salvage_value`, `str`, `target`, `value` |
| 159 | `_format_station_activated` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_upgrade_label`, `after`, `applied_upgrade`, `before`, `changes`, `key`, `label`, `lines`, `list`, `parts`, `payload`, `salvage_after`, `salvage_before`, `str`, `upgrade_label` |
| 180 | `_format_warp_accepted` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_display_position_text`, `direction`, `payload`, `start`, `str` |
| 188 | `_format_warp_rejected` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_reason_text`, `payload`, `reason`, `str` |
| 195 | `_format_combat_transitioned` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_display_position_text`, `isinstance`, `payload`, `phase`, `player_action`, `str`, `summary`, `target_id`, `target_position` |
| 212 | `_format_encounter` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_format_number`, `_spawned_enemy_text`, `payload`, `prefix`, `roll`, `spawned_enemy`, `str`, `threshold` |
| 228 | `_debug_position_tokens` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_display_position_text`, `_internal_position_text`, `display`, `internal`, `key`, `label`, `list`, `pairs`, `payload`, `str`, `tokens` |
| 250 | `_compact_payload_tokens` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_list_debug_summary`, `_mapping_debug_summary`, `isinstance`, `key`, `list`, `payload`, `sorted`, `str`, `tokens`, `value` |
| 275 | `_mapping_debug_summary` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `compact_parts`, `isinstance`, `key`, `len`, `list`, `mapping`, `sorted`, `str`, `value` |
| 288 | `_list_debug_summary` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `Sequence`, `all`, `isinstance`, `len`, `str`, `value`, `values` |
| 294 | `_observation_size_text` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `payload`, `size`, `str` |
| 301 | `_route_text` | 関数 / private候補 | 静的同名なし | `Sequence`, `bytes`, `isinstance`, `item`, `items`, `object`, `str`, `value` |
| 310 | `_reason_text` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `direction`, `explicit_reason`, `isinstance`, `outcome`, `payload`, `str` |
| 340 | `_spawned_enemy_text` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `_display_position_text`, `enemy_id`, `enemy_tier`, `payload`, `spawn_position`, `str`, `tokens` |
| 358 | `_upgrade_label` | 関数 / private候補 | 静的同名なし | `applied_upgrade`, `labels`, `str` |
| 370 | `_with_capacity` | 関数 / private候補 | 静的同名なし | `capacity`, `object`, `str`, `value` |
| 376 | `_format_number` | 関数 / private候補 | 静的同名なし | `float`, `isinstance`, `object`, `str`, `value` |
| 382 | `_display_position_text` | 関数 / private候補 | `hud.py` | `_coerce_position`, `display_x`, `display_y`, `object`, `position`, `str`, `to_display_position`, `value` |
| 390 | `_internal_position_text` | 関数 / private候補 | 静的同名なし | `_coerce_position`, `object`, `position`, `str`, `value` |
| 397 | `_coerce_position` | 関数 / private候補 | 静的同名なし | `Position`, `Sequence`, `bytes`, `int`, `isinstance`, `len`, `object`, `str`, `value`, `x`, `y` |

### `srs/generate.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 24 | `SrsGenerationError` | 型 / 公開候補 | `srs/test_generate.py` | `ValueError` |
| 28 | `MAP_WIDTH` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 29 | `MAP_HEIGHT` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 30 | `MAP_CENTER` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 34 | `EDGE_POSITIONS` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_generate.py`, `srs/test_observation.py`, `test_integrated_play.py` | 未判定 |
| 41 | `SECTOR_EXTRA_OBJECTS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 49 | `resource_cache_restore_values` | 関数 / 公開候補 | `srs/test_generate.py` | `SrsGenerationError`, `cache_count`, `int`, `range`, `tuple` |
| 55 | `create_sector` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/run_fixture.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_generate.py`, `srs/test_observation.py` | `MAP_HEIGHT`, `MAP_WIDTH`, `SectorDescriptor`, `SrsActualMap`, `SrsContracts`, `SrsGameState`, `SrsGenerationError`, `SrsKnownState`, `SrsObjectType`, `SrsPersistentState`, `_apply_rift_barriers`, `_apply_warp_flags`, `_iter_cells`, `_make_floor_cells`, `_place_objects`, `actual_map`, `cell`, `cells`, `contracts`, `descriptor`, `frozenset`, `height`, `int`, `known_state`, `object_id`, `objects`, `persistent_state`, `player_position`, `position`, `row`, `state`, `tuple`, `validate_sector_descriptor`, `width` |
| 115 | `_make_floor_cells` | 関数 / private候補 | 静的同名なし | `SrsCell`, `SrsTerrainType`, `height`, `int`, `list`, `range`, `width` |
| 122 | `_apply_rift_barriers` | 関数 / private候補 | 静的同名なし | `Direction`, `SrsCell`, `SrsTerrainType`, `blocked_edges`, `cells`, `edge`, `frozenset`, `len`, `list`, `range`, `row`, `x` |
| 138 | `_apply_warp_flags` | 関数 / private候補 | 静的同名なし | `Direction`, `SectorDescriptor`, `SrsCell`, `SrsGenerationError`, `_add_warp_flag`, `_edge_cells`, `_has_floor_square`, `cells`, `descriptor`, `direction`, `len`, `list`, `position`, `warp_positions` |
| 153 | `_edge_cells` | 関数 / private候補 | 静的同名なし | `Direction`, `Iterable`, `Position`, `direction`, `height`, `int`, `range`, `width`, `x`, `y` |
| 163 | `_has_floor_square` | 関数 / private候補 | `srs/engine.py` | `Position`, `SrsCell`, `SrsTerrainType`, `all`, `bool`, `cell`, `cells`, `height`, `len`, `list`, `min_x`, `min_y`, `position`, `range`, `square`, `width` |
| 183 | `_add_warp_flag` | 関数 / private候補 | 静的同名なし | `Direction`, `Position`, `SrsCell`, `base`, `cells`, `direction`, `frozenset`, `list`, `position` |
| 193 | `_place_objects` | 関数 / private候補 | 静的同名なし | `Position`, `SECTOR_EXTRA_OBJECTS`, `SectorDescriptor`, `SrsCell`, `SrsGenerationError`, `SrsObjectState`, `SrsObjectType`, `_assign_resource_cache_metadata`, `_collect_object_candidates`, `_edge_cells`, `any`, `candidates`, `cells`, `d`, `descriptor`, `dict`, `impassable`, `len`, `list`, `next`, `object_id`, `object_specs`, `object_type`, `objects`, `p`, `player_position`, `position`, `random`, `rng`, `shuffled`, `str` |
| 237 | `_assign_resource_cache_metadata` | 関数 / private候補 | 静的同名なし | `SrsObjectState`, `SrsObjectType`, `dict`, `fuel_restore`, `len`, `object_id`, `objects`, `resource_cache`, `resource_cache_ids`, `resource_cache_restore_values`, `restore_values`, `sorted`, `state`, `str`, `zip` |
| 256 | `_collect_object_candidates` | 関数 / private候補 | 静的同名なし | `Position`, `SrsCell`, `SrsTerrainType`, `candidates`, `cell`, `cells`, `enumerate`, `list`, `player_position`, `position`, `row`, `x`, `y` |
| 277 | `_iter_cells` | 関数 / private候補 | `srs/test_generate.py` | `Iterable`, `Position`, `SrsActualMap`, `SrsCell`, `actual_map`, `cell`, `enumerate`, `row`, `tuple`, `x`, `y` |

### `srs/log.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 8 | `MOVE_ACCEPTED` | 代入・定数候補 / 公開候補 | `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_movement.py`, `srs/test_event_format.py`, `srs/test_integrated_combat_payload.py`, `srs/test_log.py` | 未判定 |
| 9 | `MOVE_REJECTED` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_movement.py`, `srs/test_evaluate_policies.py`, `srs/test_integrated_combat_payload.py`, `srs/test_log.py` | 未判定 |
| 10 | `WAIT_ACCEPTED` | 代入・定数候補 / 公開候補 | `srs/engine.py`, `srs/test_engine_movement.py`, `srs/test_integrated_combat.py` | 未判定 |
| 11 | `STOPPED_BEFORE_IMPASSABLE` | 代入・定数候補 / 公開候補 | `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_movement.py`, `srs/test_event_format.py`, `srs/test_integrated_combat.py` | 未判定 |
| 12 | `OBSERVATION_UPDATED` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_movement.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_integrated_combat_payload.py`, `srs/test_log.py` | 未判定 |
| 13 | `INTERACT_ACCEPTED` | 代入・定数候補 / 公開候補 | `integrated_play.py`, `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_interaction.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_log.py`, `srs/test_observation.py` | 未判定 |
| 14 | `INTERACT_REJECTED` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_log.py` | 未判定 |
| 15 | `OBJECT_CONSUMED` | 代入・定数候補 / 公開候補 | `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_interaction.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_log.py` | 未判定 |
| 16 | `STATION_ACTIVATED` | 代入・定数候補 / 公開候補 | `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_interaction.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_log.py` | 未判定 |
| 17 | `WARP_EXIT_ACCEPTED` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_log.py`, `test_integrated_play.py` | 未判定 |
| 18 | `WARP_EXIT_REJECTED` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_combat.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_log.py` | 未判定 |
| 19 | `COMBAT_TRANSITIONED` | 代入・定数候補 / 公開候補 | `srs/engine.py`, `srs/event_format.py`, `srs/test_engine_combat.py`, `srs/test_event_format.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py` | 未判定 |
| 20 | `COMBAT_REJECTED` | 代入・定数候補 / 公開候補 | `srs/engine.py`, `srs/event_format.py`, `srs/test_event_format.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py` | 未判定 |
| 21 | `ENCOUNTER_ROLLED` | 代入・定数候補 / 公開候補 | `srs/encounter.py`, `srs/event_format.py`, `srs/test_event_format.py` | 未判定 |
| 24 | `make_turn_event` | 関数 / 公開候補 | `srs/encounter.py`, `srs/engine.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_log.py` | `Any`, `Mapping`, `SrsTurnEvent`, `dict`, `event_type`, `int`, `payload`, `srs_turn`, `str` |
| 37 | `build_srs_log` | 関数 / 公開候補 | `srs/run_fixture.py`, `srs/test_fixtures.py`, `srs/test_log.py` | `Sequence`, `SrsGameLog`, `SrsTurnEvent`, `events`, `tuple` |

### `srs/model.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 9 | `SrsModelError` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/engine.py`, `srs/test_generate.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py` | `ValueError` |
| 13 | `Direction` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `display_reference.py`, `hud.py`, `integrated_play.py`, `srs/contracts.py`, `srs/engine.py`, `srs/generate.py`, `srs/render.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `srs/test_sector_exit_contract.py`, `test_hud.py`, `test_integrated_play.py` | `Enum`, `str` |
| 20 | `SectorType` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/encounter.py`, `srs/generate.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_generate.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `test_hud.py`, `test_integrated_play.py` | `Enum`, `str` |
| 30 | `SrsTerrainType` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `display_reference.py`, `hud.py`, `srs/encounter.py`, `srs/engine.py`, `srs/generate.py`, `srs/render.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_engine_combat.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_hud.py`, `test_integrated_play.py` | `Enum`, `str` |
| 42 | `SrsObjectType` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `display_reference.py`, `hud.py`, `integrated_play.py`, `srs/encounter.py`, `srs/engine.py`, `srs/generate.py`, `srs/render.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_evaluate_policies.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_hud.py`, `test_integrated_play.py` | `Enum`, `str` |
| 50 | `SrsActorType` | 型 / 公開候補 | 静的同名なし | `Enum`, `str` |
| 54 | `SrsWeaponType` | 型 / 公開候補 | `srs/engine.py`, `srs/run_fixture.py`, `srs/test_engine_combat.py`, `srs/test_integrated_combat.py`, `srs/test_model.py` | `Enum`, `str` |
| 60 | `SrsEnemyTier` | 型 / 公開候補 | `display_reference.py`, `srs/encounter.py`, `srs/engine.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_model.py`, `srs/test_render.py`, `test_hud.py`, `test_integrated_play.py` | `Enum`, `str` |
| 67 | `SrsCombatPhase` | 型 / 公開候補 | `srs/engine.py`, `srs/run_fixture.py`, `srs/test_engine_combat.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_model.py`, `test_hud.py` | `Enum`, `str` |
| 73 | `SrsPlayerAttackAction` | 型 / 公開候補 | `srs/engine.py`, `srs/run_fixture.py`, `srs/test_model.py` | `Enum`, `str` |
| 78 | `SrsEnemyReaction` | 型 / 公開候補 | `srs/engine.py`, `srs/run_fixture.py`, `srs/test_model.py` | `Enum`, `str` |
| 83 | `SrsSalvageChoice` | 型 / 公開候補 | `srs/engine.py`, `srs/run_fixture.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_model.py` | `Enum`, `str` |
| 90 | `SrsBaseUpgrade` | 型 / 公開候補 | `srs/engine.py`, `srs/run_fixture.py`, `srs/test_engine_interaction.py`, `srs/test_model.py` | `Enum`, `str` |
| 99 | `ResourceManagementMode` | 型 / 公開候補 | 静的同名なし | `Enum`, `str` |
| 103 | `CostMode` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/contracts.py`, `srs/engine.py`, `srs/run_fixture.py`, `srs/test_engine_movement.py`, `srs/test_evaluate_policies.py` | `Enum`, `str` |
| 108 | `MovementRule` | 型 / 公開候補 | `srs/contracts.py`, `srs/engine.py` | `Enum`, `str` |
| 114 | `ObservationMode` | 型 / 公開候補 | `srs/contracts.py`, `srs/run_fixture.py`, `srs/test_contracts.py` | `Enum`, `str` |
| 119 | `InteractionMode` | 型 / 公開候補 | 静的同名なし | `Enum`, `str` |
| 124 | `CollisionBehavior` | 型 / 公開候補 | 静的同名なし | `Enum`, `str` |
| 128 | `_freeze_mapping` | 関数 / private候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/contracts.py`, `srs/encounter.py` | `Any`, `Mapping`, `MappingProxyType`, `dict`, `mapping` |
| 132 | `_enemy_tier_sort_key` | 関数 / private候補 | 静的同名なし | `SrsEnemyTier`, `int`, `order`, `tier` |
| 142 | `_freeze_enemy_mapping` | 関数 / private候補 | 静的同名なし | `Mapping`, `MappingProxyType`, `_enemy_tier_sort_key`, `enemy`, `enemy_id`, `item`, `mapping`, `sorted`, `str` |
| 157 | `Position` | 型 / 公開候補 | `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `display.py`, `display_reference.py`, `engine.py`, `event_format.py`, `hud.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/encounter.py`, `srs/engine.py`, `srs/event_format.py`, `srs/generate.py`, `srs/render.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixture_regression.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `srs/test_sector_exit_contract.py`, `test_engine.py`, `test_hud.py`, `test_integrated_play.py`, `test_simulate.py` | `dataclass`, `int` |
| 163 | `SrsWeaponProfile` | 型 / 公開候補 | 静的同名なし | `ResourceManagementMode`, `SrsModelError`, `SrsWeaponType`, `dataclass`, `int`, `self` |
| 171 | `SrsWeaponProfile.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsModelError`, `self` |
| 183 | `SrsPlayerCombatState` | 型 / 公開候補 | `srs/engine.py`, `srs/run_fixture.py`, `srs/test_model.py`, `test_hud.py` | `SrsModelError`, `dataclass`, `int`, `self` |
| 198 | `SrsPlayerCombatState.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsModelError`, `self` |
| 234 | `SrsEnemyCombatState` | 型 / 公開候補 | `hud.py`, `srs/encounter.py`, `srs/engine.py`, `test_integrated_play.py` | `Position`, `SrsEnemyTier`, `SrsModelError`, `bool`, `dataclass`, `float`, `int`, `self`, `str` |
| 245 | `SrsEnemyCombatState.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsModelError`, `self` |
| 260 | `default_weapon_profiles` | 関数 / 公開候補 | `srs/engine.py`, `srs/test_model.py` | `Mapping`, `ResourceManagementMode`, `SrsWeaponProfile`, `SrsWeaponType`, `_freeze_mapping` |
| 285 | `enemy_tier_defaults` | 関数 / 公開候補 | 静的同名なし | `SrsEnemyTier`, `defaults`, `int`, `tier`, `tuple` |
| 297 | `create_enemy_combat_state` | 関数 / 公開候補 | `display_reference.py`, `srs/encounter.py`, `srs/run_fixture.py`, `srs/test_engine_combat.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_model.py`, `srs/test_render.py`, `test_hud.py` | `Position`, `SrsEnemyCombatState`, `SrsEnemyTier`, `attack_damage`, `bool`, `drop_salvage`, `durability`, `enemy_id`, `enemy_tier_defaults`, `float`, `movement_power`, `position`, `salvage_drop_chance`, `salvage_drop_roll`, `str`, `tier` |
| 321 | `SrsCombatState` | 型 / 公開候補 | `display_reference.py`, `hud.py`, `srs/encounter.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_engine_combat.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_model.py`, `srs/test_render.py`, `test_hud.py`, `test_integrated_play.py` | `Mapping`, `SrsCombatPhase`, `SrsEnemyCombatState`, `SrsModelError`, `SrsPlayerCombatState`, `SrsWeaponProfile`, `SrsWeaponType`, `_freeze_enemy_mapping`, `_freeze_mapping`, `any`, `bool`, `dataclass`, `default_weapon_profiles`, `dict`, `enemy_id`, `field`, `int`, `normalized_enemies`, `normalized_weapons`, `object`, `property`, `self`, `state`, `str` |
| 329 | `SrsCombatState.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsModelError`, `_freeze_enemy_mapping`, `_freeze_mapping`, `any`, `enemy_id`, `normalized_enemies`, `normalized_weapons`, `object`, `self`, `state` |
| 344 | `SrsCombatState.enemy_presence` | メソッド / 公開候補 | `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `srs/encounter.py`, `srs/engine.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_engine_combat.py`, `srs/test_fixture_regression.py`, `srs/test_fixtures.py`, `srs/test_model.py` | `bool`, `property`, `self` |
| 348 | `SrsCombatState.target_available` | メソッド / 公開候補 | `srs/engine.py`, `srs/test_model.py` | `bool`, `property`, `self` |
| 353 | `SectorDescriptor` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/engine.py`, `srs/generate.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_generate.py`, `srs/test_model.py`, `srs/test_observation.py` | `Direction`, `Position`, `SectorType`, `dataclass`, `frozenset`, `getattr`, `int`, `name`, `object`, `self`, `str` |
| 362 | `SectorDescriptor.__post_init__` | メソッド / private候補 | 静的同名なし | `frozenset`, `getattr`, `name`, `object`, `self` |
| 368 | `SrsObjectState` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `hud.py`, `srs/engine.py`, `srs/generate.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_model.py`, `test_integrated_play.py` | `Any`, `Mapping`, `Position`, `SrsObjectType`, `_freeze_mapping`, `bool`, `dataclass`, `dict`, `field`, `object`, `self`, `str` |
| 376 | `SrsObjectState.__post_init__` | メソッド / private候補 | 静的同名なし | `_freeze_mapping`, `object`, `self` |
| 381 | `SrsCell` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `display_reference.py`, `srs/engine.py`, `srs/generate.py`, `srs/run_fixture.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_render.py`, `test_hud.py` | `Direction`, `SrsTerrainType`, `dataclass`, `frozenset`, `object`, `self`, `str` |
| 387 | `SrsCell.__post_init__` | メソッド / private候補 | 静的同名なし | `frozenset`, `object`, `self` |
| 392 | `SrsActualMap` | 型 / 公開候補 | `srs/engine.py`, `srs/generate.py`, `srs/run_fixture.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_model.py`, `srs/test_observation.py` | `IndexError`, `Position`, `SrsCell`, `SrsModelError`, `any`, `bool`, `dataclass`, `int`, `len`, `normalized`, `object`, `position`, `row`, `self`, `tuple` |
| 397 | `SrsActualMap.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsModelError`, `any`, `len`, `normalized`, `object`, `row`, `self`, `tuple` |
| 405 | `SrsActualMap.contains` | メソッド / 公開候補 | `hud.py`, `srs/engine.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_model.py`, `test_integrated_play.py` | `Position`, `bool`, `position`, `self` |
| 408 | `SrsActualMap.cell_at` | メソッド / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `display_reference.py`, `srs/encounter.py`, `srs/engine.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_engine_combat.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixture_regression.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_render.py`, `test_hud.py`, `test_integrated_play.py` | `IndexError`, `Position`, `SrsCell`, `position`, `self` |
| 415 | `SrsKnownState` | 型 / 公開候補 | `srs/engine.py`, `srs/generate.py`, `srs/test_model.py` | `Mapping`, `Position`, `SrsCell`, `SrsModelError`, `_freeze_mapping`, `dataclass`, `dict`, `discovered_cells`, `field`, `frozenset`, `known_cells`, `object`, `self`, `set`, `visited_cells` |
| 420 | `SrsKnownState.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsModelError`, `_freeze_mapping`, `discovered_cells`, `frozenset`, `known_cells`, `object`, `self`, `set`, `visited_cells` |
| 434 | `SrsPersistentState` | 型 / 公開候補 | `srs/engine.py`, `srs/generate.py`, `srs/test_model.py` | `Direction`, `Mapping`, `Position`, `SectorType`, `_freeze_mapping`, `dataclass`, `dict`, `field`, `flags`, `frozenset`, `getattr`, `int`, `name`, `object`, `position`, `self`, `str` |
| 449 | `SrsPersistentState.__post_init__` | メソッド / private候補 | 静的同名なし | `_freeze_mapping`, `flags`, `frozenset`, `getattr`, `name`, `object`, `position`, `self` |
| 464 | `SrsGameState` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `hud.py`, `integrated_play.py`, `srs/encounter.py`, `srs/engine.py`, `srs/generate.py`, `srs/render.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_generate.py`, `srs/test_model.py`, `srs/test_observation.py`, `test_integrated_play.py` | `Mapping`, `Position`, `SectorDescriptor`, `SrsActualMap`, `SrsCombatState`, `SrsKnownState`, `SrsModelError`, `SrsObjectState`, `SrsPersistentState`, `SrsPlayerCombatState`, `_freeze_mapping`, `any`, `cell`, `dataclass`, `dict`, `enemy`, `field`, `int`, `map_object_ids`, `normalized_objects`, `object`, `object_id`, `row`, `self`, `set`, `state`, `str` |
| 477 | `SrsGameState.__post_init__` | メソッド / private候補 | 静的同名なし | `SrsModelError`, `_freeze_mapping`, `any`, `cell`, `enemy`, `map_object_ids`, `normalized_objects`, `object`, `object_id`, `row`, `self`, `set`, `state` |
| 500 | `SrsTurnEvent` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/event_format.py`, `srs/log.py`, `srs/test_integrated_combat.py`, `test_integrated_play.py` | `Any`, `Mapping`, `_freeze_mapping`, `dataclass`, `dict`, `field`, `int`, `object`, `self`, `str` |
| 505 | `SrsTurnEvent.__post_init__` | メソッド / private候補 | 静的同名なし | `_freeze_mapping`, `object`, `self` |
| 510 | `SrsGameLog` | 型 / 公開候補 | `srs/log.py`, `srs/run_fixture.py` | `SrsTurnEvent`, `dataclass`, `object`, `self`, `tuple` |
| 513 | `SrsGameLog.__post_init__` | メソッド / private候補 | 静的同名なし | `object`, `self`, `tuple` |
| 518 | `SrsCommand` | 型 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `integrated_play.py`, `srs/engine.py`, `srs/run_fixture.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_model.py`, `srs/test_observation.py` | `Direction`, `Mapping`, `Position`, `SrsBaseUpgrade`, `SrsEnemyReaction`, `SrsModelError`, `SrsPlayerAttackAction`, `SrsSalvageChoice`, `SrsWeaponType`, `ValueError`, `_freeze_mapping`, `base_upgrade_choice`, `command_type`, `dataclass`, `dict`, `direction`, `enemy_id`, `enemy_reactions`, `exc`, `exit_direction`, `field`, `hash`, `int`, `isinstance`, `object`, `player_attack_action`, `player_attack_weapon`, `reaction`, `route`, `salvage_choice`, `self`, `sorted`, `str`, `tuple` |
| 530 | `SrsCommand.__post_init__` | メソッド / private候補 | 静的同名なし | `Direction`, `Mapping`, `SrsBaseUpgrade`, `SrsEnemyReaction`, `SrsModelError`, `SrsPlayerAttackAction`, `SrsSalvageChoice`, `SrsWeaponType`, `ValueError`, `_freeze_mapping`, `base_upgrade_choice`, `command_type`, `direction`, `enemy_id`, `enemy_reactions`, `exc`, `exit_direction`, `isinstance`, `object`, `player_attack_action`, `player_attack_weapon`, `reaction`, `route`, `salvage_choice`, `self`, `str`, `tuple` |
| 618 | `SrsCommand.__hash__` | メソッド / private候補 | 静的同名なし | `hash`, `int`, `self`, `sorted`, `tuple` |
| 636 | `SrsCommandResult` | 型 / 公開候補 | `integrated_play.py`, `srs/engine.py`, `srs/test_integrated_combat.py`, `srs/test_model.py`, `test_integrated_play.py` | `SrsGameState`, `SrsTurnEvent`, `dataclass`, `object`, `self`, `tuple` |
| 640 | `SrsCommandResult.__post_init__` | メソッド / private候補 | 静的同名なし | `object`, `self`, `tuple` |
| 644 | `validate_sector_exit_directions` | 関数 / 公開候補 | `srs/test_sector_exit_contract.py` | `Direction`, `SectorType`, `SrsModelError`, `allowed_exit_edges`, `any`, `board_edge_directions`, `direction`, `frozenset`, `group`, `groups`, `isinstance`, `left`, `rift_blocked_edges`, `right`, `sector_type` |
| 673 | `validate_sector_spawn_geometry` | 関数 / 公開候補 | `srs/test_model.py`, `srs/test_sector_exit_contract.py` | `Direction`, `Position`, `SrsModelError`, `direction`, `edges`, `frozenset`, `height`, `int`, `isinstance`, `rift_blocked_edges`, `spawn_position`, `touches_edge`, `type`, `width`, `x`, `y` |
| 704 | `validate_sector_descriptor` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/engine.py`, `srs/generate.py`, `srs/test_model.py` | `SectorDescriptor`, `descriptor`, `validate_sector_exit_directions`, `validate_sector_spawn_geometry` |

### `srs/render.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 8 | `UNKNOWN_SYMBOL` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 10 | `_TERRAIN_SYMBOLS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 22 | `_OBJECT_SYMBOLS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 30 | `_CONSUMED_OBJECT_SYMBOLS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 35 | `_WARP_SYMBOLS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 43 | `render_known_map` | 関数 / 公開候補 | `srs/run_fixture.py`, `srs/test_render.py` | `SrsGameState`, `_render_known_map`, `state`, `str` |
| 47 | `render_known_map_spaced` | 関数 / 公開候補 | `srs/test_render.py` | `SrsGameState`, `_render_known_map`, `state`, `str` |
| 51 | `render_display_map` | 関数 / 公開候補 | `integrated_play.py`, `srs/run_manual_eval.py`, `srs/test_display_snapshot.py`, `srs/test_render.py`, `test_integrated_play.py` | `SrsGameState`, `_combat_enemy_tokens_by_position`, `_display_cell_symbol`, `_display_cell_token_width`, `cell_token_width`, `display_x`, `display_y`, `enemy_tokens_by_position`, `from_display_position`, `int`, `internal_position`, `list`, `range`, `raw_rows`, `rows`, `state`, `str`, `symbol`, `symbols`, `tuple`, `x_axis` |
| 81 | `to_display_position` | 関数 / 公開候補 | `hud.py`, `srs/event_format.py`, `srs/run_manual_eval.py`, `srs/test_render.py` | `Position`, `int`, `position`, `tuple` |
| 85 | `from_display_position` | 関数 / 公開候補 | `srs/test_render.py` | `Position`, `int`, `x`, `y` |
| 89 | `render_row_for_internal_y` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_results.py`, `srs/run_manual_eval.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py` | `height`, `int`, `y` |
| 93 | `_render_known_map` | 関数 / private候補 | 静的同名なし | `Position`, `SrsGameState`, `_render_position`, `cell_separator`, `chars`, `list`, `position`, `range`, `rows`, `state`, `str`, `x`, `y` |
| 104 | `_render_position` | 関数 / private候補 | 静的同名なし | `Position`, `SrsGameState`, `UNKNOWN_SYMBOL`, `_known_cell_symbol`, `position`, `state`, `str` |
| 113 | `_display_cell_symbol` | 関数 / private候補 | 静的同名なし | `Mapping`, `Position`, `SrsGameState`, `UNKNOWN_SYMBOL`, `_has_visible_enemy`, `_known_cell_symbol`, `enemy_token`, `enemy_tokens_by_position`, `position`, `state`, `str` |
| 133 | `_combat_enemy_tokens_by_position` | 関数 / private候補 | 静的同名なし | `Position`, `SrsGameState`, `combat_state`, `dict`, `enemy`, `enumerate`, `index`, `state`, `str` |
| 144 | `_display_cell_token_width` | 関数 / private候補 | 静的同名なし | `Sequence`, `force_min_width`, `int`, `len`, `longest`, `max`, `raw_rows`, `str`, `symbol`, `symbols`, `tuple` |
| 153 | `_has_visible_enemy` | 関数 / private候補 | 静的同名なし | `Position`, `SrsGameState`, `any`, `bool`, `combat_state`, `enemy`, `position`, `state` |
| 160 | `_known_cell_symbol` | 関数 / private候補 | 静的同名なし | `Position`, `SrsGameState`, `_CONSUMED_OBJECT_SYMBOLS`, `_OBJECT_SYMBOLS`, `_TERRAIN_SYMBOLS`, `_WARP_SYMBOLS`, `cell`, `consumed_symbol`, `object_state`, `position`, `state`, `str` |

### `srs/run_fixture.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 47 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 48 | `FIXTURES_DIR` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_results.py`, `srs/run_manual_eval.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_fixture_regression.py`, `srs/test_fixtures.py`, `srs/test_generate.py` | 未判定 |
| 50 | `_ALLOWED_COMMAND_KEYS` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 65 | `_ALLOWED_COMMAND_TYPES` | 代入・定数候補 / private候補 | 静的同名なし | 未判定 |
| 68 | `SrsFixtureError` | 型 / 公開候補 | `srs/test_fixtures.py` | `ValueError` |
| 73 | `SrsFixtureRunResult` | 型 / 公開候補 | `archive/evaluation/srs/validate_phase2_results.py`, `srs/run_manual_eval.py`, `srs/test_fixture_regression.py` | `Any`, `Mapping`, `SrsGameLog`, `SrsGameState`, `dataclass`, `str` |
| 83 | `FixtureCommandPlan` | 型 / 公開候補 | 静的同名なし | `FixedEncounterRoll`, `SrsCommand`, `dataclass` |
| 88 | `load_fixture` | 関数 / 公開候補 | `srs/test_fixtures.py` | `Any`, `FileNotFoundError`, `Mapping`, `OSError`, `Path`, `SrsFixtureError`, `dict`, `exc`, `isinstance`, `json`, `path`, `payload`, `str` |
| 102 | `command_from_json` | 関数 / 公開候補 | 静的同名なし | `Any`, `Direction`, `Mapping`, `Position`, `SrsBaseUpgrade`, `SrsCommand`, `SrsEnemyReaction`, `SrsFixtureError`, `SrsPlayerAttackAction`, `SrsSalvageChoice`, `SrsWeaponType`, `ValueError`, `_ALLOWED_COMMAND_KEYS`, `_ALLOWED_COMMAND_TYPES`, `_direction`, `_position`, `_required_str`, `base_upgrade_choice`, `command_type`, `data`, `enemy_id`, `enemy_reactions`, `exc`, `exit_direction`, `isinstance`, `item`, `list`, `player_attack_action`, `player_attack_weapon`, `raw_enemy_reactions`, `reaction`, `route`, `route_value`, `salvage_choice`, `set`, `sorted`, `str`, `target`, `target_object_id`, `tuple`, `unknown_fields` |
| 187 | `fixture_command_plan_from_json` | 関数 / 公開候補 | 静的同名なし | `Any`, `FixtureCommandPlan`, `Mapping`, `_encounter_roll_from_json`, `command`, `command_from_json`, `data`, `encounter_roll`, `str` |
| 193 | `state_from_fixture` | 関数 / 公開候補 | 静的同名なし | `Any`, `Mapping`, `SrsContracts`, `SrsFixtureError`, `SrsGameState`, `_apply_cell_overrides`, `_apply_persistent_overrides`, `_apply_reveal`, `_combat_state`, `_optional_int`, `_optional_position`, `_player_state`, `_sector_descriptor`, `cell_overrides`, `combat`, `contracts`, `create_sector`, `data`, `descriptor`, `fuel`, `generated_state`, `initial`, `isinstance`, `max_fuel`, `persistent`, `player_position`, `player_state`, `replace`, `reveal`, `srs_turn`, `state`, `str` |
| 236 | `run_fixture` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_results.py`, `srs/run_manual_eval.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_event_format.py`, `srs/test_fixture_regression.py`, `srs/test_fixtures.py`, `srs/test_run_manual_eval.py` | `Path`, `REPO_ROOT`, `SrsContracts`, `SrsFixtureRunResult`, `contracts`, `fixture_data`, `load_default_contracts`, `load_fixture`, `path`, `resolved_contracts`, `run_fixture_data` |
| 242 | `run_fixture_data` | 関数 / 公開候補 | `srs/test_fixtures.py` | `Any`, `EncounterRollDisposition`, `Mapping`, `SrsContracts`, `SrsFixtureError`, `SrsFixtureRunResult`, `_build_summary`, `_commands_from_fixture`, `_fixture_cost_mode`, `_required_str`, `_validate_expectations`, `all_events`, `apply_srs_command`, `build_srs_log`, `command_plan`, `command_plans`, `contracts`, `cost_mode`, `current_state`, `data`, `disposition`, `encounter_event`, `encounter_roll_disposition`, `enumerate`, `final_state`, `fixture_id`, `index`, `initial_state`, `isinstance`, `list`, `log`, `render_known_map`, `rendered`, `resolve_fixed_encounter_roll`, `result`, `result_state`, `state_from_fixture`, `str`, `summary`, `tuple` |
| 301 | `fixture_result_to_jsonable` | 関数 / 公開候補 | `srs/test_fixtures.py` | `Any`, `Mapping`, `SrsFixtureRunResult`, `_enemy_positions_payload`, `_enemy_salvage_drop_payload`, `_flatten_enemy_actions`, `_position_to_list`, `dict`, `enemy_actions`, `enemy_positions`, `enemy_salvage_drops`, `event`, `final_state`, `len`, `result`, `sorted`, `str` |
| 349 | `_commands_from_fixture` | 関数 / private候補 | 静的同名なし | `Any`, `FixtureCommandPlan`, `Mapping`, `SrsFixtureError`, `command`, `commands`, `data`, `fixture_command_plan_from_json`, `isinstance`, `list`, `str`, `tuple` |
| 356 | `_fixture_cost_mode` | 関数 / private候補 | 静的同名なし | `Any`, `CostMode`, `Mapping`, `SrsContracts`, `SrsFixtureError`, `ValueError`, `contracts`, `data`, `exc`, `raw_cost_mode`, `str` |
| 366 | `_sector_descriptor` | 関数 / private候補 | `integrated_play.py`, `test_integrated_play.py` | `Any`, `Mapping`, `SectorDescriptor`, `SrsFixtureError`, `_direction`, `_position`, `_required_int`, `_required_list`, `_required_str`, `_sector_type`, `data`, `frozenset`, `isinstance`, `legacy`, `sorted`, `value` |
| 383 | `_apply_reveal` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `ObservationMode`, `SrsContracts`, `SrsFixtureError`, `SrsGameState`, `contracts`, `isinstance`, `mode`, `reveal`, `reveal_full_observation`, `reveal_observation`, `state` |
| 394 | `_apply_cell_overrides` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsActualMap`, `SrsCell`, `SrsFixtureError`, `SrsGameState`, `_position`, `_terrain_type`, `actual_map`, `cell`, `dict`, `enumerate`, `index`, `isinstance`, `list`, `object_id`, `objects`, `override`, `overrides`, `position`, `raw_object_id`, `replace`, `row`, `rows`, `state`, `str`, `terrain`, `tuple` |
| 435 | `_apply_persistent_overrides` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `Position`, `SrsFixtureError`, `SrsGameState`, `_optional_position_list`, `_optional_str_list`, `activated_object_ids`, `consumed_object_ids`, `discovered_positions`, `frozenset`, `generated_state`, `isinstance`, `obj`, `object_id`, `persistent`, `player_position`, `pos`, `position`, `replace`, `restore_srs_state`, `restored`, `sorted`, `state` |
| 492 | `_combat_state` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsCombatPhase`, `SrsCombatState`, `SrsFixtureError`, `SrsGameState`, `SrsPlayerCombatState`, `ValueError`, `_combat_enemies`, `_combat_state_from_encounter_fixture`, `_optional_int`, `_player_state`, `base_combat_state`, `combat_turn`, `data`, `exc`, `isinstance`, `phase`, `player`, `player_attack_target_id`, `player_state`, `raw_phase`, `replace`, `state`, `str` |
| 531 | `_combat_enemies` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsEnemyTier`, `SrsFixtureError`, `ValueError`, `_optional_bool`, `_optional_int`, `_position`, `_required_str`, `attack_damage`, `create_enemy_combat_state`, `data`, `durability`, `enemies`, `enemy`, `enemy_id`, `enumerate`, `exc`, `index`, `isinstance`, `list`, `movement_power`, `raw_enemies`, `raw_enemy`, `raw_tier`, `replace`, `str`, `tier` |
| 563 | `_combat_state_from_encounter_fixture` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsCombatState`, `SrsEnemyTier`, `SrsFixtureError`, `SrsGameState`, `ValueError`, `_required_int`, `base_combat_state`, `combat_state_from_fixed_encounter`, `composition`, `danger_score`, `data`, `enumerate`, `exc`, `index`, `isinstance`, `list`, `player_attack_target_id`, `raw_composition`, `raw_tier`, `state`, `str`, `tuple` |
| 598 | `_encounter_roll_from_json` | 関数 / private候補 | 静的同名なし | `Any`, `FixedEncounterRoll`, `Mapping`, `SrsEnemyTier`, `SrsFixtureError`, `ValueError`, `_required_str`, `bool`, `composition`, `danger_score`, `data`, `enumerate`, `exc`, `index`, `int`, `isinstance`, `list`, `raw_composition`, `raw_danger_score`, `raw_tier`, `roll_result`, `str`, `tuple` |
| 635 | `_build_summary` | 関数 / private候補 | 静的同名なし | `Any`, `CostMode`, `Mapping`, `SrsGameLog`, `SrsGameState`, `_enemy_durabilities_payload`, `_enemy_positions_payload`, `_enemy_salvage_drop_payload`, `_flatten_enemy_actions`, `_position_to_list`, `cost_mode`, `enemy_actions`, `enemy_positions`, `enemy_salvage_drops`, `event`, `final_state`, `fixture_id`, `len`, `log`, `primary_outcome`, `render`, `sorted`, `str` |
| 690 | `_validate_expectations` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsFixtureError`, `SrsFixtureRunResult`, `_enemy_durabilities_payload`, `_enemy_positions_payload`, `_enemy_salvage_drop_payload`, `_flatten_enemy_actions`, `_normalize_expected_strings`, `_position_to_list`, `actual`, `comparisons`, `enemy_actions`, `enemy_positions`, `enemy_salvage_drops`, `event`, `event_types`, `expect`, `field_name`, `final_state`, `isinstance`, `needle`, `render_contains`, `render_not_contains`, `result`, `sorted` |
| 750 | `_enemy_positions_payload` | 関数 / private候補 | 静的同名なし | `Mapping`, `SrsGameState`, `_position_to_list`, `enemy`, `enemy_id`, `final_state`, `int`, `list`, `sorted`, `str` |
| 759 | `_enemy_durabilities_payload` | 関数 / private候補 | 静的同名なし | `Mapping`, `SrsGameState`, `enemy`, `enemy_id`, `final_state`, `int`, `sorted`, `str` |
| 768 | `_enemy_salvage_drop_payload` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsGameState`, `enemy`, `enemy_id`, `final_state`, `sorted`, `str` |
| 782 | `_flatten_enemy_actions` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsGameLog`, `action`, `actions`, `dict`, `event`, `event_actions`, `isinstance`, `list`, `log`, `str`, `tuple` |
| 794 | `_normalize_expected_strings` | 関数 / private候補 | 静的同名なし | `Any`, `SrsFixtureError`, `any`, `field_name`, `isinstance`, `item`, `list`, `str`, `value` |
| 802 | `_required_str` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsFixtureError`, `field_name`, `isinstance`, `mapping`, `str`, `value` |
| 809 | `_required_int` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsFixtureError`, `bool`, `field_name`, `int`, `isinstance`, `mapping`, `str`, `value` |
| 816 | `_required_list` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsFixtureError`, `field_name`, `isinstance`, `list`, `mapping`, `str`, `value` |
| 823 | `_optional_int` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsFixtureError`, `bool`, `default`, `field_name`, `int`, `isinstance`, `mapping`, `str`, `value` |
| 832 | `_optional_bool` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsFixtureError`, `bool`, `default`, `field_name`, `isinstance`, `mapping`, `str`, `value` |
| 841 | `_optional_position` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `Position`, `_position`, `field_name`, `mapping`, `str` |
| 847 | `_player_state` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsFixtureError`, `SrsPlayerCombatState`, `_optional_int`, `data`, `default`, `defaults`, `isinstance` |
| 874 | `_optional_str_list` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `SrsFixtureError`, `any`, `default`, `field_name`, `isinstance`, `item`, `list`, `mapping`, `str`, `value` |
| 883 | `_optional_position_list` | 関数 / private候補 | 静的同名なし | `Any`, `Mapping`, `Position`, `SrsFixtureError`, `_position`, `default`, `field_name`, `isinstance`, `item`, `list`, `mapping`, `str`, `value` |
| 892 | `_position` | 関数 / private候補 | 静的同名なし | `Any`, `Position`, `SrsFixtureError`, `bool`, `field_name`, `int`, `isinstance`, `len`, `list`, `str`, `value`, `x`, `y` |
| 901 | `_position_to_list` | 関数 / private候補 | `srs/engine.py` | `Position`, `int`, `list`, `position` |
| 905 | `_direction` | 関数 / private候補 | 静的同名なし | `Any`, `Direction`, `SrsFixtureError`, `ValueError`, `exc`, `value` |
| 912 | `_sector_type` | 関数 / private候補 | 静的同名なし | `Any`, `SectorType`, `SrsFixtureError`, `ValueError`, `exc`, `value` |
| 919 | `_terrain_type` | 関数 / private候補 | 静的同名なし | `Any`, `SrsFixtureError`, `SrsTerrainType`, `ValueError`, `exc`, `field_name`, `str`, `value` |
| 926 | `_print_cli_result` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `json`, `print`, `result` |
| 932 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_manual_eval.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `Path`, `_print_cli_result`, `argparse`, `args`, `int`, `parser`, `result`, `run_fixture` |

### `srs/run_manual_eval.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 22 | `DEFAULT_FIXTURES` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 34 | `MAP_LEGEND` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 56 | `MAP_LEGEND_COLUMNS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 57 | `MAP_LEGEND_COLUMN_WIDTH` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 59 | `VERDICT_GUIDE` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 65 | `QUESTIONS` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 72 | `VALID_STATUSES` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py` | 未判定 |
| 75 | `ManualEvalInterrupted` | 型 / 公開候補 | 静的同名なし | `Exception` |
| 79 | `_default_output_path` | 関数 / private候補 | 静的同名なし | `Path`, `datetime`, `timestamp` |
| 84 | `_fixture_paths` | 関数 / private候補 | 静的同名なし | `FIXTURES_DIR`, `Iterable`, `Path`, `list`, `name`, `names`, `path`, `paths`, `str`, `tuple` |
| 94 | `_fixture_id_from_path` | 関数 / private候補 | 静的同名なし | `Path`, `path`, `str` |
| 98 | `_clean_input` | 関数 / private候補 | 静的同名なし | `character`, `cleaned`, `list`, `ord`, `str`, `text` |
| 111 | `_read_input` | 関数 / private候補 | 静的同名なし | `EOFError`, `KeyboardInterrupt`, `ManualEvalInterrupted`, `UnicodeDecodeError`, `_clean_input`, `exc`, `input`, `print`, `prompt`, `str` |
| 122 | `_prompt_line` | 関数 / private候補 | 静的同名なし | `_read_input`, `answer`, `default`, `prompt`, `str`, `suffix` |
| 128 | `_prompt_choice` | 関数 / private候補 | 静的同名なし | `Sequence`, `_prompt_line`, `answer`, `choice`, `choices`, `default`, `normalized`, `print`, `prompt`, `str` |
| 137 | `_prompt_multiline` | 関数 / private候補 | 静的同名なし | `_read_input`, `line`, `lines`, `list`, `print`, `prompt`, `str` |
| 148 | `_markdown_list` | 関数 / private候補 | 静的同名なし | `line`, `str`, `text` |
| 154 | `_format_position` | 関数 / private候補 | `event_format.py` | `Position`, `display_x`, `display_y`, `isinstance`, `len`, `list`, `object`, `str`, `to_display_position`, `tuple`, `value` |
| 161 | `_format_bool` | 関数 / private候補 | 静的同名なし | `bool`, `isinstance`, `object`, `str`, `value` |
| 167 | `_summary_token` | 関数 / private候補 | 静的同名なし | `_format_bool`, `name`, `object`, `str`, `value` |
| 173 | `_interaction_subject_tokens` | 関数 / private候補 | 静的同名なし | `Mapping`, `list`, `object`, `payload`, `str` |
| 180 | `_interaction_event_summary` | 関数 / private候補 | 静的同名なし | `Mapping`, `_format_bool`, `_interaction_subject_tokens`, `_summary_token`, `activated`, `consumed`, `fuel_after`, `fuel_before`, `list`, `object`, `object_type`, `outcome`, `payload`, `prefix`, `restore`, `str`, `tokens` |
| 229 | `_map_legend_items` | 関数 / private候補 | 静的同名なし | `MAP_LEGEND`, `description`, `list`, `str`, `symbol` |
| 233 | `_wrap_columns` | 関数 / private候補 | 静的同名なし | `Iterable`, `column_width`, `columns`, `int`, `item`, `items`, `len`, `list`, `row`, `rows`, `str` |
| 246 | `_map_legend_text` | 関数 / private候補 | 静的同名なし | `MAP_LEGEND_COLUMNS`, `MAP_LEGEND_COLUMN_WIDTH`, `_map_legend_items`, `_wrap_columns`, `str` |
| 254 | `_verdict_guide_text` | 関数 / private候補 | 静的同名なし | `VERDICT_GUIDE`, `str` |
| 258 | `_case_goal_text` | 関数 / private候補 | 静的同名なし | `fixture_id`, `str` |
| 280 | `_event_summary_lines` | 関数 / private候補 | `srs/test_run_manual_eval.py` | `SrsFixtureRunResult`, `event`, `event_format`, `lines`, `list`, `result`, `str`, `summary_line` |
| 288 | `_event_summary_text` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `_event_summary_lines`, `line`, `lines`, `result`, `str` |
| 295 | `_render_known_map_spaced_for_manual_eval` | 関数 / private候補 | `srs/test_run_manual_eval.py` | `Position`, `SrsGameState`, `cell_text`, `hidden_player_state`, `len`, `list`, `player`, `player_cell_index`, `player_row`, `player_row_index`, `render`, `render_display_map`, `render_row_for_internal_y`, `replace`, `row_chars`, `state`, `str`, `under_player`, `underlay_rows` |
| 329 | `_player_cell_text` | 関数 / private候補 | `srs/test_run_manual_eval.py` | `SrsGameState`, `cell`, `details`, `direction`, `display_x`, `display_y`, `object_state`, `player`, `sorted`, `state`, `str`, `to_display_position`, `warp` |
| 352 | `_compact_hud_text` | 関数 / private候補 | `srs/test_run_manual_eval.py` | `CompactHudContext`, `SrsFixtureRunResult`, `event`, `event_format`, `last_event_summary`, `render_compact_hud`, `result`, `str`, `summary_lines` |
| 367 | `_print_case` | 関数 / private候補 | `srs/test_run_manual_eval.py` | `SrsFixtureRunResult`, `_case_goal_text`, `_compact_hud_text`, `_event_summary_text`, `_map_legend_text`, `_player_cell_text`, `_render_known_map_spaced_for_manual_eval`, `_verdict_guide_text`, `print`, `result` |
| 387 | `_print_verdict_context` | 関数 / private候補 | 静的同名なし | `SrsFixtureRunResult`, `_case_goal_text`, `_verdict_guide_text`, `print`, `result` |
| 393 | `_write_header` | 関数 / private候補 | 静的同名なし | `Path`, `_map_legend_text`, `_verdict_guide_text`, `datetime`, `fixture_path`, `fixture_paths`, `lines`, `path`, `tuple` |
| 423 | `_recorded_fixture_ids` | 関数 / private候補 | 静的同名なし | `Path`, `_fixture_id_from_path`, `expected_ids`, `fixture_path`, `fixture_paths`, `path`, `re`, `recorded_ids`, `set`, `str`, `text`, `tuple` |
| 432 | `_prepare_output_file` | 関数 / private候補 | 静的同名なし | `Path`, `_recorded_fixture_ids`, `_write_header`, `bool`, `fixture_paths`, `path`, `restart`, `set`, `str`, `tuple` |
| 439 | `_append_case_result` | 関数 / private候補 | 静的同名なし | `Mapping`, `Path`, `SrsFixtureRunResult`, `_case_goal_text`, `_event_summary_text`, `_markdown_list`, `_player_cell_text`, `_render_known_map_spaced_for_manual_eval`, `answers`, `file`, `path`, `render`, `result`, `section`, `status`, `str` |
| 493 | `run_manual_eval` | 関数 / 公開候補 | 静的同名なし | `ManualEvalInterrupted`, `Path`, `QUESTIONS`, `VALID_STATUSES`, `_append_case_result`, `_fixture_id_from_path`, `_prepare_output_file`, `_print_case`, `_print_verdict_context`, `_prompt_choice`, `_prompt_multiline`, `answers`, `bool`, `enumerate`, `fixture_id`, `fixture_path`, `fixture_paths`, `index`, `key`, `label`, `len`, `output_path`, `print`, `proceed`, `recorded_ids`, `restart`, `result`, `run_fixture`, `sorted`, `status`, `tuple` |
| 531 | `main` | 関数 / 公開候補 | `archive/evaluation/manual_sessions/create_manual_sessions_csv.py`, `archive/evaluation/manual_sessions/evaluate_manual_sessions.py`, `archive/evaluation/manual_sessions/run_manual_sessions.py`, `archive/evaluation/manual_sessions/test_run_manual_sessions.py`, `archive/evaluation/phase1_lrs/evaluate_policies.py`, `archive/evaluation/phase1_lrs/fuel_metrics.py`, `archive/evaluation/phase1_lrs/metrics.py`, `archive/evaluation/phase1_lrs/play.py`, `archive/evaluation/phase1_lrs/test_play.py`, `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `archive/evaluation/phase1_lrs/validate_phase1b_results.py`, `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_decisions.py`, `archive/evaluation/srs/validate_phase2_initial_model.py`, `archive/evaluation/srs/validate_phase2_results.py`, `archive/evaluation/srs/validate_phase2_srs_elements.py`, `archive/evaluation/srs/validate_phase2_srs_generation.py`, `archive/evaluation/srs/validate_phase2_srs_movement.py`, `integrated_play.py`, `replay_phase1_reference.py`, `simulate.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_display_snapshot.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_event_format.py`, `srs/test_generate.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_log.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_sector_exit_contract.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py`, `test_display.py`, `test_display_snapshot.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_fuel_metrics.py`, `test_hud.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_validate_phase1_spec.py` | `DEFAULT_FIXTURES`, `Path`, `_default_output_path`, `_fixture_paths`, `argparse`, `args`, `fixture_names`, `int`, `output_path`, `parser`, `run_manual_eval`, `tuple` |

### `srs/test_contracts.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 19 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 20 | `SRS_DIR` | 代入・定数候補 / 公開候補 | `srs/test_generate.py` | 未判定 |
| 23 | `SrsContractTests` | 型 / 公開候補 | 静的同名なし | `Direction`, `ObservationMode`, `Path`, `REPO_ROOT`, `SRS_DIR`, `SrsContractError`, `contract`, `contracts`, `filename`, `generation`, `initial`, `json`, `load_default_contracts`, `load_initial_values`, `load_srs_elements`, `load_srs_generation`, `load_srs_movement`, `object`, `path`, `payload`, `self`, `str`, `tempfile`, `unittest` |
| 24 | `SrsContractTests.setUp` | メソッド / 公開候補 | 静的同名なし | `Path`, `self`, `tempfile` |
| 29 | `SrsContractTests.write_json` | メソッド / 公開候補 | 静的同名なし | `Path`, `filename`, `json`, `object`, `path`, `payload`, `self`, `str` |
| 34 | `SrsContractTests.test_load_movement_contract_accepts_repository_file` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SRS_DIR`, `contract`, `load_srs_movement`, `self` |
| 38 | `SrsContractTests.test_load_initial_values_accepts_local_movement` | メソッド / 公開候補 | 静的同名なし | `ObservationMode`, `SRS_DIR`, `contract`, `load_initial_values`, `self` |
| 42 | `SrsContractTests.test_load_default_contracts_cross_checks_baseline` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `contracts`, `load_default_contracts`, `self` |
| 50 | `SrsContractTests.test_rejects_legacy_local_3x3_in_movement_contract` | メソッド / 公開候補 | 静的同名なし | `SRS_DIR`, `SrsContractError`, `json`, `load_srs_movement`, `payload`, `self` |
| 56 | `SrsContractTests.test_rejects_legacy_local_3x3_in_initial_values` | メソッド / 公開候補 | 静的同名なし | `SRS_DIR`, `SrsContractError`, `json`, `load_initial_values`, `payload`, `self` |
| 62 | `SrsContractTests.test_load_srs_elements_keeps_raw_payload` | メソッド / 公開候補 | 静的同名なし | `SRS_DIR`, `contract`, `load_srs_elements`, `self` |
| 67 | `SrsContractTests.test_load_srs_generation_reads_map_sizes` | メソッド / 公開候補 | 静的同名なし | `SRS_DIR`, `contract`, `load_srs_generation`, `self` |
| 72 | `SrsContractTests.test_generation_v1_and_mismatched_baseline_are_rejected` | メソッド / 公開候補 | 静的同名なし | `SRS_DIR`, `SrsContractError`, `generation`, `initial`, `json`, `load_initial_values`, `load_srs_generation`, `self` |
| 82 | `SrsContractTests.test_missing_contract_file_raises_contract_error` | メソッド / 公開候補 | 静的同名なし | `SrsContractError`, `load_srs_generation`, `self` |
| 86 | `SrsContractTests.test_invalid_json_raises_contract_error` | メソッド / 公開候補 | 静的同名なし | `SrsContractError`, `load_srs_elements`, `path`, `self` |

### `srs/test_display_snapshot.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 14 | `SrsDisplaySnapshotTests` | 型 / 公開候補 | 静的同名なし | `expected_srs_display_snapshot`, `expected_srs_symbol_contract_snapshot`, `make_srs_display_snapshot_state`, `make_srs_symbol_contract_snapshot_state`, `render_display_map`, `rendered`, `self`, `unittest` |
| 15 | `SrsDisplaySnapshotTests.test_srs_display_snapshot_matches_1076_baseline` | メソッド / 公開候補 | 静的同名なし | `expected_srs_display_snapshot`, `make_srs_display_snapshot_state`, `render_display_map`, `rendered`, `self` |
| 20 | `SrsDisplaySnapshotTests.test_srs_symbol_contract_snapshot` | メソッド / 公開候補 | 静的同名なし | `expected_srs_symbol_contract_snapshot`, `make_srs_symbol_contract_snapshot_state`, `render_display_map`, `rendered`, `self` |

### `srs/test_encounter.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 38 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 41 | `SrsEncounterTests` | 型 / 公開候補 | 静的同名なし | `BASE_ENCOUNTER_CHANCE_PER_SRS_TURN`, `Direction`, `ENCOUNTERS_PER_LRS_STEP`, `ENEMY_SALVAGE_DROP_CHANCES`, `EXPECTED_SRS_TURNS`, `EncounterRollDisposition`, `FIXTURES_DIR`, `Position`, `REPO_ROOT`, `SectorDescriptor`, `SectorType`, `SrsCombatState`, `SrsEnemyTier`, `SrsTerrainType`, `actual_encounter_chance`, `classmethod`, `cls`, `danger4`, `descriptor`, `disposition`, `encounter_composition_options`, `encounter_group_budget_range`, `encounter_roll_disposition`, `enemies`, `enemy`, `enemy_group_cost`, `enemy_salvage_drop_chance`, `event`, `frozenset`, `load_default_contracts`, `make_state`, `nebula_state`, `next_state`, `option`, `ordered_tiers`, `payload`, `previous_state`, `replace`, `replace_cell_terrain`, `resolve_enemy_salvage_drop`, `resolved`, `result`, `run_fixture`, `self`, `spawn_candidate_points`, `spawn_enemies_for_encounter`, `spawned_enemy`, `state`, `terrain_encounter_modifier`, `tier`, `tuple`, `unittest` |
| 43 | `SrsEncounterTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 46 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | メソッド / 公開候補 | 静的同名なし | `SrsEnemyTier`, `encounter_group_budget_range`, `enemy_group_cost`, `self` |
| 57 | `SrsEncounterTests.test_issue_1202_fixed_encounter_values_and_nebula_modifier_are_used` | メソッド / 公開候補 | 静的同名なし | `BASE_ENCOUNTER_CHANCE_PER_SRS_TURN`, `ENCOUNTERS_PER_LRS_STEP`, `EXPECTED_SRS_TURNS`, `Position`, `SrsTerrainType`, `actual_encounter_chance`, `make_state`, `nebula_state`, `replace`, `replace_cell_terrain`, `self`, `terrain_encounter_modifier` |
| 67 | `SrsEncounterTests.test_composition_table_uses_issue_1201_fixed_values` | メソッド / 公開候補 | 静的同名なし | `SrsEnemyTier`, `danger4`, `encounter_composition_options`, `option`, `self`, `tuple` |
| 81 | `SrsEncounterTests.test_enemy_salvage_drop_chance_is_tier_monotonic` | メソッド / 公開候補 | 静的同名なし | `ENEMY_SALVAGE_DROP_CHANCES`, `SrsEnemyTier`, `enemy_salvage_drop_chance`, `ordered_tiers`, `self`, `tier` |
| 97 | `SrsEncounterTests.test_enemy_salvage_drop_roll_success` | メソッド / 公開候補 | 静的同名なし | `SrsEnemyTier`, `payload`, `resolve_enemy_salvage_drop`, `resolved`, `self` |
| 106 | `SrsEncounterTests.test_enemy_salvage_drop_roll_failure` | メソッド / 公開候補 | 静的同名なし | `SrsEnemyTier`, `payload`, `resolve_enemy_salvage_drop`, `resolved`, `self` |
| 114 | `SrsEncounterTests.test_enemy_salvage_drop_roll_boundary_equal_chance_is_failure` | メソッド / 公開候補 | 静的同名なし | `SrsEnemyTier`, `enemy_salvage_drop_chance`, `payload`, `resolve_enemy_salvage_drop`, `resolved`, `self` |
| 123 | `SrsEncounterTests.test_spawn_candidates_use_all_passable_warp_points_outside_player_neighbor_ring` | メソッド / 公開候補 | 静的同名なし | `Position`, `make_state`, `replace`, `self`, `spawn_candidate_points`, `state` |
| 164 | `SrsEncounterTests.test_spawn_candidates_exclude_player_cell_and_blocked_warp_points` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `descriptor`, `frozenset`, `make_state`, `replace`, `self`, `spawn_candidate_points`, `state` |
| 203 | `SrsEncounterTests.test_spawn_keeps_sorted_enemy_tiers_when_candidates_are_sufficient` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsEnemyTier`, `descriptor`, `enemies`, `enemy`, `frozenset`, `make_state`, `replace`, `self`, `spawn_enemies_for_encounter`, `state` |
| 240 | `SrsEncounterTests.test_fixture_accepts_fixed_encounter_composition_input` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `result`, `run_fixture`, `self`, `tuple` |
| 253 | `SrsEncounterTests.test_encounter_roll_is_suppressed_while_enemy_presence_is_active` | メソッド / 公開候補 | 静的同名なし | `EncounterRollDisposition`, `Position`, `SrsCombatState`, `SrsEnemyTier`, `disposition`, `encounter_roll_disposition`, `enemy`, `make_state`, `next_state`, `previous_state`, `replace`, `self`, `spawn_enemies_for_encounter` |
| 269 | `SrsEncounterTests.test_movement_turn_without_enemies_requires_encounter_roll` | メソッド / 公開候補 | 静的同名なし | `EncounterRollDisposition`, `Position`, `disposition`, `encounter_roll_disposition`, `make_state`, `next_state`, `previous_state`, `replace`, `self` |
| 277 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `result`, `run_fixture`, `self`, `spawned_enemy` |
| 303 | `SrsEncounterTests.test_wait_fixture_suppresses_encounter_when_base_docked` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `event`, `result`, `run_fixture`, `self` |

### `srs/test_encounter_balance.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 23 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 26 | `chebyshev_distance` | 関数 / 公開候補 | 静的同名なし | `Position`, `a`, `abs`, `b`, `int`, `max` |
| 30 | `candidate_summary` | 関数 / 公開候補 | 静的同名なし | `Position`, `candidates`, `chebyshev_distance`, `corners`, `dict`, `int`, `len`, `max`, `min`, `position`, `spawn_candidate_points`, `state`, `str`, `sum` |
| 53 | `SrsEncounterBalanceTests` | 型 / 公開候補 | 静的同名なし | `Direction`, `FIXTURES_DIR`, `Position`, `REPO_ROOT`, `SectorDescriptor`, `SectorType`, `SrsEnemyTier`, `candidate_summary`, `candidates`, `chebyshev_distance`, `classmethod`, `cls`, `descriptor`, `enemies`, `enemy`, `enemy_id`, `frozenset`, `len`, `load_default_contracts`, `make_state`, `min`, `player_position`, `position`, `replace`, `result`, `run_fixture`, `self`, `spawn_candidate_points`, `spawn_enemies_for_encounter`, `state`, `unittest` |
| 55 | `SrsEncounterBalanceTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 58 | `SrsEncounterBalanceTests.test_all_floor_center_player_candidate_distribution_after_warp_flag_expansion` | メソッド / 公開候補 | 静的同名なし | `Position`, `candidate_summary`, `make_state`, `replace`, `self`, `state` |
| 75 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | メソッド / 公開候補 | 静的同名なし | `Position`, `candidates`, `chebyshev_distance`, `len`, `make_state`, `min`, `position`, `replace`, `self`, `spawn_candidate_points`, `state` |
| 92 | `SrsEncounterBalanceTests.test_rift_blocked_edges_remove_blocked_edge_candidates` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `candidate_summary`, `descriptor`, `frozenset`, `make_state`, `replace`, `self`, `state` |
| 124 | `SrsEncounterBalanceTests.test_fixed_composition_spawn_positions_keep_initial_distance_pressure` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsEnemyTier`, `chebyshev_distance`, `enemies`, `enemy`, `make_state`, `replace`, `self`, `spawn_enemies_for_encounter`, `state` |
| 150 | `SrsEncounterBalanceTests.test_combat_encounter_spawn_cap_fixture_documents_current_spawn_positions` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `chebyshev_distance`, `enemies`, `enemy`, `enemy_id`, `len`, `player_position`, `result`, `run_fixture`, `self` |

### `srs/test_engine_combat.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 34 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 37 | `SrsEngineCombatTests` | 型 / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Direction`, `Position`, `REPO_ROOT`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `SrsObjectType`, `SrsSalvageChoice`, `SrsTerrainType`, `SrsWeaponType`, `WARP_EXIT_REJECTED`, `a`, `action`, `apply_srs_command`, `bresenham_line`, `classmethod`, `cls`, `combat`, `combat_state`, `create_enemy_combat_state`, `enemies`, `enemy`, `enemy_action`, `enemy_actions`, `enemy_attackable_positions`, `enemy_t1`, `enemy_t2`, `enemy_t4`, `first`, `follower`, `has_clear_line_of_sight`, `has_follower`, `is_attackable_position`, `line`, `list`, `load_default_contracts`, `make_state`, `payload`, `place_object`, `position`, `positions`, `replace`, `replace_cell_terrain`, `result`, `run_srs_commands`, `self`, `state`, `target`, `tuple`, `unittest` |
| 39 | `SrsEngineCombatTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 42 | `SrsEngineCombatTests.test_combat_step_moves_to_attack_phase_when_target_available` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 67 | `SrsEngineCombatTests.test_bresenham_line_returns_expected_cells` | メソッド / 公開候補 | 静的同名なし | `Position`, `bresenham_line`, `line`, `self` |
| 80 | `SrsEngineCombatTests.test_line_of_sight_is_blocked_by_impassable_intermediate_cell` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsTerrainType`, `has_clear_line_of_sight`, `make_state`, `replace_cell_terrain`, `self`, `state` |
| 91 | `SrsEngineCombatTests.test_line_of_sight_ignores_attacker_and_target_cells_for_blocking` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsTerrainType`, `has_clear_line_of_sight`, `make_state`, `replace_cell_terrain`, `self`, `state` |
| 104 | `SrsEngineCombatTests.test_attackable_position_uses_fixed_weapon_range` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsWeaponType`, `is_attackable_position`, `make_state`, `self`, `state` |
| 124 | `SrsEngineCombatTests.test_enemy_attackable_positions_enumerates_clear_los_cells` | メソッド / 公開候補 | 静的同名なし | `Position`, `enemy_attackable_positions`, `make_state`, `positions`, `replace`, `self`, `state` |
| 135 | `SrsEngineCombatTests.test_combat_step_skips_attack_phase_without_target` | メソッド / 公開候補 | 静的同名なし | `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 157 | `SrsEngineCombatTests.test_combat_step_skips_attack_phase_when_line_of_sight_is_blocked` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `SrsTerrainType`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `replace_cell_terrain`, `result`, `self`, `state` |
| 182 | `SrsEngineCombatTests.test_combat_step_skips_attack_phase_when_target_is_out_of_range` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 207 | `SrsEngineCombatTests.test_player_attack_with_torpedo_consumes_ammo_and_removes_destroyed_enemy` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 251 | `SrsEngineCombatTests.test_destroyed_enemy_drop_spawns_salvage_object_without_immediate_reward` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 303 | `SrsEngineCombatTests.test_destroyed_enemy_drop_ignores_salvage_choice_until_interact` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `SrsSalvageChoice`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 342 | `SrsEngineCombatTests.test_destroyed_enemy_without_drop_does_not_change_salvage` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 374 | `SrsEngineCombatTests.test_counterattack_destroyed_enemy_drop_spawns_salvage_object` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 419 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `a`, `apply_srs_command`, `combat`, `create_enemy_combat_state`, `enemies`, `first`, `follower`, `has_follower`, `list`, `make_state`, `payload`, `replace`, `result`, `self`, `state` |
| 462 | `SrsEngineCombatTests.test_counterattack_preserves_other_selected_target` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `a`, `apply_srs_command`, `create_enemy_combat_state`, `first`, `list`, `make_state`, `replace`, `result`, `self`, `state`, `target` |
| 481 | `SrsEngineCombatTests.test_destroyed_enemy_drop_skips_on_object_id_collision` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `SrsObjectType`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 534 | `SrsEngineCombatTests.test_player_attack_with_phaser_consumes_energy_and_applies_fixed_damage` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 564 | `SrsEngineCombatTests.test_player_attack_can_skip_without_consuming_resources` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `combat_state`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 591 | `SrsEngineCombatTests.test_enemy_action_advances_combat_turn_and_recovers_energy` | メソッド / 公開候補 | 静的同名なし | `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `combat_state`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 615 | `SrsEngineCombatTests.test_combat_state_normalizes_enemy_order_by_tier` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatState`, `SrsEnemyTier`, `combat_state`, `create_enemy_combat_state`, `enemy_t1`, `enemy_t2`, `enemy_t4`, `self`, `tuple` |
| 642 | `SrsEngineCombatTests.test_multiple_enemy_actions_follow_tier_ascending_order` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `action`, `apply_srs_command`, `create_enemy_combat_state`, `enemy_actions`, `enemy_t1`, `enemy_t2`, `enemy_t4`, `make_state`, `replace`, `result`, `self`, `state` |
| 694 | `SrsEngineCombatTests.test_three_enemy_pressure_can_exhaust_counterattacks_on_second_turn` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `action`, `create_enemy_combat_state`, `make_state`, `replace`, `result`, `run_srs_commands`, `self`, `state` |
| 763 | `SrsEngineCombatTests.test_enemy_action_moves_to_lowest_total_movement_cost_attack_cell` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `SrsTerrainType`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `enemy_action`, `make_state`, `position`, `replace`, `replace_cell_terrain`, `result`, `self`, `state` |
| 791 | `SrsEngineCombatTests.test_enemy_action_uses_deterministic_cell_order_for_equal_cost_targets` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `SrsTerrainType`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `enemy_action`, `make_state`, `position`, `replace`, `replace_cell_terrain`, `result`, `self`, `state` |
| 823 | `SrsEngineCombatTests.test_enemy_attack_defend_halves_damage_and_rounds_up` | メソッド / 公開候補 | 静的同名なし | `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `enemy_action`, `make_state`, `replace`, `result`, `self`, `state` |
| 849 | `SrsEngineCombatTests.test_enemy_attack_counterattack_uses_phaser_and_full_enemy_damage` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `enemy_action`, `make_state`, `replace`, `result`, `self`, `state` |
| 879 | `SrsEngineCombatTests.test_enemy_attack_counterattack_falls_back_to_defend_when_energy_is_insufficient` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `combat_state`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |
| 907 | `SrsEngineCombatTests.test_warp_exit_rejected_while_enemy_presence_true` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `WARP_EXIT_REJECTED`, `apply_srs_command`, `create_enemy_combat_state`, `enemy`, `make_state`, `replace`, `result`, `self`, `state` |

### `srs/test_engine_interaction.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 27 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 29 | `SrsEngineInteractionTests` | 型 / 公開候補 | 静的同名なし | `INTERACT_ACCEPTED`, `INTERACT_REJECTED`, `OBJECT_CONSUMED`, `Position`, `REPO_ROOT`, `STATION_ACTIVATED`, `SrsBaseUpgrade`, `SrsCommand`, `SrsObjectState`, `SrsObjectType`, `SrsSalvageChoice`, `apply_srs_command`, `classmethod`, `cls`, `consumed_state`, `event`, `frozenset`, `load_default_contracts`, `make_state`, `payload`, `place_object`, `replace`, `result`, `self`, `set`, `state`, `unittest` |
| 31 | `SrsEngineInteractionTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 34 | `SrsEngineInteractionTests.test_resource_cache_refuels_and_consumes` | メソッド / 公開候補 | 静的同名なし | `INTERACT_ACCEPTED`, `OBJECT_CONSUMED`, `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `event`, `make_state`, `place_object`, `result`, `self`, `state` |
| 49 | `SrsEngineInteractionTests.test_resource_cache_uses_issue_fixed_restore_value` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 61 | `SrsEngineInteractionTests.test_resource_cache_caps_at_max_fuel` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 73 | `SrsEngineInteractionTests.test_resource_cache_full_fuel_does_not_consume` | メソッド / 公開候補 | 静的同名なし | `INTERACT_REJECTED`, `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 86 | `SrsEngineInteractionTests.test_resource_cache_revisit_remains_consumed` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `consumed_state`, `frozenset`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 109 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | メソッド / 公開候補 | 静的同名なし | `INTERACT_ACCEPTED`, `Position`, `STATION_ACTIVATED`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `event`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 136 | `SrsEngineInteractionTests.test_station_reusable` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `frozenset`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 160 | `SrsEngineInteractionTests.test_station_requires_adjacent` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 172 | `SrsEngineInteractionTests.test_station_can_buy_base_upgrade` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsBaseUpgrade`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 194 | `SrsEngineInteractionTests.test_salvage_store_only_adds_inventory` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 210 | `SrsEngineInteractionTests.test_salvage_recover_energy_adds_inventory_and_caps_no_overflow` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `SrsSalvageChoice`, `apply_srs_command`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 228 | `SrsEngineInteractionTests.test_salvage_recover_photon_torpedo_ammo_adds_inventory_and_caps_no_overflow` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `SrsSalvageChoice`, `apply_srs_command`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 246 | `SrsEngineInteractionTests.test_salvage_recover_durability_is_rejected_without_consuming_object` | メソッド / 公開候補 | 静的同名なし | `INTERACT_REJECTED`, `Position`, `SrsCommand`, `SrsObjectType`, `SrsSalvageChoice`, `apply_srs_command`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 268 | `SrsEngineInteractionTests.test_enemy_drop_salvage_interaction_uses_enemy_tier_reward_profile` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectState`, `SrsObjectType`, `SrsSalvageChoice`, `apply_srs_command`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 304 | `SrsEngineInteractionTests.test_enemy_drop_salvage_rejects_unsupported_choice` | メソッド / 公開候補 | 静的同名なし | `INTERACT_REJECTED`, `Position`, `SrsCommand`, `SrsObjectState`, `SrsObjectType`, `SrsSalvageChoice`, `apply_srs_command`, `make_state`, `place_object`, `replace`, `result`, `self`, `state` |
| 339 | `SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 351 | `SrsEngineInteractionTests.test_interact_accepted_consumes_one_turn` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 362 | `SrsEngineInteractionTests.test_interaction_log_fields` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `payload`, `place_object`, `result`, `self`, `set`, `state` |

### `srs/test_engine_movement.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 42 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 45 | `make_state` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_display.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py` | `Direction`, `EDGE_POSITIONS`, `REPO_ROOT`, `SectorDescriptor`, `SectorType`, `SrsGameState`, `_clear_objects`, `blocked_edges`, `contracts`, `create_sector`, `descriptor`, `entry_edge`, `frozenset`, `fuel`, `int`, `load_default_contracts`, `max_fuel`, `replace`, `sector_seed`, `sector_type`, `state` |
| 72 | `replace_cell_terrain` | 関数 / 公開候補 | `srs/test_encounter.py`, `srs/test_engine_combat.py`, `srs/test_evaluate_policies.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_hud.py` | `Position`, `SrsCell`, `SrsGameState`, `SrsTerrainType`, `_build_map`, `current`, `list`, `position`, `replace`, `row`, `rows`, `state`, `terrain` |
| 88 | `place_object` | 関数 / 公開候補 | `display_reference.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_evaluate_policies.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_hud.py` | `Position`, `SrsCell`, `SrsGameState`, `SrsObjectState`, `SrsObjectType`, `_build_map`, `current`, `list`, `object_id`, `object_type`, `position`, `replace`, `row`, `rows`, `state`, `str` |
| 116 | `_clear_objects` | 関数 / private候補 | 静的同名なし | `SrsCell`, `SrsGameState`, `_build_map`, `cell`, `replace`, `row`, `rows`, `state` |
| 133 | `_build_map` | 関数 / private候補 | 静的同名なし | `SrsActualMap`, `SrsCell`, `SrsGameState`, `list`, `row`, `rows`, `state`, `tuple` |
| 141 | `reveal_all_for_move_to` | 関数 / 公開候補 | 静的同名なし | `SrsGameState`, `reveal_full_observation`, `state` |
| 145 | `reveal_positions` | 関数 / 公開候補 | `display_reference.py`, `srs/test_evaluate_policies.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_hud.py` | `Iterable`, `Position`, `SrsGameState`, `discovered_cells`, `frozenset`, `known_cells`, `position`, `positions`, `replace`, `state` |
| 168 | `SrsEngineMovementTests` | 型 / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `INTERACT_REJECTED`, `MOVE_ACCEPTED`, `MOVE_REJECTED`, `OBSERVATION_UPDATED`, `Position`, `REPO_ROOT`, `STOPPED_BEFORE_IMPASSABLE`, `SectorType`, `SrsCommand`, `SrsMovementError`, `SrsObjectType`, `SrsTerrainType`, `WAIT_ACCEPTED`, `_step_position`, `apply_srs_command`, `classmethod`, `cls`, `event`, `expectations`, `expected_delta`, `frozenset`, `fuel_delta_for_movement_raw_cost`, `len`, `load_default_contracts`, `make_state`, `movement_raw_cost`, `place_object`, `replace_cell_terrain`, `result`, `reveal_all_for_move_to`, `reveal_positions`, `run_srs_commands`, `self`, `state`, `target`, `unittest` |
| 170 | `SrsEngineMovementTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 173 | `SrsEngineMovementTests.test_step_position_moves_north_by_increasing_y` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `_step_position`, `self` |
| 176 | `SrsEngineMovementTests.test_step_position_moves_south_by_decreasing_y` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `_step_position`, `self` |
| 179 | `SrsEngineMovementTests.test_move_route_consumes_one_turn` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 190 | `SrsEngineMovementTests.test_wait_consumes_one_turn_without_moving` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `WAIT_ACCEPTED`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 205 | `SrsEngineMovementTests.test_turn_only_does_not_consume_fuel` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 219 | `SrsEngineMovementTests.test_fuel_delta_for_turn_only_is_zero` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `fuel_delta_for_movement_raw_cost`, `self` |
| 229 | `SrsEngineMovementTests.test_fuel_delta_for_shared_fuel_uses_ceil_raw_cost_div_denominator` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `expectations`, `expected_delta`, `fuel_delta_for_movement_raw_cost`, `movement_raw_cost`, `self` |
| 251 | `SrsEngineMovementTests.test_fuel_delta_rejects_negative_raw_cost` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `SrsMovementError`, `fuel_delta_for_movement_raw_cost`, `self` |
| 259 | `SrsEngineMovementTests.test_move_route_executes_longest_prefix_within_budget` | メソッド / 公開候補 | 静的同名なし | `Direction`, `MOVE_ACCEPTED`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 276 | `SrsEngineMovementTests.test_debris_cost_shortens_movement` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsTerrainType`, `apply_srs_command`, `make_state`, `replace_cell_terrain`, `result`, `self`, `state` |
| 291 | `SrsEngineMovementTests.test_asteroid_field_cost_shortens_movement` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsTerrainType`, `apply_srs_command`, `make_state`, `replace_cell_terrain`, `result`, `self`, `state` |
| 306 | `SrsEngineMovementTests.test_stop_before_first_blocked_cell` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `STOPPED_BEFORE_IMPASSABLE`, `SectorType`, `SrsCommand`, `SrsTerrainType`, `apply_srs_command`, `frozenset`, `make_state`, `replace_cell_terrain`, `result`, `self`, `state` |
| 329 | `SrsEngineMovementTests.test_turn_only_payload_contains_fuel_before_and_after` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 345 | `SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 362 | `SrsEngineMovementTests.test_shared_fuel_clamps_state_fuel_to_zero` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 374 | `SrsEngineMovementTests.test_shared_fuel_payload_keeps_rule_delta_even_when_clamped` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 388 | `SrsEngineMovementTests.test_stop_before_after_partial_movement` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `STOPPED_BEFORE_IMPASSABLE`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 405 | `SrsEngineMovementTests.test_shared_fuel_first_blocked_cell_costs_zero_fuel` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `Position`, `SectorType`, `SrsCommand`, `SrsTerrainType`, `apply_srs_command`, `frozenset`, `make_state`, `replace_cell_terrain`, `result`, `self`, `state` |
| 431 | `SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `Position`, `STOPPED_BEFORE_IMPASSABLE`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 447 | `SrsEngineMovementTests.test_budget_stop_is_move_accepted_not_blocked` | メソッド / 公開候補 | 静的同名なし | `Direction`, `MOVE_ACCEPTED`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 463 | `SrsEngineMovementTests.test_shared_fuel_budget_stop_counts_executed_prefix_only` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 481 | `SrsEngineMovementTests.test_successful_steps_update_observation` | メソッド / 公開候補 | 静的同名なし | `Direction`, `MOVE_ACCEPTED`, `OBSERVATION_UPDATED`, `Position`, `SrsCommand`, `apply_srs_command`, `event`, `frozenset`, `make_state`, `result`, `self`, `state` |
| 494 | `SrsEngineMovementTests.test_partial_blocked_updates_observation_for_entered_cells_only` | メソッド / 公開候補 | 静的同名なし | `Direction`, `OBSERVATION_UPDATED`, `Position`, `STOPPED_BEFORE_IMPASSABLE`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `event`, `make_state`, `place_object`, `result`, `self`, `state` |
| 507 | `SrsEngineMovementTests.test_rejected_command_no_turn_no_observation` | メソッド / 公開候補 | 静的同名なし | `INTERACT_REJECTED`, `SrsCommand`, `apply_srs_command`, `event`, `len`, `make_state`, `result`, `self`, `state` |
| 520 | `SrsEngineMovementTests.test_shared_fuel_rejected_command_does_not_change_fuel` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 535 | `SrsEngineMovementTests.test_move_to_rejects_unknown_target` | メソッド / 公開候補 | 静的同名なし | `MOVE_REJECTED`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 550 | `SrsEngineMovementTests.test_move_to_rejects_same_position` | メソッド / 公開候補 | 静的同名なし | `MOVE_REJECTED`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 565 | `SrsEngineMovementTests.test_move_to_rejects_out_of_bounds_target` | メソッド / 公開候補 | 静的同名なし | `MOVE_REJECTED`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 580 | `SrsEngineMovementTests.test_move_to_rejects_no_path` | メソッド / 公開候補 | 静的同名なし | `MOVE_REJECTED`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `reveal_positions`, `self`, `state`, `target` |
| 596 | `SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order` | メソッド / 公開候補 | 静的同名なし | `MOVE_ACCEPTED`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `reveal_positions`, `self`, `state`, `target` |
| 617 | `SrsEngineMovementTests.test_move_to_executes_resolved_route` | メソッド / 公開候補 | 静的同名なし | `MOVE_ACCEPTED`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `reveal_all_for_move_to`, `self`, `state` |
| 631 | `SrsEngineMovementTests.test_shared_fuel_move_to_uses_resolved_route_cost` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `reveal_all_for_move_to`, `self`, `state` |
| 648 | `SrsEngineMovementTests.test_move_to_observation_updates_entered_cells` | メソッド / 公開候補 | 静的同名なし | `MOVE_ACCEPTED`, `OBSERVATION_UPDATED`, `Position`, `SrsCommand`, `apply_srs_command`, `event`, `frozenset`, `make_state`, `result`, `reveal_all_for_move_to`, `self`, `state` |
| 664 | `SrsEngineMovementTests.test_move_to_payload_contains_target_and_resolved_route` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `reveal_all_for_move_to`, `self`, `state` |
| 677 | `SrsEngineMovementTests.test_move_to_budget_stop_uses_resolved_route_prefix` | メソッド / 公開候補 | 静的同名なし | `MOVE_ACCEPTED`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `reveal_all_for_move_to`, `self`, `state` |
| 692 | `SrsEngineMovementTests.test_move_to_replaces_1107_unimplemented_reject` | メソッド / 公開候補 | 静的同名なし | `MOVE_ACCEPTED`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `reveal_all_for_move_to`, `self`, `state` |
| 704 | `SrsEngineMovementTests.test_impassable_star_blocks_movement` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `STOPPED_BEFORE_IMPASSABLE`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `make_state`, `place_object`, `result`, `self`, `state` |
| 716 | `SrsEngineMovementTests.test_run_srs_commands_accumulates_events` | メソッド / 公開候補 | 静的同名なし | `Direction`, `INTERACT_REJECTED`, `MOVE_ACCEPTED`, `OBSERVATION_UPDATED`, `SrsCommand`, `event`, `make_state`, `result`, `run_srs_commands`, `self`, `state` |
| 734 | `SrsEngineMovementTests.test_run_srs_commands_passes_shared_fuel_to_each_command` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `SrsCommand`, `make_state`, `result`, `run_srs_commands`, `self`, `state` |

### `srs/test_engine_warp.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 24 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 27 | `make_state` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_display.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py` | `Direction`, `EDGE_POSITIONS`, `Position`, `REPO_ROOT`, `SectorDescriptor`, `SectorType`, `SrsGameState`, `blocked_edges`, `contracts`, `create_sector`, `descriptor`, `entry_edge`, `frozenset`, `int`, `load_default_contracts`, `player_position`, `replace`, `sector_seed`, `sector_type`, `state` |
| 51 | `replace_cell` | 関数 / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsActualMap`, `SrsCell`, `SrsGameState`, `SrsTerrainType`, `actual_map`, `current`, `frozenset`, `list`, `position`, `replace`, `row`, `rows`, `state`, `terrain`, `tuple`, `warp_flags` |
| 74 | `SrsEngineWarpTests` | 型 / 公開候補 | 静的同名なし | `Direction`, `EDGE_POSITIONS`, `Position`, `REPO_ROOT`, `SectorDescriptor`, `SectorType`, `SrsCommand`, `SrsTerrainType`, `ValueError`, `WARP_EXIT_ACCEPTED`, `WARP_EXIT_REJECTED`, `accepted`, `apply_srs_command`, `blocked_center`, `classmethod`, `cls`, `create_sector`, `descriptor`, `forged`, `frozenset`, `load_default_contracts`, `make_state`, `rejected`, `replace`, `replace_cell`, `result`, `sector_type`, `self`, `state`, `unittest` |
| 76 | `SrsEngineWarpTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 79 | `SrsEngineWarpTests.test_warp_exit_requires_exit_direction` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `ValueError`, `self` |
| 83 | `SrsEngineWarpTests.test_warp_exit_requires_current_cell_direction_flag` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `WARP_EXIT_REJECTED`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 96 | `SrsEngineWarpTests.test_warp_exit_accepts_from_flagged_edge_center` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `WARP_EXIT_ACCEPTED`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 110 | `SrsEngineWarpTests.test_warp_exit_rejects_blocked_edge` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SectorType`, `SrsCommand`, `WARP_EXIT_REJECTED`, `apply_srs_command`, `frozenset`, `make_state`, `result`, `self`, `state` |
| 128 | `SrsEngineWarpTests.test_mixed_profile_exit_and_forged_rift_flag` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SectorType`, `SrsCommand`, `WARP_EXIT_ACCEPTED`, `accepted`, `apply_srs_command`, `forged`, `frozenset`, `make_state`, `rejected`, `replace_cell`, `sector_type`, `self`, `state` |
| 147 | `SrsEngineWarpTests.test_warp_exit_rejects_wrong_direction_on_other_edge` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 158 | `SrsEngineWarpTests.test_warp_exit_consumes_turn_on_success` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 169 | `SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 180 | `SrsEngineWarpTests.test_warp_exit_does_not_change_fuel_or_position` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `replace`, `result`, `self`, `state` |
| 193 | `SrsEngineWarpTests.test_warp_exit_event_payload_fields` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `apply_srs_command`, `make_state`, `result`, `self`, `state` |
| 218 | `SrsEngineWarpTests.test_warp_exit_rejects_out_of_bounds_player_position_first` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `apply_srs_command`, `make_state`, `replace`, `result`, `self`, `state` |
| 230 | `SrsEngineWarpTests.test_warp_exit_prefers_blocked_edge_before_warp_flag_check` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EDGE_POSITIONS`, `SectorType`, `SrsCommand`, `SrsTerrainType`, `apply_srs_command`, `blocked_center`, `frozenset`, `make_state`, `replace`, `replace_cell`, `result`, `self`, `state` |
| 254 | `SrsEngineWarpTests.test_board_edge_rejected_even_if_cell_has_a_forged_flag` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsCommand`, `apply_srs_command`, `create_sector`, `descriptor`, `frozenset`, `replace_cell`, `result`, `self`, `state` |

### `srs/test_evaluate_policies.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 71 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_fixtures.py`, `srs/test_generate.py`, `srs/test_observation.py` | 未判定 |
| 74 | `replace_cell_warp_flags` | 関数 / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCell`, `SrsGameState`, `actual_map`, `current`, `frozenset`, `known_cell`, `known_position`, `list`, `position`, `replace`, `row`, `rows`, `state`, `tuple`, `warp_flags` |
| 108 | `place_object_with_metadata` | 関数 / 公開候補 | 静的同名なし | `Position`, `SrsGameState`, `SrsObjectType`, `fuel_restore`, `int`, `object_id`, `object_type`, `place_object`, `position`, `replace`, `state`, `str` |
| 128 | `EvaluationCaseTests` | 型 / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `EvaluationCase`, `EvaluationCaseError`, `InitialRevealMode`, `Position`, `REPO_ROOT`, `RevisitMode`, `SectorDescriptor`, `SectorType`, `SrsGameState`, `build_default_evaluation_cases`, `candidate`, `case`, `classmethod`, `cls`, `descriptor`, `dict`, `frozenset`, `json`, `len`, `load_default_contracts`, `metadata`, `next`, `self`, `state`, `str`, `unittest` |
| 130 | `EvaluationCaseTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 133 | `EvaluationCaseTests.test_metadata_is_stable_and_jsonable` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `EvaluationCase`, `InitialRevealMode`, `REPO_ROOT`, `RevisitMode`, `SectorType`, `case`, `dict`, `frozenset`, `json`, `metadata`, `self`, `str` |
| 170 | `EvaluationCaseTests.test_rejects_selected_exit_edge_that_is_blocked` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `EvaluationCase`, `EvaluationCaseError`, `InitialRevealMode`, `RevisitMode`, `SectorType`, `frozenset`, `self` |
| 187 | `EvaluationCaseTests.test_build_sector_descriptor` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `build_default_evaluation_cases`, `case`, `descriptor`, `frozenset`, `self` |
| 205 | `EvaluationCaseTests.test_build_initial_state` | メソッド / 公開候補 | 静的同名なし | `SrsGameState`, `build_default_evaluation_cases`, `case`, `len`, `self`, `state` |
| 216 | `EvaluationCaseTests.test_nebula_local_case_uses_3x3_observation` | メソッド / 公開候補 | 静的同名なし | `build_default_evaluation_cases`, `candidate`, `case`, `len`, `next`, `self`, `state` |
| 228 | `EvaluationCaseTests.test_revisit_case_restores_deterministic_persistent_state` | メソッド / 公開候補 | 静的同名なし | `build_default_evaluation_cases`, `candidate`, `case`, `frozenset`, `next`, `self`, `state` |
| 244 | `DefaultEvaluationCasesTests` | 型 / 公開候補 | 静的同名なし | `CostMode`, `RevisitMode`, `SectorType`, `any`, `build_default_evaluation_cases`, `case`, `case_ids`, `classmethod`, `cls`, `cost_modes`, `len`, `revisit_modes`, `sector_types`, `self`, `set`, `unittest` |
| 246 | `DefaultEvaluationCasesTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `build_default_evaluation_cases`, `classmethod`, `cls` |
| 249 | `DefaultEvaluationCasesTests.test_default_cases_are_not_empty` | メソッド / 公開候補 | 静的同名なし | `self` |
| 252 | `DefaultEvaluationCasesTests.test_default_cases_include_turn_only_and_shared_fuel` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `case`, `cost_modes`, `self` |
| 258 | `DefaultEvaluationCasesTests.test_default_cases_cover_required_sector_categories` | メソッド / 公開候補 | 静的同名なし | `SectorType`, `case`, `sector_types`, `self` |
| 265 | `DefaultEvaluationCasesTests.test_default_cases_cover_first_visit_revisit_blocked_edge_and_multiple_exits` | メソッド / 公開候補 | 静的同名なし | `RevisitMode`, `any`, `case`, `len`, `revisit_modes`, `self` |
| 273 | `DefaultEvaluationCasesTests.test_default_case_ids_are_unique_and_stable` | メソッド / 公開候補 | 静的同名なし | `case`, `case_ids`, `len`, `self`, `set` |
| 280 | `KnownStateRoutingHelperTests` | 型 / 公開候補 | 静的同名なし | `AssertionError`, `Direction`, `Position`, `SrsObjectType`, `SrsTerrainType`, `choose_known_target_step`, `first`, `first_known_route_step`, `is_known_passable_cell`, `iter_known_cardinal_neighbors`, `make_state`, `patch`, `place_object`, `replace_cell_terrain`, `reveal_positions`, `route_on_known_cells`, `second`, `self`, `state`, `unittest` |
| 281 | `KnownStateRoutingHelperTests.test_known_passable_cell_uses_known_cells_only` | メソッド / 公開候補 | 静的同名なし | `Position`, `is_known_passable_cell`, `make_state`, `reveal_positions`, `self`, `state` |
| 299 | `KnownStateRoutingHelperTests.test_known_passable_cell_rejects_impassable_terrain_and_celestial_objects` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `SrsTerrainType`, `is_known_passable_cell`, `make_state`, `place_object`, `replace_cell_terrain`, `reveal_positions`, `self`, `state` |
| 344 | `KnownStateRoutingHelperTests.test_salvage_is_treated_as_known_passable` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `is_known_passable_cell`, `make_state`, `place_object`, `reveal_positions`, `self`, `state` |
| 356 | `KnownStateRoutingHelperTests.test_route_on_known_cells_does_not_cross_undiscovered_cells` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `make_state`, `reveal_positions`, `route_on_known_cells`, `self`, `state` |
| 380 | `KnownStateRoutingHelperTests.test_first_known_route_step_uses_known_state_without_actual_map` | メソッド / 公開候補 | 静的同名なし | `AssertionError`, `Direction`, `Position`, `first_known_route_step`, `make_state`, `patch`, `reveal_positions`, `self`, `state` |
| 400 | `KnownStateRoutingHelperTests.test_choose_known_target_step_applies_deterministic_tie_breaking` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `choose_known_target_step`, `make_state`, `reveal_positions`, `self`, `state` |
| 425 | `KnownStateRoutingHelperTests.test_iter_known_cardinal_neighbors_is_stable` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `iter_known_cardinal_neighbors`, `self` |
| 436 | `KnownStateRoutingHelperTests.test_route_on_known_cells_is_deterministic_for_same_input` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `first`, `make_state`, `reveal_positions`, `route_on_known_cells`, `second`, `self`, `state` |
| 459 | `ExitGreedyPolicyTests` | 型 / 公開候補 | 静的同名なし | `AssertionError`, `Direction`, `EXIT_GREEDY_POLICY_NAME`, `Position`, `SrsCommand`, `SrsObjectType`, `SrsTerrainType`, `choose_exit_greedy_command`, `command`, `first`, `frozenset`, `make_state`, `patch`, `place_object`, `replace_cell_terrain`, `replace_cell_warp_flags`, `reveal_positions`, `second`, `self`, `state`, `unittest` |
| 460 | `ExitGreedyPolicyTests.test_policy_name_is_stable` | メソッド / 公開候補 | 静的同名なし | `EXIT_GREEDY_POLICY_NAME`, `self` |
| 463 | `ExitGreedyPolicyTests.test_returns_warp_exit_when_current_cell_has_selected_exit` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_exit_greedy_command`, `command`, `make_state`, `reveal_positions`, `self`, `state` |
| 473 | `ExitGreedyPolicyTests.test_returns_single_step_move_route_toward_nearest_known_warp_cell` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_exit_greedy_command`, `command`, `frozenset`, `make_state`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state` |
| 488 | `ExitGreedyPolicyTests.test_returns_no_action_when_selected_exit_warp_cell_is_undiscovered` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `choose_exit_greedy_command`, `make_state`, `reveal_positions`, `self`, `state` |
| 495 | `ExitGreedyPolicyTests.test_returns_no_action_when_known_warp_cell_is_unreachable` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsTerrainType`, `choose_exit_greedy_command`, `frozenset`, `make_state`, `replace_cell_terrain`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state` |
| 508 | `ExitGreedyPolicyTests.test_does_not_detour_to_objects_before_exit` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_exit_greedy_command`, `command`, `frozenset`, `make_state`, `place_object`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state` |
| 522 | `ExitGreedyPolicyTests.test_never_returns_move_to` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `choose_exit_greedy_command`, `command`, `frozenset`, `make_state`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state` |
| 534 | `ExitGreedyPolicyTests.test_is_deterministic_for_same_input` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_exit_greedy_command`, `first`, `frozenset`, `make_state`, `replace_cell_warp_flags`, `reveal_positions`, `second`, `self`, `state` |
| 548 | `ExitGreedyPolicyTests.test_uses_known_state_without_actual_map` | メソッド / 公開候補 | 静的同名なし | `AssertionError`, `Direction`, `Position`, `SrsCommand`, `choose_exit_greedy_command`, `frozenset`, `make_state`, `patch`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state` |
| 565 | `ObjectGreedyPolicyTests` | 型 / 公開候補 | 静的同名なし | `AssertionError`, `Direction`, `OBJECT_GREEDY_POLICY_NAME`, `Position`, `REPO_ROOT`, `SrsCommand`, `SrsObjectType`, `build_object_greedy_candidates`, `candidates`, `choose_object_greedy_command`, `classmethod`, `cls`, `command`, `first`, `frozenset`, `load_default_contracts`, `make_state`, `patch`, `place_object`, `place_object_with_metadata`, `replace`, `replace_cell_warp_flags`, `reveal_positions`, `second`, `self`, `state`, `unittest` |
| 567 | `ObjectGreedyPolicyTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 570 | `ObjectGreedyPolicyTests.test_policy_name_is_stable` | メソッド / 公開候補 | 静的同名なし | `OBJECT_GREEDY_POLICY_NAME`, `self` |
| 573 | `ObjectGreedyPolicyTests.test_prioritizes_known_unconsumed_resource_cache` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `make_state`, `place_object`, `place_object_with_metadata`, `reveal_positions`, `self`, `state` |
| 595 | `ObjectGreedyPolicyTests.test_resource_cache_is_excluded_at_full_fuel` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `frozenset`, `make_state`, `place_object_with_metadata`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state` |
| 617 | `ObjectGreedyPolicyTests.test_known_unactivated_station_is_a_candidate` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `make_state`, `place_object`, `reveal_positions`, `self`, `state` |
| 632 | `ObjectGreedyPolicyTests.test_station_is_excluded_at_full_fuel` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `frozenset`, `make_state`, `place_object`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state` |
| 648 | `ObjectGreedyPolicyTests.test_station_is_candidate_for_upgrade_even_when_fuel_is_full` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `make_state`, `place_object`, `replace`, `reveal_positions`, `self`, `state` |
| 661 | `ObjectGreedyPolicyTests.test_known_unconsumed_salvage_is_a_candidate` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `make_state`, `place_object`, `reveal_positions`, `self`, `state` |
| 676 | `ObjectGreedyPolicyTests.test_returns_interact_when_in_interaction_range` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `make_state`, `place_object`, `reveal_positions`, `self`, `state` |
| 691 | `ObjectGreedyPolicyTests.test_returns_single_step_move_route_when_out_of_range` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `make_state`, `place_object_with_metadata`, `reveal_positions`, `self`, `state` |
| 713 | `ObjectGreedyPolicyTests.test_falls_back_to_exit_greedy_when_no_object_candidates_exist` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_object_greedy_command`, `command`, `frozenset`, `make_state`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state` |
| 728 | `ObjectGreedyPolicyTests.test_rejected_object_is_not_retried` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `make_state`, `place_object`, `place_object_with_metadata`, `reveal_positions`, `self`, `state` |
| 751 | `ObjectGreedyPolicyTests.test_build_candidates_uses_known_cells_only` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `build_object_greedy_candidates`, `candidates`, `make_state`, `place_object_with_metadata`, `reveal_positions`, `self`, `state` |
| 768 | `ObjectGreedyPolicyTests.test_never_returns_move_to` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsObjectType`, `choose_object_greedy_command`, `command`, `make_state`, `place_object`, `reveal_positions`, `self`, `state` |
| 781 | `ObjectGreedyPolicyTests.test_is_deterministic_for_same_input` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `first`, `make_state`, `place_object`, `reveal_positions`, `second`, `self`, `state` |
| 800 | `ObjectGreedyPolicyTests.test_uses_known_state_without_actual_map` | メソッド / 公開候補 | 静的同名なし | `AssertionError`, `Direction`, `Position`, `SrsCommand`, `SrsObjectType`, `choose_object_greedy_command`, `make_state`, `patch`, `place_object_with_metadata`, `reveal_positions`, `self`, `state` |
| 824 | `ExploreThenExitPolicyTests` | 型 / 公開候補 | 静的同名なし | `AssertionError`, `Direction`, `EXPLORE_THEN_EXIT_POLICY_NAME`, `Position`, `SrsCommand`, `SrsTerrainType`, `choose_explore_then_exit_command`, `command`, `first`, `frozenset`, `make_state`, `patch`, `range`, `replace`, `replace_cell_terrain`, `replace_cell_warp_flags`, `reveal_positions`, `second`, `self`, `state`, `unittest`, `x`, `y` |
| 825 | `ExploreThenExitPolicyTests.test_policy_name_is_stable` | メソッド / 公開候補 | 静的同名なし | `EXPLORE_THEN_EXIT_POLICY_NAME`, `self` |
| 828 | `ExploreThenExitPolicyTests.test_returns_single_step_move_route_toward_selected_frontier` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `SrsTerrainType`, `choose_explore_then_exit_command`, `command`, `make_state`, `replace`, `replace_cell_terrain`, `reveal_positions`, `self`, `state` |
| 864 | `ExploreThenExitPolicyTests.test_steps_into_unknown_when_current_position_is_frontier` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_explore_then_exit_command`, `command`, `make_state`, `replace`, `reveal_positions`, `self`, `state` |
| 880 | `ExploreThenExitPolicyTests.test_selected_exit_edge_breaks_unknown_direction_ties` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_explore_then_exit_command`, `command`, `make_state`, `replace`, `reveal_positions`, `self`, `state` |
| 895 | `ExploreThenExitPolicyTests.test_falls_back_to_exit_greedy_after_max_explore_steps` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_explore_then_exit_command`, `command`, `frozenset`, `make_state`, `range`, `replace`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state`, `x`, `y` |
| 907 | `ExploreThenExitPolicyTests.test_falls_back_to_exit_greedy_when_no_frontier_exists` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_explore_then_exit_command`, `command`, `frozenset`, `make_state`, `range`, `replace`, `replace_cell_warp_flags`, `reveal_positions`, `self`, `state`, `x`, `y` |
| 919 | `ExploreThenExitPolicyTests.test_returns_no_action_when_frontier_and_exit_are_unreachable` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsTerrainType`, `choose_explore_then_exit_command`, `make_state`, `replace`, `replace_cell_terrain`, `reveal_positions`, `self`, `state` |
| 952 | `ExploreThenExitPolicyTests.test_never_returns_interact_or_move_to` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `choose_explore_then_exit_command`, `command`, `make_state`, `replace`, `reveal_positions`, `self`, `state` |
| 969 | `ExploreThenExitPolicyTests.test_uses_known_state_without_reading_unknown_cell_contents` | メソッド / 公開候補 | 静的同名なし | `AssertionError`, `Direction`, `Position`, `SrsCommand`, `choose_explore_then_exit_command`, `make_state`, `patch`, `replace`, `reveal_positions`, `self`, `state` |
| 990 | `ExploreThenExitPolicyTests.test_is_deterministic_for_same_input` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `choose_explore_then_exit_command`, `first`, `make_state`, `replace`, `reveal_positions`, `second`, `self`, `state` |
| 1009 | `PolicyRunLoopTests` | 型 / 公開候補 | 静的同名なし | `AssertionError`, `CostMode`, `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `INTERACT_REJECTED`, `InitialRevealMode`, `MOVE_REJECTED`, `PolicyRunOutcome`, `Position`, `REPO_ROOT`, `RevisitMode`, `SectorType`, `SrsCommand`, `SrsGameState`, `WARP_EXIT_ACCEPTED`, `WARP_EXIT_REJECTED`, `case`, `classmethod`, `cls`, `first`, `frozenset`, `load_default_contracts`, `make_state`, `patch`, `repeated_command`, `replace`, `result`, `reveal_positions`, `run_policy_evaluation_case`, `second`, `selected_exit_edge`, `self`, `state`, `unittest` |
| 1011 | `PolicyRunLoopTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 1014 | `PolicyRunLoopTests.make_case` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `EvaluationCase`, `InitialRevealMode`, `RevisitMode`, `SectorType`, `frozenset`, `selected_exit_edge` |
| 1030 | `PolicyRunLoopTests.make_exit_ready_state` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsGameState`, `make_state`, `reveal_positions` |
| 1033 | `PolicyRunLoopTests.test_classifies_warp_exit_accepted_as_exited` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `PolicyRunOutcome`, `SrsCommand`, `WARP_EXIT_ACCEPTED`, `case`, `patch`, `result`, `run_policy_evaluation_case`, `self` |
| 1048 | `PolicyRunLoopTests.test_policy_returning_no_action_aborts_run` | メソッド / 公開候補 | 静的同名なし | `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `PolicyRunOutcome`, `case`, `patch`, `result`, `run_policy_evaluation_case`, `self` |
| 1066 | `PolicyRunLoopTests.test_max_srs_turn_aborts_before_querying_policy` | メソッド / 公開候補 | 静的同名なし | `AssertionError`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `PolicyRunOutcome`, `case`, `patch`, `replace`, `result`, `run_policy_evaluation_case`, `self`, `state` |
| 1085 | `PolicyRunLoopTests.test_max_commands_aborts_after_reaching_command_limit` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `PolicyRunOutcome`, `Position`, `SrsCommand`, `case`, `make_state`, `patch`, `replace`, `result`, `reveal_positions`, `run_policy_evaluation_case`, `self`, `state` |
| 1106 | `PolicyRunLoopTests.test_warp_exit_rejected_does_not_end_run` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `PolicyRunOutcome`, `SrsCommand`, `WARP_EXIT_ACCEPTED`, `WARP_EXIT_REJECTED`, `case`, `patch`, `result`, `run_policy_evaluation_case`, `self` |
| 1128 | `PolicyRunLoopTests.test_move_rejected_does_not_end_run` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `MOVE_REJECTED`, `PolicyRunOutcome`, `Position`, `SrsCommand`, `WARP_EXIT_ACCEPTED`, `case`, `patch`, `result`, `run_policy_evaluation_case`, `self` |
| 1149 | `PolicyRunLoopTests.test_interact_rejected_does_not_end_run` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `INTERACT_REJECTED`, `PolicyRunOutcome`, `SrsCommand`, `WARP_EXIT_ACCEPTED`, `case`, `patch`, `result`, `run_policy_evaluation_case`, `self` |
| 1170 | `PolicyRunLoopTests.test_repeated_invalid_action_is_suppressed_as_no_policy_action` | メソッド / 公開候補 | 静的同名なし | `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `MOVE_REJECTED`, `PolicyRunOutcome`, `Position`, `SrsCommand`, `case`, `patch`, `repeated_command`, `result`, `run_policy_evaluation_case`, `self` |
| 1190 | `PolicyRunLoopTests.test_action_sequence_is_recorded_in_order` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `Position`, `SrsCommand`, `case`, `first`, `patch`, `result`, `run_policy_evaluation_case`, `second`, `self` |
| 1209 | `PolicyRunLoopTests.test_same_input_produces_same_run_result` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EvaluationCase`, `case`, `first`, `patch`, `run_policy_evaluation_case`, `second`, `self`, `state` |
| 1229 | `PolicyRunAggregationTests` | 型 / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `EXIT_GREEDY_POLICY_NAME`, `EXPLORE_THEN_EXIT_POLICY_NAME`, `EvaluationCase`, `INTERACT_ACCEPTED`, `InitialRevealMode`, `OBJECT_CONSUMED`, `OBJECT_GREEDY_POLICY_NAME`, `PolicyRunOutcome`, `PolicyRunResult`, `Position`, `REPO_ROOT`, `RevisitMode`, `STATION_ACTIVATED`, `SectorType`, `SrsObjectType`, `SrsTerrainType`, `WARP_EXIT_ACCEPTED`, `WARP_EXIT_REJECTED`, `activated_object_ids`, `blocked_edges`, `case_id`, `center`, `consumed_object_ids`, `cost_mode`, `discovered_object_ids`, `enumerate`, `event`, `events`, `final_state`, `first`, `frozenset`, `index`, `int`, `isinstance`, `json`, `len`, `list`, `make_state`, `make_turn_event`, `nebula_positions`, `object_id`, `object_type`, `outcome`, `place_object`, `policy_name`, `position`, `positions`, `replace`, `replace_cell_terrain`, `reveal_positions`, `reversed`, `runs`, `second`, `sector_type`, `self`, `serialized`, `srs_turn`, `state`, `str`, `summarize_policy_runs`, `summary`, `tuple`, `unittest`, `zip` |
| 1230 | `PolicyRunAggregationTests.make_case` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `Direction`, `EvaluationCase`, `InitialRevealMode`, `RevisitMode`, `SectorType`, `blocked_edges`, `case_id`, `cost_mode`, `frozenset`, `sector_type`, `str` |
| 1253 | `PolicyRunAggregationTests.make_run_result` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `PolicyRunOutcome`, `PolicyRunResult`, `Position`, `SectorType`, `SrsObjectType`, `SrsTerrainType`, `activated_object_ids`, `case_id`, `center`, `consumed_object_ids`, `cost_mode`, `discovered_object_ids`, `enumerate`, `event`, `events`, `final_state`, `frozenset`, `index`, `int`, `isinstance`, `len`, `list`, `make_state`, `nebula_positions`, `object_id`, `object_type`, `outcome`, `place_object`, `policy_name`, `position`, `positions`, `replace`, `replace_cell_terrain`, `reveal_positions`, `sector_type`, `self`, `srs_turn`, `state`, `str`, `tuple`, `zip` |
| 1307 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `EXIT_GREEDY_POLICY_NAME`, `EXPLORE_THEN_EXIT_POLICY_NAME`, `INTERACT_ACCEPTED`, `OBJECT_CONSUMED`, `OBJECT_GREEDY_POLICY_NAME`, `PolicyRunOutcome`, `STATION_ACTIVATED`, `SectorType`, `WARP_EXIT_ACCEPTED`, `WARP_EXIT_REJECTED`, `frozenset`, `make_turn_event`, `runs`, `self`, `summarize_policy_runs`, `summary` |
| 1438 | `PolicyRunAggregationTests.test_same_run_list_returns_same_summary_regardless_of_input_order` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `EXIT_GREEDY_POLICY_NAME`, `OBJECT_GREEDY_POLICY_NAME`, `PolicyRunOutcome`, `REPO_ROOT`, `SectorType`, `first`, `json`, `list`, `reversed`, `runs`, `second`, `self`, `serialized`, `str`, `summarize_policy_runs` |
| 1468 | `PolicyRunWriterTests` | 型 / 公開候補 | 静的同名なし | `CostMode`, `EXIT_GREEDY_POLICY_NAME`, `OBJECT_GREEDY_POLICY_NAME`, `OBSERVATION_UPDATED`, `Path`, `PolicyRunAggregationTests`, `PolicyRunOutcome`, `REPO_ROOT`, `SectorType`, `TEMP_DIR`, `WARP_EXIT_REJECTED`, `build_policy_summary_document`, `csv`, `fieldnames`, `file`, `first_csv`, `first_csv_path`, `first_json`, `first_json_path`, `first_tmp_dir`, `frozenset`, `json`, `list`, `make_turn_event`, `output_path`, `payload`, `reversed`, `row`, `rows`, `runs`, `second_csv`, `second_csv_path`, `second_json`, `second_json_path`, `second_tmp_dir`, `self`, `str`, `summary_path`, `tempfile`, `text`, `tmp_dir`, `write_policy_runs_csv`, `write_policy_summary_json` |
| 1469 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `EXIT_GREEDY_POLICY_NAME`, `OBJECT_GREEDY_POLICY_NAME`, `OBSERVATION_UPDATED`, `Path`, `PolicyRunOutcome`, `SectorType`, `TEMP_DIR`, `WARP_EXIT_REJECTED`, `csv`, `fieldnames`, `file`, `frozenset`, `list`, `make_turn_event`, `output_path`, `row`, `rows`, `runs`, `self`, `tempfile`, `tmp_dir`, `write_policy_runs_csv` |
| 1561 | `PolicyRunWriterTests.test_json_summary_writer_uses_fixed_top_level_keys_and_indent` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `EXIT_GREEDY_POLICY_NAME`, `OBJECT_GREEDY_POLICY_NAME`, `Path`, `PolicyRunOutcome`, `REPO_ROOT`, `SectorType`, `TEMP_DIR`, `json`, `list`, `payload`, `runs`, `self`, `str`, `summary_path`, `tempfile`, `text`, `tmp_dir`, `write_policy_summary_json` |
| 1594 | `PolicyRunWriterTests.test_same_input_produces_same_csv_and_json` | メソッド / 公開候補 | 静的同名なし | `CostMode`, `EXIT_GREEDY_POLICY_NAME`, `OBJECT_GREEDY_POLICY_NAME`, `Path`, `PolicyRunOutcome`, `SectorType`, `TEMP_DIR`, `build_policy_summary_document`, `first_csv`, `first_csv_path`, `first_json`, `first_json_path`, `first_tmp_dir`, `list`, `reversed`, `runs`, `second_csv`, `second_csv_path`, `second_json`, `second_json_path`, `second_tmp_dir`, `self`, `tempfile`, `write_policy_runs_csv`, `write_policy_summary_json` |
| 1635 | `EvaluatePoliciesCliTests` | 型 / 公開候補 | 静的同名なし | `EXIT_GREEDY_POLICY_NAME`, `EXPLORE_THEN_EXIT_POLICY_NAME`, `OBJECT_GREEDY_POLICY_NAME`, `REPO_ROOT`, `StringIO`, `SystemExit`, `TEMP_DIR`, `args`, `blocked_parent`, `build_default_evaluation_cases`, `cm`, `csv`, `evaluate_default_policies`, `evaluator`, `exit_code`, `file`, `first_exit_code`, `first_runs`, `first_stderr`, `first_summary`, `int`, `json`, `len`, `list`, `load_default_contracts`, `output_runs`, `output_summary`, `parse_args`, `redirect_stderr`, `redirect_stdout`, `rows`, `run`, `runs`, `second_exit_code`, `second_runs`, `second_stderr`, `second_summary`, `self`, `shutil`, `stderr`, `stdout`, `str`, `summary`, `tuple`, `unittest` |
| 1636 | `EvaluatePoliciesCliTests.setUp` | メソッド / 公開候補 | 静的同名なし | `TEMP_DIR`, `self` |
| 1640 | `EvaluatePoliciesCliTests.tearDown` | メソッド / 公開候補 | 静的同名なし | `self`, `shutil` |
| 1643 | `EvaluatePoliciesCliTests.run_main` | メソッド / 公開候補 | 静的同名なし | `StringIO`, `args`, `evaluator`, `exit_code`, `int`, `list`, `redirect_stderr`, `redirect_stdout`, `stderr`, `stdout`, `str`, `tuple` |
| 1650 | `EvaluatePoliciesCliTests.test_parse_args_accepts_required_output_paths` | メソッド / 公開候補 | 静的同名なし | `args`, `parse_args`, `self`, `str` |
| 1663 | `EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths` | メソッド / 公開候補 | 静的同名なし | `build_default_evaluation_cases`, `csv`, `exit_code`, `file`, `json`, `len`, `list`, `output_runs`, `output_summary`, `rows`, `self`, `stderr`, `stdout`, `str`, `summary` |
| 1685 | `EvaluatePoliciesCliTests.test_main_creates_missing_parent_directories` | メソッド / 公開候補 | 静的同名なし | `exit_code`, `output_runs`, `output_summary`, `self`, `stderr`, `str` |
| 1701 | `EvaluatePoliciesCliTests.test_same_cli_equivalent_processing_is_fully_reproducible` | メソッド / 公開候補 | 静的同名なし | `first_exit_code`, `first_runs`, `first_stderr`, `first_summary`, `second_exit_code`, `second_runs`, `second_stderr`, `second_summary`, `self`, `str` |
| 1727 | `EvaluatePoliciesCliTests.test_main_returns_non_zero_on_write_failure` | メソッド / 公開候補 | 静的同名なし | `blocked_parent`, `exit_code`, `self`, `stderr`, `stdout`, `str` |
| 1742 | `EvaluatePoliciesCliTests.test_missing_required_arguments_exit_non_zero` | メソッド / 公開候補 | 静的同名なし | `StringIO`, `SystemExit`, `cm`, `evaluator`, `redirect_stderr`, `self`, `str` |
| 1753 | `EvaluatePoliciesCliTests.test_evaluate_default_policies_runs_all_default_cases_and_policies` | メソッド / 公開候補 | 静的同名なし | `EXIT_GREEDY_POLICY_NAME`, `EXPLORE_THEN_EXIT_POLICY_NAME`, `OBJECT_GREEDY_POLICY_NAME`, `REPO_ROOT`, `build_default_evaluation_cases`, `evaluate_default_policies`, `len`, `load_default_contracts`, `run`, `runs`, `self` |

### `srs/test_event_format.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 11 | `SrsEventFormatTests` | 型 / 公開候補 | 静的同名なし | `Path`, `__file__`, `accepted`, `base`, `cache`, `choice`, `e`, `empty`, `event`, `event_format`, `fixture`, `log`, `make_turn_event`, `next`, `none`, `payload`, `rejected`, `render`, `rendered`, `result`, `run_fixture`, `self`, `spawned`, `suffix`, `transitioned`, `unittest` |
| 12 | `SrsEventFormatTests.test_move_accepted_uses_display_coordinate` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `log`, `make_turn_event`, `rendered`, `self` |
| 27 | `SrsEventFormatTests.test_stopped_before_impassable` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `log`, `make_turn_event`, `self` |
| 39 | `SrsEventFormatTests.test_observation_updated` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `log`, `make_turn_event`, `self` |
| 51 | `SrsEventFormatTests.test_nebula_observation_returns_two_lines` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `log`, `make_turn_event`, `self` |
| 71 | `SrsEventFormatTests.test_resource_cache_consumed` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `log`, `make_turn_event`, `self` |
| 83 | `SrsEventFormatTests.test_salvage_consumed` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `log`, `make_turn_event`, `self` |
| 102 | `SrsEventFormatTests.test_salvage_missing_payload_and_actual_recovery` | メソッド / 公開候補 | 静的同名なし | `base`, `choice`, `event_format`, `log`, `make_turn_event`, `payload`, `render`, `self` |
| 116 | `SrsEventFormatTests.test_salvage_recovery_real_engine_events` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `e`, `event`, `event_format`, `fixture`, `log`, `next`, `result`, `run_fixture`, `self`, `suffix` |
| 123 | `SrsEventFormatTests.test_interaction_identity_and_cache_without_capacity` | メソッド / 公開候補 | 静的同名なし | `accepted`, `cache`, `event_format`, `log`, `make_turn_event`, `rejected`, `self` |
| 131 | `SrsEventFormatTests.test_station_activated_and_upgrade` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `log`, `make_turn_event`, `self` |
| 150 | `SrsEventFormatTests.test_station_real_payload_and_missing_fields` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `e`, `empty`, `event`, `event_format`, `log`, `make_turn_event`, `next`, `result`, `run_fixture`, `self` |
| 157 | `SrsEventFormatTests.test_warp_accepted_and_rejected` | メソッド / 公開候補 | 静的同名なし | `accepted`, `event_format`, `log`, `make_turn_event`, `rejected`, `self` |
| 178 | `SrsEventFormatTests.test_combat_transitioned_and_rejected` | メソッド / 公開候補 | 静的同名なし | `event_format`, `log`, `make_turn_event`, `rejected`, `self`, `transitioned` |
| 203 | `SrsEventFormatTests.test_encounter_spawned_and_none` | メソッド / 公開候補 | 静的同名なし | `event_format`, `log`, `make_turn_event`, `none`, `self`, `spawned` |
| 230 | `SrsEventFormatTests.test_debug_event_includes_internal_display_pair` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `log`, `make_turn_event`, `rendered`, `self` |
| 243 | `SrsEventFormatTests.test_unknown_event_fallback_does_not_raise` | メソッド / 公開候補 | 静的同名なし | `event`, `event_format`, `make_turn_event`, `self` |
| 253 | `SrsEventFormatTests.test_srs_event_wording_snapshot` | メソッド / 公開候補 | 静的同名なし | `event_format`, `log`, `make_turn_event`, `rendered`, `self` |

### `srs/test_fixture_regression.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 9 | `run_named_fixture` | 関数 / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `SrsFixtureRunResult`, `name`, `run_fixture`, `str` |
| 13 | `event_types` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `srs/run_fixture.py` | `SrsFixtureRunResult`, `event`, `list`, `result`, `str` |
| 17 | `primary_outcome` | 関数 / 公開候補 | `srs/run_fixture.py` | `SrsFixtureRunResult`, `object`, `result` |
| 21 | `SrsFixtureRegressionTests` | 型 / 公開候補 | 静的同名なし | `Position`, `action`, `any`, `event_type`, `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self`, `unittest` |
| 22 | `SrsFixtureRegressionTests.test_move_route_basic` | メソッド / 公開候補 | 静的同名なし | `Position`, `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 31 | `SrsFixtureRegressionTests.test_move_to_known` | メソッド / 公開候補 | 静的同名なし | `Position`, `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 40 | `SrsFixtureRegressionTests.test_resource_cache_single` | メソッド / 公開候補 | 静的同名なし | `Position`, `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 51 | `SrsFixtureRegressionTests.test_station_refuel` | メソッド / 公開候補 | 静的同名なし | `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 64 | `SrsFixtureRegressionTests.test_salvage_placeholder` | メソッド / 公開候補 | 静的同名なし | `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 74 | `SrsFixtureRegressionTests.test_salvage_reject_recover_durability` | メソッド / 公開候補 | 静的同名なし | `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 85 | `SrsFixtureRegressionTests.test_salvage_recover_energy` | メソッド / 公開候補 | 静的同名なし | `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 94 | `SrsFixtureRegressionTests.test_salvage_recover_photon_torpedo_ammo` | メソッド / 公開候補 | 静的同名なし | `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 103 | `SrsFixtureRegressionTests.test_base_upgrade_defense` | メソッド / 公開候補 | 静的同名なし | `result`, `run_named_fixture`, `self` |
| 109 | `SrsFixtureRegressionTests.test_warp_exit_s` | メソッド / 公開候補 | 静的同名なし | `Position`, `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 118 | `SrsFixtureRegressionTests.test_rift_blocked_n` | メソッド / 公開候補 | 静的同名なし | `Position`, `any`, `event_type`, `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 127 | `SrsFixtureRegressionTests.test_shared_fuel_cost_uses_shared_fuel_without_fixing_exact_delta` | メソッド / 公開候補 | 静的同名なし | `event_types`, `result`, `run_named_fixture`, `self` |
| 134 | `SrsFixtureRegressionTests.test_revisit_resource_consumed` | メソッド / 公開候補 | 静的同名なし | `Position`, `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 145 | `SrsFixtureRegressionTests.test_combat_enemy_movement_tiebreak` | メソッド / 公開候補 | 静的同名なし | `Position`, `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 157 | `SrsFixtureRegressionTests.test_combat_torpedo_destroy_no_counterattack` | メソッド / 公開候補 | 静的同名なし | `result`, `run_named_fixture`, `self` |
| 164 | `SrsFixtureRegressionTests.test_combat_phaser_attack_damage` | メソッド / 公開候補 | 静的同名なし | `result`, `run_named_fixture`, `self` |
| 170 | `SrsFixtureRegressionTests.test_combat_counterattack_salvage_drop_object_tier2` | メソッド / 公開候補 | 静的同名なし | `Position`, `result`, `run_named_fixture`, `self` |
| 193 | `SrsFixtureRegressionTests.test_combat_salvage_drop_object_tier3` | メソッド / 公開候補 | 静的同名なし | `Position`, `result`, `run_named_fixture`, `self` |
| 207 | `SrsFixtureRegressionTests.test_combat_salvage_drop_then_interact` | メソッド / 公開候補 | 静的同名なし | `Position`, `result`, `run_named_fixture`, `self` |
| 219 | `SrsFixtureRegressionTests.test_combat_salvage_drop_occupied_cell_skip` | メソッド / 公開候補 | 静的同名なし | `Position`, `result`, `run_named_fixture`, `self` |
| 229 | `SrsFixtureRegressionTests.test_combat_salvage_no_drop_tier1` | メソッド / 公開候補 | 静的同名なし | `result`, `run_named_fixture`, `self` |
| 234 | `SrsFixtureRegressionTests.test_combat_enemy_defend` | メソッド / 公開候補 | 静的同名なし | `result`, `run_named_fixture`, `self` |
| 240 | `SrsFixtureRegressionTests.test_combat_enemy_counterattack` | メソッド / 公開候補 | 静的同名なし | `result`, `run_named_fixture`, `self` |
| 247 | `SrsFixtureRegressionTests.test_combat_enemy_counterattack_fallback_energy` | メソッド / 公開候補 | 静的同名なし | `result`, `run_named_fixture`, `self` |
| 254 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger3` | メソッド / 公開候補 | 静的同名なし | `action`, `result`, `run_named_fixture`, `self` |
| 270 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger4` | メソッド / 公開候補 | 静的同名なし | `action`, `result`, `run_named_fixture`, `self` |
| 286 | `SrsFixtureRegressionTests.test_combat_encounter_spawn_cap` | メソッド / 公開候補 | 静的同名なし | `result`, `run_named_fixture`, `self` |
| 307 | `SrsFixtureRegressionTests.test_combat_encounter_wait_nebula` | メソッド / 公開候補 | 静的同名なし | `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |
| 315 | `SrsFixtureRegressionTests.test_combat_encounter_wait_base_docked` | メソッド / 公開候補 | 静的同名なし | `event_types`, `primary_outcome`, `result`, `run_named_fixture`, `self` |

### `srs/test_fixtures.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 24 | `REQUIRED_FIXTURES` | 代入・定数候補 / 公開候補 | `archive/evaluation/phase1_lrs/validate_phase1_spec.py`, `test_validate_phase1_spec.py` | 未判定 |
| 65 | `SrsFixtureTests` | 型 / 公開候補 | 静的同名なし | `Direction`, `FIXTURES_DIR`, `Position`, `REPO_ROOT`, `REQUIRED_FIXTURES`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `SrsFixtureError`, `action`, `apply_srs_command`, `blocked`, `build_srs_log`, `classmethod`, `clear`, `cls`, `counterattack`, `create_enemy_combat_state`, `custom_contracts`, `danger3`, `danger4`, `defend`, `dict`, `enemy`, `enemy_result`, `enemy_state`, `event`, `existing`, `fallback`, `field`, `first`, `fixture_result_to_jsonable`, `frozenset`, `json`, `len`, `load_default_contracts`, `load_fixture`, `make_state`, `movement_result`, `movement_state`, `out_of_range`, `path`, `payload`, `phaser`, `replace`, `result`, `run_fixture`, `run_fixture_data`, `second`, `self`, `sorted`, `state`, `torpedo`, `unittest`, `value` |
| 67 | `SrsFixtureTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 70 | `SrsFixtureTests.test_all_fixture_json_loads` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `dict`, `load_fixture`, `path`, `payload`, `self`, `sorted` |
| 76 | `SrsFixtureTests.test_all_fixture_runs_are_deterministic` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `REQUIRED_FIXTURES`, `first`, `fixture_result_to_jsonable`, `path`, `run_fixture`, `second`, `self`, `sorted` |
| 85 | `SrsFixtureTests.test_fixture_runner_validates_expectations` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `SrsFixtureError`, `dict`, `load_fixture`, `path`, `payload`, `run_fixture_data`, `self` |
| 96 | `SrsFixtureTests.test_fixture_runner_rejects_unknown_command_field` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `SrsFixtureError`, `dict`, `load_fixture`, `path`, `payload`, `run_fixture_data`, `self` |
| 106 | `SrsFixtureTests.test_fixture_exit_classification_and_spawn_are_explicit` | メソッド / 公開候補 | 静的同名なし | `Direction`, `FIXTURES_DIR`, `Position`, `dict`, `frozenset`, `load_fixture`, `payload`, `run_fixture_data`, `self`, `state` |
| 118 | `SrsFixtureTests.test_fixture_accepts_explicit_non_rift_profile_with_rift_boundary` | メソッド / 公開候補 | 静的同名なし | `Direction`, `FIXTURES_DIR`, `Position`, `dict`, `frozenset`, `load_fixture`, `payload`, `run_fixture_data`, `self`, `state` |
| 131 | `SrsFixtureTests.test_fixture_rejects_legacy_sector_fields_even_if_new_fields_exist` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `SrsFixtureError`, `dict`, `field`, `load_fixture`, `payload`, `run_fixture_data`, `self`, `value` |
| 140 | `SrsFixtureTests.test_fixture_terrain_override_is_applied_after_restore_validation` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `Position`, `dict`, `load_fixture`, `payload`, `run_fixture_data`, `self`, `state` |
| 150 | `SrsFixtureTests.test_fixture_runner_outputs_jsonable_result` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `fixture_result_to_jsonable`, `json`, `payload`, `result`, `run_fixture`, `self` |
| 158 | `SrsFixtureTests.test_fixture_explicit_drop_salvage_override_bypasses_random_roll` | メソッド / 公開候補 | 静的同名なし | `payload`, `result`, `run_fixture_data`, `self` |
| 202 | `SrsFixtureTests.test_fixture_runner_validates_render_not_contains` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `SrsFixtureError`, `dict`, `load_fixture`, `path`, `payload`, `run_fixture_data`, `self` |
| 213 | `SrsFixtureTests.test_resource_cache_fixture_restores_manual_eval_discovered_cells` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `Position`, `frozenset`, `result`, `run_fixture`, `self` |
| 228 | `SrsFixtureTests.test_revisit_resource_fixture_preserves_manual_eval_discovered_cells` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `Position`, `frozenset`, `result`, `run_fixture`, `self` |
| 243 | `SrsFixtureTests.test_nebula_fixture_applies_cell_override_before_observation` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `Position`, `len`, `result`, `run_fixture`, `self` |
| 249 | `SrsFixtureTests.test_game_log_json_serializable` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `build_srs_log`, `dict`, `event`, `json`, `payload`, `result`, `run_fixture`, `self` |
| 255 | `SrsFixtureTests.test_combat_fixture_blocks_warp_and_advances_phase_deterministically` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `result`, `run_fixture`, `self` |
| 263 | `SrsFixtureTests.test_combat_attackability_fixtures_cover_allow_and_reject_cases` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `blocked`, `clear`, `out_of_range`, `run_fixture`, `self` |
| 272 | `SrsFixtureTests.test_enemy_movement_fixture_keeps_target_path_and_final_position_deterministic` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `Position`, `result`, `run_fixture`, `self` |
| 297 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `counterattack`, `defend`, `fallback`, `phaser`, `run_fixture`, `self`, `torpedo` |
| 325 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `action`, `danger3`, `danger4`, `run_fixture`, `self` |
| 344 | `SrsFixtureTests.test_encounter_spawn_fixture_accepts_fixed_composition_and_spawn_cap` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `result`, `run_fixture`, `self` |
| 364 | `SrsFixtureTests.test_custom_orthogonal_raw_cost_is_used_by_movement_and_enemy_pathfinding` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsEnemyTier`, `apply_srs_command`, `create_enemy_combat_state`, `custom_contracts`, `enemy`, `enemy_result`, `enemy_state`, `make_state`, `movement_result`, `movement_state`, `replace`, `self` |
| 403 | `SrsFixtureTests.test_required_fixture_set_exists` | メソッド / 公開候補 | 静的同名なし | `FIXTURES_DIR`, `REQUIRED_FIXTURES`, `existing`, `path`, `self` |

### `srs/test_generate.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 29 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_observation.py` | 未判定 |
| 30 | `SRS_DIR` | 代入・定数候補 / 公開候補 | `srs/test_contracts.py` | 未判定 |
| 31 | `FIXTURES_DIR` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/validate_phase2_results.py`, `srs/run_fixture.py`, `srs/run_manual_eval.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_fixture_regression.py`, `srs/test_fixtures.py` | 未判定 |
| 34 | `summarize_state` | 関数 / 公開候補 | 静的同名なし | `Any`, `Counter`, `EDGE_POSITIONS`, `SrsGameState`, `_iter_cells`, `cell`, `dict`, `direction`, `flags`, `item`, `key`, `len`, `object_counts`, `object_id`, `object_metadata`, `object_positions`, `object_state`, `position`, `row`, `sorted`, `state`, `str`, `terrain_counts`, `warp_flags` |
| 78 | `_iter_cells` | 関数 / private候補 | `srs/generate.py` | `Position`, `SrsGameState`, `cell`, `enumerate`, `row`, `state`, `x`, `y` |
| 84 | `_edge_positions` | 関数 / private候補 | 静的同名なし | `Direction`, `Position`, `SrsGameState`, `direction`, `height`, `list`, `range`, `state`, `width`, `x`, `y` |
| 96 | `SrsGenerateTests` | 型 / 公開候補 | 静的同名なし | `Counter`, `Direction`, `EDGE_POSITIONS`, `FIXTURES_DIR`, `Position`, `REPO_ROOT`, `SectorDescriptor`, `SectorType`, `SrsGenerationError`, `SrsModelError`, `_edge_positions`, `_iter_cells`, `any`, `board`, `cell`, `classmethod`, `cls`, `counts`, `create_sector`, `d`, `descriptor`, `descriptor_json`, `direction`, `edge`, `expected`, `filename`, `first`, `flags`, `frozenset`, `fuel_restore`, `int`, `is_base_docked`, `is_impassable_cell`, `json`, `key`, `len`, `load_default_contracts`, `next`, `obj`, `payload`, `position`, `positions`, `range`, `replace`, `resource_cache`, `resource_cache_restore_values`, `rift`, `rifts`, `second`, `sector_type`, `seed`, `self`, `set`, `state`, `station`, `str`, `summarize_state`, `summary`, `type`, `unittest`, `value`, `x` |
| 98 | `SrsGenerateTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 101 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `_iter_cells`, `cell`, `create_sector`, `descriptor`, `frozenset`, `self`, `state` |
| 121 | `SrsGenerateTests.test_board_edges_remain_passable_for_multiple_seeds_and_rift_corners` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `_edge_positions`, `board`, `cell`, `create_sector`, `d`, `descriptor`, `frozenset`, `is_impassable_cell`, `next`, `position`, `range`, `rift`, `rifts`, `seed`, `self`, `state` |
| 139 | `SrsGenerateTests.test_seed_zero_southwest_board_edge_is_passable` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `is_impassable_cell`, `self`, `state` |
| 146 | `SrsGenerateTests.test_internal_edge_positions_are_lower_left_origin` | メソッド / 公開候補 | 静的同名なし | `Direction`, `EDGE_POSITIONS`, `Position`, `self` |
| 157 | `SrsGenerateTests.test_same_seed_same_map` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `descriptor`, `first`, `frozenset`, `second`, `self`, `summarize_state` |
| 172 | `SrsGenerateTests.test_different_seed_changes_summary` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `first`, `frozenset`, `second`, `self`, `summarize_state` |
| 203 | `SrsGenerateTests.test_rift_requires_blocked_edges` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsModelError`, `create_sector`, `descriptor`, `frozenset`, `self` |
| 216 | `SrsGenerateTests.test_non_rift_accepts_blocked_edges` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `descriptor`, `frozenset`, `self`, `state` |
| 229 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | メソッド / 公開候補 | 静的同名なし | `Counter`, `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `_edge_positions`, `_iter_cells`, `any`, `cell`, `counts`, `create_sector`, `descriptor`, `direction`, `flags`, `frozenset`, `is_base_docked`, `is_impassable_cell`, `obj`, `position`, `replace`, `sector_type`, `self`, `set`, `state`, `station` |
| 262 | `SrsGenerateTests.test_entry_edge_blocked_is_rejected` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsModelError`, `create_sector`, `descriptor`, `frozenset`, `self` |
| 275 | `SrsGenerateTests.test_rejects_non_9x9_size` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsGenerationError`, `create_sector`, `descriptor`, `frozenset`, `self` |
| 288 | `SrsGenerateTests.test_blocked_edge_has_no_warp_flags` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `_iter_cells`, `any`, `cell`, `create_sector`, `frozenset`, `self`, `state` |
| 306 | `SrsGenerateTests.test_north_blocked_edge_line_is_rift_barrier` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `range`, `self`, `state`, `x` |
| 324 | `SrsGenerateTests.test_south_blocked_edge_line_is_rift_barrier` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `range`, `self`, `state`, `x` |
| 342 | `SrsGenerateTests.test_all_floor_open_edges_have_multiple_warp_flags` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `_edge_positions`, `create_sector`, `direction`, `frozenset`, `len`, `position`, `positions`, `self`, `state` |
| 365 | `SrsGenerateTests.test_all_floor_corners_can_have_two_warp_flags` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `self`, `state` |
| 396 | `SrsGenerateTests.test_non_blocked_rift_edges_still_have_warp_candidates` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `_edge_positions`, `any`, `create_sector`, `direction`, `frozenset`, `position`, `self`, `state` |
| 419 | `SrsGenerateTests.test_warp_flag_cells_are_floor_and_object_free` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `_iter_cells`, `cell`, `create_sector`, `frozenset`, `position`, `self`, `state` |
| 440 | `SrsGenerateTests.test_star_exactly_one` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `self`, `state`, `summarize_state` |
| 456 | `SrsGenerateTests.test_planet_count_for_9x9_is_two` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `self`, `state`, `summarize_state` |
| 472 | `SrsGenerateTests.test_normal_has_one_salvage` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `self`, `state`, `summarize_state` |
| 488 | `SrsGenerateTests.test_base_has_one_station` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `self`, `state`, `summarize_state` |
| 504 | `SrsGenerateTests.test_resource_has_one_resource_cache` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `self`, `state`, `summarize_state` |
| 520 | `SrsGenerateTests.test_resource_cache_has_fuel_restore_metadata` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `resource_cache`, `self`, `state` |
| 537 | `SrsGenerateTests.test_resource_cache_one_cache_restore_is_3` | メソッド / 公開候補 | 静的同名なし | `resource_cache_restore_values`, `self` |
| 540 | `SrsGenerateTests.test_resource_cache_two_cache_restore_is_fixed_3` | メソッド / 公開候補 | 静的同名なし | `resource_cache_restore_values`, `self` |
| 543 | `SrsGenerateTests.test_resource_cache_three_cache_restore_is_fixed_3` | メソッド / 公開候補 | 静的同名なし | `resource_cache_restore_values`, `self` |
| 546 | `SrsGenerateTests.test_resource_cache_restore_metadata_is_positive_int` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `fuel_restore`, `int`, `self`, `state`, `type` |
| 564 | `SrsGenerateTests.test_resource_cache_restore_values_zero_caches_returns_empty` | メソッド / 公開候補 | 静的同名なし | `resource_cache_restore_values`, `self` |
| 567 | `SrsGenerateTests.test_resource_cache_restore_values_accepts_more_than_three` | メソッド / 公開候補 | 静的同名なし | `resource_cache_restore_values`, `self` |
| 570 | `SrsGenerateTests.test_rift_has_one_salvage` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `frozenset`, `self`, `state`, `summarize_state` |
| 586 | `SrsGenerateTests.test_actual_map_and_known_state_are_separated` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `_iter_cells`, `any`, `cell`, `create_sector`, `frozenset`, `self`, `state` |
| 603 | `SrsGenerateTests.test_persistent_state_records_generation_identity` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `descriptor`, `frozenset`, `self`, `set`, `state` |
| 628 | `SrsGenerateTests.test_fixture_normal_minimal_9x9` | メソッド / 公開候補 | 静的同名なし | `self` |
| 631 | `SrsGenerateTests.test_fixture_base_minimal_9x9` | メソッド / 公開候補 | 静的同名なし | `self` |
| 634 | `SrsGenerateTests.test_fixture_resource_minimal_9x9` | メソッド / 公開候補 | 静的同名なし | `self` |
| 637 | `SrsGenerateTests.test_fixture_rift_n_blocked_9x9` | メソッド / 公開候補 | 静的同名なし | `self` |
| 640 | `SrsGenerateTests.assert_fixture` | メソッド / 公開候補 | 静的同名なし | `Direction`, `FIXTURES_DIR`, `Position`, `SectorDescriptor`, `SectorType`, `create_sector`, `descriptor`, `descriptor_json`, `edge`, `expected`, `filename`, `frozenset`, `json`, `key`, `payload`, `self`, `state`, `str`, `summarize_state`, `summary`, `value` |

### `srs/test_integrated_combat.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 24 | `combat_state` | 関数 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `hud.py`, `integrated_play.py`, `srs/encounter.py`, `srs/engine.py`, `srs/model.py`, `srs/render.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_fixture_regression.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_render.py`, `test_integrated_play.py` | `SrsCombatPhase`, `SrsCombatState`, `combat`, `e`, `enemies`, `frozenset`, `make_state`, `phase`, `player`, `replace`, `state`, `visible` |
| 33 | `enemy` | 関数 / 公開候補 | `archive/evaluation/srs/validate_phase2_results.py`, `display_reference.py`, `hud.py`, `srs/encounter.py`, `srs/engine.py`, `srs/model.py`, `srs/render.py`, `srs/run_fixture.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_model.py`, `srs/test_render.py`, `test_hud.py`, `test_integrated_play.py` | `SrsEnemyTier`, `create_enemy_combat_state`, `name`, `position`, `tier` |
| 37 | `IntegratedCombatTests` | 型 / 公開候補 | 静的同名なし | `COMBAT_REJECTED`, `COMBAT_TRANSITIONED`, `Direction`, `Path`, `Position`, `STOPPED_BEFORE_IMPASSABLE`, `SrsCombatError`, `SrsCombatPhase`, `SrsCommand`, `SrsCommandResult`, `SrsEnemyTier`, `SrsTerrainType`, `SrsTurnEvent`, `SrsWeaponType`, `WAIT_ACCEPTED`, `__file__`, `a`, `action`, `actions`, `again`, `all`, `alone`, `ammo`, `apply_integrated_combat_command`, `apply_srs_command`, `attack`, `blocked`, `chosen`, `classmethod`, `close`, `cls`, `combat`, `combat_state`, `command`, `current`, `dead`, `dict`, `e`, `enemy`, `enemy_id`, `energy`, `event`, `expected`, `expected_pos`, `failure`, `far`, `finish_integrated_combat_movement`, `first`, `first_action`, `follower`, `function`, `hidden`, `initial`, `kwargs`, `len`, `load_default_contracts`, `occupied`, `old`, `one`, `operation`, `overlap`, `p`, `patch`, `path`, `payload`, `phase`, `player`, `positions`, `profiles`, `repeated`, `replace`, `replace_cell_terrain`, `result`, `second`, `second_action`, `self`, `set`, `single_action`, `state`, `target`, `target_pos`, `three`, `together`, `two`, `unittest`, `visible_combat_enemy_ids` |
| 39 | `IntegratedCombatTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `classmethod`, `cls`, `load_default_contracts` |
| 42 | `IntegratedCombatTests.apply` | メソッド / 公開候補 | `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `test_integrated_play.py` | `apply_integrated_combat_command`, `command`, `kwargs`, `self`, `state` |
| 45 | `IntegratedCombatTests.assert_rejected` | メソッド / 公開候補 | 静的同名なし | `COMBAT_REJECTED`, `command`, `event`, `kwargs`, `result`, `self`, `state` |
| 51 | `IntegratedCombatTests.test_visible_ids_are_sorted_by_tier_then_insertion_and_require_discovery` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsEnemyTier`, `combat_state`, `enemy`, `hidden`, `one`, `replace`, `self`, `state`, `three`, `two`, `visible_combat_enemy_ids` |
| 61 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Position`, `SrsCombatPhase`, `SrsCommand`, `WAIT_ACCEPTED`, `all`, `close`, `combat_state`, `e`, `enemy`, `far`, `result`, `self`, `state` |
| 77 | `IntegratedCombatTests.test_resource_and_los_determine_phase_without_spending_resources` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `SrsTerrainType`, `ammo`, `blocked`, `combat_state`, `enemy`, `energy`, `expected`, `initial`, `player`, `replace`, `replace_cell_terrain`, `result`, `self`, `state`, `target` |
| 94 | `IntegratedCombatTests.test_nondefault_weapon_costs_and_range_control_automatic_selection` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `SrsWeaponType`, `ammo`, `combat`, `combat_state`, `current`, `dict`, `enemy`, `energy`, `expected`, `player`, `profiles`, `replace`, `result`, `self`, `state`, `target` |
| 113 | `IntegratedCombatTests.test_move_stops_before_enemy_at_first_or_later_step` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Direction`, `Position`, `STOPPED_BEFORE_IMPASSABLE`, `SrsCommand`, `combat_state`, `enemy`, `expected_pos`, `result`, `self`, `state`, `target`, `target_pos` |
| 127 | `IntegratedCombatTests.test_phase_advance_failure_rolls_back_movement_and_observation` | メソッド / 公開候補 | 静的同名なし | `COMBAT_REJECTED`, `Direction`, `Position`, `SrsCommand`, `SrsCommandResult`, `SrsTurnEvent`, `combat_state`, `e`, `enemy`, `failure`, `patch`, `result`, `self`, `state`, `target` |
| 141 | `IntegratedCombatTests.test_phase_advance_domain_errors_reject_move_wait_and_handoff` | メソッド / 公開候補 | 静的同名なし | `COMBAT_REJECTED`, `Direction`, `Position`, `SrsCombatError`, `SrsCommand`, `combat_state`, `command`, `enemy`, `event`, `finish_integrated_combat_movement`, `function`, `len`, `operation`, `patch`, `result`, `self`, `state`, `target` |
| 163 | `IntegratedCombatTests.test_phase_advance_domain_error_on_combat_step_keeps_legacy_behavior` | メソッド / 公開候補 | 静的同名なし | `COMBAT_REJECTED`, `Position`, `SrsCombatError`, `SrsCombatPhase`, `SrsCommand`, `apply_srs_command`, `combat_state`, `command`, `enemy`, `function`, `len`, `patch`, `phase`, `result`, `self`, `state`, `target` |
| 181 | `IntegratedCombatTests.test_handoff_advances_only_once_without_movement_or_turn` | メソッド / 公開候補 | 静的同名なし | `COMBAT_REJECTED`, `Position`, `SrsCombatPhase`, `again`, `combat_state`, `e`, `enemy`, `finish_integrated_combat_movement`, `result`, `self`, `state`, `target` |
| 193 | `IntegratedCombatTests.test_invalid_input_is_rejected_atomically` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCommand`, `combat_state`, `command`, `dead`, `enemy`, `kwargs`, `overlap`, `replace`, `self`, `state`, `target` |
| 212 | `IntegratedCombatTests.test_attack_requires_explicit_visible_target_and_rejection_preserves_old_target` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Position`, `SrsCombatPhase`, `SrsCommand`, `attack`, `combat_state`, `enemy`, `first`, `replace`, `result`, `second`, `self`, `state` |
| 226 | `IntegratedCombatTests.test_enemy_paths_avoid_current_occupancy_and_are_deterministic` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `a`, `action`, `actions`, `combat_state`, `command`, `e`, `enemy`, `enemy_id`, `first`, `len`, `occupied`, `p`, `path`, `positions`, `repeated`, `result`, `second`, `self`, `set`, `state` |
| 248 | `IntegratedCombatTests.test_enemy_destination_conflict_and_vacated_cell` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `alone`, `combat_state`, `command`, `enemy`, `first`, `first_action`, `follower`, `second`, `second_action`, `self`, `single_action`, `together` |
| 266 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `chosen`, `combat_state`, `enemy`, `old`, `payload`, `replace`, `result`, `self`, `state` |
| 287 | `IntegratedCombatTests.test_hidden_counter_is_forced_to_defend_and_unknown_id_is_rejected` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `action`, `combat_state`, `enemy`, `result`, `self`, `state`, `target` |

### `srs/test_integrated_combat_payload.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 15 | `IntegratedPayloadTests` | 型 / 公開候補 | 静的同名なし | `COMBAT_REJECTED`, `COMBAT_TRANSITIONED`, `Direction`, `MOVE_ACCEPTED`, `MOVE_REJECTED`, `OBSERVATION_UPDATED`, `Path`, `Position`, `SrsCombatPhase`, `SrsCommand`, `SrsTerrainType`, `__file__`, `action`, `all`, `apply_integrated_combat_command`, `attack`, `attr`, `base`, `cases`, `chosen`, `classmethod`, `cls`, `combat_state`, `command`, `contracts`, `e`, `enemy`, `event`, `event_type`, `frozenset`, `initial`, `kwargs`, `len`, `load_default_contracts`, `movement`, `near`, `old`, `outcome`, `overlap`, `payload`, `player`, `replace`, `replace_cell_terrain`, `result`, `self`, `state`, `target`, `transition`, `unittest`, `variants`, `weapon` |
| 17 | `IntegratedPayloadTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `classmethod`, `cls`, `load_default_contracts` |
| 20 | `IntegratedPayloadTests.apply` | メソッド / 公開候補 | `srs/test_integrated_combat.py`, `srs/test_integrated_combat_reactions.py`, `test_integrated_play.py` | `apply_integrated_combat_command`, `command`, `contracts`, `kwargs`, `self`, `state` |
| 23 | `IntegratedPayloadTests.assert_rejection` | メソッド / 公開候補 | 静的同名なし | `COMBAT_REJECTED`, `command`, `contracts`, `event`, `event_type`, `kwargs`, `len`, `outcome`, `result`, `self`, `state` |
| 36 | `IntegratedPayloadTests.test_phase_and_payload_allowlists` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCombatPhase`, `SrsCommand`, `action`, `attack`, `cases`, `combat_state`, `command`, `enemy`, `kwargs`, `movement`, `outcome`, `overlap`, `replace`, `self`, `state`, `target` |
| 62 | `IntegratedPayloadTests.test_explicit_skip_succeeds_without_resource_changes` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Position`, `SrsCombatPhase`, `SrsCommand`, `combat_state`, `e`, `enemy`, `result`, `self`, `state`, `target` |
| 72 | `IntegratedPayloadTests.test_attack_resolver_rejections_restore_old_target_and_resources` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `SrsTerrainType`, `attr`, `base`, `cases`, `chosen`, `combat_state`, `command`, `enemy`, `initial`, `near`, `old`, `outcome`, `player`, `replace`, `replace_cell_terrain`, `self`, `state`, `weapon` |
| 93 | `IntegratedPayloadTests.test_move_resolver_rejection_keeps_turn_only_payload` | メソッド / 公開候補 | 静的同名なし | `Direction`, `MOVE_REJECTED`, `Position`, `SrsCommand`, `combat_state`, `command`, `enemy`, `event`, `movement`, `outcome`, `replace`, `self`, `state`, `target`, `variants` |
| 112 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Direction`, `MOVE_ACCEPTED`, `OBSERVATION_UPDATED`, `Position`, `SrsCombatPhase`, `SrsCommand`, `SrsTerrainType`, `all`, `combat_state`, `command`, `e`, `enemy`, `frozenset`, `movement`, `replace_cell_terrain`, `result`, `self`, `state`, `target`, `transition` |
| 141 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `combat_state`, `enemy`, `payload`, `player`, `replace`, `result`, `self`, `state`, `target` |

### `srs/test_integrated_combat_reactions.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 15 | `IntegratedCombatReactionTests` | 型 / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Direction`, `Path`, `Position`, `SrsCombatPhase`, `SrsCommand`, `SrsTerrainType`, `__file__`, `action`, `actions`, `after_energy`, `apply_integrated_combat_command`, `behind`, `blocked`, `blocked_follower`, `classmethod`, `cls`, `combat_state`, `command`, `damage`, `enemy`, `energy`, `event`, `expected`, `first`, `first_action`, `follower`, `front`, `has_clear_line_of_sight`, `hidden`, `isolated`, `len`, `load_default_contracts`, `player`, `pos`, `replace`, `replace_cell_terrain`, `result`, `second`, `second_action`, `self`, `state`, `unittest`, `visible`, `visible_durability` |
| 17 | `IntegratedCombatReactionTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `classmethod`, `cls`, `load_default_contracts` |
| 20 | `IntegratedCombatReactionTests.apply` | メソッド / 公開候補 | `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `test_integrated_play.py` | `apply_integrated_combat_command`, `command`, `self`, `state` |
| 23 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Position`, `SrsCombatPhase`, `SrsCommand`, `blocked`, `blocked_follower`, `combat_state`, `command`, `enemy`, `first`, `first_action`, `follower`, `replace`, `result`, `second_action`, `self`, `state` |
| 51 | `IntegratedCombatReactionTests.test_enemy_without_path_stays_and_does_not_attack` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `SrsTerrainType`, `action`, `combat_state`, `enemy`, `isolated`, `pos`, `replace_cell_terrain`, `self`, `state` |
| 64 | `IntegratedCombatReactionTests.test_ships_do_not_block_line_of_sight` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatPhase`, `SrsCommand`, `actions`, `behind`, `combat_state`, `enemy`, `front`, `has_clear_line_of_sight`, `result`, `self`, `state` |
| 76 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | メソッド / 公開候補 | 静的同名なし | `COMBAT_TRANSITIONED`, `Position`, `SrsCombatPhase`, `SrsCommand`, `after_energy`, `combat_state`, `command`, `damage`, `enemy`, `energy`, `event`, `expected`, `first`, `hidden`, `len`, `player`, `replace`, `result`, `second`, `self`, `state`, `visible`, `visible_durability` |
| 113 | `IntegratedCombatReactionTests.test_hidden_enemy_in_range_is_not_selected_after_move` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCombatPhase`, `SrsCommand`, `combat_state`, `enemy`, `hidden`, `result`, `self`, `state`, `visible` |

### `srs/test_log.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 20 | `SrsLogTests` | 型 / 公開候補 | 静的同名なし | `INTERACT_ACCEPTED`, `INTERACT_REJECTED`, `MOVE_ACCEPTED`, `MOVE_REJECTED`, `OBJECT_CONSUMED`, `OBSERVATION_UPDATED`, `STATION_ACTIVATED`, `TypeError`, `WARP_EXIT_ACCEPTED`, `WARP_EXIT_REJECTED`, `build_srs_log`, `event`, `first`, `log`, `make_turn_event`, `second`, `self`, `set`, `unittest` |
| 21 | `SrsLogTests.test_make_turn_event_freezes_payload` | メソッド / 公開候補 | 静的同名なし | `MOVE_ACCEPTED`, `TypeError`, `event`, `make_turn_event`, `self` |
| 31 | `SrsLogTests.test_build_srs_log_preserves_event_order` | メソッド / 公開候補 | 静的同名なし | `MOVE_ACCEPTED`, `OBSERVATION_UPDATED`, `build_srs_log`, `first`, `log`, `make_turn_event`, `second`, `self` |
| 39 | `SrsLogTests.test_move_accepted_payload_has_required_fields` | メソッド / 公開候補 | 静的同名なし | `MOVE_ACCEPTED`, `event`, `make_turn_event`, `self`, `set` |
| 75 | `SrsLogTests.test_move_rejected_payload_has_required_fields` | メソッド / 公開候補 | 静的同名なし | `MOVE_REJECTED`, `event`, `make_turn_event`, `self` |
| 97 | `SrsLogTests.test_observation_updated_payload_has_required_fields` | メソッド / 公開候補 | 静的同名なし | `OBSERVATION_UPDATED`, `event`, `make_turn_event`, `self`, `set` |
| 113 | `SrsLogTests.test_interact_accepted_payload_has_required_fields` | メソッド / 公開候補 | 静的同名なし | `INTERACT_ACCEPTED`, `event`, `make_turn_event`, `self`, `set` |
| 147 | `SrsLogTests.test_interact_rejected_payload_has_required_fields` | メソッド / 公開候補 | 静的同名なし | `INTERACT_REJECTED`, `event`, `make_turn_event`, `self` |
| 167 | `SrsLogTests.test_object_consumed_payload_can_be_logged` | メソッド / 公開候補 | 静的同名なし | `OBJECT_CONSUMED`, `event`, `make_turn_event`, `self` |
| 176 | `SrsLogTests.test_station_activated_payload_can_be_logged` | メソッド / 公開候補 | 静的同名なし | `STATION_ACTIVATED`, `event`, `make_turn_event`, `self` |
| 185 | `SrsLogTests.test_warp_exit_accepted_payload_has_required_fields` | メソッド / 公開候補 | 静的同名なし | `WARP_EXIT_ACCEPTED`, `event`, `make_turn_event`, `self`, `set` |
| 213 | `SrsLogTests.test_warp_exit_rejected_payload_has_required_fields` | メソッド / 公開候補 | 静的同名なし | `WARP_EXIT_REJECTED`, `event`, `make_turn_event`, `self` |

### `srs/test_model.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 37 | `SrsModelTests` | 型 / 公開候補 | 静的同名なし | `AttributeError`, `Direction`, `IndexError`, `Position`, `SectorDescriptor`, `SectorType`, `SrsActualMap`, `SrsBaseUpgrade`, `SrsCell`, `SrsCombatPhase`, `SrsCombatState`, `SrsCommand`, `SrsCommandResult`, `SrsEnemyReaction`, `SrsEnemyTier`, `SrsGameState`, `SrsKnownState`, `SrsModelError`, `SrsObjectState`, `SrsObjectType`, `SrsPersistentState`, `SrsPlayerAttackAction`, `SrsPlayerCombatState`, `SrsSalvageChoice`, `SrsTerrainType`, `SrsWeaponType`, `TypeError`, `actual_map`, `cell`, `command`, `create_enemy_combat_state`, `default_weapon_profiles`, `descriptor`, `empty`, `enemy`, `expectations`, `expected`, `frozenset`, `occupied`, `player`, `position`, `resource_cache`, `result`, `self`, `state`, `tier`, `unittest`, `validate_sector_descriptor`, `validate_sector_spawn_geometry`, `weapons` |
| 38 | `SrsModelTests.test_direction_enum_round_trip` | メソッド / 公開候補 | 静的同名なし | `Direction`, `self` |
| 41 | `SrsModelTests.test_sector_type_enum_round_trip` | メソッド / 公開候補 | 静的同名なし | `SectorType`, `self` |
| 44 | `SrsModelTests.test_position_equality` | メソッド / 公開候補 | 静的同名なし | `Position`, `self` |
| 47 | `SrsModelTests.test_actual_map_contains` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsActualMap`, `SrsCell`, `SrsTerrainType`, `actual_map`, `self` |
| 59 | `SrsModelTests.test_actual_map_cell_at` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsActualMap`, `SrsCell`, `SrsTerrainType`, `actual_map`, `cell`, `self` |
| 64 | `SrsModelTests.test_actual_map_cell_at_rejects_out_of_bounds` | メソッド / 公開候補 | 静的同名なし | `IndexError`, `Position`, `SrsActualMap`, `SrsCell`, `SrsTerrainType`, `actual_map`, `self` |
| 69 | `SrsModelTests.test_sector_descriptor_rift_requires_blocked_edges` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsModelError`, `descriptor`, `frozenset`, `self`, `validate_sector_descriptor` |
| 82 | `SrsModelTests.test_sector_descriptor_non_rift_accepts_blocked_edges` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `descriptor`, `frozenset`, `validate_sector_descriptor` |
| 94 | `SrsModelTests.test_sector_descriptor_spawn_on_rift_is_rejected` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsModelError`, `descriptor`, `frozenset`, `self`, `validate_sector_spawn_geometry` |
| 107 | `SrsModelTests.test_game_state_freezes_objects_mapping` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsActualMap`, `SrsCell`, `SrsGameState`, `SrsKnownState`, `SrsObjectState`, `SrsObjectType`, `SrsPersistentState`, `SrsTerrainType`, `TypeError`, `frozenset`, `position`, `self`, `state` |
| 152 | `SrsModelTests.test_game_state_rejects_object_key_mismatch` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsActualMap`, `SrsCell`, `SrsGameState`, `SrsKnownState`, `SrsModelError`, `SrsObjectState`, `SrsObjectType`, `SrsPersistentState`, `SrsTerrainType`, `frozenset`, `self` |
| 190 | `SrsModelTests.test_game_state_rejects_map_object_mismatch` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsActualMap`, `SrsCell`, `SrsGameState`, `SrsKnownState`, `SrsModelError`, `SrsPersistentState`, `SrsTerrainType`, `frozenset`, `self` |
| 222 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | メソッド / 公開候補 | 静的同名なし | `SrsPlayerCombatState`, `player`, `self` |
| 239 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | メソッド / 公開候補 | 静的同名なし | `SrsWeaponType`, `default_weapon_profiles`, `self`, `weapons` |
| 251 | `SrsModelTests.test_create_enemy_combat_state_uses_tier_fixed_values` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsEnemyTier`, `create_enemy_combat_state`, `enemy`, `expectations`, `expected`, `self`, `tier` |
| 268 | `SrsModelTests.test_combat_state_enemy_presence_reflects_enemy_list` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatState`, `SrsEnemyTier`, `create_enemy_combat_state`, `empty`, `enemy`, `occupied`, `self` |
| 281 | `SrsModelTests.test_game_state_rejects_out_of_bounds_combat_enemy` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsActualMap`, `SrsCell`, `SrsCombatPhase`, `SrsCombatState`, `SrsEnemyTier`, `SrsGameState`, `SrsKnownState`, `SrsModelError`, `SrsPersistentState`, `SrsTerrainType`, `create_enemy_combat_state`, `enemy`, `frozenset`, `self` |
| 324 | `SrsModelTests.test_object_state_freezes_metadata` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectState`, `SrsObjectType`, `TypeError`, `resource_cache`, `self` |
| 336 | `SrsModelTests.test_known_state_freezes_known_cells` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCell`, `SrsKnownState`, `SrsTerrainType`, `TypeError`, `self`, `state` |
| 345 | `SrsModelTests.test_known_state_freezes_visited_cells` | メソッド / 公開候補 | 静的同名なし | `AttributeError`, `Position`, `SrsKnownState`, `self`, `state` |
| 351 | `SrsModelTests.test_known_state_rejects_known_cell_outside_discovered_cells` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCell`, `SrsKnownState`, `SrsModelError`, `SrsTerrainType`, `self` |
| 358 | `SrsModelTests.test_srs_command_rejects_empty_move_route` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `SrsModelError`, `self` |
| 362 | `SrsModelTests.test_srs_command_rejects_move_to_without_target` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `SrsModelError`, `self` |
| 366 | `SrsModelTests.test_srs_command_rejects_interact_without_target_object_id` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `SrsModelError`, `self` |
| 370 | `SrsModelTests.test_srs_command_rejects_warp_exit_without_exit_direction` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `SrsModelError`, `self` |
| 374 | `SrsModelTests.test_srs_command_normalizes_route_to_tuple` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `command`, `self` |
| 378 | `SrsModelTests.test_srs_command_normalizes_exit_direction` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SrsCommand`, `command`, `self` |
| 382 | `SrsModelTests.test_srs_command_normalizes_combat_action_fields` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `SrsEnemyReaction`, `SrsPlayerAttackAction`, `SrsWeaponType`, `command`, `self` |
| 394 | `SrsModelTests.test_srs_command_normalizes_reward_choice_fields` | メソッド / 公開候補 | 静的同名なし | `SrsBaseUpgrade`, `SrsCommand`, `SrsSalvageChoice`, `command`, `self` |
| 405 | `SrsModelTests.test_srs_command_rejects_attack_without_weapon` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `SrsModelError`, `self` |
| 409 | `SrsModelTests.test_srs_command_rejects_combat_fields_for_non_combat_command` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsModelError`, `self` |
| 413 | `SrsModelTests.test_srs_command_rejects_salvage_choice_for_non_reward_command` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCommand`, `SrsModelError`, `self` |
| 417 | `SrsModelTests.test_srs_command_rejects_base_upgrade_choice_for_non_interact` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `SrsModelError`, `self` |
| 421 | `SrsModelTests.test_player_combat_state_allows_zero_durability` | メソッド / 公開候補 | 静的同名なし | `SrsPlayerCombatState`, `player`, `self` |
| 426 | `SrsModelTests.test_srs_command_rejects_invalid_exit_direction` | メソッド / 公開候補 | 静的同名なし | `SrsCommand`, `SrsModelError`, `self` |
| 432 | `SrsModelTests.test_srs_command_result_freezes_events` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsActualMap`, `SrsCell`, `SrsCommandResult`, `SrsGameState`, `SrsKnownState`, `SrsPersistentState`, `SrsTerrainType`, `frozenset`, `result`, `self`, `state` |

### `srs/test_observation.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 35 | `REPO_ROOT` | 代入・定数候補 / 公開候補 | `archive/evaluation/srs/evaluate_policies.py`, `archive/evaluation/srs/validate_phase2_results.py`, `integrated_play.py`, `replay_phase1_reference.py`, `srs/run_fixture.py`, `srs/test_contracts.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_generate.py` | 未判定 |
| 38 | `make_state` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_display.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py` | `Direction`, `EDGE_POSITIONS`, `REPO_ROOT`, `SectorDescriptor`, `SectorType`, `SrsGameState`, `blocked_edges`, `contracts`, `create_sector`, `descriptor`, `entry_edge`, `frozenset`, `int`, `load_default_contracts`, `sector_seed`, `sector_type` |
| 58 | `replace_cell_terrain` | 関数 / 公開候補 | `srs/test_encounter.py`, `srs/test_engine_combat.py`, `srs/test_engine_movement.py`, `srs/test_evaluate_policies.py`, `srs/test_integrated_combat.py`, `srs/test_integrated_combat_payload.py`, `srs/test_integrated_combat_reactions.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_hud.py` | `Position`, `SrsActualMap`, `SrsCell`, `SrsGameState`, `SrsTerrainType`, `actual_map`, `current`, `list`, `position`, `row`, `rows`, `state`, `terrain`, `tuple` |
| 89 | `SrsObservationTests` | 型 / 公開候補 | 静的同名なし | `Direction`, `INTERACT_ACCEPTED`, `Position`, `REPO_ROOT`, `SectorDescriptor`, `SectorType`, `SrsCommand`, `SrsModelError`, `SrsObjectType`, `SrsTerrainType`, `ValueError`, `actual_map`, `apply_srs_command`, `area`, `base_persistent`, `base_state`, `cases`, `changed_map`, `changes`, `classmethod`, `cls`, `create_sector`, `descriptor`, `dict`, `error`, `first`, `frozenset`, `invalid_map`, `known_cell_at`, `len`, `list`, `load_default_contracts`, `make_state`, `missing_flags`, `moved`, `name`, `next`, `object_id`, `object_state`, `objects`, `observation_area`, `observation_size_for_terrain`, `original`, `persistent`, `pos`, `position`, `replace`, `replace_cell_terrain`, `resource_cache_id`, `resource_persistent`, `resource_state`, `restore_srs_state`, `restored`, `restored_base`, `restored_resource`, `result`, `reveal_full_observation`, `reveal_observation`, `revealed`, `row`, `rows`, `salvage_id`, `second`, `sector_type`, `self`, `snapshot`, `snapshot_srs_state`, `star`, `state`, `station_id`, `station_state`, `target`, `tuple`, `unittest`, `value`, `values`, `with_cell` |
| 91 | `SrsObservationTests.setUpClass` | メソッド / 公開候補 | 静的同名なし | `REPO_ROOT`, `classmethod`, `cls`, `load_default_contracts` |
| 94 | `SrsObservationTests.test_observation_size_for_floor_is_5` | メソッド / 公開候補 | 静的同名なし | `SrsTerrainType`, `observation_size_for_terrain`, `self` |
| 100 | `SrsObservationTests.test_observation_size_for_nebula_is_3` | メソッド / 公開候補 | 静的同名なし | `SrsTerrainType`, `observation_size_for_terrain`, `self` |
| 106 | `SrsObservationTests.test_observation_area_clips_at_map_edge` | メソッド / 公開候補 | 静的同名なし | `Position`, `area`, `len`, `make_state`, `observation_area`, `self`, `state` |
| 116 | `SrsObservationTests.test_observation_area_rejects_out_of_bounds_center` | メソッド / 公開候補 | 静的同名なし | `Position`, `ValueError`, `make_state`, `observation_area`, `self`, `state` |
| 122 | `SrsObservationTests.test_full_observation_reveals_all_cells` | メソッド / 公開候補 | 静的同名なし | `frozenset`, `len`, `make_state`, `reveal_full_observation`, `revealed`, `self`, `state` |
| 132 | `SrsObservationTests.test_local_movement_floor_reveals_5x5` | メソッド / 公開候補 | 静的同名なし | `Position`, `len`, `make_state`, `reveal_observation`, `revealed`, `self`, `state` |
| 145 | `SrsObservationTests.test_local_movement_nebula_reveals_3x3` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsTerrainType`, `len`, `make_state`, `replace_cell_terrain`, `reveal_observation`, `revealed`, `self`, `state` |
| 157 | `SrsObservationTests.test_known_map_is_cumulative` | メソッド / 公開候補 | 静的同名なし | `Position`, `first`, `len`, `make_state`, `reveal_observation`, `second`, `self`, `state` |
| 175 | `SrsObservationTests.test_reveal_observation_marks_center_visited` | メソッド / 公開候補 | 静的同名なし | `Position`, `frozenset`, `make_state`, `reveal_observation`, `revealed`, `self`, `state` |
| 186 | `SrsObservationTests.test_rejected_command_does_not_reveal_when_observation_not_called` | メソッド / 公開候補 | 静的同名なし | `frozenset`, `make_state`, `self`, `state` |
| 192 | `SrsObservationTests.test_first_blocked_cell_collision_does_not_reveal_when_observation_not_called` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SectorType`, `frozenset`, `make_state`, `self`, `state` |
| 202 | `SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell` | メソッド / 公開候補 | 静的同名なし | `Position`, `known_cell_at`, `make_state`, `self`, `state` |
| 207 | `SrsObservationTests.test_known_cell_at_returns_known_cell_for_seen_cell` | メソッド / 公開候補 | 静的同名なし | `Position`, `known_cell_at`, `make_state`, `reveal_observation`, `self`, `state` |
| 219 | `SrsObservationTests.test_snapshot_srs_state_uses_known_discovered_cells` | メソッド / 公開候補 | 静的同名なし | `Position`, `make_state`, `reveal_observation`, `self`, `snapshot`, `snapshot_srs_state`, `state` |
| 230 | `SrsObservationTests.test_restore_srs_state_restores_discovered_cells_and_known_cells` | メソッド / 公開候補 | 静的同名なし | `Position`, `dict`, `make_state`, `original`, `persistent`, `restore_srs_state`, `restored`, `reveal_observation`, `self`, `snapshot_srs_state` |
| 250 | `SrsObservationTests.test_mixed_profile_restore_and_unseen_barrier` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorType`, `SrsModelError`, `SrsTerrainType`, `dict`, `frozenset`, `invalid_map`, `known_cell_at`, `list`, `make_state`, `persistent`, `position`, `replace`, `restore_srs_state`, `restored`, `reveal_observation`, `row`, `rows`, `sector_type`, `self`, `snapshot_srs_state`, `state`, `tuple` |
| 282 | `SrsObservationTests.test_restore_rejects_legacy_schema_and_mismatched_generation_metadata` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorType`, `SrsModelError`, `changes`, `frozenset`, `make_state`, `name`, `replace`, `restore_srs_state`, `self`, `state`, `value` |
| 301 | `SrsObservationTests.test_restore_rejects_actual_map_and_warp_metadata_mismatches` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsModelError`, `SrsTerrainType`, `actual_map`, `cases`, `changes`, `create_sector`, `descriptor`, `frozenset`, `list`, `persistent`, `position`, `replace`, `restore_srs_state`, `row`, `rows`, `self`, `state`, `tuple`, `with_cell` |
| 328 | `SrsObservationTests.test_restore_requires_allowed_flags_board_passability_and_warp_clusters` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorDescriptor`, `SectorType`, `SrsModelError`, `SrsTerrainType`, `actual_map`, `cases`, `changed_map`, `changes`, `create_sector`, `descriptor`, `dict`, `error`, `frozenset`, `list`, `missing_flags`, `moved`, `objects`, `persistent`, `pos`, `position`, `replace`, `restore_srs_state`, `row`, `rows`, `self`, `star`, `state`, `target`, `tuple`, `values` |
| 357 | `SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells` | メソッド / 公開候補 | 静的同名なし | `Position`, `frozenset`, `make_state`, `original`, `persistent`, `restore_srs_state`, `restored`, `reveal_observation`, `self`, `snapshot_srs_state` |
| 378 | `SrsObservationTests.test_restore_srs_state_applies_persistent_consumed_and_activated_flags` | メソッド / 公開候補 | 静的同名なし | `SectorType`, `SrsObjectType`, `base_persistent`, `base_state`, `frozenset`, `make_state`, `next`, `object_id`, `object_state`, `replace`, `resource_cache_id`, `resource_persistent`, `resource_state`, `restore_srs_state`, `restored_base`, `restored_resource`, `self`, `station_id` |
| 417 | `SrsObservationTests.test_snapshot_after_warp_exit_keeps_existing_persistent_fields` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorType`, `SrsCommand`, `apply_srs_command`, `dict`, `frozenset`, `make_state`, `replace`, `result`, `reveal_observation`, `self`, `snapshot`, `snapshot_srs_state`, `state` |
| 447 | `SrsObservationTests.test_revisit_restores_consumed_resource_cache` | メソッド / 公開候補 | 静的同名なし | `SectorType`, `SrsObjectType`, `frozenset`, `make_state`, `next`, `object_id`, `object_state`, `original`, `persistent`, `replace`, `resource_cache_id`, `restore_srs_state`, `restored`, `self` |
| 469 | `SrsObservationTests.test_revisit_restores_consumed_salvage` | メソッド / 公開候補 | 静的同名なし | `SectorType`, `SrsObjectType`, `frozenset`, `make_state`, `next`, `object_id`, `object_state`, `original`, `persistent`, `replace`, `restore_srs_state`, `restored`, `salvage_id`, `self` |
| 491 | `SrsObservationTests.test_revisit_restores_activated_station_but_keeps_reusable_behavior` | メソッド / 公開候補 | 静的同名なし | `INTERACT_ACCEPTED`, `Position`, `SectorType`, `SrsCommand`, `SrsObjectType`, `apply_srs_command`, `frozenset`, `make_state`, `next`, `object_id`, `object_state`, `original`, `persistent`, `replace`, `restore_srs_state`, `restored`, `result`, `self`, `station_id`, `station_state` |
| 521 | `SrsObservationTests.test_revisit_resets_turn_and_fuel` | メソッド / 公開候補 | 静的同名なし | `SectorType`, `make_state`, `original`, `persistent`, `replace`, `restore_srs_state`, `restored`, `self`, `snapshot_srs_state` |

### `srs/test_render.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 28 | `SrsRenderTests` | 型 / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsCell`, `SrsCombatState`, `SrsEnemyTier`, `SrsObjectType`, `SrsTerrainType`, `cases`, `consumed`, `create_enemy_combat_state`, `current`, `display_x`, `display_y`, `enemy`, `enemy_1`, `enemy_2`, `enemy_id`, `enumerate`, `expected_srs_display_snapshot`, `first_display_x`, `first_display_y`, `from_display_position`, `frozenset`, `height`, `index`, `int`, `len`, `line`, `lines`, `list`, `make_srs_display_snapshot_state`, `make_state`, `object_id`, `object_type`, `ordered_positions`, `place_object`, `position`, `positions`, `range`, `render_display_map`, `render_known_map`, `render_known_map_spaced`, `render_row_for_internal_y`, `rendered`, `replace`, `replace_cell_terrain`, `reveal_positions`, `row`, `rows`, `second_display_x`, `second_display_y`, `self`, `state`, `str`, `terrain`, `to_display_position`, `tuple`, `unittest`, `warp_flags`, `x`, `y` |
| 29 | `SrsRenderTests._row_for_internal_y` | メソッド / private候補 | `srs/test_run_manual_eval.py` | `height`, `int`, `render_row_for_internal_y`, `y` |
| 32 | `SrsRenderTests._replace_cell` | メソッド / private候補 | 静的同名なし | `Direction`, `Position`, `SrsCell`, `SrsTerrainType`, `current`, `frozenset`, `list`, `object_id`, `position`, `replace`, `row`, `rows`, `state`, `str`, `terrain`, `tuple`, `warp_flags` |
| 57 | `SrsRenderTests._display_row` | メソッド / private候補 | 静的同名なし | `display_y`, `int`, `rendered`, `str` |
| 60 | `SrsRenderTests._display_symbols` | メソッド / private候補 | 静的同名なし | `display_y`, `int`, `list`, `rendered`, `self`, `str` |
| 63 | `SrsRenderTests._display_cell` | メソッド / private候補 | 静的同名なし | `display_x`, `display_y`, `int`, `rendered`, `self`, `str` |
| 66 | `SrsRenderTests._with_enemy` | メソッド / private候補 | 静的同名なし | `Position`, `SrsCombatState`, `SrsEnemyTier`, `create_enemy_combat_state`, `enemy`, `enemy_id`, `position`, `replace`, `state`, `str` |
| 80 | `SrsRenderTests._build_baseline_snapshot_state` | メソッド / private候補 | 静的同名なし | `make_srs_display_snapshot_state` |
| 83 | `SrsRenderTests.test_known_render_unknown_cells_are_question_marks` | メソッド / 公開候補 | 静的同名なし | `make_state`, `render_known_map`, `rendered`, `self` |
| 88 | `SrsRenderTests.test_known_render_does_not_leak_actual_terrain` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsTerrainType`, `make_state`, `render_known_map`, `rendered`, `replace_cell_terrain`, `self`, `state` |
| 96 | `SrsRenderTests.test_known_render_player_overrides_cell_symbol` | メソッド / 公開候補 | 静的同名なし | `Position`, `make_state`, `render_known_map`, `rendered`, `reveal_positions`, `self`, `state` |
| 103 | `SrsRenderTests.test_known_render_object_symbols` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `make_state`, `place_object`, `render_known_map`, `rendered`, `reveal_positions`, `row`, `self`, `state` |
| 121 | `SrsRenderTests.test_known_render_consumed_resource_cache_lowercase` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `make_state`, `place_object`, `render_known_map`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 136 | `SrsRenderTests.test_known_render_consumed_salvage_lowercase` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `make_state`, `place_object`, `render_known_map`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 151 | `SrsRenderTests.test_known_render_warp_symbols` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `frozenset`, `make_state`, `render_known_map`, `rendered`, `reveal_positions`, `self`, `state` |
| 159 | `SrsRenderTests.test_render_top_row_is_internal_north_row` | メソッド / 公開候補 | 静的同名なし | `Position`, `lines`, `make_state`, `render_known_map`, `rendered`, `reveal_positions`, `self`, `state` |
| 168 | `SrsRenderTests.test_render_bottom_row_is_internal_south_row` | メソッド / 公開候補 | 静的同名なし | `Position`, `lines`, `make_state`, `render_known_map`, `rendered`, `reveal_positions`, `self`, `state` |
| 177 | `SrsRenderTests.test_display_position_converts_internal_zero_origin_to_display_one_origin` | メソッド / 公開候補 | 静的同名なし | `Position`, `self`, `to_display_position` |
| 181 | `SrsRenderTests.test_from_display_position_converts_display_one_origin_to_internal_zero_origin` | メソッド / 公開候補 | 静的同名なし | `Position`, `from_display_position`, `self` |
| 185 | `SrsRenderTests.test_warp_points_have_expected_display_coordinates` | メソッド / 公開候補 | 静的同名なし | `Position`, `self`, `to_display_position` |
| 191 | `SrsRenderTests.test_known_render_row_widths_are_stable` | メソッド / 公開候補 | 静的同名なし | `Position`, `len`, `make_state`, `range`, `render_known_map`, `rendered`, `reveal_positions`, `row`, `self`, `state`, `x`, `y` |
| 198 | `SrsRenderTests.test_spaced_known_render_inserts_single_spaces_between_cells` | メソッド / 公開候補 | 静的同名なし | `Position`, `len`, `lines`, `make_state`, `range`, `render_known_map_spaced`, `rendered`, `reveal_positions`, `row`, `self`, `state`, `x` |
| 208 | `SrsRenderTests.test_display_map_shape_uses_axis_labels_and_blank_separator` | メソッド / 公開候補 | 静的同名なし | `len`, `line`, `lines`, `make_state`, `range`, `render_display_map`, `rendered`, `self`, `str`, `y` |
| 217 | `SrsRenderTests.test_display_map_uses_display_coordinate_row_order` | メソッド / 公開候補 | 静的同名なし | `Position`, `from_display_position`, `make_state`, `render_display_map`, `rendered`, `reveal_positions`, `self`, `state`, `to_display_position` |
| 227 | `SrsRenderTests.test_display_map_player_uses_at_mark_at_display_coordinate` | メソッド / 公開候補 | 静的同名なし | `Position`, `make_state`, `render_display_map`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 235 | `SrsRenderTests.test_display_map_enemy_overlay_uses_e1_for_known_cell` | メソッド / 公開候補 | 静的同名なし | `Position`, `make_state`, `render_display_map`, `rendered`, `reveal_positions`, `self`, `state` |
| 243 | `SrsRenderTests.test_display_map_multiple_enemies_use_stable_target_ids` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsCombatState`, `SrsEnemyTier`, `create_enemy_combat_state`, `enemy`, `enemy_1`, `enemy_2`, `first_display_x`, `first_display_y`, `make_state`, `ordered_positions`, `render_display_map`, `rendered`, `replace`, `reveal_positions`, `second_display_x`, `second_display_y`, `self`, `state`, `to_display_position` |
| 272 | `SrsRenderTests.test_display_map_hides_enemy_on_unknown_cell` | メソッド / 公開候補 | 静的同名なし | `Position`, `make_state`, `render_display_map`, `rendered`, `self`, `state` |
| 279 | `SrsRenderTests.test_display_map_overlay_priority_player_over_enemy` | メソッド / 公開候補 | 静的同名なし | `Position`, `make_state`, `render_display_map`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 288 | `SrsRenderTests.test_display_map_overlay_priority_enemy_over_object_warp_and_terrain` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsObjectType`, `SrsTerrainType`, `frozenset`, `make_state`, `place_object`, `render_display_map`, `rendered`, `replace_cell_terrain`, `reveal_positions`, `self`, `state` |
| 299 | `SrsRenderTests.test_display_map_object_symbols_follow_contract` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `consumed`, `enumerate`, `index`, `make_state`, `object_id`, `object_type`, `place_object`, `position`, `positions`, `render_display_map`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 330 | `SrsRenderTests.test_display_map_warp_symbols_follow_contract` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `cases`, `frozenset`, `make_state`, `position`, `render_display_map`, `rendered`, `reveal_positions`, `self`, `state`, `warp_flags` |
| 350 | `SrsRenderTests.test_display_map_impassable_terrain_uses_hash` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsTerrainType`, `frozenset`, `make_state`, `render_display_map`, `rendered`, `reveal_positions`, `self`, `state` |
| 359 | `SrsRenderTests.test_display_map_keeps_unknown_cell_secrecy_for_terrain_object_enemy_and_warp` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsObjectType`, `SrsTerrainType`, `frozenset`, `make_state`, `place_object`, `render_display_map`, `rendered`, `replace_cell_terrain`, `self`, `state` |
| 372 | `SrsRenderTests.test_display_map_uses_fixed_width_tokens_when_combat_targets_exist` | メソッド / 公開候補 | 静的同名なし | `Position`, `lines`, `make_state`, `render_display_map`, `rendered`, `reveal_positions`, `self`, `state` |
| 382 | `SrsRenderTests.test_display_map_snapshot_matches_issue_baseline_shape` | メソッド / 公開候補 | 静的同名なし | `expected_srs_display_snapshot`, `render_display_map`, `rendered`, `self` |

### `srs/test_run_manual_eval.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 22 | `SrsRunManualEvalTests` | 型 / 公開候補 | 静的同名なし | `Direction`, `Path`, `Position`, `SrsObjectType`, `SrsTerrainType`, `__file__`, `_compact_hud_text`, `_event_summary_lines`, `_player_cell_text`, `_print_case`, `_render_known_map_spaced_for_manual_eval`, `event_index`, `fixture_name`, `height`, `hud_index`, `int`, `io`, `lines`, `list`, `make_state`, `map_index`, `place_object`, `player_index`, `range`, `redirect_stdout`, `render_row_for_internal_y`, `rendered`, `replace`, `replace_cell_terrain`, `result`, `reveal_positions`, `run_fixture`, `self`, `state`, `stdout`, `str`, `text`, `unittest`, `x`, `y` |
| 23 | `SrsRunManualEvalTests._row_for_internal_y` | メソッド / private候補 | `srs/test_render.py` | `height`, `int`, `render_row_for_internal_y`, `y` |
| 26 | `SrsRunManualEvalTests._summary_lines_for_fixture` | メソッド / private候補 | 静的同名なし | `Path`, `__file__`, `_event_summary_lines`, `fixture_name`, `list`, `result`, `run_fixture`, `str` |
| 30 | `SrsRunManualEvalTests.test_manual_eval_render_keeps_player_on_floor_cell` | メソッド / 公開候補 | 静的同名なし | `Position`, `_render_known_map_spaced_for_manual_eval`, `make_state`, `range`, `rendered`, `replace`, `reveal_positions`, `self`, `state`, `x` |
| 40 | `SrsRunManualEvalTests.test_manual_eval_render_shows_player_beside_warp_symbol` | メソッド / 公開候補 | 静的同名なし | `Position`, `_render_known_map_spaced_for_manual_eval`, `make_state`, `rendered`, `reveal_positions`, `self`, `state` |
| 47 | `SrsRunManualEvalTests.test_manual_eval_render_shows_player_beside_salvage_symbol` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `_render_known_map_spaced_for_manual_eval`, `make_state`, `place_object`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 63 | `SrsRunManualEvalTests.test_manual_eval_render_uses_left_space_at_right_edge` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `_render_known_map_spaced_for_manual_eval`, `make_state`, `rendered`, `reveal_positions`, `self`, `state` |
| 70 | `SrsRunManualEvalTests.test_player_cell_text_includes_object_and_warp_details` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsObjectType`, `SrsTerrainType`, `_player_cell_text`, `make_state`, `place_object`, `replace`, `replace_cell_terrain`, `reveal_positions`, `self`, `state`, `text` |
| 89 | `SrsRunManualEvalTests.test_event_summary_positions_use_display_coordinates` | メソッド / 公開候補 | 静的同名なし | `lines`, `self` |
| 95 | `SrsRunManualEvalTests.test_event_summary_resource_cache_includes_fuel_and_consumed_state` | メソッド / 公開候補 | 静的同名なし | `lines`, `self` |
| 106 | `SrsRunManualEvalTests.test_manual_eval_resource_cache_fixture_keeps_target_area_visible` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `_player_cell_text`, `_render_known_map_spaced_for_manual_eval`, `result`, `run_fixture`, `self` |
| 118 | `SrsRunManualEvalTests.test_event_summary_station_includes_refuel_and_activation` | メソッド / 公開候補 | 静的同名なし | `lines`, `self` |
| 129 | `SrsRunManualEvalTests.test_event_summary_salvage_reports_reward_and_consumed` | メソッド / 公開候補 | 静的同名なし | `lines`, `self` |
| 140 | `SrsRunManualEvalTests.test_event_summary_revisit_resource_reject_mentions_consumed_object` | メソッド / 公開候補 | 静的同名なし | `lines`, `self` |
| 148 | `SrsRunManualEvalTests.test_manual_eval_revisit_resource_fixture_shows_consumed_player_cell` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `_player_cell_text`, `result`, `run_fixture`, `self` |
| 156 | `SrsRunManualEvalTests.test_compact_hud_uses_display_coordinates_without_internal_debug` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `_compact_hud_text`, `rendered`, `result`, `run_fixture`, `self` |
| 166 | `SrsRunManualEvalTests.test_print_case_includes_compact_hud_section_and_keeps_existing_sections` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `_print_case`, `io`, `redirect_stdout`, `rendered`, `result`, `run_fixture`, `self`, `stdout` |
| 179 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `_print_case`, `event_index`, `hud_index`, `io`, `map_index`, `player_index`, `redirect_stdout`, `rendered`, `result`, `run_fixture`, `self`, `stdout` |

### `srs/test_sector_exit_contract.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 15 | `SectorExitContractTests` | 型 / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorType`, `SrsModelError`, `a`, `allowed`, `assignments`, `board`, `d`, `dict`, `direction`, `edge_positions`, `frozenset`, `groups`, `i`, `j`, `kwargs`, `len`, `position`, `positions`, `product`, `range`, `rift`, `sector_type`, `self`, `tuple`, `unittest`, `validate_sector_exit_directions`, `validate_sector_spawn_geometry`, `zip` |
| 16 | `SectorExitContractTests.test_all_direction_partitions` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SectorType`, `SrsModelError`, `a`, `allowed`, `assignments`, `board`, `d`, `dict`, `frozenset`, `groups`, `i`, `kwargs`, `len`, `product`, `range`, `rift`, `sector_type`, `self`, `tuple`, `validate_sector_exit_directions`, `zip` |
| 38 | `SectorExitContractTests.test_every_pair_of_groups_rejects_overlap` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SectorType`, `SrsModelError`, `frozenset`, `groups`, `i`, `j`, `self`, `validate_sector_exit_directions` |
| 52 | `SectorExitContractTests.test_missing_direction_rejected` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SectorType`, `SrsModelError`, `frozenset`, `self`, `validate_sector_exit_directions` |
| 61 | `SectorExitContractTests.test_raw_string_rejected_at_model_boundary` | メソッド / 公開候補 | 静的同名なし | `Direction`, `SectorType`, `SrsModelError`, `frozenset`, `self`, `validate_sector_exit_directions` |
| 70 | `SectorExitContractTests.test_start_at_board_corner_and_interior_are_valid` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SectorType`, `frozenset`, `position`, `self`, `validate_sector_exit_directions`, `validate_sector_spawn_geometry` |
| 84 | `SectorExitContractTests.test_spawn_on_rift_edge_including_corner_rejected` | メソッド / 公開候補 | 静的同名なし | `Direction`, `Position`, `SrsModelError`, `direction`, `edge_positions`, `frozenset`, `position`, `positions`, `self`, `validate_sector_spawn_geometry` |
| 104 | `SectorExitContractTests.test_out_of_bounds_spawn_rejected` | メソッド / 公開候補 | 静的同名なし | `Position`, `SrsModelError`, `frozenset`, `position`, `self`, `validate_sector_spawn_geometry` |

### `srs/test_validate_phase2_results.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 12 | `Phase2ReferenceValidationTests` | 型 / 公開候補 | 静的同名なし | `Path`, `__file__`, `case`, `json`, `pattern`, `result`, `self`, `source`, `str`, `subprocess`, `summary`, `tempfile`, `unittest`, `validator` |
| 13 | `Phase2ReferenceValidationTests.setUp` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `case`, `json`, `self`, `source`, `str`, `tempfile` |
| 26 | `Phase2ReferenceValidationTests.tearDown` | メソッド / 公開候補 | 静的同名なし | `self` |
| 29 | `Phase2ReferenceValidationTests.write` | メソッド / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py`, `srs/run_manual_eval.py`, `srs/test_validate_phase2_srs_generation.py`, `srs/test_validate_phase2_srs_movement.py` | `json`, `self` |
| 32 | `Phase2ReferenceValidationTests.assert_invalid` | メソッド / 公開候補 | `srs/test_validate_phase2_srs_movement.py` | `pattern`, `self`, `str`, `validator` |
| 37 | `Phase2ReferenceValidationTests.test_valid_reference_is_accepted` | メソッド / 公開候補 | 静的同名なし | `self`, `summary`, `validator` |
| 41 | `Phase2ReferenceValidationTests.test_missing_required_case_is_rejected` | メソッド / 公開候補 | 静的同名なし | `case`, `self` |
| 45 | `Phase2ReferenceValidationTests.test_missing_fixture_file_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 49 | `Phase2ReferenceValidationTests.test_final_expect_unknown_field_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 53 | `Phase2ReferenceValidationTests.test_nebula_discovered_count_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `case`, `self` |
| 60 | `Phase2ReferenceValidationTests.test_turn_only_vs_shared_fuel_delta_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 64 | `Phase2ReferenceValidationTests.test_cli_reports_ok_for_valid_reference` | メソッド / 公開候補 | 静的同名なし | `result`, `self`, `subprocess` |
| 79 | `Phase2ReferenceValidationTests.test_cli_returns_nonzero_for_invalid_reference` | メソッド / 公開候補 | 静的同名なし | `result`, `self`, `str`, `subprocess` |

### `srs/test_validate_phase2_srs_generation.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 12 | `Phase2SrsGenerationValidationTests` | 型 / 公開候補 | 静的同名なし | `Path`, `__file__`, `json`, `normal`, `result`, `role`, `sector`, `self`, `source`, `str`, `subprocess`, `tempfile`, `unittest`, `validator`, `values` |
| 13 | `Phase2SrsGenerationValidationTests.setUp` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `json`, `self`, `source`, `tempfile` |
| 23 | `Phase2SrsGenerationValidationTests.tearDown` | メソッド / 公開候補 | 静的同名なし | `self` |
| 26 | `Phase2SrsGenerationValidationTests.write` | メソッド / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py`, `srs/run_manual_eval.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_movement.py` | `json`, `self` |
| 29 | `Phase2SrsGenerationValidationTests.test_valid_contract_is_accepted` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 32 | `Phase2SrsGenerationValidationTests.test_7x7_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 38 | `Phase2SrsGenerationValidationTests.test_legacy_name_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 44 | `Phase2SrsGenerationValidationTests.test_required_terrain_min_zero_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 50 | `Phase2SrsGenerationValidationTests.test_inverted_range_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 59 | `Phase2SrsGenerationValidationTests.test_special_terrain_limit_violation_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 65 | `Phase2SrsGenerationValidationTests.test_planet_count_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 74 | `Phase2SrsGenerationValidationTests.test_warp_distance_constraint_missing_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 80 | `Phase2SrsGenerationValidationTests.test_constraint_chebyshev_distance_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 86 | `Phase2SrsGenerationValidationTests.test_station_floor_reservation_radius_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 92 | `Phase2SrsGenerationValidationTests.test_resource_constraint_operator_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 98 | `Phase2SrsGenerationValidationTests.test_asteroid_constraint_divisor_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 106 | `Phase2SrsGenerationValidationTests.test_gravity_constraint_min_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 112 | `Phase2SrsGenerationValidationTests.test_missing_required_placement_constraint_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 118 | `Phase2SrsGenerationValidationTests.test_warp_point_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 124 | `Phase2SrsGenerationValidationTests.test_blocked_edge_warp_permission_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 132 | `Phase2SrsGenerationValidationTests.test_boundary_terrain_cannot_be_classified_by_profile` | メソッド / 公開候補 | 静的同名なし | `role`, `sector`, `self`, `validator`, `values` |
| 143 | `Phase2SrsGenerationValidationTests.test_unconditional_barrier_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 149 | `Phase2SrsGenerationValidationTests.test_rift_distortion_on_other_profile_is_rejected` | メソッド / 公開候補 | 静的同名なし | `normal`, `self`, `validator` |
| 157 | `Phase2SrsGenerationValidationTests.test_board_edge_warp_permission_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 163 | `Phase2SrsGenerationValidationTests.test_arrival_position_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 169 | `Phase2SrsGenerationValidationTests.test_retry_count_not_64_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 175 | `Phase2SrsGenerationValidationTests.test_seed_encoding_serialization_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 183 | `Phase2SrsGenerationValidationTests.test_seed_digest_byte_order_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 191 | `Phase2SrsGenerationValidationTests.test_attempt_seed_payload_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 199 | `Phase2SrsGenerationValidationTests.test_derived_seed_payload_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 209 | `Phase2SrsGenerationValidationTests.test_retry_seed_source_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 217 | `Phase2SrsGenerationValidationTests.test_fallback_enabled_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 223 | `Phase2SrsGenerationValidationTests.test_movement_rule_reference_missing_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 229 | `Phase2SrsGenerationValidationTests.test_generation_report_required_field_missing_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 237 | `Phase2SrsGenerationValidationTests.test_cli_returns_nonzero_and_error_for_invalid_contract` | メソッド / 公開候補 | 静的同名なし | `result`, `self`, `str`, `subprocess` |

### `srs/test_validate_phase2_srs_movement.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 12 | `Phase2SrsMovementValidationTests` | 型 / 公開候補 | 静的同名なし | `Path`, `__file__`, `json`, `pattern`, `result`, `self`, `source`, `str`, `subprocess`, `tempfile`, `unittest`, `validator` |
| 13 | `Phase2SrsMovementValidationTests.setUp` | メソッド / 公開候補 | 静的同名なし | `Path`, `__file__`, `json`, `self`, `source`, `tempfile` |
| 23 | `Phase2SrsMovementValidationTests.tearDown` | メソッド / 公開候補 | 静的同名なし | `self` |
| 26 | `Phase2SrsMovementValidationTests.write` | メソッド / 公開候補 | `archive/evaluation/phase1_lrs/play.py`, `integrated_play.py`, `srs/run_manual_eval.py`, `srs/test_validate_phase2_results.py`, `srs/test_validate_phase2_srs_generation.py` | `json`, `self` |
| 29 | `Phase2SrsMovementValidationTests.assert_invalid` | メソッド / 公開候補 | `srs/test_validate_phase2_results.py` | `pattern`, `self`, `str`, `validator` |
| 34 | `Phase2SrsMovementValidationTests.test_valid_contract_is_accepted` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 37 | `Phase2SrsMovementValidationTests.test_schema_version_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 41 | `Phase2SrsMovementValidationTests.test_legacy_wall_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 45 | `Phase2SrsMovementValidationTests.test_legacy_local_3x3_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 49 | `Phase2SrsMovementValidationTests.test_baseline_cost_mode_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 53 | `Phase2SrsMovementValidationTests.test_turn_only_fuel_consumption_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 57 | `Phase2SrsMovementValidationTests.test_raw_budget_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 61 | `Phase2SrsMovementValidationTests.test_rejected_command_turn_consumption_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 65 | `Phase2SrsMovementValidationTests.test_missing_movement_rule_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 69 | `Phase2SrsMovementValidationTests.test_movement_points_diagonal_allowed_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 73 | `Phase2SrsMovementValidationTests.test_movement_points_carryover_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 77 | `Phase2SrsMovementValidationTests.test_move_to_actual_map_access_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 81 | `Phase2SrsMovementValidationTests.test_vector_angle_origin_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 85 | `Phase2SrsMovementValidationTests.test_vector_path_resolution_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 89 | `Phase2SrsMovementValidationTests.test_thrust_direction_turning_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 93 | `Phase2SrsMovementValidationTests.test_stop_before_first_blocked_no_turn_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 97 | `Phase2SrsMovementValidationTests.test_collision_cell_cost_consumption_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 101 | `Phase2SrsMovementValidationTests.test_nebula_observation_size_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 105 | `Phase2SrsMovementValidationTests.test_resource_total_refuel_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 109 | `Phase2SrsMovementValidationTests.test_resource_zero_refuel_consumption_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 113 | `Phase2SrsMovementValidationTests.test_station_not_reusable_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 117 | `Phase2SrsMovementValidationTests.test_salvage_effect_not_deferred_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 121 | `Phase2SrsMovementValidationTests.test_warp_exit_no_turn_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 125 | `Phase2SrsMovementValidationTests.test_missing_log_event_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 129 | `Phase2SrsMovementValidationTests.test_missing_metric_is_rejected` | メソッド / 公開候補 | 静的同名なし | `self` |
| 133 | `Phase2SrsMovementValidationTests.test_cli_returns_nonzero_and_error_for_invalid_contract` | メソッド / 公開候補 | 静的同名なし | `result`, `self`, `str`, `subprocess` |
| 150 | `Phase2SrsMovementValidationTests.test_cli_reports_ok_for_valid_contract` | メソッド / 公開候補 | 静的同名なし | `result`, `self`, `subprocess` |

### `test_display.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 12 | `make_snapshot_state` | 関数 / 公開候補 | 静的同名なし | `engine`, `make_lrs_display_snapshot_state` |
| 16 | `DisplayTests` | 型 / 公開候補 | 静的同名なし | `actual_map`, `display`, `engine`, `expected_lrs_display_snapshot`, `filled_cells`, `hidden_edge`, `len`, `line`, `lines`, `list`, `make_actual_map`, `make_snapshot_state`, `make_state`, `open_edge`, `rendered`, `self`, `simulate`, `state`, `unittest` |
| 17 | `DisplayTests.test_empty_known_map_shape` | メソッド / 公開候補 | 静的同名なし | `display`, `filled_cells`, `len`, `line`, `lines`, `list`, `make_actual_map`, `make_state`, `rendered`, `self`, `state` |
| 29 | `DisplayTests.test_current_position_uses_at_mark` | メソッド / 公開候補 | 静的同名なし | `display`, `filled_cells`, `make_actual_map`, `make_state`, `rendered`, `self`, `state` |
| 37 | `DisplayTests.test_used_resource_uses_lowercase_r_only_when_known` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `display`, `filled_cells`, `make_actual_map`, `make_state`, `rendered`, `self`, `state` |
| 56 | `DisplayTests.test_vertical_known_rift_edge_is_rendered` | メソッド / 公開候補 | 静的同名なし | `display`, `make_snapshot_state`, `rendered`, `self`, `state` |
| 63 | `DisplayTests.test_horizontal_known_rift_edge_is_rendered` | メソッド / 公開候補 | 静的同名なし | `display`, `make_snapshot_state`, `rendered`, `self`, `state` |
| 70 | `DisplayTests.test_actual_but_unknown_rift_is_hidden` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `display`, `filled_cells`, `hidden_edge`, `make_actual_map`, `make_state`, `rendered`, `self`, `simulate`, `state` |
| 82 | `DisplayTests.test_known_open_route_is_not_rendered_as_blocker` | メソッド / 公開候補 | 静的同名なし | `display`, `engine`, `filled_cells`, `make_actual_map`, `make_state`, `open_edge`, `rendered`, `self`, `simulate`, `state` |
| 94 | `DisplayTests.test_snapshot_matches_border_light_baseline` | メソッド / 公開候補 | 静的同名なし | `display`, `expected_lrs_display_snapshot`, `make_snapshot_state`, `rendered`, `self`, `state` |

### `test_display_snapshot.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 14 | `DisplaySnapshotTests` | 型 / 公開候補 | 静的同名なし | `body_rows`, `display`, `expected_lrs_dense_rift_snapshot`, `expected_lrs_display_snapshot`, `len`, `line`, `make_lrs_dense_rift_snapshot_state`, `make_lrs_display_snapshot_state`, `rendered`, `row_six`, `self`, `unittest` |
| 15 | `DisplaySnapshotTests.test_lrs_display_snapshot_matches_1076_baseline` | メソッド / 公開候補 | 静的同名なし | `display`, `expected_lrs_display_snapshot`, `make_lrs_display_snapshot_state`, `rendered`, `self` |
| 20 | `DisplaySnapshotTests.test_lrs_dense_rift_snapshot_keeps_junctions_and_hides_unknown_rift` | メソッド / 公開候補 | 静的同名なし | `body_rows`, `display`, `expected_lrs_dense_rift_snapshot`, `len`, `line`, `make_lrs_dense_rift_snapshot_state`, `rendered`, `row_six`, `self` |

### `test_engine.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 9 | `filled_cells` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py`, `display_reference.py`, `test_display.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_hud.py`, `test_integrated_play.py`, `test_simulate.py` | `range`, `simulate`, `str`, `symbol`, `x`, `y` |
| 17 | `make_actual_map` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py`, `display_reference.py`, `test_display.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_hud.py`, `test_integrated_play.py` | `base_position`, `cells`, `dict`, `engine`, `map_cells`, `position`, `resource_positions`, `rift_edges`, `simulate`, `tuple` |
| 38 | `make_state` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py`, `srs/test_encounter.py`, `srs/test_encounter_balance.py`, `srs/test_engine_combat.py`, `srs/test_engine_interaction.py`, `srs/test_engine_movement.py`, `srs/test_engine_warp.py`, `srs/test_evaluate_policies.py`, `srs/test_fixtures.py`, `srs/test_integrated_combat.py`, `srs/test_observation.py`, `srs/test_render.py`, `srs/test_run_manual_eval.py`, `test_display.py`, `test_evaluate_policies.py`, `test_event_format.py` | `actual_map`, `base_refuel_count`, `base_visit_count`, `dict`, `effective_seed`, `effective_settings`, `engine`, `int`, `known_cells`, `known_routes`, `last_supply_source`, `list`, `path`, `player_position`, `remaining_fuel`, `requested_seed`, `reroll_count`, `resource_refuel_count`, `resource_visit_count`, `set`, `settings`, `simulate`, `state`, `str`, `turn_count`, `used_resource_positions`, `visited_cells` |
| 92 | `start_neighborhood_known_cells` | 関数 / 公開候補 | `test_evaluate_policies.py` | `actual_map`, `dict`, `engine`, `simulate`, `str` |
| 104 | `CreateGameTests` | 型 / 公開候補 | 静的同名なし | `ValueError`, `actual_map`, `cells`, `ctx`, `custom_map`, `effective_seed`, `engine`, `filled_cells`, `galactic_map`, `generated`, `make_actual_map`, `patch`, `range`, `reachable`, `reroll_count`, `seed`, `self`, `simulate`, `state`, `unittest`, `unreachable` |
| 105 | `CreateGameTests.test_game_settings_rejects_initial_fuel_above_max_fuel` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `engine`, `self` |
| 109 | `CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` | メソッド / 公開候補 | 静的同名なし | `custom_map`, `engine`, `filled_cells`, `make_actual_map`, `patch`, `self`, `simulate`, `state` |
| 147 | `CreateGameTests.test_create_game_from_actual_map_reveals_start_neighborhood_and_goal` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `engine`, `filled_cells`, `make_actual_map`, `self`, `state` |
| 171 | `CreateGameTests.test_create_game_preserves_seed_compatibility_for_first_reachable_candidate` | メソッド / 公開候補 | 静的同名なし | `engine`, `range`, `seed`, `self`, `simulate`, `state` |
| 180 | `CreateGameTests.test_create_playable_map_rerolls_until_reachable_candidate` | メソッド / 公開候補 | 静的同名なし | `effective_seed`, `engine`, `filled_cells`, `galactic_map`, `generated`, `patch`, `reachable`, `reroll_count`, `seed`, `self`, `simulate`, `unreachable` |
| 206 | `CreateGameTests.test_seed_overflow_raises_explicit_generation_error` | メソッド / 公開候補 | 静的同名なし | `ctx`, `engine`, `self` |
| 215 | `CreateGameTests.test_exhausted_generation_attempts_raise_generation_error` | メソッド / 公開候補 | 静的同名なし | `ctx`, `engine`, `patch`, `reachable`, `self`, `simulate` |
| 228 | `CreateGameTests.test_create_playable_map_uses_injected_generation_dependencies` | メソッド / 公開候補 | 静的同名なし | `effective_seed`, `engine`, `galactic_map`, `generated`, `reroll_count`, `self`, `simulate` |
| 242 | `CreateGameTests.test_validate_actual_map_rejects_mismatched_base_metadata` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `actual_map`, `cells`, `engine`, `filled_cells`, `self` |
| 258 | `ApplyCommandTests` | 型 / 公開候補 | 静的同名なし | `actual_map`, `blocked`, `cells`, `dict`, `engine`, `event`, `filled_cells`, `first`, `insufficient`, `invalid`, `make_actual_map`, `make_state`, `out_of_bounds`, `rift_edge`, `second`, `self`, `set`, `settings`, `simulate`, `snapshot`, `start_neighborhood_known_cells`, `state`, `unittest` |
| 259 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `cells`, `engine`, `event`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `simulate`, `start_neighborhood_known_cells`, `state` |
| 286 | `ApplyCommandTests.test_move_reveals_centered_three_by_three_without_losing_known_cells` | メソッド / 公開候補 | 静的同名なし | `cells`, `engine`, `event`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `simulate`, `state` |
| 323 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | メソッド / 公開候補 | 静的同名なし | `engine`, `filled_cells`, `first`, `make_actual_map`, `make_state`, `rift_edge`, `second`, `self`, `simulate`, `state` |
| 343 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | メソッド / 公開候補 | 静的同名なし | `engine`, `filled_cells`, `first`, `make_actual_map`, `make_state`, `second`, `self`, `settings`, `state` |
| 368 | `ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count` | メソッド / 公開候補 | 静的同名なし | `engine`, `event`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `settings`, `state` |
| 386 | `ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel` | メソッド / 公開候補 | 静的同名なし | `engine`, `event`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `settings`, `state` |
| 403 | `ApplyCommandTests.test_resource_supply_is_capped_by_max_fuel` | メソッド / 公開候補 | 静的同名なし | `engine`, `event`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `settings`, `state` |
| 419 | `ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full` | メソッド / 公開候補 | 静的同名なし | `engine`, `event`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `set`, `settings`, `state` |
| 437 | `ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling` | メソッド / 公開候補 | 静的同名なし | `engine`, `filled_cells`, `first`, `make_actual_map`, `make_state`, `second`, `self`, `settings`, `state` |
| 456 | `ApplyCommandTests.test_last_supply_source_survives_later_movement` | メソッド / 公開候補 | 静的同名なし | `engine`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `settings`, `state` |
| 469 | `ApplyCommandTests.test_arriving_at_home_with_zero_fuel_is_a_win` | メソッド / 公開候補 | 静的同名なし | `engine`, `event`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `simulate`, `state` |
| 484 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | メソッド / 公開候補 | 静的同名なし | `cells`, `dict`, `engine`, `filled_cells`, `insufficient`, `invalid`, `make_actual_map`, `make_state`, `out_of_bounds`, `self`, `snapshot`, `state` |
| 520 | `ApplyCommandTests.test_actual_map_controls_lost_fuel_detection` | メソッド / 公開候補 | 静的同名なし | `blocked`, `cells`, `engine`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `simulate`, `state` |
| 532 | `RunCommandsTests` | 型 / 公開候補 | 静的同名なし | `actual_map`, `base_full_state`, `cells`, `commands`, `engine`, `filled_cells`, `first`, `json`, `list`, `log`, `make_actual_map`, `make_state`, `patch`, `payload`, `resource_full_state`, `resource_used_state`, `second`, `self`, `settings`, `start_neighborhood_known_cells`, `state`, `unittest` |
| 533 | `RunCommandsTests.test_run_state_commands_preserves_existing_state_metadata` | メソッド / 公開候補 | 静的同名なし | `engine`, `filled_cells`, `log`, `make_actual_map`, `self`, `state` |
| 548 | `RunCommandsTests.test_run_commands_is_deterministic_for_same_seed_and_commands` | メソッド / 公開候補 | 静的同名なし | `commands`, `engine`, `first`, `second`, `self` |
| 557 | `RunCommandsTests.test_run_commands_aborts_when_commands_run_out` | メソッド / 公開候補 | 静的同名なし | `engine`, `log`, `self` |
| 564 | `RunCommandsTests.test_run_commands_aborts_on_turn_limit` | メソッド / 公開候補 | 静的同名なし | `engine`, `log`, `self`, `settings` |
| 571 | `RunCommandsTests.test_run_commands_reports_generation_error_separately` | メソッド / 公開候補 | 静的同名なし | `engine`, `log`, `patch`, `self` |
| 592 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | メソッド / 公開候補 | 静的同名なし | `engine`, `json`, `list`, `log`, `payload`, `self` |
| 625 | `RunCommandsTests.test_game_log_serializes_structured_last_supply_source` | メソッド / 公開候補 | 静的同名なし | `engine`, `filled_cells`, `make_actual_map`, `make_state`, `patch`, `payload`, `self`, `state` |
| 651 | `RunCommandsTests.test_supply_helpers_cover_all_supply_results` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `base_full_state`, `cells`, `engine`, `filled_cells`, `make_actual_map`, `make_state`, `resource_full_state`, `resource_used_state`, `self`, `settings` |
| 695 | `RunCommandsTests.test_game_log_serializes_structured_generation_error` | メソッド / 公開候補 | 静的同名なし | `engine`, `patch`, `payload`, `self` |
| 721 | `RunCommandsTests.test_game_log_serializes_all_discovered_cells_in_deterministic_order` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `cells`, `engine`, `filled_cells`, `make_actual_map`, `make_state`, `patch`, `payload`, `self`, `start_neighborhood_known_cells`, `state` |

### `test_evaluate_policies.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 20 | `PolicySelectionTests` | 型 / 公開候補 | 静的同名なし | `edge`, `engine`, `evaluate_policies`, `self`, `set`, `simulate`, `unittest`, `view` |
| 21 | `PolicySelectionTests.test_goal_greedy_prefers_direction_order_on_equal_goal_distance` | メソッド / 公開候補 | 静的同名なし | `evaluate_policies`, `self`, `set`, `view` |
| 33 | `PolicySelectionTests.test_goal_greedy_skips_out_of_bounds_and_known_rifts` | メソッド / 公開候補 | 静的同名なし | `edge`, `engine`, `evaluate_policies`, `self`, `set`, `simulate`, `view` |
| 46 | `PolicySelectionTests.test_goal_greedy_can_choose_known_high_cost_cell_when_it_is_closest` | メソッド / 公開候補 | 静的同名なし | `evaluate_policies`, `self`, `set`, `view` |
| 61 | `PolicySelectionTests.test_supply_aware_targets_known_supply_when_fuel_is_low` | メソッド / 公開候補 | 静的同名なし | `evaluate_policies`, `self`, `set`, `view` |
| 76 | `PolicySelectionTests.test_supply_aware_ignores_used_resource_and_falls_back_to_goal_greedy` | メソッド / 公開候補 | 静的同名なし | `evaluate_policies`, `self`, `view` |
| 91 | `EvaluatePolicyRunTests` | 型 / 公開候補 | 静的同名なし | `actual_map`, `cells`, `engine`, `evaluate_policies`, `filled_cells`, `make_actual_map`, `make_state`, `patch`, `run`, `self`, `simulate`, `start_neighborhood_known_cells`, `state`, `unittest` |
| 92 | `EvaluatePolicyRunTests.test_evaluate_policy_run_reports_generation_error_with_blank_numeric_fields` | メソッド / 公開候補 | 静的同名なし | `engine`, `evaluate_policies`, `patch`, `run`, `self` |
| 114 | `EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_no_candidate_action_exists` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `engine`, `evaluate_policies`, `filled_cells`, `make_actual_map`, `make_state`, `patch`, `run`, `self`, `simulate`, `start_neighborhood_known_cells`, `state` |
| 134 | `EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_policy_repeats_non_progressing_move` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `cells`, `engine`, `evaluate_policies`, `filled_cells`, `make_actual_map`, `make_state`, `patch`, `run`, `self`, `simulate`, `state` |
| 163 | `EvaluatePolicyRunTests.test_evaluate_policy_run_continues_after_unknown_rift_changes_state` | メソッド / 公開候補 | 静的同名なし | `actual_map`, `cells`, `engine`, `evaluate_policies`, `filled_cells`, `make_actual_map`, `make_state`, `patch`, `run`, `self`, `simulate`, `state` |
| 190 | `SummaryTests` | 型 / 公開候補 | 静的同名なし | `evaluate_policies`, `list`, `payload`, `policy`, `runs`, `self`, `summary`, `unittest` |
| 191 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | メソッド / 公開候補 | 静的同名なし | `evaluate_policies`, `runs`, `self`, `summary` |
| 286 | `SummaryTests.test_summary_document_preserves_policy_order` | メソッド / 公開候補 | 静的同名なし | `evaluate_policies`, `list`, `payload`, `policy`, `runs`, `self` |
| 315 | `MainTests` | 型 / 公開候補 | 静的同名なし | `Path`, `TEMP_DIR`, `csv`, `evaluate_policies`, `exit_code`, `file`, `json`, `list`, `output_path`, `patch`, `payload`, `root`, `rows`, `runs`, `self`, `str`, `summary_path`, `tempfile`, `tmp_dir`, `unittest` |
| 316 | `MainTests.test_main_writes_sorted_csv_and_summary` | メソッド / 公開候補 | 静的同名なし | `Path`, `TEMP_DIR`, `csv`, `evaluate_policies`, `exit_code`, `file`, `json`, `list`, `output_path`, `patch`, `payload`, `root`, `rows`, `runs`, `self`, `str`, `summary_path`, `tempfile`, `tmp_dir` |

### `test_event_format.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 10 | `LrsEventFormatTests` | 型 / 公開候補 | 静的同名なし | `blocked_edge`, `bounds_event`, `bounds_state`, `cells`, `discovered_rift_state`, `engine`, `event`, `event_format`, `filled_cells`, `home_state`, `invalid_event`, `invalid_state`, `known_rift_state`, `low_fuel_cells`, `low_fuel_state`, `make_actual_map`, `make_state`, `moved_state`, `rendered`, `self`, `state`, `unittest` |
| 11 | `LrsEventFormatTests.test_moved_summary` | メソッド / 公開候補 | 静的同名なし | `engine`, `event`, `event_format`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `state` |
| 20 | `LrsEventFormatTests.test_unknown_rift_summary` | メソッド / 公開候補 | 静的同名なし | `blocked_edge`, `engine`, `event`, `event_format`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `state` |
| 32 | `LrsEventFormatTests.test_known_rift_rejection_summary` | メソッド / 公開候補 | 静的同名なし | `blocked_edge`, `engine`, `event`, `event_format`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `state` |
| 45 | `LrsEventFormatTests.test_insufficient_fuel_summary` | メソッド / 公開候補 | 静的同名なし | `cells`, `engine`, `event`, `event_format`, `filled_cells`, `make_actual_map`, `make_state`, `self`, `state` |
| 56 | `LrsEventFormatTests.test_invalid_and_out_of_bounds_summaries` | メソッド / 公開候補 | 静的同名なし | `bounds_event`, `bounds_state`, `engine`, `event_format`, `filled_cells`, `invalid_event`, `invalid_state`, `make_actual_map`, `make_state`, `self` |
| 71 | `LrsEventFormatTests.test_debug_summary_includes_event_type_and_payload` | メソッド / 公開候補 | 静的同名なし | `engine`, `event`, `event_format`, `filled_cells`, `make_actual_map`, `make_state`, `rendered`, `self`, `state` |
| 82 | `LrsEventFormatTests.test_unknown_event_fallback_does_not_raise` | メソッド / 公開候補 | 静的同名なし | `engine`, `event`, `event_format`, `self` |
| 107 | `LrsEventFormatTests.test_lrs_event_wording_snapshot` | メソッド / 公開候補 | 静的同名なし | `blocked_edge`, `discovered_rift_state`, `engine`, `event_format`, `filled_cells`, `home_state`, `invalid_state`, `known_rift_state`, `low_fuel_cells`, `low_fuel_state`, `make_actual_map`, `make_state`, `moved_state`, `rendered`, `self` |

### `test_fuel_metrics.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 13 | `make_fuel_analysis` | 関数 / 公開候補 | 静的同名なし | `bool`, `direct`, `int`, `remaining_base`, `remaining_direct`, `remaining_goal`, `remaining_resource`, `required_supply`, `resource_cost`, `simulate`, `via_base`, `via_resource` |
| 39 | `make_seed_metric` | 関数 / 公開候補 | 静的同名なし | `bool`, `direct`, `fuel_metrics`, `int`, `make_fuel_analysis`, `remaining_goal`, `required_supply`, `resource_cost`, `seed`, `via_base`, `via_resource` |
| 62 | `ParseTests` | 型 / 公開候補 | 静的同名なし | `ValueError`, `fuel_metrics`, `list`, `self`, `unittest` |
| 63 | `ParseTests.test_parse_csv_lists_and_seed_range` | メソッド / 公開候補 | 静的同名なし | `fuel_metrics`, `list`, `self` |
| 68 | `ParseTests.test_parse_csv_rejects_empty_items` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `fuel_metrics`, `self` |
| 73 | `ConfigurationTests` | 型 / 公開候補 | 静的同名なし | `configurations`, `fuel_metrics`, `len`, `self`, `unittest` |
| 74 | `ConfigurationTests.test_build_configurations_deduplicates_and_sorts` | メソッド / 公開候補 | 静的同名なし | `configurations`, `fuel_metrics`, `len`, `self` |
| 105 | `ConfigurationTests.test_build_configurations_for_low_initial_run_has_108_items` | メソッド / 公開候補 | 静的同名なし | `configurations`, `fuel_metrics`, `len`, `self` |
| 117 | `DerivedMetricTests` | 型 / 公開候補 | 静的同名なし | `base_only_metric`, `both_metric`, `direct_metric`, `make_seed_metric`, `none_metric`, `resource_only_metric`, `self`, `unittest` |
| 118 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | メソッド / 公開候補 | 静的同名なし | `base_only_metric`, `both_metric`, `direct_metric`, `make_seed_metric`, `none_metric`, `resource_only_metric`, `self` |
| 137 | `SummaryTests` | 型 / 公開候補 | 静的同名なし | `ValueError`, `all_direct`, `baseline`, `collected`, `configuration`, `deltas`, `fuel_metrics`, `grouped_summaries`, `make_seed_metric`, `metrics`, `seed_metrics`, `self`, `summaries`, `summary`, `unittest`, `variant` |
| 138 | `SummaryTests.test_summary_counts_ratios_and_distributions` | メソッド / 公開候補 | 静的同名なし | `configuration`, `fuel_metrics`, `make_seed_metric`, `seed_metrics`, `self`, `summary` |
| 175 | `SummaryTests.test_conditional_ratios_are_none_when_denominators_are_zero` | メソッド / 公開候補 | 静的同名なし | `all_direct`, `configuration`, `fuel_metrics`, `make_seed_metric`, `self`, `summary` |
| 195 | `SummaryTests.test_summarize_configurations_computes_delta_vs_resource_zero` | メソッド / 公開候補 | 静的同名なし | `baseline`, `collected`, `fuel_metrics`, `make_seed_metric`, `self`, `summaries`, `summary`, `variant` |
| 216 | `SummaryTests.test_summarize_configurations_requires_resource_zero_baseline` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `fuel_metrics`, `make_seed_metric`, `self`, `variant` |
| 225 | `SummaryTests.test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` | メソッド / 公開候補 | 静的同名なし | `deltas`, `fuel_metrics`, `grouped_summaries`, `metrics`, `self` |
| 313 | `CollectionAndCsvTests` | 型 / 公開候補 | 静的同名なし | `Path`, `REPOSITORY_ROOT`, `SimpleNamespace`, `TemporaryDirectory`, `all`, `args`, `collected`, `command`, `configuration`, `csv`, `entry`, `fuel_metrics`, `handle`, `len`, `list`, `metrics`, `output_path`, `report`, `rows`, `self`, `summary`, `summary_a`, `summary_b`, `temp_dir`, `unittest` |
| 314 | `CollectionAndCsvTests.test_resource_count_zero_produces_stable_resource_metrics` | メソッド / 公開候補 | 静的同名なし | `all`, `collected`, `configuration`, `entry`, `fuel_metrics`, `len`, `self` |
| 322 | `CollectionAndCsvTests.test_csv_columns_and_row_order_are_deterministic` | メソッド / 公開候補 | 静的同名なし | `Path`, `TemporaryDirectory`, `csv`, `fuel_metrics`, `handle`, `list`, `metrics`, `output_path`, `rows`, `self`, `summary_a`, `summary_b`, `temp_dir` |
| 414 | `CollectionAndCsvTests.test_build_reproduction_command_preserves_low_initial_candidates` | メソッド / 公開候補 | 静的同名なし | `REPOSITORY_ROOT`, `SimpleNamespace`, `args`, `command`, `fuel_metrics`, `self` |
| 433 | `CollectionAndCsvTests.test_format_markdown_report_includes_comparison_sections` | メソッド / 公開候補 | 静的同名なし | `fuel_metrics`, `metrics`, `report`, `self`, `summary` |

### `test_hud.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 25 | `_all_positions` | 関数 / private候補 | 静的同名なし | `Position`, `height`, `list`, `object`, `range`, `state`, `width`, `x`, `y` |
| 31 | `_set_warp_flags` | 関数 / private候補 | 静的同名なし | `Direction`, `Position`, `SrsCell`, `current`, `frozenset`, `list`, `position`, `replace`, `row`, `rows`, `state`, `tuple`, `warp_flags` |
| 49 | `CompactHudTests` | 型 / 公開候補 | 静的同名なし | `CompactHudContext`, `Direction`, `Position`, `SectorType`, `SrsCombatPhase`, `SrsCombatState`, `SrsEnemyTier`, `SrsObjectType`, `SrsPlayerCombatState`, `SrsTerrainType`, `_all_positions`, `_set_warp_flags`, `cells`, `create_enemy_combat_state`, `enemy`, `enemy_1`, `enemy_2`, `filled_cells`, `forbidden`, `frozenset`, `len`, `lrs_state`, `make_actual_map`, `make_lrs_state`, `make_srs_state`, `place_object`, `player_state`, `position`, `render_compact_hud`, `rendered`, `replace`, `replace_cell_terrain`, `reveal_positions`, `self`, `state`, `unittest` |
| 50 | `CompactHudTests.test_minimal_context_shape` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `len`, `render_compact_hud`, `rendered`, `self` |
| 70 | `CompactHudTests.test_lrs_only_hud_uses_lrs_fields` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `cells`, `filled_cells`, `lrs_state`, `make_actual_map`, `make_lrs_state`, `render_compact_hud`, `rendered`, `self` |
| 89 | `CompactHudTests.test_srs_display_coordinate_only` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `Position`, `_all_positions`, `make_srs_state`, `render_compact_hud`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 99 | `CompactHudTests.test_sensor_range_uses_known_terrain_not_sector_profile` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `Position`, `SectorType`, `SrsTerrainType`, `make_srs_state`, `position`, `render_compact_hud`, `replace`, `replace_cell_terrain`, `reveal_positions`, `self`, `state` |
| 111 | `CompactHudTests.test_player_stats_and_combat_target_summary` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `Direction`, `Position`, `SectorType`, `SrsCombatPhase`, `SrsCombatState`, `SrsEnemyTier`, `SrsPlayerCombatState`, `_all_positions`, `create_enemy_combat_state`, `enemy_1`, `enemy_2`, `frozenset`, `make_srs_state`, `player_state`, `render_compact_hud`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 166 | `CompactHudTests.test_warp_summary_uses_player_cell_flags_in_nesw_order` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `Direction`, `Position`, `_all_positions`, `_set_warp_flags`, `frozenset`, `make_srs_state`, `render_compact_hud`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 175 | `CompactHudTests.test_warp_summary_uses_visible_rift_barrier_when_no_warp` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `Position`, `SrsTerrainType`, `_all_positions`, `make_srs_state`, `render_compact_hud`, `rendered`, `replace`, `replace_cell_terrain`, `reveal_positions`, `self`, `state` |
| 184 | `CompactHudTests.test_reward_summary_prefers_nearest_unconsumed_reward` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `Position`, `SrsObjectType`, `_all_positions`, `make_srs_state`, `place_object`, `render_compact_hud`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 204 | `CompactHudTests.test_normal_hud_excludes_debug_strings` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `Position`, `_all_positions`, `forbidden`, `make_srs_state`, `render_compact_hud`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |
| 219 | `CompactHudTests.test_compact_hud_snapshot_matches_1076_baseline` | メソッド / 公開候補 | 静的同名なし | `CompactHudContext`, `Direction`, `Position`, `SectorType`, `SrsCombatPhase`, `SrsCombatState`, `SrsEnemyTier`, `SrsObjectType`, `SrsPlayerCombatState`, `_all_positions`, `cells`, `create_enemy_combat_state`, `enemy`, `filled_cells`, `frozenset`, `lrs_state`, `make_actual_map`, `make_lrs_state`, `make_srs_state`, `place_object`, `player_state`, `render_compact_hud`, `rendered`, `replace`, `reveal_positions`, `self`, `state` |

### `test_integrated_play.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 22 | `IntegratedPlayCliTests` | 型 / 公開候補 | 静的同名なし | `DecodeErrorStdin`, `REPOSITORY_ROOT`, `TextIO`, `UnicodeDecodeError`, `ValueError`, `a`, `accepted`, `actual`, `actual_map`, `again`, `any`, `apply`, `argv`, `b`, `before`, `before_again`, `before_lrs`, `before_srs`, `before_summary`, `bypass_warp`, `cache`, `cache_cell`, `cache_position`, `cell`, `cells`, `center`, `command`, `copy`, `current_index`, `d`, `damaged`, `descriptor`, `dest`, `direction`, `discovered`, `drop`, `dx`, `dy`, `edge`, `edges`, `enemy`, `exit_code`, `expected`, `expected_fragments`, `filled_cells`, `find`, `first`, `fragment`, `frozenset`, `generate`, `generated`, `hud_index`, `ingress`, `int`, `integrated_play`, `io`, `isinstance`, `iter`, `known`, `line`, `list`, `lrs`, `lrs_before`, `lrs_engine`, `lrs_index`, `make_actual_map`, `make_lrs_state`, `mapping`, `moved`, `name`, `neighbor`, `next`, `next_index`, `o`, `obj`, `object_id`, `object_type`, `objects`, `old_lrs`, `old_srs`, `opposite`, `ordered`, `original`, `other`, `p`, `patch`, `persistent`, `player`, `player_pos`, `player_position`, `pos`, `position`, `range`, `readme`, `render_display_map`, `render_lrs_border_light_map`, `rendered`, `replace`, `result`, `result_index`, `reversed`, `row`, `rows`, `second`, `sector`, `self`, `set`, `shown`, `source`, `srs`, `srs_engine`, `srs_generate`, `srs_index`, `srs_model`, `state`, `station_cell`, `stderr`, `stdin`, `stdin_text`, `stdout`, `str`, `subprocess`, `symbol`, `text`, `tier`, `tuple`, `unittest`, `value`, `x`, `y` |
| 23 | `IntegratedPlayCliTests.run_cli` | メソッド / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py` | `TextIO`, `argv`, `exit_code`, `int`, `integrated_play`, `io`, `isinstance`, `list`, `stderr`, `stdin`, `stdin_text`, `stdout`, `str`, `tuple` |
| 35 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | メソッド / 公開候補 | 静的同名なし | `REPOSITORY_ROOT`, `result`, `self`, `subprocess` |
| 54 | `IntegratedPlayCliTests.test_missing_seed_prints_help_without_starting_game` | メソッド / 公開候補 | 静的同名なし | `exit_code`, `self`, `stderr`, `stdout` |
| 61 | `IntegratedPlayCliTests.test_invalid_seed_exits_with_argparse_error` | メソッド / 公開候補 | 静的同名なし | `exit_code`, `self`, `stderr`, `stdout` |
| 68 | `IntegratedPlayCliTests.test_parser_normalizes_commands` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `self` |
| 114 | `IntegratedPlayCliTests.test_clean_command_input_removes_backspace_del_and_control_chars` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `self` |
| 118 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | メソッド / 公開候補 | 静的同名なし | `DecodeErrorStdin`, `UnicodeDecodeError`, `exit_code`, `self`, `stderr`, `stdout`, `str` |
| 134 | `IntegratedPlayCliTests.test_create_integrated_game_creates_lrs_and_srs` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `self`, `srs_model`, `state` |
| 142 | `IntegratedPlayCliTests.test_create_integrated_game_discovers_lower_left_sensor_window` | メソッド / 公開候補 | 静的同名なし | `discovered`, `frozenset`, `integrated_play`, `self`, `srs_model`, `state` |
| 164 | `IntegratedPlayCliTests.test_look_does_not_change_state` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `old_srs`, `result`, `self`, `state` |
| 178 | `IntegratedPlayCliTests.test_status_does_not_change_state` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `old_srs`, `result`, `self`, `state` |
| 192 | `IntegratedPlayCliTests.test_help_does_not_change_state_and_lists_future_commands` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `old_srs`, `result`, `self`, `state` |
| 208 | `IntegratedPlayCliTests.test_unknown_command_rejected_without_crash` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `old_srs`, `result`, `self`, `state` |
| 224 | `IntegratedPlayCliTests.test_direction_command_moves_only_srs` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `old_srs`, `result`, `self`, `srs_model`, `state` |
| 242 | `IntegratedPlayCliTests.test_repeated_direction_commands_never_move_lrs` | メソッド / 公開候補 | 静的同名なし | `first`, `integrated_play`, `old_lrs`, `second`, `self`, `state` |
| 259 | `IntegratedPlayCliTests.test_move_route_comma_syntax_moves_only_srs` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `result`, `self`, `srs_model`, `state` |
| 274 | `IntegratedPlayCliTests.test_move_route_whitespace_syntax_moves_only_srs` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `result`, `self`, `srs_model`, `state` |
| 289 | `IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `old_srs`, `result`, `self`, `state` |
| 307 | `IntegratedPlayCliTests.test_hud_last_updates_after_move` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `rendered`, `result`, `self`, `state` |
| 318 | `IntegratedPlayCliTests.test_exit_rejected_without_matching_warp_flag` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `result`, `self`, `srs_model`, `state` |
| 334 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `result`, `self`, `srs_model`, `state` |
| 354 | `IntegratedPlayCliTests.test_exit_out_of_bounds_rejected_by_source_warp_contract` | メソッド / 公開候補 | 静的同名なし | `generate`, `integrated_play`, `patch`, `replace`, `result`, `self`, `srs_generate`, `srs_model`, `state` |
| 364 | `IntegratedPlayCliTests.test_exit_bounds_defense_rejects_even_if_warp_engine_accepts` | メソッド / 公開候補 | 静的同名なし | `accepted`, `generate`, `integrated_play`, `patch`, `result`, `self`, `srs_engine`, `srs_generate`, `srs_model`, `state` |
| 375 | `IntegratedPlayCliTests.test_known_routes_do_not_override_actual_open_edge` | メソッド / 公開候補 | 静的同名なし | `edge`, `integrated_play`, `lrs_engine`, `result`, `self`, `srs_model`, `state` |
| 384 | `IntegratedPlayCliTests.test_exit_invalid_direction_rejected_without_changing_positions` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `old_srs`, `result`, `self`, `state` |
| 400 | `IntegratedPlayCliTests.test_hud_last_updates_after_exit` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `rendered`, `result`, `self`, `srs_model`, `state` |
| 413 | `IntegratedPlayCliTests.test_initial_board_edges_have_no_warp_flags` | メソッド / 公開候補 | 静的同名なし | `frozenset`, `integrated_play`, `self`, `srs_model`, `state` |
| 418 | `IntegratedPlayCliTests.test_exit_from_non_center_edge_warp_is_accepted` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `result`, `self`, `srs_model`, `state` |
| 432 | `IntegratedPlayCliTests.test_exit_south_from_initial_position_is_rejected_by_lrs_bounds` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `result`, `self`, `srs_model`, `state` |
| 445 | `IntegratedPlayCliTests.test_exit_west_from_initial_position_is_rejected_by_lrs_bounds` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `result`, `self`, `srs_model`, `state` |
| 458 | `IntegratedPlayCliTests.test_resource_sector_places_resource_cache` | メソッド / 公開候補 | 静的同名なし | `cache_cell`, `integrated_play`, `self`, `srs_model`, `state` |
| 470 | `IntegratedPlayCliTests.test_base_sector_places_station` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `self`, `srs_model`, `state`, `station_cell` |
| 482 | `IntegratedPlayCliTests.test_interact_rejected_without_object_or_position_change` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `old_lrs`, `old_srs`, `result`, `self`, `state` |
| 498 | `IntegratedPlayCliTests.test_interact_parser_and_help` | メソッド / 公開候補 | 静的同名なし | `integrated_play`, `result`, `self`, `state`, `text` |
| 507 | `IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search` | メソッド / 公開候補 | 静的同名なし | `apply`, `before_lrs`, `before_srs`, `copy`, `enemy`, `find`, `integrated_play`, `patch`, `replace`, `result`, `self`, `srs_engine`, `srs_model`, `state` |
| 521 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | メソッド / 公開候補 | 静的同名なし | `again`, `apply`, `before_again`, `before_lrs`, `command`, `copy`, `damaged`, `dx`, `dy`, `integrated_play`, `moved`, `next`, `o`, `obj`, `object_type`, `p`, `patch`, `player`, `player_pos`, `position`, `render_display_map`, `rendered`, `replace`, `result`, `self`, `shown`, `srs_engine`, `srs_model`, `state` |
| 591 | `IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | メソッド / 公開候補 | 静的同名なし | `before`, `center`, `integrated_play`, `list`, `objects`, `ordered`, `result`, `reversed`, `sector`, `self`, `srs_model`, `state` |
| 615 | `IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache` | メソッド / 公開候補 | 静的同名なし | `apply`, `before`, `cache`, `integrated_play`, `next`, `o`, `patch`, `replace`, `result`, `self`, `srs_engine`, `srs_model`, `state` |
| 631 | `IntegratedPlayCliTests.test_non_targets_and_distant_pickups_are_excluded` | メソッド / 公開候補 | 静的同名なし | `apply`, `center`, `integrated_play`, `obj`, `object_type`, `patch`, `position`, `result`, `self`, `srs_engine`, `srs_model`, `state` |
| 644 | `IntegratedPlayCliTests.test_enemy_drop_salvage_uses_payload_value` | メソッド / 公開候補 | 静的同名なし | `drop`, `integrated_play`, `next`, `o`, `original`, `player`, `replace`, `result`, `self`, `srs_model`, `state`, `tier`, `value` |
| 659 | `IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | メソッド / 公開候補 | 静的同名なし | `any`, `integrated_play`, `line`, `old_lrs`, `rendered`, `replace`, `result`, `self`, `state` |
| 684 | `IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | メソッド / 公開候補 | 静的同名なし | `any`, `integrated_play`, `line`, `old_lrs`, `old_srs`, `rendered`, `replace`, `result`, `self`, `srs_model`, `state` |
| 710 | `IntegratedPlayCliTests.test_repeated_resource_cache_interact_is_rejected_after_consumption` | メソッド / 公開候補 | 静的同名なし | `first`, `integrated_play`, `replace`, `second`, `self`, `state` |
| 733 | `IntegratedPlayCliTests.test_consumed_resource_cache_symbol_is_visible_after_player_moves_off_cell` | メソッド / 公開候補 | 静的同名なし | `cache_position`, `cells`, `integrated_play`, `next`, `other`, `range`, `render_display_map`, `replace`, `rows`, `self`, `srs_model`, `state`, `str`, `x`, `y` |
| 758 | `IntegratedPlayCliTests.test_response_section_order` | メソッド / 公開候補 | 静的同名なし | `hud_index`, `integrated_play`, `lrs_index`, `rendered`, `result`, `result_index`, `self`, `srs_index`, `state` |
| 774 | `IntegratedPlayCliTests.test_readme_mentions_integrated_cli` | メソッド / 公開候補 | 静的同名なし | `REPOSITORY_ROOT`, `readme`, `self` |
| 780 | `IntegratedPlayCliTests.test_initial_display_snapshot_contains_expected_sections_in_order` | メソッド / 公開候補 | 静的同名なし | `current_index`, `expected_fragments`, `fragment`, `next_index`, `self`, `stdout` |
| 804 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | メソッド / 公開候補 | 静的同名なし | `descriptor`, `direction`, `edge`, `integrated_play`, `lrs_engine`, `name`, `neighbor`, `next`, `opposite`, `other`, `p`, `position`, `self`, `srs_generate`, `srs_model`, `state`, `symbol` |
| 829 | `IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel` | メソッド / 公開候補 | 静的同名なし | `first`, `frozenset`, `integrated_play`, `second`, `self`, `set`, `state` |
| 840 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `before_lrs`, `before_srs`, `before_summary`, `copy`, `integrated_play`, `patch`, `replace`, `result`, `self`, `srs_generate`, `srs_model`, `state` |
| 860 | `IntegratedPlayCliTests.test_actual_rift_rejected_despite_unknown_or_open_route` | メソッド / 公開候補 | 静的同名なし | `accepted`, `before_lrs`, `before_srs`, `bypass_warp`, `copy`, `edge`, `generate`, `integrated_play`, `known`, `lrs_engine`, `patch`, `replace`, `result`, `self`, `srs_engine`, `srs_generate`, `srs_model`, `state` |
| 886 | `IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges` | メソッド / 公開候補 | 静的同名なし | `cell`, `d`, `descriptor`, `expected`, `generated`, `ingress`, `integrated_play`, `iter`, `lrs_engine`, `mapping`, `neighbor`, `next`, `p`, `pos`, `replace`, `self`, `srs_model`, `state`, `symbol` |
| 909 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | メソッド / 公開候補 | 静的同名なし | `dest`, `edge`, `expected`, `frozenset`, `integrated_play`, `lrs_before`, `object_id`, `render_lrs_border_light_map`, `rendered`, `replace`, `result`, `self`, `source`, `srs`, `srs_engine`, `srs_generate`, `srs_model`, `state` |
| 942 | `IntegratedPlayCliTests.test_observation_failure_does_not_commit_transition` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `before_lrs`, `before_srs`, `before_summary`, `copy`, `integrated_play`, `patch`, `replace`, `self`, `srs_engine`, `srs_model`, `state` |
| 953 | `IntegratedPlayCliTests._topology_fixture` | メソッド / private候補 | 静的同名なし | `a`, `actual`, `b`, `cells`, `edges`, `filled_cells`, `integrated_play`, `lrs`, `make_actual_map`, `make_lrs_state`, `position`, `srs`, `tuple` |
| 963 | `IntegratedPlayCliTests._replace_srs_position` | メソッド / private候補 | 静的同名なし | `position`, `replace`, `srs_model`, `state` |
| 970 | `IntegratedPlayCliTests._replace_srs_visibility` | メソッド / private候補 | 静的同名なし | `center`, `integrated_play`, `srs_engine`, `state` |
| 973 | `IntegratedPlayCliTests._fixture_sector` | メソッド / private候補 | 静的同名なし | `integrated_play`, `next`, `p`, `position`, `state`, `symbol`, `value` |
| 977 | `IntegratedPlayCliTests._with_test_objects` | メソッド / private候補 | 静的同名なし | `actual_map`, `cell`, `cells`, `frozenset`, `known`, `obj`, `objects`, `p`, `persistent`, `player_position`, `replace`, `row`, `sector`, `srs_model`, `tuple` |

### `test_phase1_reference_fixtures.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 14 | `FIXTURE_PATH` | 代入・定数候補 / 公開候補 | 静的同名なし | 未判定 |
| 17 | `Phase1ReferenceReplayTests` | 型 / 公開候補 | 静的同名なし | `AssertionError`, `FIXTURE_PATH`, `Path`, `ValueError`, `copy`, `dict`, `fixture`, `fixtures`, `json`, `log`, `name`, `object`, `path`, `payload`, `replay`, `self`, `str`, `tempdir`, `tempfile`, `unittest`, `validate_phase1_spec` |
| 18 | `Phase1ReferenceReplayTests.load_payload` | メソッド / 公開候補 | 静的同名なし | `FIXTURE_PATH`, `dict`, `object`, `replay`, `str` |
| 21 | `Phase1ReferenceReplayTests.fixture_by_name` | メソッド / 公開候補 | 静的同名なし | `AssertionError`, `copy`, `dict`, `fixture`, `fixtures`, `name`, `object`, `payload`, `self`, `str` |
| 29 | `Phase1ReferenceReplayTests.test_all_twelve_fixtures_replay_successfully` | メソッド / 公開候補 | 静的同名なし | `FIXTURE_PATH`, `replay` |
| 32 | `Phase1ReferenceReplayTests.test_fixture_schema_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `Path`, `json`, `path`, `payload`, `replay`, `self`, `tempdir`, `tempfile`, `validate_phase1_spec` |
| 41 | `Phase1ReferenceReplayTests.test_invalid_actual_map_is_rejected` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `fixture`, `replay`, `self` |
| 47 | `Phase1ReferenceReplayTests.test_generated_actual_map_mismatch_is_rejected` | メソッド / 公開候補 | 静的同名なし | `AssertionError`, `fixture`, `replay`, `self` |
| 53 | `Phase1ReferenceReplayTests.test_expected_turn_mismatch_reports_fixture_name_and_path` | メソッド / 公開候補 | 静的同名なし | `AssertionError`, `fixture`, `replay`, `self` |
| 59 | `Phase1ReferenceReplayTests.test_generation_error_fixture_replays_with_injected_generation_path` | メソッド / 公開候補 | 静的同名なし | `fixture`, `log`, `replay`, `self` |
| 67 | `Phase1ReferenceReplayTests.test_fixed_start_goal_zero_fuel_arrival_fixture_wins` | メソッド / 公開候補 | 静的同名なし | `fixture`, `log`, `replay`, `self` |
| 75 | `Phase1ReferenceReplayTests.test_positive_remaining_fuel_without_payable_actual_move_is_lost_fuel` | メソッド / 公開候補 | 静的同名なし | `fixture`, `log`, `replay`, `self` |

### `test_simulate.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 11 | `filled_cells` | 関数 / 公開候補 | `archive/evaluation/phase1_lrs/test_play.py`, `display_reference.py`, `test_display.py`, `test_engine.py`, `test_evaluate_policies.py`, `test_event_format.py`, `test_hud.py`, `test_integrated_play.py` | `range`, `simulate`, `str`, `symbol`, `x`, `y` |
| 19 | `make_map` | 関数 / 公開候補 | 静的同名なし | `b_position`, `cells`, `dict`, `len`, `list`, `map_cells`, `position`, `r_positions`, `resource_positions`, `rift_edges`, `simulate`, `tuple` |
| 44 | `TerrainCostTests` | 型 / 公開候補 | 静的同名なし | `ValueError`, `self`, `simulate`, `unittest` |
| 45 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `self`, `simulate` |
| 58 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `self`, `simulate` |
| 72 | `NeighborTests` | 型 / 公開候補 | 静的同名なし | `edges`, `len`, `self`, `set`, `simulate`, `unittest` |
| 73 | `NeighborTests.test_neighbors_for_corner_edge_and_center` | メソッド / 公開候補 | 静的同名なし | `self`, `simulate` |
| 81 | `NeighborTests.test_undirected_adjacent_edges_cover_full_grid_without_duplicates` | メソッド / 公開候補 | 静的同名なし | `edges`, `len`, `self`, `set`, `simulate` |
| 90 | `ShortestPathTests` | 型 / 公開候補 | 静的同名なし | `blocked_edges`, `cells`, `filled_cells`, `result`, `self`, `simulate`, `unittest` |
| 91 | `ShortestPathTests.test_shortest_path_on_plain_grid_is_fourteen_cost_and_steps` | メソッド / 公開候補 | 静的同名なし | `cells`, `filled_cells`, `result`, `self`, `simulate` |
| 100 | `ShortestPathTests.test_shortest_path_avoids_high_cost_route` | メソッド / 公開候補 | 静的同名なし | `cells`, `filled_cells`, `result`, `self`, `simulate` |
| 110 | `ShortestPathTests.test_shortest_path_excludes_blocked_rift_edges` | メソッド / 公開候補 | 静的同名なし | `blocked_edges`, `cells`, `filled_cells`, `result`, `self`, `simulate` |
| 123 | `ShortestPathTests.test_shortest_path_prefers_fewer_steps_when_costs_are_equal` | メソッド / 公開候補 | 静的同名なし | `cells`, `filled_cells`, `result`, `self`, `simulate` |
| 143 | `ShortestPathTests.test_shortest_path_returns_none_when_rifts_cut_off_start` | メソッド / 公開候補 | 静的同名なし | `blocked_edges`, `cells`, `filled_cells`, `result`, `self`, `simulate` |
| 154 | `ShortestPathTests.test_shortest_path_can_forbid_intermediate_nodes` | メソッド / 公開候補 | 静的同名なし | `cells`, `filled_cells`, `result`, `self`, `simulate` |
| 163 | `ShortestPathTests.test_shortest_path_can_use_plain_cost_function` | メソッド / 公開候補 | 静的同名なし | `cells`, `filled_cells`, `result`, `self`, `simulate` |
| 179 | `RiftGenerationTests` | 型 / 公開候補 | 静的同名なし | `ValueError`, `cells`, `eligible`, `filled_cells`, `first`, `galactic_map`, `goal`, `len`, `second`, `self`, `set`, `simulate`, `start`, `unittest` |
| 180 | `RiftGenerationTests.test_rift_count_uses_total_undirected_edges` | メソッド / 公開候補 | 静的同名なし | `self`, `simulate` |
| 186 | `RiftGenerationTests.test_rift_density_validation_rejects_out_of_range_values` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `self`, `simulate` |
| 192 | `RiftGenerationTests.test_sample_rift_edges_is_deterministic_and_unique` | メソッド / 公開候補 | 静的同名なし | `cells`, `filled_cells`, `first`, `len`, `second`, `self`, `set`, `simulate` |
| 202 | `RiftGenerationTests.test_eligible_rift_edges_excludes_edges_with_no_plain_endpoint` | メソッド / 公開候補 | 静的同名なし | `cells`, `eligible`, `filled_cells`, `self`, `set`, `simulate` |
| 214 | `RiftGenerationTests.test_eligible_rift_edges_include_plain_to_special_and_plain_to_plain_edges` | メソッド / 公開候補 | 静的同名なし | `cells`, `eligible`, `filled_cells`, `self`, `set`, `simulate` |
| 227 | `RiftGenerationTests.test_sample_rift_edges_only_selects_edges_with_plain_endpoint` | メソッド / 公開候補 | 静的同名なし | `galactic_map`, `goal`, `self`, `simulate`, `start` |
| 236 | `RiftGenerationTests.test_sample_rift_edges_raises_when_eligible_edges_are_insufficient` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `cells`, `filled_cells`, `self`, `simulate` |
| 244 | `AnalysisAndOutputTests` | 型 / 公開候補 | 静的同名なし | `analysis`, `b_position`, `blocked_edges`, `cells`, `filled_cells`, `galactic_map`, `len`, `make_map`, `output`, `range`, `self`, `simulate`, `unittest`, `y` |
| 245 | `AnalysisAndOutputTests.test_seed_42_map_generation_is_unchanged` | メソッド / 公開候補 | 静的同名なし | `galactic_map`, `len`, `self`, `simulate` |
| 268 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | メソッド / 公開候補 | 静的同名なし | `analysis`, `galactic_map`, `self`, `simulate` |
| 285 | `AnalysisAndOutputTests.test_cost_contributions_are_zero_on_plain_map_without_rifts` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `galactic_map`, `make_map`, `self`, `simulate` |
| 301 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_terrain_extra_cost` | メソッド / 公開候補 | 静的同名なし | `analysis`, `cells`, `filled_cells`, `galactic_map`, `make_map`, `range`, `self`, `simulate`, `y` |
| 315 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_rift_detour_cost` | メソッド / 公開候補 | 静的同名なし | `analysis`, `blocked_edges`, `filled_cells`, `galactic_map`, `make_map`, `self`, `simulate` |
| 337 | `AnalysisAndOutputTests.test_cost_contributions_report_zero_rift_detour_when_rifts_do_not_change_best_cost` | メソッド / 公開候補 | 静的同名なし | `analysis`, `blocked_edges`, `filled_cells`, `galactic_map`, `make_map`, `self`, `simulate` |
| 348 | `AnalysisAndOutputTests.test_cost_contributions_keep_plain_and_terrain_costs_when_full_route_is_unreachable` | メソッド / 公開候補 | 静的同名なし | `analysis`, `blocked_edges`, `filled_cells`, `galactic_map`, `make_map`, `self`, `simulate` |
| 363 | `AnalysisAndOutputTests.test_seed_42_cost_contributions_are_stable` | メソッド / 公開候補 | 静的同名なし | `analysis`, `galactic_map`, `self`, `simulate` |
| 379 | `AnalysisAndOutputTests.test_analyze_paths_marks_base_as_mandatory_when_home_is_only_reachable_via_base` | メソッド / 公開候補 | 静的同名なし | `analysis`, `b_position`, `blocked_edges`, `cells`, `filled_cells`, `galactic_map`, `self`, `simulate` |
| 409 | `AnalysisAndOutputTests.test_analyze_paths_rejects_too_hard_when_any_required_route_is_unreachable` | メソッド / 公開候補 | 静的同名なし | `analysis`, `b_position`, `cells`, `filled_cells`, `galactic_map`, `self`, `simulate` |
| 436 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | メソッド / 公開候補 | 静的同名なし | `output`, `self`, `simulate` |
| 475 | `AnalysisAndOutputTests.test_format_output_marks_mandatory_base_with_yes` | メソッド / 公開候補 | 静的同名なし | `b_position`, `blocked_edges`, `cells`, `filled_cells`, `galactic_map`, `output`, `self`, `simulate` |
| 501 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | メソッド / 公開候補 | 静的同名なし | `cells`, `filled_cells`, `galactic_map`, `output`, `self`, `simulate` |
| 538 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | メソッド / 公開候補 | 静的同名なし | `filled_cells`, `galactic_map`, `make_map`, `output`, `self`, `simulate` |
| 563 | `FuelAnalysisTests` | 型 / 公開候補 | 静的同名なし | `ValueError`, `analysis`, `blocked_edges`, `cells`, `filled_cells`, `galactic_map`, `make_map`, `self`, `simulate`, `unittest` |
| 564 | `FuelAnalysisTests.test_direct_route_can_arrive_with_exactly_zero_fuel` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 577 | `FuelAnalysisTests.test_base_route_can_resupply_after_arriving_with_zero_fuel` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 591 | `FuelAnalysisTests.test_base_route_fails_when_initial_fuel_cannot_reach_base` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 602 | `FuelAnalysisTests.test_base_route_fails_when_post_supply_fuel_is_still_insufficient` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 613 | `FuelAnalysisTests.test_resource_route_is_feasible_when_any_one_resource_plan_works` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 627 | `FuelAnalysisTests.test_resource_remaining_fuel_uses_best_feasible_resource` | メソッド / 公開候補 | 静的同名なし | `analysis`, `cells`, `filled_cells`, `make_map`, `self`, `simulate` |
| 643 | `FuelAnalysisTests.test_best_resource_cost_ignores_current_fuel_feasibility` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 658 | `FuelAnalysisTests.test_resource_count_zero_returns_stable_empty_resource_values` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 671 | `FuelAnalysisTests.test_required_supply_is_zero_when_direct_route_is_feasible` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 681 | `FuelAnalysisTests.test_required_supply_uses_reachable_supply_stop_when_direct_route_fails` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 691 | `FuelAnalysisTests.test_required_supply_is_none_when_no_supply_stop_is_reachable_with_initial_fuel` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 705 | `FuelAnalysisTests.test_unreachable_second_leg_is_treated_as_none_safely` | メソッド / 公開候補 | 静的同名なし | `analysis`, `blocked_edges`, `filled_cells`, `make_map`, `self`, `simulate` |
| 727 | `FuelAnalysisTests.test_negative_inputs_are_rejected` | メソッド / 公開候補 | 静的同名なし | `ValueError`, `filled_cells`, `galactic_map`, `make_map`, `self`, `simulate` |
| 737 | `FuelAnalysisTests.test_equal_cost_resource_choice_is_deterministic` | メソッド / 公開候補 | 静的同名なし | `analysis`, `filled_cells`, `make_map`, `self`, `simulate` |
| 752 | `CliDefaultsTests` | 型 / 公開候補 | 静的同名なし | `args`, `patch`, `self`, `simulate`, `sys`, `unittest` |
| 753 | `CliDefaultsTests.test_parse_args_uses_phase1_default_recommendations` | メソッド / 公開候補 | 静的同名なし | `args`, `patch`, `self`, `simulate`, `sys` |
| 763 | `CliDefaultsTests.test_parse_args_preserves_explicit_argument_values` | メソッド / 公開候補 | 静的同名なし | `args`, `patch`, `self`, `simulate`, `sys` |
| 793 | `ReadmeCommandTests` | 型 / 公開候補 | 静的同名なし | `REPOSITORY_ROOT`, `args`, `csv_output`, `markdown_output`, `result`, `self`, `str`, `subprocess`, `sys`, `unittest` |
| 794 | `ReadmeCommandTests.run_command` | メソッド / 公開候補 | 静的同名なし | `REPOSITORY_ROOT`, `args`, `str`, `subprocess`, `sys` |
| 803 | `ReadmeCommandTests.test_readme_standard_simulate_command_runs` | メソッド / 公開候補 | 静的同名なし | `result`, `self` |
| 824 | `ReadmeCommandTests.test_readme_standard_metrics_command_runs` | メソッド / 公開候補 | 静的同名なし | `result`, `self` |
| 840 | `ReadmeCommandTests.test_readme_standard_fuel_metrics_command_runs` | メソッド / 公開候補 | 静的同名なし | `REPOSITORY_ROOT`, `csv_output`, `markdown_output`, `result`, `self`, `str` |

### `test_support.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 6 | `REPOSITORY_ROOT` | 代入・定数候補 / 公開候補 | `test_fuel_metrics.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `tests/__init__.py`, `tests/test_suite.py` | 未判定 |
| 7 | `TEMP_DIR` | 代入・定数候補 / 公開候補 | `srs/test_evaluate_policies.py`, `test_evaluate_policies.py` | 未判定 |

### `test_validate_phase1_spec.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 13 | `Phase1SpecValidationTests` | 型 / 公開候補 | 静的同名なし | `Path`, `cells`, `csv`, `dict`, `enumerate`, `file`, `finding`, `fixture`, `fixture_template`, `fixtures`, `index`, `json`, `list`, `name`, `object`, `payload`, `range`, `rows`, `self`, `simulate`, `sorted`, `str`, `symbol`, `tempfile`, `unittest`, `validator`, `writer`, `x`, `y` |
| 14 | `Phase1SpecValidationTests.setUp` | メソッド / 公開候補 | 静的同名なし | `Path`, `self`, `tempfile` |
| 22 | `Phase1SpecValidationTests.tearDown` | メソッド / 公開候補 | 静的同名なし | `self` |
| 25 | `Phase1SpecValidationTests.write_valid_artifacts` | メソッド / 公開候補 | 静的同名なし | `csv`, `dict`, `enumerate`, `file`, `finding`, `fixture`, `fixture_template`, `fixtures`, `index`, `json`, `name`, `self`, `sorted`, `validator`, `writer` |
| 91 | `Phase1SpecValidationTests.make_actual_map_payload` | メソッド / 公開候補 | 静的同名なし | `cells`, `dict`, `object`, `range`, `simulate`, `str`, `symbol`, `x`, `y` |
| 110 | `Phase1SpecValidationTests.test_validate_all_accepts_valid_artifacts` | メソッド / 公開候補 | 静的同名なし | `self`, `validator` |
| 113 | `Phase1SpecValidationTests.test_deferred_decision_requires_issue` | メソッド / 公開候補 | 静的同名なし | `csv`, `file`, `list`, `rows`, `self`, `validator`, `writer` |
| 124 | `Phase1SpecValidationTests.test_missing_finding_is_rejected` | メソッド / 公開候補 | 静的同名なし | `csv`, `file`, `list`, `rows`, `self`, `validator`, `writer` |
| 135 | `Phase1SpecValidationTests.test_duplicate_fixture_name_is_rejected` | メソッド / 公開候補 | 静的同名なし | `json`, `payload`, `self`, `validator` |
| 142 | `Phase1SpecValidationTests.test_unsorted_rift_edge_is_rejected` | メソッド / 公開候補 | 静的同名なし | `fixture`, `json`, `payload`, `self`, `validator` |

### `tests/__init__.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 16 | `REPOSITORY_ROOT` | 代入・定数候補 / 公開候補 | `test_fuel_metrics.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_support.py`, `tests/test_suite.py` | 未判定 |
| 21 | `load_tests` | 関数 / 公開候補 | 静的同名なし | `REPOSITORY_ROOT`, `importlib`, `loader`, `module_name`, `module_names`, `path`, `sorted`, `str`, `suite`, `unittest` |

### `tests/test_suite.py`

| 行 | 識別子 | 種別・可視性候補 | 参照元ファイル（同名・推定） | 本体参照名（推定） |
|---:|---|---|---|---|
| 7 | `REPOSITORY_ROOT` | 代入・定数候補 / 公開候補 | `test_fuel_metrics.py`, `test_integrated_play.py`, `test_phase1_reference_fixtures.py`, `test_simulate.py`, `test_support.py`, `tests/__init__.py` | 未判定 |
| 13 | `__all__` | 代入・定数候補 / private候補 | `srs/__init__.py` | 未判定 |

## assertion 単位の機械抽出

各行はソース位置と式そのものを記載する。保証・仕様適合・重複・矛盾・削除可否はすべて **未レビュー**。移管先は上記ファイル単位の候補を継承し、旧評価候補は #65 の手動判定が必要。`assertRaises` コンテキスト・呼出しも抽出するが、ヘルパー内部の間接保証、subTest の実行回数などはこの行数に反映しない。

### `archive/evaluation/manual_sessions/test_run_manual_sessions.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 63 | `RunManualSessionsTests.test_save_feedback_and_load_feedback_round_trip_partial_answers` | `self.assertEqual(loaded, answers)` |
| 75 | `RunManualSessionsTests.test_save_feedback_replaces_unpaired_surrogate_for_utf8_safety` | `self.assertEqual(payload['answers']['note_0'], 'broken�text')` |
| 108 | `RunManualSessionsTests.test_main_reuses_existing_log_and_saved_feedback_without_replaying` | `self.assertEqual(exit_code, 0)` |
| 109 | `RunManualSessionsTests.test_main_reuses_existing_log_and_saved_feedback_without_replaying` | `run_game.assert_not_called()` |
| 110 | `RunManualSessionsTests.test_main_reuses_existing_log_and_saved_feedback_without_replaying` | `self.assertEqual(len(rows), 1)` |
| 111 | `RunManualSessionsTests.test_main_reuses_existing_log_and_saved_feedback_without_replaying` | `self.assertEqual(rows[0]['requested_seed'], '1')` |
| 112 | `RunManualSessionsTests.test_main_reuses_existing_log_and_saved_feedback_without_replaying` | `self.assertEqual(rows[0]['player_id'], 'tester')` |
| 113 | `RunManualSessionsTests.test_main_reuses_existing_log_and_saved_feedback_without_replaying` | `self.assertEqual(rows[0]['notes'], ' / '.join((f'{question}: answer-{index}' for index, question in enumerate(run_manual_sessions.NOTE_QUESTIONS))))` |
| 114 | `RunManualSessionsTests.test_main_reuses_existing_log_and_saved_feedback_without_replaying` | `self.assertFalse(feedback_path.exists())` |

### `archive/evaluation/phase1_lrs/test_play.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 30 | `PlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertEqual(result.returncode, 0)` |
| 31 | `PlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertIn('SEED: requested=42 effective=42 rerolls=0', result.stdout)` |
| 32 | `PlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertEqual(result.stderr, '')` |
| 53 | `PlayCliTests.test_missing_seed_prints_help_without_starting_game` | `self.assertEqual(exit_code, 0)` |
| 54 | `PlayCliTests.test_missing_seed_prints_help_without_starting_game` | `self.assertEqual(stdout, '')` |
| 55 | `PlayCliTests.test_missing_seed_prints_help_without_starting_game` | `self.assertIn('--seed', stderr)` |
| 56 | `PlayCliTests.test_missing_seed_prints_help_without_starting_game` | `create_game.assert_not_called()` |
| 62 | `PlayCliTests.test_invalid_seed_does_not_start_game` | `self.assertEqual(exit_code, 2)` |
| 63 | `PlayCliTests.test_invalid_seed_does_not_start_game` | `self.assertEqual(stdout, '')` |
| 64 | `PlayCliTests.test_invalid_seed_does_not_start_game` | `self.assertIn('invalid int value', stderr)` |
| 65 | `PlayCliTests.test_invalid_seed_does_not_start_game` | `create_game.assert_not_called()` |
| 70 | `PlayCliTests.test_seed_equals_syntax_is_accepted` | `self.assertEqual(exit_code, 0)` |
| 71 | `PlayCliTests.test_seed_equals_syntax_is_accepted` | `self.assertIn('SEED: requested=42 effective=42 rerolls=0', stdout)` |
| 72 | `PlayCliTests.test_seed_equals_syntax_is_accepted` | `self.assertEqual(stderr, '')` |
| 77 | `PlayCliTests.test_quit_command_exits_without_changing_state` | `self.assertEqual(exit_code, 0)` |
| 78 | `PlayCliTests.test_quit_command_exits_without_changing_state` | `self.assertEqual(stdout.count('MAP:\n'), 1)` |
| 79 | `PlayCliTests.test_quit_command_exits_without_changing_state` | `self.assertEqual(stdout.count('HUD:\n'), 1)` |
| 80 | `PlayCliTests.test_quit_command_exits_without_changing_state` | `self.assertIn('TURN: 0\n', stdout)` |
| 81 | `PlayCliTests.test_quit_command_exits_without_changing_state` | `self.assertTrue(stdout.endswith('COMMAND> '))` |
| 86 | `PlayCliTests.test_eof_exits_without_changing_state` | `self.assertEqual(exit_code, 0)` |
| 87 | `PlayCliTests.test_eof_exits_without_changing_state` | `self.assertEqual(stdout.count('MAP:\n'), 1)` |
| 88 | `PlayCliTests.test_eof_exits_without_changing_state` | `self.assertIn('STATUS: IN PROGRESS\n', stdout)` |
| 89 | `PlayCliTests.test_eof_exits_without_changing_state` | `self.assertTrue(stdout.endswith('COMMAND> '))` |
| 94 | `PlayCliTests.test_lowercase_and_surrounding_whitespace_are_accepted` | `self.assertEqual(exit_code, 0)` |
| 95 | `PlayCliTests.test_lowercase_and_surrounding_whitespace_are_accepted` | `self.assertIn('MOVE  accepted to LRS=(2,1)', stdout)` |
| 96 | `PlayCliTests.test_lowercase_and_surrounding_whitespace_are_accepted` | `self.assertIn('TURN: 1\n', stdout)` |
| 101 | `PlayCliTests.test_invalid_input_leaves_state_unchanged` | `self.assertEqual(exit_code, 0)` |
| 102 | `PlayCliTests.test_invalid_input_leaves_state_unchanged` | `self.assertIn('MOVE  rejected: invalid command\n', stdout)` |
| 103 | `PlayCliTests.test_invalid_input_leaves_state_unchanged` | `self.assertIn('POSITION: (1,1)\n', stdout)` |
| 104 | `PlayCliTests.test_invalid_input_leaves_state_unchanged` | `self.assertIn('TURN: 0\n', stdout)` |
| 114 | `PlayCliTests.test_renderer_hides_unknown_cells_bases_resources_and_terrain` | `self.assertEqual(rendered[-1], 'y=1 P ? ? ? ? ? ? ?')` |
| 115 | `PlayCliTests.test_renderer_hides_unknown_cells_bases_resources_and_terrain` | `self.assertIn('y=8 ? ? ? ? ? ? ? H', rendered)` |
| 128 | `PlayCliTests.test_goal_is_visible_from_start_and_player_has_priority` | `self.assertEqual(play.board_lines(start_state)[0], 'y=8 ? ? ? ? ? ? ? H')` |
| 129 | `PlayCliTests.test_goal_is_visible_from_start_and_player_has_priority` | `self.assertEqual(play.board_lines(goal_state)[0], 'y=8 ? ? ? ? ? ? ? P')` |
| 138 | `PlayCliTests.test_blocked_line_uses_known_adjacent_rifts` | `self.assertEqual(play.format_blocked_directions(state), 'N')` |
| 154 | `PlayCliTests.test_turn_messages_cover_outcomes` | `self.assertEqual(play.format_event_messages(rift_state, blocked_event), ['RIFT  discovered: LRS edge (1,1)-N is blocked'])` |
| 158 | `PlayCliTests.test_turn_messages_cover_outcomes` | `self.assertEqual(play.format_event_messages(rift_state, known_event), ['MOVE  rejected: known RIFT blocks N'])` |
| 162 | `PlayCliTests.test_turn_messages_cover_outcomes` | `self.assertEqual(play.format_event_messages(insufficient_state, insufficient_event), ['MOVE  rejected: insufficient fuel'])` |
| 182 | `PlayCliTests.test_turn_messages_cover_supply_results` | `self.assertIn('BASE  refueled: 2 -> 5 at LRS=(2,1)', play.format_event_messages(base_state, base_event))` |
| 186 | `PlayCliTests.test_turn_messages_cover_supply_results` | `self.assertIn('CACHE acquired: fuel +5 -> 7/16 at LRS=(2,1)', play.format_event_messages(resource_state, resource_event))` |
| 205 | `PlayCliTests.test_generation_error_is_reported_separately` | `self.assertEqual(exit_code, 1)` |
| 206 | `PlayCliTests.test_generation_error_is_reported_separately` | `self.assertEqual(stderr, '')` |
| 207 | `PlayCliTests.test_generation_error_is_reported_separately` | `self.assertIn('GENERATION ERROR: requested=99 attempts=100 last_candidate_seed=198 reason=NO_REACHABLE_MAP message=no map', stdout)` |
| 216 | `PlayCliTests.test_same_seed_and_input_produce_same_output` | `self.assertEqual(first, second)` |
| 229 | `PlayCliTests.test_json_log_writes_schema_version_3` | `self.assertEqual(exit_code, 0)` |
| 230 | `PlayCliTests.test_json_log_writes_schema_version_3` | `self.assertEqual(stderr, '')` |
| 231 | `PlayCliTests.test_json_log_writes_schema_version_3` | `self.assertTrue(stdout.endswith('COMMAND> '))` |
| 232 | `PlayCliTests.test_json_log_writes_schema_version_3` | `self.assertEqual(payload['schema_version'], 3)` |
| 233 | `PlayCliTests.test_json_log_writes_schema_version_3` | `self.assertEqual(payload['final_summary']['outcome'], engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)` |
| 234 | `PlayCliTests.test_json_log_writes_schema_version_3` | `self.assertIsNone(payload['generation_error'])` |
| 248 | `PlayCliTests.test_state_panel_uses_fixed_supply_fields` | `self.assertIn('FUEL: 7/16\n', rendered)` |
| 249 | `PlayCliTests.test_state_panel_uses_fixed_supply_fields` | `self.assertIn('LAST SUPPLY: R(3,2)\n', rendered)` |
| 250 | `PlayCliTests.test_state_panel_uses_fixed_supply_fields` | `self.assertIn('USED R: (2,3),(3,2)\n', rendered)` |
| 259 | `PlayCliTests.test_render_state_uses_border_light_map` | `self.assertIn('MAP:\n  +---+---+---+---+---+---+---+---+\n', rendered)` |
| 260 | `PlayCliTests.test_render_state_uses_border_light_map` | `self.assertNotIn('y=8 ', rendered)` |
| 261 | `PlayCliTests.test_render_state_uses_border_light_map` | `self.assertIn('1 \| @   ?   ?   ?   ?   ?   ?   ? \|\n', rendered)` |
| 270 | `PlayCliTests.test_render_state_includes_hud_after_map_and_keeps_legacy_lines` | `self.assertIn('\nHUD:\nSECTOR', rendered)` |
| 271 | `PlayCliTests.test_render_state_includes_hud_after_map_and_keeps_legacy_lines` | `self.assertLess(rendered.index('MAP:\n'), rendered.index('HUD:\n'))` |
| 272 | `PlayCliTests.test_render_state_includes_hud_after_map_and_keeps_legacy_lines` | `self.assertLess(rendered.index('HUD:\n'), rendered.index('SEED:'))` |
| 273 | `PlayCliTests.test_render_state_includes_hud_after_map_and_keeps_legacy_lines` | `self.assertIn('POSITION: (1,1)\n', rendered)` |
| 274 | `PlayCliTests.test_render_state_includes_hud_after_map_and_keeps_legacy_lines` | `self.assertIn('FUEL: 16/16\n', rendered)` |
| 275 | `PlayCliTests.test_render_state_includes_hud_after_map_and_keeps_legacy_lines` | `self.assertIn('STATUS: IN PROGRESS\n', rendered)` |

### `srs/test_contracts.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 36 | `SrsContractTests.test_load_movement_contract_accepts_repository_file` | `self.assertEqual(contract.directions, (Direction.N, Direction.E, Direction.S, Direction.W))` |
| 40 | `SrsContractTests.test_load_initial_values_accepts_local_movement` | `self.assertIs(contract.baseline_observation_mode, ObservationMode.LOCAL_MOVEMENT)` |
| 44 | `SrsContractTests.test_load_default_contracts_cross_checks_baseline` | `self.assertEqual(contracts.initial_values.baseline_cost_mode, contracts.movement.baseline_cost_mode)` |
| 45 | `SrsContractTests.test_load_default_contracts_cross_checks_baseline` | `self.assertEqual(contracts.initial_values.movement_points_per_turn * 10, contracts.movement.movement_cost_budget_raw)` |
| 53 | `SrsContractTests.test_rejects_legacy_local_3x3_in_movement_contract` | `self.assertRaisesRegex(SrsContractError, 'LOCAL_3X3 is legacy')` |
| 59 | `SrsContractTests.test_rejects_legacy_local_3x3_in_initial_values` | `self.assertRaisesRegex(SrsContractError, 'LOCAL_3X3 is legacy')` |
| 64 | `SrsContractTests.test_load_srs_elements_keeps_raw_payload` | `self.assertEqual(contract.schema_version, 1)` |
| 65 | `SrsContractTests.test_load_srs_elements_keeps_raw_payload` | `self.assertEqual(contract.raw['baseline_map_size'], [9, 9])` |
| 69 | `SrsContractTests.test_load_srs_generation_reads_map_sizes` | `self.assertEqual(contract.map_sizes, ((9, 9), (11, 11)))` |
| 70 | `SrsContractTests.test_load_srs_generation_reads_map_sizes` | `self.assertEqual(contract.generation_schema_version, 2)` |
| 75 | `SrsContractTests.test_generation_v1_and_mismatched_baseline_are_rejected` | `self.assertRaisesRegex(SrsContractError, 'generation_schema_version')` |
| 79 | `SrsContractTests.test_generation_v1_and_mismatched_baseline_are_rejected` | `self.assertRaisesRegex(SrsContractError, 'baseline.generation_schema_version')` |
| 83 | `SrsContractTests.test_missing_contract_file_raises_contract_error` | `self.assertRaisesRegex(SrsContractError, 'missing contract file')` |
| 89 | `SrsContractTests.test_invalid_json_raises_contract_error` | `self.assertRaisesRegex(SrsContractError, 'invalid JSON')` |

### `srs/test_display_snapshot.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 18 | `SrsDisplaySnapshotTests.test_srs_display_snapshot_matches_1076_baseline` | `self.assertEqual(rendered, expected_srs_display_snapshot())` |
| 23 | `SrsDisplaySnapshotTests.test_srs_symbol_contract_snapshot` | `self.assertEqual(rendered, expected_srs_symbol_contract_snapshot())` |

### `srs/test_encounter.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 47 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(enemy_group_cost(SrsEnemyTier.TIER1), 1)` |
| 48 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(enemy_group_cost(SrsEnemyTier.TIER2), 2)` |
| 49 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(enemy_group_cost(SrsEnemyTier.TIER3), 3)` |
| 50 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(enemy_group_cost(SrsEnemyTier.TIER4), 5)` |
| 51 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(encounter_group_budget_range(0), (1, 1))` |
| 52 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(encounter_group_budget_range(1), (1, 2))` |
| 53 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(encounter_group_budget_range(2), (2, 3))` |
| 54 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(encounter_group_budget_range(3), (3, 4))` |
| 55 | `SrsEncounterTests.test_group_costs_and_budget_ranges_use_issue_1201_fixed_values` | `self.assertEqual(encounter_group_budget_range(4), (4, 5))` |
| 61 | `SrsEncounterTests.test_issue_1202_fixed_encounter_values_and_nebula_modifier_are_used` | `self.assertEqual(EXPECTED_SRS_TURNS, 4)` |
| 62 | `SrsEncounterTests.test_issue_1202_fixed_encounter_values_and_nebula_modifier_are_used` | `self.assertEqual(ENCOUNTERS_PER_LRS_STEP, 0.75)` |
| 63 | `SrsEncounterTests.test_issue_1202_fixed_encounter_values_and_nebula_modifier_are_used` | `self.assertEqual(BASE_ENCOUNTER_CHANCE_PER_SRS_TURN, 0.18)` |
| 64 | `SrsEncounterTests.test_issue_1202_fixed_encounter_values_and_nebula_modifier_are_used` | `self.assertEqual(terrain_encounter_modifier(SrsTerrainType.NEBULA), 0.7)` |
| 65 | `SrsEncounterTests.test_issue_1202_fixed_encounter_values_and_nebula_modifier_are_used` | `self.assertAlmostEqual(actual_encounter_chance(nebula_state), 0.126)` |
| 70 | `SrsEncounterTests.test_composition_table_uses_issue_1201_fixed_values` | `self.assertEqual([(option.weight_percent, tuple(option.tiers)) for option in danger4], [(40, (SrsEnemyTier.TIER3, SrsEnemyTier.TIER1)), (25, (SrsEnemyTier.TIER2, SrsEnemyTier.TIER2)), (20, (SrsEnemyTier.TIER2, SrsEnemyTier.TIER1, SrsEnemyTier.TIER1)), (10, (SrsEnemyTier.TIER3, SrsEnemyTier.TIER2)), (5, (SrsEnemyTier.TIER4,))])` |
| 89 | `SrsEncounterTests.test_enemy_salvage_drop_chance_is_tier_monotonic` | `self.assertEqual([enemy_salvage_drop_chance(tier) for tier in ordered_tiers], [ENEMY_SALVAGE_DROP_CHANCES[tier] for tier in ordered_tiers])` |
| 93 | `SrsEncounterTests.test_enemy_salvage_drop_chance_is_tier_monotonic` | `self.assertLessEqual(enemy_salvage_drop_chance(SrsEnemyTier.TIER1), enemy_salvage_drop_chance(SrsEnemyTier.TIER2))` |
| 94 | `SrsEncounterTests.test_enemy_salvage_drop_chance_is_tier_monotonic` | `self.assertLessEqual(enemy_salvage_drop_chance(SrsEnemyTier.TIER2), enemy_salvage_drop_chance(SrsEnemyTier.TIER3))` |
| 95 | `SrsEncounterTests.test_enemy_salvage_drop_chance_is_tier_monotonic` | `self.assertLessEqual(enemy_salvage_drop_chance(SrsEnemyTier.TIER3), enemy_salvage_drop_chance(SrsEnemyTier.TIER4))` |
| 100 | `SrsEncounterTests.test_enemy_salvage_drop_roll_success` | `self.assertTrue(resolved)` |
| 101 | `SrsEncounterTests.test_enemy_salvage_drop_roll_success` | `self.assertEqual(payload['enemy_tier'], 'TIER2')` |
| 102 | `SrsEncounterTests.test_enemy_salvage_drop_roll_success` | `self.assertEqual(payload['salvage_drop_chance'], 0.35)` |
| 103 | `SrsEncounterTests.test_enemy_salvage_drop_roll_success` | `self.assertEqual(payload['salvage_drop_roll'], 0.34)` |
| 104 | `SrsEncounterTests.test_enemy_salvage_drop_roll_success` | `self.assertTrue(payload['drop_salvage'])` |
| 109 | `SrsEncounterTests.test_enemy_salvage_drop_roll_failure` | `self.assertFalse(resolved)` |
| 110 | `SrsEncounterTests.test_enemy_salvage_drop_roll_failure` | `self.assertEqual(payload['salvage_drop_chance'], 0.35)` |
| 111 | `SrsEncounterTests.test_enemy_salvage_drop_roll_failure` | `self.assertEqual(payload['salvage_drop_roll'], 0.36)` |
| 112 | `SrsEncounterTests.test_enemy_salvage_drop_roll_failure` | `self.assertFalse(payload['drop_salvage'])` |
| 120 | `SrsEncounterTests.test_enemy_salvage_drop_roll_boundary_equal_chance_is_failure` | `self.assertFalse(resolved)` |
| 121 | `SrsEncounterTests.test_enemy_salvage_drop_roll_boundary_equal_chance_is_failure` | `self.assertFalse(payload['drop_salvage'])` |
| 126 | `SrsEncounterTests.test_spawn_candidates_use_all_passable_warp_points_outside_player_neighbor_ring` | `self.assertEqual(spawn_candidate_points(state), (Position(0, 0), Position(1, 0), Position(2, 0), Position(3, 0), Position(4, 0), Position(5, 0), Position(6, 0), Position(7, 0), Position(8, 0), Position(0, 1), Position(8, 1), Position(0, 2), Position(8, 2), Position(0, 3), Position(8, 3), Position(0, 4), Position(8, 4), Position(0, 5), Position(8, 5), Position(0, 6), Position(8, 6), Position(0, 7), Position(8, 7), Position(0, 8), Position(1, 8), Position(2, 8), Position(3, 8), Position(4, 8), Position(5, 8), Position(6, 8), Position(7, 8), Position(8, 8)))` |
| 182 | `SrsEncounterTests.test_spawn_candidates_exclude_player_cell_and_blocked_warp_points` | `self.assertEqual(spawn_candidate_points(state), (Position(1, 0), Position(2, 0), Position(3, 0), Position(4, 0), Position(5, 0), Position(6, 0), Position(7, 0), Position(8, 0), Position(8, 1), Position(8, 2), Position(8, 3), Position(8, 4), Position(8, 5), Position(8, 6), Position(8, 7)))` |
| 231 | `SrsEncounterTests.test_spawn_keeps_sorted_enemy_tiers_when_candidates_are_sufficient` | `self.assertEqual([(enemy.enemy_id, enemy.tier, enemy.position) for enemy in enemies], [('enemy-1', SrsEnemyTier.TIER1, Position(1, 0)), ('enemy-2', SrsEnemyTier.TIER1, Position(2, 0)), ('enemy-3', SrsEnemyTier.TIER2, Position(3, 0))])` |
| 243 | `SrsEncounterTests.test_fixture_accepts_fixed_encounter_composition_input` | `self.assertEqual(tuple(result.final_state.combat_state.enemies), ('enemy-1', 'enemy-2', 'enemy-3'))` |
| 244 | `SrsEncounterTests.test_fixture_accepts_fixed_encounter_composition_input` | `self.assertEqual(result.summary['combat_enemy_positions'], {'enemy-1': [1, 0], 'enemy-2': [2, 0], 'enemy-3': [3, 0]})` |
| 267 | `SrsEncounterTests.test_encounter_roll_is_suppressed_while_enemy_presence_is_active` | `self.assertEqual(disposition, EncounterRollDisposition.SKIPPED_ENEMY_PRESENCE)` |
| 275 | `SrsEncounterTests.test_movement_turn_without_enemies_requires_encounter_roll` | `self.assertEqual(disposition, EncounterRollDisposition.REQUIRED)` |
| 280 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertEqual(result.final_state.srs_turn, 1)` |
| 281 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertTrue(result.final_state.combat_state.enemy_presence)` |
| 282 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertEqual(result.log.events[0].event_type, 'WAIT_ACCEPTED')` |
| 283 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertEqual(result.log.events[1].event_type, 'ENCOUNTER_ROLLED')` |
| 284 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertAlmostEqual(result.log.events[1].payload['actual_encounter_chance'], 0.126)` |
| 286 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertEqual(spawned_enemy['enemy_id'], 'enemy-1')` |
| 287 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertEqual(spawned_enemy['enemy_tier'], 'TIER2')` |
| 288 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertEqual(spawned_enemy['salvage_drop_chance'], 0.35)` |
| 289 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertEqual(spawned_enemy['salvage_drop_roll'], 0.4346763120373218)` |
| 290 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertFalse(spawned_enemy['drop_salvage'])` |
| 291 | `SrsEncounterTests.test_wait_fixture_can_trigger_nebula_modified_encounter` | `self.assertEqual(result.summary['combat_enemy_salvage_drops'], {'enemy-1': {'enemy_tier': 'TIER2', 'salvage_drop_chance': 0.35, 'salvage_drop_roll': 0.4346763120373218, 'drop_salvage': False}})` |
| 306 | `SrsEncounterTests.test_wait_fixture_suppresses_encounter_when_base_docked` | `self.assertEqual([event.event_type for event in result.log.events], ['WAIT_ACCEPTED'])` |
| 307 | `SrsEncounterTests.test_wait_fixture_suppresses_encounter_when_base_docked` | `self.assertIsNone(result.final_state.combat_state)` |

### `srs/test_encounter_balance.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 61 | `SrsEncounterBalanceTests.test_all_floor_center_player_candidate_distribution_after_warp_flag_expansion` | `self.assertEqual(candidate_summary(state), {'count': 32, 'y_min': 9, 'y_max': 9, 'west': 7, 'east': 7, 'corners': 4, 'min_distance': 4, 'max_distance': 4})` |
| 79 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertLess(len(candidates), len(spawn_candidate_points(replace(make_state(), player_position=Position(4, 4)))))` |
| 80 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertNotIn(Position(8, 3), candidates)` |
| 81 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertNotIn(Position(8, 4), candidates)` |
| 82 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertNotIn(Position(8, 5), candidates)` |
| 83 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertIn(Position(0, 0), candidates)` |
| 84 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertIn(Position(4, 0), candidates)` |
| 85 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertIn(Position(8, 0), candidates)` |
| 86 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertIn(Position(0, 8), candidates)` |
| 87 | `SrsEncounterBalanceTests.test_edge_near_player_excludes_neighbor_ring_but_keeps_other_edge_candidates` | `self.assertGreaterEqual(min((chebyshev_distance(state.player_position, position) for position in candidates)), 2)` |
| 110 | `SrsEncounterBalanceTests.test_rift_blocked_edges_remove_blocked_edge_candidates` | `self.assertEqual(candidate_summary(state), {'count': 15, 'y_min': 8, 'y_max': 0, 'west': 0, 'east': 7, 'corners': 1, 'min_distance': 4, 'max_distance': 4})` |
| 137 | `SrsEncounterBalanceTests.test_fixed_composition_spawn_positions_keep_initial_distance_pressure` | `self.assertEqual([(enemy.enemy_id, enemy.tier, enemy.position) for enemy in enemies], [('enemy-1', SrsEnemyTier.TIER1, Position(0, 0)), ('enemy-2', SrsEnemyTier.TIER1, Position(1, 0)), ('enemy-3', SrsEnemyTier.TIER2, Position(2, 0))])` |
| 145 | `SrsEncounterBalanceTests.test_fixed_composition_spawn_positions_keep_initial_distance_pressure` | `self.assertEqual([chebyshev_distance(state.player_position, enemy.position) for enemy in enemies], [4, 4, 4])` |
| 155 | `SrsEncounterBalanceTests.test_combat_encounter_spawn_cap_fixture_documents_current_spawn_positions` | `self.assertEqual(len(enemies), 3)` |
| 156 | `SrsEncounterBalanceTests.test_combat_encounter_spawn_cap_fixture_documents_current_spawn_positions` | `self.assertEqual(result.summary['combat_enemy_positions'], {'enemy-1': [1, 0], 'enemy-2': [2, 0], 'enemy-3': [3, 0]})` |
| 164 | `SrsEncounterBalanceTests.test_combat_encounter_spawn_cap_fixture_documents_current_spawn_positions` | `self.assertEqual({enemy_id: chebyshev_distance(player_position, enemy.position) for enemy_id, enemy in enemies.items()}, {'enemy-1': 4, 'enemy-2': 4, 'enemy-3': 4})` |

### `srs/test_engine_combat.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 63 | `SrsEngineCombatTests.test_combat_step_moves_to_attack_phase_when_target_available` | `self.assertEqual(result.events[0].event_type, COMBAT_TRANSITIONED)` |
| 64 | `SrsEngineCombatTests.test_combat_step_moves_to_attack_phase_when_target_available` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)` |
| 65 | `SrsEngineCombatTests.test_combat_step_moves_to_attack_phase_when_target_available` | `self.assertEqual(result.state.combat_state.combat_turn, 0)` |
| 70 | `SrsEngineCombatTests.test_bresenham_line_returns_expected_cells` | `self.assertEqual(line, (Position(1, 1), Position(2, 2), Position(3, 2), Position(4, 3)))` |
| 83 | `SrsEngineCombatTests.test_line_of_sight_is_blocked_by_impassable_intermediate_cell` | `self.assertFalse(has_clear_line_of_sight(state, attacker=Position(1, 4), target=Position(3, 4)))` |
| 96 | `SrsEngineCombatTests.test_line_of_sight_ignores_attacker_and_target_cells_for_blocking` | `self.assertTrue(has_clear_line_of_sight(state, attacker=Position(1, 4), target=Position(3, 4)))` |
| 107 | `SrsEngineCombatTests.test_attackable_position_uses_fixed_weapon_range` | `self.assertTrue(is_attackable_position(state, attacker=Position(1, 4), target=Position(4, 4), weapon_type=SrsWeaponType.PHOTON_TORPEDO))` |
| 115 | `SrsEngineCombatTests.test_attackable_position_uses_fixed_weapon_range` | `self.assertFalse(is_attackable_position(state, attacker=Position(1, 4), target=Position(4, 4), weapon_type=SrsWeaponType.PHASER))` |
| 129 | `SrsEngineCombatTests.test_enemy_attackable_positions_enumerates_clear_los_cells` | `self.assertIn(Position(2, 4), positions)` |
| 130 | `SrsEngineCombatTests.test_enemy_attackable_positions_enumerates_clear_los_cells` | `self.assertIn(Position(4, 2), positions)` |
| 131 | `SrsEngineCombatTests.test_enemy_attackable_positions_enumerates_clear_los_cells` | `self.assertIn(Position(6, 6), positions)` |
| 132 | `SrsEngineCombatTests.test_enemy_attackable_positions_enumerates_clear_los_cells` | `self.assertNotIn(Position(4, 4), positions)` |
| 133 | `SrsEngineCombatTests.test_enemy_attackable_positions_enumerates_clear_los_cells` | `self.assertNotIn(Position(1, 4), positions)` |
| 155 | `SrsEngineCombatTests.test_combat_step_skips_attack_phase_without_target` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)` |
| 179 | `SrsEngineCombatTests.test_combat_step_skips_attack_phase_when_line_of_sight_is_blocked` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)` |
| 180 | `SrsEngineCombatTests.test_combat_step_skips_attack_phase_when_line_of_sight_is_blocked` | `self.assertFalse(result.events[0].payload['target_attackable'])` |
| 204 | `SrsEngineCombatTests.test_combat_step_skips_attack_phase_when_target_is_out_of_range` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)` |
| 205 | `SrsEngineCombatTests.test_combat_step_skips_attack_phase_when_target_is_out_of_range` | `self.assertFalse(result.events[0].payload['target_attackable'])` |
| 233 | `SrsEngineCombatTests.test_player_attack_with_torpedo_consumes_ammo_and_removes_destroyed_enemy` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)` |
| 234 | `SrsEngineCombatTests.test_player_attack_with_torpedo_consumes_ammo_and_removes_destroyed_enemy` | `self.assertEqual(result.state.combat_state.player.photon_torpedo_ammo, 5)` |
| 235 | `SrsEngineCombatTests.test_player_attack_with_torpedo_consumes_ammo_and_removes_destroyed_enemy` | `self.assertEqual(result.state.combat_state.enemies, {})` |
| 236 | `SrsEngineCombatTests.test_player_attack_with_torpedo_consumes_ammo_and_removes_destroyed_enemy` | `self.assertIsNone(result.state.combat_state.player_attack_target_id)` |
| 237 | `SrsEngineCombatTests.test_player_attack_with_torpedo_consumes_ammo_and_removes_destroyed_enemy` | `self.assertEqual(result.events[0].payload['player_action'], {'selected_action': 'ATTACK', 'selected_weapon': 'PHOTON_TORPEDO', 'target_enemy_id': 'enemy-1', 'attack_executed': True, 'damage_applied': 3, 'resource_cost': 1, 'resource_type': 'PHOTON_TORPEDO_AMMO', 'target_destroyed': True})` |
| 281 | `SrsEngineCombatTests.test_destroyed_enemy_drop_spawns_salvage_object_without_immediate_reward` | `self.assertFalse(result.state.combat_state.enemy_presence)` |
| 282 | `SrsEngineCombatTests.test_destroyed_enemy_drop_spawns_salvage_object_without_immediate_reward` | `self.assertEqual(result.state.player_state.energy, 3)` |
| 283 | `SrsEngineCombatTests.test_destroyed_enemy_drop_spawns_salvage_object_without_immediate_reward` | `self.assertEqual(result.state.player_state.salvage, 1)` |
| 284 | `SrsEngineCombatTests.test_destroyed_enemy_drop_spawns_salvage_object_without_immediate_reward` | `self.assertEqual(result.state.combat_state.player.photon_torpedo_ammo, 5)` |
| 285 | `SrsEngineCombatTests.test_destroyed_enemy_drop_spawns_salvage_object_without_immediate_reward` | `self.assertIn('enemy-drop-salvage-enemy-3', result.state.objects)` |
| 286 | `SrsEngineCombatTests.test_destroyed_enemy_drop_spawns_salvage_object_without_immediate_reward` | `self.assertEqual(result.state.actual_map.cell_at(Position(3, 4)).object_id, 'enemy-drop-salvage-enemy-3')` |
| 290 | `SrsEngineCombatTests.test_destroyed_enemy_drop_spawns_salvage_object_without_immediate_reward` | `self.assertEqual(result.events[0].payload['player_action']['salvage_drop'], {'reward_source': 'ENEMY_DROP', 'object_id': 'enemy-drop-salvage-enemy-3', 'position': [3, 4], 'enemy_id': 'enemy-3', 'enemy_tier': 'TIER3', 'salvage_value': 2, 'spawned': True})` |
| 334 | `SrsEngineCombatTests.test_destroyed_enemy_drop_ignores_salvage_choice_until_interact` | `self.assertEqual(result.events[0].event_type, COMBAT_TRANSITIONED)` |
| 335 | `SrsEngineCombatTests.test_destroyed_enemy_drop_ignores_salvage_choice_until_interact` | `self.assertEqual(result.state.player_state.durability, 92)` |
| 336 | `SrsEngineCombatTests.test_destroyed_enemy_drop_ignores_salvage_choice_until_interact` | `self.assertEqual(result.state.player_state.salvage, 1)` |
| 337 | `SrsEngineCombatTests.test_destroyed_enemy_drop_ignores_salvage_choice_until_interact` | `self.assertEqual(result.events[0].payload['player_action']['salvage_drop']['spawned'], True)` |
| 371 | `SrsEngineCombatTests.test_destroyed_enemy_without_drop_does_not_change_salvage` | `self.assertEqual(result.state.player_state.salvage, 2)` |
| 372 | `SrsEngineCombatTests.test_destroyed_enemy_without_drop_does_not_change_salvage` | `self.assertNotIn('salvage_drop', result.events[0].payload['player_action'])` |
| 400 | `SrsEngineCombatTests.test_counterattack_destroyed_enemy_drop_spawns_salvage_object` | `self.assertFalse(result.state.combat_state.enemy_presence)` |
| 401 | `SrsEngineCombatTests.test_counterattack_destroyed_enemy_drop_spawns_salvage_object` | `self.assertEqual(result.state.player_state.salvage, 0)` |
| 402 | `SrsEngineCombatTests.test_counterattack_destroyed_enemy_drop_spawns_salvage_object` | `self.assertEqual(result.state.actual_map.cell_at(Position(2, 4)).object_id, 'enemy-drop-salvage-enemy-2')` |
| 406 | `SrsEngineCombatTests.test_counterattack_destroyed_enemy_drop_spawns_salvage_object` | `self.assertEqual(result.events[0].payload['enemy_actions'][0]['reaction']['salvage_drop'], {'reward_source': 'ENEMY_DROP', 'object_id': 'enemy-drop-salvage-enemy-2', 'position': [2, 4], 'enemy_id': 'enemy-2', 'enemy_tier': 'TIER2', 'salvage_value': 1, 'spawned': True})` |
| 443 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertIsNone(combat.player_attack_target_id)` |
| 444 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(combat.enemy_presence, has_follower)` |
| 445 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(list(combat.enemies), ['follower'] if has_follower else [])` |
| 446 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(combat.phase, SrsCombatPhase.PLAYER_MOVEMENT)` |
| 447 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(combat.combat_turn, 1)` |
| 448 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(result.state.player_state, combat.player)` |
| 449 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(combat.player.energy, 6)` |
| 450 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(combat.player.durability, 90 if has_follower else 94)` |
| 451 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual([a['enemy_id'] for a in payload['enemy_actions']], ['first', 'follower'] if has_follower else ['first'])` |
| 453 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertTrue(payload['enemy_presence'])` |
| 454 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertTrue(payload['target_available'])` |
| 455 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertTrue(payload['enemy_actions'][0]['reaction']['salvage_drop']['spawned'])` |
| 456 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(result.state.actual_map.cell_at(Position(2, 4)).object_id, 'enemy-drop-salvage-first')` |
| 458 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(state.combat_state.player_attack_target_id, 'first')` |
| 459 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertEqual(state.combat_state.enemies['first'].durability, 1)` |
| 460 | `SrsEngineCombatTests.test_counterattack_clears_destroyed_target_with_or_without_following_enemy` | `self.assertIsNone(state.actual_map.cell_at(Position(2, 4)).object_id)` |
| 477 | `SrsEngineCombatTests.test_counterattack_preserves_other_selected_target` | `self.assertEqual(result.state.combat_state.player_attack_target_id, 'target')` |
| 478 | `SrsEngineCombatTests.test_counterattack_preserves_other_selected_target` | `self.assertEqual(list(result.state.combat_state.enemies), ['target'])` |
| 479 | `SrsEngineCombatTests.test_counterattack_preserves_other_selected_target` | `self.assertEqual([a['enemy_id'] for a in result.events[0].payload['enemy_actions']], ['first', 'target'])` |
| 514 | `SrsEngineCombatTests.test_destroyed_enemy_drop_skips_on_object_id_collision` | `self.assertFalse(result.state.combat_state.enemy_presence)` |
| 515 | `SrsEngineCombatTests.test_destroyed_enemy_drop_skips_on_object_id_collision` | `self.assertIsNone(result.state.actual_map.cell_at(Position(3, 4)).object_id)` |
| 516 | `SrsEngineCombatTests.test_destroyed_enemy_drop_skips_on_object_id_collision` | `self.assertEqual(result.state.objects['enemy-drop-salvage-enemy-3'].position, Position(6, 6))` |
| 520 | `SrsEngineCombatTests.test_destroyed_enemy_drop_skips_on_object_id_collision` | `self.assertEqual(result.events[0].payload['player_action']['salvage_drop'], {'reward_source': 'ENEMY_DROP', 'object_id': 'enemy-drop-salvage-enemy-3', 'position': [3, 4], 'enemy_id': 'enemy-3', 'enemy_tier': 'TIER3', 'salvage_value': 2, 'spawned': False, 'skip_reason': 'OBJECT_ID_COLLISION'})` |
| 560 | `SrsEngineCombatTests.test_player_attack_with_phaser_consumes_energy_and_applies_fixed_damage` | `self.assertEqual(result.state.combat_state.player.energy, 5)` |
| 561 | `SrsEngineCombatTests.test_player_attack_with_phaser_consumes_energy_and_applies_fixed_damage` | `self.assertEqual(result.state.combat_state.enemies['enemy-1'].durability, 4)` |
| 562 | `SrsEngineCombatTests.test_player_attack_with_phaser_consumes_energy_and_applies_fixed_damage` | `self.assertEqual(result.events[0].payload['player_action']['damage_applied'], 1)` |
| 584 | `SrsEngineCombatTests.test_player_attack_can_skip_without_consuming_resources` | `self.assertEqual(result.state.combat_state.player.energy, combat_state.player.energy)` |
| 585 | `SrsEngineCombatTests.test_player_attack_can_skip_without_consuming_resources` | `self.assertEqual(result.state.combat_state.player.photon_torpedo_ammo, combat_state.player.photon_torpedo_ammo)` |
| 589 | `SrsEngineCombatTests.test_player_attack_can_skip_without_consuming_resources` | `self.assertEqual(result.events[0].payload['player_action']['selected_action'], 'SKIP')` |
| 611 | `SrsEngineCombatTests.test_enemy_action_advances_combat_turn_and_recovers_energy` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_MOVEMENT)` |
| 612 | `SrsEngineCombatTests.test_enemy_action_advances_combat_turn_and_recovers_energy` | `self.assertEqual(result.state.combat_state.combat_turn, 1)` |
| 613 | `SrsEngineCombatTests.test_enemy_action_advances_combat_turn_and_recovers_energy` | `self.assertEqual(result.state.combat_state.player.energy, 6)` |
| 640 | `SrsEngineCombatTests.test_combat_state_normalizes_enemy_order_by_tier` | `self.assertEqual(tuple(combat_state.enemies), ('enemy-1', 'enemy-2', 'enemy-4'))` |
| 685 | `SrsEngineCombatTests.test_multiple_enemy_actions_follow_tier_ascending_order` | `self.assertEqual([action['enemy_id'] for action in enemy_actions], ['enemy-1', 'enemy-2', 'enemy-4'])` |
| 689 | `SrsEngineCombatTests.test_multiple_enemy_actions_follow_tier_ascending_order` | `self.assertEqual(result.state.combat_state.player.energy, 4)` |
| 690 | `SrsEngineCombatTests.test_multiple_enemy_actions_follow_tier_ascending_order` | `self.assertEqual(result.state.combat_state.enemies['enemy-1'].durability, 2)` |
| 691 | `SrsEngineCombatTests.test_multiple_enemy_actions_follow_tier_ascending_order` | `self.assertEqual(result.state.combat_state.enemies['enemy-2'].durability, 4)` |
| 692 | `SrsEngineCombatTests.test_multiple_enemy_actions_follow_tier_ascending_order` | `self.assertEqual(result.state.combat_state.enemies['enemy-4'].durability, 11)` |
| 755 | `SrsEngineCombatTests.test_three_enemy_pressure_can_exhaust_counterattacks_on_second_turn` | `self.assertEqual(result.events[1].payload['player_energy_after'], 3)` |
| 756 | `SrsEngineCombatTests.test_three_enemy_pressure_can_exhaust_counterattacks_on_second_turn` | `self.assertEqual(result.events[4].payload['player_energy_after'], 1)` |
| 757 | `SrsEngineCombatTests.test_three_enemy_pressure_can_exhaust_counterattacks_on_second_turn` | `self.assertEqual([action['reaction']['resolved_reaction'] for action in result.events[4].payload['enemy_actions']], ['COUNTERATTACK', 'COUNTERATTACK', 'DEFEND'])` |
| 761 | `SrsEngineCombatTests.test_three_enemy_pressure_can_exhaust_counterattacks_on_second_turn` | `self.assertTrue(result.events[4].payload['enemy_actions'][2]['reaction']['fallback_to_defend'])` |
| 787 | `SrsEngineCombatTests.test_enemy_action_moves_to_lowest_total_movement_cost_attack_cell` | `self.assertEqual(enemy_action['target_attackable_position'], [2, 3])` |
| 788 | `SrsEngineCombatTests.test_enemy_action_moves_to_lowest_total_movement_cost_attack_cell` | `self.assertEqual(enemy_action['planned_path'], [[0, 3], [1, 3], [2, 3]])` |
| 789 | `SrsEngineCombatTests.test_enemy_action_moves_to_lowest_total_movement_cost_attack_cell` | `self.assertEqual(result.state.combat_state.enemies['enemy-1'].position, Position(2, 3))` |
| 815 | `SrsEngineCombatTests.test_enemy_action_uses_deterministic_cell_order_for_equal_cost_targets` | `self.assertEqual(enemy_action['target_attackable_position'], [4, 3])` |
| 816 | `SrsEngineCombatTests.test_enemy_action_uses_deterministic_cell_order_for_equal_cost_targets` | `self.assertEqual(enemy_action['planned_path'], [[0, 3], [1, 3], [2, 3], [3, 3], [4, 3]])` |
| 820 | `SrsEngineCombatTests.test_enemy_action_uses_deterministic_cell_order_for_equal_cost_targets` | `self.assertEqual(enemy_action['moved_path'], [[0, 3], [1, 3], [2, 3]])` |
| 821 | `SrsEngineCombatTests.test_enemy_action_uses_deterministic_cell_order_for_equal_cost_targets` | `self.assertEqual(result.state.combat_state.enemies['enemy-1'].position, Position(2, 3))` |
| 845 | `SrsEngineCombatTests.test_enemy_attack_defend_halves_damage_and_rounds_up` | `self.assertEqual(enemy_action['reaction']['resolved_reaction'], 'DEFEND')` |
| 846 | `SrsEngineCombatTests.test_enemy_attack_defend_halves_damage_and_rounds_up` | `self.assertEqual(enemy_action['reaction']['damage_to_player'], 4)` |
| 847 | `SrsEngineCombatTests.test_enemy_attack_defend_halves_damage_and_rounds_up` | `self.assertEqual(result.state.combat_state.player.durability, 96)` |
| 872 | `SrsEngineCombatTests.test_enemy_attack_counterattack_uses_phaser_and_full_enemy_damage` | `self.assertEqual(enemy_action['reaction']['resolved_reaction'], 'COUNTERATTACK')` |
| 873 | `SrsEngineCombatTests.test_enemy_attack_counterattack_uses_phaser_and_full_enemy_damage` | `self.assertEqual(enemy_action['reaction']['counterattack_damage'], 1)` |
| 874 | `SrsEngineCombatTests.test_enemy_attack_counterattack_uses_phaser_and_full_enemy_damage` | `self.assertEqual(enemy_action['reaction']['damage_to_player'], 6)` |
| 875 | `SrsEngineCombatTests.test_enemy_attack_counterattack_uses_phaser_and_full_enemy_damage` | `self.assertEqual(result.state.combat_state.player.durability, 94)` |
| 876 | `SrsEngineCombatTests.test_enemy_attack_counterattack_uses_phaser_and_full_enemy_damage` | `self.assertEqual(result.state.combat_state.player.energy, 6)` |
| 877 | `SrsEngineCombatTests.test_enemy_attack_counterattack_uses_phaser_and_full_enemy_damage` | `self.assertEqual(result.state.combat_state.enemies['enemy-1'].durability, 2)` |
| 903 | `SrsEngineCombatTests.test_enemy_attack_counterattack_falls_back_to_defend_when_energy_is_insufficient` | `self.assertEqual(result.events[0].payload['enemy_actions'][0]['reaction']['resolved_reaction'], 'DEFEND')` |
| 904 | `SrsEngineCombatTests.test_enemy_attack_counterattack_falls_back_to_defend_when_energy_is_insufficient` | `self.assertEqual(result.state.combat_state.player.energy, 1)` |
| 905 | `SrsEngineCombatTests.test_enemy_attack_counterattack_falls_back_to_defend_when_energy_is_insufficient` | `self.assertEqual(result.state.combat_state.player.durability, 97)` |
| 928 | `SrsEngineCombatTests.test_warp_exit_rejected_while_enemy_presence_true` | `self.assertEqual(result.events[0].event_type, WARP_EXIT_REJECTED)` |
| 929 | `SrsEngineCombatTests.test_warp_exit_rejected_while_enemy_presence_true` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_ENEMY_PRESENCE')` |
| 930 | `SrsEngineCombatTests.test_warp_exit_rejected_while_enemy_presence_true` | `self.assertEqual(result.state, state)` |

### `srs/test_engine_interaction.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 43 | `SrsEngineInteractionTests.test_resource_cache_refuels_and_consumes` | `self.assertEqual(result.state.fuel, 5)` |
| 44 | `SrsEngineInteractionTests.test_resource_cache_refuels_and_consumes` | `self.assertEqual(result.state.srs_turn, 1)` |
| 45 | `SrsEngineInteractionTests.test_resource_cache_refuels_and_consumes` | `self.assertTrue(result.state.objects['resource-cache-1'].consumed)` |
| 46 | `SrsEngineInteractionTests.test_resource_cache_refuels_and_consumes` | `self.assertIn('resource-cache-1', result.state.persistent_state.consumed_object_ids)` |
| 47 | `SrsEngineInteractionTests.test_resource_cache_refuels_and_consumes` | `self.assertEqual([event.event_type for event in result.events], [INTERACT_ACCEPTED, OBJECT_CONSUMED])` |
| 58 | `SrsEngineInteractionTests.test_resource_cache_uses_issue_fixed_restore_value` | `self.assertEqual(result.events[0].payload['fuel_delta'], 3)` |
| 59 | `SrsEngineInteractionTests.test_resource_cache_uses_issue_fixed_restore_value` | `self.assertEqual(result.events[1].payload['fuel_restore'], 3)` |
| 70 | `SrsEngineInteractionTests.test_resource_cache_caps_at_max_fuel` | `self.assertEqual(result.state.fuel, 9)` |
| 71 | `SrsEngineInteractionTests.test_resource_cache_caps_at_max_fuel` | `self.assertEqual(result.events[0].payload['fuel_delta'], 1)` |
| 82 | `SrsEngineInteractionTests.test_resource_cache_full_fuel_does_not_consume` | `self.assertEqual(result.events[0].event_type, INTERACT_REJECTED)` |
| 83 | `SrsEngineInteractionTests.test_resource_cache_full_fuel_does_not_consume` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_NO_EFFECT')` |
| 84 | `SrsEngineInteractionTests.test_resource_cache_full_fuel_does_not_consume` | `self.assertEqual(result.state, state)` |
| 106 | `SrsEngineInteractionTests.test_resource_cache_revisit_remains_consumed` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_ALREADY_CONSUMED')` |
| 107 | `SrsEngineInteractionTests.test_resource_cache_revisit_remains_consumed` | `self.assertEqual(result.state, consumed_state)` |
| 127 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | `self.assertEqual(result.state.fuel, 9)` |
| 128 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | `self.assertEqual(result.state.player_state.durability, 100)` |
| 129 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | `self.assertEqual(result.state.player_state.energy, 6)` |
| 130 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | `self.assertEqual(result.state.player_state.photon_torpedo_ammo, 6)` |
| 131 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | `self.assertEqual(result.state.srs_turn, 1)` |
| 132 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | `self.assertTrue(result.state.objects['station-1'].activated)` |
| 133 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | `self.assertIn('station-1', result.state.persistent_state.activated_object_ids)` |
| 134 | `SrsEngineInteractionTests.test_station_recovers_all_resources_to_max` | `self.assertEqual([event.event_type for event in result.events], [INTERACT_ACCEPTED, STATION_ACTIVATED])` |
| 157 | `SrsEngineInteractionTests.test_station_reusable` | `self.assertEqual(result.events[0].payload['outcome'], 'ACCEPTED')` |
| 158 | `SrsEngineInteractionTests.test_station_reusable` | `self.assertEqual(result.state.fuel, 9)` |
| 169 | `SrsEngineInteractionTests.test_station_requires_adjacent` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_WRONG_RANGE')` |
| 170 | `SrsEngineInteractionTests.test_station_requires_adjacent` | `self.assertEqual(result.state, state)` |
| 189 | `SrsEngineInteractionTests.test_station_can_buy_base_upgrade` | `self.assertEqual(result.events[0].payload['outcome'], 'ACCEPTED')` |
| 190 | `SrsEngineInteractionTests.test_station_can_buy_base_upgrade` | `self.assertEqual(result.state.player_state.salvage, 0)` |
| 191 | `SrsEngineInteractionTests.test_station_can_buy_base_upgrade` | `self.assertEqual(result.state.player_state.defense, 2)` |
| 192 | `SrsEngineInteractionTests.test_station_can_buy_base_upgrade` | `self.assertEqual(result.events[0].payload['selected_upgrade'], 'DEFENSE')` |
| 203 | `SrsEngineInteractionTests.test_salvage_store_only_adds_inventory` | `self.assertTrue(result.state.objects['salvage-1'].consumed)` |
| 204 | `SrsEngineInteractionTests.test_salvage_store_only_adds_inventory` | `self.assertIn('salvage-1', result.state.persistent_state.consumed_object_ids)` |
| 205 | `SrsEngineInteractionTests.test_salvage_store_only_adds_inventory` | `self.assertEqual(result.state.srs_turn, 1)` |
| 206 | `SrsEngineInteractionTests.test_salvage_store_only_adds_inventory` | `self.assertEqual(result.events[0].payload['fuel_delta'], 0)` |
| 207 | `SrsEngineInteractionTests.test_salvage_store_only_adds_inventory` | `self.assertEqual(result.state.player_state.salvage, 1)` |
| 208 | `SrsEngineInteractionTests.test_salvage_store_only_adds_inventory` | `self.assertEqual(result.events[0].payload['selected_salvage_choice'], 'STORE_ONLY')` |
| 224 | `SrsEngineInteractionTests.test_salvage_recover_energy_adds_inventory_and_caps_no_overflow` | `self.assertEqual(result.state.player_state.energy, 6)` |
| 225 | `SrsEngineInteractionTests.test_salvage_recover_energy_adds_inventory_and_caps_no_overflow` | `self.assertEqual(result.state.player_state.salvage, 1)` |
| 226 | `SrsEngineInteractionTests.test_salvage_recover_energy_adds_inventory_and_caps_no_overflow` | `self.assertEqual(result.events[0].payload['energy_delta'], 1)` |
| 242 | `SrsEngineInteractionTests.test_salvage_recover_photon_torpedo_ammo_adds_inventory_and_caps_no_overflow` | `self.assertEqual(result.state.player_state.photon_torpedo_ammo, 6)` |
| 243 | `SrsEngineInteractionTests.test_salvage_recover_photon_torpedo_ammo_adds_inventory_and_caps_no_overflow` | `self.assertEqual(result.state.player_state.salvage, 1)` |
| 244 | `SrsEngineInteractionTests.test_salvage_recover_photon_torpedo_ammo_adds_inventory_and_caps_no_overflow` | `self.assertEqual(result.events[0].payload['photon_torpedo_ammo_delta'], 1)` |
| 260 | `SrsEngineInteractionTests.test_salvage_recover_durability_is_rejected_without_consuming_object` | `self.assertEqual(result.events[0].event_type, INTERACT_REJECTED)` |
| 261 | `SrsEngineInteractionTests.test_salvage_recover_durability_is_rejected_without_consuming_object` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_UNSUPPORTED_SALVAGE_CHOICE')` |
| 262 | `SrsEngineInteractionTests.test_salvage_recover_durability_is_rejected_without_consuming_object` | `self.assertEqual(result.state.srs_turn, 0)` |
| 263 | `SrsEngineInteractionTests.test_salvage_recover_durability_is_rejected_without_consuming_object` | `self.assertEqual(result.state.player_state.durability, 92)` |
| 264 | `SrsEngineInteractionTests.test_salvage_recover_durability_is_rejected_without_consuming_object` | `self.assertEqual(result.state.player_state.salvage, 0)` |
| 265 | `SrsEngineInteractionTests.test_salvage_recover_durability_is_rejected_without_consuming_object` | `self.assertFalse(result.state.objects['salvage-1'].consumed)` |
| 266 | `SrsEngineInteractionTests.test_salvage_recover_durability_is_rejected_without_consuming_object` | `self.assertNotIn('salvage-1', result.state.persistent_state.consumed_object_ids)` |
| 299 | `SrsEngineInteractionTests.test_enemy_drop_salvage_interaction_uses_enemy_tier_reward_profile` | `self.assertEqual(result.state.player_state.energy, 6)` |
| 300 | `SrsEngineInteractionTests.test_enemy_drop_salvage_interaction_uses_enemy_tier_reward_profile` | `self.assertEqual(result.state.player_state.salvage, 3)` |
| 301 | `SrsEngineInteractionTests.test_enemy_drop_salvage_interaction_uses_enemy_tier_reward_profile` | `self.assertEqual(result.events[0].payload['reward_source'], 'ENEMY_DROP')` |
| 302 | `SrsEngineInteractionTests.test_enemy_drop_salvage_interaction_uses_enemy_tier_reward_profile` | `self.assertEqual(result.events[0].payload['salvage_value'], 2)` |
| 335 | `SrsEngineInteractionTests.test_enemy_drop_salvage_rejects_unsupported_choice` | `self.assertEqual(result.events[0].event_type, INTERACT_REJECTED)` |
| 336 | `SrsEngineInteractionTests.test_enemy_drop_salvage_rejects_unsupported_choice` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_UNSUPPORTED_SALVAGE_CHOICE')` |
| 337 | `SrsEngineInteractionTests.test_enemy_drop_salvage_rejects_unsupported_choice` | `self.assertFalse(result.state.objects['enemy-drop-salvage-enemy-1'].consumed)` |
| 348 | `SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn` | `self.assertEqual(result.state.srs_turn, 0)` |
| 349 | `SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn` | `self.assertEqual(result.state, state)` |
| 360 | `SrsEngineInteractionTests.test_interact_accepted_consumes_one_turn` | `self.assertEqual(result.state.srs_turn, 1)` |
| 372 | `SrsEngineInteractionTests.test_interaction_log_fields` | `self.assertEqual(set(payload), {'command_type', 'object_id', 'object_type', 'interaction_range', 'effect', 'position', 'fuel_before', 'fuel_after', 'fuel_delta', 'outcome'})` |
| 387 | `SrsEngineInteractionTests.test_interaction_log_fields` | `self.assertEqual(payload['object_id'], 'resource-cache-1')` |
| 388 | `SrsEngineInteractionTests.test_interaction_log_fields` | `self.assertEqual(payload['object_type'], 'RESOURCE_CACHE')` |
| 389 | `SrsEngineInteractionTests.test_interaction_log_fields` | `self.assertEqual(payload['interaction_range'], 'SAME_CELL')` |
| 390 | `SrsEngineInteractionTests.test_interaction_log_fields` | `self.assertEqual(payload['effect'], 'REFUEL_PARTIAL')` |

### `srs/test_engine_movement.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 174 | `SrsEngineMovementTests.test_step_position_moves_north_by_increasing_y` | `self.assertEqual(_step_position(Position(4, 0), Direction.N), Position(4, 1))` |
| 177 | `SrsEngineMovementTests.test_step_position_moves_south_by_decreasing_y` | `self.assertEqual(_step_position(Position(4, 1), Direction.S), Position(4, 0))` |
| 188 | `SrsEngineMovementTests.test_move_route_consumes_one_turn` | `self.assertEqual(result.state.srs_turn, 1)` |
| 199 | `SrsEngineMovementTests.test_wait_consumes_one_turn_without_moving` | `self.assertEqual(result.state.srs_turn, 1)` |
| 200 | `SrsEngineMovementTests.test_wait_consumes_one_turn_without_moving` | `self.assertEqual(result.state.player_position, state.player_position)` |
| 201 | `SrsEngineMovementTests.test_wait_consumes_one_turn_without_moving` | `self.assertEqual(result.state.fuel, 7)` |
| 202 | `SrsEngineMovementTests.test_wait_consumes_one_turn_without_moving` | `self.assertEqual(result.events[0].event_type, WAIT_ACCEPTED)` |
| 203 | `SrsEngineMovementTests.test_wait_consumes_one_turn_without_moving` | `self.assertEqual(result.events[0].payload['outcome'], 'ACCEPTED')` |
| 214 | `SrsEngineMovementTests.test_turn_only_does_not_consume_fuel` | `self.assertEqual(result.state.fuel, 7)` |
| 215 | `SrsEngineMovementTests.test_turn_only_does_not_consume_fuel` | `self.assertEqual(result.events[0].payload['fuel_delta'], 0)` |
| 216 | `SrsEngineMovementTests.test_turn_only_does_not_consume_fuel` | `self.assertEqual(result.events[0].payload['fuel_before'], 7)` |
| 217 | `SrsEngineMovementTests.test_turn_only_does_not_consume_fuel` | `self.assertEqual(result.events[0].payload['fuel_after'], 7)` |
| 220 | `SrsEngineMovementTests.test_fuel_delta_for_turn_only_is_zero` | `self.assertEqual(fuel_delta_for_movement_raw_cost(40, cost_mode=CostMode.TURN_ONLY, contracts=self.contracts), 0)` |
| 242 | `SrsEngineMovementTests.test_fuel_delta_for_shared_fuel_uses_ceil_raw_cost_div_denominator` | `self.assertEqual(fuel_delta_for_movement_raw_cost(movement_raw_cost, cost_mode=CostMode.SHARED_FUEL, contracts=self.contracts), expected_delta)` |
| 252 | `SrsEngineMovementTests.test_fuel_delta_rejects_negative_raw_cost` | `self.assertRaisesRegex(SrsMovementError, 'movement_raw_cost must be non-negative')` |
| 271 | `SrsEngineMovementTests.test_move_route_executes_longest_prefix_within_budget` | `self.assertEqual(result.state.player_position, Position(4, 4))` |
| 272 | `SrsEngineMovementTests.test_move_route_executes_longest_prefix_within_budget` | `self.assertEqual(result.events[0].event_type, MOVE_ACCEPTED)` |
| 273 | `SrsEngineMovementTests.test_move_route_executes_longest_prefix_within_budget` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 40)` |
| 274 | `SrsEngineMovementTests.test_move_route_executes_longest_prefix_within_budget` | `self.assertEqual(result.events[0].payload['outcome'], 'BUDGET_EXHAUSTED')` |
| 288 | `SrsEngineMovementTests.test_debris_cost_shortens_movement` | `self.assertEqual(result.state.player_position, Position(4, 3))` |
| 289 | `SrsEngineMovementTests.test_debris_cost_shortens_movement` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 40)` |
| 303 | `SrsEngineMovementTests.test_asteroid_field_cost_shortens_movement` | `self.assertEqual(result.state.player_position, Position(4, 2))` |
| 304 | `SrsEngineMovementTests.test_asteroid_field_cost_shortens_movement` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 40)` |
| 323 | `SrsEngineMovementTests.test_stop_before_first_blocked_cell` | `self.assertEqual(result.state.player_position, state.player_position)` |
| 324 | `SrsEngineMovementTests.test_stop_before_first_blocked_cell` | `self.assertEqual(result.state.srs_turn, 1)` |
| 325 | `SrsEngineMovementTests.test_stop_before_first_blocked_cell` | `self.assertEqual(result.events[0].event_type, STOPPED_BEFORE_IMPASSABLE)` |
| 326 | `SrsEngineMovementTests.test_stop_before_first_blocked_cell` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 0)` |
| 327 | `SrsEngineMovementTests.test_stop_before_first_blocked_cell` | `self.assertEqual(result.events[0].payload['observation_updates'], [])` |
| 339 | `SrsEngineMovementTests.test_turn_only_payload_contains_fuel_before_and_after` | `self.assertEqual(result.events[0].payload['cost_mode'], 'TURN_ONLY')` |
| 340 | `SrsEngineMovementTests.test_turn_only_payload_contains_fuel_before_and_after` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 40)` |
| 341 | `SrsEngineMovementTests.test_turn_only_payload_contains_fuel_before_and_after` | `self.assertEqual(result.events[0].payload['fuel_delta'], 0)` |
| 342 | `SrsEngineMovementTests.test_turn_only_payload_contains_fuel_before_and_after` | `self.assertEqual(result.events[0].payload['fuel_before'], 2)` |
| 343 | `SrsEngineMovementTests.test_turn_only_payload_contains_fuel_before_and_after` | `self.assertEqual(result.events[0].payload['fuel_after'], 2)` |
| 355 | `SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10` | `self.assertEqual(result.state.fuel, 3)` |
| 356 | `SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10` | `self.assertEqual(result.events[0].payload['cost_mode'], 'SHARED_FUEL')` |
| 357 | `SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 40)` |
| 358 | `SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10` | `self.assertEqual(result.events[0].payload['fuel_delta'], -4)` |
| 359 | `SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10` | `self.assertEqual(result.events[0].payload['fuel_before'], 7)` |
| 360 | `SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10` | `self.assertEqual(result.events[0].payload['fuel_after'], 3)` |
| 372 | `SrsEngineMovementTests.test_shared_fuel_clamps_state_fuel_to_zero` | `self.assertEqual(result.state.fuel, 0)` |
| 384 | `SrsEngineMovementTests.test_shared_fuel_payload_keeps_rule_delta_even_when_clamped` | `self.assertEqual(result.events[0].payload['fuel_before'], 2)` |
| 385 | `SrsEngineMovementTests.test_shared_fuel_payload_keeps_rule_delta_even_when_clamped` | `self.assertEqual(result.events[0].payload['fuel_delta'], -4)` |
| 386 | `SrsEngineMovementTests.test_shared_fuel_payload_keeps_rule_delta_even_when_clamped` | `self.assertEqual(result.events[0].payload['fuel_after'], 0)` |
| 400 | `SrsEngineMovementTests.test_stop_before_after_partial_movement` | `self.assertEqual(result.state.player_position, Position(4, 2))` |
| 401 | `SrsEngineMovementTests.test_stop_before_after_partial_movement` | `self.assertEqual(result.events[0].event_type, STOPPED_BEFORE_IMPASSABLE)` |
| 402 | `SrsEngineMovementTests.test_stop_before_after_partial_movement` | `self.assertEqual(result.events[0].payload['blocked_position'], [4, 3])` |
| 403 | `SrsEngineMovementTests.test_stop_before_after_partial_movement` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 20)` |
| 425 | `SrsEngineMovementTests.test_shared_fuel_first_blocked_cell_costs_zero_fuel` | `self.assertEqual(result.state.fuel, 5)` |
| 426 | `SrsEngineMovementTests.test_shared_fuel_first_blocked_cell_costs_zero_fuel` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 0)` |
| 427 | `SrsEngineMovementTests.test_shared_fuel_first_blocked_cell_costs_zero_fuel` | `self.assertEqual(result.events[0].payload['fuel_delta'], 0)` |
| 428 | `SrsEngineMovementTests.test_shared_fuel_first_blocked_cell_costs_zero_fuel` | `self.assertEqual(result.events[0].payload['fuel_before'], 5)` |
| 429 | `SrsEngineMovementTests.test_shared_fuel_first_blocked_cell_costs_zero_fuel` | `self.assertEqual(result.events[0].payload['fuel_after'], 5)` |
| 441 | `SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only` | `self.assertEqual(result.state.fuel, 3)` |
| 442 | `SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only` | `self.assertEqual(result.events[0].event_type, STOPPED_BEFORE_IMPASSABLE)` |
| 443 | `SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 20)` |
| 444 | `SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only` | `self.assertEqual(result.events[0].payload['fuel_delta'], -2)` |
| 445 | `SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only` | `self.assertEqual(result.events[0].payload['fuel_after'], 3)` |
| 459 | `SrsEngineMovementTests.test_budget_stop_is_move_accepted_not_blocked` | `self.assertEqual(result.events[0].event_type, MOVE_ACCEPTED)` |
| 460 | `SrsEngineMovementTests.test_budget_stop_is_move_accepted_not_blocked` | `self.assertIsNone(result.events[0].payload['blocked_position'])` |
| 461 | `SrsEngineMovementTests.test_budget_stop_is_move_accepted_not_blocked` | `self.assertEqual(result.events[0].payload['outcome'], 'BUDGET_EXHAUSTED')` |
| 476 | `SrsEngineMovementTests.test_shared_fuel_budget_stop_counts_executed_prefix_only` | `self.assertEqual(result.state.fuel, 2)` |
| 477 | `SrsEngineMovementTests.test_shared_fuel_budget_stop_counts_executed_prefix_only` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 40)` |
| 478 | `SrsEngineMovementTests.test_shared_fuel_budget_stop_counts_executed_prefix_only` | `self.assertEqual(result.events[0].payload['fuel_delta'], -4)` |
| 479 | `SrsEngineMovementTests.test_shared_fuel_budget_stop_counts_executed_prefix_only` | `self.assertEqual(result.events[0].payload['fuel_after'], 2)` |
| 490 | `SrsEngineMovementTests.test_successful_steps_update_observation` | `self.assertEqual([event.event_type for event in result.events], [MOVE_ACCEPTED, OBSERVATION_UPDATED, OBSERVATION_UPDATED])` |
| 491 | `SrsEngineMovementTests.test_successful_steps_update_observation` | `self.assertEqual(result.events[0].payload['observation_updates'], [[4, 1], [4, 2]])` |
| 492 | `SrsEngineMovementTests.test_successful_steps_update_observation` | `self.assertEqual(result.state.known_state.visited_cells, frozenset({Position(4, 1), Position(4, 2)}))` |
| 503 | `SrsEngineMovementTests.test_partial_blocked_updates_observation_for_entered_cells_only` | `self.assertEqual([event.event_type for event in result.events], [STOPPED_BEFORE_IMPASSABLE, OBSERVATION_UPDATED, OBSERVATION_UPDATED])` |
| 504 | `SrsEngineMovementTests.test_partial_blocked_updates_observation_for_entered_cells_only` | `self.assertEqual(result.events[0].payload['observation_updates'], [[4, 1], [4, 2]])` |
| 505 | `SrsEngineMovementTests.test_partial_blocked_updates_observation_for_entered_cells_only` | `self.assertNotIn(Position(4, 3), result.state.known_state.visited_cells)` |
| 516 | `SrsEngineMovementTests.test_rejected_command_no_turn_no_observation` | `self.assertEqual(result.state, state)` |
| 517 | `SrsEngineMovementTests.test_rejected_command_no_turn_no_observation` | `self.assertEqual(len(result.state.known_state.discovered_cells), 0)` |
| 518 | `SrsEngineMovementTests.test_rejected_command_no_turn_no_observation` | `self.assertEqual([event.event_type for event in result.events], [INTERACT_REJECTED])` |
| 530 | `SrsEngineMovementTests.test_shared_fuel_rejected_command_does_not_change_fuel` | `self.assertEqual(result.state.fuel, 5)` |
| 531 | `SrsEngineMovementTests.test_shared_fuel_rejected_command_does_not_change_fuel` | `self.assertEqual(result.events[0].payload['fuel_delta'], 0)` |
| 532 | `SrsEngineMovementTests.test_shared_fuel_rejected_command_does_not_change_fuel` | `self.assertEqual(result.events[0].payload['fuel_before'], 5)` |
| 533 | `SrsEngineMovementTests.test_shared_fuel_rejected_command_does_not_change_fuel` | `self.assertEqual(result.events[0].payload['fuel_after'], 5)` |
| 544 | `SrsEngineMovementTests.test_move_to_rejects_unknown_target` | `self.assertEqual(result.events[0].event_type, MOVE_REJECTED)` |
| 545 | `SrsEngineMovementTests.test_move_to_rejects_unknown_target` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_UNKNOWN_TARGET')` |
| 546 | `SrsEngineMovementTests.test_move_to_rejects_unknown_target` | `self.assertEqual(result.events[0].payload['target_position'], [4, 1])` |
| 547 | `SrsEngineMovementTests.test_move_to_rejects_unknown_target` | `self.assertEqual(result.events[0].payload['resolved_route'], [])` |
| 548 | `SrsEngineMovementTests.test_move_to_rejects_unknown_target` | `self.assertEqual(result.state, state)` |
| 559 | `SrsEngineMovementTests.test_move_to_rejects_same_position` | `self.assertEqual(result.events[0].event_type, MOVE_REJECTED)` |
| 560 | `SrsEngineMovementTests.test_move_to_rejects_same_position` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_SAME_POSITION')` |
| 561 | `SrsEngineMovementTests.test_move_to_rejects_same_position` | `self.assertEqual(result.events[0].payload['target_position'], [4, 0])` |
| 562 | `SrsEngineMovementTests.test_move_to_rejects_same_position` | `self.assertEqual(result.events[0].payload['resolved_route'], [])` |
| 563 | `SrsEngineMovementTests.test_move_to_rejects_same_position` | `self.assertEqual(result.state, state)` |
| 574 | `SrsEngineMovementTests.test_move_to_rejects_out_of_bounds_target` | `self.assertEqual(result.events[0].event_type, MOVE_REJECTED)` |
| 575 | `SrsEngineMovementTests.test_move_to_rejects_out_of_bounds_target` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_OUT_OF_BOUNDS')` |
| 576 | `SrsEngineMovementTests.test_move_to_rejects_out_of_bounds_target` | `self.assertEqual(result.events[0].payload['target_position'], [-1, 0])` |
| 577 | `SrsEngineMovementTests.test_move_to_rejects_out_of_bounds_target` | `self.assertEqual(result.events[0].payload['resolved_route'], [])` |
| 578 | `SrsEngineMovementTests.test_move_to_rejects_out_of_bounds_target` | `self.assertEqual(result.state, state)` |
| 590 | `SrsEngineMovementTests.test_move_to_rejects_no_path` | `self.assertEqual(result.events[0].event_type, MOVE_REJECTED)` |
| 591 | `SrsEngineMovementTests.test_move_to_rejects_no_path` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_NO_PATH')` |
| 592 | `SrsEngineMovementTests.test_move_to_rejects_no_path` | `self.assertEqual(result.events[0].payload['target_position'], [4, 2])` |
| 593 | `SrsEngineMovementTests.test_move_to_rejects_no_path` | `self.assertEqual(result.events[0].payload['resolved_route'], [])` |
| 594 | `SrsEngineMovementTests.test_move_to_rejects_no_path` | `self.assertEqual(result.state, state)` |
| 613 | `SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order` | `self.assertEqual(result.events[0].event_type, MOVE_ACCEPTED)` |
| 614 | `SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order` | `self.assertEqual(result.events[0].payload['resolved_route'], ['N', 'E'])` |
| 615 | `SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order` | `self.assertEqual(result.events[0].payload['entered_cells'], [[4, 1], [5, 1]])` |
| 626 | `SrsEngineMovementTests.test_move_to_executes_resolved_route` | `self.assertEqual(result.state.player_position, Position(4, 2))` |
| 627 | `SrsEngineMovementTests.test_move_to_executes_resolved_route` | `self.assertEqual(result.events[0].event_type, MOVE_ACCEPTED)` |
| 628 | `SrsEngineMovementTests.test_move_to_executes_resolved_route` | `self.assertEqual(result.events[0].payload['entered_cells'], [[4, 1], [4, 2]])` |
| 629 | `SrsEngineMovementTests.test_move_to_executes_resolved_route` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 20)` |
| 641 | `SrsEngineMovementTests.test_shared_fuel_move_to_uses_resolved_route_cost` | `self.assertEqual(result.state.fuel, 4)` |
| 642 | `SrsEngineMovementTests.test_shared_fuel_move_to_uses_resolved_route_cost` | `self.assertEqual(result.events[0].payload['command_type'], 'MOVE_TO')` |
| 643 | `SrsEngineMovementTests.test_shared_fuel_move_to_uses_resolved_route_cost` | `self.assertEqual(result.events[0].payload['resolved_route'], ['N', 'N'])` |
| 644 | `SrsEngineMovementTests.test_shared_fuel_move_to_uses_resolved_route_cost` | `self.assertEqual(result.events[0].payload['movement_raw_cost'], 20)` |
| 645 | `SrsEngineMovementTests.test_shared_fuel_move_to_uses_resolved_route_cost` | `self.assertEqual(result.events[0].payload['fuel_delta'], -2)` |
| 646 | `SrsEngineMovementTests.test_shared_fuel_move_to_uses_resolved_route_cost` | `self.assertEqual(result.events[0].payload['fuel_after'], 4)` |
| 657 | `SrsEngineMovementTests.test_move_to_observation_updates_entered_cells` | `self.assertEqual([event.event_type for event in result.events], [MOVE_ACCEPTED, OBSERVATION_UPDATED, OBSERVATION_UPDATED])` |
| 661 | `SrsEngineMovementTests.test_move_to_observation_updates_entered_cells` | `self.assertEqual(result.events[0].payload['observation_updates'], [[4, 1], [4, 2]])` |
| 662 | `SrsEngineMovementTests.test_move_to_observation_updates_entered_cells` | `self.assertEqual(result.state.known_state.visited_cells, frozenset({Position(4, 1), Position(4, 2)}))` |
| 673 | `SrsEngineMovementTests.test_move_to_payload_contains_target_and_resolved_route` | `self.assertEqual(result.events[0].payload['command_type'], 'MOVE_TO')` |
| 674 | `SrsEngineMovementTests.test_move_to_payload_contains_target_and_resolved_route` | `self.assertEqual(result.events[0].payload['target_position'], [5, 1])` |
| 675 | `SrsEngineMovementTests.test_move_to_payload_contains_target_and_resolved_route` | `self.assertEqual(result.events[0].payload['resolved_route'], ['N', 'E'])` |
| 686 | `SrsEngineMovementTests.test_move_to_budget_stop_uses_resolved_route_prefix` | `self.assertEqual(result.events[0].event_type, MOVE_ACCEPTED)` |
| 687 | `SrsEngineMovementTests.test_move_to_budget_stop_uses_resolved_route_prefix` | `self.assertEqual(result.events[0].payload['outcome'], 'BUDGET_EXHAUSTED')` |
| 688 | `SrsEngineMovementTests.test_move_to_budget_stop_uses_resolved_route_prefix` | `self.assertEqual(result.events[0].payload['resolved_route'], ['N', 'N', 'N', 'N', 'N'])` |
| 689 | `SrsEngineMovementTests.test_move_to_budget_stop_uses_resolved_route_prefix` | `self.assertEqual(result.events[0].payload['entered_cells'], [[4, 1], [4, 2], [4, 3], [4, 4]])` |
| 690 | `SrsEngineMovementTests.test_move_to_budget_stop_uses_resolved_route_prefix` | `self.assertEqual(result.state.player_position, Position(4, 4))` |
| 701 | `SrsEngineMovementTests.test_move_to_replaces_1107_unimplemented_reject` | `self.assertEqual(result.events[0].event_type, MOVE_ACCEPTED)` |
| 702 | `SrsEngineMovementTests.test_move_to_replaces_1107_unimplemented_reject` | `self.assertNotEqual(result.events[0].payload['outcome'], 'REJECTED_MOVE_TO_UNIMPLEMENTED')` |
| 713 | `SrsEngineMovementTests.test_impassable_star_blocks_movement` | `self.assertEqual(result.events[0].event_type, STOPPED_BEFORE_IMPASSABLE)` |
| 714 | `SrsEngineMovementTests.test_impassable_star_blocks_movement` | `self.assertEqual(result.events[0].payload['blocked_position'], [4, 1])` |
| 728 | `SrsEngineMovementTests.test_run_srs_commands_accumulates_events` | `self.assertEqual(result.state.srs_turn, 1)` |
| 729 | `SrsEngineMovementTests.test_run_srs_commands_accumulates_events` | `self.assertEqual([event.event_type for event in result.events], [MOVE_ACCEPTED, OBSERVATION_UPDATED, INTERACT_REJECTED])` |
| 747 | `SrsEngineMovementTests.test_run_srs_commands_passes_shared_fuel_to_each_command` | `self.assertEqual(result.state.fuel, 6)` |
| 748 | `SrsEngineMovementTests.test_run_srs_commands_passes_shared_fuel_to_each_command` | `self.assertEqual(result.events[0].payload['cost_mode'], 'SHARED_FUEL')` |
| 749 | `SrsEngineMovementTests.test_run_srs_commands_passes_shared_fuel_to_each_command` | `self.assertEqual(result.events[0].payload['fuel_delta'], -2)` |
| 750 | `SrsEngineMovementTests.test_run_srs_commands_passes_shared_fuel_to_each_command` | `self.assertEqual(result.events[-1].payload['fuel_before'], 6)` |
| 751 | `SrsEngineMovementTests.test_run_srs_commands_passes_shared_fuel_to_each_command` | `self.assertEqual(result.events[-1].payload['fuel_after'], 6)` |

### `srs/test_engine_warp.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 80 | `SrsEngineWarpTests.test_warp_exit_requires_exit_direction` | `self.assertRaisesRegex(ValueError, 'WARP_EXIT requires an exit_direction')` |
| 92 | `SrsEngineWarpTests.test_warp_exit_requires_current_cell_direction_flag` | `self.assertEqual(result.state, state)` |
| 93 | `SrsEngineWarpTests.test_warp_exit_requires_current_cell_direction_flag` | `self.assertEqual(result.events[0].event_type, WARP_EXIT_REJECTED)` |
| 94 | `SrsEngineWarpTests.test_warp_exit_requires_current_cell_direction_flag` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_NO_WARP_FLAG')` |
| 105 | `SrsEngineWarpTests.test_warp_exit_accepts_from_flagged_edge_center` | `self.assertEqual(result.state.srs_turn, 1)` |
| 106 | `SrsEngineWarpTests.test_warp_exit_accepts_from_flagged_edge_center` | `self.assertEqual(result.state.player_position, state.player_position)` |
| 107 | `SrsEngineWarpTests.test_warp_exit_accepts_from_flagged_edge_center` | `self.assertEqual(result.events[0].event_type, WARP_EXIT_ACCEPTED)` |
| 108 | `SrsEngineWarpTests.test_warp_exit_accepts_from_flagged_edge_center` | `self.assertEqual(result.events[0].payload['outcome'], 'ACCEPTED')` |
| 124 | `SrsEngineWarpTests.test_warp_exit_rejects_blocked_edge` | `self.assertEqual(result.state, state)` |
| 125 | `SrsEngineWarpTests.test_warp_exit_rejects_blocked_edge` | `self.assertEqual(result.events[0].event_type, WARP_EXIT_REJECTED)` |
| 126 | `SrsEngineWarpTests.test_warp_exit_rejects_blocked_edge` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_BLOCKED_EDGE')` |
| 136 | `SrsEngineWarpTests.test_mixed_profile_exit_and_forged_rift_flag` | `self.assertEqual(accepted.events[0].event_type, WARP_EXIT_ACCEPTED)` |
| 137 | `SrsEngineWarpTests.test_mixed_profile_exit_and_forged_rift_flag` | `self.assertEqual(accepted.events[0].payload['rift_blocked_edges'], ['N'])` |
| 143 | `SrsEngineWarpTests.test_mixed_profile_exit_and_forged_rift_flag` | `self.assertEqual(rejected.state, forged)` |
| 144 | `SrsEngineWarpTests.test_mixed_profile_exit_and_forged_rift_flag` | `self.assertEqual(rejected.events[0].payload['outcome'], 'REJECTED_BLOCKED_EDGE')` |
| 145 | `SrsEngineWarpTests.test_mixed_profile_exit_and_forged_rift_flag` | `self.assertEqual(rejected.events[0].payload['rift_blocked_edges'], ['N'])` |
| 156 | `SrsEngineWarpTests.test_warp_exit_rejects_wrong_direction_on_other_edge` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_NO_WARP_FLAG')` |
| 167 | `SrsEngineWarpTests.test_warp_exit_consumes_turn_on_success` | `self.assertEqual(result.state.srs_turn, state.srs_turn + 1)` |
| 178 | `SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn` | `self.assertEqual(result.state.srs_turn, state.srs_turn)` |
| 189 | `SrsEngineWarpTests.test_warp_exit_does_not_change_fuel_or_position` | `self.assertEqual(result.state.fuel, 5)` |
| 190 | `SrsEngineWarpTests.test_warp_exit_does_not_change_fuel_or_position` | `self.assertEqual(result.state.max_fuel, 9)` |
| 191 | `SrsEngineWarpTests.test_warp_exit_does_not_change_fuel_or_position` | `self.assertEqual(result.state.player_position, state.player_position)` |
| 202 | `SrsEngineWarpTests.test_warp_exit_event_payload_fields` | `self.assertEqual(result.events[0].payload, {'command_type': 'WARP_EXIT', 'exit_direction': 'N', 'start_position': [4, 8], 'warp_position': [4, 8], 'sector_id': state.descriptor.sector_id, 'generated_map_id': state.persistent_state.generated_map_id, 'allowed_exit_edges': ['N', 'E', 'S', 'W'], 'board_edge_directions': [], 'rift_blocked_edges': [], 'outcome': 'ACCEPTED'})` |
| 228 | `SrsEngineWarpTests.test_warp_exit_rejects_out_of_bounds_player_position_first` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_OUT_OF_BOUNDS')` |
| 252 | `SrsEngineWarpTests.test_warp_exit_prefers_blocked_edge_before_warp_flag_check` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_BLOCKED_EDGE')` |
| 265 | `SrsEngineWarpTests.test_board_edge_rejected_even_if_cell_has_a_forged_flag` | `self.assertEqual(result.state, state)` |
| 266 | `SrsEngineWarpTests.test_board_edge_rejected_even_if_cell_has_a_forged_flag` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_BLOCKED_EDGE')` |

### `srs/test_evaluate_policies.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 151 | `EvaluationCaseTests.test_metadata_is_stable_and_jsonable` | `self.assertEqual(metadata, {'case_id': 'normal-turn-only-first-visit', 'sector_id': 'normal-1001', 'sector_type': 'NORMAL', 'sector_seed': 1001, 'entry_edge': 'S', 'blocked_edges': [], 'selected_exit_edge': 'N', 'cost_mode': 'TURN_ONLY', 'initial_fuel': 0, 'max_fuel': 0, 'initial_reveal_mode': 'LOCAL_MOVEMENT', 'revisit_mode': 'FIRST_VISIT'})` |
| 168 | `EvaluationCaseTests.test_metadata_is_stable_and_jsonable` | `self.assertNotIn(str(REPO_ROOT), json.dumps(metadata))` |
| 171 | `EvaluationCaseTests.test_rejects_selected_exit_edge_that_is_blocked` | `self.assertRaisesRegex(EvaluationCaseError, 'selected_exit_edge')` |
| 192 | `EvaluationCaseTests.test_build_sector_descriptor` | `self.assertEqual(descriptor, SectorDescriptor(sector_id='normal-1001', sector_type=SectorType.NORMAL, sector_seed=1001, spawn_position=Position(4, 0), allowed_exit_edges=frozenset(Direction), board_edge_directions=frozenset(), rift_blocked_edges=frozenset()))` |
| 210 | `EvaluationCaseTests.test_build_initial_state` | `self.assertIsInstance(state, SrsGameState)` |
| 211 | `EvaluationCaseTests.test_build_initial_state` | `self.assertEqual(state.descriptor.sector_id, 'resource-3001')` |
| 212 | `EvaluationCaseTests.test_build_initial_state` | `self.assertEqual(state.fuel, 2)` |
| 213 | `EvaluationCaseTests.test_build_initial_state` | `self.assertEqual(state.max_fuel, 9)` |
| 214 | `EvaluationCaseTests.test_build_initial_state` | `self.assertEqual(len(state.known_state.discovered_cells), 81)` |
| 225 | `EvaluationCaseTests.test_nebula_local_case_uses_3x3_observation` | `self.assertEqual(state.actual_map.cell_at(state.player_position).terrain.value, 'NEBULA')` |
| 226 | `EvaluationCaseTests.test_nebula_local_case_uses_3x3_observation` | `self.assertEqual(len(state.known_state.discovered_cells), 9)` |
| 237 | `EvaluationCaseTests.test_revisit_case_restores_deterministic_persistent_state` | `self.assertEqual(state.fuel, 2)` |
| 238 | `EvaluationCaseTests.test_revisit_case_restores_deterministic_persistent_state` | `self.assertEqual(state.max_fuel, 9)` |
| 239 | `EvaluationCaseTests.test_revisit_case_restores_deterministic_persistent_state` | `self.assertEqual(state.known_state.visited_cells, frozenset())` |
| 240 | `EvaluationCaseTests.test_revisit_case_restores_deterministic_persistent_state` | `self.assertEqual(state.persistent_state.consumed_object_ids, frozenset({'resource-cache-1'}))` |
| 241 | `EvaluationCaseTests.test_revisit_case_restores_deterministic_persistent_state` | `self.assertTrue(state.objects['resource-cache-1'].consumed)` |
| 250 | `DefaultEvaluationCasesTests.test_default_cases_are_not_empty` | `self.assertTrue(self.cases)` |
| 255 | `DefaultEvaluationCasesTests.test_default_cases_include_turn_only_and_shared_fuel` | `self.assertIn(CostMode.TURN_ONLY, cost_modes)` |
| 256 | `DefaultEvaluationCasesTests.test_default_cases_include_turn_only_and_shared_fuel` | `self.assertIn(CostMode.SHARED_FUEL, cost_modes)` |
| 261 | `DefaultEvaluationCasesTests.test_default_cases_cover_required_sector_categories` | `self.assertTrue({SectorType.NORMAL, SectorType.RESOURCE, SectorType.BASE, SectorType.RIFT}.issubset(sector_types))` |
| 268 | `DefaultEvaluationCasesTests.test_default_cases_cover_first_visit_revisit_blocked_edge_and_multiple_exits` | `self.assertIn(RevisitMode.FIRST_VISIT, revisit_modes)` |
| 269 | `DefaultEvaluationCasesTests.test_default_cases_cover_first_visit_revisit_blocked_edge_and_multiple_exits` | `self.assertTrue(any((case.revisit_mode is not RevisitMode.FIRST_VISIT for case in self.cases)))` |
| 270 | `DefaultEvaluationCasesTests.test_default_cases_cover_first_visit_revisit_blocked_edge_and_multiple_exits` | `self.assertTrue(any((case.blocked_edges for case in self.cases)))` |
| 271 | `DefaultEvaluationCasesTests.test_default_cases_cover_first_visit_revisit_blocked_edge_and_multiple_exits` | `self.assertTrue(any((len(case.open_exit_edges()) > 1 for case in self.cases)))` |
| 276 | `DefaultEvaluationCasesTests.test_default_case_ids_are_unique_and_stable` | `self.assertEqual(len(case_ids), len(set(case_ids)))` |
| 277 | `DefaultEvaluationCasesTests.test_default_case_ids_are_unique_and_stable` | `self.assertEqual(case_ids, [case.metadata()['case_id'] for case in self.cases])` |
| 284 | `KnownStateRoutingHelperTests.test_known_passable_cell_uses_known_cells_only` | `self.assertTrue(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 291 | `KnownStateRoutingHelperTests.test_known_passable_cell_uses_known_cells_only` | `self.assertFalse(is_known_passable_cell(Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 308 | `KnownStateRoutingHelperTests.test_known_passable_cell_rejects_impassable_terrain_and_celestial_objects` | `self.assertFalse(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 315 | `KnownStateRoutingHelperTests.test_known_passable_cell_rejects_impassable_terrain_and_celestial_objects` | `self.assertFalse(is_known_passable_cell(Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 322 | `KnownStateRoutingHelperTests.test_known_passable_cell_rejects_impassable_terrain_and_celestial_objects` | `self.assertFalse(is_known_passable_cell(Position(4, 3), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 329 | `KnownStateRoutingHelperTests.test_known_passable_cell_rejects_impassable_terrain_and_celestial_objects` | `self.assertFalse(is_known_passable_cell(Position(5, 1), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 336 | `KnownStateRoutingHelperTests.test_known_passable_cell_rejects_impassable_terrain_and_celestial_objects` | `self.assertTrue(is_known_passable_cell(Position(5, 2), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 348 | `KnownStateRoutingHelperTests.test_salvage_is_treated_as_known_passable` | `self.assertTrue(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 362 | `KnownStateRoutingHelperTests.test_route_on_known_cells_does_not_cross_undiscovered_cells` | `self.assertEqual(route_on_known_cells(Position(4, 0), Position(5, 2), known_cells=state.known_state.known_cells, objects=state.objects), (Direction.E, Direction.N, Direction.N))` |
| 371 | `KnownStateRoutingHelperTests.test_route_on_known_cells_does_not_cross_undiscovered_cells` | `self.assertIsNone(route_on_known_cells(Position(4, 0), Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects))` |
| 390 | `KnownStateRoutingHelperTests.test_first_known_route_step_uses_known_state_without_actual_map` | `self.assertEqual(first_known_route_step(Position(4, 0), Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects), Direction.N)` |
| 406 | `KnownStateRoutingHelperTests.test_choose_known_target_step_applies_deterministic_tie_breaking` | `self.assertEqual(choose_known_target_step(Position(4, 0), [Position(4, 1), Position(5, 0), Position(3, 0)], known_cells=state.known_state.known_cells, objects=state.objects), (Position(4, 1), Direction.N))` |
| 415 | `KnownStateRoutingHelperTests.test_choose_known_target_step_applies_deterministic_tie_breaking` | `self.assertEqual(choose_known_target_step(Position(4, 0), [Position(5, 0), Position(3, 0)], known_cells=state.known_state.known_cells, objects=state.objects), (Position(3, 0), Direction.W))` |
| 426 | `KnownStateRoutingHelperTests.test_iter_known_cardinal_neighbors_is_stable` | `self.assertEqual(iter_known_cardinal_neighbors(Position(4, 0)), ((Direction.N, Position(4, 1)), (Direction.E, Position(5, 0)), (Direction.S, Position(4, -1)), (Direction.W, Position(3, 0))))` |
| 455 | `KnownStateRoutingHelperTests.test_route_on_known_cells_is_deterministic_for_same_input` | `self.assertEqual(first, (Direction.N, Direction.E))` |
| 456 | `KnownStateRoutingHelperTests.test_route_on_known_cells_is_deterministic_for_same_input` | `self.assertEqual(first, second)` |
| 461 | `ExitGreedyPolicyTests.test_policy_name_is_stable` | `self.assertEqual(EXIT_GREEDY_POLICY_NAME, 'EXIT_GREEDY')` |
| 468 | `ExitGreedyPolicyTests.test_returns_warp_exit_when_current_cell_has_selected_exit` | `self.assertEqual(command, SrsCommand(command_type='WARP_EXIT', exit_direction=Direction.S))` |
| 482 | `ExitGreedyPolicyTests.test_returns_single_step_move_route_toward_nearest_known_warp_cell` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 486 | `ExitGreedyPolicyTests.test_returns_single_step_move_route_toward_nearest_known_warp_cell` | `self.assertEqual(command.route, (Direction.E,))` |
| 491 | `ExitGreedyPolicyTests.test_returns_no_action_when_selected_exit_warp_cell_is_undiscovered` | `self.assertIsNone(choose_exit_greedy_command(state, selected_exit_edge=Direction.N))` |
| 504 | `ExitGreedyPolicyTests.test_returns_no_action_when_known_warp_cell_is_unreachable` | `self.assertIsNone(choose_exit_greedy_command(state, selected_exit_edge=Direction.N))` |
| 517 | `ExitGreedyPolicyTests.test_does_not_detour_to_objects_before_exit` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 531 | `ExitGreedyPolicyTests.test_never_returns_move_to` | `self.assertIsNotNone(command)` |
| 532 | `ExitGreedyPolicyTests.test_never_returns_move_to` | `self.assertNotEqual(command.command_type, 'MOVE_TO')` |
| 545 | `ExitGreedyPolicyTests.test_is_deterministic_for_same_input` | `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))` |
| 546 | `ExitGreedyPolicyTests.test_is_deterministic_for_same_input` | `self.assertEqual(first, second)` |
| 559 | `ExitGreedyPolicyTests.test_uses_known_state_without_actual_map` | `self.assertEqual(choose_exit_greedy_command(state, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 571 | `ObjectGreedyPolicyTests.test_policy_name_is_stable` | `self.assertEqual(OBJECT_GREEDY_POLICY_NAME, 'OBJECT_GREEDY')` |
| 590 | `ObjectGreedyPolicyTests.test_prioritizes_known_unconsumed_resource_cache` | `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='resource-cache-1'))` |
| 612 | `ObjectGreedyPolicyTests.test_resource_cache_is_excluded_at_full_fuel` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))` |
| 627 | `ObjectGreedyPolicyTests.test_known_unactivated_station_is_a_candidate` | `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))` |
| 643 | `ObjectGreedyPolicyTests.test_station_is_excluded_at_full_fuel` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 659 | `ObjectGreedyPolicyTests.test_station_is_candidate_for_upgrade_even_when_fuel_is_full` | `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))` |
| 671 | `ObjectGreedyPolicyTests.test_known_unconsumed_salvage_is_a_candidate` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 686 | `ObjectGreedyPolicyTests.test_returns_interact_when_in_interaction_range` | `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))` |
| 707 | `ObjectGreedyPolicyTests.test_returns_single_step_move_route_when_out_of_range` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))` |
| 711 | `ObjectGreedyPolicyTests.test_returns_single_step_move_route_when_out_of_range` | `self.assertEqual(command.route, (Direction.N,))` |
| 723 | `ObjectGreedyPolicyTests.test_falls_back_to_exit_greedy_when_no_object_candidates_exist` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))` |
| 746 | `ObjectGreedyPolicyTests.test_rejected_object_is_not_retried` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 766 | `ObjectGreedyPolicyTests.test_build_candidates_uses_known_cells_only` | `self.assertEqual(candidates, ())` |
| 778 | `ObjectGreedyPolicyTests.test_never_returns_move_to` | `self.assertIsNotNone(command)` |
| 779 | `ObjectGreedyPolicyTests.test_never_returns_move_to` | `self.assertNotEqual(command.command_type, 'MOVE_TO')` |
| 797 | `ObjectGreedyPolicyTests.test_is_deterministic_for_same_input` | `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.W,)))` |
| 798 | `ObjectGreedyPolicyTests.test_is_deterministic_for_same_input` | `self.assertEqual(first, second)` |
| 814 | `ObjectGreedyPolicyTests.test_uses_known_state_without_actual_map` | `self.assertEqual(choose_object_greedy_command(state, contracts=self.contracts, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))` |
| 826 | `ExploreThenExitPolicyTests.test_policy_name_is_stable` | `self.assertEqual(EXPLORE_THEN_EXIT_POLICY_NAME, 'EXPLORE_THEN_EXIT')` |
| 862 | `ExploreThenExitPolicyTests.test_returns_single_step_move_route_toward_selected_frontier` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))` |
| 878 | `ExploreThenExitPolicyTests.test_steps_into_unknown_when_current_position_is_frontier` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))` |
| 893 | `ExploreThenExitPolicyTests.test_selected_exit_edge_breaks_unknown_direction_ties` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 905 | `ExploreThenExitPolicyTests.test_falls_back_to_exit_greedy_after_max_explore_steps` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 917 | `ExploreThenExitPolicyTests.test_falls_back_to_exit_greedy_when_no_frontier_exists` | `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))` |
| 948 | `ExploreThenExitPolicyTests.test_returns_no_action_when_frontier_and_exit_are_unreachable` | `self.assertIsNone(choose_explore_then_exit_command(state, selected_exit_edge=Direction.N))` |
| 966 | `ExploreThenExitPolicyTests.test_never_returns_interact_or_move_to` | `self.assertIsNotNone(command)` |
| 967 | `ExploreThenExitPolicyTests.test_never_returns_interact_or_move_to` | `self.assertNotIn(command.command_type, {'INTERACT', 'MOVE_TO'})` |
| 985 | `ExploreThenExitPolicyTests.test_uses_known_state_without_reading_unknown_cell_contents` | `self.assertEqual(choose_explore_then_exit_command(state, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))` |
| 1005 | `ExploreThenExitPolicyTests.test_is_deterministic_for_same_input` | `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))` |
| 1006 | `ExploreThenExitPolicyTests.test_is_deterministic_for_same_input` | `self.assertEqual(first, second)` |
| 1043 | `PolicyRunLoopTests.test_classifies_warp_exit_accepted_as_exited` | `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED)` |
| 1044 | `PolicyRunLoopTests.test_classifies_warp_exit_accepted_as_exited` | `self.assertEqual(result.command_count, 1)` |
| 1045 | `PolicyRunLoopTests.test_classifies_warp_exit_accepted_as_exited` | `self.assertEqual(result.action_sequence, (SrsCommand(command_type='WARP_EXIT', exit_direction=Direction.S),))` |
| 1046 | `PolicyRunLoopTests.test_classifies_warp_exit_accepted_as_exited` | `self.assertEqual(result.event_log[0].event_type, WARP_EXIT_ACCEPTED)` |
| 1062 | `PolicyRunLoopTests.test_policy_returning_no_action_aborts_run` | `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_NO_POLICY_ACTION)` |
| 1063 | `PolicyRunLoopTests.test_policy_returning_no_action_aborts_run` | `self.assertEqual(result.command_count, 0)` |
| 1064 | `PolicyRunLoopTests.test_policy_returning_no_action_aborts_run` | `self.assertEqual(result.event_log, ())` |
| 1082 | `PolicyRunLoopTests.test_max_srs_turn_aborts_before_querying_policy` | `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_TURN_LIMIT)` |
| 1083 | `PolicyRunLoopTests.test_max_srs_turn_aborts_before_querying_policy` | `self.assertEqual(result.command_count, 0)` |
| 1102 | `PolicyRunLoopTests.test_max_commands_aborts_after_reaching_command_limit` | `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_TURN_LIMIT)` |
| 1103 | `PolicyRunLoopTests.test_max_commands_aborts_after_reaching_command_limit` | `self.assertEqual(result.command_count, 1)` |
| 1104 | `PolicyRunLoopTests.test_max_commands_aborts_after_reaching_command_limit` | `self.assertEqual(result.action_sequence, (SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)),))` |
| 1123 | `PolicyRunLoopTests.test_warp_exit_rejected_does_not_end_run` | `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED)` |
| 1124 | `PolicyRunLoopTests.test_warp_exit_rejected_does_not_end_run` | `self.assertEqual(result.command_count, 2)` |
| 1125 | `PolicyRunLoopTests.test_warp_exit_rejected_does_not_end_run` | `self.assertEqual(result.event_log[0].event_type, WARP_EXIT_REJECTED)` |
| 1126 | `PolicyRunLoopTests.test_warp_exit_rejected_does_not_end_run` | `self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)` |
| 1145 | `PolicyRunLoopTests.test_move_rejected_does_not_end_run` | `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED)` |
| 1146 | `PolicyRunLoopTests.test_move_rejected_does_not_end_run` | `self.assertEqual(result.event_log[0].event_type, MOVE_REJECTED)` |
| 1147 | `PolicyRunLoopTests.test_move_rejected_does_not_end_run` | `self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)` |
| 1166 | `PolicyRunLoopTests.test_interact_rejected_does_not_end_run` | `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED)` |
| 1167 | `PolicyRunLoopTests.test_interact_rejected_does_not_end_run` | `self.assertEqual(result.event_log[0].event_type, INTERACT_REJECTED)` |
| 1168 | `PolicyRunLoopTests.test_interact_rejected_does_not_end_run` | `self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)` |
| 1185 | `PolicyRunLoopTests.test_repeated_invalid_action_is_suppressed_as_no_policy_action` | `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_NO_POLICY_ACTION)` |
| 1186 | `PolicyRunLoopTests.test_repeated_invalid_action_is_suppressed_as_no_policy_action` | `self.assertEqual(result.command_count, 1)` |
| 1187 | `PolicyRunLoopTests.test_repeated_invalid_action_is_suppressed_as_no_policy_action` | `self.assertEqual(result.event_log[0].event_type, MOVE_REJECTED)` |
| 1188 | `PolicyRunLoopTests.test_repeated_invalid_action_is_suppressed_as_no_policy_action` | `self.assertEqual(result.action_sequence, (repeated_command,))` |
| 1206 | `PolicyRunLoopTests.test_action_sequence_is_recorded_in_order` | `self.assertEqual(result.action_sequence, (first, second))` |
| 1207 | `PolicyRunLoopTests.test_action_sequence_is_recorded_in_order` | `self.assertEqual(result.command_count, 2)` |
| 1226 | `PolicyRunLoopTests.test_same_input_produces_same_run_result` | `self.assertEqual(first, second)` |
| 1404 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['run_count'], 4)` |
| 1405 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['run_count_by_policy'][EXIT_GREEDY_POLICY_NAME], 1)` |
| 1406 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['run_count_by_policy'][OBJECT_GREEDY_POLICY_NAME], 2)` |
| 1407 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['run_count_by_cost_mode'], {'TURN_ONLY': 2, 'SHARED_FUEL': 2})` |
| 1408 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['run_count_by_outcome'], {'EXITED': 2, 'ABORTED_TURN_LIMIT': 1, 'ABORTED_NO_POLICY_ACTION': 1, 'RESOURCE_DEPLETED': 0, 'GENERATION_ERROR': 0})` |
| 1418 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['run_count_by_sector_type']['RIFT'], 1)` |
| 1419 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['exit_rate'], 0.5)` |
| 1420 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['median_srs_turn_count'], 7.0)` |
| 1421 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['p90_srs_turn_count'], 10)` |
| 1422 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['object_discovery_rate'], 0.75)` |
| 1423 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['object_acquisition_rate'], 0.75)` |
| 1424 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['station_use_rate'], 0.25)` |
| 1425 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['resource_use_rate'], 0.25)` |
| 1426 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['salvage_acquisition_rate'], 0.25)` |
| 1427 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['blocked_edge_attempt_rate'], 0.25)` |
| 1428 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['turn_limit_rate'], 0.25)` |
| 1429 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['no_policy_action_rate'], 0.25)` |
| 1430 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['turn_only_exit_rate'], 0.5)` |
| 1431 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['shared_fuel_exit_rate'], 0.5)` |
| 1432 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['turn_only_vs_shared_fuel_failure_delta'], 0.0)` |
| 1433 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['by_policy'][EXIT_GREEDY_POLICY_NAME]['exit_rate'], 1.0)` |
| 1434 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['by_cost_mode']['TURN_ONLY']['run_count'], 2)` |
| 1435 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['by_sector_type']['RESOURCE']['resource_use_rate'], 1.0)` |
| 1436 | `PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles` | `self.assertEqual(summary['by_outcome']['ABORTED_NO_POLICY_ACTION']['run_count'], 1)` |
| 1461 | `PolicyRunAggregationTests.test_same_run_list_returns_same_summary_regardless_of_input_order` | `self.assertEqual(first, second)` |
| 1463 | `PolicyRunAggregationTests.test_same_run_list_returns_same_summary_regardless_of_input_order` | `self.assertNotIn(str(REPO_ROOT), serialized)` |
| 1464 | `PolicyRunAggregationTests.test_same_run_list_returns_same_summary_regardless_of_input_order` | `self.assertNotIn('generated_at', serialized)` |
| 1465 | `PolicyRunAggregationTests.test_same_run_list_returns_same_summary_regardless_of_input_order` | `self.assertNotIn('hostname', serialized)` |
| 1525 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(fieldnames, ['case_id', 'policy', 'sector_type', 'sector_seed', 'entry_edge', 'selected_exit_edge', 'cost_mode', 'outcome', 'srs_turn_count', 'command_count', 'final_fuel', 'max_fuel', 'objects_discovered', 'objects_acquired', 'station_used', 'resource_used', 'salvage_acquired', 'blocked_edge_attempt_count', 'observation_5x5_count', 'observation_3x3_count'])` |
| 1550 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual([row['case_id'] for row in rows], ['case-a', 'case-b'])` |
| 1551 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[0]['station_used'], '1')` |
| 1552 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[0]['resource_used'], '1')` |
| 1553 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[0]['objects_discovered'], '2')` |
| 1554 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[0]['objects_acquired'], '2')` |
| 1555 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[0]['observation_5x5_count'], '2')` |
| 1556 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[0]['observation_3x3_count'], '0')` |
| 1557 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[1]['salvage_acquired'], '1')` |
| 1558 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[1]['blocked_edge_attempt_count'], '1')` |
| 1559 | `PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort` | `self.assertEqual(rows[1]['observation_3x3_count'], '1')` |
| 1587 | `PolicyRunWriterTests.test_json_summary_writer_uses_fixed_top_level_keys_and_indent` | `self.assertEqual(list(payload.keys()), ['run_count', 'policies', 'conditions', 'metrics'])` |
| 1588 | `PolicyRunWriterTests.test_json_summary_writer_uses_fixed_top_level_keys_and_indent` | `self.assertTrue(text.startswith('{\n  "run_count": 2,\n  "policies": {\n'))` |
| 1589 | `PolicyRunWriterTests.test_json_summary_writer_uses_fixed_top_level_keys_and_indent` | `self.assertEqual(list(payload['conditions'].keys()), ['cost_modes', 'sector_types', 'outcomes'])` |
| 1590 | `PolicyRunWriterTests.test_json_summary_writer_uses_fixed_top_level_keys_and_indent` | `self.assertNotIn('generated_at', text)` |
| 1591 | `PolicyRunWriterTests.test_json_summary_writer_uses_fixed_top_level_keys_and_indent` | `self.assertNotIn(str(REPO_ROOT), text)` |
| 1592 | `PolicyRunWriterTests.test_json_summary_writer_uses_fixed_top_level_keys_and_indent` | `self.assertNotIn('PosixPath', text)` |
| 1630 | `PolicyRunWriterTests.test_same_input_produces_same_csv_and_json` | `self.assertEqual(first_csv, second_csv)` |
| 1631 | `PolicyRunWriterTests.test_same_input_produces_same_csv_and_json` | `self.assertEqual(first_json, second_json)` |
| 1632 | `PolicyRunWriterTests.test_same_input_produces_same_csv_and_json` | `self.assertEqual(build_policy_summary_document(runs), build_policy_summary_document(list(reversed(runs))))` |
| 1660 | `EvaluatePoliciesCliTests.test_parse_args_accepts_required_output_paths` | `self.assertEqual(args.output_runs, self.root / 'policy_runs.csv')` |
| 1661 | `EvaluatePoliciesCliTests.test_parse_args_accepts_required_output_paths` | `self.assertEqual(args.output_summary, self.root / 'policy_summary.json')` |
| 1674 | `EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths` | `self.assertEqual(exit_code, 0)` |
| 1675 | `EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths` | `self.assertEqual(stdout, '')` |
| 1676 | `EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths` | `self.assertEqual(stderr, '')` |
| 1677 | `EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths` | `self.assertTrue(output_runs.is_file())` |
| 1678 | `EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths` | `self.assertTrue(output_summary.is_file())` |
| 1682 | `EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths` | `self.assertEqual(len(rows), len(build_default_evaluation_cases()) * 3)` |
| 1683 | `EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths` | `self.assertEqual(summary['run_count'], len(rows))` |
| 1696 | `EvaluatePoliciesCliTests.test_main_creates_missing_parent_directories` | `self.assertEqual(exit_code, 0)` |
| 1697 | `EvaluatePoliciesCliTests.test_main_creates_missing_parent_directories` | `self.assertEqual(stderr, '')` |
| 1698 | `EvaluatePoliciesCliTests.test_main_creates_missing_parent_directories` | `self.assertTrue(output_runs.exists())` |
| 1699 | `EvaluatePoliciesCliTests.test_main_creates_missing_parent_directories` | `self.assertTrue(output_summary.exists())` |
| 1720 | `EvaluatePoliciesCliTests.test_same_cli_equivalent_processing_is_fully_reproducible` | `self.assertEqual(first_exit_code, 0)` |
| 1721 | `EvaluatePoliciesCliTests.test_same_cli_equivalent_processing_is_fully_reproducible` | `self.assertEqual(second_exit_code, 0)` |
| 1722 | `EvaluatePoliciesCliTests.test_same_cli_equivalent_processing_is_fully_reproducible` | `self.assertEqual(first_stderr, '')` |
| 1723 | `EvaluatePoliciesCliTests.test_same_cli_equivalent_processing_is_fully_reproducible` | `self.assertEqual(second_stderr, '')` |
| 1724 | `EvaluatePoliciesCliTests.test_same_cli_equivalent_processing_is_fully_reproducible` | `self.assertEqual(first_runs.read_text(encoding='utf-8'), second_runs.read_text(encoding='utf-8'))` |
| 1725 | `EvaluatePoliciesCliTests.test_same_cli_equivalent_processing_is_fully_reproducible` | `self.assertEqual(first_summary.read_text(encoding='utf-8'), second_summary.read_text(encoding='utf-8'))` |
| 1738 | `EvaluatePoliciesCliTests.test_main_returns_non_zero_on_write_failure` | `self.assertEqual(exit_code, 1)` |
| 1739 | `EvaluatePoliciesCliTests.test_main_returns_non_zero_on_write_failure` | `self.assertEqual(stdout, '')` |
| 1740 | `EvaluatePoliciesCliTests.test_main_returns_non_zero_on_write_failure` | `self.assertIn('error:', stderr)` |
| 1744 | `EvaluatePoliciesCliTests.test_missing_required_arguments_exit_non_zero` | `self.assertRaises(SystemExit)` |
| 1751 | `EvaluatePoliciesCliTests.test_missing_required_arguments_exit_non_zero` | `self.assertNotEqual(cm.exception.code, 0)` |
| 1756 | `EvaluatePoliciesCliTests.test_evaluate_default_policies_runs_all_default_cases_and_policies` | `self.assertEqual(len(runs), len(build_default_evaluation_cases()) * 3)` |
| 1757 | `EvaluatePoliciesCliTests.test_evaluate_default_policies_runs_all_default_cases_and_policies` | `self.assertEqual({run.policy_name for run in runs}, {EXIT_GREEDY_POLICY_NAME, EXPLORE_THEN_EXIT_POLICY_NAME, OBJECT_GREEDY_POLICY_NAME})` |

### `srs/test_event_format.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 24 | `SrsEventFormatTests.test_move_accepted_uses_display_coordinate` | `self.assertEqual(rendered, 'MOVE  accepted route=E,E to SRS=(7,4)')` |
| 25 | `SrsEventFormatTests.test_move_accepted_uses_display_coordinate` | `self.assertNotIn('internal=', rendered)` |
| 34 | `SrsEventFormatTests.test_stopped_before_impassable` | `self.assertEqual(event_format.format_srs_event_summary(event), 'STOP  blocked by RIFT_BARRIER at SRS=(9,4)')` |
| 46 | `SrsEventFormatTests.test_observation_updated` | `self.assertEqual(event_format.format_srs_event_summary(event), 'SCAN  5x5 update: +6 known cells, total=34')` |
| 63 | `SrsEventFormatTests.test_nebula_observation_returns_two_lines` | `self.assertEqual(event_format.format_srs_event_summary_lines(event), ['SCAN  NEBULA interference: sensor range reduced to 3x3', 'SCAN  3x3 update: +4 known cells, total=18'])` |
| 78 | `SrsEventFormatTests.test_resource_cache_consumed` | `self.assertEqual(event_format.format_srs_event_summary(event), 'CACHE acquired: fuel +3 -> 6/9')` |
| 97 | `SrsEventFormatTests.test_salvage_consumed` | `self.assertEqual(event_format.format_srs_event_summary(event), 'SALVAGE acquired: +3 inventory, 1 -> 4, choice=STORE_ONLY')` |
| 106 | `SrsEventFormatTests.test_salvage_missing_payload_and_actual_recovery` | `self.assertEqual(render({'object_type': 'SALVAGE', 'salvage_after': 1, 'durability_delta': 8}), 'OBJECT consumed: SALVAGE')` |
| 107 | `SrsEventFormatTests.test_salvage_missing_payload_and_actual_recovery` | `self.assertEqual(render({'object_type': 'SALVAGE', 'salvage_value': 2, 'salvage_before': 3, 'salvage_after': 5, 'selected_salvage_choice': 'RECOVER_ENERGY', 'energy_delta': 2, 'energy_after': 6, 'durability_delta': 8}), 'SALVAGE acquired: +2 inventory, 3 -> 5, choice=RECOVER_ENERGY, energy +2 -> 6')` |
| 113 | `SrsEventFormatTests.test_salvage_missing_payload_and_actual_recovery` | `self.assertEqual(render(base \| {'selected_salvage_choice': choice}), f'SALVAGE acquired: +1 inventory, 0 -> 1, choice={choice}')` |
| 114 | `SrsEventFormatTests.test_salvage_missing_payload_and_actual_recovery` | `self.assertEqual(render(base \| {'selected_salvage_choice': 'RECOVER_ENERGY', 'energy_delta': 0}), 'SALVAGE acquired: +1 inventory, 0 -> 1, choice=RECOVER_ENERGY')` |
| 121 | `SrsEventFormatTests.test_salvage_recovery_real_engine_events` | `self.assertEqual(event_format.format_srs_event_summary(event), f'SALVAGE acquired: +1 inventory, 0 -> 1, choice={suffix}')` |
| 127 | `SrsEventFormatTests.test_interaction_identity_and_cache_without_capacity` | `self.assertEqual(event_format.format_srs_event_summary(accepted), 'INTERACT accepted: STATION s1 at SRS=(2,3)')` |
| 128 | `SrsEventFormatTests.test_interaction_identity_and_cache_without_capacity` | `self.assertEqual(event_format.format_srs_event_summary(rejected), 'INTERACT  rejected: no effect (STATION s1)')` |
| 129 | `SrsEventFormatTests.test_interaction_identity_and_cache_without_capacity` | `self.assertEqual(event_format.format_srs_event_summary(cache), 'CACHE acquired: fuel +2 -> 10')` |
| 142 | `SrsEventFormatTests.test_station_activated_and_upgrade` | `self.assertEqual(event_format.format_srs_event_summary_lines(event), ['BASE station', 'UPGRADE defense +1, salvage 4 -> 0'])` |
| 153 | `SrsEventFormatTests.test_station_real_payload_and_missing_fields` | `self.assertEqual(event_format.format_srs_event_summary(event), 'BASE station activated reusable: fuel 2 -> 9, durability 91 -> 100, energy 2 -> 6, ammo 1 -> 6')` |
| 155 | `SrsEventFormatTests.test_station_real_payload_and_missing_fields` | `self.assertEqual(event_format.format_srs_event_summary(empty), 'BASE station')` |
| 169 | `SrsEventFormatTests.test_warp_accepted_and_rejected` | `self.assertEqual(event_format.format_srs_event_summary(accepted), 'WARP  S accepted from SRS=(5,1)')` |
| 173 | `SrsEventFormatTests.test_warp_accepted_and_rejected` | `self.assertEqual(event_format.format_srs_event_summary(rejected), 'WARP  rejected: E edge is blocked by RIFT_BARRIER')` |
| 194 | `SrsEventFormatTests.test_combat_transitioned_and_rejected` | `self.assertEqual(event_format.format_srs_event_summary(transitioned), 'COMBAT phase=PLAYER_ATTACK target=enemy-1 at SRS=(5,5)')` |
| 198 | `SrsEventFormatTests.test_combat_transitioned_and_rejected` | `self.assertEqual(event_format.format_srs_event_summary(rejected), 'COMBAT  rejected: enemy out of range')` |
| 221 | `SrsEventFormatTests.test_encounter_spawned_and_none` | `self.assertEqual(event_format.format_srs_event_summary(spawned), 'ENCOUNTER roll=0.12 threshold=0.18 -> spawned enemy-1 TIER2 at SRS=(5,5)')` |
| 225 | `SrsEventFormatTests.test_encounter_spawned_and_none` | `self.assertEqual(event_format.format_srs_event_summary(none), 'ENCOUNTER roll=0.42 threshold=0.18 -> none')` |
| 239 | `SrsEventFormatTests.test_debug_event_includes_internal_display_pair` | `self.assertIn('MOVE_ACCEPTED', rendered)` |
| 240 | `SrsEventFormatTests.test_debug_event_includes_internal_display_pair` | `self.assertIn('start_internal=(4,2)', rendered)` |
| 241 | `SrsEventFormatTests.test_debug_event_includes_internal_display_pair` | `self.assertIn('end_display=(7,4)', rendered)` |
| 250 | `SrsEventFormatTests.test_unknown_event_fallback_does_not_raise` | `self.assertEqual(event_format.format_srs_event_summary(event), 'EVENT UNKNOWN_EVENT')` |
| 251 | `SrsEventFormatTests.test_unknown_event_fallback_does_not_raise` | `self.assertIn('UNKNOWN_EVENT', event_format.format_srs_debug_event(event))` |
| 346 | `SrsEventFormatTests.test_srs_event_wording_snapshot` | `self.assertEqual(rendered, '\n'.join(['MOVE  accepted route=E,E to SRS=(7,4)', 'SCAN  5x5 update: +6 known cells, total=34', 'STOP  blocked by RIFT_BARRIER at SRS=(9,4)', 'WARP  S accepted from SRS=(5,1)', 'WARP  rejected: E edge is blocked by RIFT_BARRIER', 'CACHE acquired: fuel +3 -> 6/9', 'SALVAGE acquired: +1 inventory, 0 -> 1, choice=STORE_ONLY', 'BASE station', 'UPGRADE defense +1, salvage 4 -> 0', 'COMBAT phase=PLAYER_ATTACK target=enemy-1 at SRS=(5,5)', 'ENCOUNTER roll=0.12 threshold=0.18 -> spawned enemy-1 TIER2 at SRS=(5,5)']))` |

### `srs/test_fixture_regression.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 25 | `SrsFixtureRegressionTests.test_move_route_basic` | `self.assertIn('MOVE_ACCEPTED', event_types(result))` |
| 26 | `SrsFixtureRegressionTests.test_move_route_basic` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 27 | `SrsFixtureRegressionTests.test_move_route_basic` | `self.assertEqual(result.final_state.srs_turn, 1)` |
| 28 | `SrsFixtureRegressionTests.test_move_route_basic` | `self.assertEqual(result.final_state.player_position, Position(4, 1))` |
| 29 | `SrsFixtureRegressionTests.test_move_route_basic` | `self.assertEqual(result.final_state.fuel, 0)` |
| 34 | `SrsFixtureRegressionTests.test_move_to_known` | `self.assertIn('MOVE_ACCEPTED', event_types(result))` |
| 35 | `SrsFixtureRegressionTests.test_move_to_known` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 36 | `SrsFixtureRegressionTests.test_move_to_known` | `self.assertEqual(result.final_state.srs_turn, 1)` |
| 37 | `SrsFixtureRegressionTests.test_move_to_known` | `self.assertEqual(result.final_state.player_position, Position(4, 2))` |
| 38 | `SrsFixtureRegressionTests.test_move_to_known` | `self.assertEqual(result.final_state.fuel, 0)` |
| 43 | `SrsFixtureRegressionTests.test_resource_cache_single` | `self.assertIn('INTERACT_ACCEPTED', event_types(result))` |
| 44 | `SrsFixtureRegressionTests.test_resource_cache_single` | `self.assertIn('OBJECT_CONSUMED', event_types(result))` |
| 45 | `SrsFixtureRegressionTests.test_resource_cache_single` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 46 | `SrsFixtureRegressionTests.test_resource_cache_single` | `self.assertEqual(result.final_state.fuel, 5)` |
| 47 | `SrsFixtureRegressionTests.test_resource_cache_single` | `self.assertIn('resource-cache-1', result.final_state.persistent_state.consumed_object_ids)` |
| 48 | `SrsFixtureRegressionTests.test_resource_cache_single` | `self.assertTrue(result.final_state.objects['resource-cache-1'].consumed)` |
| 49 | `SrsFixtureRegressionTests.test_resource_cache_single` | `self.assertIn(Position(2, 6), result.final_state.known_state.discovered_cells)` |
| 54 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertIn('INTERACT_ACCEPTED', event_types(result))` |
| 55 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertIn('STATION_ACTIVATED', event_types(result))` |
| 56 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 57 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertEqual(result.final_state.fuel, result.final_state.max_fuel)` |
| 58 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertEqual(result.final_state.player_state.durability, 100)` |
| 59 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertEqual(result.final_state.player_state.energy, 6)` |
| 60 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertEqual(result.final_state.player_state.photon_torpedo_ammo, 6)` |
| 61 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertIn('station-1', result.final_state.persistent_state.activated_object_ids)` |
| 62 | `SrsFixtureRegressionTests.test_station_refuel` | `self.assertTrue(result.final_state.objects['station-1'].activated)` |
| 67 | `SrsFixtureRegressionTests.test_salvage_placeholder` | `self.assertIn('INTERACT_ACCEPTED', event_types(result))` |
| 68 | `SrsFixtureRegressionTests.test_salvage_placeholder` | `self.assertIn('OBJECT_CONSUMED', event_types(result))` |
| 69 | `SrsFixtureRegressionTests.test_salvage_placeholder` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 70 | `SrsFixtureRegressionTests.test_salvage_placeholder` | `self.assertIn('salvage-1', result.final_state.persistent_state.consumed_object_ids)` |
| 71 | `SrsFixtureRegressionTests.test_salvage_placeholder` | `self.assertTrue(result.final_state.objects['salvage-1'].consumed)` |
| 72 | `SrsFixtureRegressionTests.test_salvage_placeholder` | `self.assertEqual(result.final_state.player_state.salvage, 1)` |
| 77 | `SrsFixtureRegressionTests.test_salvage_reject_recover_durability` | `self.assertIn('INTERACT_REJECTED', event_types(result))` |
| 78 | `SrsFixtureRegressionTests.test_salvage_reject_recover_durability` | `self.assertEqual(primary_outcome(result), 'REJECTED_UNSUPPORTED_SALVAGE_CHOICE')` |
| 79 | `SrsFixtureRegressionTests.test_salvage_reject_recover_durability` | `self.assertEqual(result.final_state.srs_turn, 0)` |
| 80 | `SrsFixtureRegressionTests.test_salvage_reject_recover_durability` | `self.assertEqual(result.final_state.player_state.durability, 92)` |
| 81 | `SrsFixtureRegressionTests.test_salvage_reject_recover_durability` | `self.assertEqual(result.final_state.player_state.salvage, 0)` |
| 82 | `SrsFixtureRegressionTests.test_salvage_reject_recover_durability` | `self.assertNotIn('salvage-1', result.final_state.persistent_state.consumed_object_ids)` |
| 83 | `SrsFixtureRegressionTests.test_salvage_reject_recover_durability` | `self.assertFalse(result.final_state.objects['salvage-1'].consumed)` |
| 88 | `SrsFixtureRegressionTests.test_salvage_recover_energy` | `self.assertIn('INTERACT_ACCEPTED', event_types(result))` |
| 89 | `SrsFixtureRegressionTests.test_salvage_recover_energy` | `self.assertIn('OBJECT_CONSUMED', event_types(result))` |
| 90 | `SrsFixtureRegressionTests.test_salvage_recover_energy` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 91 | `SrsFixtureRegressionTests.test_salvage_recover_energy` | `self.assertEqual(result.final_state.player_state.energy, 6)` |
| 92 | `SrsFixtureRegressionTests.test_salvage_recover_energy` | `self.assertEqual(result.final_state.player_state.salvage, 1)` |
| 97 | `SrsFixtureRegressionTests.test_salvage_recover_photon_torpedo_ammo` | `self.assertIn('INTERACT_ACCEPTED', event_types(result))` |
| 98 | `SrsFixtureRegressionTests.test_salvage_recover_photon_torpedo_ammo` | `self.assertIn('OBJECT_CONSUMED', event_types(result))` |
| 99 | `SrsFixtureRegressionTests.test_salvage_recover_photon_torpedo_ammo` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 100 | `SrsFixtureRegressionTests.test_salvage_recover_photon_torpedo_ammo` | `self.assertEqual(result.final_state.player_state.photon_torpedo_ammo, 6)` |
| 101 | `SrsFixtureRegressionTests.test_salvage_recover_photon_torpedo_ammo` | `self.assertEqual(result.final_state.player_state.salvage, 1)` |
| 106 | `SrsFixtureRegressionTests.test_base_upgrade_defense` | `self.assertEqual(result.final_state.player_state.salvage, 0)` |
| 107 | `SrsFixtureRegressionTests.test_base_upgrade_defense` | `self.assertEqual(result.final_state.player_state.defense, 2)` |
| 112 | `SrsFixtureRegressionTests.test_warp_exit_s` | `self.assertIn('WARP_EXIT_ACCEPTED', event_types(result))` |
| 113 | `SrsFixtureRegressionTests.test_warp_exit_s` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 114 | `SrsFixtureRegressionTests.test_warp_exit_s` | `self.assertEqual(result.final_state.srs_turn, 1)` |
| 115 | `SrsFixtureRegressionTests.test_warp_exit_s` | `self.assertEqual(result.final_state.player_position, Position(4, 0))` |
| 116 | `SrsFixtureRegressionTests.test_warp_exit_s` | `self.assertEqual(result.final_state.fuel, 0)` |
| 121 | `SrsFixtureRegressionTests.test_rift_blocked_n` | `self.assertTrue(any(('REJECTED' in event_type for event_type in event_types(result))))` |
| 122 | `SrsFixtureRegressionTests.test_rift_blocked_n` | `self.assertEqual(primary_outcome(result), 'REJECTED_BLOCKED_EDGE')` |
| 123 | `SrsFixtureRegressionTests.test_rift_blocked_n` | `self.assertEqual(result.final_state.srs_turn, 0)` |
| 124 | `SrsFixtureRegressionTests.test_rift_blocked_n` | `self.assertEqual(result.final_state.player_position, Position(4, 0))` |
| 125 | `SrsFixtureRegressionTests.test_rift_blocked_n` | `self.assertEqual(result.final_state.fuel, 0)` |
| 130 | `SrsFixtureRegressionTests.test_shared_fuel_cost_uses_shared_fuel_without_fixing_exact_delta` | `self.assertEqual(result.summary['cost_mode'], 'SHARED_FUEL')` |
| 131 | `SrsFixtureRegressionTests.test_shared_fuel_cost_uses_shared_fuel_without_fixing_exact_delta` | `self.assertIn('MOVE_ACCEPTED', event_types(result))` |
| 132 | `SrsFixtureRegressionTests.test_shared_fuel_cost_uses_shared_fuel_without_fixing_exact_delta` | `self.assertLess(result.final_state.fuel, result.initial_state.fuel)` |
| 137 | `SrsFixtureRegressionTests.test_revisit_resource_consumed` | `self.assertIn('INTERACT_REJECTED', event_types(result))` |
| 138 | `SrsFixtureRegressionTests.test_revisit_resource_consumed` | `self.assertEqual(primary_outcome(result), 'REJECTED_ALREADY_CONSUMED')` |
| 139 | `SrsFixtureRegressionTests.test_revisit_resource_consumed` | `self.assertEqual(result.final_state.srs_turn, 0)` |
| 140 | `SrsFixtureRegressionTests.test_revisit_resource_consumed` | `self.assertEqual(result.final_state.fuel, 2)` |
| 141 | `SrsFixtureRegressionTests.test_revisit_resource_consumed` | `self.assertIn('resource-cache-1', result.final_state.persistent_state.consumed_object_ids)` |
| 142 | `SrsFixtureRegressionTests.test_revisit_resource_consumed` | `self.assertTrue(result.final_state.objects['resource-cache-1'].consumed)` |
| 143 | `SrsFixtureRegressionTests.test_revisit_resource_consumed` | `self.assertIn(Position(2, 6), result.final_state.known_state.discovered_cells)` |
| 148 | `SrsFixtureRegressionTests.test_combat_enemy_movement_tiebreak` | `self.assertIn('COMBAT_TRANSITIONED', event_types(result))` |
| 149 | `SrsFixtureRegressionTests.test_combat_enemy_movement_tiebreak` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 150 | `SrsFixtureRegressionTests.test_combat_enemy_movement_tiebreak` | `self.assertEqual(result.final_state.combat_state.enemies['enemy-1'].position, Position(2, 5))` |
| 151 | `SrsFixtureRegressionTests.test_combat_enemy_movement_tiebreak` | `self.assertEqual(result.summary['enemy_actions'][0]['target_attackable_position'], [4, 5])` |
| 155 | `SrsFixtureRegressionTests.test_combat_enemy_movement_tiebreak` | `self.assertIsNone(result.summary['enemy_actions'][0]['reaction'])` |
| 160 | `SrsFixtureRegressionTests.test_combat_torpedo_destroy_no_counterattack` | `self.assertEqual(result.final_state.combat_state.player.photon_torpedo_ammo, 5)` |
| 161 | `SrsFixtureRegressionTests.test_combat_torpedo_destroy_no_counterattack` | `self.assertFalse(result.final_state.combat_state.enemy_presence)` |
| 162 | `SrsFixtureRegressionTests.test_combat_torpedo_destroy_no_counterattack` | `self.assertEqual(result.summary['enemy_actions'], [])` |
| 167 | `SrsFixtureRegressionTests.test_combat_phaser_attack_damage` | `self.assertEqual(result.final_state.combat_state.player.energy, 5)` |
| 168 | `SrsFixtureRegressionTests.test_combat_phaser_attack_damage` | `self.assertEqual(result.final_state.combat_state.enemies['enemy-1'].durability, 4)` |
| 173 | `SrsFixtureRegressionTests.test_combat_counterattack_salvage_drop_object_tier2` | `self.assertFalse(result.final_state.combat_state.enemy_presence)` |
| 174 | `SrsFixtureRegressionTests.test_combat_counterattack_salvage_drop_object_tier2` | `self.assertEqual(result.final_state.player_state.salvage, 0)` |
| 175 | `SrsFixtureRegressionTests.test_combat_counterattack_salvage_drop_object_tier2` | `self.assertEqual(result.final_state.actual_map.cell_at(Position(2, 4)).object_id, 'enemy-drop-salvage-enemy-2')` |
| 179 | `SrsFixtureRegressionTests.test_combat_counterattack_salvage_drop_object_tier2` | `self.assertEqual(result.summary['enemy_actions'][0]['reaction']['salvage_drop'], {'reward_source': 'ENEMY_DROP', 'object_id': 'enemy-drop-salvage-enemy-2', 'position': [2, 4], 'enemy_id': 'enemy-2', 'enemy_tier': 'TIER2', 'salvage_value': 1, 'spawned': True})` |
| 191 | `SrsFixtureRegressionTests.test_combat_counterattack_salvage_drop_object_tier2` | `self.assertTrue(result.summary['enemy_actions'][0]['reaction']['enemy_destroyed'])` |
| 196 | `SrsFixtureRegressionTests.test_combat_salvage_drop_object_tier3` | `self.assertEqual(result.final_state.player_state.energy, 3)` |
| 197 | `SrsFixtureRegressionTests.test_combat_salvage_drop_object_tier3` | `self.assertEqual(result.final_state.player_state.salvage, 1)` |
| 198 | `SrsFixtureRegressionTests.test_combat_salvage_drop_object_tier3` | `self.assertEqual(result.final_state.actual_map.cell_at(Position(3, 4)).object_id, 'enemy-drop-salvage-enemy-3')` |
| 202 | `SrsFixtureRegressionTests.test_combat_salvage_drop_object_tier3` | `self.assertEqual(result.log.events[0].payload['player_action']['salvage_drop']['salvage_value'], 2)` |
| 210 | `SrsFixtureRegressionTests.test_combat_salvage_drop_then_interact` | `self.assertEqual(result.final_state.srs_turn, 2)` |
| 211 | `SrsFixtureRegressionTests.test_combat_salvage_drop_then_interact` | `self.assertEqual(result.final_state.player_position, Position(3, 4))` |
| 212 | `SrsFixtureRegressionTests.test_combat_salvage_drop_then_interact` | `self.assertEqual(result.final_state.player_state.energy, 6)` |
| 213 | `SrsFixtureRegressionTests.test_combat_salvage_drop_then_interact` | `self.assertEqual(result.final_state.player_state.salvage, 3)` |
| 214 | `SrsFixtureRegressionTests.test_combat_salvage_drop_then_interact` | `self.assertIn('enemy-drop-salvage-enemy-3', result.final_state.persistent_state.consumed_object_ids)` |
| 222 | `SrsFixtureRegressionTests.test_combat_salvage_drop_occupied_cell_skip` | `self.assertEqual(result.final_state.player_state.salvage, 0)` |
| 223 | `SrsFixtureRegressionTests.test_combat_salvage_drop_occupied_cell_skip` | `self.assertEqual(result.final_state.actual_map.cell_at(Position(3, 3)).object_id, 'salvage-1')` |
| 224 | `SrsFixtureRegressionTests.test_combat_salvage_drop_occupied_cell_skip` | `self.assertEqual(result.log.events[0].payload['player_action']['salvage_drop']['skip_reason'], 'OCCUPIED_CELL')` |
| 232 | `SrsFixtureRegressionTests.test_combat_salvage_no_drop_tier1` | `self.assertEqual(result.final_state.player_state.salvage, 2)` |
| 237 | `SrsFixtureRegressionTests.test_combat_enemy_defend` | `self.assertEqual(result.final_state.combat_state.player.durability, 96)` |
| 238 | `SrsFixtureRegressionTests.test_combat_enemy_defend` | `self.assertEqual(result.summary['enemy_actions'][0]['reaction']['resolved_reaction'], 'DEFEND')` |
| 243 | `SrsFixtureRegressionTests.test_combat_enemy_counterattack` | `self.assertEqual(result.final_state.combat_state.player.durability, 94)` |
| 244 | `SrsFixtureRegressionTests.test_combat_enemy_counterattack` | `self.assertEqual(result.final_state.combat_state.enemies['enemy-1'].durability, 2)` |
| 245 | `SrsFixtureRegressionTests.test_combat_enemy_counterattack` | `self.assertEqual(result.summary['enemy_actions'][0]['reaction']['resolved_reaction'], 'COUNTERATTACK')` |
| 250 | `SrsFixtureRegressionTests.test_combat_enemy_counterattack_fallback_energy` | `self.assertEqual(result.final_state.combat_state.player.durability, 97)` |
| 251 | `SrsFixtureRegressionTests.test_combat_enemy_counterattack_fallback_energy` | `self.assertEqual(result.final_state.combat_state.player.energy, 1)` |
| 252 | `SrsFixtureRegressionTests.test_combat_enemy_counterattack_fallback_energy` | `self.assertTrue(result.summary['enemy_actions'][0]['reaction']['fallback_to_defend'])` |
| 257 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger3` | `self.assertEqual(result.final_state.combat_state.player.energy, 1)` |
| 258 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger3` | `self.assertEqual(result.final_state.combat_state.player.durability, 59)` |
| 259 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger3` | `self.assertEqual([action['enemy_id'] for action in result.log.events[1].payload['enemy_actions']], ['enemy-1', 'enemy-2', 'enemy-4'])` |
| 263 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger3` | `self.assertEqual(result.log.events[1].payload['player_energy_after'], 3)` |
| 264 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger3` | `self.assertEqual(result.log.events[4].payload['player_energy_after'], 1)` |
| 265 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger3` | `self.assertEqual([action['reaction']['resolved_reaction'] for action in result.log.events[4].payload['enemy_actions']], ['COUNTERATTACK', 'COUNTERATTACK', 'DEFEND'])` |
| 273 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger4` | `self.assertEqual(result.final_state.combat_state.player.energy, 1)` |
| 274 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger4` | `self.assertEqual(result.final_state.combat_state.player.durability, 50)` |
| 275 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger4` | `self.assertEqual([action['enemy_id'] for action in result.log.events[1].payload['enemy_actions']], ['enemy-1', 'enemy-2', 'enemy-3', 'enemy-4'])` |
| 279 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger4` | `self.assertEqual(result.log.events[1].payload['player_energy_after'], 2)` |
| 280 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger4` | `self.assertEqual(result.log.events[4].payload['player_energy_after'], 1)` |
| 281 | `SrsFixtureRegressionTests.test_combat_energy_pressure_danger4` | `self.assertEqual([action['reaction']['resolved_reaction'] for action in result.log.events[4].payload['enemy_actions']], ['COUNTERATTACK', 'DEFEND', 'DEFEND', 'DEFEND'])` |
| 289 | `SrsFixtureRegressionTests.test_combat_encounter_spawn_cap` | `self.assertEqual(result.log.events, ())` |
| 290 | `SrsFixtureRegressionTests.test_combat_encounter_spawn_cap` | `self.assertEqual(result.summary['combat_enemy_positions'], {'enemy-1': [1, 0], 'enemy-2': [2, 0], 'enemy-3': [3, 0]})` |
| 298 | `SrsFixtureRegressionTests.test_combat_encounter_spawn_cap` | `self.assertEqual(result.summary['combat_enemy_durabilities'], {'enemy-1': 3, 'enemy-2': 3, 'enemy-3': 5})` |
| 310 | `SrsFixtureRegressionTests.test_combat_encounter_wait_nebula` | `self.assertEqual(event_types(result), ['WAIT_ACCEPTED', 'ENCOUNTER_ROLLED'])` |
| 311 | `SrsFixtureRegressionTests.test_combat_encounter_wait_nebula` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 312 | `SrsFixtureRegressionTests.test_combat_encounter_wait_nebula` | `self.assertTrue(result.final_state.combat_state.enemy_presence)` |
| 313 | `SrsFixtureRegressionTests.test_combat_encounter_wait_nebula` | `self.assertAlmostEqual(result.log.events[1].payload['actual_encounter_chance'], 0.126)` |
| 318 | `SrsFixtureRegressionTests.test_combat_encounter_wait_base_docked` | `self.assertEqual(event_types(result), ['WAIT_ACCEPTED'])` |
| 319 | `SrsFixtureRegressionTests.test_combat_encounter_wait_base_docked` | `self.assertEqual(primary_outcome(result), 'ACCEPTED')` |
| 320 | `SrsFixtureRegressionTests.test_combat_encounter_wait_base_docked` | `self.assertIsNone(result.final_state.combat_state)` |

### `srs/test_fixtures.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 74 | `SrsFixtureTests.test_all_fixture_json_loads` | `self.assertIsInstance(payload, dict)` |
| 83 | `SrsFixtureTests.test_all_fixture_runs_are_deterministic` | `self.assertEqual(first, second)` |
| 91 | `SrsFixtureTests.test_fixture_runner_validates_expectations` | `self.assertRaisesRegex(SrsFixtureError, 'expect mismatch for fuel')` |
| 101 | `SrsFixtureTests.test_fixture_runner_rejects_unknown_command_field` | `self.assertRaisesRegex(SrsFixtureError, 'unknown command field')` |
| 113 | `SrsFixtureTests.test_fixture_exit_classification_and_spawn_are_explicit` | `self.assertEqual(state.descriptor.spawn_position, Position(0, 0))` |
| 114 | `SrsFixtureTests.test_fixture_exit_classification_and_spawn_are_explicit` | `self.assertEqual(state.player_position, Position(0, 0))` |
| 115 | `SrsFixtureTests.test_fixture_exit_classification_and_spawn_are_explicit` | `self.assertEqual(state.actual_map.cell_at(Position(0, 0)).warp_flags, frozenset())` |
| 116 | `SrsFixtureTests.test_fixture_exit_classification_and_spawn_are_explicit` | `self.assertEqual(state.actual_map.cell_at(Position(4, 8)).warp_flags, frozenset({Direction.N}))` |
| 126 | `SrsFixtureTests.test_fixture_accepts_explicit_non_rift_profile_with_rift_boundary` | `self.assertEqual(state.actual_map.cell_at(Position(4, 8)).terrain.value, 'RIFT_BARRIER')` |
| 127 | `SrsFixtureTests.test_fixture_accepts_explicit_non_rift_profile_with_rift_boundary` | `self.assertEqual(state.persistent_state.rift_blocked_edges, frozenset({Direction.N}))` |
| 128 | `SrsFixtureTests.test_fixture_accepts_explicit_non_rift_profile_with_rift_boundary` | `self.assertEqual(state.objects['station-1'].object_type.value, 'STATION')` |
| 129 | `SrsFixtureTests.test_fixture_accepts_explicit_non_rift_profile_with_rift_boundary` | `self.assertIsNone(state.known_state.known_cells.get(Position(4, 8)))` |
| 137 | `SrsFixtureTests.test_fixture_rejects_legacy_sector_fields_even_if_new_fields_exist` | `self.assertRaisesRegex(SrsFixtureError, 'legacy sector field')` |
| 148 | `SrsFixtureTests.test_fixture_terrain_override_is_applied_after_restore_validation` | `self.assertEqual(state.actual_map.cell_at(Position(4, 0)).terrain.value, 'ASTEROID')` |
| 154 | `SrsFixtureTests.test_fixture_runner_outputs_jsonable_result` | `self.assertEqual(payload['fixture_id'], 'resource_cache_single_9x9')` |
| 155 | `SrsFixtureTests.test_fixture_runner_outputs_jsonable_result` | `self.assertEqual(payload['final_state']['fuel'], 5)` |
| 184 | `SrsFixtureTests.test_fixture_explicit_drop_salvage_override_bypasses_random_roll` | `self.assertEqual(result.summary['combat_enemy_salvage_drops'], {'enemy-1': {'enemy_tier': 'TIER1', 'salvage_drop_chance': None, 'salvage_drop_roll': None, 'drop_salvage': True}, 'enemy-2': {'enemy_tier': 'TIER2', 'salvage_drop_chance': None, 'salvage_drop_roll': None, 'drop_salvage': False}})` |
| 208 | `SrsFixtureTests.test_fixture_runner_validates_render_not_contains` | `self.assertRaisesRegex(SrsFixtureError, 'expect mismatch for render_not_contains')` |
| 216 | `SrsFixtureTests.test_resource_cache_fixture_restores_manual_eval_discovered_cells` | `self.assertEqual(result.initial_state.known_state.discovered_cells, frozenset({Position(2, 6), Position(2, 5), Position(3, 6), Position(1, 6)}))` |
| 231 | `SrsFixtureTests.test_revisit_resource_fixture_preserves_manual_eval_discovered_cells` | `self.assertEqual(result.initial_state.known_state.discovered_cells, frozenset({Position(2, 6), Position(2, 5), Position(3, 6), Position(1, 6)}))` |
| 246 | `SrsFixtureTests.test_nebula_fixture_applies_cell_override_before_observation` | `self.assertEqual(len(result.final_state.known_state.discovered_cells), 9)` |
| 247 | `SrsFixtureTests.test_nebula_fixture_applies_cell_override_before_observation` | `self.assertEqual(result.final_state.actual_map.cell_at(Position(4, 1)).terrain.value, 'NEBULA')` |
| 258 | `SrsFixtureTests.test_combat_fixture_blocks_warp_and_advances_phase_deterministically` | `self.assertEqual(result.final_state.combat_state.phase.value, 'ENEMY_ACTION')` |
| 259 | `SrsFixtureTests.test_combat_fixture_blocks_warp_and_advances_phase_deterministically` | `self.assertEqual(result.final_state.combat_state.combat_turn, 1)` |
| 260 | `SrsFixtureTests.test_combat_fixture_blocks_warp_and_advances_phase_deterministically` | `self.assertTrue(result.final_state.combat_state.enemy_presence)` |
| 261 | `SrsFixtureTests.test_combat_fixture_blocks_warp_and_advances_phase_deterministically` | `self.assertEqual(result.final_state.combat_state.player.energy, 6)` |
| 268 | `SrsFixtureTests.test_combat_attackability_fixtures_cover_allow_and_reject_cases` | `self.assertEqual(clear.final_state.combat_state.phase.value, 'PLAYER_ATTACK')` |
| 269 | `SrsFixtureTests.test_combat_attackability_fixtures_cover_allow_and_reject_cases` | `self.assertEqual(blocked.final_state.combat_state.phase.value, 'ENEMY_ACTION')` |
| 270 | `SrsFixtureTests.test_combat_attackability_fixtures_cover_allow_and_reject_cases` | `self.assertEqual(out_of_range.final_state.combat_state.phase.value, 'ENEMY_ACTION')` |
| 275 | `SrsFixtureTests.test_enemy_movement_fixture_keeps_target_path_and_final_position_deterministic` | `self.assertEqual(result.final_state.combat_state.phase.value, 'PLAYER_MOVEMENT')` |
| 276 | `SrsFixtureTests.test_enemy_movement_fixture_keeps_target_path_and_final_position_deterministic` | `self.assertEqual(result.final_state.combat_state.enemies['enemy-1'].position, Position(2, 5))` |
| 277 | `SrsFixtureTests.test_enemy_movement_fixture_keeps_target_path_and_final_position_deterministic` | `self.assertEqual(result.summary['enemy_actions'], [{'enemy_id': 'enemy-1', 'start_position': [0, 4], 'target_attackable_position': [4, 5], 'planned_path': [[0, 5], [1, 5], [2, 5], [3, 5], [4, 5]], 'moved_path': [[0, 5], [1, 5], [2, 5]], 'final_position': [2, 5], 'movement_power': 3, 'movement_cost': 50, 'attacked_player': False, 'can_attack_before_move': False, 'can_attack_after_move': False, 'reaction': None}])` |
| 307 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertFalse(torpedo.final_state.combat_state.enemy_presence)` |
| 308 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(torpedo.final_state.combat_state.player.photon_torpedo_ammo, 5)` |
| 309 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(phaser.final_state.combat_state.enemies['enemy-1'].durability, 4)` |
| 310 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(phaser.final_state.combat_state.player.energy, 5)` |
| 311 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(defend.final_state.combat_state.player.durability, 96)` |
| 312 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(defend.summary['enemy_actions'][0]['reaction']['resolved_reaction'], 'DEFEND')` |
| 316 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(counterattack.final_state.combat_state.player.durability, 94)` |
| 317 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(counterattack.final_state.combat_state.enemies['enemy-1'].durability, 2)` |
| 318 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(counterattack.summary['enemy_actions'][0]['reaction']['resolved_reaction'], 'COUNTERATTACK')` |
| 322 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertTrue(fallback.summary['enemy_actions'][0]['reaction']['fallback_to_defend'])` |
| 323 | `SrsFixtureTests.test_combat_resolution_fixtures_cover_attack_and_reaction_outcomes` | `self.assertEqual(fallback.final_state.combat_state.player.energy, 1)` |
| 329 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | `self.assertEqual([action['enemy_id'] for action in danger3.log.events[1].payload['enemy_actions']], ['enemy-1', 'enemy-2', 'enemy-4'])` |
| 333 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | `self.assertEqual(danger3.log.events[1].payload['player_energy_after'], 3)` |
| 334 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | `self.assertEqual(danger3.log.events[4].payload['player_energy_after'], 1)` |
| 335 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | `self.assertTrue(danger3.log.events[4].payload['enemy_actions'][2]['reaction']['fallback_to_defend'])` |
| 336 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | `self.assertEqual([action['enemy_id'] for action in danger4.log.events[1].payload['enemy_actions']], ['enemy-1', 'enemy-2', 'enemy-3', 'enemy-4'])` |
| 340 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | `self.assertEqual(danger4.log.events[1].payload['player_energy_after'], 2)` |
| 341 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | `self.assertEqual(danger4.log.events[4].payload['player_energy_after'], 1)` |
| 342 | `SrsFixtureTests.test_multi_enemy_pressure_fixtures_preserve_tier_order_and_energy_pressure` | `self.assertTrue(danger4.log.events[4].payload['enemy_actions'][1]['reaction']['fallback_to_defend'])` |
| 347 | `SrsFixtureTests.test_encounter_spawn_fixture_accepts_fixed_composition_and_spawn_cap` | `self.assertEqual(result.summary['combat_enemy_positions'], {'enemy-1': [1, 0], 'enemy-2': [2, 0], 'enemy-3': [3, 0]})` |
| 355 | `SrsFixtureTests.test_encounter_spawn_fixture_accepts_fixed_composition_and_spawn_cap` | `self.assertEqual(result.summary['combat_enemy_durabilities'], {'enemy-1': 3, 'enemy-2': 3, 'enemy-3': 5})` |
| 380 | `SrsFixtureTests.test_custom_orthogonal_raw_cost_is_used_by_movement_and_enemy_pathfinding` | `self.assertEqual(movement_result.events[0].payload['movement_raw_cost'], 7)` |
| 401 | `SrsFixtureTests.test_custom_orthogonal_raw_cost_is_used_by_movement_and_enemy_pathfinding` | `self.assertEqual(enemy_result.events[0].payload['enemy_actions'][0]['movement_cost'], 14)` |
| 405 | `SrsFixtureTests.test_required_fixture_set_exists` | `self.assertTrue(REQUIRED_FIXTURES.issubset(existing))` |

### `srs/test_generate.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 108 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertEqual(state.player_position, Position(0, 0))` |
| 109 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertEqual(state.actual_map.cell_at(Position(0, 0)).terrain.value, 'FLOOR')` |
| 110 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertIsNone(state.actual_map.cell_at(Position(0, 0)).object_id)` |
| 112 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertFalse(cell.warp_flags & descriptor.board_edge_directions)` |
| 113 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertFalse(cell.warp_flags & descriptor.rift_blocked_edges)` |
| 114 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertEqual(state.actual_map.cell_at(Position(4, 8)).terrain.value, 'RIFT_BARRIER')` |
| 115 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertEqual(state.actual_map.cell_at(Position(4, 0)).terrain.value, 'FLOOR')` |
| 116 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertEqual(state.persistent_state.spawn_position, descriptor.spawn_position)` |
| 117 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertEqual(state.persistent_state.allowed_exit_edges, descriptor.allowed_exit_edges)` |
| 118 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertEqual(state.persistent_state.board_edge_directions, descriptor.board_edge_directions)` |
| 119 | `SrsGenerateTests.test_spawn_and_board_edge_are_independent_of_exit_permission` | `self.assertEqual(state.persistent_state.rift_blocked_edges, descriptor.rift_blocked_edges)` |
| 135 | `SrsGenerateTests.test_board_edges_remain_passable_for_multiple_seeds_and_rift_corners` | `self.assertTrue(rifts)` |
| 137 | `SrsGenerateTests.test_board_edges_remain_passable_for_multiple_seeds_and_rift_corners` | `self.assertFalse(is_impassable_cell(state, position), (board, seed, rift, position))` |
| 144 | `SrsGenerateTests.test_seed_zero_southwest_board_edge_is_passable` | `self.assertFalse(is_impassable_cell(state, Position(4, 0)))` |
| 147 | `SrsGenerateTests.test_internal_edge_positions_are_lower_left_origin` | `self.assertEqual(EDGE_POSITIONS, {Direction.N: Position(4, 8), Direction.E: Position(8, 4), Direction.S: Position(4, 0), Direction.W: Position(0, 4)})` |
| 170 | `SrsGenerateTests.test_same_seed_same_map` | `self.assertEqual(summarize_state(first), summarize_state(second))` |
| 198 | `SrsGenerateTests.test_different_seed_changes_summary` | `self.assertNotEqual(summarize_state(first)['object_positions'], summarize_state(second)['object_positions'])` |
| 213 | `SrsGenerateTests.test_rift_requires_blocked_edges` | `self.assertRaises(SrsModelError)` |
| 227 | `SrsGenerateTests.test_non_rift_accepts_blocked_edges` | `self.assertEqual(state.actual_map.cell_at(Position(4, 8)).terrain.value, 'RIFT_BARRIER')` |
| 240 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(state.actual_map.cell_at(position).terrain.value, 'RIFT_BARRIER')` |
| 241 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(state.actual_map.cell_at(Position(0, 0)).terrain.value, 'RIFT_BARRIER')` |
| 243 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertFalse(is_impassable_cell(state, position))` |
| 245 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(flags, set(descriptor.allowed_exit_edges))` |
| 246 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(state.player_position, descriptor.spawn_position)` |
| 247 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertIsNone(state.actual_map.cell_at(state.player_position).object_id)` |
| 249 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(counts['STAR'], 1)` |
| 251 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(counts['STATION'], 1)` |
| 253 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertTrue(is_base_docked(replace(state, player_position=Position(station.x + 1, station.y))))` |
| 255 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(counts['RESOURCE_CACHE'], 1)` |
| 256 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(state.objects['resource-cache-1'].metadata['fuel_restore'], 3)` |
| 258 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertEqual(counts['SALVAGE'], 1)` |
| 260 | `SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` | `self.assertFalse(any((cell.terrain.value == 'RIFT_DISTORTION' for _, cell in _iter_cells(state))))` |
| 272 | `SrsGenerateTests.test_entry_edge_blocked_is_rejected` | `self.assertRaises(SrsModelError)` |
| 285 | `SrsGenerateTests.test_rejects_non_9x9_size` | `self.assertRaisesRegex(SrsGenerationError, 'only 9x9')` |
| 302 | `SrsGenerateTests.test_blocked_edge_has_no_warp_flags` | `self.assertFalse(any((Direction.N in cell.warp_flags for _, cell in _iter_cells(state))))` |
| 322 | `SrsGenerateTests.test_north_blocked_edge_line_is_rift_barrier` | `self.assertEqual(state.actual_map.cell_at(Position(x, 8)).terrain.value, 'RIFT_BARRIER')` |
| 340 | `SrsGenerateTests.test_south_blocked_edge_line_is_rift_barrier` | `self.assertEqual(state.actual_map.cell_at(Position(x, 0)).terrain.value, 'RIFT_BARRIER')` |
| 363 | `SrsGenerateTests.test_all_floor_open_edges_have_multiple_warp_flags` | `self.assertGreater(len(positions), 1)` |
| 379 | `SrsGenerateTests.test_all_floor_corners_can_have_two_warp_flags` | `self.assertEqual(state.actual_map.cell_at(Position(0, 0)).warp_flags, frozenset({Direction.S, Direction.W}))` |
| 383 | `SrsGenerateTests.test_all_floor_corners_can_have_two_warp_flags` | `self.assertEqual(state.actual_map.cell_at(Position(8, 0)).warp_flags, frozenset({Direction.S, Direction.E}))` |
| 387 | `SrsGenerateTests.test_all_floor_corners_can_have_two_warp_flags` | `self.assertEqual(state.actual_map.cell_at(Position(0, 8)).warp_flags, frozenset({Direction.N, Direction.W}))` |
| 391 | `SrsGenerateTests.test_all_floor_corners_can_have_two_warp_flags` | `self.assertEqual(state.actual_map.cell_at(Position(8, 8)).warp_flags, frozenset({Direction.N, Direction.E}))` |
| 412 | `SrsGenerateTests.test_non_blocked_rift_edges_still_have_warp_candidates` | `self.assertTrue(any((direction in state.actual_map.cell_at(position).warp_flags for position in _edge_positions(state, direction))))` |
| 437 | `SrsGenerateTests.test_warp_flag_cells_are_floor_and_object_free` | `self.assertEqual(cell.terrain.value, 'FLOOR')` |
| 438 | `SrsGenerateTests.test_warp_flag_cells_are_floor_and_object_free` | `self.assertIsNone(cell.object_id)` |
| 454 | `SrsGenerateTests.test_star_exactly_one` | `self.assertEqual(summarize_state(state)['object_counts']['STAR'], 1)` |
| 470 | `SrsGenerateTests.test_planet_count_for_9x9_is_two` | `self.assertEqual(summarize_state(state)['object_counts']['PLANET'], 2)` |
| 486 | `SrsGenerateTests.test_normal_has_one_salvage` | `self.assertEqual(summarize_state(state)['object_counts']['SALVAGE'], 1)` |
| 502 | `SrsGenerateTests.test_base_has_one_station` | `self.assertEqual(summarize_state(state)['object_counts']['STATION'], 1)` |
| 518 | `SrsGenerateTests.test_resource_has_one_resource_cache` | `self.assertEqual(summarize_state(state)['object_counts']['RESOURCE_CACHE'], 1)` |
| 535 | `SrsGenerateTests.test_resource_cache_has_fuel_restore_metadata` | `self.assertEqual(resource_cache.metadata['fuel_restore'], 3)` |
| 538 | `SrsGenerateTests.test_resource_cache_one_cache_restore_is_3` | `self.assertEqual(resource_cache_restore_values(1), (3,))` |
| 541 | `SrsGenerateTests.test_resource_cache_two_cache_restore_is_fixed_3` | `self.assertEqual(resource_cache_restore_values(2), (3, 3))` |
| 544 | `SrsGenerateTests.test_resource_cache_three_cache_restore_is_fixed_3` | `self.assertEqual(resource_cache_restore_values(3), (3, 3, 3))` |
| 561 | `SrsGenerateTests.test_resource_cache_restore_metadata_is_positive_int` | `self.assertIs(type(fuel_restore), int)` |
| 562 | `SrsGenerateTests.test_resource_cache_restore_metadata_is_positive_int` | `self.assertGreater(fuel_restore, 0)` |
| 565 | `SrsGenerateTests.test_resource_cache_restore_values_zero_caches_returns_empty` | `self.assertEqual(resource_cache_restore_values(0), ())` |
| 568 | `SrsGenerateTests.test_resource_cache_restore_values_accepts_more_than_three` | `self.assertEqual(resource_cache_restore_values(4), (3, 3, 3, 3))` |
| 584 | `SrsGenerateTests.test_rift_has_one_salvage` | `self.assertEqual(summarize_state(state)['object_counts']['SALVAGE'], 1)` |
| 600 | `SrsGenerateTests.test_actual_map_and_known_state_are_separated` | `self.assertTrue(any((cell.object_id is not None for _, cell in _iter_cells(state))))` |
| 601 | `SrsGenerateTests.test_actual_map_and_known_state_are_separated` | `self.assertEqual(state.known_state.discovered_cells, frozenset())` |
| 615 | `SrsGenerateTests.test_persistent_state_records_generation_identity` | `self.assertEqual(state.persistent_state.generated_map_id, 'rift-1:4001')` |
| 616 | `SrsGenerateTests.test_persistent_state_records_generation_identity` | `self.assertEqual(state.persistent_state.generation_seed, 4001)` |
| 617 | `SrsGenerateTests.test_persistent_state_records_generation_identity` | `self.assertEqual(state.persistent_state.rift_blocked_edges, frozenset({Direction.N}))` |
| 618 | `SrsGenerateTests.test_persistent_state_records_generation_identity` | `self.assertEqual(state.persistent_state.warp_flags[Position(8, 4)], frozenset({Direction.E}))` |
| 619 | `SrsGenerateTests.test_persistent_state_records_generation_identity` | `self.assertEqual(state.persistent_state.warp_flags[Position(0, 0)], frozenset({Direction.S, Direction.W}))` |
| 623 | `SrsGenerateTests.test_persistent_state_records_generation_identity` | `self.assertEqual(set(state.persistent_state.celestial_body_positions), {'star-1', 'planet-1', 'planet-2'})` |
| 629 | `SrsGenerateTests.test_fixture_normal_minimal_9x9` | `self.assert_fixture('normal_minimal_9x9.json')` |
| 632 | `SrsGenerateTests.test_fixture_base_minimal_9x9` | `self.assert_fixture('base_minimal_9x9.json')` |
| 635 | `SrsGenerateTests.test_fixture_resource_minimal_9x9` | `self.assert_fixture('resource_minimal_9x9.json')` |
| 638 | `SrsGenerateTests.test_fixture_rift_n_blocked_9x9` | `self.assert_fixture('rift_n_blocked_9x9.json')` |
| 657 | `SrsGenerateTests.assert_fixture` | `self.assertEqual(summary[key], value)` |

### `srs/test_integrated_combat.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 47 | `IntegratedCombatTests.assert_rejected` | `self.assertEqual(result.state, state)` |
| 48 | `IntegratedCombatTests.assert_rejected` | `self.assertEqual([event.event_type for event in result.events], [COMBAT_REJECTED])` |
| 49 | `IntegratedCombatTests.assert_rejected` | `self.assertIn('outcome', result.events[0].payload)` |
| 57 | `IntegratedCombatTests.test_visible_ids_are_sorted_by_tier_then_insertion_and_require_discovery` | `self.assertEqual(visible_combat_enemy_ids(state), ('two', 'three', 'one'))` |
| 58 | `IntegratedCombatTests.test_visible_ids_are_sorted_by_tier_then_insertion_and_require_discovery` | `self.assertEqual(visible_combat_enemy_ids(replace(state, combat_state=None)), ())` |
| 59 | `IntegratedCombatTests.test_visible_ids_are_sorted_by_tier_then_insertion_and_require_discovery` | `self.assertEqual(visible_combat_enemy_ids(combat_state()), ())` |
| 66 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual([e.event_type for e in result.events], [WAIT_ACCEPTED, COMBAT_TRANSITIONED])` |
| 67 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual(result.state.srs_turn, state.srs_turn + 1)` |
| 68 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual(result.state.player_position, state.player_position)` |
| 69 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual(result.state.fuel, state.fuel)` |
| 70 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual(result.state.combat_state.player, state.combat_state.player)` |
| 71 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual(result.state.combat_state.enemies, state.combat_state.enemies)` |
| 72 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual(result.state.combat_state.player_attack_target_id, 'close')` |
| 73 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)` |
| 74 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertTrue(all((e.srs_turn == result.state.srs_turn for e in result.events)))` |
| 75 | `IntegratedCombatTests.test_wait_selects_first_usable_visible_enemy_and_does_not_fire` | `self.assertEqual(result.events[-1].payload['command_type'], 'COMBAT_STEP')` |
| 87 | `IntegratedCombatTests.test_resource_and_los_determine_phase_without_spending_resources` | `self.assertEqual(result.state.combat_state.phase, expected)` |
| 88 | `IntegratedCombatTests.test_resource_and_los_determine_phase_without_spending_resources` | `self.assertEqual(result.state.combat_state.player, player)` |
| 91 | `IntegratedCombatTests.test_resource_and_los_determine_phase_without_spending_resources` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)` |
| 92 | `IntegratedCombatTests.test_resource_and_los_determine_phase_without_spending_resources` | `self.assertIsNone(result.state.combat_state.player_attack_target_id)` |
| 110 | `IntegratedCombatTests.test_nondefault_weapon_costs_and_range_control_automatic_selection` | `self.assertEqual(result.state.combat_state.phase, expected)` |
| 111 | `IntegratedCombatTests.test_nondefault_weapon_costs_and_range_control_automatic_selection` | `self.assertEqual(result.state.combat_state.player, player)` |
| 120 | `IntegratedCombatTests.test_move_stops_before_enemy_at_first_or_later_step` | `self.assertEqual(result.events[0].event_type, STOPPED_BEFORE_IMPASSABLE)` |
| 121 | `IntegratedCombatTests.test_move_stops_before_enemy_at_first_or_later_step` | `self.assertEqual(result.state.player_position, expected_pos)` |
| 122 | `IntegratedCombatTests.test_move_stops_before_enemy_at_first_or_later_step` | `self.assertEqual(result.state.srs_turn, 1)` |
| 123 | `IntegratedCombatTests.test_move_stops_before_enemy_at_first_or_later_step` | `self.assertEqual(result.state.fuel, state.fuel)` |
| 124 | `IntegratedCombatTests.test_move_stops_before_enemy_at_first_or_later_step` | `self.assertEqual(result.events[-1].event_type, COMBAT_TRANSITIONED)` |
| 125 | `IntegratedCombatTests.test_move_stops_before_enemy_at_first_or_later_step` | `self.assertEqual(result.events[0].payload['blocked_position'], [target_pos.x, target_pos.y])` |
| 135 | `IntegratedCombatTests.test_phase_advance_failure_rolls_back_movement_and_observation` | `self.assertEqual(result.state, state)` |
| 136 | `IntegratedCombatTests.test_phase_advance_failure_rolls_back_movement_and_observation` | `self.assertEqual([e.event_type for e in result.events], [COMBAT_REJECTED])` |
| 137 | `IntegratedCombatTests.test_phase_advance_failure_rolls_back_movement_and_observation` | `self.assertEqual(result.events[0].payload['command_type'], 'COMBAT_STEP')` |
| 138 | `IntegratedCombatTests.test_phase_advance_failure_rolls_back_movement_and_observation` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_INJECTED')` |
| 139 | `IntegratedCombatTests.test_phase_advance_failure_rolls_back_movement_and_observation` | `self.assertEqual(result.events[0].srs_turn, state.srs_turn)` |
| 154 | `IntegratedCombatTests.test_phase_advance_domain_errors_reject_move_wait_and_handoff` | `self.assertIs(result.state, state)` |
| 155 | `IntegratedCombatTests.test_phase_advance_domain_errors_reject_move_wait_and_handoff` | `self.assertEqual(len(result.events), 1)` |
| 157 | `IntegratedCombatTests.test_phase_advance_domain_errors_reject_move_wait_and_handoff` | `self.assertEqual(event.event_type, COMBAT_REJECTED)` |
| 158 | `IntegratedCombatTests.test_phase_advance_domain_errors_reject_move_wait_and_handoff` | `self.assertEqual(event.srs_turn, state.srs_turn)` |
| 159 | `IntegratedCombatTests.test_phase_advance_domain_errors_reject_move_wait_and_handoff` | `self.assertEqual(event.payload['command_type'], 'COMBAT_STEP')` |
| 160 | `IntegratedCombatTests.test_phase_advance_domain_errors_reject_move_wait_and_handoff` | `self.assertEqual(event.payload['phase'], 'PLAYER_MOVEMENT')` |
| 161 | `IntegratedCombatTests.test_phase_advance_domain_errors_reject_move_wait_and_handoff` | `self.assertEqual(event.payload['outcome'], 'REJECTED_PHASE_ADVANCE_FAILED')` |
| 173 | `IntegratedCombatTests.test_phase_advance_domain_error_on_combat_step_keeps_legacy_behavior` | `self.assertRaises(SrsCombatError)` |
| 175 | `IntegratedCombatTests.test_phase_advance_domain_error_on_combat_step_keeps_legacy_behavior` | `self.assertIs(result.state, state)` |
| 176 | `IntegratedCombatTests.test_phase_advance_domain_error_on_combat_step_keeps_legacy_behavior` | `self.assertEqual(len(result.events), 1)` |
| 177 | `IntegratedCombatTests.test_phase_advance_domain_error_on_combat_step_keeps_legacy_behavior` | `self.assertEqual(result.events[0].event_type, COMBAT_REJECTED)` |
| 178 | `IntegratedCombatTests.test_phase_advance_domain_error_on_combat_step_keeps_legacy_behavior` | `self.assertEqual(result.events[0].srs_turn, state.srs_turn)` |
| 179 | `IntegratedCombatTests.test_phase_advance_domain_error_on_combat_step_keeps_legacy_behavior` | `self.assertEqual(result.events[0].payload['outcome'], 'REJECTED_PHASE_ADVANCE_FAILED')` |
| 185 | `IntegratedCombatTests.test_handoff_advances_only_once_without_movement_or_turn` | `self.assertEqual(result.state.srs_turn, state.srs_turn)` |
| 186 | `IntegratedCombatTests.test_handoff_advances_only_once_without_movement_or_turn` | `self.assertEqual(result.state.player_position, state.player_position)` |
| 187 | `IntegratedCombatTests.test_handoff_advances_only_once_without_movement_or_turn` | `self.assertEqual(result.state.fuel, state.fuel)` |
| 188 | `IntegratedCombatTests.test_handoff_advances_only_once_without_movement_or_turn` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)` |
| 190 | `IntegratedCombatTests.test_handoff_advances_only_once_without_movement_or_turn` | `self.assertEqual(again.state, result.state)` |
| 191 | `IntegratedCombatTests.test_handoff_advances_only_once_without_movement_or_turn` | `self.assertEqual([e.event_type for e in again.events], [COMBAT_REJECTED])` |
| 204 | `IntegratedCombatTests.test_invalid_input_is_rejected_atomically` | `self.assert_rejected(state, command, **kwargs)` |
| 205 | `IntegratedCombatTests.test_invalid_input_is_rejected_atomically` | `self.assert_rejected(replace(state, combat_state=None), SrsCommand(command_type='WAIT'))` |
| 206 | `IntegratedCombatTests.test_invalid_input_is_rejected_atomically` | `self.assert_rejected(combat_state(), SrsCommand(command_type='WAIT'))` |
| 208 | `IntegratedCombatTests.test_invalid_input_is_rejected_atomically` | `self.assert_rejected(replace(state, combat_state=replace(state.combat_state, player=dead)), SrsCommand(command_type='WAIT'))` |
| 210 | `IntegratedCombatTests.test_invalid_input_is_rejected_atomically` | `self.assert_rejected(combat_state(overlap), SrsCommand(command_type='WAIT'))` |
| 218 | `IntegratedCombatTests.test_attack_requires_explicit_visible_target_and_rejection_preserves_old_target` | `self.assert_rejected(state, attack)` |
| 219 | `IntegratedCombatTests.test_attack_requires_explicit_visible_target_and_rejection_preserves_old_target` | `self.assert_rejected(state, attack, target_enemy_id='second')` |
| 220 | `IntegratedCombatTests.test_attack_requires_explicit_visible_target_and_rejection_preserves_old_target` | `self.assert_rejected(state, SrsCommand(command_type='COMBAT_STEP'))` |
| 222 | `IntegratedCombatTests.test_attack_requires_explicit_visible_target_and_rejection_preserves_old_target` | `self.assertEqual(result.events[0].event_type, COMBAT_TRANSITIONED)` |
| 223 | `IntegratedCombatTests.test_attack_requires_explicit_visible_target_and_rejection_preserves_old_target` | `self.assertEqual(result.state.combat_state.enemies['first'].durability, first.durability - 1)` |
| 224 | `IntegratedCombatTests.test_attack_requires_explicit_visible_target_and_rejection_preserves_old_target` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)` |
| 234 | `IntegratedCombatTests.test_enemy_paths_avoid_current_occupancy_and_are_deterministic` | `self.assertEqual(result, repeated)` |
| 237 | `IntegratedCombatTests.test_enemy_paths_avoid_current_occupancy_and_are_deterministic` | `self.assertEqual([a['enemy_id'] for a in actions], ['first', 'second'])` |
| 241 | `IntegratedCombatTests.test_enemy_paths_avoid_current_occupancy_and_are_deterministic` | `self.assertFalse(set(path) & occupied)` |
| 242 | `IntegratedCombatTests.test_enemy_paths_avoid_current_occupancy_and_are_deterministic` | `self.assertNotIn(state.player_position, path)` |
| 244 | `IntegratedCombatTests.test_enemy_paths_avoid_current_occupancy_and_are_deterministic` | `self.assertEqual(len(set(positions.values())), len(positions))` |
| 246 | `IntegratedCombatTests.test_enemy_paths_avoid_current_occupancy_and_are_deterministic` | `self.assertFalse(action['attacked_player'])` |
| 256 | `IntegratedCombatTests.test_enemy_destination_conflict_and_vacated_cell` | `self.assertEqual(first_action['final_position'], single_action['final_position'])` |
| 257 | `IntegratedCombatTests.test_enemy_destination_conflict_and_vacated_cell` | `self.assertNotEqual(second_action['final_position'], first_action['final_position'])` |
| 258 | `IntegratedCombatTests.test_enemy_destination_conflict_and_vacated_cell` | `self.assertNotIn(first_action['final_position'], second_action['planned_path'])` |
| 263 | `IntegratedCombatTests.test_enemy_destination_conflict_and_vacated_cell` | `self.assertNotEqual(first_action['start_position'], first_action['final_position'])` |
| 264 | `IntegratedCombatTests.test_enemy_destination_conflict_and_vacated_cell` | `self.assertIn(first_action['start_position'], second_action['moved_path'])` |
| 276 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertEqual(payload['command_type'], 'COMBAT_STEP')` |
| 277 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertTrue(payload['target_available'])` |
| 278 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertTrue(payload['target_attackable'])` |
| 279 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertTrue(payload['enemy_presence'])` |
| 280 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertEqual(payload['player_action']['target_enemy_id'], 'chosen')` |
| 281 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertTrue(payload['player_action']['target_destroyed'])` |
| 282 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertEqual(payload['player_torpedo_ammo_before'], 6)` |
| 283 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertEqual(payload['player_torpedo_ammo_after'], 5)` |
| 284 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertIsNone(result.state.combat_state.player_attack_target_id)` |
| 285 | `IntegratedCombatTests.test_explicit_target_switch_is_reflected_in_before_payload` | `self.assertEqual(state.combat_state.player_attack_target_id, 'old')` |
| 290 | `IntegratedCombatTests.test_hidden_counter_is_forced_to_defend_and_unknown_id_is_rejected` | `self.assert_rejected(state, SrsCommand(command_type='COMBAT_STEP', enemy_reactions={'unknown': 'COUNTERATTACK'}))` |
| 293 | `IntegratedCombatTests.test_hidden_counter_is_forced_to_defend_and_unknown_id_is_rejected` | `self.assertEqual(action['reaction']['selected_reaction'], 'DEFEND')` |
| 294 | `IntegratedCombatTests.test_hidden_counter_is_forced_to_defend_and_unknown_id_is_rejected` | `self.assertIn('target', result.state.combat_state.enemies)` |

### `srs/test_integrated_combat_payload.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 25 | `IntegratedPayloadTests.assert_rejection` | `self.assertEqual(result.state, state)` |
| 26 | `IntegratedPayloadTests.assert_rejection` | `self.assertEqual(len(result.events), 1)` |
| 28 | `IntegratedPayloadTests.assert_rejection` | `self.assertEqual(event.event_type, event_type)` |
| 29 | `IntegratedPayloadTests.assert_rejection` | `self.assertEqual(event.srs_turn, state.srs_turn)` |
| 30 | `IntegratedPayloadTests.assert_rejection` | `self.assertEqual(event.payload['command_type'], command.command_type)` |
| 31 | `IntegratedPayloadTests.assert_rejection` | `self.assertEqual(event.payload['outcome'], outcome)` |
| 33 | `IntegratedPayloadTests.assert_rejection` | `self.assertEqual(event.payload['phase'], state.combat_state.phase.value)` |
| 58 | `IntegratedPayloadTests.test_phase_and_payload_allowlists` | `self.assert_rejection(state, command, outcome, **kwargs)` |
| 60 | `IntegratedPayloadTests.test_phase_and_payload_allowlists` | `self.assert_rejection(combat_state(target, overlap), SrsCommand(command_type='WAIT'), 'REJECTED_DUPLICATE_OCCUPANCY')` |
| 66 | `IntegratedPayloadTests.test_explicit_skip_succeeds_without_resource_changes` | `self.assertEqual([e.event_type for e in result.events], [COMBAT_TRANSITIONED])` |
| 67 | `IntegratedPayloadTests.test_explicit_skip_succeeds_without_resource_changes` | `self.assertEqual(result.events[0].payload['player_action']['selected_action'], 'SKIP')` |
| 68 | `IntegratedPayloadTests.test_explicit_skip_succeeds_without_resource_changes` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)` |
| 69 | `IntegratedPayloadTests.test_explicit_skip_succeeds_without_resource_changes` | `self.assertEqual(result.state.combat_state.player, state.combat_state.player)` |
| 70 | `IntegratedPayloadTests.test_explicit_skip_succeeds_without_resource_changes` | `self.assertEqual(result.state.srs_turn, state.srs_turn)` |
| 90 | `IntegratedPayloadTests.test_attack_resolver_rejections_restore_old_target_and_resources` | `self.assert_rejection(state, command, outcome, target_enemy_id='chosen')` |
| 91 | `IntegratedPayloadTests.test_attack_resolver_rejections_restore_old_target_and_resources` | `self.assertEqual(state.combat_state.player_attack_target_id, 'old')` |
| 103 | `IntegratedPayloadTests.test_move_resolver_rejection_keeps_turn_only_payload` | `self.assert_rejection(state, command, outcome, event_type=MOVE_REJECTED, contracts=replace(self.contracts, movement=movement))` |
| 105 | `IntegratedPayloadTests.test_move_resolver_rejection_keeps_turn_only_payload` | `self.assertEqual(event.payload['cost_mode'], 'TURN_ONLY')` |
| 106 | `IntegratedPayloadTests.test_move_resolver_rejection_keeps_turn_only_payload` | `self.assertEqual(event.payload['fuel_delta'], 0)` |
| 107 | `IntegratedPayloadTests.test_move_resolver_rejection_keeps_turn_only_payload` | `self.assertEqual(event.payload['fuel_before'], state.fuel)` |
| 108 | `IntegratedPayloadTests.test_move_resolver_rejection_keeps_turn_only_payload` | `self.assertEqual(event.payload['fuel_after'], state.fuel)` |
| 109 | `IntegratedPayloadTests.test_move_resolver_rejection_keeps_turn_only_payload` | `self.assertEqual(event.payload['entered_cells'], [])` |
| 110 | `IntegratedPayloadTests.test_move_resolver_rejection_keeps_turn_only_payload` | `self.assertEqual(event.payload['movement_raw_cost'], 0)` |
| 118 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual([e.event_type for e in result.events], [MOVE_ACCEPTED, OBSERVATION_UPDATED, OBSERVATION_UPDATED, OBSERVATION_UPDATED, COMBAT_TRANSITIONED])` |
| 119 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertTrue(all((e.srs_turn == state.srs_turn + 1 for e in result.events)))` |
| 121 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(movement['outcome'], 'BUDGET_EXHAUSTED')` |
| 122 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(movement['movement_raw_cost'], 40)` |
| 123 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(movement['entered_cells'], [[4, 1], [4, 2], [4, 3]])` |
| 124 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(movement['cost_mode'], 'TURN_ONLY')` |
| 125 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(result.state.player_position, Position(4, 3))` |
| 126 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertNotIn(target.position, state.known_state.discovered_cells)` |
| 127 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertIn(target.position, result.state.known_state.discovered_cells)` |
| 128 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(result.state.known_state.known_cells[target.position], result.state.actual_map.cell_at(target.position))` |
| 129 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(result.state.persistent_state.discovered_cells, result.state.known_state.discovered_cells)` |
| 130 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(result.state.known_state.visited_cells, frozenset({Position(4, 1), Position(4, 2), Position(4, 3)}))` |
| 131 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(result.state.combat_state.player_attack_target_id, 'target')` |
| 132 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)` |
| 133 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(result.state.combat_state.player, state.combat_state.player)` |
| 134 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(result.state.fuel, state.fuel)` |
| 135 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertTrue(transition['target_available'])` |
| 136 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertTrue(transition['target_attackable'])` |
| 137 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(transition['phase_to'], 'PLAYER_ATTACK')` |
| 138 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(transition['player_energy_before'], transition['player_energy_after'])` |
| 139 | `IntegratedPayloadTests.test_move_observes_and_selects_new_enemy_with_budget_prefix` | `self.assertEqual(transition['player_torpedo_ammo_before'], transition['player_torpedo_ammo_after'])` |
| 148 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.ENEMY_ACTION)` |
| 149 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertIsNone(result.state.combat_state.player_attack_target_id)` |
| 150 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertTrue(payload['enemy_presence'])` |
| 151 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertFalse(payload['target_available'])` |
| 152 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertFalse(payload['target_attackable'])` |
| 153 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertEqual(payload['phase_to'], 'ENEMY_ACTION')` |
| 154 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertEqual(payload['player_energy_before'], 0)` |
| 155 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertEqual(payload['player_energy_after'], 0)` |
| 156 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertEqual(payload['player_torpedo_ammo_before'], 0)` |
| 157 | `IntegratedPayloadTests.test_resource_exhaustion_clears_target_in_transition_before_values` | `self.assertEqual(payload['player_torpedo_ammo_after'], 0)` |

### `srs/test_integrated_combat_reactions.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 31 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertEqual(result.events[0].event_type, COMBAT_TRANSITIONED)` |
| 33 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertEqual([first_action['enemy_id'], second_action['enemy_id']], ['first', 'follower'])` |
| 34 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertTrue(first_action['reaction']['enemy_destroyed'])` |
| 35 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertTrue(first_action['reaction']['salvage_drop']['spawned'])` |
| 36 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertEqual(result.state.actual_map.cell_at(first.position).object_id, 'enemy-drop-salvage-first')` |
| 38 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertNotIn('first', result.state.combat_state.enemies)` |
| 39 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertIsNone(result.state.combat_state.player_attack_target_id)` |
| 40 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertIn([4, 2], second_action['moved_path'])` |
| 41 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertEqual(second_action['final_position'], [4, 2])` |
| 42 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertFalse(second_action['attacked_player'])` |
| 43 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertIsNone(second_action['reaction'])` |
| 46 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertNotIn([4, 2], blocked_follower['planned_path'])` |
| 47 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertEqual(result.state.srs_turn, state.srs_turn)` |
| 48 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertEqual(result.state.combat_state.combat_turn, 1)` |
| 49 | `IntegratedCombatReactionTests.test_counter_kill_releases_cell_for_follower_and_clears_target` | `self.assertEqual(result.state.player_state, result.state.combat_state.player)` |
| 57 | `IntegratedCombatReactionTests.test_enemy_without_path_stays_and_does_not_attack` | `self.assertIsNone(action['target_attackable_position'])` |
| 58 | `IntegratedCombatReactionTests.test_enemy_without_path_stays_and_does_not_attack` | `self.assertEqual(action['planned_path'], [])` |
| 59 | `IntegratedCombatReactionTests.test_enemy_without_path_stays_and_does_not_attack` | `self.assertEqual(action['moved_path'], [])` |
| 60 | `IntegratedCombatReactionTests.test_enemy_without_path_stays_and_does_not_attack` | `self.assertEqual(action['final_position'], [0, 8])` |
| 61 | `IntegratedCombatReactionTests.test_enemy_without_path_stays_and_does_not_attack` | `self.assertEqual(action['movement_cost'], 0)` |
| 62 | `IntegratedCombatReactionTests.test_enemy_without_path_stays_and_does_not_attack` | `self.assertFalse(action['attacked_player'])` |
| 69 | `IntegratedCombatReactionTests.test_ships_do_not_block_line_of_sight` | `self.assertTrue(has_clear_line_of_sight(state, attacker=behind.position, target=state.player_position))` |
| 72 | `IntegratedCombatReactionTests.test_ships_do_not_block_line_of_sight` | `self.assertTrue(actions[1]['can_attack_before_move'])` |
| 73 | `IntegratedCombatReactionTests.test_ships_do_not_block_line_of_sight` | `self.assertTrue(actions[1]['attacked_player'])` |
| 74 | `IntegratedCombatReactionTests.test_ships_do_not_block_line_of_sight` | `self.assertEqual(actions[1]['reaction']['resolved_reaction'], 'DEFEND')` |
| 91 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(len(result.events), 1)` |
| 93 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual((event.event_type, event.srs_turn), (COMBAT_TRANSITIONED, 7))` |
| 95 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual([first['enemy_id'], second['enemy_id']], ['visible', 'hidden'])` |
| 96 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(first['reaction']['selected_reaction'], 'COUNTERATTACK')` |
| 97 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(first['reaction']['resolved_reaction'], expected)` |
| 98 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(first['reaction']['fallback_to_defend'], energy == 0)` |
| 99 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(second['reaction']['selected_reaction'], 'DEFEND')` |
| 100 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(second['reaction']['resolved_reaction'], 'DEFEND')` |
| 101 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(second['reaction']['damage_to_player'], 3)` |
| 102 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(result.state.combat_state.player.durability, player.durability - damage)` |
| 103 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(result.state.combat_state.player.energy, after_energy)` |
| 104 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(result.state.combat_state.enemies['visible'].durability, visible_durability)` |
| 105 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(result.state.combat_state.enemies['hidden'].durability, hidden.durability)` |
| 106 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(result.state.combat_state.combat_turn, 1)` |
| 107 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_MOVEMENT)` |
| 108 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(result.state.srs_turn, 7)` |
| 109 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(result.state.player_state, result.state.combat_state.player)` |
| 110 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(event.payload['player_energy_before'], energy)` |
| 111 | `IntegratedCombatReactionTests.test_visible_counter_and_hidden_defend_with_energy_and_fallback` | `self.assertEqual(event.payload['player_energy_after'], after_energy)` |
| 118 | `IntegratedCombatReactionTests.test_hidden_enemy_in_range_is_not_selected_after_move` | `self.assertNotIn(hidden.position, result.state.known_state.discovered_cells)` |
| 119 | `IntegratedCombatReactionTests.test_hidden_enemy_in_range_is_not_selected_after_move` | `self.assertIn(visible.position, result.state.known_state.discovered_cells)` |
| 120 | `IntegratedCombatReactionTests.test_hidden_enemy_in_range_is_not_selected_after_move` | `self.assertEqual(result.state.combat_state.player_attack_target_id, 'visible')` |
| 121 | `IntegratedCombatReactionTests.test_hidden_enemy_in_range_is_not_selected_after_move` | `self.assertEqual(result.state.combat_state.phase, SrsCombatPhase.PLAYER_ATTACK)` |
| 122 | `IntegratedCombatReactionTests.test_hidden_enemy_in_range_is_not_selected_after_move` | `self.assertEqual(result.state.combat_state.enemies, state.combat_state.enemies)` |

### `srs/test_log.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 28 | `SrsLogTests.test_make_turn_event_freezes_payload` | `self.assertRaises(TypeError)` |
| 37 | `SrsLogTests.test_build_srs_log_preserves_event_order` | `self.assertEqual(log.events, (first, second))` |
| 58 | `SrsLogTests.test_move_accepted_payload_has_required_fields` | `self.assertEqual(set(event.payload), {'command_type', 'movement_rule', 'cost_mode', 'start_position', 'end_position', 'entered_cells', 'blocked_position', 'movement_raw_cost', 'fuel_delta', 'observation_updates', 'outcome'})` |
| 94 | `SrsLogTests.test_move_rejected_payload_has_required_fields` | `self.assertEqual(event.payload['movement_raw_cost'], 0)` |
| 95 | `SrsLogTests.test_move_rejected_payload_has_required_fields` | `self.assertEqual(event.payload['observation_updates'], [])` |
| 108 | `SrsLogTests.test_observation_updated_payload_has_required_fields` | `self.assertEqual(set(event.payload), {'center', 'newly_discovered_count', 'total_discovered_count'})` |
| 131 | `SrsLogTests.test_interact_accepted_payload_has_required_fields` | `self.assertEqual(set(event.payload), {'command_type', 'object_id', 'object_type', 'interaction_range', 'effect', 'position', 'fuel_before', 'fuel_after', 'fuel_delta', 'outcome'})` |
| 165 | `SrsLogTests.test_interact_rejected_payload_has_required_fields` | `self.assertEqual(event.payload['outcome'], 'REJECTED_NO_EFFECT')` |
| 174 | `SrsLogTests.test_object_consumed_payload_can_be_logged` | `self.assertTrue(event.payload['consumed'])` |
| 183 | `SrsLogTests.test_station_activated_payload_can_be_logged` | `self.assertTrue(event.payload['activated'])` |
| 200 | `SrsLogTests.test_warp_exit_accepted_payload_has_required_fields` | `self.assertEqual(set(event.payload), {'command_type', 'exit_direction', 'start_position', 'warp_position', 'sector_id', 'generated_map_id', 'outcome'})` |
| 228 | `SrsLogTests.test_warp_exit_rejected_payload_has_required_fields` | `self.assertEqual(event.payload['outcome'], 'REJECTED_NO_WARP_FLAG')` |

### `srs/test_model.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 39 | `SrsModelTests.test_direction_enum_round_trip` | `self.assertIs(Direction(Direction.N.value), Direction.N)` |
| 42 | `SrsModelTests.test_sector_type_enum_round_trip` | `self.assertIs(SectorType(SectorType.RIFT.value), SectorType.RIFT)` |
| 45 | `SrsModelTests.test_position_equality` | `self.assertEqual(Position(2, 3), Position(2, 3))` |
| 56 | `SrsModelTests.test_actual_map_contains` | `self.assertTrue(actual_map.contains(Position(1, 1)))` |
| 57 | `SrsModelTests.test_actual_map_contains` | `self.assertFalse(actual_map.contains(Position(2, 1)))` |
| 62 | `SrsModelTests.test_actual_map_cell_at` | `self.assertIs(actual_map.cell_at(Position(0, 0)), cell)` |
| 66 | `SrsModelTests.test_actual_map_cell_at_rejects_out_of_bounds` | `self.assertRaisesRegex(IndexError, 'position out of bounds')` |
| 79 | `SrsModelTests.test_sector_descriptor_rift_requires_blocked_edges` | `self.assertRaisesRegex(SrsModelError, 'requires at least one rift_blocked_edge')` |
| 104 | `SrsModelTests.test_sector_descriptor_spawn_on_rift_is_rejected` | `self.assertRaisesRegex(SrsModelError, 'spawn_position must not be on a RIFT_BARRIER')` |
| 145 | `SrsModelTests.test_game_state_freezes_objects_mapping` | `self.assertRaises(TypeError)` |
| 153 | `SrsModelTests.test_game_state_rejects_object_key_mismatch` | `self.assertRaisesRegex(SrsModelError, 'objects mapping keys must match')` |
| 191 | `SrsModelTests.test_game_state_rejects_map_object_mismatch` | `self.assertRaisesRegex(SrsModelError, 'actual_map object_id values must match')` |
| 225 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.durability, 100)` |
| 226 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.durability_capacity, 100)` |
| 227 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.defense, 0)` |
| 228 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.evasion, 0)` |
| 229 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.movement_power, 4)` |
| 230 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.photon_torpedo_ammo, 6)` |
| 231 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.photon_torpedo_ammo_capacity, 6)` |
| 232 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.photon_torpedo_power, 0)` |
| 233 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.energy, 6)` |
| 234 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.energy_capacity, 6)` |
| 235 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.phaser_power, 0)` |
| 236 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.energy_recovery, 1)` |
| 237 | `SrsModelTests.test_player_combat_state_uses_issue_1196_fixed_values` | `self.assertEqual(player.salvage, 0)` |
| 242 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | `self.assertEqual(weapons[SrsWeaponType.PHOTON_TORPEDO].damage, 3)` |
| 243 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | `self.assertEqual(weapons[SrsWeaponType.PHOTON_TORPEDO].ammo_cost, 1)` |
| 244 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | `self.assertEqual(weapons[SrsWeaponType.PHOTON_TORPEDO].range, 3)` |
| 245 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | `self.assertEqual(weapons[SrsWeaponType.PHASER].damage, 1)` |
| 246 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | `self.assertEqual(weapons[SrsWeaponType.PHASER].energy_cost, 1)` |
| 247 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | `self.assertEqual(weapons[SrsWeaponType.PHASER].range, 2)` |
| 248 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | `self.assertIsNone(weapons[SrsWeaponType.ENEMY_WEAPON].damage)` |
| 249 | `SrsModelTests.test_weapon_profiles_use_issue_1196_fixed_values` | `self.assertEqual(weapons[SrsWeaponType.ENEMY_WEAPON].range, 2)` |
| 266 | `SrsModelTests.test_create_enemy_combat_state_uses_tier_fixed_values` | `self.assertEqual((enemy.durability, enemy.attack_damage, enemy.movement_power), expected)` |
| 277 | `SrsModelTests.test_combat_state_enemy_presence_reflects_enemy_list` | `self.assertFalse(empty.enemy_presence)` |
| 278 | `SrsModelTests.test_combat_state_enemy_presence_reflects_enemy_list` | `self.assertTrue(occupied.enemy_presence)` |
| 279 | `SrsModelTests.test_combat_state_enemy_presence_reflects_enemy_list` | `self.assertTrue(occupied.target_available)` |
| 288 | `SrsModelTests.test_game_state_rejects_out_of_bounds_combat_enemy` | `self.assertRaisesRegex(SrsModelError, 'combat enemy position must be within actual_map bounds')` |
| 332 | `SrsModelTests.test_object_state_freezes_metadata` | `self.assertEqual(resource_cache.metadata['fuel_restore'], 5)` |
| 333 | `SrsModelTests.test_object_state_freezes_metadata` | `self.assertRaises(TypeError)` |
| 342 | `SrsModelTests.test_known_state_freezes_known_cells` | `self.assertRaises(TypeError)` |
| 348 | `SrsModelTests.test_known_state_freezes_visited_cells` | `self.assertRaises(AttributeError)` |
| 352 | `SrsModelTests.test_known_state_rejects_known_cell_outside_discovered_cells` | `self.assertRaisesRegex(SrsModelError, 'known_cells keys must be a subset')` |
| 359 | `SrsModelTests.test_srs_command_rejects_empty_move_route` | `self.assertRaisesRegex(SrsModelError, 'MOVE_ROUTE requires a non-empty route')` |
| 363 | `SrsModelTests.test_srs_command_rejects_move_to_without_target` | `self.assertRaisesRegex(SrsModelError, 'MOVE_TO requires a target')` |
| 367 | `SrsModelTests.test_srs_command_rejects_interact_without_target_object_id` | `self.assertRaisesRegex(SrsModelError, 'INTERACT requires a target_object_id')` |
| 371 | `SrsModelTests.test_srs_command_rejects_warp_exit_without_exit_direction` | `self.assertRaisesRegex(SrsModelError, 'WARP_EXIT requires an exit_direction')` |
| 376 | `SrsModelTests.test_srs_command_normalizes_route_to_tuple` | `self.assertEqual(command.route, (Direction.N, Direction.E))` |
| 380 | `SrsModelTests.test_srs_command_normalizes_exit_direction` | `self.assertEqual(command.exit_direction, Direction.N)` |
| 390 | `SrsModelTests.test_srs_command_normalizes_combat_action_fields` | `self.assertEqual(command.player_attack_action, SrsPlayerAttackAction.ATTACK)` |
| 391 | `SrsModelTests.test_srs_command_normalizes_combat_action_fields` | `self.assertEqual(command.player_attack_weapon, SrsWeaponType.PHOTON_TORPEDO)` |
| 392 | `SrsModelTests.test_srs_command_normalizes_combat_action_fields` | `self.assertEqual(command.enemy_reactions['enemy-1'], SrsEnemyReaction.COUNTERATTACK)` |
| 402 | `SrsModelTests.test_srs_command_normalizes_reward_choice_fields` | `self.assertEqual(command.salvage_choice, SrsSalvageChoice.RECOVER_ENERGY)` |
| 403 | `SrsModelTests.test_srs_command_normalizes_reward_choice_fields` | `self.assertEqual(command.base_upgrade_choice, SrsBaseUpgrade.ENERGY_CAPACITY)` |
| 406 | `SrsModelTests.test_srs_command_rejects_attack_without_weapon` | `self.assertRaisesRegex(SrsModelError, 'ATTACK requires a player_attack_weapon')` |
| 410 | `SrsModelTests.test_srs_command_rejects_combat_fields_for_non_combat_command` | `self.assertRaisesRegex(SrsModelError, 'combat action fields require COMBAT_STEP')` |
| 414 | `SrsModelTests.test_srs_command_rejects_salvage_choice_for_non_reward_command` | `self.assertRaisesRegex(SrsModelError, 'salvage_choice requires INTERACT or COMBAT_STEP')` |
| 418 | `SrsModelTests.test_srs_command_rejects_base_upgrade_choice_for_non_interact` | `self.assertRaisesRegex(SrsModelError, 'base_upgrade_choice requires INTERACT')` |
| 424 | `SrsModelTests.test_player_combat_state_allows_zero_durability` | `self.assertEqual(player.durability, 0)` |
| 427 | `SrsModelTests.test_srs_command_rejects_invalid_exit_direction` | `self.assertRaisesRegex(SrsModelError, 'exit_direction must be a Direction value')` |
| 462 | `SrsModelTests.test_srs_command_result_freezes_events` | `self.assertEqual(result.events, ())` |

### `srs/test_observation.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 95 | `SrsObservationTests.test_observation_size_for_floor_is_5` | `self.assertEqual(observation_size_for_terrain(SrsTerrainType.FLOOR, self.contracts), 5)` |
| 101 | `SrsObservationTests.test_observation_size_for_nebula_is_3` | `self.assertEqual(observation_size_for_terrain(SrsTerrainType.NEBULA, self.contracts), 3)` |
| 111 | `SrsObservationTests.test_observation_area_clips_at_map_edge` | `self.assertEqual(len(area), 9)` |
| 112 | `SrsObservationTests.test_observation_area_clips_at_map_edge` | `self.assertIn(Position(0, 0), area)` |
| 113 | `SrsObservationTests.test_observation_area_clips_at_map_edge` | `self.assertIn(Position(2, 2), area)` |
| 114 | `SrsObservationTests.test_observation_area_clips_at_map_edge` | `self.assertNotIn(Position(3, 3), area)` |
| 119 | `SrsObservationTests.test_observation_area_rejects_out_of_bounds_center` | `self.assertRaisesRegex(ValueError, 'out of bounds')` |
| 127 | `SrsObservationTests.test_full_observation_reveals_all_cells` | `self.assertEqual(len(revealed.known_state.discovered_cells), 81)` |
| 128 | `SrsObservationTests.test_full_observation_reveals_all_cells` | `self.assertEqual(len(revealed.known_state.known_cells), 81)` |
| 129 | `SrsObservationTests.test_full_observation_reveals_all_cells` | `self.assertEqual(revealed.persistent_state.discovered_cells, revealed.known_state.discovered_cells)` |
| 130 | `SrsObservationTests.test_full_observation_reveals_all_cells` | `self.assertEqual(revealed.known_state.visited_cells, frozenset())` |
| 141 | `SrsObservationTests.test_local_movement_floor_reveals_5x5` | `self.assertEqual(len(revealed.known_state.discovered_cells), 25)` |
| 142 | `SrsObservationTests.test_local_movement_floor_reveals_5x5` | `self.assertEqual(len(revealed.known_state.known_cells), 25)` |
| 143 | `SrsObservationTests.test_local_movement_floor_reveals_5x5` | `self.assertEqual(revealed.persistent_state.discovered_cells, revealed.known_state.discovered_cells)` |
| 154 | `SrsObservationTests.test_local_movement_nebula_reveals_3x3` | `self.assertEqual(len(revealed.known_state.discovered_cells), 9)` |
| 155 | `SrsObservationTests.test_local_movement_nebula_reveals_3x3` | `self.assertEqual(len(revealed.known_state.known_cells), 9)` |
| 171 | `SrsObservationTests.test_known_map_is_cumulative` | `self.assertEqual(len(first.known_state.discovered_cells), 25)` |
| 172 | `SrsObservationTests.test_known_map_is_cumulative` | `self.assertEqual(len(second.known_state.discovered_cells), 35)` |
| 173 | `SrsObservationTests.test_known_map_is_cumulative` | `self.assertTrue(first.known_state.discovered_cells.issubset(second.known_state.discovered_cells))` |
| 184 | `SrsObservationTests.test_reveal_observation_marks_center_visited` | `self.assertEqual(revealed.known_state.visited_cells, frozenset({Position(4, 4)}))` |
| 189 | `SrsObservationTests.test_rejected_command_does_not_reveal_when_observation_not_called` | `self.assertEqual(state.known_state.discovered_cells, frozenset())` |
| 190 | `SrsObservationTests.test_rejected_command_does_not_reveal_when_observation_not_called` | `self.assertEqual(state.known_state.known_cells, {})` |
| 199 | `SrsObservationTests.test_first_blocked_cell_collision_does_not_reveal_when_observation_not_called` | `self.assertEqual(state.known_state.discovered_cells, frozenset())` |
| 200 | `SrsObservationTests.test_first_blocked_cell_collision_does_not_reveal_when_observation_not_called` | `self.assertEqual(state.known_state.known_cells, {})` |
| 205 | `SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell` | `self.assertIsNone(known_cell_at(state, Position(4, 4)))` |
| 214 | `SrsObservationTests.test_known_cell_at_returns_known_cell_for_seen_cell` | `self.assertEqual(known_cell_at(state, Position(4, 4)), state.actual_map.cell_at(Position(4, 4)))` |
| 228 | `SrsObservationTests.test_snapshot_srs_state_uses_known_discovered_cells` | `self.assertEqual(snapshot.discovered_cells, state.known_state.discovered_cells)` |
| 246 | `SrsObservationTests.test_restore_srs_state_restores_discovered_cells_and_known_cells` | `self.assertEqual(restored.known_state.discovered_cells, original.known_state.discovered_cells)` |
| 247 | `SrsObservationTests.test_restore_srs_state_restores_discovered_cells_and_known_cells` | `self.assertEqual(dict(restored.known_state.known_cells), dict(original.known_state.known_cells))` |
| 248 | `SrsObservationTests.test_restore_srs_state_restores_discovered_cells_and_known_cells` | `self.assertEqual(restored.persistent_state, persistent)` |
| 257 | `SrsObservationTests.test_mixed_profile_restore_and_unseen_barrier` | `self.assertIsNone(known_cell_at(state, Position(4, 8)))` |
| 263 | `SrsObservationTests.test_mixed_profile_restore_and_unseen_barrier` | `self.assertEqual(restored.persistent_state, persistent)` |
| 264 | `SrsObservationTests.test_mixed_profile_restore_and_unseen_barrier` | `self.assertEqual(restored.known_state.discovered_cells, state.known_state.discovered_cells)` |
| 265 | `SrsObservationTests.test_mixed_profile_restore_and_unseen_barrier` | `self.assertEqual(dict(restored.known_state.known_cells), dict(state.known_state.known_cells))` |
| 269 | `SrsObservationTests.test_mixed_profile_restore_and_unseen_barrier` | `self.assertRaises(SrsModelError)` |
| 277 | `SrsObservationTests.test_mixed_profile_restore_and_unseen_barrier` | `self.assertRaises(SrsModelError)` |
| 294 | `SrsObservationTests.test_restore_rejects_legacy_schema_and_mismatched_generation_metadata` | `self.assertRaises(SrsModelError)` |
| 324 | `SrsObservationTests.test_restore_rejects_actual_map_and_warp_metadata_mismatches` | `self.assertRaises(SrsModelError)` |
| 353 | `SrsObservationTests.test_restore_requires_allowed_flags_board_passability_and_warp_clusters` | `self.assertRaisesRegex(SrsModelError, error)` |
| 373 | `SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells` | `self.assertEqual(restored.known_state.visited_cells, frozenset())` |
| 374 | `SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells` | `self.assertEqual(restored.srs_turn, 0)` |
| 375 | `SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells` | `self.assertEqual(restored.fuel, 0)` |
| 376 | `SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells` | `self.assertEqual(restored.max_fuel, 0)` |
| 396 | `SrsObservationTests.test_restore_srs_state_applies_persistent_consumed_and_activated_flags` | `self.assertTrue(restored_resource.objects[resource_cache_id].consumed)` |
| 415 | `SrsObservationTests.test_restore_srs_state_applies_persistent_consumed_and_activated_flags` | `self.assertTrue(restored_base.objects[station_id].activated)` |
| 439 | `SrsObservationTests.test_snapshot_after_warp_exit_keeps_existing_persistent_fields` | `self.assertEqual(snapshot.generated_map_id, state.persistent_state.generated_map_id)` |
| 440 | `SrsObservationTests.test_snapshot_after_warp_exit_keeps_existing_persistent_fields` | `self.assertEqual(snapshot.rift_blocked_edges, state.persistent_state.rift_blocked_edges)` |
| 441 | `SrsObservationTests.test_snapshot_after_warp_exit_keeps_existing_persistent_fields` | `self.assertEqual(dict(snapshot.warp_flags), dict(state.persistent_state.warp_flags))` |
| 442 | `SrsObservationTests.test_snapshot_after_warp_exit_keeps_existing_persistent_fields` | `self.assertEqual(snapshot.celestial_body_positions, state.persistent_state.celestial_body_positions)` |
| 443 | `SrsObservationTests.test_snapshot_after_warp_exit_keeps_existing_persistent_fields` | `self.assertEqual(snapshot.consumed_object_ids, state.persistent_state.consumed_object_ids)` |
| 444 | `SrsObservationTests.test_snapshot_after_warp_exit_keeps_existing_persistent_fields` | `self.assertEqual(snapshot.activated_object_ids, state.persistent_state.activated_object_ids)` |
| 445 | `SrsObservationTests.test_snapshot_after_warp_exit_keeps_existing_persistent_fields` | `self.assertEqual(snapshot.discovered_cells, result.state.known_state.discovered_cells)` |
| 467 | `SrsObservationTests.test_revisit_restores_consumed_resource_cache` | `self.assertTrue(restored.objects[resource_cache_id].consumed)` |
| 489 | `SrsObservationTests.test_revisit_restores_consumed_salvage` | `self.assertTrue(restored.objects[salvage_id].consumed)` |
| 517 | `SrsObservationTests.test_revisit_restores_activated_station_but_keeps_reusable_behavior` | `self.assertTrue(restored.objects[station_id].activated)` |
| 518 | `SrsObservationTests.test_revisit_restores_activated_station_but_keeps_reusable_behavior` | `self.assertEqual(result.events[0].event_type, INTERACT_ACCEPTED)` |
| 519 | `SrsObservationTests.test_revisit_restores_activated_station_but_keeps_reusable_behavior` | `self.assertEqual(result.state.fuel, 9)` |
| 538 | `SrsObservationTests.test_revisit_resets_turn_and_fuel` | `self.assertEqual(restored.srs_turn, 0)` |
| 539 | `SrsObservationTests.test_revisit_resets_turn_and_fuel` | `self.assertEqual(restored.fuel, 0)` |
| 540 | `SrsObservationTests.test_revisit_resets_turn_and_fuel` | `self.assertEqual(restored.max_fuel, 0)` |

### `srs/test_render.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 86 | `SrsRenderTests.test_known_render_unknown_cells_are_question_marks` | `self.assertEqual(rendered.splitlines(), ['?' * 9] * 9)` |
| 93 | `SrsRenderTests.test_known_render_does_not_leak_actual_terrain` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=4)][4], '?')` |
| 94 | `SrsRenderTests.test_known_render_does_not_leak_actual_terrain` | `self.assertNotIn('~', rendered)` |
| 101 | `SrsRenderTests.test_known_render_player_overrides_cell_symbol` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=0)][4], '@')` |
| 116 | `SrsRenderTests.test_known_render_object_symbols` | `self.assertEqual(row[1], '*')` |
| 117 | `SrsRenderTests.test_known_render_object_symbols` | `self.assertEqual(row[2], 'o')` |
| 118 | `SrsRenderTests.test_known_render_object_symbols` | `self.assertEqual(row[3], 'S')` |
| 119 | `SrsRenderTests.test_known_render_object_symbols` | `self.assertEqual(row[4], 'R')` |
| 134 | `SrsRenderTests.test_known_render_consumed_resource_cache_lowercase` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=2)][2], 'r')` |
| 149 | `SrsRenderTests.test_known_render_consumed_salvage_lowercase` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=2)][2], 's')` |
| 157 | `SrsRenderTests.test_known_render_warp_symbols` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=1)][1], '+')` |
| 165 | `SrsRenderTests.test_render_top_row_is_internal_north_row` | `self.assertEqual(lines[0][3], '^')` |
| 166 | `SrsRenderTests.test_render_top_row_is_internal_north_row` | `self.assertEqual(lines[8][3], '?')` |
| 174 | `SrsRenderTests.test_render_bottom_row_is_internal_south_row` | `self.assertEqual(lines[0][4], '?')` |
| 175 | `SrsRenderTests.test_render_bottom_row_is_internal_south_row` | `self.assertEqual(lines[8][4], '@')` |
| 178 | `SrsRenderTests.test_display_position_converts_internal_zero_origin_to_display_one_origin` | `self.assertEqual(to_display_position(Position(0, 0)), (1, 1))` |
| 179 | `SrsRenderTests.test_display_position_converts_internal_zero_origin_to_display_one_origin` | `self.assertEqual(to_display_position(Position(8, 8)), (9, 9))` |
| 182 | `SrsRenderTests.test_from_display_position_converts_display_one_origin_to_internal_zero_origin` | `self.assertEqual(from_display_position(1, 1), Position(0, 0))` |
| 183 | `SrsRenderTests.test_from_display_position_converts_display_one_origin_to_internal_zero_origin` | `self.assertEqual(from_display_position(9, 9), Position(8, 8))` |
| 186 | `SrsRenderTests.test_warp_points_have_expected_display_coordinates` | `self.assertEqual(to_display_position(Position(4, 8)), (5, 9))` |
| 187 | `SrsRenderTests.test_warp_points_have_expected_display_coordinates` | `self.assertEqual(to_display_position(Position(8, 4)), (9, 5))` |
| 188 | `SrsRenderTests.test_warp_points_have_expected_display_coordinates` | `self.assertEqual(to_display_position(Position(4, 0)), (5, 1))` |
| 189 | `SrsRenderTests.test_warp_points_have_expected_display_coordinates` | `self.assertEqual(to_display_position(Position(0, 4)), (1, 5))` |
| 196 | `SrsRenderTests.test_known_render_row_widths_are_stable` | `self.assertEqual([len(row) for row in rendered.splitlines()], [9] * 9)` |
| 204 | `SrsRenderTests.test_spaced_known_render_inserts_single_spaces_between_cells` | `self.assertEqual(lines[0], '? ? ? ? ? ? ? ? ?')` |
| 205 | `SrsRenderTests.test_spaced_known_render_inserts_single_spaces_between_cells` | `self.assertEqual(lines[8], '+ v v v @ v v v +')` |
| 206 | `SrsRenderTests.test_spaced_known_render_inserts_single_spaces_between_cells` | `self.assertEqual([len(row) for row in lines], [17] * 9)` |
| 212 | `SrsRenderTests.test_display_map_shape_uses_axis_labels_and_blank_separator` | `self.assertEqual(len(lines), 11)` |
| 213 | `SrsRenderTests.test_display_map_shape_uses_axis_labels_and_blank_separator` | `self.assertEqual([line.split()[0] for line in lines[:9]], [str(y) for y in range(9, 0, -1)])` |
| 214 | `SrsRenderTests.test_display_map_shape_uses_axis_labels_and_blank_separator` | `self.assertEqual(lines[9], '')` |
| 215 | `SrsRenderTests.test_display_map_shape_uses_axis_labels_and_blank_separator` | `self.assertEqual(lines[10], '    1 2 3 4 5 6 7 8 9')` |
| 222 | `SrsRenderTests.test_display_map_uses_display_coordinate_row_order` | `self.assertEqual(self._display_cell(rendered, display_x=4, display_y=9), '^')` |
| 223 | `SrsRenderTests.test_display_map_uses_display_coordinate_row_order` | `self.assertEqual(self._display_cell(rendered, display_x=5, display_y=1), '@')` |
| 224 | `SrsRenderTests.test_display_map_uses_display_coordinate_row_order` | `self.assertEqual(to_display_position(Position(3, 8)), (4, 9))` |
| 225 | `SrsRenderTests.test_display_map_uses_display_coordinate_row_order` | `self.assertEqual(from_display_position(5, 1), Position(4, 0))` |
| 233 | `SrsRenderTests.test_display_map_player_uses_at_mark_at_display_coordinate` | `self.assertEqual(self._display_cell(rendered, display_x=7, display_y=4), '@')` |
| 241 | `SrsRenderTests.test_display_map_enemy_overlay_uses_e1_for_known_cell` | `self.assertEqual(self._display_cell(rendered, display_x=5, display_y=5), 'e1')` |
| 269 | `SrsRenderTests.test_display_map_multiple_enemies_use_stable_target_ids` | `self.assertEqual(self._display_cell(rendered, display_x=first_display_x, display_y=first_display_y), 'e1')` |
| 270 | `SrsRenderTests.test_display_map_multiple_enemies_use_stable_target_ids` | `self.assertEqual(self._display_cell(rendered, display_x=second_display_x, display_y=second_display_y), 'e2')` |
| 277 | `SrsRenderTests.test_display_map_hides_enemy_on_unknown_cell` | `self.assertEqual(self._display_cell(rendered, display_x=5, display_y=5), '?')` |
| 286 | `SrsRenderTests.test_display_map_overlay_priority_player_over_enemy` | `self.assertEqual(self._display_cell(rendered, display_x=5, display_y=5), '@')` |
| 297 | `SrsRenderTests.test_display_map_overlay_priority_enemy_over_object_warp_and_terrain` | `self.assertEqual(self._display_cell(rendered, display_x=5, display_y=5), 'e1')` |
| 325 | `SrsRenderTests.test_display_map_object_symbols_follow_contract` | `self.assertEqual(self._display_symbols(rendered, 5)[:7], ['$', 's', 'R', 'r', 'S', '*', 'o'])` |
| 345 | `SrsRenderTests.test_display_map_warp_symbols_follow_contract` | `self.assertEqual(self._display_symbols(rendered, 5)[:5], ['^', '>', 'v', '<', '+'])` |
| 357 | `SrsRenderTests.test_display_map_impassable_terrain_uses_hash` | `self.assertEqual(self._display_symbols(rendered, 5)[4:6], ['#', '#'])` |
| 367 | `SrsRenderTests.test_display_map_keeps_unknown_cell_secrecy_for_terrain_object_enemy_and_warp` | `self.assertEqual(self._display_cell(rendered, display_x=5, display_y=5), '?')` |
| 368 | `SrsRenderTests.test_display_map_keeps_unknown_cell_secrecy_for_terrain_object_enemy_and_warp` | `self.assertNotIn('*', rendered)` |
| 369 | `SrsRenderTests.test_display_map_keeps_unknown_cell_secrecy_for_terrain_object_enemy_and_warp` | `self.assertNotIn('^', rendered)` |
| 370 | `SrsRenderTests.test_display_map_keeps_unknown_cell_secrecy_for_terrain_object_enemy_and_warp` | `self.assertNotIn('e1', rendered)` |
| 379 | `SrsRenderTests.test_display_map_uses_fixed_width_tokens_when_combat_targets_exist` | `self.assertEqual(lines[4], ' 5   ?  ?  ?  ? e1  ?  ?  ?  ?')` |
| 380 | `SrsRenderTests.test_display_map_uses_fixed_width_tokens_when_combat_targets_exist` | `self.assertEqual(lines[10], '     1  2  3  4  5  6  7  8  9')` |
| 385 | `SrsRenderTests.test_display_map_snapshot_matches_issue_baseline_shape` | `self.assertEqual(rendered, expected_srs_display_snapshot())` |

### `srs/test_run_manual_eval.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 36 | `SrsRunManualEvalTests.test_manual_eval_render_keeps_player_on_floor_cell` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=1)], ' 2  < . . . @ . . . >')` |
| 37 | `SrsRunManualEvalTests.test_manual_eval_render_keeps_player_on_floor_cell` | `self.assertEqual(rendered.splitlines()[9], '')` |
| 38 | `SrsRunManualEvalTests.test_manual_eval_render_keeps_player_on_floor_cell` | `self.assertEqual(rendered.splitlines()[10], '    1 2 3 4 5 6 7 8 9')` |
| 45 | `SrsRunManualEvalTests.test_manual_eval_render_shows_player_beside_warp_symbol` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=0)], ' 1  ? ? ? ? v@? ? ? ?')` |
| 61 | `SrsRunManualEvalTests.test_manual_eval_render_shows_player_beside_salvage_symbol` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=2)], ' 3  ? ? ? ? s@? ? ? ?')` |
| 68 | `SrsRunManualEvalTests.test_manual_eval_render_uses_left_space_at_right_edge` | `self.assertEqual(rendered.splitlines()[self._row_for_internal_y(height=9, y=4)], ' 5  ? ? ? ? ? ? ? ?@>')` |
| 84 | `SrsRunManualEvalTests.test_player_cell_text_includes_object_and_warp_details` | `self.assertEqual(text, '- position=(5,1), terrain=RIFT_BARRIER, warp=S, object=SALVAGE, consumed=true, activated=false')` |
| 92 | `SrsRunManualEvalTests.test_event_summary_positions_use_display_coordinates` | `self.assertIn('turn 1: MOVE  accepted route=N,N to SRS=(5,3)', lines)` |
| 93 | `SrsRunManualEvalTests.test_event_summary_positions_use_display_coordinates` | `self.assertIn('turn 1: SCAN  5x5 update: +0 known cells, total=81', lines)` |
| 98 | `SrsRunManualEvalTests.test_event_summary_resource_cache_includes_fuel_and_consumed_state` | `self.assertEqual(lines[-2:], ['turn 1: INTERACT accepted: RESOURCE_CACHE resource-cache-1 at SRS=(3,7)', 'turn 1: CACHE acquired: fuel +3 -> 5'])` |
| 109 | `SrsRunManualEvalTests.test_manual_eval_resource_cache_fixture_keeps_target_area_visible` | `self.assertEqual(_player_cell_text(result.final_state), '- position=(3,7), terrain=FLOOR, object=RESOURCE_CACHE, consumed=true, activated=false')` |
| 113 | `SrsRunManualEvalTests.test_manual_eval_resource_cache_fixture_keeps_target_area_visible` | `self.assertEqual(_render_known_map_spaced_for_manual_eval(result.final_state).splitlines()[self._row_for_internal_y(height=9, y=6)], ' 7  ? . r@. ? ? ? ? ?')` |
| 121 | `SrsRunManualEvalTests.test_event_summary_station_includes_refuel_and_activation` | `self.assertEqual(lines[-2:], ['turn 1: INTERACT accepted: STATION station-1 at SRS=(6,4)', 'turn 1: BASE station activated reusable: fuel 2 -> 9, durability 91 -> 100, energy 2 -> 6, ammo 1 -> 6'])` |
| 132 | `SrsRunManualEvalTests.test_event_summary_salvage_reports_reward_and_consumed` | `self.assertEqual(lines[-2:], ['turn 1: INTERACT accepted: SALVAGE salvage-1 at SRS=(8,6)', 'turn 1: SALVAGE acquired: +1 inventory, 0 -> 1, choice=STORE_ONLY'])` |
| 143 | `SrsRunManualEvalTests.test_event_summary_revisit_resource_reject_mentions_consumed_object` | `self.assertIn('turn 0: INTERACT  rejected: already consumed (RESOURCE_CACHE resource-cache-1)', lines)` |
| 151 | `SrsRunManualEvalTests.test_manual_eval_revisit_resource_fixture_shows_consumed_player_cell` | `self.assertEqual(_player_cell_text(result.final_state), '- position=(3,7), terrain=FLOOR, object=RESOURCE_CACHE, consumed=true, activated=false')` |
| 161 | `SrsRunManualEvalTests.test_compact_hud_uses_display_coordinates_without_internal_debug` | `self.assertIn('SRS=(3,7)', rendered)` |
| 162 | `SrsRunManualEvalTests.test_compact_hud_uses_display_coordinates_without_internal_debug` | `self.assertIn('COST=TURN_ONLY', rendered)` |
| 163 | `SrsRunManualEvalTests.test_compact_hud_uses_display_coordinates_without_internal_debug` | `self.assertNotIn('internal=', rendered)` |
| 164 | `SrsRunManualEvalTests.test_compact_hud_uses_display_coordinates_without_internal_debug` | `self.assertNotIn('Position(', rendered)` |
| 174 | `SrsRunManualEvalTests.test_print_case_includes_compact_hud_section_and_keeps_existing_sections` | `self.assertIn('event summary:\n', rendered)` |
| 175 | `SrsRunManualEvalTests.test_print_case_includes_compact_hud_section_and_keeps_existing_sections` | `self.assertIn('player cell:\n', rendered)` |
| 176 | `SrsRunManualEvalTests.test_print_case_includes_compact_hud_section_and_keeps_existing_sections` | `self.assertIn('known map:\n', rendered)` |
| 177 | `SrsRunManualEvalTests.test_print_case_includes_compact_hud_section_and_keeps_existing_sections` | `self.assertIn('compact hud:\n', rendered)` |
| 192 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertLess(event_index, player_index)` |
| 193 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertLess(player_index, map_index)` |
| 194 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertLess(map_index, hud_index)` |
| 195 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertIn('turn 1: INTERACT accepted: RESOURCE_CACHE resource-cache-1 at SRS=(3,7)', rendered)` |
| 196 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertIn('turn 1: CACHE acquired: fuel +3 -> 5', rendered)` |
| 197 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertIn('- position=(3,7), terrain=FLOOR, object=RESOURCE_CACHE, consumed=true, activated=false', rendered)` |
| 201 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertIn('SECTOR  LRS=-      TYPE=RESOURCE  SRS=(3,7)  SENSOR=5x5', rendered)` |
| 202 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertIn('LAST    CACHE acquired: fuel +3 -> 5', rendered)` |
| 203 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertNotIn('internal=', rendered)` |
| 204 | `SrsRunManualEvalTests.test_manual_eval_output_snapshot_sections_and_key_lines` | `self.assertNotIn('Position(', rendered)` |

### `srs/test_sector_exit_contract.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 35 | `SectorExitContractTests.test_all_direction_partitions` | `self.assertRaises(SrsModelError)` |
| 44 | `SectorExitContractTests.test_every_pair_of_groups_rejects_overlap` | `self.assertRaisesRegex(SrsModelError, 'mutually exclusive')` |
| 53 | `SectorExitContractTests.test_missing_direction_rejected` | `self.assertRaisesRegex(SrsModelError, 'cover all directions')` |
| 62 | `SectorExitContractTests.test_raw_string_rejected_at_model_boundary` | `self.assertRaisesRegex(SrsModelError, 'Direction values')` |
| 94 | `SectorExitContractTests.test_spawn_on_rift_edge_including_corner_rejected` | `self.assertRaisesRegex(SrsModelError, 'RIFT_BARRIER')` |
| 107 | `SectorExitContractTests.test_out_of_bounds_spawn_rejected` | `self.assertRaisesRegex(SrsModelError, 'within the map')` |

### `srs/test_validate_phase2_results.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 34 | `Phase2ReferenceValidationTests.assert_invalid` | `self.assertRaisesRegex(validator.ValidationError, pattern)` |
| 39 | `Phase2ReferenceValidationTests.test_valid_reference_is_accepted` | `self.assertEqual(summary['case_count'], 19)` |
| 43 | `Phase2ReferenceValidationTests.test_missing_required_case_is_rejected` | `self.assert_invalid('missing required cases')` |
| 47 | `Phase2ReferenceValidationTests.test_missing_fixture_file_is_rejected` | `self.assert_invalid('fixture file not found')` |
| 51 | `Phase2ReferenceValidationTests.test_final_expect_unknown_field_is_rejected` | `self.assert_invalid('unknown field')` |
| 58 | `Phase2ReferenceValidationTests.test_nebula_discovered_count_mismatch_is_rejected` | `self.assert_invalid('discovered_count expected 10')` |
| 62 | `Phase2ReferenceValidationTests.test_turn_only_vs_shared_fuel_delta_mismatch_is_rejected` | `self.assert_invalid('fuel delta expected 3')` |
| 76 | `Phase2ReferenceValidationTests.test_cli_reports_ok_for_valid_reference` | `self.assertEqual(result.returncode, 0)` |
| 77 | `Phase2ReferenceValidationTests.test_cli_reports_ok_for_valid_reference` | `self.assertIn('Phase 2 SRS reference fixture: OK', result.stdout)` |
| 93 | `Phase2ReferenceValidationTests.test_cli_returns_nonzero_for_invalid_reference` | `self.assertEqual(result.returncode, 1)` |
| 94 | `Phase2ReferenceValidationTests.test_cli_returns_nonzero_for_invalid_reference` | `self.assertIn('error:', result.stderr)` |

### `srs/test_validate_phase2_srs_generation.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 35 | `Phase2SrsGenerationValidationTests.test_7x7_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, '9x9 and 11x11')` |
| 41 | `Phase2SrsGenerationValidationTests.test_legacy_name_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'forbidden term WALL')` |
| 47 | `Phase2SrsGenerationValidationTests.test_required_terrain_min_zero_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'required terrain DEBRIS min must be 1 or more')` |
| 56 | `Phase2SrsGenerationValidationTests.test_inverted_range_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'min <= max')` |
| 62 | `Phase2SrsGenerationValidationTests.test_special_terrain_limit_violation_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'special_terrain_limit contract mismatch')` |
| 71 | `Phase2SrsGenerationValidationTests.test_planet_count_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'PLANET range contract mismatch')` |
| 77 | `Phase2SrsGenerationValidationTests.test_warp_distance_constraint_missing_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')` |
| 83 | `Phase2SrsGenerationValidationTests.test_constraint_chebyshev_distance_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')` |
| 89 | `Phase2SrsGenerationValidationTests.test_station_floor_reservation_radius_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')` |
| 95 | `Phase2SrsGenerationValidationTests.test_resource_constraint_operator_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')` |
| 103 | `Phase2SrsGenerationValidationTests.test_asteroid_constraint_divisor_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')` |
| 109 | `Phase2SrsGenerationValidationTests.test_gravity_constraint_min_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')` |
| 115 | `Phase2SrsGenerationValidationTests.test_missing_required_placement_constraint_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'placement_constraints contract mismatch')` |
| 121 | `Phase2SrsGenerationValidationTests.test_warp_point_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'forbidden term WARP_POINT')` |
| 129 | `Phase2SrsGenerationValidationTests.test_blocked_edge_warp_permission_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'blocked-edge / outer-edge contract mismatch')` |
| 139 | `Phase2SrsGenerationValidationTests.test_boundary_terrain_cannot_be_classified_by_profile` | `self.assertRaisesRegex(validator.ValidationError, 'exclude boundary terrain')` |
| 146 | `Phase2SrsGenerationValidationTests.test_unconditional_barrier_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'boundary_terrain_contract')` |
| 154 | `Phase2SrsGenerationValidationTests.test_rift_distortion_on_other_profile_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'RIFT_DISTORTION must be required only')` |
| 160 | `Phase2SrsGenerationValidationTests.test_board_edge_warp_permission_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'blocked-edge / outer-edge contract mismatch')` |
| 166 | `Phase2SrsGenerationValidationTests.test_arrival_position_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'fixed ingress positions')` |
| 172 | `Phase2SrsGenerationValidationTests.test_retry_count_not_64_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, '64-attempt window')` |
| 180 | `Phase2SrsGenerationValidationTests.test_seed_encoding_serialization_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'seed_encoding contract mismatch')` |
| 188 | `Phase2SrsGenerationValidationTests.test_seed_digest_byte_order_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'seed_encoding contract mismatch')` |
| 196 | `Phase2SrsGenerationValidationTests.test_attempt_seed_payload_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'attempt_seed contract mismatch')` |
| 204 | `Phase2SrsGenerationValidationTests.test_derived_seed_payload_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'derived_seed_encoding contract mismatch')` |
| 214 | `Phase2SrsGenerationValidationTests.test_retry_seed_source_mismatch_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'retry.seed_source contract mismatch')` |
| 220 | `Phase2SrsGenerationValidationTests.test_fallback_enabled_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'fallback maps must be disabled')` |
| 226 | `Phase2SrsGenerationValidationTests.test_movement_rule_reference_missing_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'movement_rule_reference')` |
| 234 | `Phase2SrsGenerationValidationTests.test_generation_report_required_field_missing_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'generation report required_fields')` |
| 251 | `Phase2SrsGenerationValidationTests.test_cli_returns_nonzero_and_error_for_invalid_contract` | `self.assertEqual(result.returncode, 1)` |
| 252 | `Phase2SrsGenerationValidationTests.test_cli_returns_nonzero_and_error_for_invalid_contract` | `self.assertIn('error:', result.stderr)` |

### `srs/test_validate_phase2_srs_movement.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 31 | `Phase2SrsMovementValidationTests.assert_invalid` | `self.assertRaisesRegex(validator.ValidationError, pattern)` |
| 39 | `Phase2SrsMovementValidationTests.test_schema_version_mismatch_is_rejected` | `self.assert_invalid('movement_schema_version must be 1')` |
| 43 | `Phase2SrsMovementValidationTests.test_legacy_wall_is_rejected` | `self.assert_invalid('forbidden term WALL')` |
| 47 | `Phase2SrsMovementValidationTests.test_legacy_local_3x3_is_rejected` | `self.assert_invalid('forbidden term LOCAL_3X3')` |
| 51 | `Phase2SrsMovementValidationTests.test_baseline_cost_mode_mismatch_is_rejected` | `self.assert_invalid('baseline.cost_mode')` |
| 55 | `Phase2SrsMovementValidationTests.test_turn_only_fuel_consumption_is_rejected` | `self.assert_invalid('TURN_ONLY must not consume LRS fuel')` |
| 59 | `Phase2SrsMovementValidationTests.test_raw_budget_mismatch_is_rejected` | `self.assert_invalid('movement_cost_budget_raw must be 40')` |
| 63 | `Phase2SrsMovementValidationTests.test_rejected_command_turn_consumption_is_rejected` | `self.assert_invalid('rejected command must not consume turn')` |
| 67 | `Phase2SrsMovementValidationTests.test_missing_movement_rule_is_rejected` | `self.assert_invalid('three comparison rules')` |
| 71 | `Phase2SrsMovementValidationTests.test_movement_points_diagonal_allowed_is_rejected` | `self.assert_invalid('4-directional')` |
| 75 | `Phase2SrsMovementValidationTests.test_movement_points_carryover_is_rejected` | `self.assert_invalid('must not carry over')` |
| 79 | `Phase2SrsMovementValidationTests.test_move_to_actual_map_access_is_rejected` | `self.assert_invalid('known state only')` |
| 83 | `Phase2SrsMovementValidationTests.test_vector_angle_origin_mismatch_is_rejected` | `self.assert_invalid('angle origin')` |
| 87 | `Phase2SrsMovementValidationTests.test_vector_path_resolution_mismatch_is_rejected` | `self.assert_invalid('SUPERCOVER_LINE')` |
| 91 | `Phase2SrsMovementValidationTests.test_thrust_direction_turning_is_rejected` | `self.assert_invalid('THRUST must forbid turns')` |
| 95 | `Phase2SrsMovementValidationTests.test_stop_before_first_blocked_no_turn_is_rejected` | `self.assert_invalid('first blocked movement must consume turn')` |
| 99 | `Phase2SrsMovementValidationTests.test_collision_cell_cost_consumption_is_rejected` | `self.assert_invalid('collision cell cost')` |
| 103 | `Phase2SrsMovementValidationTests.test_nebula_observation_size_mismatch_is_rejected` | `self.assert_invalid('nebula_size must be 3')` |
| 107 | `Phase2SrsMovementValidationTests.test_resource_total_refuel_mismatch_is_rejected` | `self.assert_invalid('RESOURCE_CACHE sector total')` |
| 111 | `Phase2SrsMovementValidationTests.test_resource_zero_refuel_consumption_is_rejected` | `self.assert_invalid('zero-refuel RESOURCE_CACHE')` |
| 115 | `Phase2SrsMovementValidationTests.test_station_not_reusable_is_rejected` | `self.assert_invalid('STATION must be reusable')` |
| 119 | `Phase2SrsMovementValidationTests.test_salvage_effect_not_deferred_is_rejected` | `self.assert_invalid('SALVAGE must be deferred placeholder')` |
| 123 | `Phase2SrsMovementValidationTests.test_warp_exit_no_turn_is_rejected` | `self.assert_invalid('accepted warp/exit must consume turn')` |
| 127 | `Phase2SrsMovementValidationTests.test_missing_log_event_is_rejected` | `self.assert_invalid('required events mismatch')` |
| 131 | `Phase2SrsMovementValidationTests.test_missing_metric_is_rejected` | `self.assert_invalid('evaluation_metrics mismatch')` |
| 147 | `Phase2SrsMovementValidationTests.test_cli_returns_nonzero_and_error_for_invalid_contract` | `self.assertEqual(result.returncode, 1)` |
| 148 | `Phase2SrsMovementValidationTests.test_cli_returns_nonzero_and_error_for_invalid_contract` | `self.assertIn('error:', result.stderr)` |
| 162 | `Phase2SrsMovementValidationTests.test_cli_reports_ok_for_valid_contract` | `self.assertEqual(result.returncode, 0)` |
| 163 | `Phase2SrsMovementValidationTests.test_cli_reports_ok_for_valid_contract` | `self.assertIn('Phase 2 SRS movement contract: OK', result.stdout)` |

### `test_display.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 23 | `DisplayTests.test_empty_known_map_shape` | `self.assertEqual(len(lines), 18)` |
| 24 | `DisplayTests.test_empty_known_map_shape` | `self.assertEqual(lines[0], '  +---+---+---+---+---+---+---+---+')` |
| 25 | `DisplayTests.test_empty_known_map_shape` | `self.assertEqual(lines[16], '  +---+---+---+---+---+---+---+---+')` |
| 26 | `DisplayTests.test_empty_known_map_shape` | `self.assertEqual([line[0] for line in lines[1:16:2]], list('87654321'))` |
| 27 | `DisplayTests.test_empty_known_map_shape` | `self.assertEqual(lines[17], '    1   2   3   4   5   6   7   8')` |
| 34 | `DisplayTests.test_current_position_uses_at_mark` | `self.assertIn('1 \| @   ?   ?   ?   ?   ?   ?   ? \|', rendered)` |
| 35 | `DisplayTests.test_current_position_uses_at_mark` | `self.assertNotIn('P', rendered)` |
| 54 | `DisplayTests.test_used_resource_uses_lowercase_r_only_when_known` | `self.assertIn('1 \| @   r   ?   ?   ?   ?   ?   ? \|', rendered)` |
| 61 | `DisplayTests.test_vertical_known_rift_edge_is_rendered` | `self.assertIn('6 \| ?   .   R \| .   ?   ?   ?   ? \|', rendered)` |
| 68 | `DisplayTests.test_horizontal_known_rift_edge_is_rendered` | `self.assertIn('  +       +---+                   +', rendered)` |
| 80 | `DisplayTests.test_actual_but_unknown_rift_is_hidden` | `self.assertNotIn('+---+', rendered.splitlines()[8])` |
| 91 | `DisplayTests.test_known_open_route_is_not_rendered_as_blocker` | `self.assertIn('1 \| @   ?   ?   ?   ?   ?   ?   ? \|', rendered)` |
| 92 | `DisplayTests.test_known_open_route_is_not_rendered_as_blocker` | `self.assertEqual(rendered.splitlines()[15], '1 \| @   ?   ?   ?   ?   ?   ?   ? \|')` |
| 99 | `DisplayTests.test_snapshot_matches_border_light_baseline` | `self.assertEqual(rendered, expected_lrs_display_snapshot())` |

### `test_display_snapshot.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 18 | `DisplaySnapshotTests.test_lrs_display_snapshot_matches_1076_baseline` | `self.assertEqual(rendered, expected_lrs_display_snapshot())` |
| 25 | `DisplaySnapshotTests.test_lrs_dense_rift_snapshot_keeps_junctions_and_hides_unknown_rift` | `self.assertEqual(rendered, expected_lrs_dense_rift_snapshot())` |
| 26 | `DisplaySnapshotTests.test_lrs_dense_rift_snapshot_keeps_junctions_and_hides_unknown_rift` | `self.assertEqual([len(line) for line in body_rows], [35] * 8)` |
| 27 | `DisplaySnapshotTests.test_lrs_dense_rift_snapshot_keeps_junctions_and_hides_unknown_rift` | `self.assertEqual(row_six.count('\|'), 2)` |

### `test_engine.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 106 | `CreateGameTests.test_game_settings_rejects_initial_fuel_above_max_fuel` | `self.assertRaisesRegex(ValueError, 'initial-fuel must be less than or equal to max-fuel')` |
| 130 | `CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` | `self.assertEqual(state.player_position, simulate.SPECIAL_S)` |
| 131 | `CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` | `self.assertEqual(state.known_cells, {(1, 1): 'S', (1, 2): '.', (2, 1): '.', (2, 2): '.', simulate.SPECIAL_H: 'H'})` |
| 141 | `CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` | `self.assertEqual(state.visited_cells, {simulate.SPECIAL_S})` |
| 142 | `CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` | `self.assertEqual(state.known_routes, {})` |
| 143 | `CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` | `self.assertEqual(state.turn_count, 0)` |
| 144 | `CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` | `self.assertEqual(state.remaining_fuel, engine.DEFAULT_SETTINGS.initial_fuel)` |
| 145 | `CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` | `self.assertEqual(state.path, [simulate.SPECIAL_S])` |
| 157 | `CreateGameTests.test_create_game_from_actual_map_reveals_start_neighborhood_and_goal` | `self.assertEqual(state.known_cells, {(1, 1): 'S', (1, 2): '.', (2, 1): '.', (2, 2): '.', (8, 8): 'H'})` |
| 167 | `CreateGameTests.test_create_game_from_actual_map_reveals_start_neighborhood_and_goal` | `self.assertEqual(state.requested_seed, 10)` |
| 168 | `CreateGameTests.test_create_game_from_actual_map_reveals_start_neighborhood_and_goal` | `self.assertEqual(state.effective_seed, 12)` |
| 169 | `CreateGameTests.test_create_game_from_actual_map_reveals_start_neighborhood_and_goal` | `self.assertEqual(state.reroll_count, 2)` |
| 174 | `CreateGameTests.test_create_game_preserves_seed_compatibility_for_first_reachable_candidate` | `self.assertEqual(state.actual_map.cells, simulate.generate_map(state.effective_seed, 3, 0.1).cells)` |
| 175 | `CreateGameTests.test_create_game_preserves_seed_compatibility_for_first_reachable_candidate` | `self.assertEqual(state.actual_map.rift_edges, simulate.generate_map(state.effective_seed, 3, 0.1).rift_edges)` |
| 176 | `CreateGameTests.test_create_game_preserves_seed_compatibility_for_first_reachable_candidate` | `self.assertEqual(state.effective_seed, seed + state.reroll_count)` |
| 177 | `CreateGameTests.test_create_game_preserves_seed_compatibility_for_first_reachable_candidate` | `self.assertGreaterEqual(state.reroll_count, 0)` |
| 178 | `CreateGameTests.test_create_game_preserves_seed_compatibility_for_first_reachable_candidate` | `self.assertLess(state.reroll_count, engine.MAX_GENERATION_ATTEMPTS)` |
| 202 | `CreateGameTests.test_create_playable_map_rerolls_until_reachable_candidate` | `self.assertEqual(galactic_map.seed, 12)` |
| 203 | `CreateGameTests.test_create_playable_map_rerolls_until_reachable_candidate` | `self.assertEqual(effective_seed, 12)` |
| 204 | `CreateGameTests.test_create_playable_map_rerolls_until_reachable_candidate` | `self.assertEqual(reroll_count, 2)` |
| 207 | `CreateGameTests.test_seed_overflow_raises_explicit_generation_error` | `self.assertRaises(engine.GenerationError)` |
| 210 | `CreateGameTests.test_seed_overflow_raises_explicit_generation_error` | `self.assertEqual(ctx.exception.reason, 'SEED_OVERFLOW')` |
| 211 | `CreateGameTests.test_seed_overflow_raises_explicit_generation_error` | `self.assertEqual(ctx.exception.requested_seed, engine.MAX_INT64)` |
| 212 | `CreateGameTests.test_seed_overflow_raises_explicit_generation_error` | `self.assertEqual(ctx.exception.attempts, 2)` |
| 213 | `CreateGameTests.test_seed_overflow_raises_explicit_generation_error` | `self.assertEqual(ctx.exception.last_candidate_seed, engine.MAX_INT64)` |
| 221 | `CreateGameTests.test_exhausted_generation_attempts_raise_generation_error` | `self.assertRaises(engine.GenerationError)` |
| 224 | `CreateGameTests.test_exhausted_generation_attempts_raise_generation_error` | `self.assertEqual(ctx.exception.reason, 'NO_REACHABLE_MAP')` |
| 225 | `CreateGameTests.test_exhausted_generation_attempts_raise_generation_error` | `self.assertEqual(ctx.exception.attempts, engine.MAX_GENERATION_ATTEMPTS)` |
| 226 | `CreateGameTests.test_exhausted_generation_attempts_raise_generation_error` | `self.assertEqual(ctx.exception.last_candidate_seed, 100)` |
| 238 | `CreateGameTests.test_create_playable_map_uses_injected_generation_dependencies` | `self.assertEqual(galactic_map, generated)` |
| 239 | `CreateGameTests.test_create_playable_map_uses_injected_generation_dependencies` | `self.assertEqual(effective_seed, 10)` |
| 240 | `CreateGameTests.test_create_playable_map_uses_injected_generation_dependencies` | `self.assertEqual(reroll_count, 0)` |
| 254 | `CreateGameTests.test_validate_actual_map_rejects_mismatched_base_metadata` | `self.assertRaisesRegex(ValueError, "base_position cell must be 'B'")` |
| 271 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | `self.assertEqual(event.outcome, engine.OUTCOME_MOVED)` |
| 272 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | `self.assertEqual(event.fuel_spent, 3)` |
| 273 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | `self.assertEqual(event.discovered_cells, (engine.DiscoveredCell(position=(3, 1), symbol='.'), engine.DiscoveredCell(position=(3, 2), symbol='.')))` |
| 280 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | `self.assertEqual(state.player_position, (2, 1))` |
| 281 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | `self.assertEqual(state.remaining_fuel, 7)` |
| 282 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | `self.assertEqual(state.turn_count, 1)` |
| 283 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | `self.assertEqual(state.known_routes[simulate.normalize_edge((1, 1), (2, 1))], engine.ROUTE_OPEN)` |
| 284 | `ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` | `self.assertEqual(state.known_cells[2, 1], 'A')` |
| 308 | `ApplyCommandTests.test_move_reveals_centered_three_by_three_without_losing_known_cells` | `self.assertEqual(event.outcome, engine.OUTCOME_MOVED)` |
| 309 | `ApplyCommandTests.test_move_reveals_centered_three_by_three_without_losing_known_cells` | `self.assertEqual(event.discovered_cells, (engine.DiscoveredCell(position=(1, 3), symbol='.'), engine.DiscoveredCell(position=(2, 3), symbol='.'), engine.DiscoveredCell(position=(3, 1), symbol='A'), engine.DiscoveredCell(position=(3, 2), symbol='R'), engine.DiscoveredCell(position=(3, 3), symbol='.')))` |
| 319 | `ApplyCommandTests.test_move_reveals_centered_three_by_three_without_losing_known_cells` | `self.assertEqual(state.known_cells[1, 1], 'S')` |
| 320 | `ApplyCommandTests.test_move_reveals_centered_three_by_three_without_losing_known_cells` | `self.assertEqual(state.known_cells[3, 2], 'R')` |
| 321 | `ApplyCommandTests.test_move_reveals_centered_three_by_three_without_losing_known_cells` | `self.assertEqual(state.known_cells[3, 1], 'A')` |
| 330 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(first.outcome, engine.OUTCOME_BLOCKED_UNKNOWN_RIFT)` |
| 331 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertTrue(first.discovered_rift)` |
| 332 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(first.fuel_after, 2)` |
| 333 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertIsNone(first.required_fuel)` |
| 334 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(first.turn, 1)` |
| 335 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(first.discovered_cells, ())` |
| 336 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(second.outcome, engine.OUTCOME_REJECTED_KNOWN_RIFT)` |
| 337 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(second.fuel_after, 2)` |
| 338 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertIsNone(second.required_fuel)` |
| 339 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(second.turn, 1)` |
| 340 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(second.discovered_cells, ())` |
| 341 | `ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` | `self.assertEqual(state.rift_attempt_count, 1)` |
| 355 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(first.supply_result, engine.SUPPLY_RESULT_BASE_REFUELED)` |
| 356 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(first.supply_source, engine.SupplySource(kind='B', position=(2, 1)))` |
| 357 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(first.fuel_before_supply, 2)` |
| 358 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(first.fuel_after_supply, 5)` |
| 359 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(first.supply_amount, 3)` |
| 360 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(second.supply_result, engine.SUPPLY_RESULT_BASE_REFUELED)` |
| 361 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(second.fuel_before_supply, 4)` |
| 362 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(second.fuel_after_supply, 5)` |
| 363 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(state.remaining_fuel, 5)` |
| 364 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(state.base_visit_count, 2)` |
| 365 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(state.base_refuel_count, 2)` |
| 366 | `ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` | `self.assertEqual(state.last_supply_source, engine.SupplySource(kind='B', position=(2, 1)))` |
| 379 | `ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count` | `self.assertEqual(event.result, engine.SUPPLY_RESULT_BASE_ALREADY_FULL)` |
| 380 | `ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count` | `self.assertEqual(event.supply_amount, 0)` |
| 381 | `ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count` | `self.assertEqual(state.remaining_fuel, 4)` |
| 382 | `ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count` | `self.assertEqual(state.base_visit_count, 1)` |
| 383 | `ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count` | `self.assertEqual(state.base_refuel_count, 0)` |
| 384 | `ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count` | `self.assertEqual(state.last_supply_source, engine.SupplySource(kind='R', position=(7, 7)))` |
| 396 | `ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel` | `self.assertEqual(event.supply_result, engine.SUPPLY_RESULT_RESOURCE_REFUELED)` |
| 397 | `ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel` | `self.assertEqual(event.supply_source, engine.SupplySource(kind='R', position=(2, 1)))` |
| 398 | `ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel` | `self.assertEqual(state.remaining_fuel, 5)` |
| 399 | `ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel` | `self.assertEqual(state.used_resource_positions, {(2, 1)})` |
| 400 | `ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel` | `self.assertEqual(state.resource_visit_count, 1)` |
| 401 | `ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel` | `self.assertEqual(state.resource_refuel_count, 1)` |
| 413 | `ApplyCommandTests.test_resource_supply_is_capped_by_max_fuel` | `self.assertEqual(event.supply_result, engine.SUPPLY_RESULT_RESOURCE_REFUELED)` |
| 414 | `ApplyCommandTests.test_resource_supply_is_capped_by_max_fuel` | `self.assertEqual(event.supply_amount, 3)` |
| 415 | `ApplyCommandTests.test_resource_supply_is_capped_by_max_fuel` | `self.assertEqual(event.fuel_before_supply, 13)` |
| 416 | `ApplyCommandTests.test_resource_supply_is_capped_by_max_fuel` | `self.assertEqual(event.fuel_after_supply, 16)` |
| 417 | `ApplyCommandTests.test_resource_supply_is_capped_by_max_fuel` | `self.assertEqual(state.remaining_fuel, 16)` |
| 430 | `ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full` | `self.assertEqual(event.result, engine.SUPPLY_RESULT_RESOURCE_ALREADY_FULL)` |
| 431 | `ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full` | `self.assertEqual(event.supply_amount, 0)` |
| 432 | `ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full` | `self.assertEqual(state.used_resource_positions, set())` |
| 433 | `ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full` | `self.assertEqual(state.resource_visit_count, 1)` |
| 434 | `ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full` | `self.assertEqual(state.resource_refuel_count, 0)` |
| 435 | `ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full` | `self.assertEqual(state.last_supply_source, engine.SupplySource(kind='B', position=(4, 4)))` |
| 449 | `ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling` | `self.assertEqual(first.supply_result, engine.SUPPLY_RESULT_RESOURCE_REFUELED)` |
| 450 | `ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling` | `self.assertEqual(second.supply_result, engine.SUPPLY_RESULT_RESOURCE_ALREADY_USED)` |
| 451 | `ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling` | `self.assertEqual(second.supply_amount, 0)` |
| 452 | `ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling` | `self.assertEqual(state.used_resource_positions, {(2, 1)})` |
| 453 | `ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling` | `self.assertEqual(state.resource_visit_count, 2)` |
| 454 | `ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling` | `self.assertEqual(state.resource_refuel_count, 1)` |
| 467 | `ApplyCommandTests.test_last_supply_source_survives_later_movement` | `self.assertEqual(state.last_supply_source, engine.SupplySource(kind='R', position=(2, 1)))` |
| 480 | `ApplyCommandTests.test_arriving_at_home_with_zero_fuel_is_a_win` | `self.assertEqual(event.status_after, engine.GAME_STATUS_WON)` |
| 481 | `ApplyCommandTests.test_arriving_at_home_with_zero_fuel_is_a_win` | `self.assertEqual(state.player_position, simulate.SPECIAL_H)` |
| 482 | `ApplyCommandTests.test_arriving_at_home_with_zero_fuel_is_a_win` | `self.assertEqual(state.remaining_fuel, 0)` |
| 500 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertEqual(invalid.outcome, engine.OUTCOME_INVALID_COMMAND)` |
| 501 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertEqual(out_of_bounds.outcome, engine.OUTCOME_OUT_OF_BOUNDS)` |
| 502 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertEqual(insufficient.outcome, engine.OUTCOME_REJECTED_INSUFFICIENT_FUEL)` |
| 503 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertIsNone(invalid.required_fuel)` |
| 504 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertIsNone(out_of_bounds.required_fuel)` |
| 505 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertEqual(insufficient.required_fuel, 3)` |
| 506 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertEqual(invalid.discovered_cells, ())` |
| 507 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertEqual(out_of_bounds.discovered_cells, ())` |
| 508 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertEqual(insufficient.discovered_cells, ())` |
| 509 | `ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` | `self.assertEqual(snapshot, (state.player_position, state.remaining_fuel, state.turn_count, state.known_cells, state.known_routes))` |
| 529 | `ApplyCommandTests.test_actual_map_controls_lost_fuel_detection` | `self.assertEqual(state.game_status, engine.GAME_STATUS_LOST_FUEL)` |
| 543 | `RunCommandsTests.test_run_state_commands_preserves_existing_state_metadata` | `self.assertEqual(log.requested_seed, 5)` |
| 544 | `RunCommandsTests.test_run_state_commands_preserves_existing_state_metadata` | `self.assertEqual(log.effective_seed, 7)` |
| 545 | `RunCommandsTests.test_run_state_commands_preserves_existing_state_metadata` | `self.assertEqual(log.reroll_count, 2)` |
| 546 | `RunCommandsTests.test_run_state_commands_preserves_existing_state_metadata` | `self.assertEqual(log.events[0].turn, 1)` |
| 554 | `RunCommandsTests.test_run_commands_is_deterministic_for_same_seed_and_commands` | `self.assertEqual(first.to_dict(), second.to_dict())` |
| 555 | `RunCommandsTests.test_run_commands_is_deterministic_for_same_seed_and_commands` | `self.assertEqual(first.to_json(), second.to_json())` |
| 560 | `RunCommandsTests.test_run_commands_aborts_when_commands_run_out` | `self.assertEqual(log.final_summary.outcome, engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)` |
| 561 | `RunCommandsTests.test_run_commands_aborts_when_commands_run_out` | `self.assertEqual(log.events, ())` |
| 562 | `RunCommandsTests.test_run_commands_aborts_when_commands_run_out` | `self.assertIsNone(log.generation_error)` |
| 568 | `RunCommandsTests.test_run_commands_aborts_on_turn_limit` | `self.assertEqual(log.final_summary.outcome, engine.FINAL_OUTCOME_ABORTED_TURN_LIMIT)` |
| 569 | `RunCommandsTests.test_run_commands_aborts_on_turn_limit` | `self.assertEqual(log.final_summary.turn_count, 1)` |
| 585 | `RunCommandsTests.test_run_commands_reports_generation_error_separately` | `self.assertIsNone(log.final_summary)` |
| 586 | `RunCommandsTests.test_run_commands_reports_generation_error_separately` | `self.assertEqual(log.generation_error.kind, 'GENERATION_ERROR')` |
| 587 | `RunCommandsTests.test_run_commands_reports_generation_error_separately` | `self.assertEqual(log.generation_error.reason, 'NO_REACHABLE_MAP')` |
| 588 | `RunCommandsTests.test_run_commands_reports_generation_error_separately` | `self.assertEqual(log.generation_error.requested_seed, 99)` |
| 589 | `RunCommandsTests.test_run_commands_reports_generation_error_separately` | `self.assertEqual(log.generation_error.attempts, 100)` |
| 590 | `RunCommandsTests.test_run_commands_reports_generation_error_separately` | `self.assertEqual(log.generation_error.last_candidate_seed, 198)` |
| 596 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertEqual(list(payload.keys()), ['schema_version', 'settings', 'requested_seed', 'effective_seed', 'reroll_count', 'initial_state', 'events', 'final_summary', 'generation_error'])` |
| 610 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertEqual(payload['schema_version'], 3)` |
| 611 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('outcome', payload['final_summary'])` |
| 612 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('path', payload['final_summary'])` |
| 613 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('last_supply_source', payload['final_summary'])` |
| 614 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('used_resource_positions', payload['final_summary'])` |
| 616 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('supply_source', payload['events'][0])` |
| 617 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('supply_result', payload['events'][0])` |
| 618 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('fuel_before_supply', payload['events'][0])` |
| 619 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('fuel_after_supply', payload['events'][0])` |
| 620 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('supply_amount', payload['events'][0])` |
| 621 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('required_fuel', payload['events'][0])` |
| 622 | `RunCommandsTests.test_game_log_schema_and_summary_are_stable` | `self.assertIn('discovered_cells', payload['events'][0])` |
| 636 | `RunCommandsTests.test_game_log_serializes_structured_last_supply_source` | `self.assertEqual(payload['events'][0]['supply_source'], {'kind': 'B', 'position': {'x': 2, 'y': 1}})` |
| 643 | `RunCommandsTests.test_game_log_serializes_structured_last_supply_source` | `self.assertEqual(payload['final_summary']['last_supply_source'], {'kind': 'B', 'position': {'x': 2, 'y': 1}})` |
| 685 | `RunCommandsTests.test_supply_helpers_cover_all_supply_results` | `self.assertEqual(engine.apply_base_supply(base_full_state, (2, 1)).result, engine.SUPPLY_RESULT_BASE_ALREADY_FULL)` |
| 686 | `RunCommandsTests.test_supply_helpers_cover_all_supply_results` | `self.assertEqual(engine.apply_resource_supply(resource_full_state, (3, 1)).result, engine.SUPPLY_RESULT_RESOURCE_ALREADY_FULL)` |
| 690 | `RunCommandsTests.test_supply_helpers_cover_all_supply_results` | `self.assertEqual(engine.apply_resource_supply(resource_used_state, (3, 1)).result, engine.SUPPLY_RESULT_RESOURCE_ALREADY_USED)` |
| 709 | `RunCommandsTests.test_game_log_serializes_structured_generation_error` | `self.assertEqual(payload['generation_error'], {'kind': 'GENERATION_ERROR', 'requested_seed': 7, 'attempts': 2, 'last_candidate_seed': 7, 'reason': 'SEED_OVERFLOW', 'message': 'overflow'})` |
| 733 | `RunCommandsTests.test_game_log_serializes_all_discovered_cells_in_deterministic_order` | `self.assertEqual(payload['events'][0]['discovered_cells'], [{'position': {'x': 3, 'y': 1}, 'symbol': '.'}, {'position': {'x': 3, 'y': 2}, 'symbol': '.'}])` |

### `test_evaluate_policies.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 31 | `PolicySelectionTests.test_goal_greedy_prefers_direction_order_on_equal_goal_distance` | `self.assertEqual(evaluate_policies.choose_goal_greedy_action(view), 'N')` |
| 44 | `PolicySelectionTests.test_goal_greedy_skips_out_of_bounds_and_known_rifts` | `self.assertEqual(evaluate_policies.choose_goal_greedy_action(view), 'E')` |
| 59 | `PolicySelectionTests.test_goal_greedy_can_choose_known_high_cost_cell_when_it_is_closest` | `self.assertEqual(evaluate_policies.choose_goal_greedy_action(view), 'E')` |
| 74 | `PolicySelectionTests.test_supply_aware_targets_known_supply_when_fuel_is_low` | `self.assertEqual(evaluate_policies.choose_supply_aware_action(view), 'N')` |
| 88 | `PolicySelectionTests.test_supply_aware_ignores_used_resource_and_falls_back_to_goal_greedy` | `self.assertEqual(evaluate_policies.choose_supply_aware_action(view), 'N')` |
| 110 | `EvaluatePolicyRunTests.test_evaluate_policy_run_reports_generation_error_with_blank_numeric_fields` | `self.assertEqual(run.outcome, 'GENERATION_ERROR')` |
| 111 | `EvaluatePolicyRunTests.test_evaluate_policy_run_reports_generation_error_with_blank_numeric_fields` | `self.assertEqual(run.to_csv_row()['effective_seed'], '')` |
| 112 | `EvaluatePolicyRunTests.test_evaluate_policy_run_reports_generation_error_with_blank_numeric_fields` | `self.assertEqual(run.to_csv_row()['turn_count'], '')` |
| 131 | `EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_no_candidate_action_exists` | `self.assertEqual(run.outcome, engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)` |
| 132 | `EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_no_candidate_action_exists` | `self.assertEqual(run.turn_count, 0)` |
| 160 | `EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_policy_repeats_non_progressing_move` | `self.assertEqual(run.outcome, engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)` |
| 161 | `EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_policy_repeats_non_progressing_move` | `self.assertEqual(run.turn_count, 0)` |
| 186 | `EvaluatePolicyRunTests.test_evaluate_policy_run_continues_after_unknown_rift_changes_state` | `self.assertNotEqual(run.outcome, engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)` |
| 187 | `EvaluatePolicyRunTests.test_evaluate_policy_run_continues_after_unknown_rift_changes_state` | `self.assertGreater(run.turn_count, 0)` |
| 269 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['total_runs'], 4)` |
| 270 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['win_count'], 1)` |
| 271 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['generation_error_count'], 1)` |
| 272 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['turn_count_sample_count'], 3)` |
| 273 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['turn_count_p90'], 30)` |
| 274 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['win_remaining_fuel_median'], 3)` |
| 275 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['base_visit_run_count'], 2)` |
| 276 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['base_refuel_run_count'], 2)` |
| 277 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['multiple_base_refuel_run_count'], 1)` |
| 278 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['resource_visit_run_count'], 2)` |
| 279 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['resource_refuel_run_count'], 1)` |
| 280 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['no_supply_win_count'], 1)` |
| 281 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['rift_attempt_run_count'], 2)` |
| 282 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['rift_attempt_count_distribution'], {'0': 1, '1': 1, '2': 1})` |
| 283 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['reroll_count_distribution'], {'0': 2, '1': 1})` |
| 284 | `SummaryTests.test_summarize_policy_runs_computes_required_metrics` | `self.assertEqual(summary['max_reroll_count'], 1)` |
| 311 | `SummaryTests.test_summary_document_preserves_policy_order` | `self.assertEqual(list(payload['policies'].keys()), list(evaluate_policies.POLICY_ORDER))` |
| 312 | `SummaryTests.test_summary_document_preserves_policy_order` | `self.assertEqual(payload['schema_version'], 3)` |
| 380 | `MainTests.test_main_writes_sorted_csv_and_summary` | `self.assertEqual(exit_code, 0)` |
| 381 | `MainTests.test_main_writes_sorted_csv_and_summary` | `self.assertEqual(rows[0]['policy'], evaluate_policies.POLICY_GOAL_GREEDY)` |
| 382 | `MainTests.test_main_writes_sorted_csv_and_summary` | `self.assertEqual(rows[1]['policy'], evaluate_policies.POLICY_SUPPLY_AWARE)` |
| 383 | `MainTests.test_main_writes_sorted_csv_and_summary` | `self.assertEqual(payload['schema_version'], 3)` |

### `test_event_format.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 15 | `LrsEventFormatTests.test_moved_summary` | `self.assertEqual(event_format.format_lrs_event_summary(event), 'MOVE  accepted to LRS=(2,1)')` |
| 27 | `LrsEventFormatTests.test_unknown_rift_summary` | `self.assertEqual(event_format.format_lrs_event_summary(event), 'RIFT  discovered: LRS edge (1,1)-N is blocked')` |
| 40 | `LrsEventFormatTests.test_known_rift_rejection_summary` | `self.assertEqual(event_format.format_lrs_event_summary(event), 'MOVE  rejected: known RIFT blocks N')` |
| 51 | `LrsEventFormatTests.test_insufficient_fuel_summary` | `self.assertEqual(event_format.format_lrs_event_summary(event), 'MOVE  rejected: insufficient fuel')` |
| 62 | `LrsEventFormatTests.test_invalid_and_out_of_bounds_summaries` | `self.assertEqual(event_format.format_lrs_event_summary(invalid_event), 'MOVE  rejected: invalid command')` |
| 66 | `LrsEventFormatTests.test_invalid_and_out_of_bounds_summaries` | `self.assertEqual(event_format.format_lrs_event_summary(bounds_event), 'MOVE  rejected: out of bounds')` |
| 77 | `LrsEventFormatTests.test_debug_summary_includes_event_type_and_payload` | `self.assertIn('MOVED', rendered)` |
| 78 | `LrsEventFormatTests.test_debug_summary_includes_event_type_and_payload` | `self.assertIn('from=(1,1)', rendered)` |
| 79 | `LrsEventFormatTests.test_debug_summary_includes_event_type_and_payload` | `self.assertIn('to=(2,1)', rendered)` |
| 80 | `LrsEventFormatTests.test_debug_summary_includes_event_type_and_payload` | `self.assertIn('fuel=', rendered)` |
| 104 | `LrsEventFormatTests.test_unknown_event_fallback_does_not_raise` | `self.assertEqual(event_format.format_lrs_event_summary(event), 'EVENT UNKNOWN_EVENT')` |
| 105 | `LrsEventFormatTests.test_unknown_event_fallback_does_not_raise` | `self.assertIn('UNKNOWN_EVENT', event_format.format_lrs_debug_event(event))` |
| 142 | `LrsEventFormatTests.test_lrs_event_wording_snapshot` | `self.assertEqual(rendered, '\n'.join(['MOVE  accepted to LRS=(2,1)', 'RIFT  discovered: LRS edge (1,1)-N is blocked', 'MOVE  rejected: known RIFT blocks N', 'MOVE  rejected: insufficient fuel', 'MOVE  rejected: invalid command', 'MOVE  accepted to LRS=(8,8)']))` |

### `test_fuel_metrics.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 64 | `ParseTests.test_parse_csv_lists_and_seed_range` | `self.assertEqual(fuel_metrics.parse_csv_ints('initial-fuels', '24, 27,30'), [24, 27, 30])` |
| 65 | `ParseTests.test_parse_csv_lists_and_seed_range` | `self.assertEqual(fuel_metrics.parse_csv_floats('rift-density', '0.10,0.15'), [0.1, 0.15])` |
| 66 | `ParseTests.test_parse_csv_lists_and_seed_range` | `self.assertEqual(list(fuel_metrics.seed_range(5, 3)), [5, 6, 7])` |
| 69 | `ParseTests.test_parse_csv_rejects_empty_items` | `self.assertRaisesRegex(ValueError, 'no empty items')` |
| 83 | `ConfigurationTests.test_build_configurations_deduplicates_and_sorts` | `self.assertEqual(len(configurations), 16)` |
| 84 | `ConfigurationTests.test_build_configurations_deduplicates_and_sorts` | `self.assertEqual(configurations[0], fuel_metrics.FuelMetricConfiguration(rift_density=0.1, resource_count=0, initial_fuel=24, base_supply=8, resource_supply=5))` |
| 94 | `ConfigurationTests.test_build_configurations_deduplicates_and_sorts` | `self.assertEqual(configurations[-1], fuel_metrics.FuelMetricConfiguration(rift_density=0.15, resource_count=3, initial_fuel=30, base_supply=12, resource_supply=5))` |
| 114 | `ConfigurationTests.test_build_configurations_for_low_initial_run_has_108_items` | `self.assertEqual(len(configurations), 108)` |
| 125 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(direct_metric.fuel_feasible_any)` |
| 126 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertFalse(direct_metric.rescued_by_base)` |
| 127 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(base_only_metric.rescued_by_base)` |
| 128 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(base_only_metric.base_only_rescue)` |
| 129 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(resource_only_metric.rescued_by_resource)` |
| 130 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(resource_only_metric.resource_only_rescue)` |
| 131 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(both_metric.rescued_by_base)` |
| 132 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(both_metric.rescued_by_resource)` |
| 133 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(both_metric.both_supply_options)` |
| 134 | `DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` | `self.assertTrue(none_metric.still_infeasible)` |
| 156 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.direct_feasible_count, 1)` |
| 157 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.via_base_feasible_count, 2)` |
| 158 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.via_resource_feasible_count, 1)` |
| 159 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.any_feasible_count, 3)` |
| 160 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.still_infeasible_count, 1)` |
| 161 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.rescued_by_base_count, 1)` |
| 162 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.rescued_by_resource_count, 1)` |
| 163 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.base_only_rescue_count, 1)` |
| 164 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.resource_only_rescue_count, 1)` |
| 165 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.both_supply_options_count, 0)` |
| 166 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertAlmostEqual(summary.base_rescue_rate_among_direct_failures, 1 / 3)` |
| 167 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertAlmostEqual(summary.any_rescue_rate_among_direct_failures, 2 / 3)` |
| 168 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertAlmostEqual(summary.base_only_share_among_rescued, 0.5)` |
| 169 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.remaining_fuel_at_goal_stats.sample_count, 3)` |
| 170 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.remaining_fuel_at_goal_stats.excluded_count, 1)` |
| 171 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.remaining_fuel_at_goal_stats.p90_value, 3)` |
| 172 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.required_supply_stats.median_value, 2)` |
| 173 | `SummaryTests.test_summary_counts_ratios_and_distributions` | `self.assertEqual(summary.best_cost_via_resource_stats.p90_value, 12)` |
| 190 | `SummaryTests.test_conditional_ratios_are_none_when_denominators_are_zero` | `self.assertIsNone(summary.base_rescue_rate_among_direct_failures)` |
| 191 | `SummaryTests.test_conditional_ratios_are_none_when_denominators_are_zero` | `self.assertIsNone(summary.resource_rescue_rate_among_direct_failures)` |
| 192 | `SummaryTests.test_conditional_ratios_are_none_when_denominators_are_zero` | `self.assertIsNone(summary.any_rescue_rate_among_direct_failures)` |
| 193 | `SummaryTests.test_conditional_ratios_are_none_when_denominators_are_zero` | `self.assertIsNone(summary.base_only_share_among_rescued)` |
| 211 | `SummaryTests.test_summarize_configurations_computes_delta_vs_resource_zero` | `self.assertEqual([summary.configuration.resource_count for summary in summaries], [0, 1])` |
| 212 | `SummaryTests.test_summarize_configurations_computes_delta_vs_resource_zero` | `self.assertAlmostEqual(summaries[0].any_feasible_ratio_delta_vs_r0, 0.0)` |
| 213 | `SummaryTests.test_summarize_configurations_computes_delta_vs_resource_zero` | `self.assertAlmostEqual(summaries[1].any_feasible_ratio_delta_vs_r0, 0.5)` |
| 214 | `SummaryTests.test_summarize_configurations_computes_delta_vs_resource_zero` | `self.assertAlmostEqual(summaries[1].still_infeasible_ratio_delta_vs_r0, -0.5)` |
| 218 | `SummaryTests.test_summarize_configurations_requires_resource_zero_baseline` | `self.assertRaisesRegex(ValueError, 'include 0')` |
| 305 | `SummaryTests.test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` | `self.assertIsNone(deltas[0].direct_feasible_ratio_delta)` |
| 306 | `SummaryTests.test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` | `self.assertAlmostEqual(deltas[1].direct_feasible_ratio_delta, 0.25)` |
| 307 | `SummaryTests.test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` | `self.assertAlmostEqual(deltas[1].any_feasible_ratio_delta, 0.15)` |
| 308 | `SummaryTests.test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` | `self.assertAlmostEqual(deltas[1].still_infeasible_ratio_delta, -0.15)` |
| 309 | `SummaryTests.test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` | `self.assertAlmostEqual(deltas[1].rescued_by_base_ratio_delta, -0.1)` |
| 310 | `SummaryTests.test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` | `self.assertAlmostEqual(deltas[1].rescued_by_resource_ratio_delta, 0.05)` |
| 318 | `CollectionAndCsvTests.test_resource_count_zero_produces_stable_resource_metrics` | `self.assertEqual(len(collected[configuration]), 3)` |
| 319 | `CollectionAndCsvTests.test_resource_count_zero_produces_stable_resource_metrics` | `self.assertTrue(all((not entry.fuel_feasible_via_resource for entry in collected[configuration])))` |
| 320 | `CollectionAndCsvTests.test_resource_count_zero_produces_stable_resource_metrics` | `self.assertTrue(all((entry.best_cost_via_resource is None for entry in collected[configuration])))` |
| 406 | `CollectionAndCsvTests.test_csv_columns_and_row_order_are_deterministic` | `self.assertEqual(list(rows[0].keys())[:5], ['rift_density', 'resource_count', 'initial_fuel', 'base_supply', 'resource_supply'])` |
| 410 | `CollectionAndCsvTests.test_csv_columns_and_row_order_are_deterministic` | `self.assertEqual(rows[0]['resource_count'], '0')` |
| 411 | `CollectionAndCsvTests.test_csv_columns_and_row_order_are_deterministic` | `self.assertEqual(rows[1]['resource_count'], '1')` |
| 412 | `CollectionAndCsvTests.test_csv_columns_and_row_order_are_deterministic` | `self.assertEqual(rows[1]['any_feasible_ratio_delta_vs_r0'], '0.5')` |
| 429 | `CollectionAndCsvTests.test_build_reproduction_command_preserves_low_initial_candidates` | `self.assertIn('--initial-fuels 14,16,18,20,22,24', command)` |
| 430 | `CollectionAndCsvTests.test_build_reproduction_command_preserves_low_initial_candidates` | `self.assertIn('--base-supplies 8,10,12', command)` |
| 431 | `CollectionAndCsvTests.test_build_reproduction_command_preserves_low_initial_candidates` | `self.assertIn('--resource-counts 0,1,3', command)` |
| 474 | `CollectionAndCsvTests.test_format_markdown_report_includes_comparison_sections` | `self.assertIn('## Initial Fuel Comparison', report)` |
| 475 | `CollectionAndCsvTests.test_format_markdown_report_includes_comparison_sections` | `self.assertIn('## Base Supply Comparison', report)` |
| 476 | `CollectionAndCsvTests.test_format_markdown_report_includes_comparison_sections` | `self.assertIn('## Resource Count Comparison', report)` |
| 477 | `CollectionAndCsvTests.test_format_markdown_report_includes_comparison_sections` | `self.assertIn('\| initial \| direct \| any \| still \|', report)` |

### `test_hud.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 53 | `CompactHudTests.test_minimal_context_shape` | `self.assertEqual(rendered, '\n'.join(['SECTOR  LRS=-      TYPE=-     SRS=-      SENSOR=-', 'TURN    LRS=-      SRS=-      COST=-', 'FUEL    -          STATUS=-', 'PLAYER  DUR=-      EN=-      TORP=-      SALVAGE=-', 'COMBAT  none', 'WARP    -', 'REWARD  -', 'LAST    -']))` |
| 68 | `CompactHudTests.test_minimal_context_shape` | `self.assertEqual(len(rendered.splitlines()), 8)` |
| 83 | `CompactHudTests.test_lrs_only_hud_uses_lrs_fields` | `self.assertIn('SECTOR  LRS=(3,5)  TYPE=RESOURCE', rendered)` |
| 84 | `CompactHudTests.test_lrs_only_hud_uses_lrs_fields` | `self.assertIn('TURN    LRS=18', rendered)` |
| 85 | `CompactHudTests.test_lrs_only_hud_uses_lrs_fields` | `self.assertIn('FUEL    6/16', rendered)` |
| 86 | `CompactHudTests.test_lrs_only_hud_uses_lrs_fields` | `self.assertIn('SRS=-', rendered)` |
| 87 | `CompactHudTests.test_lrs_only_hud_uses_lrs_fields` | `self.assertIn('STATUS=EXPLORING', rendered)` |
| 95 | `CompactHudTests.test_srs_display_coordinate_only` | `self.assertIn('SRS=(7,4)', rendered)` |
| 96 | `CompactHudTests.test_srs_display_coordinate_only` | `self.assertNotIn('Position(x=6, y=3)', rendered)` |
| 97 | `CompactHudTests.test_srs_display_coordinate_only` | `self.assertNotIn('internal=', rendered)` |
| 102 | `CompactHudTests.test_sensor_range_uses_known_terrain_not_sector_profile` | `self.assertIn('SENSOR=-', render_compact_hud(CompactHudContext(srs_state=state)))` |
| 104 | `CompactHudTests.test_sensor_range_uses_known_terrain_not_sector_profile` | `self.assertIn('SENSOR=5x5', render_compact_hud(CompactHudContext(srs_state=state)))` |
| 107 | `CompactHudTests.test_sensor_range_uses_known_terrain_not_sector_profile` | `self.assertIn('SENSOR=5x5', render_compact_hud(CompactHudContext(srs_state=state)))` |
| 109 | `CompactHudTests.test_sensor_range_uses_known_terrain_not_sector_profile` | `self.assertIn('SENSOR=3x3', render_compact_hud(CompactHudContext(srs_state=state)))` |
| 157 | `CompactHudTests.test_player_stats_and_combat_target_summary` | `self.assertIn('PLAYER  DUR=100/100  EN=6/6', rendered)` |
| 158 | `CompactHudTests.test_player_stats_and_combat_target_summary` | `self.assertIn('TORP=6/6', rendered)` |
| 159 | `CompactHudTests.test_player_stats_and_combat_target_summary` | `self.assertIn('SALVAGE=1', rendered)` |
| 160 | `CompactHudTests.test_player_stats_and_combat_target_summary` | `self.assertIn('COMBAT  PHASE=PLAYER_MOVEMENT  ENEMY=enemy-1 TIER2 hp=5 at SRS=(5,5)', rendered)` |
| 164 | `CompactHudTests.test_player_stats_and_combat_target_summary` | `self.assertIn('LAST    MOVE_ACCEPTED route=E,E', rendered)` |
| 173 | `CompactHudTests.test_warp_summary_uses_player_cell_flags_in_nesw_order` | `self.assertIn('WARP    N,E,S available at SRS=(5,1)', rendered)` |
| 182 | `CompactHudTests.test_warp_summary_uses_visible_rift_barrier_when_no_warp` | `self.assertIn('WARP    N blocked by RIFT_BARRIER', rendered)` |
| 200 | `CompactHudTests.test_reward_summary_prefers_nearest_unconsumed_reward` | `self.assertIn('REWARD  SALVAGE detected at SRS=(5,3)', rendered)` |
| 201 | `CompactHudTests.test_reward_summary_prefers_nearest_unconsumed_reward` | `self.assertNotIn('CACHE detected', rendered)` |
| 202 | `CompactHudTests.test_reward_summary_prefers_nearest_unconsumed_reward` | `self.assertNotIn('STAR', rendered)` |
| 217 | `CompactHudTests.test_normal_hud_excludes_debug_strings` | `self.assertNotIn(forbidden, rendered)` |
| 272 | `CompactHudTests.test_compact_hud_snapshot_matches_1076_baseline` | `self.assertEqual(rendered, '\n'.join(['SECTOR  LRS=(3,5)  TYPE=RIFT  SRS=(7,4)  SENSOR=5x5', 'TURN    LRS=18     SRS=4      COST=TURN_ONLY', 'FUEL    6/9        STATUS=EXPLORING', 'PLAYER  DUR=100/100  EN=6/6    TORP=6/6    SALVAGE=1', 'COMBAT  PHASE=PLAYER_MOVEMENT  ENEMY=enemy-1 TIER2 hp=5 at SRS=(5,5)', 'WARP    -', 'REWARD  SALVAGE detected at SRS=(5,3)', 'LAST    MOVE  accepted route=E,E to SRS=(7,4)']))` |

### `test_integrated_play.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 45 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertEqual(result.returncode, 0)` |
| 46 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertEqual(result.stderr, '')` |
| 47 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertIn('RESULT\n', result.stdout)` |
| 48 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertIn('GAME  started seed=42', result.stdout)` |
| 49 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertIn('LRS\n', result.stdout)` |
| 50 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertIn('SRS\n', result.stdout)` |
| 51 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertIn('HUD\n', result.stdout)` |
| 52 | `IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | `self.assertTrue(result.stdout.endswith('COMMAND> '))` |
| 57 | `IntegratedPlayCliTests.test_missing_seed_prints_help_without_starting_game` | `self.assertEqual(exit_code, 0)` |
| 58 | `IntegratedPlayCliTests.test_missing_seed_prints_help_without_starting_game` | `self.assertEqual(stdout, '')` |
| 59 | `IntegratedPlayCliTests.test_missing_seed_prints_help_without_starting_game` | `self.assertIn('--seed', stderr)` |
| 64 | `IntegratedPlayCliTests.test_invalid_seed_exits_with_argparse_error` | `self.assertEqual(exit_code, 2)` |
| 65 | `IntegratedPlayCliTests.test_invalid_seed_exits_with_argparse_error` | `self.assertEqual(stdout, '')` |
| 66 | `IntegratedPlayCliTests.test_invalid_seed_exits_with_argparse_error` | `self.assertIn('invalid int value', stderr)` |
| 69 | `IntegratedPlayCliTests.test_parser_normalizes_commands` | `self.assertEqual(integrated_play.parse_integrated_command(' e '), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_MOVE, directions=('E',), raw='E'))` |
| 73 | `IntegratedPlayCliTests.test_parser_normalizes_commands` | `self.assertEqual(integrated_play.parse_integrated_command('move e,e,n'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_MOVE, directions=('E', 'E', 'N'), raw='MOVE E E N'))` |
| 81 | `IntegratedPlayCliTests.test_parser_normalizes_commands` | `self.assertEqual(integrated_play.parse_integrated_command('move e e n'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_MOVE, directions=('E', 'E', 'N'), raw='MOVE E E N'))` |
| 89 | `IntegratedPlayCliTests.test_parser_normalizes_commands` | `self.assertEqual(integrated_play.parse_integrated_command('exit e'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_EXIT, directions=('E',), raw='EXIT E'))` |
| 97 | `IntegratedPlayCliTests.test_parser_normalizes_commands` | `self.assertEqual(integrated_play.parse_integrated_command('exit x'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_EXIT, directions=('X',), raw='EXIT X'))` |
| 105 | `IntegratedPlayCliTests.test_parser_normalizes_commands` | `self.assertEqual(integrated_play.parse_integrated_command('quit'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_QUIT, raw='QUIT'))` |
| 109 | `IntegratedPlayCliTests.test_parser_normalizes_commands` | `self.assertEqual(integrated_play.parse_integrated_command('foo'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_UNKNOWN, raw='FOO'))` |
| 115 | `IntegratedPlayCliTests.test_clean_command_input_removes_backspace_del_and_control_chars` | `self.assertEqual(integrated_play._clean_command_input('EN\x7f'), 'E')` |
| 116 | `IntegratedPlayCliTests.test_clean_command_input_removes_backspace_del_and_control_chars` | `self.assertEqual(integrated_play._clean_command_input('\x00E\r\n'), 'E')` |
| 125 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | `self.assertEqual(exit_code, 0)` |
| 126 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | `self.assertIn('RESULT\n', stdout)` |
| 127 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | `self.assertIn('GAME  started seed=42', stdout)` |
| 128 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | `self.assertIn('LRS\n', stdout)` |
| 129 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | `self.assertIn('SRS\n', stdout)` |
| 130 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | `self.assertIn('HUD\n', stdout)` |
| 131 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | `self.assertTrue(stdout.endswith('COMMAND> '))` |
| 132 | `IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | `self.assertEqual(stderr, 'input decode error; session ended\n')` |
| 137 | `IntegratedPlayCliTests.test_create_integrated_game_creates_lrs_and_srs` | `self.assertIsNotNone(state.lrs_state)` |
| 138 | `IntegratedPlayCliTests.test_create_integrated_game_creates_lrs_and_srs` | `self.assertIsNotNone(state.srs_state)` |
| 139 | `IntegratedPlayCliTests.test_create_integrated_game_creates_lrs_and_srs` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))` |
| 140 | `IntegratedPlayCliTests.test_create_integrated_game_creates_lrs_and_srs` | `self.assertEqual(state.last_event_summary, 'GAME  started seed=42')` |
| 147 | `IntegratedPlayCliTests.test_create_integrated_game_discovers_lower_left_sensor_window` | `self.assertEqual(discovered, frozenset({srs_model.Position(0, 0), srs_model.Position(1, 0), srs_model.Position(2, 0), srs_model.Position(0, 1), srs_model.Position(1, 1), srs_model.Position(2, 1), srs_model.Position(0, 2), srs_model.Position(1, 2), srs_model.Position(2, 2)}))` |
| 174 | `IntegratedPlayCliTests.test_look_does_not_change_state` | `self.assertTrue(result.accepted)` |
| 175 | `IntegratedPlayCliTests.test_look_does_not_change_state` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 176 | `IntegratedPlayCliTests.test_look_does_not_change_state` | `self.assertEqual(state.srs_state.player_position, old_srs)` |
| 188 | `IntegratedPlayCliTests.test_status_does_not_change_state` | `self.assertTrue(result.accepted)` |
| 189 | `IntegratedPlayCliTests.test_status_does_not_change_state` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 190 | `IntegratedPlayCliTests.test_status_does_not_change_state` | `self.assertEqual(state.srs_state.player_position, old_srs)` |
| 202 | `IntegratedPlayCliTests.test_help_does_not_change_state_and_lists_future_commands` | `self.assertTrue(result.accepted)` |
| 203 | `IntegratedPlayCliTests.test_help_does_not_change_state_and_lists_future_commands` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 204 | `IntegratedPlayCliTests.test_help_does_not_change_state_and_lists_future_commands` | `self.assertEqual(state.srs_state.player_position, old_srs)` |
| 205 | `IntegratedPlayCliTests.test_help_does_not_change_state_and_lists_future_commands` | `self.assertIn('N/E/S/W', result.summary_lines[0])` |
| 206 | `IntegratedPlayCliTests.test_help_does_not_change_state_and_lists_future_commands` | `self.assertIn('EXIT <dir>', result.summary_lines[0])` |
| 218 | `IntegratedPlayCliTests.test_unknown_command_rejected_without_crash` | `self.assertFalse(result.accepted)` |
| 219 | `IntegratedPlayCliTests.test_unknown_command_rejected_without_crash` | `self.assertEqual(result.command_type, integrated_play.COMMAND_UNKNOWN)` |
| 220 | `IntegratedPlayCliTests.test_unknown_command_rejected_without_crash` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 221 | `IntegratedPlayCliTests.test_unknown_command_rejected_without_crash` | `self.assertEqual(state.srs_state.player_position, old_srs)` |
| 222 | `IntegratedPlayCliTests.test_unknown_command_rejected_without_crash` | `self.assertIn('COMMAND rejected: unknown command', result.summary_lines[0])` |
| 234 | `IntegratedPlayCliTests.test_direction_command_moves_only_srs` | `self.assertTrue(result.accepted)` |
| 235 | `IntegratedPlayCliTests.test_direction_command_moves_only_srs` | `self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)` |
| 236 | `IntegratedPlayCliTests.test_direction_command_moves_only_srs` | `self.assertFalse(result.changed_lrs_position)` |
| 237 | `IntegratedPlayCliTests.test_direction_command_moves_only_srs` | `self.assertTrue(result.changed_srs_position)` |
| 238 | `IntegratedPlayCliTests.test_direction_command_moves_only_srs` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 239 | `IntegratedPlayCliTests.test_direction_command_moves_only_srs` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(old_srs.x + 1, old_srs.y))` |
| 240 | `IntegratedPlayCliTests.test_direction_command_moves_only_srs` | `self.assertTrue(result.summary_lines[0].startswith('MOVE  accepted'))` |
| 255 | `IntegratedPlayCliTests.test_repeated_direction_commands_never_move_lrs` | `self.assertTrue(first.accepted)` |
| 256 | `IntegratedPlayCliTests.test_repeated_direction_commands_never_move_lrs` | `self.assertTrue(second.accepted)` |
| 257 | `IntegratedPlayCliTests.test_repeated_direction_commands_never_move_lrs` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 268 | `IntegratedPlayCliTests.test_move_route_comma_syntax_moves_only_srs` | `self.assertTrue(result.accepted)` |
| 269 | `IntegratedPlayCliTests.test_move_route_comma_syntax_moves_only_srs` | `self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)` |
| 270 | `IntegratedPlayCliTests.test_move_route_comma_syntax_moves_only_srs` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 271 | `IntegratedPlayCliTests.test_move_route_comma_syntax_moves_only_srs` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(2, 1))` |
| 272 | `IntegratedPlayCliTests.test_move_route_comma_syntax_moves_only_srs` | `self.assertTrue(result.summary_lines[0].startswith('MOVE  accepted'))` |
| 283 | `IntegratedPlayCliTests.test_move_route_whitespace_syntax_moves_only_srs` | `self.assertTrue(result.accepted)` |
| 284 | `IntegratedPlayCliTests.test_move_route_whitespace_syntax_moves_only_srs` | `self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)` |
| 285 | `IntegratedPlayCliTests.test_move_route_whitespace_syntax_moves_only_srs` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 286 | `IntegratedPlayCliTests.test_move_route_whitespace_syntax_moves_only_srs` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(2, 1))` |
| 287 | `IntegratedPlayCliTests.test_move_route_whitespace_syntax_moves_only_srs` | `self.assertTrue(result.summary_lines[0].startswith('MOVE  accepted'))` |
| 299 | `IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | `self.assertFalse(result.accepted)` |
| 300 | `IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | `self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)` |
| 301 | `IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | `self.assertFalse(result.changed_lrs_position)` |
| 302 | `IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | `self.assertFalse(result.changed_srs_position)` |
| 303 | `IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 304 | `IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | `self.assertEqual(state.srs_state.player_position, old_srs)` |
| 305 | `IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | `self.assertIn('invalid direction', result.summary_lines[0])` |
| 316 | `IntegratedPlayCliTests.test_hud_last_updates_after_move` | `self.assertIn('LAST    MOVE  accepted', rendered)` |
| 328 | `IntegratedPlayCliTests.test_exit_rejected_without_matching_warp_flag` | `self.assertFalse(result.accepted)` |
| 329 | `IntegratedPlayCliTests.test_exit_rejected_without_matching_warp_flag` | `self.assertEqual(result.command_type, integrated_play.COMMAND_EXIT)` |
| 330 | `IntegratedPlayCliTests.test_exit_rejected_without_matching_warp_flag` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 331 | `IntegratedPlayCliTests.test_exit_rejected_without_matching_warp_flag` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(4, 4))` |
| 332 | `IntegratedPlayCliTests.test_exit_rejected_without_matching_warp_flag` | `self.assertIn('no E warp point', result.summary_lines[0])` |
| 344 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertTrue(result.accepted)` |
| 345 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertTrue(result.changed_lrs_position)` |
| 346 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertTrue(result.changed_srs_position)` |
| 347 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertEqual(state.lrs_state.player_position, (2, 1))` |
| 348 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 4))` |
| 349 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertIn('EXIT  E accepted from SRS=(9,5)', result.summary_lines[0])` |
| 350 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertIn('LRS   moved E: LRS=(1,1) -> LRS=(2,1)', result.summary_lines[1])` |
| 351 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertIn('SRS   entered sector TYPE=', result.summary_lines[2])` |
| 352 | `IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | `self.assertIn('at SRS=(1,5)', result.summary_lines[2])` |
| 359 | `IntegratedPlayCliTests.test_exit_out_of_bounds_rejected_by_source_warp_contract` | `self.assertFalse(result.accepted)` |
| 360 | `IntegratedPlayCliTests.test_exit_out_of_bounds_rejected_by_source_warp_contract` | `self.assertIn('no E warp point', result.summary_lines[0])` |
| 361 | `IntegratedPlayCliTests.test_exit_out_of_bounds_rejected_by_source_warp_contract` | `self.assertIn(srs_model.Direction.E, state.srs_state.descriptor.board_edge_directions)` |
| 362 | `IntegratedPlayCliTests.test_exit_out_of_bounds_rejected_by_source_warp_contract` | `generate.assert_not_called()` |
| 371 | `IntegratedPlayCliTests.test_exit_bounds_defense_rejects_even_if_warp_engine_accepts` | `self.assertFalse(result.accepted)` |
| 372 | `IntegratedPlayCliTests.test_exit_bounds_defense_rejects_even_if_warp_engine_accepts` | `self.assertIn('would leave LRS map', result.summary_lines[0])` |
| 373 | `IntegratedPlayCliTests.test_exit_bounds_defense_rejects_even_if_warp_engine_accepts` | `generate.assert_not_called()` |
| 378 | `IntegratedPlayCliTests.test_known_routes_do_not_override_actual_open_edge` | `self.assertNotIn(edge, state.lrs_state.actual_map.rift_edges)` |
| 382 | `IntegratedPlayCliTests.test_known_routes_do_not_override_actual_open_edge` | `self.assertTrue(result.accepted)` |
| 394 | `IntegratedPlayCliTests.test_exit_invalid_direction_rejected_without_changing_positions` | `self.assertFalse(result.accepted)` |
| 395 | `IntegratedPlayCliTests.test_exit_invalid_direction_rejected_without_changing_positions` | `self.assertEqual(result.command_type, integrated_play.COMMAND_EXIT)` |
| 396 | `IntegratedPlayCliTests.test_exit_invalid_direction_rejected_without_changing_positions` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 397 | `IntegratedPlayCliTests.test_exit_invalid_direction_rejected_without_changing_positions` | `self.assertEqual(state.srs_state.player_position, old_srs)` |
| 398 | `IntegratedPlayCliTests.test_exit_invalid_direction_rejected_without_changing_positions` | `self.assertIn('invalid direction', result.summary_lines[0])` |
| 411 | `IntegratedPlayCliTests.test_hud_last_updates_after_exit` | `self.assertIn('LAST    SRS   entered sector TYPE=', rendered)` |
| 415 | `IntegratedPlayCliTests.test_initial_board_edges_have_no_warp_flags` | `self.assertEqual(state.descriptor.board_edge_directions, frozenset({srs_model.Direction.S, srs_model.Direction.W}))` |
| 416 | `IntegratedPlayCliTests.test_initial_board_edges_have_no_warp_flags` | `self.assertFalse(state.actual_map.cell_at(srs_model.Position(0, 0)).warp_flags)` |
| 428 | `IntegratedPlayCliTests.test_exit_from_non_center_edge_warp_is_accepted` | `self.assertTrue(result.accepted)` |
| 429 | `IntegratedPlayCliTests.test_exit_from_non_center_edge_warp_is_accepted` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 4))` |
| 430 | `IntegratedPlayCliTests.test_exit_from_non_center_edge_warp_is_accepted` | `self.assertEqual(state.lrs_state.player_position, (2, 1))` |
| 440 | `IntegratedPlayCliTests.test_exit_south_from_initial_position_is_rejected_by_lrs_bounds` | `self.assertFalse(result.accepted)` |
| 441 | `IntegratedPlayCliTests.test_exit_south_from_initial_position_is_rejected_by_lrs_bounds` | `self.assertEqual(state.lrs_state.player_position, (1, 1))` |
| 442 | `IntegratedPlayCliTests.test_exit_south_from_initial_position_is_rejected_by_lrs_bounds` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))` |
| 443 | `IntegratedPlayCliTests.test_exit_south_from_initial_position_is_rejected_by_lrs_bounds` | `self.assertIn('no S warp point', result.summary_lines[0])` |
| 453 | `IntegratedPlayCliTests.test_exit_west_from_initial_position_is_rejected_by_lrs_bounds` | `self.assertFalse(result.accepted)` |
| 454 | `IntegratedPlayCliTests.test_exit_west_from_initial_position_is_rejected_by_lrs_bounds` | `self.assertEqual(state.lrs_state.player_position, (1, 1))` |
| 455 | `IntegratedPlayCliTests.test_exit_west_from_initial_position_is_rejected_by_lrs_bounds` | `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))` |
| 456 | `IntegratedPlayCliTests.test_exit_west_from_initial_position_is_rejected_by_lrs_bounds` | `self.assertIn('no W warp point', result.summary_lines[0])` |
| 464 | `IntegratedPlayCliTests.test_resource_sector_places_resource_cache` | `self.assertEqual(cache_cell.object_id, 'resource-cache-1')` |
| 465 | `IntegratedPlayCliTests.test_resource_sector_places_resource_cache` | `self.assertEqual(state.srs_state.objects['resource-cache-1'].object_type, srs_model.SrsObjectType.RESOURCE_CACHE)` |
| 476 | `IntegratedPlayCliTests.test_base_sector_places_station` | `self.assertEqual(station_cell.object_id, 'station-1')` |
| 477 | `IntegratedPlayCliTests.test_base_sector_places_station` | `self.assertEqual(state.srs_state.objects['station-1'].object_type, srs_model.SrsObjectType.STATION)` |
| 492 | `IntegratedPlayCliTests.test_interact_rejected_without_object_or_position_change` | `self.assertFalse(result.accepted)` |
| 493 | `IntegratedPlayCliTests.test_interact_rejected_without_object_or_position_change` | `self.assertEqual(result.command_type, integrated_play.COMMAND_INTERACT)` |
| 494 | `IntegratedPlayCliTests.test_interact_rejected_without_object_or_position_change` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 495 | `IntegratedPlayCliTests.test_interact_rejected_without_object_or_position_change` | `self.assertEqual(state.srs_state.player_position, old_srs)` |
| 496 | `IntegratedPlayCliTests.test_interact_rejected_without_object_or_position_change` | `self.assertIn('no object', result.summary_lines[0])` |
| 499 | `IntegratedPlayCliTests.test_interact_parser_and_help` | `self.assertEqual(integrated_play.parse_integrated_command(' interact ').kind, integrated_play.COMMAND_INTERACT)` |
| 502 | `IntegratedPlayCliTests.test_interact_parser_and_help` | `self.assertEqual(integrated_play.parse_integrated_command(text).kind, integrated_play.COMMAND_UNKNOWN)` |
| 505 | `IntegratedPlayCliTests.test_interact_parser_and_help` | `self.assertIn('INTERACT', result.summary_lines[0])` |
| 514 | `IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search` | `find.assert_not_called()` |
| 515 | `IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search` | `apply.assert_not_called()` |
| 516 | `IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search` | `self.assertFalse(result.accepted)` |
| 517 | `IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search` | `self.assertIn('enemy presence', result.summary_lines[0])` |
| 518 | `IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search` | `self.assertEqual(state.srs_state, before_srs)` |
| 519 | `IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search` | `self.assertEqual(state.lrs_state, before_lrs)` |
| 537 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(command.target_object_id, obj.object_id)` |
| 538 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIsNone(command.salvage_choice)` |
| 539 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIsNone(command.base_upgrade_choice)` |
| 540 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertTrue(result.accepted)` |
| 541 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.lrs_state, before_lrs)` |
| 542 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_position, player_pos)` |
| 543 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.srs_turn, 1)` |
| 544 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.combat_state.player, state.srs_state.player_state)` |
| 545 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn(obj.object_id, result.summary_lines[0])` |
| 547 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.fuel, 10)` |
| 548 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state.durability, 100)` |
| 549 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state.energy, 6)` |
| 550 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state.photon_torpedo_ammo, 6)` |
| 551 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state.salvage, 4)` |
| 552 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state, replace(player, durability=100, energy=6, photon_torpedo_ammo=6))` |
| 553 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn(obj.object_id, state.srs_state.persistent_state.activated_object_ids)` |
| 554 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertTrue(state.srs_state.objects[obj.object_id].activated)` |
| 555 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn('activated reusable', result.summary_lines[-1])` |
| 557 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn(obj.object_id, state.srs_state.persistent_state.consumed_object_ids)` |
| 558 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertTrue(state.srs_state.objects[obj.object_id].consumed)` |
| 560 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state.salvage, 5)` |
| 561 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state.energy, 2)` |
| 562 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state.durability, 30)` |
| 563 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state.photon_torpedo_ammo, 1)` |
| 564 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn('+1 inventory, 4 -> 5, choice=STORE_ONLY', result.summary_lines[-1])` |
| 566 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn('LAST    SALVAGE acquired', rendered)` |
| 567 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn('SALVAGE=5', rendered)` |
| 570 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(shown[obj.position.x + 1], 's')` |
| 572 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn('fuel +2 -> 10', result.summary_lines[-1])` |
| 578 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(again.accepted, object_type == srs_model.SrsObjectType.STATION)` |
| 580 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.srs_turn, 2)` |
| 581 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual((state.srs_state.fuel, state.srs_state.player_state.durability, state.srs_state.player_state.energy, state.srs_state.player_state.photon_torpedo_ammo, state.srs_state.player_state.salvage), (10, 100, 6, 6, 4))` |
| 582 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state, state.srs_state.combat_state.player)` |
| 583 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state.player_state, replace(player, durability=100, energy=6, photon_torpedo_ammo=6))` |
| 584 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertTrue(state.srs_state.objects[obj.object_id].activated)` |
| 585 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn(obj.object_id, state.srs_state.persistent_state.activated_object_ids)` |
| 586 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn('activated reusable', again.summary_lines[-1])` |
| 588 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertEqual(state.srs_state, before_again)` |
| 589 | `IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | `self.assertIn('already consumed', again.summary_lines[0])` |
| 601 | `IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | `self.assertEqual(integrated_play._find_interaction_target_object_id(state.srs_state), 'cache')` |
| 604 | `IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | `self.assertFalse(result.accepted)` |
| 605 | `IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | `self.assertIn('already consumed', result.summary_lines[0])` |
| 606 | `IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | `self.assertIn('cache', result.summary_lines[0])` |
| 607 | `IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | `self.assertEqual(state.srs_state, before)` |
| 610 | `IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | `self.assertEqual(integrated_play._find_interaction_target_object_id(sector), 'station-south')` |
| 613 | `IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | `self.assertEqual(integrated_play._find_interaction_target_object_id(sector), 'station-west')` |
| 621 | `IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache` | `self.assertFalse(result.accepted)` |
| 622 | `IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache` | `self.assertIn('no effect', result.summary_lines[0])` |
| 623 | `IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache` | `self.assertEqual(state.srs_state, before)` |
| 627 | `IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache` | `apply.assert_not_called()` |
| 628 | `IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache` | `self.assertFalse(result.accepted)` |
| 629 | `IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache` | `self.assertIn('SRS=(5,5)', result.summary_lines[0])` |
| 638 | `IntegratedPlayCliTests.test_non_targets_and_distant_pickups_are_excluded` | `self.assertIsNone(integrated_play._find_interaction_target_object_id(state.srs_state))` |
| 641 | `IntegratedPlayCliTests.test_non_targets_and_distant_pickups_are_excluded` | `self.assertFalse(result.accepted)` |
| 642 | `IntegratedPlayCliTests.test_non_targets_and_distant_pickups_are_excluded` | `apply.assert_not_called()` |
| 654 | `IntegratedPlayCliTests.test_enemy_drop_salvage_uses_payload_value` | `self.assertTrue(result.accepted)` |
| 655 | `IntegratedPlayCliTests.test_enemy_drop_salvage_uses_payload_value` | `self.assertEqual(state.srs_state.player_state.salvage, 4 + value)` |
| 656 | `IntegratedPlayCliTests.test_enemy_drop_salvage_uses_payload_value` | `self.assertEqual(state.srs_state.player_state.energy, 1)` |
| 657 | `IntegratedPlayCliTests.test_enemy_drop_salvage_uses_payload_value` | `self.assertIn(f'+{value} inventory, 4 -> {4 + value}, choice=STORE_ONLY', result.summary_lines[-1])` |
| 676 | `IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | `self.assertTrue(result.accepted)` |
| 677 | `IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | `self.assertEqual(result.command_type, integrated_play.COMMAND_INTERACT)` |
| 678 | `IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 679 | `IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | `self.assertIn('resource-cache-1', state.srs_state.persistent_state.consumed_object_ids)` |
| 680 | `IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | `self.assertTrue(state.srs_state.objects['resource-cache-1'].consumed)` |
| 681 | `IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | `self.assertTrue(any(('CACHE acquired' in line for line in result.summary_lines)))` |
| 682 | `IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | `self.assertIn('LAST    CACHE acquired', rendered)` |
| 702 | `IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | `self.assertTrue(result.accepted)` |
| 703 | `IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | `self.assertEqual(state.lrs_state.player_position, old_lrs)` |
| 704 | `IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | `self.assertEqual(state.srs_state.player_position, old_srs)` |
| 705 | `IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | `self.assertIn('station-1', state.srs_state.persistent_state.activated_object_ids)` |
| 706 | `IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | `self.assertTrue(state.srs_state.objects['station-1'].activated)` |
| 707 | `IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | `self.assertTrue(any(('BASE station activated' in line for line in result.summary_lines)))` |
| 708 | `IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | `self.assertIn('LAST    BASE station activated', rendered)` |
| 729 | `IntegratedPlayCliTests.test_repeated_resource_cache_interact_is_rejected_after_consumption` | `self.assertTrue(first.accepted)` |
| 730 | `IntegratedPlayCliTests.test_repeated_resource_cache_interact_is_rejected_after_consumption` | `self.assertFalse(second.accepted)` |
| 731 | `IntegratedPlayCliTests.test_repeated_resource_cache_interact_is_rejected_after_consumption` | `self.assertIn('already consumed', second.summary_lines[0])` |
| 755 | `IntegratedPlayCliTests.test_consumed_resource_cache_symbol_is_visible_after_player_moves_off_cell` | `self.assertEqual(cells[0], str(cache_position.y + 1))` |
| 756 | `IntegratedPlayCliTests.test_consumed_resource_cache_symbol_is_visible_after_player_moves_off_cell` | `self.assertEqual(cells[cache_position.x + 1], 'r')` |
| 772 | `IntegratedPlayCliTests.test_response_section_order` | `self.assertTrue(result_index < lrs_index < srs_index < hud_index)` |
| 777 | `IntegratedPlayCliTests.test_readme_mentions_integrated_cli` | `self.assertIn('integrated_play.py', readme)` |
| 778 | `IntegratedPlayCliTests.test_readme_mentions_integrated_cli` | `self.assertIn('python integrated_play.py --seed 42', readme)` |
| 797 | `IntegratedPlayCliTests.test_initial_display_snapshot_contains_expected_sections_in_order` | `self.assertNotEqual(next_index, -1, fragment)` |
| 798 | `IntegratedPlayCliTests.test_initial_display_snapshot_contains_expected_sections_in_order` | `self.assertGreater(next_index, current_index, fragment)` |
| 801 | `IntegratedPlayCliTests.test_initial_display_snapshot_contains_expected_sections_in_order` | `self.assertIn(' 1  @ . . ? ? ? ? ? ?', stdout)` |
| 802 | `IntegratedPlayCliTests.test_initial_display_snapshot_contains_expected_sections_in_order` | `self.assertIn('SECTOR  LRS=(1,1)  TYPE=NORMAL  SRS=(1,1)  SENSOR=5x5', stdout)` |
| 811 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | `self.assertIn(direction, descriptor.board_edge_directions)` |
| 817 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | `self.assertIn(direction, descriptor.rift_blocked_edges)` |
| 818 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | `self.assertIn(opposite, other.rift_blocked_edges)` |
| 820 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | `self.assertIn(direction, descriptor.allowed_exit_edges)` |
| 821 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | `self.assertIn(opposite, other.allowed_exit_edges)` |
| 823 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | `self.assertEqual(descriptor.sector_type, srs_model.SectorType.RIFT if descriptor.rift_blocked_edges else srs_model.SectorType.NORMAL)` |
| 826 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | `self.assertEqual(descriptor.spawn_position, srs_generate.EDGE_POSITIONS[srs_model.Direction.S])` |
| 827 | `IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | `self.assertEqual(descriptor.allowed_exit_edges, integrated_play._sector_descriptor(state, position).allowed_exit_edges)` |
| 833 | `IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel` | `self.assertEqual(first.actual_map, second.actual_map)` |
| 834 | `IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel` | `self.assertEqual(first.objects, second.objects)` |
| 835 | `IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel` | `self.assertEqual((first.fuel, first.max_fuel), (16, 16))` |
| 836 | `IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel` | `self.assertEqual(first.known_state.visited_cells, frozenset({first.player_position}))` |
| 837 | `IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel` | `self.assertEqual(first.known_state.discovered_cells, first.persistent_state.discovered_cells)` |
| 838 | `IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel` | `self.assertEqual(set(first.known_state.known_cells), set(first.known_state.discovered_cells))` |
| 848 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertRaisesRegex(ValueError, 'generation failed')` |
| 850 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertEqual(state.lrs_state, before_lrs)` |
| 851 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertIs(state.srs_state, before_srs)` |
| 852 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertEqual(state.last_event_summary, before_summary)` |
| 854 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertTrue(result.accepted)` |
| 855 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertEqual((state.srs_state.fuel, state.srs_state.max_fuel), (7, 20))` |
| 856 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertEqual(state.srs_state.player_state, before_srs.player_state)` |
| 857 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertEqual(state.srs_state.srs_turn, 0)` |
| 858 | `IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | `self.assertIsNone(state.srs_state.combat_state)` |
| 880 | `IntegratedPlayCliTests.test_actual_rift_rejected_despite_unknown_or_open_route` | `self.assertFalse(result.accepted)` |
| 881 | `IntegratedPlayCliTests.test_actual_rift_rejected_despite_unknown_or_open_route` | `self.assertEqual(state.lrs_state, before_lrs)` |
| 882 | `IntegratedPlayCliTests.test_actual_rift_rejected_despite_unknown_or_open_route` | `self.assertIs(state.srs_state, before_srs)` |
| 883 | `IntegratedPlayCliTests.test_actual_rift_rejected_despite_unknown_or_open_route` | `generate.assert_not_called()` |
| 884 | `IntegratedPlayCliTests.test_actual_rift_rejected_despite_unknown_or_open_route` | `self.assertIn('blocked by RIFT' if bypass_warp else 'no N warp point', result.summary_lines[0])` |
| 900 | `IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges` | `self.assertEqual(descriptor.sector_type, expected)` |
| 901 | `IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges` | `self.assertTrue(descriptor.rift_blocked_edges)` |
| 904 | `IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges` | `self.assertEqual(generated.descriptor.sector_type, descriptor.sector_type)` |
| 905 | `IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges` | `self.assertEqual(generated.descriptor.rift_blocked_edges, descriptor.rift_blocked_edges)` |
| 907 | `IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges` | `self.assertEqual(integrated_play._sector_descriptor(state, (3, 3)).sector_type, srs_model.SectorType.NORMAL)` |
| 917 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertTrue(result.accepted)` |
| 919 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertEqual(state.lrs_state.player_position, dest)` |
| 920 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertEqual(srs.descriptor.sector_type, expected)` |
| 921 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertEqual(srs.player_position, srs_generate.EDGE_POSITIONS[srs_model.Direction.W])` |
| 922 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertIn(srs_model.Direction.W, srs.descriptor.allowed_exit_edges)` |
| 923 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertIn(srs_model.Direction.W, srs.actual_map.cell_at(srs.player_position).warp_flags)` |
| 925 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertIn(object_id, srs.objects)` |
| 926 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertEqual(srs.known_state.discovered_cells, srs_engine.observation_area(srs.actual_map, center=srs.player_position, size=5))` |
| 927 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertEqual(srs.known_state.discovered_cells, srs.persistent_state.discovered_cells)` |
| 928 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertEqual(srs.known_state.visited_cells, frozenset({srs.player_position}))` |
| 929 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertIn('SENSOR=5x5', integrated_play.render_integrated_response(state, result))` |
| 931 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertIn(srs_model.Direction.N, srs.descriptor.rift_blocked_edges)` |
| 933 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertNotIn(edge, state.lrs_state.known_routes)` |
| 934 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertNotIn(srs_model.Position(4, 8), srs.known_state.discovered_cells)` |
| 936 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertNotIn('blocked by RIFT', rendered)` |
| 940 | `IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | `self.assertEqual(render_lrs_border_light_map(state.lrs_state), lrs_before)` |
| 947 | `IntegratedPlayCliTests.test_observation_failure_does_not_commit_transition` | `self.assertRaisesRegex(ValueError, 'observation failed')` |
| 949 | `IntegratedPlayCliTests.test_observation_failure_does_not_commit_transition` | `self.assertEqual(state.lrs_state, before_lrs)` |
| 950 | `IntegratedPlayCliTests.test_observation_failure_does_not_commit_transition` | `self.assertIs(state.srs_state, before_srs)` |
| 951 | `IntegratedPlayCliTests.test_observation_failure_does_not_commit_transition` | `self.assertEqual(state.last_event_summary, before_summary)` |

### `test_phase1_reference_fixtures.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 38 | `Phase1ReferenceReplayTests.test_fixture_schema_mismatch_is_rejected` | `self.assertRaises(validate_phase1_spec.ValidationError)` |
| 44 | `Phase1ReferenceReplayTests.test_invalid_actual_map_is_rejected` | `self.assertRaisesRegex(ValueError, 'normal_terrain_move: .*base_position')` |
| 50 | `Phase1ReferenceReplayTests.test_generated_actual_map_mismatch_is_rejected` | `self.assertRaisesRegex(AssertionError, 'no_reroll_initial_board: \\$\\.initial_actual_map')` |
| 56 | `Phase1ReferenceReplayTests.test_expected_turn_mismatch_reports_fixture_name_and_path` | `self.assertRaisesRegex(AssertionError, 'normal_terrain_move: \\$\\.expected_turns\\[0\\]\\.fuel_after')` |
| 64 | `Phase1ReferenceReplayTests.test_generation_error_fixture_replays_with_injected_generation_path` | `self.assertIsNotNone(log.generation_error)` |
| 65 | `Phase1ReferenceReplayTests.test_generation_error_fixture_replays_with_injected_generation_path` | `self.assertEqual(log.generation_error.reason, 'SEED_OVERFLOW')` |
| 72 | `Phase1ReferenceReplayTests.test_fixed_start_goal_zero_fuel_arrival_fixture_wins` | `self.assertEqual(log.final_summary.outcome, 'WON')` |
| 73 | `Phase1ReferenceReplayTests.test_fixed_start_goal_zero_fuel_arrival_fixture_wins` | `self.assertEqual(log.final_summary.remaining_fuel, 0)` |
| 80 | `Phase1ReferenceReplayTests.test_positive_remaining_fuel_without_payable_actual_move_is_lost_fuel` | `self.assertEqual(log.final_summary.outcome, 'LOST_FUEL')` |
| 81 | `Phase1ReferenceReplayTests.test_positive_remaining_fuel_without_payable_actual_move_is_lost_fuel` | `self.assertGreater(log.final_summary.remaining_fuel, 0)` |

### `test_simulate.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 46 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertEqual(simulate.terrain_cost('.'), 1)` |
| 47 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertEqual(simulate.terrain_cost('N'), 2)` |
| 48 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertEqual(simulate.terrain_cost('A'), 3)` |
| 49 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertEqual(simulate.terrain_cost('@'), 2)` |
| 50 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertEqual(simulate.terrain_cost('B'), 1)` |
| 51 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertEqual(simulate.terrain_cost('R'), 1)` |
| 52 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertEqual(simulate.terrain_cost('S'), 0)` |
| 53 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertEqual(simulate.terrain_cost('H'), 1)` |
| 55 | `TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` | `self.assertRaisesRegex(ValueError, 'unknown terrain symbol')` |
| 59 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertEqual(simulate.plain_movement_cost('.'), 1)` |
| 60 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertEqual(simulate.plain_movement_cost('N'), 1)` |
| 61 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertEqual(simulate.plain_movement_cost('A'), 1)` |
| 62 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertEqual(simulate.plain_movement_cost('@'), 1)` |
| 63 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertEqual(simulate.plain_movement_cost('B'), 1)` |
| 64 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertEqual(simulate.plain_movement_cost('R'), 1)` |
| 65 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertEqual(simulate.plain_movement_cost('S'), 1)` |
| 66 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertEqual(simulate.plain_movement_cost('H'), 1)` |
| 68 | `TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` | `self.assertRaisesRegex(ValueError, 'unknown terrain symbol')` |
| 74 | `NeighborTests.test_neighbors_for_corner_edge_and_center` | `self.assertEqual(simulate.neighbors((1, 1)), [(1, 2), (2, 1)])` |
| 75 | `NeighborTests.test_neighbors_for_corner_edge_and_center` | `self.assertEqual(simulate.neighbors((1, 4)), [(1, 5), (2, 4), (1, 3)])` |
| 76 | `NeighborTests.test_neighbors_for_corner_edge_and_center` | `self.assertEqual(simulate.neighbors((4, 4)), [(4, 5), (5, 4), (4, 3), (3, 4)])` |
| 84 | `NeighborTests.test_undirected_adjacent_edges_cover_full_grid_without_duplicates` | `self.assertEqual(len(edges), simulate.TOTAL_UNDIRECTED_EDGES)` |
| 85 | `NeighborTests.test_undirected_adjacent_edges_cover_full_grid_without_duplicates` | `self.assertEqual(len(set(edges)), simulate.TOTAL_UNDIRECTED_EDGES)` |
| 86 | `NeighborTests.test_undirected_adjacent_edges_cover_full_grid_without_duplicates` | `self.assertEqual(edges[0], ((1, 1), (2, 1)))` |
| 87 | `NeighborTests.test_undirected_adjacent_edges_cover_full_grid_without_duplicates` | `self.assertEqual(edges[1], ((1, 1), (1, 2)))` |
| 98 | `ShortestPathTests.test_shortest_path_on_plain_grid_is_fourteen_cost_and_steps` | `self.assertEqual(result, simulate.PathResult(cost=14, steps=14))` |
| 108 | `ShortestPathTests.test_shortest_path_avoids_high_cost_route` | `self.assertEqual(result, simulate.PathResult(cost=5, steps=5))` |
| 121 | `ShortestPathTests.test_shortest_path_excludes_blocked_rift_edges` | `self.assertEqual(result, simulate.PathResult(cost=5, steps=5))` |
| 141 | `ShortestPathTests.test_shortest_path_prefers_fewer_steps_when_costs_are_equal` | `self.assertEqual(result, simulate.PathResult(cost=2, steps=2))` |
| 152 | `ShortestPathTests.test_shortest_path_returns_none_when_rifts_cut_off_start` | `self.assertIsNone(result)` |
| 161 | `ShortestPathTests.test_shortest_path_can_forbid_intermediate_nodes` | `self.assertEqual(result, simulate.PathResult(cost=4, steps=4))` |
| 176 | `ShortestPathTests.test_shortest_path_can_use_plain_cost_function` | `self.assertEqual(result, simulate.PathResult(cost=3, steps=3))` |
| 181 | `RiftGenerationTests.test_rift_count_uses_total_undirected_edges` | `self.assertEqual(simulate.rift_count_for_density(0.0), 0)` |
| 182 | `RiftGenerationTests.test_rift_count_uses_total_undirected_edges` | `self.assertEqual(simulate.rift_count_for_density(0.1), 11)` |
| 183 | `RiftGenerationTests.test_rift_count_uses_total_undirected_edges` | `self.assertEqual(simulate.rift_count_for_density(0.5), 56)` |
| 184 | `RiftGenerationTests.test_rift_count_uses_total_undirected_edges` | `self.assertEqual(simulate.rift_count_for_density(1.0), simulate.TOTAL_UNDIRECTED_EDGES)` |
| 187 | `RiftGenerationTests.test_rift_density_validation_rejects_out_of_range_values` | `self.assertRaisesRegex(ValueError, 'rift-density')` |
| 189 | `RiftGenerationTests.test_rift_density_validation_rejects_out_of_range_values` | `self.assertRaisesRegex(ValueError, 'rift-density')` |
| 198 | `RiftGenerationTests.test_sample_rift_edges_is_deterministic_and_unique` | `self.assertEqual(first, second)` |
| 199 | `RiftGenerationTests.test_sample_rift_edges_is_deterministic_and_unique` | `self.assertEqual(len(first), 11)` |
| 200 | `RiftGenerationTests.test_sample_rift_edges_is_deterministic_and_unique` | `self.assertEqual(len(set(first)), 11)` |
| 209 | `RiftGenerationTests.test_eligible_rift_edges_excludes_edges_with_no_plain_endpoint` | `self.assertIn(simulate.normalize_edge((1, 1), (2, 1)), eligible)` |
| 210 | `RiftGenerationTests.test_eligible_rift_edges_excludes_edges_with_no_plain_endpoint` | `self.assertIn(simulate.normalize_edge((2, 2), (2, 3)), eligible)` |
| 211 | `RiftGenerationTests.test_eligible_rift_edges_excludes_edges_with_no_plain_endpoint` | `self.assertNotIn(simulate.normalize_edge((3, 2), (3, 3)), eligible)` |
| 212 | `RiftGenerationTests.test_eligible_rift_edges_excludes_edges_with_no_plain_endpoint` | `self.assertNotIn(simulate.normalize_edge((3, 3), (4, 3)), eligible)` |
| 223 | `RiftGenerationTests.test_eligible_rift_edges_include_plain_to_special_and_plain_to_plain_edges` | `self.assertIn(simulate.normalize_edge((1, 1), (2, 1)), eligible)` |
| 224 | `RiftGenerationTests.test_eligible_rift_edges_include_plain_to_special_and_plain_to_plain_edges` | `self.assertIn(simulate.normalize_edge((2, 1), (2, 2)), eligible)` |
| 225 | `RiftGenerationTests.test_eligible_rift_edges_include_plain_to_special_and_plain_to_plain_edges` | `self.assertIn(simulate.normalize_edge((2, 2), (3, 2)), eligible)` |
| 231 | `RiftGenerationTests.test_sample_rift_edges_only_selects_edges_with_plain_endpoint` | `self.assertTrue(galactic_map.cells[start] == '.' or galactic_map.cells[goal] == '.', msg=f'rift edge must touch plain space: {(start, goal)}')` |
| 240 | `RiftGenerationTests.test_sample_rift_edges_raises_when_eligible_edges_are_insufficient` | `self.assertRaisesRegex(ValueError, 'eligible rift edges')` |
| 248 | `AnalysisAndOutputTests.test_seed_42_map_generation_is_unchanged` | `self.assertEqual(galactic_map.b_position, (4, 4))` |
| 249 | `AnalysisAndOutputTests.test_seed_42_map_generation_is_unchanged` | `self.assertEqual(galactic_map.r_positions, [(5, 7), (3, 3), (3, 1)])` |
| 250 | `AnalysisAndOutputTests.test_seed_42_map_generation_is_unchanged` | `self.assertEqual(galactic_map.rift_density, 0.1)` |
| 251 | `AnalysisAndOutputTests.test_seed_42_map_generation_is_unchanged` | `self.assertEqual(len(galactic_map.rift_edges), 11)` |
| 252 | `AnalysisAndOutputTests.test_seed_42_map_generation_is_unchanged` | `self.assertEqual(simulate.render_map(galactic_map.cells), '\n'.join(['. . @ N . . N H', '. N N N R N . .', 'N @ A A . . A .', '. . N A . . . N', '. . . B . . . @', 'A N R . . . N .', '. N . N N . . .', 'S . R N . . . .']))` |
| 273 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertTrue(analysis.reachable)` |
| 274 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(analysis.best_cost, 16)` |
| 275 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(analysis.best_path_length, 14)` |
| 276 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(analysis.cost_to_base, 7)` |
| 277 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(analysis.cost_base_to_goal, 9)` |
| 278 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(analysis.best_cost_via_base, 16)` |
| 279 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(analysis.best_cost_via_base, analysis.cost_to_base + analysis.cost_base_to_goal)` |
| 280 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(analysis.best_cost_without_base, 16)` |
| 281 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(analysis.base_route_advantage_raw, 0)` |
| 282 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertFalse(analysis.base_is_mandatory)` |
| 283 | `AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` | `self.assertEqual(simulate.classify_verdict(analysis), 'ACCEPT')` |
| 290 | `AnalysisAndOutputTests.test_cost_contributions_are_zero_on_plain_map_without_rifts` | `self.assertEqual(analysis, simulate.CostContributionAnalysis(plain_cost=14, terrain_only_cost=14, full_cost=14, terrain_extra_cost=0, rift_detour_cost=0))` |
| 309 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_terrain_extra_cost` | `self.assertEqual(analysis.plain_cost, 14)` |
| 310 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_terrain_extra_cost` | `self.assertEqual(analysis.terrain_only_cost, 16)` |
| 311 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_terrain_extra_cost` | `self.assertEqual(analysis.full_cost, 16)` |
| 312 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_terrain_extra_cost` | `self.assertEqual(analysis.terrain_extra_cost, 2)` |
| 313 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_terrain_extra_cost` | `self.assertEqual(analysis.rift_detour_cost, 0)` |
| 331 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_rift_detour_cost` | `self.assertEqual(analysis.plain_cost, 14)` |
| 332 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_rift_detour_cost` | `self.assertEqual(analysis.terrain_only_cost, 14)` |
| 333 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_rift_detour_cost` | `self.assertEqual(analysis.full_cost, 16)` |
| 334 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_rift_detour_cost` | `self.assertEqual(analysis.terrain_extra_cost, 0)` |
| 335 | `AnalysisAndOutputTests.test_cost_contributions_report_positive_rift_detour_cost` | `self.assertEqual(analysis.rift_detour_cost, 2)` |
| 345 | `AnalysisAndOutputTests.test_cost_contributions_report_zero_rift_detour_when_rifts_do_not_change_best_cost` | `self.assertEqual(analysis.full_cost, 14)` |
| 346 | `AnalysisAndOutputTests.test_cost_contributions_report_zero_rift_detour_when_rifts_do_not_change_best_cost` | `self.assertEqual(analysis.rift_detour_cost, 0)` |
| 357 | `AnalysisAndOutputTests.test_cost_contributions_keep_plain_and_terrain_costs_when_full_route_is_unreachable` | `self.assertEqual(analysis.plain_cost, 14)` |
| 358 | `AnalysisAndOutputTests.test_cost_contributions_keep_plain_and_terrain_costs_when_full_route_is_unreachable` | `self.assertEqual(analysis.terrain_only_cost, 14)` |
| 359 | `AnalysisAndOutputTests.test_cost_contributions_keep_plain_and_terrain_costs_when_full_route_is_unreachable` | `self.assertIsNone(analysis.full_cost)` |
| 360 | `AnalysisAndOutputTests.test_cost_contributions_keep_plain_and_terrain_costs_when_full_route_is_unreachable` | `self.assertEqual(analysis.terrain_extra_cost, 0)` |
| 361 | `AnalysisAndOutputTests.test_cost_contributions_keep_plain_and_terrain_costs_when_full_route_is_unreachable` | `self.assertIsNone(analysis.rift_detour_cost)` |
| 368 | `AnalysisAndOutputTests.test_seed_42_cost_contributions_are_stable` | `self.assertEqual(analysis, simulate.CostContributionAnalysis(plain_cost=14, terrain_only_cost=15, full_cost=16, terrain_extra_cost=1, rift_detour_cost=1))` |
| 402 | `AnalysisAndOutputTests.test_analyze_paths_marks_base_as_mandatory_when_home_is_only_reachable_via_base` | `self.assertTrue(analysis.reachable)` |
| 403 | `AnalysisAndOutputTests.test_analyze_paths_marks_base_as_mandatory_when_home_is_only_reachable_via_base` | `self.assertEqual(analysis.best_cost_via_base, analysis.cost_to_base + analysis.cost_base_to_goal)` |
| 404 | `AnalysisAndOutputTests.test_analyze_paths_marks_base_as_mandatory_when_home_is_only_reachable_via_base` | `self.assertIsNone(analysis.best_cost_without_base)` |
| 405 | `AnalysisAndOutputTests.test_analyze_paths_marks_base_as_mandatory_when_home_is_only_reachable_via_base` | `self.assertIsNone(analysis.base_route_advantage_raw)` |
| 406 | `AnalysisAndOutputTests.test_analyze_paths_marks_base_as_mandatory_when_home_is_only_reachable_via_base` | `self.assertTrue(analysis.base_is_mandatory)` |
| 407 | `AnalysisAndOutputTests.test_analyze_paths_marks_base_as_mandatory_when_home_is_only_reachable_via_base` | `self.assertEqual(simulate.classify_verdict(analysis), 'REJECT_BASE_MANDATORY')` |
| 430 | `AnalysisAndOutputTests.test_analyze_paths_rejects_too_hard_when_any_required_route_is_unreachable` | `self.assertFalse(analysis.reachable)` |
| 431 | `AnalysisAndOutputTests.test_analyze_paths_rejects_too_hard_when_any_required_route_is_unreachable` | `self.assertIsNone(analysis.best_cost)` |
| 432 | `AnalysisAndOutputTests.test_analyze_paths_rejects_too_hard_when_any_required_route_is_unreachable` | `self.assertIsNone(analysis.cost_to_base)` |
| 433 | `AnalysisAndOutputTests.test_analyze_paths_rejects_too_hard_when_any_required_route_is_unreachable` | `self.assertEqual(analysis.cost_base_to_goal, 13)` |
| 434 | `AnalysisAndOutputTests.test_analyze_paths_rejects_too_hard_when_any_required_route_is_unreachable` | `self.assertEqual(simulate.classify_verdict(analysis), 'REJECT_TOO_HARD')` |
| 439 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('MAP ID\n', output)` |
| 440 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('\nOBJECTS\n', output)` |
| 441 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('\nPARAMETERS\n', output)` |
| 442 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('\nFUEL PARAMETERS\n', output)` |
| 443 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('\nFUEL ANALYSIS\n', output)` |
| 444 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('\nMAP\n', output)` |
| 445 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('\nCOSTS\n', output)` |
| 446 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('\nCOST CONTRIBUTIONS\n', output)` |
| 447 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('\nVERDICT\n', output)` |
| 448 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  map_id: seed-42-rift-0.10-res-3', output)` |
| 449 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  B: (4,4)', output)` |
| 450 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  rift_density: 0.10', output)` |
| 451 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  initial_fuel: 16', output)` |
| 452 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  base_supply: 8', output)` |
| 453 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  resource_supply: 5', output)` |
| 454 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  fuel_feasible_direct: yes', output)` |
| 455 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  fuel_feasible_via_base: yes', output)` |
| 456 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  fuel_feasible_via_resource: yes', output)` |
| 457 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  S_to_H_cost: 16', output)` |
| 458 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  S_to_H_steps: 14', output)` |
| 459 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  S_to_B_cost: 7', output)` |
| 460 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  B_to_H_cost: 9', output)` |
| 461 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  S_to_H_via_B_cost: 16', output)` |
| 462 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  S_to_H_without_B_cost: 16', output)` |
| 463 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  base_is_mandatory: no', output)` |
| 464 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  plain_cost: 14', output)` |
| 465 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  terrain_only_cost: 15', output)` |
| 466 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  full_cost: 16', output)` |
| 467 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  terrain_extra_cost: 1', output)` |
| 468 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  rift_detour_cost: 1', output)` |
| 469 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  verdict: ACCEPT', output)` |
| 470 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  priority_1: REJECT_TOO_HARD', output)` |
| 471 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  priority_2: REJECT_BASE_MANDATORY', output)` |
| 472 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  priority_3: ACCEPT', output)` |
| 473 | `AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` | `self.assertIn('  note: ACCEPT is a minimal candidate verdict, not a final fun/balance judgment.', output)` |
| 498 | `AnalysisAndOutputTests.test_format_output_marks_mandatory_base_with_yes` | `self.assertIn('  base_is_mandatory: yes', output)` |
| 499 | `AnalysisAndOutputTests.test_format_output_marks_mandatory_base_with_yes` | `self.assertIn('  verdict: REJECT_BASE_MANDATORY', output)` |
| 523 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  S_to_H_cost: N/A', output)` |
| 524 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  S_to_H_steps: N/A', output)` |
| 525 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  S_to_B_cost: N/A', output)` |
| 526 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  B_to_H_cost: N/A', output)` |
| 527 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  S_to_H_via_B_cost: N/A', output)` |
| 528 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  S_to_H_without_B_cost: N/A', output)` |
| 529 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  base_route_advantage_raw: N/A', output)` |
| 530 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  base_is_mandatory: no', output)` |
| 531 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  plain_cost: 14', output)` |
| 532 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  terrain_only_cost: 14', output)` |
| 533 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  full_cost: N/A', output)` |
| 534 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  terrain_extra_cost: 0', output)` |
| 535 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  rift_detour_cost: N/A', output)` |
| 536 | `AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` | `self.assertIn('  verdict: REJECT_TOO_HARD', output)` |
| 548 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  initial_fuel: 1', output)` |
| 549 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  base_supply: 13', output)` |
| 550 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  resource_supply: 5', output)` |
| 551 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  fuel_feasible_direct: no', output)` |
| 552 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  fuel_feasible_via_base: yes', output)` |
| 553 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  fuel_feasible_via_resource: no', output)` |
| 554 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  remaining_fuel_direct: N/A', output)` |
| 555 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  remaining_fuel_via_base: 0', output)` |
| 556 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  remaining_fuel_via_resource: N/A', output)` |
| 557 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  remaining_fuel_at_goal: 0', output)` |
| 558 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  required_supply: 13', output)` |
| 559 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  best_cost_via_resource: N/A', output)` |
| 560 | `AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` | `self.assertIn('  best_resource_position: N/A', output)` |
| 572 | `FuelAnalysisTests.test_direct_route_can_arrive_with_exactly_zero_fuel` | `self.assertTrue(analysis.fuel_feasible_direct)` |
| 573 | `FuelAnalysisTests.test_direct_route_can_arrive_with_exactly_zero_fuel` | `self.assertEqual(analysis.remaining_fuel_direct, 0)` |
| 574 | `FuelAnalysisTests.test_direct_route_can_arrive_with_exactly_zero_fuel` | `self.assertEqual(analysis.remaining_fuel_at_goal, 0)` |
| 575 | `FuelAnalysisTests.test_direct_route_can_arrive_with_exactly_zero_fuel` | `self.assertEqual(analysis.required_supply, 0)` |
| 585 | `FuelAnalysisTests.test_base_route_can_resupply_after_arriving_with_zero_fuel` | `self.assertFalse(analysis.fuel_feasible_direct)` |
| 586 | `FuelAnalysisTests.test_base_route_can_resupply_after_arriving_with_zero_fuel` | `self.assertTrue(analysis.fuel_feasible_via_base)` |
| 587 | `FuelAnalysisTests.test_base_route_can_resupply_after_arriving_with_zero_fuel` | `self.assertEqual(analysis.remaining_fuel_via_base, 0)` |
| 588 | `FuelAnalysisTests.test_base_route_can_resupply_after_arriving_with_zero_fuel` | `self.assertEqual(analysis.remaining_fuel_at_goal, 0)` |
| 589 | `FuelAnalysisTests.test_base_route_can_resupply_after_arriving_with_zero_fuel` | `self.assertEqual(analysis.required_supply, 13)` |
| 599 | `FuelAnalysisTests.test_base_route_fails_when_initial_fuel_cannot_reach_base` | `self.assertFalse(analysis.fuel_feasible_via_base)` |
| 600 | `FuelAnalysisTests.test_base_route_fails_when_initial_fuel_cannot_reach_base` | `self.assertIsNone(analysis.remaining_fuel_via_base)` |
| 610 | `FuelAnalysisTests.test_base_route_fails_when_post_supply_fuel_is_still_insufficient` | `self.assertFalse(analysis.fuel_feasible_via_base)` |
| 611 | `FuelAnalysisTests.test_base_route_fails_when_post_supply_fuel_is_still_insufficient` | `self.assertIsNone(analysis.remaining_fuel_via_base)` |
| 624 | `FuelAnalysisTests.test_resource_route_is_feasible_when_any_one_resource_plan_works` | `self.assertTrue(analysis.fuel_feasible_via_resource)` |
| 625 | `FuelAnalysisTests.test_resource_route_is_feasible_when_any_one_resource_plan_works` | `self.assertEqual(analysis.remaining_fuel_via_resource, 0)` |
| 640 | `FuelAnalysisTests.test_resource_remaining_fuel_uses_best_feasible_resource` | `self.assertTrue(analysis.fuel_feasible_via_resource)` |
| 641 | `FuelAnalysisTests.test_resource_remaining_fuel_uses_best_feasible_resource` | `self.assertEqual(analysis.remaining_fuel_via_resource, 6)` |
| 654 | `FuelAnalysisTests.test_best_resource_cost_ignores_current_fuel_feasibility` | `self.assertFalse(analysis.fuel_feasible_via_resource)` |
| 655 | `FuelAnalysisTests.test_best_resource_cost_ignores_current_fuel_feasibility` | `self.assertEqual(analysis.best_cost_via_resource, 14)` |
| 656 | `FuelAnalysisTests.test_best_resource_cost_ignores_current_fuel_feasibility` | `self.assertEqual(analysis.best_resource_position, (2, 1))` |
| 666 | `FuelAnalysisTests.test_resource_count_zero_returns_stable_empty_resource_values` | `self.assertFalse(analysis.fuel_feasible_via_resource)` |
| 667 | `FuelAnalysisTests.test_resource_count_zero_returns_stable_empty_resource_values` | `self.assertIsNone(analysis.remaining_fuel_via_resource)` |
| 668 | `FuelAnalysisTests.test_resource_count_zero_returns_stable_empty_resource_values` | `self.assertIsNone(analysis.best_cost_via_resource)` |
| 669 | `FuelAnalysisTests.test_resource_count_zero_returns_stable_empty_resource_values` | `self.assertIsNone(analysis.best_resource_position)` |
| 679 | `FuelAnalysisTests.test_required_supply_is_zero_when_direct_route_is_feasible` | `self.assertEqual(analysis.required_supply, 0)` |
| 689 | `FuelAnalysisTests.test_required_supply_uses_reachable_supply_stop_when_direct_route_fails` | `self.assertEqual(analysis.required_supply, 4)` |
| 703 | `FuelAnalysisTests.test_required_supply_is_none_when_no_supply_stop_is_reachable_with_initial_fuel` | `self.assertIsNone(analysis.required_supply)` |
| 722 | `FuelAnalysisTests.test_unreachable_second_leg_is_treated_as_none_safely` | `self.assertFalse(analysis.fuel_feasible_via_resource)` |
| 723 | `FuelAnalysisTests.test_unreachable_second_leg_is_treated_as_none_safely` | `self.assertIsNone(analysis.remaining_fuel_via_resource)` |
| 724 | `FuelAnalysisTests.test_unreachable_second_leg_is_treated_as_none_safely` | `self.assertIsNone(analysis.best_cost_via_resource)` |
| 725 | `FuelAnalysisTests.test_unreachable_second_leg_is_treated_as_none_safely` | `self.assertIsNone(analysis.best_resource_position)` |
| 730 | `FuelAnalysisTests.test_negative_inputs_are_rejected` | `self.assertRaisesRegex(ValueError, 'initial-fuel')` |
| 732 | `FuelAnalysisTests.test_negative_inputs_are_rejected` | `self.assertRaisesRegex(ValueError, 'base-supply')` |
| 734 | `FuelAnalysisTests.test_negative_inputs_are_rejected` | `self.assertRaisesRegex(ValueError, 'resource-supply')` |
| 748 | `FuelAnalysisTests.test_equal_cost_resource_choice_is_deterministic` | `self.assertEqual(analysis.best_cost_via_resource, 14)` |
| 749 | `FuelAnalysisTests.test_equal_cost_resource_choice_is_deterministic` | `self.assertEqual(analysis.best_resource_position, (1, 2))` |
| 757 | `CliDefaultsTests.test_parse_args_uses_phase1_default_recommendations` | `self.assertEqual(args.resource_count, 3)` |
| 758 | `CliDefaultsTests.test_parse_args_uses_phase1_default_recommendations` | `self.assertEqual(args.rift_density, 0.1)` |
| 759 | `CliDefaultsTests.test_parse_args_uses_phase1_default_recommendations` | `self.assertEqual(args.initial_fuel, 16)` |
| 760 | `CliDefaultsTests.test_parse_args_uses_phase1_default_recommendations` | `self.assertEqual(args.base_supply, 8)` |
| 761 | `CliDefaultsTests.test_parse_args_uses_phase1_default_recommendations` | `self.assertEqual(args.resource_supply, 5)` |
| 785 | `CliDefaultsTests.test_parse_args_preserves_explicit_argument_values` | `self.assertEqual(args.seed, 99)` |
| 786 | `CliDefaultsTests.test_parse_args_preserves_explicit_argument_values` | `self.assertEqual(args.resource_count, 1)` |
| 787 | `CliDefaultsTests.test_parse_args_preserves_explicit_argument_values` | `self.assertEqual(args.rift_density, 0.15)` |
| 788 | `CliDefaultsTests.test_parse_args_preserves_explicit_argument_values` | `self.assertEqual(args.initial_fuel, 24)` |
| 789 | `CliDefaultsTests.test_parse_args_preserves_explicit_argument_values` | `self.assertEqual(args.base_supply, 10)` |
| 790 | `CliDefaultsTests.test_parse_args_preserves_explicit_argument_values` | `self.assertEqual(args.resource_supply, 6)` |
| 820 | `ReadmeCommandTests.test_readme_standard_simulate_command_runs` | `self.assertIn('MAP ID', result.stdout)` |
| 821 | `ReadmeCommandTests.test_readme_standard_simulate_command_runs` | `self.assertIn('  initial_fuel: 16', result.stdout)` |
| 822 | `ReadmeCommandTests.test_readme_standard_simulate_command_runs` | `self.assertIn('  base_supply: 8', result.stdout)` |
| 837 | `ReadmeCommandTests.test_readme_standard_metrics_command_runs` | `self.assertIn('PHASE 0 METRICS', result.stdout)` |
| 838 | `ReadmeCommandTests.test_readme_standard_metrics_command_runs` | `self.assertIn('rift_density: 0.10', result.stdout)` |
| 868 | `ReadmeCommandTests.test_readme_standard_fuel_metrics_command_runs` | `self.assertIn('FUEL COMPARISON', result.stdout)` |
| 869 | `ReadmeCommandTests.test_readme_standard_fuel_metrics_command_runs` | `self.assertTrue(csv_output.exists())` |
| 870 | `ReadmeCommandTests.test_readme_standard_fuel_metrics_command_runs` | `self.assertTrue(markdown_output.exists())` |

### `test_validate_phase1_spec.py`

| 行 | テスト・補助関数 | assertion 式（機械抽出・未レビュー） |
|---:|---|---|
| 121 | `Phase1SpecValidationTests.test_deferred_decision_requires_issue` | `self.assertRaisesRegex(validator.ValidationError, 'deferred_issue')` |
| 132 | `Phase1SpecValidationTests.test_missing_finding_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'findings not processed')` |
| 139 | `Phase1SpecValidationTests.test_duplicate_fixture_name_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'duplicate fixture name')` |
| 151 | `Phase1SpecValidationTests.test_unsorted_rift_edge_is_rejected` | `self.assertRaisesRegex(validator.ValidationError, 'lexicographically sorted')` |
