# #80 削除前の旧テスト保証監査

## 最新の判定（2026-12-13）

**監査は未完了、削除保留。** 監査対象は旧732 ID。判定の正本は [判定台帳](migration_80_assertion_status.tsv)、資産・参照の調査は [資産台帳](migration_80_inventory.tsv)。判定件数は確認済み559、履歴除外妥当169、不足あり4、未確認0（合計732）。#94でINT-01〜06の15旧IDを解消し、残る不足はGAME/G-SRSの4 ID。

同じ旧assert・fixtureを現行に複製する必要性を自動的には仮定しない。採用済み契約に必要な同等の公開保証が分割テストで成立するかを区別する。下記の「過去」「再評価前」「旧暫定」は過去の候補と調査履歴であり、その不足判定・件数は最新判断ではない。最新の確定不足は次節、個別行は判定台帳を優先する。例として旧 `exit x` のrawや2 station逆順を同じ形でassertしない点は直ちに確定不足とせず、意味的な保証を検討したうえで個別判定する。

旧732 IDの判定上の未確認は0。旧評価固有の履歴除外と、対応表が別途要求する現役保証を分けて再照合し、61 ID（旧分類代替60・統合1）の旧評価assertionは履歴除外妥当とした。ただし #65 Cの現役独立保証について G-SRS-002 を別途特定した。互換性の受容、動的path・外部利用、保持する履歴CSVの案内、削除前後の実行検証は未決または未実施のため監査全体は完了としない。

一時的な旧SHA・現行実装の比較と、恒久テストのassert範囲は別証拠である。旧/新loaderの不存在fixture診断と、WARP拒否→成功時の正規化state/eventの一時比較は一致したが、WARPテストは全payload/成功後stateを恒久assertしていない。旧injected逆順edge・現行7×7 loaderは手動で拒否することを確認したが、当該入力条件の恒久保証は別に判定する。

PR #91は資料レビュー用、Issue #80の実装・削除・完了を意味しない。資産台帳の「削除予定」は採用された候補であり、実施済みや削除許可ではない。旧root指定loaderは任意rootの契約を維持する一方、旧repo rootの旧位置JSON削除後はその入力資源が存在しなくなる。互換性・動的/外部利用は独断せず後続ゲートで扱う。

### 旧root指定loaderの互換性・判断対象

現行 `galactic_exodus.srs.contracts.load_default_contracts(root: Path | None = None)` は、root省略時にpackage dataの4 JSON、明示root時には常に `<root>/srs/` の4 JSONを読み、契約間の整合性も検査する。`tests.unit.srs.test_contracts.SrsContractTests.test_explicit_root_loads_copied_resources_and_rejects_mismatch` は任意の一時rootに4資源を配置した正常系と不整合拒否を確認する。Issue #80と #70 は明示rootの入力契約を維持し、旧配置47 JSONは重複削除候補とする方針である。

旧repo rootをrootとして渡す利用者は、そのrootに旧 `srs/phase2_*.json` がある間は読めるが、旧位置の4 JSONが削除されると同じ呼出は失敗する。`src/`・`tests/`・`tools/`の静的呼出では実際のroot指定は一時rootの契約テストに限られ、製品CLI・runnerはroot省略でpackage dataを利用する。ただし外部利用者、動的な呼出・渡されるrootは未確認であり、公開利用がないと断定できない。

| 対応案 | 効果・影響と必要な判断 |
|---|---|
| A: 採用済み候補どおり旧位置を削除し、呼出元をroot省略または4 JSONを含む明示rootへ移行する | 引数の意味は維持し、旧repo rootを渡す既存呼出に入力資源廃止の互換性影響が生じる。影響を明記し、root省略・一時root・旧root失敗とwheel/外cwdを検証。外部互換性の受容・周知の扱いは未判断。 |
| B: 旧位置4 JSONを保持する | 旧repo root指定も継続可能。#80の削除境界と採用済み重複削除方針を変更するため、Issueの契約更新・判断が先に必要。同期/保守責務も残る。 |
| C: loaderにfallback・旧root解釈変更などを追加する | 利用者の移行負担を減らせる可能性がある一方、明示rootのデータ指定・不整合拒否の意味や失敗条件を変え得る。API/優先順位・欠落/不整合時を別途設計・判断し、仕様・テストに反映する必要がある。現時点では選択していない。 |

候補Aは既存の削除計画の説明であり、この監査による互換性承認ではない。選択・方針変更・旧資産の削除は行っていない。

資産台帳の今回追加した静的参照列は、PR #91のclean checkoutにおける追跡済み `.py`・`.md`・`.toml`・`.json`・`.csv`・`.yaml`・`.yml` から、候補ごとの基点または削除前フルパス文字列を検索した結果で、最大8ファイルを表示する。`obsolete/` と固定baselineを検索対象から除外し、固定SHAを含む履歴台帳・歴史資料の文字列参照は含む。短縮名、import、相対path、動的構築、未追跡ファイル、外部利用の不存在を証明しない。以前の相対Markdownリンク0件という調査は、文書修正を含む元作業treeでの結果であり、PR #91のclean checkoutで同じ結果を得たという主張ではない。clean checkoutで旧現役参照を含む文書は別途更新・検証が必要。

### 確定不足 G-SRS-001: 指定7×7入力のloader負例

- 旧ID `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_7x7_is_rejected`: `map_sizes=[[7,7],[9,9]]` に対する旧validator拒否。旧validatorの文言や例外型は歴史であり現行契約に移さない。
- 採用済み契約: `docs/design/migration_srs_validator_coverage.md` のgeneration Rは、同入力の現行loaderが `SrsContractError` を返す自動テストを明記。現行 `tests.unit.srs.test_contracts.SrsContractTests.test_generation_rejects_invalid_map_sizes` は当該入力を含まない。
- 修正候補: `tests/unit/srs/test_contracts.py`。package資源のgeneration JSONの `map_sizes` を指定値へ変更し、loaderが `SrsContractError` で拒否することを確認。個別テストと両標準discoveryを実行。依存: なし。現行loaderの拒否は一時JSONで実測済みだが、自動回帰の代替ではない。

### 確定不足 G-SRS-002: 復元後のactivated ID集合

- 旧ID: `srs.test_evaluate_policies.EvaluationCaseTests.test_revisit_case_restores_deterministic_persistent_state` は旧evaluation caseのvisited、consumed ID・object等をassert。旧case固有の燃料値は履歴。#65のC分類はこの旧assertと別にdiscovered・consumed/activatedの現役復元保証を要求する。関連するCの旧評価metadata等8 IDの履歴除外は妥当であり、この独立保証まで除外したことにはならない。
- 正本: `docs/specs/srs_movement.md` のpersistent stateに `activated_object_ids` を維持対象として明記し、`docs/design/migration_srs_evaluation_coverage.md` Cは復元を指定。
- 現行: `tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip` は非空IDでrestore後objectのactivated flagを確認するが、返却stateのpersistent ID集合は比較しない。復元stateのpersistent全体を比較する別testは非空activated IDの条件ではない。通常station操作のID確認はrestoreではない。
- 実測: restore返却値の非空activated IDだけを空にするプロセス内wrapperを関連56 testへ注入したところ、3呼出に変異を適用しても全56 testが成功。製品・testファイルは変更していない。これは現行実装の不具合の証明ではなく、試した3経路におけるテストの検出力の証拠であり、全外部利用までの証明ではない。再現手順は末尾の61 ID再監査を参照。
- 修正候補: `tests/unit/srs/test_restored_state.py` で非空activated IDをsnapshot→restoreし、返却stateの集合を入力と等値比較し同じ結果のobject flagも確認。対象testと両標準discoveryを実行。依存: INT-04は操作後のflagであり本項目はrestore境界なので別保証。

### 確定不足 GAME-01: profile別SRS生成後descriptor

- 旧ID `test_integrated_play.IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges` は8記号のdescriptorとgame経由で生成したSRS descriptorのtype・rift edgesを確認。#78契約は記号別profileとactual topologyに基づく生成を要求。
- 現行 `tests.unit.game.test_sector.SectorTests.test_all_symbols_keep_profiles_with_rift_edges` は生成前descriptor、`tests.unit.srs.test_generate.SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` はSRS直接生成のterrain/object/warpを確認。game→SRS生成後のdescriptor保持の組合せは確認しない。
- 修正候補 `tests/unit/game/test_sector.py`: 各必要profileでactual riftを含むdescriptorをgame APIから生成し、返却SRS descriptorのtypeとrift edgesを入力topologyと比較。個別testと両標準discoveryを実行。依存: INT-05の実EXIT先検証と異なる生成境界であり、重複しない範囲で組み合わせ可能。

### 確定不足 GAME-02: entryによるactual topologyの不変性

- 旧ID `test_integrated_play.IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` はingress指定時のallowed_exit_edgesが同じ位置の省略時と一致することを確認。#78契約はallowed/board/riftをactual topologyから構成し対称性を維持すると規定する。
- 現行 `tests.unit.game.test_sector.SectorTests.test_descriptors_follow_actual_topology_and_are_symmetric` はingressなしで全edge対称性、`test_generation_observation_reproducibility_and_ship_carryover` はentry別spawnを確認するが、entry変更による接続不変を同じtopologyで確認しない。
- 修正候補 `tests/unit/game/test_sector.py`: 境界・内部の代表actual topologyでentryの違いがallowed/board/riftを変えないことを比較し、対象testと両標準discoveryを実行。依存: GAME-01・INT-05と接続するがdescriptor作成境界の独立保証。


確認対象: 移行base `cf5169d0d173a0e66d146de2c1e16c13fbf5ada3`、旧実装 `obsolete/`、`migration_75_test_ids.tsv`、#65 の3対応表。旧コードを削除せずに実施した静的監査であり、この資料は削除許可ではない。

## 統合CLIの当初確定不足（INT-01〜06、#94で解消）

基点 `cf5169d0d173a0e66d146de2c1e16c13fbf5ada3`。旧assertの構造そのものを新テストに強制しない。以下は必要な仕様/移管契約と、現行の自動回帰における観測範囲を対照したもの。旧IDのprefixは `test_integrated_play.IntegratedPlayCliTests.`。未確認・任意案は確定不足に数えない。

## INT-01 UNKNOWNのCLI結果種別
- 旧ID/旧assert: `test_unknown_command_rejected_without_crash` の `result.command_type == COMMAND_UNKNOWN`。
- 根拠: #79 CLI結果 `accepted, command_type, summary_lines, changed_lrs_position, changed_srs_position, should_quit` とarchitecture統合結果・UNKNOWN拒否。`docs/specs/integrated_cli.md` は未知commandを拒否する。
- 現行: `tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary` はUNKNOWNでaccepted=false、文言・状態不変を確認するがresultのcommand_typeを検証しない。実表示transcriptは非表示fieldを捕捉しない。
- 修正候補: `tests/unit/cli/test_main.py` の同test。UNKNOWN操作のCliResult種別がUNKNOWNであることを既存accepted・state保証と合わせて検証。
- 個別検証: `python -m unittest tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary`、両標準discovery。依存: なし。

## INT-02 不正方向MOVE/EXITのCLI結果
- 旧ID/旧assert: `test_move_invalid_direction_rejected_without_changing_positions` のaccepted=false、command_type=MOVE、両座標変更flag=false、位置不変、拒否。`test_exit_invalid_direction_rejected_without_changing_positions` のaccepted=false、command_type=EXIT、位置不変、拒否。
- 根拠: #79移管契約がCliResultのaccepted/command_type/座標変化を明示、architectureの統合結果/拒否表、`docs/specs/integrated_cli.md` の不正方向拒否。
- 現行: `tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic` と `test_exit_invalid_direction_and_empty_warp_events` はgame側のreasonやSRS不変を確認。`tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events` はmockしたgame結果のsummary・lastのみを確認。CLIに返る拒否結果のaccepted、command_type、MOVEのchanged flagsを不正方向について検証しない。
- 修正候補: `tests/unit/cli/test_main.py`。実 `MOVE X` と `EXIT X` で各result field・両座標を検証するか、game側の拒否入力とCLI結果の投影を別テストで組み合わせ、双方の契約を明示。既存gameテストの非mock保証を保持。
- 個別検証: `python -m unittest tests.unit.cli.test_main tests.integration.test_game`、両標準discovery。依存: なし。

## INT-03 連続MOVEの受付
- 旧ID/旧assert: `test_repeated_direction_commands_never_move_lrs` は同一sessionにE→Eを実行し、両result.acceptedとLRS位置不変を確認。
- 根拠: `docs/specs/integrated_cli.md` のMOVEと位置責務、#79の現役コマンド・旧保証移植契約。単発成功とは別の2 turnにわたる進行保証。
- 現行: `tests.integration.test_game.IntegratedGameTests.test_repeated_moves_never_change_lrs` はE/N/W/SでLRS不変だけを確認し、拒否を見逃し得る。`tests.unit.cli.test_main.CliTests.test_move_input_and_summary` は単回のEおよび単一commandの複数step。
- 修正候補: `tests/integration/test_game.py` または `tests/unit/cli/test_main.py`。同一sessionで再現可能な2回の移動を実行し、両方のacceptedとLRS不変、必要に応じてSRS前進を検証。旧の方向例自体が仕様上必須かは#79の移行契約（standalone方向は後続で廃止予定）を考慮。
- 個別検証: 該当testと両標準discovery。依存: 将来のstandalone入力仕様変更とは切り分ける。

## INT-04 station再使用後のobject・persistent状態
- 旧ID/旧assert: `test_generated_objects_interaction_lifecycle` は初回・再操作のobject.activatedとpersistent.activated_object_ids、player state全field、戦闘player同期、受理を確認。
- 根拠: `docs/specs/integrated_cli.md`「統合CLIの対象選択・拒否契約」「引数なし操作の効果と状態保証」、`docs/specs/srs_objects.md` のstation activated/persistent/reusable。
- 現行: `tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_station_reusable` は既activated stateの受理/fuelだけを確認。`tests.integration.test_game.IntegratedGameTests.test_generated_objects_lifecycle_and_default_choices` は同一station二回のgame結果、fuel、回復field、combat同期を確認するが二回後のobject.activatedとpersistent ID、および他player field不変を確認しない。CLI lifecycle testは二回後のsummaryだけでacceptedをassertしない。
- 修正候補: `tests/integration/test_game.py` の同一stationを2回操作する既存test。2回後のactivated/persistent、回復対象外player field不変を期待値とともに検証。CLI accepted転送はINT-02に関連する共通結果契約として検証可能（同じold test構造の複製は不要）。
- 個別検証: `python -m unittest tests.integration.test_game.IntegratedGameTests.test_generated_objects_lifecycle_and_default_choices tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_station_reusable`、両標準discovery。依存: INT-02の一般的なCLI結果投影検証と重複を避ける。

## INT-05 mixed sector実EXIT後の統合状態
- 旧ID/旧assert: `test_mixed_profile_entry_observation_and_hidden_rift` はBASE/RESOURCE/NEBULAに実EXITし、到着LRS位置、SRS sector type・entry位置・WARP許可/flag・object・観測/visited/persistent整合、HUDと未知RIFT隠蔽を確認。
- 根拠: `docs/specs/integrated_cli.md`「初期状態」「EXIT成功条件」「accepted時の処理順」、architecture成功EXIT・実map既知情報分離。#79は旧統合保証と位置・隠匿を維持する。
- 現行: `tests.unit.cli.test_main.CliTests.test_mixed_sector_entry_hides_unknown_rift` は3経路の実CLI EXIT accepted・HUD/隠匿のみ。`tests.unit.game.test_sector_mixed.MixedSectorTests.test_mixed_profile_entry_observation_and_objects` はsectorを直接生成しstate各fieldを確認する。#74固定観測の実EXITも別sector条件。両者の組合せは異なる遷移先に実際に生成された状態が入る統合境界を検出できない。
- 修正候補: `tests/unit/cli/test_main.py` または `tests/integration/test_game.py`。3種の実EXIT後、destination/type/entry/allowed+warp/objects/観測既知・永続・visitedを実stateから検証し、表示の既存testは維持。外部仕様に寄与しない座標・内部mock構成の完全一致は不要。
- 個別検証: `python -m unittest tests.unit.cli.test_main.CliTests.test_mixed_sector_entry_hides_unknown_rift tests.unit.game.test_sector_mixed` と両標準discovery。依存: INT-02/04とは独立。

## INT-06 game状態とCLI結果の統合境界
- 旧ID: `test_exit_rejected_without_matching_warp_flag`, `test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west`, `test_interact_rejected_without_object_or_position_change`, `test_resource_cache_interact_accepted_without_changing_lrs`, `test_station_interact_accepted_without_changing_lrs`, `test_exit_preserves_ship_state_and_generation_failure_is_atomic`, `test_interact_candidate_order_and_consumed_no_fallback`。
- 旧assert: 実CLI操作の受理/拒否・表示と、操作後のLRS/SRS位置、object/persistent flag、ship stateまたは例外時の状態不変を同一sessionで確認。
- 契約: #79「game状態をCLIで直接書換えない」「acceptedと前後座標変化はgame結果から独立取得」「型付き統合13観測のCLI summary/last/quit比較」および `docs/design/architecture.md` のgame状態所有、CLI表示分離。`docs/specs/integrated_cli.md` のEXITとINTERACTの状態遷移・拒否不変。
- 現行証拠と不足: `tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations` はgame APIでbefore/afterのLRS/SRS全状態を固定観測と比較し、`tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` は同じseed/fixture条件の実CLI呼出結果・last・quitを比較するが、CLI呼出後の`session.game`は検査しない。別実行の2テストは各層を検証するが、CLI側がgame返却後に誤って状態を書き換える統合境界の回帰を検出できない。単に旧コードと同じmockを追加する必要はなく、同一操作前後の状態・結果を比較することが目的。
- 対象: `tests/unit/cli/test_main.py`、必要に応じ共通の型付きbaseline比較helperを `tests/support/` に切り出す。成功・拒否・生成失敗の実CLI操作後、記録のafterとLRS/SRS stateを比較し、例外時はbeforeとlast不変を確認する。さらに消費済cache＋隣接stationの競合で実CLI拒否後にLRS/SRS全stateが不変でfallbackしないことを同操作で確認。fixtureやJSON baselineは変更しない。
- 個別検証: `python -m unittest tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations`、両標準discovery。依存: INT-02の結果field検証と重なり得るため、同ケースへの重複assertより一括比較を優先。

### INT-02 対象追加・意味再評価
`test_exit_bounds_defense_rejects_even_if_warp_engine_accepts` ではgame側で境界でのreasonと生成非呼出を検証し、CLI側で `LRS_OUT_OF_BOUNDS` のsummaryをmock game resultで検証するが、当該CLI結果のaccepted/command_typeは未assert。`test_interact_enemy_presence_rejects_before_target_search` もgame側のenemy presence reason・target/SRS非呼出とCLI行を別々に確認するが、CLI acceptedをassertしない。前述のINT-02をMOVE/EXIT/INTERACTの拒否結果field転送という一つの検証にまとめられる。ゲームの各拒否reasonやtarget選択そのものは既存game testで保持し、同一mock配置の単純再現を別不足としない。

### 過去の判定変更メモ（今回の詳細判定は判定台帳を優先）
- `test_direction_command_moves_only_srs`: 単一EについてCLI accepted/command_type・両位置とsummary、複数stepのgame結果でchanged flags、実EXITのCLI結果投影を別々に確認。単一Eに同じflags assertionがないだけでは追加の確定不足としない。
- `test_interact_rejects_out_of_range_and_full_cache` と `test_non_targets_and_distant_pickups_are_excluded`: target選択の5種類は実objectで別テスト、target=NoneのSRS非呼出・満タン拒否はgame test、CLIのno-object拒否と座標は他test。旧と同一mock構成の5回反復は要しない。
- `test_exit_from_non_center_edge_warp_is_accepted`: 非中央からの実game EXITでaccepted・resultの実座標・known routeを確認し、ゲーム状態のcommitは通常EXIT固定観測で別に保証。旧と同一caseのstate座標を更にassertすることは任意改善。
- `test_actual_rift_rejected_despite_unknown_or_open_route`: game testがactual RIFTとknown未知/OPEN、通常/成功偽装の4通りで拒否・前後不変・生成非呼出、実CLI testがBASE RIFTの両文面を確認。位置や方向を旧と同じfixtureに再現すること自体は採用済み契約ではない。
- `test_parser_normalizes_commands`: EXIT有効方向のraw正規化およびEXIT Xのkind/directions、MOVE/UNKNOWNのraw正規化が既存testにあり、parserのEXIT分岐は方向を問わず同一normalizationを適用。現行実装上rawはCLI/gameで消費されない。旧の `exit x` に同じraw assertionを追加することを不足と決めない。
- `test_readline_unicode_decode_error_ends_session_without_traceback`: EOF正常transcriptでseed初期画面とprompt、decode testで例外時終了・stderr/promptを検証。固定された順序・表示とdecode終了の分割保証として扱い、全パネル文字列をdecode専用testにも複製することは任意。
- `test_descriptors_follow_actual_topology_and_are_symmetric`: 境界位置のS ingress付き/省略descriptorの `allowed_exit_edges` 同値は旧testが直接確認する。現行はingress省略の全topology対称性、ingress指定spawn、別入口の固定観測を確認。これらの分割保証が当該変換の退行に十分か未確定で、同一caseの追加を自動的な必須不足にしない。
- `test_all_symbols_keep_profiles_with_rift_edges`: 現行は8 symbolのdescriptor結果と、SRS全profileの実生成・rift障壁/warpを別々に検証。旧の `create_srs_for_sector` 生成結果の `descriptor.sector_type/rift_blocked_edges` の一致まで他testが保証するかは未確認。全種で同じassertを複製することだけを目的としない。


## 未解決事項・追加検証（ID判定とは区別）

- 旧root指定loader: 上記A/B/Cの影響と未確認の外部利用を踏まえ、互換性の受容・周知または方針変更の判断が必要。資源削除は判断・実装ゲートまで保留。
- 静的検索は動的path、引数、globや外部利用を網羅しない。保持CSVの旧パスの案内、現役文書の参照、削除前後の隔離・wheel検証をIssue #80で完了する必要がある。
- #65 movementの第一step/途中停止・TURN_ONLYについて指定testと固定旧SHA実装への一時比較を完了した。全fieldを恒久testがassertしたという意味ではない。下記の一時比較記録を参照。

## #94 統合CLI不足15 IDの解消記録（2026-12-13）

対象: `migration_80_assertion_status.tsv` のINT-01〜06、旧15 ID（INT-01/02/03/04/05/06 = 1/4/1/1/1/7）。仕様・製品コード・固定baselineは変更していない。game状態は既存ownerのまま、同じ実CLI操作について結果・イベントsummary・LRS/SRS状態を照合した。比較関数 `tests.support.game_state` を固定baselineテストとCLIテストで共有し、module間のtest importは行わない。

| 旧ID | 不足ID | 現行test ID | 期待値と結果 |
|---|---|---|---|
| `test_unknown_command_rejected_without_crash` | INT-01 | `tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary` | UNKNOWNはaccepted=false、command_type=UNKNOWN、拒否文面・game/summary不変。成功 |
| `test_move_invalid_direction_rejected_without_changing_positions` | INT-02 | `tests.unit.cli.test_main.CliTests.test_invalid_direction_results_preserve_cli_positions` | MOVE X拒否、command_type=MOVE、両変更flag=false、両座標不変。成功 |
| `test_exit_invalid_direction_rejected_without_changing_positions` | INT-02 | `tests.unit.cli.test_main.CliTests.test_invalid_direction_results_preserve_cli_positions` | EXIT X拒否、command_type=EXIT、両変更flag=false、両座標不変。成功 |
| `test_exit_bounds_defense_rejects_even_if_warp_engine_accepts` | INT-02 | `tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game` | LRS境界でWARP成功を注入してもCLI拒否、accepted/type/flags/state/生成非呼出を確認。成功 |
| `test_interact_enemy_presence_rejects_before_target_search` | INT-02 | `tests.unit.cli.test_main.CliTests.test_enemy_interaction_rejection_projects_result_fields` | 敵存在拒否をaccepted/type/両flag/state/summaryで確認。成功 |
| `test_repeated_direction_commands_never_move_lrs` | INT-03 | `tests.unit.cli.test_main.CliTests.test_repeated_cli_moves_are_accepted_and_advance_only_srs`; `tests.integration.test_game.IntegratedGameTests.test_repeated_moves_never_change_lrs` | 同一sessionのEを2回受理、各SRS進行・LRS不変。gameのE/N/W/S保証も保持。成功 |
| `test_generated_objects_interaction_lifecycle` | INT-04 | `tests.unit.cli.test_main.CliTests.test_generated_interactions_display_lifecycle`; `tests.integration.test_game.IntegratedGameTests.test_generated_objects_lifecycle_and_default_choices` | station初回/再操作のaccepted、全player field、object/persistent activated、combat同期を確認。salvage再操作拒否も確認。成功 |
| `test_mixed_profile_entry_observation_and_hidden_rift` | INT-05 | `tests.unit.cli.test_main.CliTests.test_mixed_sector_entry_hides_unknown_rift`; `tests.unit.game.test_sector_mixed.MixedSectorTests.test_mixed_profile_entry_observation_and_objects` | BASE/RESOURCE/NEBULA実EXIT後のdestination/type/entry/allowed/warp/object/観測/visited/persistentを同じstateで確認。未知RIFT隠蔽を保持。成功 |
| `test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | INT-06 | `tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` | 同一CLI操作後のLRS/SRS全state・結果・summaryを固定観測と照合。成功 |
| `test_exit_preserves_ship_state_and_generation_failure_is_atomic` | INT-06 | `tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` | 生成例外のValueError伝播、LRS/SRS state・last不変を同一操作で確認。成功 |
| `test_exit_rejected_without_matching_warp_flag` | INT-06 | `tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` | EXIT拒否後の両state・result・summaryを固定観測と照合。成功 |
| `test_interact_rejected_without_object_or_position_change` | INT-06 | `tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` | INTERACT拒否後の両state・result・summaryを固定観測と照合。成功 |
| `test_resource_cache_interact_accepted_without_changing_lrs` | INT-06 | `tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` | cache操作後のLRS/SRS全state・result・summaryを固定観測と照合。成功 |
| `test_station_interact_accepted_without_changing_lrs` | INT-06 | `tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` | station操作後のLRS/SRS全state・result・summaryを固定観測と照合。成功 |
| `test_interact_candidate_order_and_consumed_no_fallback` | INT-06 | `tests.unit.cli.test_main.CliTests.test_consumed_candidate_rejection_contains_identity` | 消費済cache＋隣接stationの実CLI拒否でcache ID表示、fallbackなし、両state不変。成功 |

対応表 `migration_75_test_ids.tsv` に3つの新規保証IDを追加し、旧ID参照と判定台帳の現行IDを同期した。元732行・既存新規保証20行を保持。検証結果はPR本文に記録する。

## 任意の改善案（確定不足に含めない）

旧fixtureやmock構成をそのまま複製する追加テスト、同じ意味を既存の分割テストで保証できる場合の重複assertは任意。仕様や移管契約に対する不足の証拠が得られた場合は、任意案のままにせず判定台帳を更新する。

## 過去の未移管候補（再評価前・以下は調査履歴）

| 旧テストのassertion | 現行の対応先と不足 |
|---|---|
| `test_integrated_play.IntegratedPlayCliTests.test_parser_normalizes_commands`: `exit x` の解析結果が `raw="EXIT X"` を含む | `tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands` は `exit x` のkindとdirectionsを確認するが、rawは比較していない。 |
| `test_unknown_command_rejected_without_crash`: 結果の `command_type == UNKNOWN` | `tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary` は拒否、文面、状態を確認するが結果種別を確認していない。 |
| `test_exit_invalid_direction_rejected_without_changing_positions` と `test_move_invalid_direction_rejected_without_changing_positions`: CLI結果の拒否とcommand_type | `tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events` は該当拒否の表示とlastを検証するが、CLI結果のacceptedとcommand_typeを確認していない。 |
| `test_readline_unicode_decode_error_ends_session_without_traceback`: decode error入力時のstdoutにRESULT/LRS/SRS/HUD各節と開始seedが存在する | `tests.unit.cli.test_main.CliTests.test_decode_error_exits_cleanly` は終了値、stderr、promptを検証するが、例外入力時の初期画面内容を確認していない。通常transcriptの比較はこの入力を通さない。 |
| `test_generated_objects_interaction_lifecycle`: stationの初回と再操作後のobject `activated`、再操作後のpersistent `activated_object_ids` | `tests.integration.test_game.IntegratedGameTests.test_generated_objects_lifecycle_and_default_choices` は初回のpersistent IDを確認するが、objectのactivatedと再操作後の両flagを確認していない。SRS単体の初回確認は統合再操作後の確認ではない。 |
| 同上: station初回・再操作後の `player_state == replace(player, durability=100, energy=6, photon_torpedo_ammo=6)` | 対応するgame統合テストは列挙した一部fieldとcombat同期を確認するが、元のplayer state全fieldの比較をしていない。 |

これらは既存コードが誤動作すると断定するものではなく、旧assertionの回帰保証が対応テストで確認できないという削除前ゲートの不足である。修正と検証まで当該旧テストの削除を保留する。

### 再評価前の補完案（確定不足ではない）

以下の旧IDはいずれも `test_integrated_play.IntegratedPlayCliTests.` を接頭辞に持つ。確認先は表中の現行テストであり、修正は今回行わない。

| 旧ID・不足しているassertion | 現行ID・修正対象 | 必要な検証条件 |
|---|---|---|
| `test_parser_normalizes_commands`: `exit x` の `raw == "EXIT X"` | `tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands`、`tests/unit/cli/test_main.py` | 不正方向を含む入力のkind、directions、rawを同じ結果に対して比較しCLI単体と両discoveryを実行。 |
| `test_unknown_command_rejected_without_crash`: `command_type == UNKNOWN` | `tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary`、同ファイル | UNKNOWNのCliResultについてaccepted、command_type、文面、状態不変を確認。 |
| `test_exit_invalid_direction_rejected_without_changing_positions`、`test_move_invalid_direction_rejected_without_changing_positions`: CLI結果の `accepted` と `command_type`、MOVEの両位置変更flagがfalse | `tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events`、同ファイル | EXITとMOVEを別々に確認し、実際のgame拒否とCLI結果の対応、MOVEの `changed_lrs_position` と `changed_srs_position` の両方がfalse、LRS/SRS位置の前後不変も検証。現行のMOVE不正方向gameテストはSRS identityを確認するがLRS位置を同拒否後に比較しない。 |
| `test_readline_unicode_decode_error_ends_session_without_traceback`: decode失敗時の各画面節と初期seed | `tests.unit.cli.test_main.CliTests.test_decode_error_exits_cleanly`、同ファイル | 不正decode入力でRESULT/LRS/SRS/HUDとseed、prompt、stderr、終了値を同時に確認。 |
| `test_generated_objects_interaction_lifecycle`: station初回・再操作後のobjectとpersistent activation | `tests.integration.test_game.IntegratedGameTests.test_generated_objects_lifecycle_and_default_choices`、`tests/integration/test_game.py` | 同一stationに2回操作し、各時点でobjectとpersistentのactivationを確認。 |
| 同ID: station初回・再操作後のplayer_state全field | 同テスト、同ファイル | 旧期待値 `replace(player, durability=100, energy=6, photon_torpedo_ammo=6)` と両時点のplayer_state全体を比較し、combat側との同期も確認。 |
| `test_repeated_direction_commands_never_move_lrs`: Eを2回連続し両方accepted | `tests.integration.test_game.IntegratedGameTests.test_repeated_moves_never_change_lrs`、`tests/integration/test_game.py` または `tests/unit/cli/test_main.py` | 同一sessionにEを2回実行し、それぞれaccepted、LRS位置不変を検証。現行のE/N/W/S反復は位置不変のみをassertし、両回acceptedを検証しない。 |
| `test_observation_failure_does_not_commit_transition`: observation例外後のCLI `last_event_summary` 不変 | `tests.integration.test_game.IntegratedGameTests.test_exit_warp_rejection_and_generation_failures_preserve_state`、`tests/unit/cli/test_main.py` | 旧fixtureの `(3,4)→E→BASE(4,4)` のEXIT中にobservation例外を注入し、例外伝播、LRS/SRS状態とCLI summary不変を同じ操作で確認。game側の状態不変はseed42 `(1,1)→E` の別遷移で、生成例外時のCLI summaryは別caseで既存検証がある。 |
| `test_interact_enemy_presence_rejects_before_target_search`: 敵存在による拒否結果とLRS/SRS全状態の不変 | `tests.integration.test_game.IntegratedGameTests.test_interact_rejects_enemy_before_target_search`、`tests/integration/test_game.py` と `tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events` | 同じ敵存在状態で探索とSRS非呼出に加え、acceptedがfalse、LRS/SRS両状態が不変、CLIの拒否行を確認。現行はgameのreason・非呼出とmock結果の表示を分けて確認するが、この同一操作のaccepted・両状態をassertしない。 |
| `test_direction_command_moves_only_srs`: 単一E入力のCLI結果でLRS変更flagがfalse・SRS変更flagがtrue | `tests.unit.cli.test_main.CliTests.test_move_input_and_summary`、`tests/unit/cli/test_main.py` | EをparseしてCLI実行した結果の両flagを確認。gameの複数step MOVEでは同flagを確認するが、単一EのCliResultは現行対応テストが確認していない。 |
| `test_interact_candidate_order_and_consumed_no_fallback`: east/westの2 stationを正順と逆順で挿入し、両方westを選択 | `tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range`、`tests/integration/test_game.py` | 2 stationのみの正順・逆順をそれぞれ確認。現行は3 stationの正逆と2 stationの正順を確認するが、2 stationの逆順は確認しない。 |
| 同ID: 消費済cacheへのINTERACT拒否後にSRS全状態が不変 | `tests.unit.cli.test_main.CliTests.test_consumed_candidate_rejection_contains_identity`、`tests/unit/cli/test_main.py` | 実SRSエンジンを使う同操作の前後でSRS全状態を比較し、拒否行と対象IDも確認。game側の対応テストはSRSの結果をmockし、CLI側は実行するが状態不変をassertしていない。 |
| `test_generated_objects_interaction_lifecycle`: station再操作のCLI `accepted=True` とsalvage再操作の `accepted=False` | `tests.unit.cli.test_main.CliTests.test_generated_interactions_display_lifecycle`、`tests/unit/cli/test_main.py` | 同じ実sessionで再操作したCliResultのacceptedと文面を両方確認。game側にはaccepted検証があるが、CLI側では再操作時の文面だけを確認する。 |
| `test_mixed_profile_entry_observation_and_hidden_rift`: BASE/RESOURCE/NEBULAへの実EXIT後に、LRS到着位置、sector type、侵入位置・warp旗、objectと観測・visited/persistent整合を確認 | `tests.unit.cli.test_main.CliTests.test_mixed_sector_entry_hides_unknown_rift` と `tests.unit.game.test_sector_mixed.MixedSectorTests.test_mixed_profile_entry_observation_and_objects`、`tests/unit/cli/test_main.py` または `tests/integration/test_game.py` | 3種それぞれで実EXITを実行した後、旧assertionの位置・descriptor・flag・object・観測を同一遷移に対して確認する。現行CLIテストは3遷移のaccepted・HUD・未知RIFT表示、game単体テストは直接生成後の状態を確認する。 |
| `test_all_symbols_keep_profiles_with_rift_edges`: 8記号それぞれで生成SRSのdescriptorのsector_typeとrift_blocked_edgesが生成前descriptorと一致 | `tests.unit.game.test_sector.SectorTests.test_all_symbols_keep_profiles_with_rift_edges`、`tests/unit/game/test_sector.py` | 各記号のdescriptorだけでなくSRSを生成し、生成結果の2 fieldを入力descriptorと比較する。現行のmixed生成試験は一部profileのみ。 |
| `test_descriptors_follow_actual_topology_and_are_symmetric`: ingress指定時のallowed_exit_edgesが同一positionの省略時descriptorと一致 | `tests.unit.game.test_sector.SectorTests.test_descriptors_follow_actual_topology_and_are_symmetric`、`tests/unit/game/test_sector.py` | 同一位置でingress指定・省略を作成しallowed_exit_edgesを比較。現行テストは境界と隣接sector間の対称性を確認するがこの比較をしない。 |
| `test_exit_bounds_defense_rejects_even_if_warp_engine_accepts`: 境界でWARP成功を偽装した際のCLI拒否と `would leave LRS map` | `tests.integration.test_game.IntegratedGameTests.test_exit_defends_bounds_and_actual_rift_after_accepted_warp` と `tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events`、`tests/unit/cli/test_main.py` | LRS境界とSRS WARP成功偽装を使い実CLIを実行し、拒否・文面・移動先生成の非呼出を同時に検証。現行はgameの理由とmockしたCLI文面を別条件で確認する。 |
| `test_non_targets_and_distant_pickups_are_excluded`: STAR/PLANET近接、隣接cache/salvage、斜めstationの各状態でINTERACT拒否・SRS非呼出 | `tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range` と `test_no_target_rejects_without_calling_srs`、`tests/integration/test_game.py` および必要なら `tests/unit/cli/test_main.py` | 実際の5種類のobject配置で対象検索をmockせずCLI INTERACTし、accepted=falseとSRS engine非呼出を確認。現行はprivate対象検索の5条件と、検索をNoneにmockした非呼出を別々に確認する。 |
| `test_interact_rejects_out_of_range_and_full_cache`: player `(4,4)` と斜めstation `(5,5)` の実CLI拒否、表示 `SRS=(5,5)` とSRS非呼出 | `tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range`、`test_no_target_rejects_without_calling_srs` と `tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events`、`tests/unit/cli/test_main.py` | 同じ斜めstation配置で実CLIを通し、拒否・表示座標・SRS非呼出を同時にassert。対象選択、mockした検索、mockしたgame結果の表示だけでは一連の操作を検証しない。 |
| 固定観測に対応する `test_exit_rejected_without_matching_warp_flag`、`test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west`、`test_interact_rejected_without_object_or_position_change`、`test_resource_cache_interact_accepted_without_changing_lrs`、`test_station_interact_accepted_without_changing_lrs`、`test_exit_preserves_ship_state_and_generation_failure_is_atomic`: 同一CLI操作の結果と操作後LRS/SRS状態の結合 | `tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` と `tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations`、`tests/unit/cli/test_main.py` | 同じ実CLI操作の後に `session.game` のLRS/SRS状態を固定観測のafterと比較し、例外時のbefore/after不変も確認。現行はCLI結果・summaryと、別実行のgame状態を比較しているため、CLI操作後の状態変更を含む同一操作の保証にはならない。 |
| `test_exit_from_non_center_edge_warp_is_accepted`: SRS `(8,0)` からEのEXIT成功後、実状態がLRS `(2,1)`・SRS `(0,4)` | `tests.integration.test_game.IntegratedGameTests.test_exit_non_center_edge_uses_actual_open_route`、`tests/integration/test_game.py` | 同一caseでresultのafterだけでなく更新された実stateの2座標を比較する。現行はresultの座標とknown routeを比較する。 |
| `test_actual_rift_rejected_despite_unknown_or_open_route`: BASEの実RIFTでknown未設定/OPENと通常WARP拒否/成功偽装の4通りについてCLI拒否文面・両状態不変・生成非呼出 | `tests.integration.test_game.IntegratedGameTests.test_actual_rift_rejects_unknown_and_open_known_route` と `tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game`、`tests/unit/cli/test_main.py` | BASE位置 `(4,4)` の実RIFTで4通りを実行し、accepted・各文面・LRS/SRS前後状態・生成非呼出を同時に検証。game側はNORMAL位置の4通り、CLI側はBASEで文面を確認するがknown OPENとの組合せや両状態・生成非呼出を確認しない。 |

各修正では該当テストの個別実行後、`python -m unittest discover tests` と `python -m unittest discover -s tests -t .` を実行し、必要に応じて台帳の参照を更新する。

旧統合53 IDのうち、入力・assertionを照合した例: comma/空白MOVEは `test_move_input_and_summary`、LOOK/STATUS/HELPは `test_cli_owned_commands_do_not_mutate_state_or_summary`、MOVE/EXIT後のHUDは `test_last_hud_for_move_and_exit`、消費済cacheの表示は `test_consumed_resource_cache_display` で該当文面・位置を確認。#74の統合正常5例と生成例外1例は `tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations` の状態・結果と `tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries` のCLI結果・summaryで別々に比較する。同一CLI操作後の状態比較は上表の不足として区別する。これは53件すべての入力・helperを意味的に照合済みとの判断ではない。

### 表示系の追加照合

旧 `test_display` 8件、`test_display_snapshot` 2件、`test_event_format` 8件、`test_hud` 10件（計28件）の直接assert式をASTで比較し、対応先と一致した。HUDの差分はimport・共有helper参照の変更のみである。表示テストでは座標edge helperの参照先変更がある。helperの全意味同値はこの比較だけでは確定できず、維持474件全体を意味的に確認済みとはしない。

追加照合として、旧 `test_engine.py` の `filled_cells`・`make_actual_map`・`make_state` と `tests/support/lrs_state.py` の差分を確認した。処理式は `simulate` から `model` への参照先変更のみである。旧SRSの `place_object`・`reveal_positions`・`replace_cell_terrain` は対応helperとAST一致。snapshot期待文字列を返す `expected_lrs_display_snapshot` もAST一致した。これらの結果は参照先の実装・定数まで全て同一である証明ではない。

### LRS fixture modeに関する未解決候補

旧ID `test_validate_phase1_spec.Phase1SpecValidationTests.test_unsorted_rift_edge_is_rejected` は `mode='injected'` で逆順edgeを与え、`lexicographically sorted` に関する拒否を確認する。現行ID `tests.regression.test_lrs_fixture_validation.LrsFixtureValidationTests.test_unsorted_rift_edge_is_rejected` はgenerated modeである。現行loaderは両modeで同じmap validator分岐を通るため現在の動作差は確認されていないが、injected mode固有の回帰を現行テスト単独では検出しない。旧入力条件の保証を要求するか確認し、必要なら `tests/regression/test_lrs_fixture_validation.py` でinjectedの同じedge・例外診断を検証し、個別と両標準discoveryを実行する。

追加実測: 一時fixtureでinjected modeの逆順edgeを現行loaderへ与えると `lexicographically sorted` で拒否された。現在の挙動と継続的な回帰テストの有無は区別する。

## 実施範囲と限界

- 台帳の「維持」474行は旧・新の対応test methodが存在することを確認した。旧・新methodのASTから直接の `assert*` 呼出と直接の定数を機械比較し、呼出種類・直接定数の不足は2行を除き検出されなかった。2行はLRS fixture validatorの重複名・逆順edge拒否で、新テストの `assert_invalid` helperが旧 `assertRaisesRegex` と同じ診断文字列を確認している。これはassert式全体、helper、条件分岐、意味の同値性を保証する検査ではない。
- #65 の3対応表について対象7ファイルの174旧IDのケース名が表に含まれることと台帳分類（履歴76、代替95、維持2、分割1）を調査した。表内のケース名の存在は個々のassertionの移管完了を示さない。
- 統合CLIの分割・統合行を旧testと対応先のassertionで部分比較し、上記不足を特定した。test_simulateを含む他の分割・統合・代替・履歴の全assertion、3対応表と現行正本の意味的照合、上記不足以外の保証欠落の有無は未完了である。テストはこの静的監査では独立実行していない。
## #80 逆依存・参照の監査結果（削除前）

対象は `migration_80_inventory.tsv` の削除予定124行、調査時の作業tree。製品・テスト・旧資産は変更していない。

- 291基点行を `git ls-tree -r` の固定基点 `208dfb099e382e695ea1b6797b8e5c12313b6a01` および移行base `cf5169d0d173a0e66d146de2c1e16c13fbf5ada3` と照合し、両blob欄は全件一致。削除予定は124（移植元57、移植済重複47、履歴20）。全削除を支持する結論ではない。
- `src/` `tests/` `tools/` と `pyproject.toml` で旧候補直接パス、旧ルートimport、`import_module`/`__import__`、`runpy`、`exec`、`os.system`、`subprocess`、`sys.path` 等を検索。現役入口から対象への直接参照は未検出。subprocess検出は `tests/regression/test_cli_transcript_baseline.py` の新入口呼び出し。fixture glob は `tests/fixtures/srs`、runtime既定はpackage resourceを読む。任意入力/間接参照・外部利用は静的検索で証明できない。
- `load_default_contracts(root)` は指定rootの `srs/` にある4 JSONを直接読む明示入力契約（`src/galactic_exodus/srs/contracts.py`）。`tests/unit/srs/test_contracts.py::test_explicit_root_loads_copied_resources_and_rejects_mismatch` はtemp root内にコピーして明示rootを検証。旧repo rootの `srs/phase2_*.json` を削除すると「repo rootを渡す旧呼出」は失敗する。任意root用のloader契約自体と、旧repo rootの入力資源廃止という互換性影響を区別し、削除後の隔離試験と周知が必要。
- baseline108と obsolete以外のMarkdownについて、相対Markdownリンクを実パスへ解決したところ、候補124件を指すリンク0件、現時点で存在しない相対リンク0件。固定GitHub `blob/208df...` リンクの19種は該当Git tree上に存在。ただしMarkdownの単なるbacktickパスやCSV/JSONはこの検査対象外であり、リンク0は参照ゼロを意味しない。
- 現行仕様の「実装」参照として旧パスが残る。`docs/specs/display.md:29,627`、`docs/specs/srs_objects.md:23`、`docs/specs/srs_movement.md:422-423`、`docs/specs/srs_combat.md:82,581-582`、`docs/specs/srs_encounter.md:69,564,566`。旧 `experiments/galactic_exodus/srs/{engine,model,render,...}.py` 等は基点の履歴または旧配置であり、削除後も有効な現役実装パスへの参照更新が必要。ルール本文・識別子は変えない。
- 保護対象の `srs/phase2_decisions.csv` に旧候補に相当する `experiments/galactic_exodus/` パスが25出現（17種）、`srs/results/phase2_findings.csv` に8出現（8種）。CSVは歴史証拠としてbyte保持し、読者が旧TBX参照を固定基点で解決できる注記を近傍の入口に追加する必要がある。`tests/fixtures/srs/phase2_reference.json` の `spec_refs` にも旧TBXパスが2件残るが、参照先は本削除候補ではなく、同fixtureもbyte保護対象。実行時loadではなく履歴メタデータであることを区別する。
- 既存の隔離コピー実行（前回537件等）は参考であり、今回の独立再実行・全コマンドの削除前後比較・動的に構築する全パスの実行・外部利用者の調査は未実施。旧assetsを削除せず、全assertion照合/保証不足の解消後にissue #80の削除前後ゲートを再実行する必要がある。
# #80 LRS関連 122旧ID 監査作業記録

対象: test_engine 32、test_simulate 51、test_phase1_reference_fixtures 8、test_validate_phase1_spec 5、test_fuel_metrics 14、test_evaluate_policies 12。維持60、履歴59、分割2、代替1。

メソッドAST比較は注入対象・helper・前後条件の意味的同値まで機械的に証明しない。履歴はユーザー採用の旧評価器/分析CLI方針Bを条件とし、同じassertionの移植を意味しない。対象の前後設定とhelper、現役仕様との細部比較が未完のため、このリスト単独では122件の完全監査完了を主張しない。

## 各行の旧assertionと現行参照

各 `assert*` はASTから抽出したもので、with-context、fixture、helper内のassertionや呼出経路の意味的同値を自動的に保証しない。

### `test_engine.ApplyCommandTests.test_actual_map_controls_lost_fuel_detection` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_actual_map_controls_lost_fuel_detection`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(state.game_status, engine.GAME_STATUS_LOST_FUEL)`

### `test_engine.ApplyCommandTests.test_arriving_at_home_with_zero_fuel_is_a_win` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_arriving_at_home_with_zero_fuel_is_a_win`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(event.status_after, engine.GAME_STATUS_WON)`; `self.assertEqual(state.player_position, simulate.SPECIAL_H)`; `self.assertEqual(state.remaining_fuel, 0)`

### `test_engine.ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_base_arrival_while_already_full_only_increments_visit_count`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(event.result, engine.SUPPLY_RESULT_BASE_ALREADY_FULL)`; `self.assertEqual(event.supply_amount, 0)`; `self.assertEqual(state.remaining_fuel, 4)`; `self.assertEqual(state.base_visit_count, 1)`; `self.assertEqual(state.base_refuel_count, 0)`; `self.assertEqual(state.last_supply_source, engine.SupplySource(kind='R', position=(7, 7)))`

### `test_engine.ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_base_refuels_to_max_on_first_visit_and_revisit`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(first.supply_result, engine.SUPPLY_RESULT_BASE_REFUELED)`; `self.assertEqual(first.supply_source, engine.SupplySource(kind='B', position=(2, 1)))`; `self.assertEqual(first.fuel_before_supply, 2)`; `self.assertEqual(first.fuel_after_supply, 5)`; `self.assertEqual(first.supply_amount, 3)`; `self.assertEqual(second.supply_result, engine.SUPPLY_RESULT_BASE_REFUELED)`; `self.assertEqual(second.fuel_before_supply, 4)`; `self.assertEqual(second.fuel_after_supply, 5)`; `self.assertEqual(state.remaining_fuel, 5)`; `self.assertEqual(state.base_visit_count, 2)`; `self.assertEqual(state.base_refuel_count, 2)`; `self.assertEqual(state.last_supply_source, engine.SupplySource(kind='B', position=(2, 1)))`

### `test_engine.ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_invalid_out_of_bounds_and_insufficient_fuel_leave_state_unchanged`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(invalid.outcome, engine.OUTCOME_INVALID_COMMAND)`; `self.assertEqual(out_of_bounds.outcome, engine.OUTCOME_OUT_OF_BOUNDS)`; `self.assertEqual(insufficient.outcome, engine.OUTCOME_REJECTED_INSUFFICIENT_FUEL)`; `self.assertIsNone(invalid.required_fuel)`; `self.assertIsNone(out_of_bounds.required_fuel)`; `self.assertEqual(insufficient.required_fuel, 3)`; `self.assertEqual(invalid.discovered_cells, ())`; `self.assertEqual(out_of_bounds.discovered_cells, ())`; `self.assertEqual(insufficient.discovered_cells, ())`; `self.assertEqual(snapshot, (state.player_position, state.remaining_fuel, state.turn_count, state.known_cells, state.known_routes))`

### `test_engine.ApplyCommandTests.test_last_supply_source_survives_later_movement` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_last_supply_source_survives_later_movement`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(state.last_supply_source, engine.SupplySource(kind='R', position=(2, 1)))`

### `test_engine.ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_move_consumes_destination_terrain_cost_and_discovers_cell`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(event.outcome, engine.OUTCOME_MOVED)`; `self.assertEqual(event.fuel_spent, 3)`; `self.assertEqual(event.discovered_cells, (engine.DiscoveredCell(position=(3, 1), symbol='.'), engine.DiscoveredCell(position=(3, 2), symbol='.')))`; `self.assertEqual(state.player_position, (2, 1))`; `self.assertEqual(state.remaining_fuel, 7)`; `self.assertEqual(state.turn_count, 1)`; `self.assertEqual(state.known_routes[simulate.normalize_edge((1, 1), (2, 1))], engine.ROUTE_OPEN)`; `self.assertEqual(state.known_cells[2, 1], 'A')`

### `test_engine.ApplyCommandTests.test_move_reveals_centered_three_by_three_without_losing_known_cells` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_move_reveals_centered_three_by_three_without_losing_known_cells`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(event.outcome, engine.OUTCOME_MOVED)`; `self.assertEqual(event.discovered_cells, (engine.DiscoveredCell(position=(1, 3), symbol='.'), engine.DiscoveredCell(position=(2, 3), symbol='.'), engine.DiscoveredCell(position=(3, 1), symbol='A'), engine.DiscoveredCell(position=(3, 2), symbol='R'), engine.DiscoveredCell(position=(3, 3), symbol='.')))`; `self.assertEqual(state.known_cells[1, 1], 'S')`; `self.assertEqual(state.known_cells[3, 2], 'R')`; `self.assertEqual(state.known_cells[3, 1], 'A')`

### `test_engine.ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_resource_supply_can_apply_after_arriving_with_zero_fuel`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(event.supply_result, engine.SUPPLY_RESULT_RESOURCE_REFUELED)`; `self.assertEqual(event.supply_source, engine.SupplySource(kind='R', position=(2, 1)))`; `self.assertEqual(state.remaining_fuel, 5)`; `self.assertEqual(state.used_resource_positions, {(2, 1)})`; `self.assertEqual(state.resource_visit_count, 1)`; `self.assertEqual(state.resource_refuel_count, 1)`

### `test_engine.ApplyCommandTests.test_resource_supply_is_capped_by_max_fuel` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_resource_supply_is_capped_by_max_fuel`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(event.supply_result, engine.SUPPLY_RESULT_RESOURCE_REFUELED)`; `self.assertEqual(event.supply_amount, 3)`; `self.assertEqual(event.fuel_before_supply, 13)`; `self.assertEqual(event.fuel_after_supply, 16)`; `self.assertEqual(state.remaining_fuel, 16)`

### `test_engine.ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_unknown_rift_consumes_one_fuel_and_known_rift_retry_is_rejected`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(first.outcome, engine.OUTCOME_BLOCKED_UNKNOWN_RIFT)`; `self.assertTrue(first.discovered_rift)`; `self.assertEqual(first.fuel_after, 2)`; `self.assertIsNone(first.required_fuel)`; `self.assertEqual(first.turn, 1)`; `self.assertEqual(first.discovered_cells, ())`; `self.assertEqual(second.outcome, engine.OUTCOME_REJECTED_KNOWN_RIFT)`; `self.assertEqual(second.fuel_after, 2)`; `self.assertIsNone(second.required_fuel)`; `self.assertEqual(second.turn, 1)`; `self.assertEqual(second.discovered_cells, ())`; `self.assertEqual(state.rift_attempt_count, 1)`

### `test_engine.ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_unused_resource_is_not_consumed_when_arriving_already_full`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(event.result, engine.SUPPLY_RESULT_RESOURCE_ALREADY_FULL)`; `self.assertEqual(event.supply_amount, 0)`; `self.assertEqual(state.used_resource_positions, set())`; `self.assertEqual(state.resource_visit_count, 1)`; `self.assertEqual(state.resource_refuel_count, 0)`; `self.assertEqual(state.last_supply_source, engine.SupplySource(kind='B', position=(4, 4)))`

### `test_engine.ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling` — 維持
- 現行参照: `tests.unit.lrs.test_engine.ApplyCommandTests.test_used_resource_can_be_revisited_without_refueling`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(first.supply_result, engine.SUPPLY_RESULT_RESOURCE_REFUELED)`; `self.assertEqual(second.supply_result, engine.SUPPLY_RESULT_RESOURCE_ALREADY_USED)`; `self.assertEqual(second.supply_amount, 0)`; `self.assertEqual(state.used_resource_positions, {(2, 1)})`; `self.assertEqual(state.resource_visit_count, 2)`; `self.assertEqual(state.resource_refuel_count, 1)`

### `test_engine.CreateGameTests.test_create_game_from_actual_map_reveals_start_neighborhood_and_goal` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_create_game_from_actual_map_reveals_start_neighborhood_and_goal`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(state.known_cells, {(1, 1): 'S', (1, 2): '.', (2, 1): '.', (2, 2): '.', (8, 8): 'H'})`; `self.assertEqual(state.requested_seed, 10)`; `self.assertEqual(state.effective_seed, 12)`; `self.assertEqual(state.reroll_count, 2)`

### `test_engine.CreateGameTests.test_create_game_preserves_seed_compatibility_for_first_reachable_candidate` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_create_game_preserves_seed_compatibility_for_first_reachable_candidate`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(state.actual_map.cells, simulate.generate_map(state.effective_seed, 3, 0.1).cells)`; `self.assertEqual(state.actual_map.rift_edges, simulate.generate_map(state.effective_seed, 3, 0.1).rift_edges)`; `self.assertEqual(state.effective_seed, seed + state.reroll_count)`; `self.assertGreaterEqual(state.reroll_count, 0)`; `self.assertLess(state.reroll_count, engine.MAX_GENERATION_ATTEMPTS)`

### `test_engine.CreateGameTests.test_create_game_reveals_start_neighborhood_and_home` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_create_game_reveals_start_neighborhood_and_home`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(state.player_position, simulate.SPECIAL_S)`; `self.assertEqual(state.known_cells, {(1, 1): 'S', (1, 2): '.', (2, 1): '.', (2, 2): '.', simulate.SPECIAL_H: 'H'})`; `self.assertEqual(state.visited_cells, {simulate.SPECIAL_S})`; `self.assertEqual(state.known_routes, {})`; `self.assertEqual(state.turn_count, 0)`; `self.assertEqual(state.remaining_fuel, engine.DEFAULT_SETTINGS.initial_fuel)`; `self.assertEqual(state.path, [simulate.SPECIAL_S])`

### `test_engine.CreateGameTests.test_create_playable_map_rerolls_until_reachable_candidate` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_create_playable_map_rerolls_until_reachable_candidate`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(galactic_map.seed, 12)`; `self.assertEqual(effective_seed, 12)`; `self.assertEqual(reroll_count, 2)`

### `test_engine.CreateGameTests.test_create_playable_map_uses_injected_generation_dependencies` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_create_playable_map_uses_injected_generation_dependencies`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(galactic_map, generated)`; `self.assertEqual(effective_seed, 10)`; `self.assertEqual(reroll_count, 0)`

### `test_engine.CreateGameTests.test_exhausted_generation_attempts_raise_generation_error` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_exhausted_generation_attempts_raise_generation_error`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(ctx.exception.reason, 'NO_REACHABLE_MAP')`; `self.assertEqual(ctx.exception.attempts, engine.MAX_GENERATION_ATTEMPTS)`; `self.assertEqual(ctx.exception.last_candidate_seed, 100)`; `self.assertRaises(engine.GenerationError)`

### `test_engine.CreateGameTests.test_game_settings_rejects_initial_fuel_above_max_fuel` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_game_settings_rejects_initial_fuel_above_max_fuel`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'initial-fuel must be less than or equal to max-fuel')`

### `test_engine.CreateGameTests.test_seed_overflow_raises_explicit_generation_error` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_seed_overflow_raises_explicit_generation_error`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(ctx.exception.reason, 'SEED_OVERFLOW')`; `self.assertEqual(ctx.exception.requested_seed, engine.MAX_INT64)`; `self.assertEqual(ctx.exception.attempts, 2)`; `self.assertEqual(ctx.exception.last_candidate_seed, engine.MAX_INT64)`; `self.assertRaises(engine.GenerationError)`

### `test_engine.CreateGameTests.test_validate_actual_map_rejects_mismatched_base_metadata` — 維持
- 現行参照: `tests.unit.lrs.test_engine.CreateGameTests.test_validate_actual_map_rejects_mismatched_base_metadata`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertRaisesRegex(ValueError, "base_position cell must be 'B'")`

### `test_engine.RunCommandsTests.test_game_log_schema_and_summary_are_stable` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_game_log_schema_and_summary_are_stable`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(list(payload.keys()), ['schema_version', 'settings', 'requested_seed', 'effective_seed', 'reroll_count', 'initial_state', 'events', 'final_summary', 'generation_error'])`; `self.assertEqual(payload['schema_version'], 3)`; `self.assertIn('outcome', payload['final_summary'])`; `self.assertIn('path', payload['final_summary'])`; `self.assertIn('last_supply_source', payload['final_summary'])`; `self.assertIn('used_resource_positions', payload['final_summary'])`; `self.assertIn('supply_source', payload['events'][0])`; `self.assertIn('supply_result', payload['events'][0])`; `self.assertIn('fuel_before_supply', payload['events'][0])`; `self.assertIn('fuel_after_supply', payload['events'][0])`; `self.assertIn('supply_amount', payload['events'][0])`; `self.assertIn('required_fuel', payload['events'][0])`; `self.assertIn('discovered_cells', payload['events'][0])`

### `test_engine.RunCommandsTests.test_game_log_serializes_all_discovered_cells_in_deterministic_order` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_game_log_serializes_all_discovered_cells_in_deterministic_order`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(payload['events'][0]['discovered_cells'], [{'position': {'x': 3, 'y': 1}, 'symbol': '.'}, {'position': {'x': 3, 'y': 2}, 'symbol': '.'}])`

### `test_engine.RunCommandsTests.test_game_log_serializes_structured_generation_error` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_game_log_serializes_structured_generation_error`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(payload['generation_error'], {'kind': 'GENERATION_ERROR', 'requested_seed': 7, 'attempts': 2, 'last_candidate_seed': 7, 'reason': 'SEED_OVERFLOW', 'message': 'overflow'})`

### `test_engine.RunCommandsTests.test_game_log_serializes_structured_last_supply_source` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_game_log_serializes_structured_last_supply_source`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(payload['events'][0]['supply_source'], {'kind': 'B', 'position': {'x': 2, 'y': 1}})`; `self.assertEqual(payload['final_summary']['last_supply_source'], {'kind': 'B', 'position': {'x': 2, 'y': 1}})`

### `test_engine.RunCommandsTests.test_run_commands_aborts_on_turn_limit` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_run_commands_aborts_on_turn_limit`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(log.final_summary.outcome, engine.FINAL_OUTCOME_ABORTED_TURN_LIMIT)`; `self.assertEqual(log.final_summary.turn_count, 1)`

### `test_engine.RunCommandsTests.test_run_commands_aborts_when_commands_run_out` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_run_commands_aborts_when_commands_run_out`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(log.final_summary.outcome, engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)`; `self.assertEqual(log.events, ())`; `self.assertIsNone(log.generation_error)`

### `test_engine.RunCommandsTests.test_run_commands_is_deterministic_for_same_seed_and_commands` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_run_commands_is_deterministic_for_same_seed_and_commands`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(first.to_dict(), second.to_dict())`; `self.assertEqual(first.to_json(), second.to_json())`

### `test_engine.RunCommandsTests.test_run_commands_reports_generation_error_separately` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_run_commands_reports_generation_error_separately`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertIsNone(log.final_summary)`; `self.assertEqual(log.generation_error.kind, 'GENERATION_ERROR')`; `self.assertEqual(log.generation_error.reason, 'NO_REACHABLE_MAP')`; `self.assertEqual(log.generation_error.requested_seed, 99)`; `self.assertEqual(log.generation_error.attempts, 100)`; `self.assertEqual(log.generation_error.last_candidate_seed, 198)`

### `test_engine.RunCommandsTests.test_run_state_commands_preserves_existing_state_metadata` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_run_state_commands_preserves_existing_state_metadata`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(log.requested_seed, 5)`; `self.assertEqual(log.effective_seed, 7)`; `self.assertEqual(log.reroll_count, 2)`; `self.assertEqual(log.events[0].turn, 1)`

### `test_engine.RunCommandsTests.test_supply_helpers_cover_all_supply_results` — 維持
- 現行参照: `tests.unit.lrs.test_engine.RunCommandsTests.test_supply_helpers_cover_all_supply_results`
- 台帳理由: LRS状態・操作・ログ契約を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(engine.apply_base_supply(base_full_state, (2, 1)).result, engine.SUPPLY_RESULT_BASE_ALREADY_FULL)`; `self.assertEqual(engine.apply_resource_supply(resource_full_state, (3, 1)).result, engine.SUPPLY_RESULT_RESOURCE_ALREADY_FULL)`; `self.assertEqual(engine.apply_resource_supply(resource_used_state, (3, 1)).result, engine.SUPPLY_RESULT_RESOURCE_ALREADY_USED)`

### `test_evaluate_policies.EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_no_candidate_action_exists` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(run.outcome, engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)`; `self.assertEqual(run.turn_count, 0)`

### `test_evaluate_policies.EvaluatePolicyRunTests.test_evaluate_policy_run_aborts_when_policy_repeats_non_progressing_move` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(run.outcome, engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)`; `self.assertEqual(run.turn_count, 0)`

### `test_evaluate_policies.EvaluatePolicyRunTests.test_evaluate_policy_run_continues_after_unknown_rift_changes_state` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertNotEqual(run.outcome, engine.FINAL_OUTCOME_ABORTED_NO_POLICY_ACTION)`; `self.assertGreater(run.turn_count, 0)`

### `test_evaluate_policies.EvaluatePolicyRunTests.test_evaluate_policy_run_reports_generation_error_with_blank_numeric_fields` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(run.outcome, 'GENERATION_ERROR')`; `self.assertEqual(run.to_csv_row()['effective_seed'], '')`; `self.assertEqual(run.to_csv_row()['turn_count'], '')`

### `test_evaluate_policies.MainTests.test_main_writes_sorted_csv_and_summary` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(exit_code, 0)`; `self.assertEqual(rows[0]['policy'], evaluate_policies.POLICY_GOAL_GREEDY)`; `self.assertEqual(rows[1]['policy'], evaluate_policies.POLICY_SUPPLY_AWARE)`; `self.assertEqual(payload['schema_version'], 3)`

### `test_evaluate_policies.PolicySelectionTests.test_goal_greedy_can_choose_known_high_cost_cell_when_it_is_closest` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(evaluate_policies.choose_goal_greedy_action(view), 'E')`

### `test_evaluate_policies.PolicySelectionTests.test_goal_greedy_prefers_direction_order_on_equal_goal_distance` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(evaluate_policies.choose_goal_greedy_action(view), 'N')`

### `test_evaluate_policies.PolicySelectionTests.test_goal_greedy_skips_out_of_bounds_and_known_rifts` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(evaluate_policies.choose_goal_greedy_action(view), 'E')`

### `test_evaluate_policies.PolicySelectionTests.test_supply_aware_ignores_used_resource_and_falls_back_to_goal_greedy` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(evaluate_policies.choose_supply_aware_action(view), 'N')`

### `test_evaluate_policies.PolicySelectionTests.test_supply_aware_targets_known_supply_when_fuel_is_low` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(evaluate_policies.choose_supply_aware_action(view), 'N')`

### `test_evaluate_policies.SummaryTests.test_summarize_policy_runs_computes_required_metrics` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(summary['total_runs'], 4)`; `self.assertEqual(summary['win_count'], 1)`; `self.assertEqual(summary['generation_error_count'], 1)`; `self.assertEqual(summary['turn_count_sample_count'], 3)`; `self.assertEqual(summary['turn_count_p90'], 30)`; `self.assertEqual(summary['win_remaining_fuel_median'], 3)`; `self.assertEqual(summary['base_visit_run_count'], 2)`; `self.assertEqual(summary['base_refuel_run_count'], 2)`; `self.assertEqual(summary['multiple_base_refuel_run_count'], 1)`; `self.assertEqual(summary['resource_visit_run_count'], 2)`; `self.assertEqual(summary['resource_refuel_run_count'], 1)`; `self.assertEqual(summary['no_supply_win_count'], 1)`; `self.assertEqual(summary['rift_attempt_run_count'], 2)`; `self.assertEqual(summary['rift_attempt_count_distribution'], {'0': 1, '1': 1, '2': 1})`; `self.assertEqual(summary['reroll_count_distribution'], {'0': 2, '1': 1})`; `self.assertEqual(summary['max_reroll_count'], 1)`

### `test_evaluate_policies.SummaryTests.test_summary_document_preserves_policy_order` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(list(payload['policies'].keys()), list(evaluate_policies.POLICY_ORDER))`; `self.assertEqual(payload['schema_version'], 3)`

### `test_fuel_metrics.CollectionAndCsvTests.test_build_reproduction_command_preserves_low_initial_candidates` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertIn('--initial-fuels 14,16,18,20,22,24', command)`; `self.assertIn('--base-supplies 8,10,12', command)`; `self.assertIn('--resource-counts 0,1,3', command)`

### `test_fuel_metrics.CollectionAndCsvTests.test_csv_columns_and_row_order_are_deterministic` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(list(rows[0].keys())[:5], ['rift_density', 'resource_count', 'initial_fuel', 'base_supply', 'resource_supply'])`; `self.assertEqual(rows[0]['resource_count'], '0')`; `self.assertEqual(rows[1]['resource_count'], '1')`; `self.assertEqual(rows[1]['any_feasible_ratio_delta_vs_r0'], '0.5')`

### `test_fuel_metrics.CollectionAndCsvTests.test_format_markdown_report_includes_comparison_sections` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertIn('## Initial Fuel Comparison', report)`; `self.assertIn('## Base Supply Comparison', report)`; `self.assertIn('## Resource Count Comparison', report)`; `self.assertIn('| initial | direct | any | still |', report)`

### `test_fuel_metrics.CollectionAndCsvTests.test_resource_count_zero_produces_stable_resource_metrics` — 代替
- 現行参照: `tests.unit.lrs.test_generate.LrsGenerationTests.test_zero_resource_count_generates_no_resource_cells`
- 台帳理由: 旧分析値は履歴、現役resource_count=0生成は別契約として検証。migration_lrs_coverage.md参照。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(len(collected[configuration]), 3)`; `self.assertTrue(all((not entry.fuel_feasible_via_resource for entry in collected[configuration])))`; `self.assertTrue(all((entry.best_cost_via_resource is None for entry in collected[configuration])))`

### `test_fuel_metrics.ConfigurationTests.test_build_configurations_deduplicates_and_sorts` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(len(configurations), 16)`; `self.assertEqual(configurations[0], fuel_metrics.FuelMetricConfiguration(rift_density=0.1, resource_count=0, initial_fuel=24, base_supply=8, resource_supply=5))`; `self.assertEqual(configurations[-1], fuel_metrics.FuelMetricConfiguration(rift_density=0.15, resource_count=3, initial_fuel=30, base_supply=12, resource_supply=5))`

### `test_fuel_metrics.ConfigurationTests.test_build_configurations_for_low_initial_run_has_108_items` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(len(configurations), 108)`

### `test_fuel_metrics.DerivedMetricTests.test_rescue_flags_cover_all_non_direct_combinations` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertTrue(direct_metric.fuel_feasible_any)`; `self.assertFalse(direct_metric.rescued_by_base)`; `self.assertTrue(base_only_metric.rescued_by_base)`; `self.assertTrue(base_only_metric.base_only_rescue)`; `self.assertTrue(resource_only_metric.rescued_by_resource)`; `self.assertTrue(resource_only_metric.resource_only_rescue)`; `self.assertTrue(both_metric.rescued_by_base)`; `self.assertTrue(both_metric.rescued_by_resource)`; `self.assertTrue(both_metric.both_supply_options)`; `self.assertTrue(none_metric.still_infeasible)`

### `test_fuel_metrics.ParseTests.test_parse_csv_lists_and_seed_range` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(fuel_metrics.parse_csv_ints('initial-fuels', '24, 27,30'), [24, 27, 30])`; `self.assertEqual(fuel_metrics.parse_csv_floats('rift-density', '0.10,0.15'), [0.1, 0.15])`; `self.assertEqual(list(fuel_metrics.seed_range(5, 3)), [5, 6, 7])`

### `test_fuel_metrics.ParseTests.test_parse_csv_rejects_empty_items` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'no empty items')`

### `test_fuel_metrics.SummaryTests.test_build_initial_fuel_deltas_uses_adjacent_sorted_initial_fuels` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertIsNone(deltas[0].direct_feasible_ratio_delta)`; `self.assertAlmostEqual(deltas[1].direct_feasible_ratio_delta, 0.25)`; `self.assertAlmostEqual(deltas[1].any_feasible_ratio_delta, 0.15)`; `self.assertAlmostEqual(deltas[1].still_infeasible_ratio_delta, -0.15)`; `self.assertAlmostEqual(deltas[1].rescued_by_base_ratio_delta, -0.1)`; `self.assertAlmostEqual(deltas[1].rescued_by_resource_ratio_delta, 0.05)`

### `test_fuel_metrics.SummaryTests.test_conditional_ratios_are_none_when_denominators_are_zero` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertIsNone(summary.base_rescue_rate_among_direct_failures)`; `self.assertIsNone(summary.resource_rescue_rate_among_direct_failures)`; `self.assertIsNone(summary.any_rescue_rate_among_direct_failures)`; `self.assertIsNone(summary.base_only_share_among_rescued)`

### `test_fuel_metrics.SummaryTests.test_summarize_configurations_computes_delta_vs_resource_zero` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual([summary.configuration.resource_count for summary in summaries], [0, 1])`; `self.assertAlmostEqual(summaries[0].any_feasible_ratio_delta_vs_r0, 0.0)`; `self.assertAlmostEqual(summaries[1].any_feasible_ratio_delta_vs_r0, 0.5)`; `self.assertAlmostEqual(summaries[1].still_infeasible_ratio_delta_vs_r0, -0.5)`

### `test_fuel_metrics.SummaryTests.test_summarize_configurations_requires_resource_zero_baseline` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'include 0')`

### `test_fuel_metrics.SummaryTests.test_summary_counts_ratios_and_distributions` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧評価器・集計・分析出力。現役保証と担当先の個別対応はmigration_lrs_coverage.md参照。旧出力との同等性は主張しない。
- 旧直接assertion: `self.assertEqual(summary.direct_feasible_count, 1)`; `self.assertEqual(summary.via_base_feasible_count, 2)`; `self.assertEqual(summary.via_resource_feasible_count, 1)`; `self.assertEqual(summary.any_feasible_count, 3)`; `self.assertEqual(summary.still_infeasible_count, 1)`; `self.assertEqual(summary.rescued_by_base_count, 1)`; `self.assertEqual(summary.rescued_by_resource_count, 1)`; `self.assertEqual(summary.base_only_rescue_count, 1)`; `self.assertEqual(summary.resource_only_rescue_count, 1)`; `self.assertEqual(summary.both_supply_options_count, 0)`; `self.assertAlmostEqual(summary.base_rescue_rate_among_direct_failures, 1 / 3)`; `self.assertAlmostEqual(summary.any_rescue_rate_among_direct_failures, 2 / 3)`; `self.assertAlmostEqual(summary.base_only_share_among_rescued, 0.5)`; `self.assertEqual(summary.remaining_fuel_at_goal_stats.sample_count, 3)`; `self.assertEqual(summary.remaining_fuel_at_goal_stats.excluded_count, 1)`; `self.assertEqual(summary.remaining_fuel_at_goal_stats.p90_value, 3)`; `self.assertEqual(summary.required_supply_stats.median_value, 2)`; `self.assertEqual(summary.best_cost_via_resource_stats.p90_value, 12)`

### `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_all_twelve_fixtures_replay_successfully` — 維持
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_all_twelve_fixtures_replay_successfully`
- 台帳理由: fixture schema・replay・拒否時契約を移管。実行結果はPR検証を参照。
- 旧直接assertion: 直接assertなし（例外または処理実行を含む。本文・helperを確認要）

### `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_expected_turn_mismatch_reports_fixture_name_and_path` — 維持
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_expected_turn_mismatch_reports_fixture_name_and_path`
- 台帳理由: fixture schema・replay・拒否時契約を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertRaisesRegex(AssertionError, 'normal_terrain_move: \\$\\.expected_turns\\[0\\]\\.fuel_after')`

### `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_fixed_start_goal_zero_fuel_arrival_fixture_wins` — 維持
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_fixed_start_goal_zero_fuel_arrival_fixture_wins`
- 台帳理由: fixture schema・replay・拒否時契約を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertEqual(log.final_summary.outcome, 'WON')`; `self.assertEqual(log.final_summary.remaining_fuel, 0)`

### `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_fixture_schema_mismatch_is_rejected` — 維持
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_fixture_schema_mismatch_is_rejected`
- 台帳理由: fixture schema・replay・拒否時契約を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertRaises(validate_phase1_spec.ValidationError)`

### `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_generated_actual_map_mismatch_is_rejected` — 維持
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_generated_actual_map_mismatch_is_rejected`
- 台帳理由: fixture schema・replay・拒否時契約を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertRaisesRegex(AssertionError, 'no_reroll_initial_board: \\$\\.initial_actual_map')`

### `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_generation_error_fixture_replays_with_injected_generation_path` — 維持
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_generation_error_fixture_replays_with_injected_generation_path`
- 台帳理由: fixture schema・replay・拒否時契約を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertIsNotNone(log.generation_error)`; `self.assertEqual(log.generation_error.reason, 'SEED_OVERFLOW')`

### `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_invalid_actual_map_is_rejected` — 維持
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_invalid_actual_map_is_rejected`
- 台帳理由: fixture schema・replay・拒否時契約を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'normal_terrain_move: .*base_position')`

### `test_phase1_reference_fixtures.Phase1ReferenceReplayTests.test_positive_remaining_fuel_without_payable_actual_move_is_lost_fuel` — 維持
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_positive_remaining_fuel_without_payable_actual_move_is_lost_fuel`
- 台帳理由: fixture schema・replay・拒否時契約を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertEqual(log.final_summary.outcome, 'LOST_FUEL')`; `self.assertGreater(log.final_summary.remaining_fuel, 0)`

### `test_simulate.AnalysisAndOutputTests.test_analyze_paths_marks_base_as_mandatory_when_home_is_only_reachable_via_base` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertTrue(analysis.reachable)`; `self.assertEqual(analysis.best_cost_via_base, analysis.cost_to_base + analysis.cost_base_to_goal)`; `self.assertIsNone(analysis.best_cost_without_base)`; `self.assertIsNone(analysis.base_route_advantage_raw)`; `self.assertTrue(analysis.base_is_mandatory)`; `self.assertEqual(simulate.classify_verdict(analysis), 'REJECT_BASE_MANDATORY')`

### `test_simulate.AnalysisAndOutputTests.test_analyze_paths_rejects_too_hard_when_any_required_route_is_unreachable` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertFalse(analysis.reachable)`; `self.assertIsNone(analysis.best_cost)`; `self.assertIsNone(analysis.cost_to_base)`; `self.assertEqual(analysis.cost_base_to_goal, 13)`; `self.assertEqual(simulate.classify_verdict(analysis), 'REJECT_TOO_HARD')`

### `test_simulate.AnalysisAndOutputTests.test_analyze_paths_reports_consistent_costs` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertTrue(analysis.reachable)`; `self.assertEqual(analysis.best_cost, 16)`; `self.assertEqual(analysis.best_path_length, 14)`; `self.assertEqual(analysis.cost_to_base, 7)`; `self.assertEqual(analysis.cost_base_to_goal, 9)`; `self.assertEqual(analysis.best_cost_via_base, 16)`; `self.assertEqual(analysis.best_cost_via_base, analysis.cost_to_base + analysis.cost_base_to_goal)`; `self.assertEqual(analysis.best_cost_without_base, 16)`; `self.assertEqual(analysis.base_route_advantage_raw, 0)`; `self.assertFalse(analysis.base_is_mandatory)`; `self.assertEqual(simulate.classify_verdict(analysis), 'ACCEPT')`

### `test_simulate.AnalysisAndOutputTests.test_cost_contributions_are_zero_on_plain_map_without_rifts` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis, simulate.CostContributionAnalysis(plain_cost=14, terrain_only_cost=14, full_cost=14, terrain_extra_cost=0, rift_detour_cost=0))`

### `test_simulate.AnalysisAndOutputTests.test_cost_contributions_keep_plain_and_terrain_costs_when_full_route_is_unreachable` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis.plain_cost, 14)`; `self.assertEqual(analysis.terrain_only_cost, 14)`; `self.assertIsNone(analysis.full_cost)`; `self.assertEqual(analysis.terrain_extra_cost, 0)`; `self.assertIsNone(analysis.rift_detour_cost)`

### `test_simulate.AnalysisAndOutputTests.test_cost_contributions_report_positive_rift_detour_cost` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis.plain_cost, 14)`; `self.assertEqual(analysis.terrain_only_cost, 14)`; `self.assertEqual(analysis.full_cost, 16)`; `self.assertEqual(analysis.terrain_extra_cost, 0)`; `self.assertEqual(analysis.rift_detour_cost, 2)`

### `test_simulate.AnalysisAndOutputTests.test_cost_contributions_report_positive_terrain_extra_cost` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis.plain_cost, 14)`; `self.assertEqual(analysis.terrain_only_cost, 16)`; `self.assertEqual(analysis.full_cost, 16)`; `self.assertEqual(analysis.terrain_extra_cost, 2)`; `self.assertEqual(analysis.rift_detour_cost, 0)`

### `test_simulate.AnalysisAndOutputTests.test_cost_contributions_report_zero_rift_detour_when_rifts_do_not_change_best_cost` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis.full_cost, 14)`; `self.assertEqual(analysis.rift_detour_cost, 0)`

### `test_simulate.AnalysisAndOutputTests.test_format_output_marks_mandatory_base_with_yes` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertIn('  base_is_mandatory: yes', output)`; `self.assertIn('  verdict: REJECT_BASE_MANDATORY', output)`

### `test_simulate.AnalysisAndOutputTests.test_format_output_reports_fuel_sections_for_custom_parameters` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertIn('  initial_fuel: 1', output)`; `self.assertIn('  base_supply: 13', output)`; `self.assertIn('  resource_supply: 5', output)`; `self.assertIn('  fuel_feasible_direct: no', output)`; `self.assertIn('  fuel_feasible_via_base: yes', output)`; `self.assertIn('  fuel_feasible_via_resource: no', output)`; `self.assertIn('  remaining_fuel_direct: N/A', output)`; `self.assertIn('  remaining_fuel_via_base: 0', output)`; `self.assertIn('  remaining_fuel_via_resource: N/A', output)`; `self.assertIn('  remaining_fuel_at_goal: 0', output)`; `self.assertIn('  required_supply: 13', output)`; `self.assertIn('  best_cost_via_resource: N/A', output)`; `self.assertIn('  best_resource_position: N/A', output)`

### `test_simulate.AnalysisAndOutputTests.test_format_output_uses_na_for_unreachable_segments` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertIn('  S_to_H_cost: N/A', output)`; `self.assertIn('  S_to_H_steps: N/A', output)`; `self.assertIn('  S_to_B_cost: N/A', output)`; `self.assertIn('  B_to_H_cost: N/A', output)`; `self.assertIn('  S_to_H_via_B_cost: N/A', output)`; `self.assertIn('  S_to_H_without_B_cost: N/A', output)`; `self.assertIn('  base_route_advantage_raw: N/A', output)`; `self.assertIn('  base_is_mandatory: no', output)`; `self.assertIn('  plain_cost: 14', output)`; `self.assertIn('  terrain_only_cost: 14', output)`; `self.assertIn('  full_cost: N/A', output)`; `self.assertIn('  terrain_extra_cost: 0', output)`; `self.assertIn('  rift_detour_cost: N/A', output)`; `self.assertIn('  verdict: REJECT_TOO_HARD', output)`

### `test_simulate.AnalysisAndOutputTests.test_format_output_uses_required_sections_and_accept_verdict` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertIn('MAP ID\n', output)`; `self.assertIn('\nOBJECTS\n', output)`; `self.assertIn('\nPARAMETERS\n', output)`; `self.assertIn('\nFUEL PARAMETERS\n', output)`; `self.assertIn('\nFUEL ANALYSIS\n', output)`; `self.assertIn('\nMAP\n', output)`; `self.assertIn('\nCOSTS\n', output)`; `self.assertIn('\nCOST CONTRIBUTIONS\n', output)`; `self.assertIn('\nVERDICT\n', output)`; `self.assertIn('  map_id: seed-42-rift-0.10-res-3', output)`; `self.assertIn('  B: (4,4)', output)`; `self.assertIn('  rift_density: 0.10', output)`; `self.assertIn('  initial_fuel: 16', output)`; `self.assertIn('  base_supply: 8', output)`; `self.assertIn('  resource_supply: 5', output)`; `self.assertIn('  fuel_feasible_direct: yes', output)`; `self.assertIn('  fuel_feasible_via_base: yes', output)`; `self.assertIn('  fuel_feasible_via_resource: yes', output)`; `self.assertIn('  S_to_H_cost: 16', output)`; `self.assertIn('  S_to_H_steps: 14', output)`; `self.assertIn('  S_to_B_cost: 7', output)`; `self.assertIn('  B_to_H_cost: 9', output)`; `self.assertIn('  S_to_H_via_B_cost: 16', output)`; `self.assertIn('  S_to_H_without_B_cost: 16', output)`; `self.assertIn('  base_is_mandatory: no', output)`; `self.assertIn('  plain_cost: 14', output)`; `self.assertIn('  terrain_only_cost: 15', output)`; `self.assertIn('  full_cost: 16', output)`; `self.assertIn('  terrain_extra_cost: 1', output)`; `self.assertIn('  rift_detour_cost: 1', output)`; `self.assertIn('  verdict: ACCEPT', output)`; `self.assertIn('  priority_1: REJECT_TOO_HARD', output)`; `self.assertIn('  priority_2: REJECT_BASE_MANDATORY', output)`; `self.assertIn('  priority_3: ACCEPT', output)`; `self.assertIn('  note: ACCEPT is a minimal candidate verdict, not a final fun/balance judgment.', output)`

### `test_simulate.AnalysisAndOutputTests.test_seed_42_cost_contributions_are_stable` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析・評価・表示出力。現役の生成・経路保証はtest_generate/test_topologyで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis, simulate.CostContributionAnalysis(plain_cost=14, terrain_only_cost=15, full_cost=16, terrain_extra_cost=1, rift_detour_cost=1))`

### `test_simulate.AnalysisAndOutputTests.test_seed_42_map_generation_is_unchanged` — 分割
- 現行参照: `tests.unit.lrs.test_generate.LrsGenerationTests.test_seed_42_map_generation_is_unchanged; tests.unit.cli.test_lrs_display_snapshot.DisplaySnapshotTests.test_lrs_display_snapshot_matches_1076_baseline`
- 台帳理由: 生成結果を移管。旧render_map文字列は履歴、現役表示snapshotを#79で移植。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(galactic_map.b_position, (4, 4))`; `self.assertEqual(galactic_map.r_positions, [(5, 7), (3, 3), (3, 1)])`; `self.assertEqual(galactic_map.rift_density, 0.1)`; `self.assertEqual(len(galactic_map.rift_edges), 11)`; `self.assertEqual(simulate.render_map(galactic_map.cells), '\n'.join(['. . @ N . . N H', '. N N N R N . .', 'N @ A A . . A .', '. . N A . . . N', '. . . B . . . @', 'A N R . . . N .', '. N . N N . . .', 'S . R N . . . .']))`

### `test_simulate.CliDefaultsTests.test_parse_args_preserves_explicit_argument_values` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析CLI・評価コマンドの出力。製品CLI起動・引数・終了は#79で別途検証。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(args.seed, 99)`; `self.assertEqual(args.resource_count, 1)`; `self.assertEqual(args.rift_density, 0.15)`; `self.assertEqual(args.initial_fuel, 24)`; `self.assertEqual(args.base_supply, 10)`; `self.assertEqual(args.resource_supply, 6)`

### `test_simulate.CliDefaultsTests.test_parse_args_uses_phase1_default_recommendations` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析CLI・評価コマンドの出力。製品CLI起動・引数・終了は#79で別途検証。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(args.resource_count, 3)`; `self.assertEqual(args.rift_density, 0.1)`; `self.assertEqual(args.initial_fuel, 16)`; `self.assertEqual(args.base_supply, 8)`; `self.assertEqual(args.resource_supply, 5)`

### `test_simulate.FuelAnalysisTests.test_base_route_can_resupply_after_arriving_with_zero_fuel` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertFalse(analysis.fuel_feasible_direct)`; `self.assertTrue(analysis.fuel_feasible_via_base)`; `self.assertEqual(analysis.remaining_fuel_via_base, 0)`; `self.assertEqual(analysis.remaining_fuel_at_goal, 0)`; `self.assertEqual(analysis.required_supply, 13)`

### `test_simulate.FuelAnalysisTests.test_base_route_fails_when_initial_fuel_cannot_reach_base` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertFalse(analysis.fuel_feasible_via_base)`; `self.assertIsNone(analysis.remaining_fuel_via_base)`

### `test_simulate.FuelAnalysisTests.test_base_route_fails_when_post_supply_fuel_is_still_insufficient` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertFalse(analysis.fuel_feasible_via_base)`; `self.assertIsNone(analysis.remaining_fuel_via_base)`

### `test_simulate.FuelAnalysisTests.test_best_resource_cost_ignores_current_fuel_feasibility` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertFalse(analysis.fuel_feasible_via_resource)`; `self.assertEqual(analysis.best_cost_via_resource, 14)`; `self.assertEqual(analysis.best_resource_position, (2, 1))`

### `test_simulate.FuelAnalysisTests.test_direct_route_can_arrive_with_exactly_zero_fuel` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertTrue(analysis.fuel_feasible_direct)`; `self.assertEqual(analysis.remaining_fuel_direct, 0)`; `self.assertEqual(analysis.remaining_fuel_at_goal, 0)`; `self.assertEqual(analysis.required_supply, 0)`

### `test_simulate.FuelAnalysisTests.test_equal_cost_resource_choice_is_deterministic` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis.best_cost_via_resource, 14)`; `self.assertEqual(analysis.best_resource_position, (1, 2))`

### `test_simulate.FuelAnalysisTests.test_negative_inputs_are_rejected` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'initial-fuel')`; `self.assertRaisesRegex(ValueError, 'base-supply')`; `self.assertRaisesRegex(ValueError, 'resource-supply')`

### `test_simulate.FuelAnalysisTests.test_required_supply_is_none_when_no_supply_stop_is_reachable_with_initial_fuel` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertIsNone(analysis.required_supply)`

### `test_simulate.FuelAnalysisTests.test_required_supply_is_zero_when_direct_route_is_feasible` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis.required_supply, 0)`

### `test_simulate.FuelAnalysisTests.test_required_supply_uses_reachable_supply_stop_when_direct_route_fails` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertEqual(analysis.required_supply, 4)`

### `test_simulate.FuelAnalysisTests.test_resource_count_zero_returns_stable_empty_resource_values` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertFalse(analysis.fuel_feasible_via_resource)`; `self.assertIsNone(analysis.remaining_fuel_via_resource)`; `self.assertIsNone(analysis.best_cost_via_resource)`; `self.assertIsNone(analysis.best_resource_position)`

### `test_simulate.FuelAnalysisTests.test_resource_remaining_fuel_uses_best_feasible_resource` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertTrue(analysis.fuel_feasible_via_resource)`; `self.assertEqual(analysis.remaining_fuel_via_resource, 6)`

### `test_simulate.FuelAnalysisTests.test_resource_route_is_feasible_when_any_one_resource_plan_works` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertTrue(analysis.fuel_feasible_via_resource)`; `self.assertEqual(analysis.remaining_fuel_via_resource, 0)`

### `test_simulate.FuelAnalysisTests.test_unreachable_second_leg_is_treated_as_none_safely` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧analyze_fuelの計算・出力。現役補給・燃料保証はtest_engineの到着/補給/LOST_FUEL各テストで別途確認。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertFalse(analysis.fuel_feasible_via_resource)`; `self.assertIsNone(analysis.remaining_fuel_via_resource)`; `self.assertIsNone(analysis.best_cost_via_resource)`; `self.assertIsNone(analysis.best_resource_position)`

### `test_simulate.NeighborTests.test_neighbors_for_corner_edge_and_center` — 維持
- 現行参照: `tests.unit.lrs.test_topology.NeighborTests.test_neighbors_for_corner_edge_and_center`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(simulate.neighbors((1, 1)), [(1, 2), (2, 1)])`; `self.assertEqual(simulate.neighbors((1, 4)), [(1, 5), (2, 4), (1, 3)])`; `self.assertEqual(simulate.neighbors((4, 4)), [(4, 5), (5, 4), (4, 3), (3, 4)])`

### `test_simulate.NeighborTests.test_undirected_adjacent_edges_cover_full_grid_without_duplicates` — 維持
- 現行参照: `tests.unit.lrs.test_topology.NeighborTests.test_undirected_adjacent_edges_cover_full_grid_without_duplicates`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(len(edges), simulate.TOTAL_UNDIRECTED_EDGES)`; `self.assertEqual(len(set(edges)), simulate.TOTAL_UNDIRECTED_EDGES)`; `self.assertEqual(edges[0], ((1, 1), (2, 1)))`; `self.assertEqual(edges[1], ((1, 1), (1, 2)))`

### `test_simulate.ReadmeCommandTests.test_readme_standard_fuel_metrics_command_runs` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析CLI・評価コマンドの出力。製品CLI起動・引数・終了は#79で別途検証。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertIn('FUEL COMPARISON', result.stdout)`; `self.assertTrue(csv_output.exists())`; `self.assertTrue(markdown_output.exists())`

### `test_simulate.ReadmeCommandTests.test_readme_standard_metrics_command_runs` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析CLI・評価コマンドの出力。製品CLI起動・引数・終了は#79で別途検証。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertIn('PHASE 0 METRICS', result.stdout)`; `self.assertIn('rift_density: 0.10', result.stdout)`

### `test_simulate.ReadmeCommandTests.test_readme_standard_simulate_command_runs` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧分析CLI・評価コマンドの出力。製品CLI起動・引数・終了は#79で別途検証。migration_inventory.mdのケース選別参照。
- 旧直接assertion: `self.assertIn('MAP ID', result.stdout)`; `self.assertIn('  initial_fuel: 16', result.stdout)`; `self.assertIn('  base_supply: 8', result.stdout)`

### `test_simulate.RiftGenerationTests.test_eligible_rift_edges_excludes_edges_with_no_plain_endpoint` — 維持
- 現行参照: `tests.unit.lrs.test_topology.RiftGenerationTests.test_eligible_rift_edges_excludes_edges_with_no_plain_endpoint`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertIn(simulate.normalize_edge((1, 1), (2, 1)), eligible)`; `self.assertIn(simulate.normalize_edge((2, 2), (2, 3)), eligible)`; `self.assertNotIn(simulate.normalize_edge((3, 2), (3, 3)), eligible)`; `self.assertNotIn(simulate.normalize_edge((3, 3), (4, 3)), eligible)`

### `test_simulate.RiftGenerationTests.test_eligible_rift_edges_include_plain_to_special_and_plain_to_plain_edges` — 維持
- 現行参照: `tests.unit.lrs.test_topology.RiftGenerationTests.test_eligible_rift_edges_include_plain_to_special_and_plain_to_plain_edges`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertIn(simulate.normalize_edge((1, 1), (2, 1)), eligible)`; `self.assertIn(simulate.normalize_edge((2, 1), (2, 2)), eligible)`; `self.assertIn(simulate.normalize_edge((2, 2), (3, 2)), eligible)`

### `test_simulate.RiftGenerationTests.test_rift_count_uses_total_undirected_edges` — 維持
- 現行参照: `tests.unit.lrs.test_topology.RiftGenerationTests.test_rift_count_uses_total_undirected_edges`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(simulate.rift_count_for_density(0.0), 0)`; `self.assertEqual(simulate.rift_count_for_density(0.1), 11)`; `self.assertEqual(simulate.rift_count_for_density(0.5), 56)`; `self.assertEqual(simulate.rift_count_for_density(1.0), simulate.TOTAL_UNDIRECTED_EDGES)`

### `test_simulate.RiftGenerationTests.test_rift_density_validation_rejects_out_of_range_values` — 維持
- 現行参照: `tests.unit.lrs.test_topology.RiftGenerationTests.test_rift_density_validation_rejects_out_of_range_values`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'rift-density')`; `self.assertRaisesRegex(ValueError, 'rift-density')`

### `test_simulate.RiftGenerationTests.test_sample_rift_edges_is_deterministic_and_unique` — 維持
- 現行参照: `tests.unit.lrs.test_topology.RiftGenerationTests.test_sample_rift_edges_is_deterministic_and_unique`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(first, second)`; `self.assertEqual(len(first), 11)`; `self.assertEqual(len(set(first)), 11)`

### `test_simulate.RiftGenerationTests.test_sample_rift_edges_only_selects_edges_with_plain_endpoint` — 維持
- 現行参照: `tests.unit.lrs.test_topology.RiftGenerationTests.test_sample_rift_edges_only_selects_edges_with_plain_endpoint`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertTrue(galactic_map.cells[start] == '.' or galactic_map.cells[goal] == '.', msg=f'rift edge must touch plain space: {(start, goal)}')`

### `test_simulate.RiftGenerationTests.test_sample_rift_edges_raises_when_eligible_edges_are_insufficient` — 維持
- 現行参照: `tests.unit.lrs.test_topology.RiftGenerationTests.test_sample_rift_edges_raises_when_eligible_edges_are_insufficient`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'eligible rift edges')`

### `test_simulate.ShortestPathTests.test_shortest_path_avoids_high_cost_route` — 維持
- 現行参照: `tests.unit.lrs.test_topology.ShortestPathTests.test_shortest_path_avoids_high_cost_route`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(result, simulate.PathResult(cost=5, steps=5))`

### `test_simulate.ShortestPathTests.test_shortest_path_can_forbid_intermediate_nodes` — 維持
- 現行参照: `tests.unit.lrs.test_topology.ShortestPathTests.test_shortest_path_can_forbid_intermediate_nodes`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(result, simulate.PathResult(cost=4, steps=4))`

### `test_simulate.ShortestPathTests.test_shortest_path_can_use_plain_cost_function` — 維持
- 現行参照: `tests.unit.lrs.test_topology.ShortestPathTests.test_shortest_path_can_use_plain_cost_function`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(result, simulate.PathResult(cost=3, steps=3))`

### `test_simulate.ShortestPathTests.test_shortest_path_excludes_blocked_rift_edges` — 維持
- 現行参照: `tests.unit.lrs.test_topology.ShortestPathTests.test_shortest_path_excludes_blocked_rift_edges`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(result, simulate.PathResult(cost=5, steps=5))`

### `test_simulate.ShortestPathTests.test_shortest_path_on_plain_grid_is_fourteen_cost_and_steps` — 維持
- 現行参照: `tests.unit.lrs.test_topology.ShortestPathTests.test_shortest_path_on_plain_grid_is_fourteen_cost_and_steps`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(result, simulate.PathResult(cost=14, steps=14))`

### `test_simulate.ShortestPathTests.test_shortest_path_prefers_fewer_steps_when_costs_are_equal` — 維持
- 現行参照: `tests.unit.lrs.test_topology.ShortestPathTests.test_shortest_path_prefers_fewer_steps_when_costs_are_equal`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(result, simulate.PathResult(cost=2, steps=2))`

### `test_simulate.ShortestPathTests.test_shortest_path_returns_none_when_rifts_cut_off_start` — 維持
- 現行参照: `tests.unit.lrs.test_topology.ShortestPathTests.test_shortest_path_returns_none_when_rifts_cut_off_start`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertIsNone(result)`

### `test_simulate.TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown` — 維持
- 現行参照: `tests.unit.lrs.test_topology.TerrainCostTests.test_plain_movement_cost_is_one_for_all_known_symbols_and_rejects_unknown`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(simulate.plain_movement_cost('.'), 1)`; `self.assertEqual(simulate.plain_movement_cost('N'), 1)`; `self.assertEqual(simulate.plain_movement_cost('A'), 1)`; `self.assertEqual(simulate.plain_movement_cost('@'), 1)`; `self.assertEqual(simulate.plain_movement_cost('B'), 1)`; `self.assertEqual(simulate.plain_movement_cost('R'), 1)`; `self.assertEqual(simulate.plain_movement_cost('S'), 1)`; `self.assertEqual(simulate.plain_movement_cost('H'), 1)`; `self.assertRaisesRegex(ValueError, 'unknown terrain symbol')`

### `test_simulate.TerrainCostTests.test_terrain_cost_table_and_unknown_symbol` — 維持
- 現行参照: `tests.unit.lrs.test_topology.TerrainCostTests.test_terrain_cost_table_and_unknown_symbol`
- 台帳理由: 現役の地形・隣接・経路・RIFT保証を移管。#76のunit/lrs 52件成功。
- 旧直接assertion: `self.assertEqual(simulate.terrain_cost('.'), 1)`; `self.assertEqual(simulate.terrain_cost('N'), 2)`; `self.assertEqual(simulate.terrain_cost('A'), 3)`; `self.assertEqual(simulate.terrain_cost('@'), 2)`; `self.assertEqual(simulate.terrain_cost('B'), 1)`; `self.assertEqual(simulate.terrain_cost('R'), 1)`; `self.assertEqual(simulate.terrain_cost('S'), 0)`; `self.assertEqual(simulate.terrain_cost('H'), 1)`; `self.assertRaisesRegex(ValueError, 'unknown terrain symbol')`

### `test_validate_phase1_spec.Phase1SpecValidationTests.test_deferred_decision_requires_issue` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧decision CSVの検査。fixtureと現行ゲームの契約ではない。migration_lrs_coverage.md参照。
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'deferred_issue')`

### `test_validate_phase1_spec.Phase1SpecValidationTests.test_duplicate_fixture_name_is_rejected` — 維持
- 現行参照: `tests.regression.test_lrs_fixture_validation.LrsFixtureValidationTests.test_duplicate_fixture_name_is_rejected`
- 台帳理由: fixture schemaの負例を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'duplicate fixture name')`

### `test_validate_phase1_spec.Phase1SpecValidationTests.test_missing_finding_is_rejected` — 履歴
- 現行参照: `履歴`
- 台帳理由: 旧decision CSVの検査。fixtureと現行ゲームの契約ではない。migration_lrs_coverage.md参照。
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'findings not processed')`

### `test_validate_phase1_spec.Phase1SpecValidationTests.test_unsorted_rift_edge_is_rejected` — 維持
- 現行参照: `tests.regression.test_lrs_fixture_validation.LrsFixtureValidationTests.test_unsorted_rift_edge_is_rejected`
- 台帳理由: fixture schemaの負例を移管。実行結果はPR検証を参照。
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'lexicographically sorted')`

### `test_validate_phase1_spec.Phase1SpecValidationTests.test_validate_all_accepts_valid_artifacts` — 分割
- 現行参照: `tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_all_twelve_fixtures_replay_successfully`
- 台帳理由: 12 fixture正常系を移管。旧CSV/spec検査は履歴。migration_lrs_coverage.md参照。実行結果はPR検証を参照。
- 旧直接assertion: 直接assertなし（例外または処理実行を含む。本文・helperを確認要）
# SRS 範囲の監査結果（途中）

> この節の記述は追加実測前の調査履歴。F2の不存在fixture型・診断と連続WARPの旧/新比較は、末尾「F2・連続WARPの新旧比較」の追加実測で一致を確認した。恒久テストがassertしていないfieldの扱いや他の未確認事項は、冒頭の最新判定と判定台帳を優先する。

対象母集団: `srs.test_*` の旧ID 529件（維持386、代替94、履歴49）。分割・統合は0。維持386件について、旧 `obsolete/srs/test_*.py` と台帳の新 test method のASTを抽出し、`self.assert*` と `assert` の式を完全比較したところ全386件で式・順序が一致した。うち365件はメソッド全体のASTが一致。残り21件のメソッド差分は直接読み、8件が `SRS_DIR` からpackage資源由来の一時コピーまたはdefault loader、2件がformatter入力fixtureの新パス、3件がfixture runnerのimport先、3件が分割したengine/combatのmockパス、5件がmanual eval fixtureの新パスの変更である。旧4 JSON・fixtureのblob一致と実行比較は別の検証結果に依存する。

共通helperについて `obsolete/srs/test_engine_movement.py` の `reveal_positions`, `_clear_objects`, `reveal_all_for_move_to`, `place_object`, `_build_map`, `replace_cell_terrain` は `tests/support/srs_state.py` とASTが一致し、`make_state` の差は明示旧root loaderからdefault loaderへの変更のみ。`obsolete/srs/test_integrated_combat.py` の `enemy`, `combat_state` は `tests/support/srs_combat.py` とAST一致。ほかのhelper、import alias、class setUp、SRS実装API、fixture注入の意味的同値性までは全数確認していない。386を全て完全移管済みとは判定しない。

## 発見した対応表の検証条件の不足候補

1. 旧ID `srs.test_evaluate_policies.PolicyRunLoopTests.test_warp_exit_rejected_does_not_end_run`、旧assertは評価loopのoutcome・command_count・拒否と成功eventの順。評価loopの契約自体は履歴であり、現行gameに実装しない。`docs/design/migration_srs_evaluation_coverage.md` のLが追加保証として指定した現行 `tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order` は、event順、各outcome、拒否時state、両turnを確認するが、両eventの残りpayload、成功後のstate、固定baselineとの比較を行わない。修正候補 `tests/regression/test_srs_rejection_sequence.py`。固定baselineに同じ操作系列・全payload・状態の記録が実際に存在するか確認した上で、証拠を定めて順・payload・state・turnを比較する必要がある。これは旧assertにpayloadがあったという主張ではなく、採用済み対応表Lの追加検証条件の未確認である。
2. 旧ID `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_stop_before_first_blocked_no_turn_is_rejected` と `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_collision_cell_cost_consumption_is_rejected` は旧JSON validatorの拒否で履歴に残す。`docs/design/migration_srs_validator_coverage.md` のRは現行保証として第一step・途中停止のturn/fuel/position/payloadの比較を要求。指定の `tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_stop_before_first_blocked_cell`, `.test_shared_fuel_first_blocked_cell_costs_zero_fuel`, `.test_shared_fuel_partial_blocked_counts_passable_cells_only` では途中停止時のturnとpositionを明示assertしていない。近接の `test_stop_before_after_partial_movement` はpositionとpayloadを確認するがturnを確認しない。同一部分停止結果のturn/position/fuel/payloadを確認するテストや固定比較が他に存在するか未完のため、欠落確定前の要確認項目。修正候補 `tests/unit/srs/test_engine_movement.py`。旧validatorのJSON拒否を新仕様へ持ち込まない。
3. 旧 `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_final_expect_unknown_field_is_rejected` の拒否は旧 `final_expect` schemaの履歴。対応表F3は現行の未知 `expect` 受理挙動を #74 と比較することを要求。`tests.regression.test_srs_fixture_contract.SrsFixtureContractTests.test_unknown_expect_field_matches_baseline` は未知field `discovered_count=999` で例外なく結果が返りdiscovered count=9を確認するが、`docs/evaluations/migration_baseline/unknown-expect.json` のその他の結果全体は比較しない。受理挙動自体は直接保証しているため、全結果比較がF3の必須範囲かは判断が必要であり、現時点では不足確定ではない。修正候補 `tests/regression/test_srs_fixture_contract.py`。baselineとの比較対象を仕様・採用済み設計に従って確定し、旧schemaの未知field拒否を新契約にしない。

   追加調査: 現行 `run_fixture_data` の出力をJSON正規化して `unknown-expect.json` の `result` と手動比較したところ一致した。ただし既存自動テストは全結果を比較しないため、手動一致と継続的な回帰保証を区別する。
4. 旧ID `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_missing_fixture_file_is_rejected` は旧validatorの診断で、F2は現行runnerの明示path不存在の例外型・出力を #74 と比較するよう求める。現行 `tests.regression.test_srs_fixture_contract.SrsFixtureContractTests.test_missing_fixture_path_fails` は `SrsFixtureError` の型だけを検証する。固定baselineの保存物では旧validatorのテスト成功は見つかるが、同じ現行runner欠落pathの診断・型の独立記録は未確認。修正候補 `tests/regression/test_srs_fixture_contract.py`、必要条件は基点SHAの別環境で同一の明示path欠落を実行して証拠を採取し、許容するパス表現を区別したうえで型・出力を比較すること。旧validatorの文字列をそのまま新契約にしない。
5. 旧ID `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_7x7_is_rejected` は `map_sizes=[[7,7],[9,9]]` を旧validatorに与え拒否を確認する。`migration_srs_validator_coverage.md` のRは同じ変更に対する現行loaderの `SrsContractError` を `tests.unit.srs.test_contracts.SrsContractTests.test_generation_rejects_invalid_map_sizes` で確認するよう指定するが、現行テストの入力集合にその組合せはない。修正候補 `tests/unit/srs/test_contracts.py`。指定の2サイズを含む入力に対する現行loaderの拒否と他ケース・全suiteを確認する。旧validatorの例外型・文言の移植は不要。

   一時JSONでの現行loader実測は `SrsContractError: map_sizes must be [[9, 9], [11, 11]]`。動作の欠陥ではなく、指定入力に対する恒久的な回帰assertが未確認である。

代替94件を旧評価case C 11件、policy P 42件、評価loop L 10件、validator/results 31件に分け、旧assert式と現行参照22組の直接assertを照合した。C/P/Lの旧case構成・policy戦略・評価loop運用は、各対応表が指す現行engineの独立保証と区別する。例として旧revisitケースのconsumed ID全体は、現行 `tests.unit.srs.test_fixture_regression.SrsFixtureRegressionTests.test_revisit_resource_consumed` がfixtureのexpectをrunnerで完全比較する間接経路で確認される。helper・fixture・状態の全体比較と仕様の全行意味照合は未完了であり、94件の完全移管を意味しない。

## 仕様・対応表の確認と残作業（再評価前の履歴。最新判定は冒頭と判定台帳を優先）

`migration_srs_evaluation_coverage.md` の P/C/L/H/F1-F5、`migration_srs_validator_coverage.md` のH/Rの取り扱いを読み、該当する `docs/specs/srs_movement.md`, `srs_objects.md`, `srs_map_generation.md`, `srs_warp.md` の参照先と、未知actual map比較・runner負例・部分停止の具体テストを調べた。Rは同値な旧validator拒否ではなく現行仕様の独立保証と明記されている点、旧SALVAGE placeholderが現在の回収仕様と異なる点を維持する必要がある。

代替94件・履歴49件の旧assertionと指定先の直接assertは後述の追加調査を実施したが、fixture/helperを含む個別の意味的同値性を全数確認したわけではない。維持386件もメソッド本文と直接assertの比較は完了したが、共通helper・fixture・mock・仕様の全件意味監査は未完了。今回テストの実行・プロダクト変更・旧資産削除は行っていない。

## 統合CLI旧53 IDの直接assertion一覧（機械抽出・意味照合未完了）

以下は旧本文のassert呼出を列挙した調査用索引であり、個別assertの移管完了を意味しない。mockのassert_not_calledも含むが、helper内assert、fixture、例外with等は漏れるため個別確認が必要。

### `test_integrated_play.IntegratedPlayCliTests.test_actual_rift_rejected_despite_unknown_or_open_route`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_actual_rift_rejects_unknown_and_open_known_route; tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertEqual(state.lrs_state, before_lrs)`; `self.assertIs(state.srs_state, before_srs)`; `generate.assert_not_called()`; `self.assertIn('blocked by RIFT' if bypass_warp else 'no N warp point', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges`
- 分類: 統合
- 台帳の現行ID: tests.unit.game.test_sector.SectorTests.test_all_symbols_keep_profiles_with_rift_edges
- 旧直接assertion: `self.assertEqual(descriptor.sector_type, expected)`; `self.assertTrue(descriptor.rift_blocked_edges)`; `self.assertEqual(generated.descriptor.sector_type, descriptor.sector_type)`; `self.assertEqual(generated.descriptor.rift_blocked_edges, descriptor.rift_blocked_edges)`; `self.assertEqual(integrated_play._sector_descriptor(state, (3, 3)).sector_type, srs_model.SectorType.NORMAL)`

### `test_integrated_play.IntegratedPlayCliTests.test_base_sector_places_station`
- 分類: 分割
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations
- 旧直接assertion: `self.assertEqual(station_cell.object_id, 'station-1')`; `self.assertEqual(state.srs_state.objects['station-1'].object_type, srs_model.SrsObjectType.STATION)`

### `test_integrated_play.IntegratedPlayCliTests.test_clean_command_input_removes_backspace_del_and_control_chars`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands
- 旧直接assertion: `self.assertEqual(integrated_play._clean_command_input('EN\x7f'), 'E')`; `self.assertEqual(integrated_play._clean_command_input('\x00E\r\n'), 'E')`

### `test_integrated_play.IntegratedPlayCliTests.test_consumed_resource_cache_symbol_is_visible_after_player_moves_off_cell`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_consumed_resource_cache_display
- 旧直接assertion: `self.assertEqual(cells[0], str(cache_position.y + 1))`; `self.assertEqual(cells[cache_position.x + 1], 'r')`

### `test_integrated_play.IntegratedPlayCliTests.test_create_integrated_game_creates_lrs_and_srs`
- 分類: 分割
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline
- 旧直接assertion: `self.assertIsNotNone(state.lrs_state)`; `self.assertIsNotNone(state.srs_state)`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))`; `self.assertEqual(state.last_event_summary, 'GAME  started seed=42')`

### `test_integrated_play.IntegratedPlayCliTests.test_create_integrated_game_discovers_lower_left_sensor_window`
- 分類: 統合
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations
- 旧直接assertion: `self.assertEqual(discovered, frozenset({srs_model.Position(0, 0), srs_model.Position(1, 0), srs_model.Position(2, 0), srs_model.Position(0, 1), srs_model.Position(1, 1), srs_model.Position(2, 1), srs_model.Position(0, 2), srs_model.Position(1, 2), srs_model.Position(2, 2)}))`

### `test_integrated_play.IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric`
- 分類: 統合
- 台帳の現行ID: tests.unit.game.test_sector.SectorTests.test_descriptors_follow_actual_topology_and_are_symmetric
- 旧直接assertion: `self.assertIn(direction, descriptor.board_edge_directions)`; `self.assertIn(direction, descriptor.rift_blocked_edges)`; `self.assertIn(opposite, other.rift_blocked_edges)`; `self.assertIn(direction, descriptor.allowed_exit_edges)`; `self.assertIn(opposite, other.allowed_exit_edges)`; `self.assertEqual(descriptor.sector_type, srs_model.SectorType.RIFT if descriptor.rift_blocked_edges else srs_model.SectorType.NORMAL)`; `self.assertEqual(descriptor.spawn_position, srs_generate.EDGE_POSITIONS[srs_model.Direction.S])`; `self.assertEqual(descriptor.allowed_exit_edges, integrated_play._sector_descriptor(state, position).allowed_exit_edges)`

### `test_integrated_play.IntegratedPlayCliTests.test_direction_command_moves_only_srs`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic; tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands; tests.unit.cli.test_main.CliTests.test_move_input_and_summary
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)`; `self.assertFalse(result.changed_lrs_position)`; `self.assertTrue(result.changed_srs_position)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(old_srs.x + 1, old_srs.y))`; `self.assertTrue(result.summary_lines[0].startswith('MOVE  accepted'))`

### `test_integrated_play.IntegratedPlayCliTests.test_enemy_drop_salvage_uses_payload_value`
- 分類: 分割
- 台帳の現行ID: tests.unit.game.test_sector_mixed.MixedSectorTests.test_enemy_drop_salvage_value_is_used_by_integrated_interact; tests.unit.cli.test_main.CliTests.test_salvage_display_and_enemy_drop_values
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(state.srs_state.player_state.salvage, 4 + value)`; `self.assertEqual(state.srs_state.player_state.energy, 1)`; `self.assertIn(f'+{value} inventory, 4 -> {4 + value}, choice=STORE_ONLY', result.summary_lines[-1])`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west`
- 分類: 分割
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_exit_success_event_order_and_ship_state; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertTrue(result.changed_lrs_position)`; `self.assertTrue(result.changed_srs_position)`; `self.assertEqual(state.lrs_state.player_position, (2, 1))`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 4))`; `self.assertIn('EXIT  E accepted from SRS=(9,5)', result.summary_lines[0])`; `self.assertIn('LRS   moved E: LRS=(1,1) -> LRS=(2,1)', result.summary_lines[1])`; `self.assertIn('SRS   entered sector TYPE=', result.summary_lines[2])`; `self.assertIn('at SRS=(1,5)', result.summary_lines[2])`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_bounds_defense_rejects_even_if_warp_engine_accepts`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_exit_defends_bounds_and_actual_rift_after_accepted_warp; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertIn('would leave LRS map', result.summary_lines[0])`; `generate.assert_not_called()`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_from_non_center_edge_warp_is_accepted`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_exit_non_center_edge_uses_actual_open_route
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 4))`; `self.assertEqual(state.lrs_state.player_position, (2, 1))`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_invalid_direction_rejected_without_changing_positions`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_exit_invalid_direction_and_empty_warp_events; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_EXIT)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, old_srs)`; `self.assertIn('invalid direction', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_out_of_bounds_rejected_by_source_warp_contract`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_east_board_edge_rejects_warp_before_generation; tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertIn('no E warp point', result.summary_lines[0])`; `self.assertIn(srs_model.Direction.E, state.srs_state.descriptor.board_edge_directions)`; `generate.assert_not_called()`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic`
- 分類: 統合
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_exit_success_event_order_and_ship_state; tests.integration.test_game.IntegratedGameTests.test_exit_warp_rejection_and_generation_failures_preserve_state
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'generation failed')`; `self.assertEqual(state.lrs_state, before_lrs)`; `self.assertIs(state.srs_state, before_srs)`; `self.assertEqual(state.last_event_summary, before_summary)`; `self.assertTrue(result.accepted)`; `self.assertEqual((state.srs_state.fuel, state.srs_state.max_fuel), (7, 20))`; `self.assertEqual(state.srs_state.player_state, before_srs.player_state)`; `self.assertEqual(state.srs_state.srs_turn, 0)`; `self.assertIsNone(state.srs_state.combat_state)`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_rejected_without_matching_warp_flag`
- 分類: 分割
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_exit_warp_rejection_and_generation_failures_preserve_state; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_EXIT)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(4, 4))`; `self.assertIn('no E warp point', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_south_from_initial_position_is_rejected_by_lrs_bounds`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_initial_board_boundaries_reject_exit_before_generation; tests.integration.test_game.IntegratedGameTests.test_initial_corner_rejects_south_and_west; tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertEqual(state.lrs_state.player_position, (1, 1))`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))`; `self.assertIn('no S warp point', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_exit_west_from_initial_position_is_rejected_by_lrs_bounds`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_initial_board_boundaries_reject_exit_before_generation; tests.integration.test_game.IntegratedGameTests.test_initial_corner_rejects_south_and_west; tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertEqual(state.lrs_state.player_position, (1, 1))`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(0, 0))`; `self.assertIn('no W warp point', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_generated_objects_lifecycle_and_default_choices; tests.unit.cli.test_main.CliTests.test_generated_interactions_display_lifecycle
- 旧直接assertion: `self.assertEqual(command.target_object_id, obj.object_id)`; `self.assertIsNone(command.salvage_choice)`; `self.assertIsNone(command.base_upgrade_choice)`; `self.assertTrue(result.accepted)`; `self.assertEqual(state.lrs_state, before_lrs)`; `self.assertEqual(state.srs_state.player_position, player_pos)`; `self.assertEqual(state.srs_state.srs_turn, 1)`; `self.assertEqual(state.srs_state.combat_state.player, state.srs_state.player_state)`; `self.assertIn(obj.object_id, result.summary_lines[0])`; `self.assertEqual(state.srs_state.fuel, 10)`; `self.assertEqual(state.srs_state.player_state.durability, 100)`; `self.assertEqual(state.srs_state.player_state.energy, 6)`; `self.assertEqual(state.srs_state.player_state.photon_torpedo_ammo, 6)`; `self.assertEqual(state.srs_state.player_state.salvage, 4)`; `self.assertEqual(state.srs_state.player_state, replace(player, durability=100, energy=6, photon_torpedo_ammo=6))`; `self.assertIn(obj.object_id, state.srs_state.persistent_state.activated_object_ids)`; `self.assertTrue(state.srs_state.objects[obj.object_id].activated)`; `self.assertIn('activated reusable', result.summary_lines[-1])`; `self.assertIn(obj.object_id, state.srs_state.persistent_state.consumed_object_ids)`; `self.assertTrue(state.srs_state.objects[obj.object_id].consumed)`; `self.assertEqual(state.srs_state.player_state.salvage, 5)`; `self.assertEqual(state.srs_state.player_state.energy, 2)`; `self.assertEqual(state.srs_state.player_state.durability, 30)`; `self.assertEqual(state.srs_state.player_state.photon_torpedo_ammo, 1)`; `self.assertIn('+1 inventory, 4 -> 5, choice=STORE_ONLY', result.summary_lines[-1])`; `self.assertIn('LAST    SALVAGE acquired', rendered)`; `self.assertIn('SALVAGE=5', rendered)`; `self.assertEqual(shown[obj.position.x + 1], 's')`; `self.assertIn('fuel +2 -> 10', result.summary_lines[-1])`; `self.assertEqual(again.accepted, object_type == srs_model.SrsObjectType.STATION)`; `self.assertEqual(state.srs_state.srs_turn, 2)`; `self.assertEqual((state.srs_state.fuel, state.srs_state.player_state.durability, state.srs_state.player_state.energy, state.srs_state.player_state.photon_torpedo_ammo, state.srs_state.player_state.salvage), (10, 100, 6, 6, 4))`; `self.assertEqual(state.srs_state.player_state, state.srs_state.combat_state.player)`; `self.assertEqual(state.srs_state.player_state, replace(player, durability=100, energy=6, photon_torpedo_ammo=6))`; `self.assertTrue(state.srs_state.objects[obj.object_id].activated)`; `self.assertIn(obj.object_id, state.srs_state.persistent_state.activated_object_ids)`; `self.assertIn('activated reusable', again.summary_lines[-1])`; `self.assertEqual(state.srs_state, before_again)`; `self.assertIn('already consumed', again.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel`
- 分類: 統合
- 台帳の現行ID: tests.unit.game.test_sector.SectorTests.test_generation_observation_reproducibility_and_ship_carryover; tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations
- 旧直接assertion: `self.assertEqual(first.actual_map, second.actual_map)`; `self.assertEqual(first.objects, second.objects)`; `self.assertEqual((first.fuel, first.max_fuel), (16, 16))`; `self.assertEqual(first.known_state.visited_cells, frozenset({first.player_position}))`; `self.assertEqual(first.known_state.discovered_cells, first.persistent_state.discovered_cells)`; `self.assertEqual(set(first.known_state.known_cells), set(first.known_state.discovered_cells))`

### `test_integrated_play.IntegratedPlayCliTests.test_help_does_not_change_state_and_lists_future_commands`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, old_srs)`; `self.assertIn('N/E/S/W', result.summary_lines[0])`; `self.assertIn('EXIT <dir>', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_hud_last_updates_after_exit`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_last_hud_for_move_and_exit
- 旧直接assertion: `self.assertIn('LAST    SRS   entered sector TYPE=', rendered)`

### `test_integrated_play.IntegratedPlayCliTests.test_hud_last_updates_after_move`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_last_hud_for_move_and_exit
- 旧直接assertion: `self.assertIn('LAST    MOVE  accepted', rendered)`

### `test_integrated_play.IntegratedPlayCliTests.test_initial_board_edges_have_no_warp_flags`
- 分類: 分割
- 台帳の現行ID: tests.unit.game.test_sector.SectorTests.test_descriptors_follow_actual_topology_and_are_symmetric; tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations
- 旧直接assertion: `self.assertEqual(state.descriptor.board_edge_directions, frozenset({srs_model.Direction.S, srs_model.Direction.W}))`; `self.assertFalse(state.actual_map.cell_at(srs_model.Position(0, 0)).warp_flags)`

### `test_integrated_play.IntegratedPlayCliTests.test_initial_display_snapshot_contains_expected_sections_in_order`
- 分類: 統合
- 台帳の現行ID: tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline
- 旧直接assertion: `self.assertNotEqual(next_index, -1, fragment)`; `self.assertGreater(next_index, current_index, fragment)`; `self.assertIn(' 1  @ . . ? ? ? ? ? ?', stdout)`; `self.assertIn('SECTOR  LRS=(1,1)  TYPE=NORMAL  SRS=(1,1)  SENSOR=5x5', stdout)`

### `test_integrated_play.IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_interact_selects_consumed_same_cell_before_stations_without_fallback; tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range; tests.unit.cli.test_main.CliTests.test_consumed_candidate_rejection_contains_identity
- 旧直接assertion: `self.assertEqual(integrated_play._find_interaction_target_object_id(state.srs_state), 'cache')`; `self.assertFalse(result.accepted)`; `self.assertIn('already consumed', result.summary_lines[0])`; `self.assertIn('cache', result.summary_lines[0])`; `self.assertEqual(state.srs_state, before)`; `self.assertEqual(integrated_play._find_interaction_target_object_id(sector), 'station-south')`; `self.assertEqual(integrated_play._find_interaction_target_object_id(sector), 'station-west')`

### `test_integrated_play.IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_interact_rejects_enemy_before_target_search; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events
- 旧直接assertion: `find.assert_not_called()`; `apply.assert_not_called()`; `self.assertFalse(result.accepted)`; `self.assertIn('enemy presence', result.summary_lines[0])`; `self.assertEqual(state.srs_state, before_srs)`; `self.assertEqual(state.lrs_state, before_lrs)`

### `test_integrated_play.IntegratedPlayCliTests.test_interact_parser_and_help`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands; tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary
- 旧直接assertion: `self.assertEqual(integrated_play.parse_integrated_command(' interact ').kind, integrated_play.COMMAND_INTERACT)`; `self.assertEqual(integrated_play.parse_integrated_command(text).kind, integrated_play.COMMAND_UNKNOWN)`; `self.assertIn('INTERACT', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_interact_rejected_without_object_or_position_change`
- 分類: 分割
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_INTERACT)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, old_srs)`; `self.assertIn('no object', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range; tests.integration.test_game.IntegratedGameTests.test_no_target_rejects_without_calling_srs; tests.integration.test_game.IntegratedGameTests.test_full_resource_cache_rejects_without_consuming; tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertIn('no effect', result.summary_lines[0])`; `self.assertEqual(state.srs_state, before)`; `apply.assert_not_called()`; `self.assertFalse(result.accepted)`; `self.assertIn('SRS=(5,5)', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_invalid_seed_exits_with_argparse_error`
- 分類: 統合
- 台帳の現行ID: tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline
- 旧直接assertion: `self.assertEqual(exit_code, 2)`; `self.assertEqual(stdout, '')`; `self.assertIn('invalid int value', stderr)`

### `test_integrated_play.IntegratedPlayCliTests.test_known_routes_do_not_override_actual_open_edge`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_exit_non_center_edge_uses_actual_open_route
- 旧直接assertion: `self.assertNotIn(edge, state.lrs_state.actual_map.rift_edges)`; `self.assertTrue(result.accepted)`

### `test_integrated_play.IntegratedPlayCliTests.test_look_does_not_change_state`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, old_srs)`

### `test_integrated_play.IntegratedPlayCliTests.test_missing_seed_prints_help_without_starting_game`
- 分類: 統合
- 台帳の現行ID: tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline
- 旧直接assertion: `self.assertEqual(exit_code, 0)`; `self.assertEqual(stdout, '')`; `self.assertIn('--seed', stderr)`

### `test_integrated_play.IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift`
- 分類: 分割
- 台帳の現行ID: tests.unit.game.test_sector_mixed.MixedSectorTests.test_mixed_profile_entry_observation_and_objects; tests.unit.cli.test_main.CliTests.test_mixed_sector_entry_hides_unknown_rift
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(state.lrs_state.player_position, dest)`; `self.assertEqual(srs.descriptor.sector_type, expected)`; `self.assertEqual(srs.player_position, srs_generate.EDGE_POSITIONS[srs_model.Direction.W])`; `self.assertIn(srs_model.Direction.W, srs.descriptor.allowed_exit_edges)`; `self.assertIn(srs_model.Direction.W, srs.actual_map.cell_at(srs.player_position).warp_flags)`; `self.assertIn(object_id, srs.objects)`; `self.assertEqual(srs.known_state.discovered_cells, srs_engine.observation_area(srs.actual_map, center=srs.player_position, size=5))`; `self.assertEqual(srs.known_state.discovered_cells, srs.persistent_state.discovered_cells)`; `self.assertEqual(srs.known_state.visited_cells, frozenset({srs.player_position}))`; `self.assertIn('SENSOR=5x5', integrated_play.render_integrated_response(state, result))`; `self.assertIn(srs_model.Direction.N, srs.descriptor.rift_blocked_edges)`; `self.assertNotIn(edge, state.lrs_state.known_routes)`; `self.assertNotIn(srs_model.Position(4, 8), srs.known_state.discovered_cells)`; `self.assertNotIn('blocked by RIFT', rendered)`; `self.assertEqual(render_lrs_border_light_map(state.lrs_state), lrs_before)`

### `test_integrated_play.IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)`; `self.assertFalse(result.changed_lrs_position)`; `self.assertFalse(result.changed_srs_position)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, old_srs)`; `self.assertIn('invalid direction', result.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_move_route_comma_syntax_moves_only_srs`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic; tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands; tests.unit.cli.test_main.CliTests.test_move_input_and_summary
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(2, 1))`; `self.assertTrue(result.summary_lines[0].startswith('MOVE  accepted'))`

### `test_integrated_play.IntegratedPlayCliTests.test_move_route_whitespace_syntax_moves_only_srs`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic; tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands; tests.unit.cli.test_main.CliTests.test_move_input_and_summary
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_MOVE)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, srs_model.Position(2, 1))`; `self.assertTrue(result.summary_lines[0].startswith('MOVE  accepted'))`

### `test_integrated_play.IntegratedPlayCliTests.test_non_targets_and_distant_pickups_are_excluded`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range; tests.integration.test_game.IntegratedGameTests.test_no_target_rejects_without_calling_srs
- 旧直接assertion: `self.assertIsNone(integrated_play._find_interaction_target_object_id(state.srs_state))`; `self.assertFalse(result.accepted)`; `apply.assert_not_called()`

### `test_integrated_play.IntegratedPlayCliTests.test_observation_failure_does_not_commit_transition`
- 分類: 統合
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_exit_warp_rejection_and_generation_failures_preserve_state
- 旧直接assertion: `self.assertRaisesRegex(ValueError, 'observation failed')`; `self.assertEqual(state.lrs_state, before_lrs)`; `self.assertIs(state.srs_state, before_srs)`; `self.assertEqual(state.last_event_summary, before_summary)`

### `test_integrated_play.IntegratedPlayCliTests.test_parser_normalizes_commands`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands
- 旧直接assertion: `self.assertEqual(integrated_play.parse_integrated_command(' e '), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_MOVE, directions=('E',), raw='E'))`; `self.assertEqual(integrated_play.parse_integrated_command('move e,e,n'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_MOVE, directions=('E', 'E', 'N'), raw='MOVE E E N'))`; `self.assertEqual(integrated_play.parse_integrated_command('move e e n'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_MOVE, directions=('E', 'E', 'N'), raw='MOVE E E N'))`; `self.assertEqual(integrated_play.parse_integrated_command('exit e'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_EXIT, directions=('E',), raw='EXIT E'))`; `self.assertEqual(integrated_play.parse_integrated_command('exit x'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_EXIT, directions=('X',), raw='EXIT X'))`; `self.assertEqual(integrated_play.parse_integrated_command('quit'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_QUIT, raw='QUIT'))`; `self.assertEqual(integrated_play.parse_integrated_command('foo'), integrated_play.IntegratedCommand(kind=integrated_play.COMMAND_UNKNOWN, raw='FOO'))`

### `test_integrated_play.IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_decode_error_exits_cleanly
- 旧直接assertion: `self.assertEqual(exit_code, 0)`; `self.assertIn('RESULT\n', stdout)`; `self.assertIn('GAME  started seed=42', stdout)`; `self.assertIn('LRS\n', stdout)`; `self.assertIn('SRS\n', stdout)`; `self.assertIn('HUD\n', stdout)`; `self.assertTrue(stdout.endswith('COMMAND> '))`; `self.assertEqual(stderr, 'input decode error; session ended\n')`

### `test_integrated_play.IntegratedPlayCliTests.test_readme_mentions_integrated_cli`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_readme_describes_current_entry
- 旧直接assertion: `self.assertIn('integrated_play.py', readme)`; `self.assertIn('python integrated_play.py --seed 42', readme)`

### `test_integrated_play.IntegratedPlayCliTests.test_repeated_direction_commands_never_move_lrs`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_repeated_moves_never_change_lrs; tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands
- 旧直接assertion: `self.assertTrue(first.accepted)`; `self.assertTrue(second.accepted)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`

### `test_integrated_play.IntegratedPlayCliTests.test_repeated_resource_cache_interact_is_rejected_after_consumption`
- 分類: 分割
- 台帳の現行ID: tests.integration.test_game.IntegratedGameTests.test_resource_interaction_consumes_once_and_keeps_lrs_position; tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last
- 旧直接assertion: `self.assertTrue(first.accepted)`; `self.assertFalse(second.accepted)`; `self.assertIn('already consumed', second.summary_lines[0])`

### `test_integrated_play.IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs`
- 分類: 分割
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_resource_interaction_consumes_once_and_keeps_lrs_position; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries; tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_INTERACT)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertIn('resource-cache-1', state.srs_state.persistent_state.consumed_object_ids)`; `self.assertTrue(state.srs_state.objects['resource-cache-1'].consumed)`; `self.assertTrue(any(('CACHE acquired' in line for line in result.summary_lines)))`; `self.assertIn('LAST    CACHE acquired', rendered)`

### `test_integrated_play.IntegratedPlayCliTests.test_resource_sector_places_resource_cache`
- 分類: 分割
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations
- 旧直接assertion: `self.assertEqual(cache_cell.object_id, 'resource-cache-1')`; `self.assertEqual(state.srs_state.objects['resource-cache-1'].object_type, srs_model.SrsObjectType.RESOURCE_CACHE)`

### `test_integrated_play.IntegratedPlayCliTests.test_response_section_order`
- 分類: 統合
- 台帳の現行ID: tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline
- 旧直接assertion: `self.assertTrue(result_index < lrs_index < srs_index < hud_index)`

### `test_integrated_play.IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42`
- 分類: 統合
- 台帳の現行ID: tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline
- 旧直接assertion: `self.assertEqual(result.returncode, 0)`; `self.assertEqual(result.stderr, '')`; `self.assertIn('RESULT\n', result.stdout)`; `self.assertIn('GAME  started seed=42', result.stdout)`; `self.assertIn('LRS\n', result.stdout)`; `self.assertIn('SRS\n', result.stdout)`; `self.assertIn('HUD\n', result.stdout)`; `self.assertTrue(result.stdout.endswith('COMMAND> '))`

### `test_integrated_play.IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs`
- 分類: 分割
- 台帳の現行ID: tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_station_interaction_activates_without_movement; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries; tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, old_srs)`; `self.assertIn('station-1', state.srs_state.persistent_state.activated_object_ids)`; `self.assertTrue(state.srs_state.objects['station-1'].activated)`; `self.assertTrue(any(('BASE station activated' in line for line in result.summary_lines)))`; `self.assertIn('LAST    BASE station activated', rendered)`

### `test_integrated_play.IntegratedPlayCliTests.test_status_does_not_change_state`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary
- 旧直接assertion: `self.assertTrue(result.accepted)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, old_srs)`

### `test_integrated_play.IntegratedPlayCliTests.test_unknown_command_rejected_without_crash`
- 分類: 統合
- 台帳の現行ID: tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary
- 旧直接assertion: `self.assertFalse(result.accepted)`; `self.assertEqual(result.command_type, integrated_play.COMMAND_UNKNOWN)`; `self.assertEqual(state.lrs_state.player_position, old_lrs)`; `self.assertEqual(state.srs_state.player_position, old_srs)`; `self.assertIn('COMMAND rejected: unknown command', result.summary_lines[0])`

## SRS代替・履歴の旧assertion索引（意味照合未完了）

旧評価器固有の判定は履歴。下記は旧assertと台帳参照の機械抽出であり、現行仕様上の各保証が移管済みであるという判定ではない。例外contextやhelper内のassertは別途確認する。

### `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_case_ids_are_unique_and_stable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertEqual(len(case_ids), len(set(case_ids)))`; `self.assertEqual(case_ids, [case.metadata()['case_id'] for case in self.cases])`

### `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_cases_are_not_empty`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertTrue(self.cases)`

### `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_cases_cover_first_visit_revisit_blocked_edge_and_multiple_exits`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertIn(RevisitMode.FIRST_VISIT, revisit_modes)`; `self.assertTrue(any((case.revisit_mode is not RevisitMode.FIRST_VISIT for case in self.cases)))`; `self.assertTrue(any((case.blocked_edges for case in self.cases)))`; `self.assertTrue(any((len(case.open_exit_edges()) > 1 for case in self.cases)))`

### `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_cases_cover_required_sector_categories`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertTrue({SectorType.NORMAL, SectorType.RESOURCE, SectorType.BASE, SectorType.RIFT}.issubset(sector_types))`

### `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_cases_include_turn_only_and_shared_fuel`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertIn(CostMode.TURN_ONLY, cost_modes)`; `self.assertIn(CostMode.SHARED_FUEL, cost_modes)`

### `srs.test_evaluate_policies.EvaluatePoliciesCliTests.test_evaluate_default_policies_runs_all_default_cases_and_policies`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(len(runs), len(build_default_evaluation_cases()) * 3)`; `self.assertEqual({run.policy_name for run in runs}, {EXIT_GREEDY_POLICY_NAME, EXPLORE_THEN_EXIT_POLICY_NAME, OBJECT_GREEDY_POLICY_NAME})`

### `srs.test_evaluate_policies.EvaluatePoliciesCliTests.test_main_creates_missing_parent_directories`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(exit_code, 0)`; `self.assertEqual(stderr, '')`; `self.assertTrue(output_runs.exists())`; `self.assertTrue(output_summary.exists())`

### `srs.test_evaluate_policies.EvaluatePoliciesCliTests.test_main_returns_non_zero_on_write_failure`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(exit_code, 1)`; `self.assertEqual(stdout, '')`; `self.assertIn('error:', stderr)`

### `srs.test_evaluate_policies.EvaluatePoliciesCliTests.test_main_writes_csv_and_json_to_requested_paths`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(exit_code, 0)`; `self.assertEqual(stdout, '')`; `self.assertEqual(stderr, '')`; `self.assertTrue(output_runs.is_file())`; `self.assertTrue(output_summary.is_file())`; `self.assertEqual(len(rows), len(build_default_evaluation_cases()) * 3)`; `self.assertEqual(summary['run_count'], len(rows))`

### `srs.test_evaluate_policies.EvaluatePoliciesCliTests.test_missing_required_arguments_exit_non_zero`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaises(SystemExit)`; `self.assertNotEqual(cm.exception.code, 0)`

### `srs.test_evaluate_policies.EvaluatePoliciesCliTests.test_parse_args_accepts_required_output_paths`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(args.output_runs, self.root / 'policy_runs.csv')`; `self.assertEqual(args.output_summary, self.root / 'policy_summary.json')`

### `srs.test_evaluate_policies.EvaluatePoliciesCliTests.test_same_cli_equivalent_processing_is_fully_reproducible`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(first_exit_code, 0)`; `self.assertEqual(second_exit_code, 0)`; `self.assertEqual(first_stderr, '')`; `self.assertEqual(second_stderr, '')`; `self.assertEqual(first_runs.read_text(encoding='utf-8'), second_runs.read_text(encoding='utf-8'))`; `self.assertEqual(first_summary.read_text(encoding='utf-8'), second_summary.read_text(encoding='utf-8'))`

### `srs.test_evaluate_policies.EvaluationCaseTests.test_build_initial_state`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertIsInstance(state, SrsGameState)`; `self.assertEqual(state.descriptor.sector_id, 'resource-3001')`; `self.assertEqual(state.fuel, 2)`; `self.assertEqual(state.max_fuel, 9)`; `self.assertEqual(len(state.known_state.discovered_cells), 81)`

### `srs.test_evaluate_policies.EvaluationCaseTests.test_build_sector_descriptor`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertEqual(descriptor, SectorDescriptor(sector_id='normal-1001', sector_type=SectorType.NORMAL, sector_seed=1001, spawn_position=Position(4, 0), allowed_exit_edges=frozenset(Direction), board_edge_directions=frozenset(), rift_blocked_edges=frozenset()))`

### `srs.test_evaluate_policies.EvaluationCaseTests.test_metadata_is_stable_and_jsonable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertEqual(metadata, {'case_id': 'normal-turn-only-first-visit', 'sector_id': 'normal-1001', 'sector_type': 'NORMAL', 'sector_seed': 1001, 'entry_edge': 'S', 'blocked_edges': [], 'selected_exit_edge': 'N', 'cost_mode': 'TURN_ONLY', 'initial_fuel': 0, 'max_fuel': 0, 'initial_reveal_mode': 'LOCAL_MOVEMENT', 'revisit_mode': 'FIRST_VISIT'})`; `self.assertNotIn(str(REPO_ROOT), json.dumps(metadata))`

### `srs.test_evaluate_policies.EvaluationCaseTests.test_nebula_local_case_uses_3x3_observation`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertEqual(state.actual_map.cell_at(state.player_position).terrain.value, 'NEBULA')`; `self.assertEqual(len(state.known_state.discovered_cells), 9)`

### `srs.test_evaluate_policies.EvaluationCaseTests.test_rejects_selected_exit_edge_that_is_blocked`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertRaisesRegex(EvaluationCaseError, 'selected_exit_edge')`

### `srs.test_evaluate_policies.EvaluationCaseTests.test_revisit_case_restores_deterministic_persistent_state`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_does_not_restore_visited_cells; tests.unit.srs.test_observation.SrsObservationTests.test_revisit_restores_consumed_resource_cache; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip
- 旧直接assertion: `self.assertEqual(state.fuel, 2)`; `self.assertEqual(state.max_fuel, 9)`; `self.assertEqual(state.known_state.visited_cells, frozenset())`; `self.assertEqual(state.persistent_state.consumed_object_ids, frozenset({'resource-cache-1'}))`; `self.assertTrue(state.objects['resource-cache-1'].consumed)`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_does_not_detour_to_objects_before_exit`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_is_deterministic_for_same_input`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))`; `self.assertEqual(first, second)`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_never_returns_move_to`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertIsNotNone(command)`; `self.assertNotEqual(command.command_type, 'MOVE_TO')`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_policy_name_is_stable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(EXIT_GREEDY_POLICY_NAME, 'EXIT_GREEDY')`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_returns_no_action_when_known_warp_cell_is_unreachable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertIsNone(choose_exit_greedy_command(state, selected_exit_edge=Direction.N))`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_returns_no_action_when_selected_exit_warp_cell_is_undiscovered`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertIsNone(choose_exit_greedy_command(state, selected_exit_edge=Direction.N))`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_returns_single_step_move_route_toward_nearest_known_warp_cell`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`; `self.assertEqual(command.route, (Direction.E,))`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_returns_warp_exit_when_current_cell_has_selected_exit`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='WARP_EXIT', exit_direction=Direction.S))`

### `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_uses_known_state_without_actual_map`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(choose_exit_greedy_command(state, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_falls_back_to_exit_greedy_after_max_explore_steps`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_falls_back_to_exit_greedy_when_no_frontier_exists`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_is_deterministic_for_same_input`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))`; `self.assertEqual(first, second)`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_never_returns_interact_or_move_to`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertIsNotNone(command)`; `self.assertNotIn(command.command_type, {'INTERACT', 'MOVE_TO'})`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_policy_name_is_stable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(EXPLORE_THEN_EXIT_POLICY_NAME, 'EXPLORE_THEN_EXIT')`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_returns_no_action_when_frontier_and_exit_are_unreachable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertIsNone(choose_explore_then_exit_command(state, selected_exit_edge=Direction.N))`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_returns_single_step_move_route_toward_selected_frontier`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_selected_exit_edge_breaks_unknown_direction_ties`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_steps_into_unknown_when_current_position_is_frontier`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))`

### `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_uses_known_state_without_reading_unknown_cell_contents`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(choose_explore_then_exit_command(state, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))`

### `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_choose_known_target_step_applies_deterministic_tie_breaking`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(choose_known_target_step(Position(4, 0), [Position(4, 1), Position(5, 0), Position(3, 0)], known_cells=state.known_state.known_cells, objects=state.objects), (Position(4, 1), Direction.N))`; `self.assertEqual(choose_known_target_step(Position(4, 0), [Position(5, 0), Position(3, 0)], known_cells=state.known_state.known_cells, objects=state.objects), (Position(3, 0), Direction.W))`

### `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_first_known_route_step_uses_known_state_without_actual_map`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(first_known_route_step(Position(4, 0), Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects), Direction.N)`

### `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_iter_known_cardinal_neighbors_is_stable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(iter_known_cardinal_neighbors(Position(4, 0)), ((Direction.N, Position(4, 1)), (Direction.E, Position(5, 0)), (Direction.S, Position(4, -1)), (Direction.W, Position(3, 0))))`

### `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_known_passable_cell_rejects_impassable_terrain_and_celestial_objects`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertFalse(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects))`; `self.assertFalse(is_known_passable_cell(Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects))`; `self.assertFalse(is_known_passable_cell(Position(4, 3), known_cells=state.known_state.known_cells, objects=state.objects))`; `self.assertFalse(is_known_passable_cell(Position(5, 1), known_cells=state.known_state.known_cells, objects=state.objects))`; `self.assertTrue(is_known_passable_cell(Position(5, 2), known_cells=state.known_state.known_cells, objects=state.objects))`

### `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_known_passable_cell_uses_known_cells_only`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertTrue(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects))`; `self.assertFalse(is_known_passable_cell(Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects))`

### `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_route_on_known_cells_does_not_cross_undiscovered_cells`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(route_on_known_cells(Position(4, 0), Position(5, 2), known_cells=state.known_state.known_cells, objects=state.objects), (Direction.E, Direction.N, Direction.N))`; `self.assertIsNone(route_on_known_cells(Position(4, 0), Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects))`

### `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_route_on_known_cells_is_deterministic_for_same_input`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(first, (Direction.N, Direction.E))`; `self.assertEqual(first, second)`

### `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_salvage_is_treated_as_known_passable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertTrue(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_build_candidates_uses_known_cells_only`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(candidates, ())`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_falls_back_to_exit_greedy_when_no_object_candidates_exist`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_is_deterministic_for_same_input`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.W,)))`; `self.assertEqual(first, second)`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_known_unactivated_station_is_a_candidate`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_known_unconsumed_salvage_is_a_candidate`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_never_returns_move_to`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertIsNotNone(command)`; `self.assertNotEqual(command.command_type, 'MOVE_TO')`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_policy_name_is_stable`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(OBJECT_GREEDY_POLICY_NAME, 'OBJECT_GREEDY')`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_prioritizes_known_unconsumed_resource_cache`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='resource-cache-1'))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_rejected_object_is_not_retried`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_resource_cache_is_excluded_at_full_fuel`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_returns_interact_when_in_interaction_range`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_returns_single_step_move_route_when_out_of_range`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))`; `self.assertEqual(command.route, (Direction.N,))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_station_is_candidate_for_upgrade_even_when_fuel_is_full`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_station_is_excluded_at_full_fuel`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`

### `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_uses_known_state_without_actual_map`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_observation.SrsObservationTests.test_known_cell_at_returns_none_for_unseen_cell; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assertEqual(choose_object_greedy_command(state, contracts=self.contracts, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))`

### `srs.test_evaluate_policies.PolicyRunAggregationTests.test_same_run_list_returns_same_summary_regardless_of_input_order`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(first, second)`; `self.assertNotIn(str(REPO_ROOT), serialized)`; `self.assertNotIn('generated_at', serialized)`; `self.assertNotIn('hostname', serialized)`

### `srs.test_evaluate_policies.PolicyRunAggregationTests.test_summarizes_run_counts_rates_and_percentiles`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(summary['run_count'], 4)`; `self.assertEqual(summary['run_count_by_policy'][EXIT_GREEDY_POLICY_NAME], 1)`; `self.assertEqual(summary['run_count_by_policy'][OBJECT_GREEDY_POLICY_NAME], 2)`; `self.assertEqual(summary['run_count_by_cost_mode'], {'TURN_ONLY': 2, 'SHARED_FUEL': 2})`; `self.assertEqual(summary['run_count_by_outcome'], {'EXITED': 2, 'ABORTED_TURN_LIMIT': 1, 'ABORTED_NO_POLICY_ACTION': 1, 'RESOURCE_DEPLETED': 0, 'GENERATION_ERROR': 0})`; `self.assertEqual(summary['run_count_by_sector_type']['RIFT'], 1)`; `self.assertEqual(summary['exit_rate'], 0.5)`; `self.assertEqual(summary['median_srs_turn_count'], 7.0)`; `self.assertEqual(summary['p90_srs_turn_count'], 10)`; `self.assertEqual(summary['object_discovery_rate'], 0.75)`; `self.assertEqual(summary['object_acquisition_rate'], 0.75)`; `self.assertEqual(summary['station_use_rate'], 0.25)`; `self.assertEqual(summary['resource_use_rate'], 0.25)`; `self.assertEqual(summary['salvage_acquisition_rate'], 0.25)`; `self.assertEqual(summary['blocked_edge_attempt_rate'], 0.25)`; `self.assertEqual(summary['turn_limit_rate'], 0.25)`; `self.assertEqual(summary['no_policy_action_rate'], 0.25)`; `self.assertEqual(summary['turn_only_exit_rate'], 0.5)`; `self.assertEqual(summary['shared_fuel_exit_rate'], 0.5)`; `self.assertEqual(summary['turn_only_vs_shared_fuel_failure_delta'], 0.0)`; `self.assertEqual(summary['by_policy'][EXIT_GREEDY_POLICY_NAME]['exit_rate'], 1.0)`; `self.assertEqual(summary['by_cost_mode']['TURN_ONLY']['run_count'], 2)`; `self.assertEqual(summary['by_sector_type']['RESOURCE']['resource_use_rate'], 1.0)`; `self.assertEqual(summary['by_outcome']['ABORTED_NO_POLICY_ACTION']['run_count'], 1)`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_action_sequence_is_recorded_in_order`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.action_sequence, (first, second))`; `self.assertEqual(result.command_count, 2)`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_classifies_warp_exit_accepted_as_exited`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED)`; `self.assertEqual(result.command_count, 1)`; `self.assertEqual(result.action_sequence, (SrsCommand(command_type='WARP_EXIT', exit_direction=Direction.S),))`; `self.assertEqual(result.event_log[0].event_type, WARP_EXIT_ACCEPTED)`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_interact_rejected_does_not_end_run`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED)`; `self.assertEqual(result.event_log[0].event_type, INTERACT_REJECTED)`; `self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_max_commands_aborts_after_reaching_command_limit`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_TURN_LIMIT)`; `self.assertEqual(result.command_count, 1)`; `self.assertEqual(result.action_sequence, (SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)),))`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_max_srs_turn_aborts_before_querying_policy`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_TURN_LIMIT)`; `self.assertEqual(result.command_count, 0)`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_move_rejected_does_not_end_run`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED)`; `self.assertEqual(result.event_log[0].event_type, MOVE_REJECTED)`; `self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_policy_returning_no_action_aborts_run`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_NO_POLICY_ACTION)`; `self.assertEqual(result.command_count, 0)`; `self.assertEqual(result.event_log, ())`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_repeated_invalid_action_is_suppressed_as_no_policy_action`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_NO_POLICY_ACTION)`; `self.assertEqual(result.command_count, 1)`; `self.assertEqual(result.event_log[0].event_type, MOVE_REJECTED)`; `self.assertEqual(result.action_sequence, (repeated_command,))`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_same_input_produces_same_run_result`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(first, second)`

### `srs.test_evaluate_policies.PolicyRunLoopTests.test_warp_exit_rejected_does_not_end_run`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_run_srs_commands_accumulates_events; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.regression.test_srs_rejection_sequence.SrsRejectionSequenceTests.test_rejection_then_warp_preserves_event_order
- 旧直接assertion: `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED)`; `self.assertEqual(result.command_count, 2)`; `self.assertEqual(result.event_log[0].event_type, WARP_EXIT_REJECTED)`; `self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)`

### `srs.test_evaluate_policies.PolicyRunWriterTests.test_csv_writer_preserves_column_order_and_stable_sort`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(fieldnames, ['case_id', 'policy', 'sector_type', 'sector_seed', 'entry_edge', 'selected_exit_edge', 'cost_mode', 'outcome', 'srs_turn_count', 'command_count', 'final_fuel', 'max_fuel', 'objects_discovered', 'objects_acquired', 'station_used', 'resource_used', 'salvage_acquired', 'blocked_edge_attempt_count', 'observation_5x5_count', 'observation_3x3_count'])`; `self.assertEqual([row['case_id'] for row in rows], ['case-a', 'case-b'])`; `self.assertEqual(rows[0]['station_used'], '1')`; `self.assertEqual(rows[0]['resource_used'], '1')`; `self.assertEqual(rows[0]['objects_discovered'], '2')`; `self.assertEqual(rows[0]['objects_acquired'], '2')`; `self.assertEqual(rows[0]['observation_5x5_count'], '2')`; `self.assertEqual(rows[0]['observation_3x3_count'], '0')`; `self.assertEqual(rows[1]['salvage_acquired'], '1')`; `self.assertEqual(rows[1]['blocked_edge_attempt_count'], '1')`; `self.assertEqual(rows[1]['observation_3x3_count'], '1')`

### `srs.test_evaluate_policies.PolicyRunWriterTests.test_json_summary_writer_uses_fixed_top_level_keys_and_indent`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(list(payload.keys()), ['run_count', 'policies', 'conditions', 'metrics'])`; `self.assertTrue(text.startswith('{\n  "run_count": 2,\n  "policies": {\n'))`; `self.assertEqual(list(payload['conditions'].keys()), ['cost_modes', 'sector_types', 'outcomes'])`; `self.assertNotIn('generated_at', text)`; `self.assertNotIn(str(REPO_ROOT), text)`; `self.assertNotIn('PosixPath', text)`

### `srs.test_evaluate_policies.PolicyRunWriterTests.test_same_input_produces_same_csv_and_json`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(first_csv, second_csv)`; `self.assertEqual(first_json, second_json)`; `self.assertEqual(build_policy_summary_document(runs), build_policy_summary_document(list(reversed(runs))))`

### `srs.test_evaluate_policies.PolicyRunWriterTests.test_same_run_list_returns_same_summary_regardless_of_input_order`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: 親class PolicyRunAggregationTestsから継承: `self.assertEqual(first, second)`; `self.assertNotIn(str(REPO_ROOT), serialized)`; `self.assertNotIn('generated_at', serialized)`; `self.assertNotIn('hostname', serialized)`

### `srs.test_evaluate_policies.PolicyRunWriterTests.test_summarizes_run_counts_rates_and_percentiles`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: 親class PolicyRunAggregationTestsから継承: `self.assertEqual(summary['run_count'], 4)`; `self.assertEqual(summary['run_count_by_policy'][EXIT_GREEDY_POLICY_NAME], 1)`; `self.assertEqual(summary['run_count_by_policy'][OBJECT_GREEDY_POLICY_NAME], 2)`; `self.assertEqual(summary['run_count_by_cost_mode'], {'TURN_ONLY': 2, 'SHARED_FUEL': 2})`; `self.assertEqual(summary['run_count_by_outcome'], {'EXITED': 2, 'ABORTED_TURN_LIMIT': 1, 'ABORTED_NO_POLICY_ACTION': 1, 'RESOURCE_DEPLETED': 0, 'GENERATION_ERROR': 0})`; `self.assertEqual(summary['run_count_by_sector_type']['RIFT'], 1)`; `self.assertEqual(summary['exit_rate'], 0.5)`; `self.assertEqual(summary['median_srs_turn_count'], 7.0)`; `self.assertEqual(summary['p90_srs_turn_count'], 10)`; `self.assertEqual(summary['object_discovery_rate'], 0.75)`; `self.assertEqual(summary['object_acquisition_rate'], 0.75)`; `self.assertEqual(summary['station_use_rate'], 0.25)`; `self.assertEqual(summary['resource_use_rate'], 0.25)`; `self.assertEqual(summary['salvage_acquisition_rate'], 0.25)`; `self.assertEqual(summary['blocked_edge_attempt_rate'], 0.25)`; `self.assertEqual(summary['turn_limit_rate'], 0.25)`; `self.assertEqual(summary['no_policy_action_rate'], 0.25)`; `self.assertEqual(summary['turn_only_exit_rate'], 0.5)`; `self.assertEqual(summary['shared_fuel_exit_rate'], 0.5)`; `self.assertEqual(summary['turn_only_vs_shared_fuel_failure_delta'], 0.0)`; `self.assertEqual(summary['by_policy'][EXIT_GREEDY_POLICY_NAME]['exit_rate'], 1.0)`; `self.assertEqual(summary['by_cost_mode']['TURN_ONLY']['run_count'], 2)`; `self.assertEqual(summary['by_sector_type']['RESOURCE']['resource_use_rate'], 1.0)`; `self.assertEqual(summary['by_outcome']['ABORTED_NO_POLICY_ACTION']['run_count'], 1)`

### `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_cli_reports_ok_for_valid_reference`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(result.returncode, 0)`; `self.assertIn('Phase 2 SRS reference fixture: OK', result.stdout)`

### `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_cli_returns_nonzero_for_invalid_reference`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(result.returncode, 1)`; `self.assertIn('error:', result.stderr)`

### `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_final_expect_unknown_field_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_fixtures.SrsFixtureTests.test_fixture_runner_rejects_unknown_command_field; tests.regression.test_srs_fixture_contract.SrsFixtureContractTests.test_unknown_expect_field_matches_baseline
- 旧直接assertion: `self.assert_invalid('unknown field')`

### `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_missing_fixture_file_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_fixtures.SrsFixtureTests.test_all_fixture_json_loads; tests.regression.test_srs_fixture_contract.SrsFixtureContractTests.test_missing_fixture_path_fails
- 旧直接assertion: `self.assert_invalid('fixture file not found')`

### `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_missing_required_case_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_fixtures.SrsFixtureTests.test_required_fixture_set_exists; tests.unit.srs.test_fixtures.SrsFixtureTests.test_all_fixture_json_loads
- 旧直接assertion: `self.assert_invalid('missing required cases')`

### `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_nebula_discovered_count_mismatch_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.regression.test_srs_fixture_contract.SrsFixtureContractTests.test_nebula_discovered_count_in_final_state_and_summary
- 旧直接assertion: `self.assert_invalid('discovered_count expected 10')`

### `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_turn_only_vs_shared_fuel_delta_mismatch_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_consumes_ceil_raw_cost_div_10; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only; tests.regression.test_srs_fixture_contract.SrsFixtureContractTests.test_cost_modes_fuel_delta_against_fixture
- 旧直接assertion: `self.assert_invalid('fuel delta expected 3')`

### `srs.test_validate_phase2_results.Phase2ReferenceValidationTests.test_valid_reference_is_accepted`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_fixtures.SrsFixtureTests.test_required_fixture_set_exists; tests.unit.srs.test_fixtures.SrsFixtureTests.test_all_fixture_json_loads
- 旧直接assertion: `self.assertEqual(summary['case_count'], 19)`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_7x7_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_contracts.SrsContractTests.test_load_srs_generation_reads_map_sizes; tests.unit.srs.test_contracts.SrsContractTests.test_generation_v1_and_mismatched_baseline_are_rejected; tests.unit.srs.test_contracts.SrsContractTests.test_generation_rejects_invalid_map_sizes; tests.unit.srs.test_generate.SrsGenerateTests.test_rejects_non_9x9_size
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, '9x9 and 11x11')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_arrival_position_mismatch_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_internal_edge_positions_are_lower_left_origin; tests.unit.srs.test_generate.SrsGenerateTests.test_entry_edge_blocked_is_rejected
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'fixed ingress positions')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_asteroid_constraint_divisor_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_attempt_seed_payload_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'attempt_seed contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_blocked_edge_warp_permission_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_blocked_edge_has_no_warp_flags; tests.unit.srs.test_generate.SrsGenerateTests.test_board_edges_remain_passable_for_multiple_seeds_and_rift_corners; tests.unit.srs.test_generate.SrsGenerateTests.test_north_blocked_edge_line_is_rift_barrier; tests.unit.srs.test_generate.SrsGenerateTests.test_south_blocked_edge_line_is_rift_barrier
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'blocked-edge / outer-edge contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_board_edge_warp_permission_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_blocked_edge_has_no_warp_flags; tests.unit.srs.test_generate.SrsGenerateTests.test_board_edges_remain_passable_for_multiple_seeds_and_rift_corners; tests.unit.srs.test_generate.SrsGenerateTests.test_north_blocked_edge_line_is_rift_barrier; tests.unit.srs.test_generate.SrsGenerateTests.test_south_blocked_edge_line_is_rift_barrier
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'blocked-edge / outer-edge contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_boundary_terrain_cannot_be_classified_by_profile`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_blocked_edge_has_no_warp_flags; tests.unit.srs.test_generate.SrsGenerateTests.test_board_edges_remain_passable_for_multiple_seeds_and_rift_corners; tests.unit.srs.test_generate.SrsGenerateTests.test_north_blocked_edge_line_is_rift_barrier; tests.unit.srs.test_generate.SrsGenerateTests.test_south_blocked_edge_line_is_rift_barrier
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'exclude boundary terrain')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_cli_returns_nonzero_and_error_for_invalid_contract`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(result.returncode, 1)`; `self.assertIn('error:', result.stderr)`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_constraint_chebyshev_distance_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_derived_seed_payload_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'derived_seed_encoding contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_fallback_enabled_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'fallback maps must be disabled')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_generation_report_required_field_missing_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'generation report required_fields')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_gravity_constraint_min_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_inverted_range_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'min <= max')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_legacy_name_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'forbidden term WALL')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_missing_required_placement_constraint_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'placement_constraints contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_movement_rule_reference_missing_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'movement_rule_reference')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_planet_count_mismatch_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_planet_count_for_9x9_is_two; tests.unit.srs.test_generate.SrsGenerateTests.test_star_exactly_one
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'PLANET range contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_required_terrain_min_zero_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'required terrain DEBRIS min must be 1 or more')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_resource_constraint_operator_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_retry_count_not_64_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, '64-attempt window')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_retry_seed_source_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'retry.seed_source contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_rift_distortion_on_other_profile_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'RIFT_DISTORTION must be required only')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_seed_digest_byte_order_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'seed_encoding contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_seed_encoding_serialization_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'seed_encoding contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_special_terrain_limit_violation_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'special_terrain_limit contract mismatch')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_station_floor_reservation_radius_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_unconditional_barrier_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_generate.SrsGenerateTests.test_blocked_edge_has_no_warp_flags; tests.unit.srs.test_generate.SrsGenerateTests.test_board_edges_remain_passable_for_multiple_seeds_and_rift_corners; tests.unit.srs.test_generate.SrsGenerateTests.test_north_blocked_edge_line_is_rift_barrier; tests.unit.srs.test_generate.SrsGenerateTests.test_south_blocked_edge_line_is_rift_barrier
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'boundary_terrain_contract')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_valid_contract_is_accepted`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_contracts.SrsContractTests.test_load_srs_generation_reads_map_sizes; tests.unit.srs.test_contracts.SrsContractTests.test_generation_v1_and_mismatched_baseline_are_rejected; tests.unit.srs.test_contracts.SrsContractTests.test_generation_rejects_invalid_map_sizes; tests.unit.srs.test_generate.SrsGenerateTests.test_rejects_non_9x9_size
- 旧直接assertion: なし（例外context・helper等は別確認）

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_warp_distance_constraint_missing_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'constraint_definitions')`

### `srs.test_validate_phase2_srs_generation.Phase2SrsGenerationValidationTests.test_warp_point_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertRaisesRegex(validator.ValidationError, 'forbidden term WARP_POINT')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_baseline_cost_mode_mismatch_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_contracts.SrsContractTests.test_load_movement_contract_accepts_repository_file; tests.unit.srs.test_contracts.SrsContractTests.test_rejects_legacy_local_3x3_in_movement_contract; tests.unit.srs.test_contracts.SrsContractTests.test_load_default_contracts_cross_checks_baseline; tests.unit.srs.test_contracts.SrsContractTests.test_movement_rejects_schema_and_baseline_mismatches
- 旧直接assertion: `self.assert_invalid('baseline.cost_mode')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_cli_reports_ok_for_valid_contract`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(result.returncode, 0)`; `self.assertIn('Phase 2 SRS movement contract: OK', result.stdout)`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_cli_returns_nonzero_and_error_for_invalid_contract`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assertEqual(result.returncode, 1)`; `self.assertIn('error:', result.stderr)`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_collision_cell_cost_consumption_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_stop_before_first_blocked_cell; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_first_blocked_cell_costs_zero_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only
- 旧直接assertion: `self.assert_invalid('collision cell cost')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_legacy_local_3x3_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_contracts.SrsContractTests.test_load_movement_contract_accepts_repository_file; tests.unit.srs.test_contracts.SrsContractTests.test_rejects_legacy_local_3x3_in_movement_contract; tests.unit.srs.test_contracts.SrsContractTests.test_load_default_contracts_cross_checks_baseline; tests.unit.srs.test_contracts.SrsContractTests.test_movement_rejects_schema_and_baseline_mismatches
- 旧直接assertion: `self.assert_invalid('forbidden term LOCAL_3X3')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_legacy_wall_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assert_invalid('forbidden term WALL')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_missing_log_event_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_payload_contains_fuel_before_and_after; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interaction_log_fields; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_event_payload_fields
- 旧直接assertion: `self.assert_invalid('required events mismatch')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_missing_metric_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assert_invalid('evaluation_metrics mismatch')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_missing_movement_rule_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assert_invalid('three comparison rules')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_move_to_actual_map_access_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_rejects_unknown_target; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_to_uses_known_cells_bfs_neighbor_order; tests.unit.srs.test_movement.SrsMovementTests.test_move_to_uses_known_map_when_actual_differs
- 旧直接assertion: `self.assert_invalid('known state only')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_movement_points_carryover_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_step_position_moves_north_by_increasing_y; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_route_consumes_one_turn; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_route_executes_longest_prefix_within_budget; tests.unit.srs.test_movement.SrsMovementTests.test_route_budget_resets_each_command; tests.unit.srs.test_movement.SrsMovementTests.test_route_rejects_non_cardinal_direction
- 旧直接assertion: `self.assert_invalid('must not carry over')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_movement_points_diagonal_allowed_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_step_position_moves_north_by_increasing_y; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_route_consumes_one_turn; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_move_route_executes_longest_prefix_within_budget; tests.unit.srs.test_movement.SrsMovementTests.test_route_budget_resets_each_command; tests.unit.srs.test_movement.SrsMovementTests.test_route_rejects_non_cardinal_direction
- 旧直接assertion: `self.assert_invalid('4-directional')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_nebula_observation_size_mismatch_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_nebula_reveals_3x3; tests.unit.srs.test_observation.SrsObservationTests.test_local_movement_floor_reveals_5x5; tests.unit.srs.test_observation.SrsObservationTests.test_observation_area_clips_at_map_edge
- 旧直接assertion: `self.assert_invalid('nebula_size must be 3')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_raw_budget_mismatch_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_contracts.SrsContractTests.test_load_movement_contract_accepts_repository_file; tests.unit.srs.test_contracts.SrsContractTests.test_rejects_legacy_local_3x3_in_movement_contract; tests.unit.srs.test_contracts.SrsContractTests.test_load_default_contracts_cross_checks_baseline; tests.unit.srs.test_contracts.SrsContractTests.test_movement_rejects_schema_and_baseline_mismatches
- 旧直接assertion: `self.assert_invalid('movement_cost_budget_raw must be 40')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_rejected_command_turn_consumption_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_rejected_command_no_turn_no_observation; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_interact_rejected_does_not_consume_turn; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn
- 旧直接assertion: `self.assert_invalid('rejected command must not consume turn')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_resource_total_refuel_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assert_invalid('RESOURCE_CACHE sector total')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_resource_zero_refuel_consumption_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_resource_cache_full_fuel_does_not_consume; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_station_reusable
- 旧直接assertion: `self.assert_invalid('zero-refuel RESOURCE_CACHE')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_salvage_effect_not_deferred_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assert_invalid('SALVAGE must be deferred placeholder')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_schema_version_mismatch_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_contracts.SrsContractTests.test_load_movement_contract_accepts_repository_file; tests.unit.srs.test_contracts.SrsContractTests.test_rejects_legacy_local_3x3_in_movement_contract; tests.unit.srs.test_contracts.SrsContractTests.test_load_default_contracts_cross_checks_baseline; tests.unit.srs.test_contracts.SrsContractTests.test_movement_rejects_schema_and_baseline_mismatches
- 旧直接assertion: `self.assert_invalid('movement_schema_version must be 1')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_station_not_reusable_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_resource_cache_full_fuel_does_not_consume; tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_station_reusable
- 旧直接assertion: `self.assert_invalid('STATION must be reusable')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_stop_before_first_blocked_no_turn_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_stop_before_first_blocked_cell; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_first_blocked_cell_costs_zero_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_shared_fuel_partial_blocked_counts_passable_cells_only
- 旧直接assertion: `self.assert_invalid('first blocked movement must consume turn')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_thrust_direction_turning_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assert_invalid('THRUST must forbid turns')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_turn_only_fuel_consumption_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_turn_only_does_not_consume_fuel; tests.unit.srs.test_engine_movement.SrsEngineMovementTests.test_fuel_delta_for_turn_only_is_zero
- 旧直接assertion: `self.assert_invalid('TURN_ONLY must not consume LRS fuel')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_valid_contract_is_accepted`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_contracts.SrsContractTests.test_load_movement_contract_accepts_repository_file; tests.unit.srs.test_contracts.SrsContractTests.test_rejects_legacy_local_3x3_in_movement_contract; tests.unit.srs.test_contracts.SrsContractTests.test_load_default_contracts_cross_checks_baseline; tests.unit.srs.test_contracts.SrsContractTests.test_movement_rejects_schema_and_baseline_mismatches
- 旧直接assertion: なし（例外context・helper等は別確認）

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_vector_angle_origin_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assert_invalid('angle origin')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_vector_path_resolution_mismatch_is_rejected`
- 分類: 履歴
- 台帳の現行ID: 履歴
- 旧直接assertion: `self.assert_invalid('SUPERCOVER_LINE')`

### `srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.test_warp_exit_no_turn_is_rejected`
- 分類: 代替
- 台帳の現行ID: tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_consumes_turn_on_success; tests.unit.srs.test_engine_warp.SrsEngineWarpTests.test_warp_exit_rejected_does_not_consume_turn
- 旧直接assertion: `self.assert_invalid('accepted warp/exit must consume turn')`

## 追加の照合済み範囲（個別assertion、関連caseは分割先を明記）（再評価前の履歴。最新判定は冒頭と判定台帳を優先）

- `test_clean_command_input_removes_backspace_del_and_control_chars`: 同じ二入力と期待値を `tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands` が直接比較。
- `test_script_entrypoint_starts_with_seed_42`, `test_missing_seed_prints_help_without_starting_game`, `test_invalid_seed_exits_with_argparse_error`, `test_initial_display_snapshot_contains_expected_sections_in_order`, `test_response_section_order`: `tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline` が両入口の完全stdout/stderr/exitを#74 JSON baselineと比較。入口名だけ正規化。旧不正値 `oops` と新不正値 `invalid` の具体文字は異なり、argparseの一般拒否契約を比較している。旧入口自体の廃止は#79採用。
- `test_create_integrated_game_creates_lrs_and_srs`, `test_create_integrated_game_discovers_lower_left_sensor_window`, `test_initial_board_edges_have_no_warp_flags`: `tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations` がseed42初期gameのLRS/SRS全状態を固定観測と比較し、`tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline` がseed42開始summaryを比較。対象のPosition/既知cell/board_edges/warp_flagsは固定観測に含まれる。
- `test_resource_sector_places_resource_cache`, `test_base_sector_places_station`: 固定観測比較は対応sectorの作成直後・操作前後の全SRS状態（cell.object_id、objects.object_typeを含む）を比較する。移行後の固定JSONにこれらの期待値がある。
- `test_known_routes_do_not_override_actual_open_edge`, `test_exit_from_non_center_edge_warp_is_accepted`: `tests.integration.test_game.IntegratedGameTests.test_exit_non_center_edge_uses_actual_open_route` はactual open、known RIFT、SRS(8,0)を同時に設定し、accepted、LRS(2,1)、SRS(0,4)を検証する。旧前者はSRS(8,4)で、完全同一座標のknown RIFT + actual openは単独では未検証。
- `test_exit_south_from_initial_position_is_rejected_by_lrs_bounds`, `test_exit_west_from_initial_position_is_rejected_by_lrs_bounds`: `tests.integration.test_game.IntegratedGameTests.test_initial_corner_rejects_south_and_west` が初期cornerのS/Wで両状態の不変とWARP_REJECTED reasonを検証し、`tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game` が同初期cornerにCLI実操作しaccepted=Falseと各文面を検証。状態とCLI結果は別testの2実行で比較。
- `test_exit_out_of_bounds_rejected_by_source_warp_contract`: `test_east_board_edge_rejects_warp_before_generation` が(8,8)のE方向・board edge・生成非呼出とgame拒否を確認、`test_exit_rejection_messages_with_real_game` が同境界のCLI accepted=False・汎用E拒否を確認。game/CLIは別実行。
- `test_enemy_drop_salvage_uses_payload_value`: `tests.unit.game.test_sector_mixed.MixedSectorTests.test_enemy_drop_salvage_value_is_used_by_integrated_interact` がtier3/4で実INTERACTのacceptedとenergy/salvageを比較、`tests.unit.cli.test_main.CliTests.test_salvage_display_and_enemy_drop_values` が同2値で実CLI結果のaccepted・summaryを比較。
- `test_repeated_resource_cache_interact_is_rejected_after_consumption`: `tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last` は同cacheで初回CLI accepted・再操作false・already consumedを確認。
- `test_readme_mentions_integrated_cli`: `tests.unit.cli.test_main.CliTests.test_readme_describes_current_entry` は採用された新入口2つをREADMEから確認。旧パスの一致は恒久shimを設けない採用方針により履歴。
- `test_exit_from_non_center_edge_warp_is_accepted`: SRS(8,0)でEXIT E後の実LRS.position=(2,1)・SRS.position=(0,4)を旧は確認。`tests.integration.test_game.IntegratedGameTests.test_exit_non_center_edge_uses_actual_open_route` は result.lrs_after/srs_after を確認するが実stateを直接assertしない。対象 `tests/integration/test_game.py`、同caseで実stateを直接比較し単体・標準suiteを実行。
- `test_actual_rift_rejected_despite_unknown_or_open_route`: BASE(4,4)→Nのactual RIFT、known未設定/OPEN × WARP通常拒否/成功偽装の4条件で旧はCLI拒否文面・両状態不変・生成非呼出を確認。現行game `test_actual_rift_rejects_unknown_and_open_known_route` は4条件だがNORMAL(1,1)→E、CLI `test_exit_rejection_messages_with_real_game` はBASE(4,4)で文面を確認するがknown OPEN・両状態・生成非呼出を比較しない。対象 `tests/unit/cli/test_main.py`、旧4条件でaccepted/summary/LRS deepcopy/SRS identity/生成非呼出を同caseに追加し個別・標準suite。
- `test_interact_rejects_out_of_range_and_full_cache`: 旧は斜めstation(5,5)・player(4,4)の実CLI INTERACTについてaccepted=False、`SRS=(5,5)` 文面、SRS非呼出を同時確認。現行は斜めtarget判定、mock targetの非呼出、mock game resultの座標文面が各別。対象 `tests/unit/cli/test_main.py`、非対象5種類の実INTERACTを検証する際に斜めstationの座標文面も確認、個別・標準suite。
- 複数旧IDに共通するCLI/game境界: `test_fixed_game_observation_summaries` は実CLI結果asdict/lastを固定観測と比較するが、実行後の `session.game` 状態を比較しない。game層 `test_fixed_integrated_observations` は別実行で全状態を比較する。旧 `test_exit_rejected_without_matching_warp_flag`, `test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west`, `test_interact_rejected_without_object_or_position_change`, `test_resource_cache_interact_accepted_without_changing_lrs`, `test_station_interact_accepted_without_changing_lrs`, `test_exit_preserves_ship_state_and_generation_failure_is_atomic` は同一CLI実行でstateと結果を比較。対象 `tests/unit/cli/test_main.py` のbaseline caseで実CLI操作後のLRS/SRS状態をrecord.afterと比較し、例外時のbefore/after不変も検証。既存のgame層別実行とは区別する。対象test・標準suiteを実行。

## 残余7 IDの扱い（再評価前の履歴。最新判定は冒頭と判定台帳を優先）

- `test_parser_normalizes_commands`, `test_readline_unicode_decode_error_ends_session_without_traceback`, `test_unknown_command_rejected_without_crash`, `test_exit_invalid_direction_rejected_without_changing_positions`: 既報の不足6項目に記録済み。残る旧assertionのうち正常parser 6入力、decode error時exit/diagnostic/prompt、UNKNOWNの拒否/summary/位置不変、EXIT Xの座標不変/拒否文言は現行 `tests.unit.cli.test_main.CliTests` と `tests.integration.test_game.IntegratedGameTests` の対応testで分割確認。CLI結果とgame状態を同一実行で検証していない境界は上記複数旧ID共通の不足と同様に未確認。
- `test_repeated_direction_commands_never_move_lrs`: 旧E→Eの2回ともacceptedとLRS不変。現行gameはE,N,W,Sの各LRS不変のみ、既存CLIはE単回。親が同条件の欠落を別途記録済み。
- `test_observation_failure_does_not_commit_transition`: 現行 `tests.integration.test_game.IntegratedGameTests.test_exit_warp_rejection_and_generation_failures_preserve_state` はreveal失敗時gameの両状態不変を確認、旧CLIのlast summary不変は親が欠落として別途記録済み。
- `test_generation_observation_reproducibility_and_initial_fuel`: 旧seed42の再生成map/objects、fuel 16/16、visited、persistent/discovered同値は `tests.unit.game.test_sector.SectorTests.test_generation_observation_reproducibility_and_ship_carryover` が同条件でassert。`known_cells` のkey集合とdiscovered集合の一致は同testで明示されないが、seed42固定観測を全SRS状態として比較する `tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations` が各値を固定する。後者は旧不変条件の直接比較ではなく固定値比較という差がある。

## カテゴリ別の追加照合（再評価前の履歴。最新判定は冒頭と判定台帳を優先）

- **C 11件**: 旧evaluation case生成と選別済みcase集合のassertを読み、仕様として固定しないcase固有値と、現行のobserved state・persistent state・fuel mode・descriptorのテストを区別した。`revisit_resource_consumed_9x9.json` のexpect検証は `_validate_expectations` によってID配列を完全比較する。`srs_movement.md` はpersistent consumed/activatedを要求するがvisited復元は要求していない。case構築の燃料2等を完成仕様としない。上記の現行7テストと関連fixtureを確認したが、他helper/個別パラメータの完全意味同値は未確認。
- **P 42件**: 旧routing helperと3種policyの選択・探索・tie-break等のassertを読み、対応表Pに従いpolicy戦略自体は履歴、現行のknown-state MOVE_TOを独立契約として扱った。`srs_movement.md` のtargetがdiscoveredであること・4方向・安定tie-breakと、4つの指定現行テストのassertは整合。未知actualセル比較で経路外 `(0,0)` のみを変更するfixtureが、その表の前提に対応することも確認。全map/obstacleの一般性は未証明。
- **L 10件**: 旧loopのoutcome・command_count・再試行抑止は履歴、現行のWARP/MOVE/INTERACTの拒否・event順・turnは個別engineテストへ分ける方針を確認。連続 WARP 拒否→受理については上記1のようにbaselineの完全な比較が未確認。`srs_warp.md` の許可集合・warp flagと `srs_movement.md` のrejected no-turn/accepted +1と矛盾する契約を追加しない。
- **F 6件**: 旧reference19件/旧schema/validator出力と現行fixtureの契約を区別。F1の37ファイル必須集合に `srs_objects.md` §9の9 fixtureがすべて含まれることを実行時に確認。F2/F3は上記 `test_missing_fixture_file_is_rejected` と `test_final_expect_unknown_field_is_rejected` の比較範囲、F4は既知数9とsummary9、F5は同一入力の両mode final fuel 5/4・payload delta 0/-1を直接確認。F3に旧schemaの未知field拒否を持ち込まない。
- **R/H 旧validator計58件**: 各generation/movement testの直接assert・`assert_invalid` の文言と対応表のH/Rの目的を照合。Rはloader/engineの現在保証、Hは旧validator schema/文言であり、同じ拒否を現行loaderに仮定しない。生成profileは `srs_map_generation.md` のdeferredに従い、旧数値を確定扱いしない。旧SALVAGE deferred placeholder拒否は `srs_objects.md` の回収選択仕様と区別した。Rについて指定現行テストの直接assertを確認し、正確な7x7入力未assertを上記 `test_7x7_is_rejected` として特定。上記2の部分停止turn等と、旧固定baselineの比較証拠は未確認。

## 旧暫定の全53 ID分類（最新判定は判定台帳を優先）

`不足あり` は本文または前回監査に具体的assertionを記録。`分割・固定観測` は複数testの別実行または旧固定JSONと全状態比較を経由するため、単一実行で旧全assertionを直接比較したことを意味しない。`対応確認` は旧直接assertion・対象現行メソッドを目視対照したが、テストが呼ぶ全実装・helperに関する意味的保証や将来挙動を証明しない。旧53のhelper生成条件と現行fixtureの微差は前節も参照。

| 旧ID | 判定 | 直接の現行参照 |
|---|---|---|
| `test_integrated_play.IntegratedPlayCliTests.test_actual_rift_rejected_despite_unknown_or_open_route` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_actual_rift_rejects_unknown_and_open_known_route; tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game |
| `test_integrated_play.IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges` | 不足あり | tests.unit.game.test_sector.SectorTests.test_all_symbols_keep_profiles_with_rift_edges |
| `test_integrated_play.IntegratedPlayCliTests.test_base_sector_places_station` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations |
| `test_integrated_play.IntegratedPlayCliTests.test_clean_command_input_removes_backspace_del_and_control_chars` | 対応確認 | tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands |
| `test_integrated_play.IntegratedPlayCliTests.test_consumed_resource_cache_symbol_is_visible_after_player_moves_off_cell` | 対応確認 | tests.unit.cli.test_main.CliTests.test_consumed_resource_cache_display |
| `test_integrated_play.IntegratedPlayCliTests.test_create_integrated_game_creates_lrs_and_srs` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline |
| `test_integrated_play.IntegratedPlayCliTests.test_create_integrated_game_discovers_lower_left_sensor_window` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations |
| `test_integrated_play.IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric` | 不足あり | tests.unit.game.test_sector.SectorTests.test_descriptors_follow_actual_topology_and_are_symmetric |
| `test_integrated_play.IntegratedPlayCliTests.test_direction_command_moves_only_srs` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic; tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands; tests.unit.cli.test_main.CliTests.test_move_input_and_summary |
| `test_integrated_play.IntegratedPlayCliTests.test_enemy_drop_salvage_uses_payload_value` | 分割・固定観測 | tests.unit.game.test_sector_mixed.MixedSectorTests.test_enemy_drop_salvage_value_is_used_by_integrated_interact; tests.unit.cli.test_main.CliTests.test_salvage_display_and_enemy_drop_values |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_exit_success_event_order_and_ship_state; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_bounds_defense_rejects_even_if_warp_engine_accepts` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_exit_defends_bounds_and_actual_rift_after_accepted_warp; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_from_non_center_edge_warp_is_accepted` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_exit_non_center_edge_uses_actual_open_route |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_invalid_direction_rejected_without_changing_positions` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_exit_invalid_direction_and_empty_warp_events; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_out_of_bounds_rejected_by_source_warp_contract` | 分割・固定観測 | tests.integration.test_game.IntegratedGameTests.test_east_board_edge_rejects_warp_before_generation; tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_preserves_ship_state_and_generation_failure_is_atomic` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_exit_success_event_order_and_ship_state; tests.integration.test_game.IntegratedGameTests.test_exit_warp_rejection_and_generation_failures_preserve_state |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_rejected_without_matching_warp_flag` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_exit_warp_rejection_and_generation_failures_preserve_state; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_south_from_initial_position_is_rejected_by_lrs_bounds` | 分割・固定観測 | tests.integration.test_game.IntegratedGameTests.test_initial_board_boundaries_reject_exit_before_generation; tests.integration.test_game.IntegratedGameTests.test_initial_corner_rejects_south_and_west; tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game |
| `test_integrated_play.IntegratedPlayCliTests.test_exit_west_from_initial_position_is_rejected_by_lrs_bounds` | 分割・固定観測 | tests.integration.test_game.IntegratedGameTests.test_initial_board_boundaries_reject_exit_before_generation; tests.integration.test_game.IntegratedGameTests.test_initial_corner_rejects_south_and_west; tests.unit.cli.test_main.CliTests.test_exit_rejection_messages_with_real_game |
| `test_integrated_play.IntegratedPlayCliTests.test_generated_objects_interaction_lifecycle` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_generated_objects_lifecycle_and_default_choices; tests.unit.cli.test_main.CliTests.test_generated_interactions_display_lifecycle |
| `test_integrated_play.IntegratedPlayCliTests.test_generation_observation_reproducibility_and_initial_fuel` | 分割・固定観測 | tests.unit.game.test_sector.SectorTests.test_generation_observation_reproducibility_and_ship_carryover; tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations |
| `test_integrated_play.IntegratedPlayCliTests.test_help_does_not_change_state_and_lists_future_commands` | 対応確認 | tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary |
| `test_integrated_play.IntegratedPlayCliTests.test_hud_last_updates_after_exit` | 対応確認 | tests.unit.cli.test_main.CliTests.test_last_hud_for_move_and_exit |
| `test_integrated_play.IntegratedPlayCliTests.test_hud_last_updates_after_move` | 対応確認 | tests.unit.cli.test_main.CliTests.test_last_hud_for_move_and_exit |
| `test_integrated_play.IntegratedPlayCliTests.test_initial_board_edges_have_no_warp_flags` | 分割・固定観測 | tests.unit.game.test_sector.SectorTests.test_descriptors_follow_actual_topology_and_are_symmetric; tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations |
| `test_integrated_play.IntegratedPlayCliTests.test_initial_display_snapshot_contains_expected_sections_in_order` | 分割・固定観測 | tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline |
| `test_integrated_play.IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_interact_selects_consumed_same_cell_before_stations_without_fallback; tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range; tests.unit.cli.test_main.CliTests.test_consumed_candidate_rejection_contains_identity |
| `test_integrated_play.IntegratedPlayCliTests.test_interact_enemy_presence_rejects_before_target_search` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_interact_rejects_enemy_before_target_search; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events |
| `test_integrated_play.IntegratedPlayCliTests.test_interact_parser_and_help` | 対応確認 | tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands; tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary |
| `test_integrated_play.IntegratedPlayCliTests.test_interact_rejected_without_object_or_position_change` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries |
| `test_integrated_play.IntegratedPlayCliTests.test_interact_rejects_out_of_range_and_full_cache` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range; tests.integration.test_game.IntegratedGameTests.test_no_target_rejects_without_calling_srs; tests.integration.test_game.IntegratedGameTests.test_full_resource_cache_rejects_without_consuming; tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events |
| `test_integrated_play.IntegratedPlayCliTests.test_invalid_seed_exits_with_argparse_error` | 分割・固定観測 | tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline |
| `test_integrated_play.IntegratedPlayCliTests.test_known_routes_do_not_override_actual_open_edge` | 分割・固定観測 | tests.integration.test_game.IntegratedGameTests.test_exit_non_center_edge_uses_actual_open_route |
| `test_integrated_play.IntegratedPlayCliTests.test_look_does_not_change_state` | 対応確認 | tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary |
| `test_integrated_play.IntegratedPlayCliTests.test_missing_seed_prints_help_without_starting_game` | 分割・固定観測 | tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline |
| `test_integrated_play.IntegratedPlayCliTests.test_mixed_profile_entry_observation_and_hidden_rift` | 不足あり | tests.unit.game.test_sector_mixed.MixedSectorTests.test_mixed_profile_entry_observation_and_objects; tests.unit.cli.test_main.CliTests.test_mixed_sector_entry_hides_unknown_rift |
| `test_integrated_play.IntegratedPlayCliTests.test_move_invalid_direction_rejected_without_changing_positions` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic; tests.unit.cli.test_main.CliTests.test_rejections_and_empty_events |
| `test_integrated_play.IntegratedPlayCliTests.test_move_route_comma_syntax_moves_only_srs` | 対応確認 | tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic; tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands; tests.unit.cli.test_main.CliTests.test_move_input_and_summary |
| `test_integrated_play.IntegratedPlayCliTests.test_move_route_whitespace_syntax_moves_only_srs` | 対応確認 | tests.integration.test_game.IntegratedGameTests.test_move_route_moves_only_srs_and_invalid_direction_is_atomic; tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands; tests.unit.cli.test_main.CliTests.test_move_input_and_summary |
| `test_integrated_play.IntegratedPlayCliTests.test_non_targets_and_distant_pickups_are_excluded` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_target_selection_order_and_range; tests.integration.test_game.IntegratedGameTests.test_no_target_rejects_without_calling_srs |
| `test_integrated_play.IntegratedPlayCliTests.test_observation_failure_does_not_commit_transition` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_exit_warp_rejection_and_generation_failures_preserve_state |
| `test_integrated_play.IntegratedPlayCliTests.test_parser_normalizes_commands` | 不足あり | tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands |
| `test_integrated_play.IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback` | 不足あり | tests.unit.cli.test_main.CliTests.test_decode_error_exits_cleanly |
| `test_integrated_play.IntegratedPlayCliTests.test_readme_mentions_integrated_cli` | 対応確認 | tests.unit.cli.test_main.CliTests.test_readme_describes_current_entry |
| `test_integrated_play.IntegratedPlayCliTests.test_repeated_direction_commands_never_move_lrs` | 不足あり | tests.integration.test_game.IntegratedGameTests.test_repeated_moves_never_change_lrs; tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands |
| `test_integrated_play.IntegratedPlayCliTests.test_repeated_resource_cache_interact_is_rejected_after_consumption` | 対応確認 | tests.integration.test_game.IntegratedGameTests.test_resource_interaction_consumes_once_and_keeps_lrs_position; tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last |
| `test_integrated_play.IntegratedPlayCliTests.test_resource_cache_interact_accepted_without_changing_lrs` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_resource_interaction_consumes_once_and_keeps_lrs_position; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries; tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last |
| `test_integrated_play.IntegratedPlayCliTests.test_resource_sector_places_resource_cache` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations |
| `test_integrated_play.IntegratedPlayCliTests.test_response_section_order` | 分割・固定観測 | tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline |
| `test_integrated_play.IntegratedPlayCliTests.test_script_entrypoint_starts_with_seed_42` | 分割・固定観測 | tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline |
| `test_integrated_play.IntegratedPlayCliTests.test_station_interact_accepted_without_changing_lrs` | 分割・固定観測 | tests.regression.test_game_baseline.IntegratedBaselineTests.test_fixed_integrated_observations; tests.integration.test_game.IntegratedGameTests.test_station_interaction_activates_without_movement; tests.unit.cli.test_main.CliTests.test_fixed_game_observation_summaries; tests.unit.cli.test_main.CliTests.test_resource_and_station_summary_and_last |
| `test_integrated_play.IntegratedPlayCliTests.test_status_does_not_change_state` | 対応確認 | tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary |
| `test_integrated_play.IntegratedPlayCliTests.test_unknown_command_rejected_without_crash` | 不足あり | tests.unit.cli.test_main.CliTests.test_cli_owned_commands_do_not_mutate_state_or_summary |

## 維持386件のhelper・fixture追跡追加

- 旧SRS維持21旧テストmoduleを台帳の新テストmoduleへ対応付け、旧moduleのトップレベルhelperとclass内の非test method（`setUp`, `setUpClass`, assertion helperを含む）をAST比較した。直接helperの比較により、上記の「全helper未確認」からこの範囲を前進させた。
- `test_engine_movement` の共有helper `replace_cell_terrain`, `place_object`, `_clear_objects`, `_build_map`, `reveal_all_for_move_to`, `reveal_positions` は `tests/support/srs_state.py` とAST一致。`make_state` はroot指定default loaderを引数なしpackage資源loaderへ移した点以外は同一。`test_engine_warp`、`test_observation` のそれぞれのローカル `make_state` も同じloader呼出のみ変更し、`replace_cell` / `replace_cell_terrain` は同じ。
- 旧 `test_integrated_combat` の `combat_state`, `enemy` は `tests/support/srs_combat.py` とAST一致。旧encounter balanceの2 helper、fixture regressionの `run_named_fixture`, `event_types`, `primary_outcome`、generationの `summarize_state`, `_iter_cells`, `_edge_positions` は対応テスト内で同じAST。
- classのsetup差は12 classで旧root指定 `load_default_contracts(REPO_ROOT)` 等を引数なしへ変更、contracts classの `setUp` は配布資源を一時 `srs/` にコピー追加、manual eval helper `_summary_lines_for_fixture` はfixture pathのみ変更。SRS renderのclassは新 `test_known_render.py` / `test_srs_render.py` に分割されており、display用5 helperは後者に同一で、前者の10テストが使う `_row_for_internal_y`, `_replace_cell` も旧と同一。なおファイル単位でhelperが欠けるように見えるだけで、対応testが使わないhelperを新ファイルに重複させる必要はない。
- SRS snapshot提供関数 `make_srs_display_snapshot_state`, `make_srs_symbol_contract_snapshot_state`, `expected_srs_display_snapshot`, `expected_srs_symbol_contract_snapshot`, `_replace_srs_cell` は旧 `obsolete/display_reference.py` と `tests/support/display_reference.py` でAST一致。fixture runnerの40関数中39関数はAST一致、残る `run_fixture` はdefault contractsの読込先だけが差。manual evalの旧32関数は新toolsとAST一致。
- `srs/fixtures/*.json` と `tests/fixtures/srs/*.json` は各42件、名前とSHA256が全件一致。旧 `srs/phase2_{initial_values,srs_elements,srs_generation,srs_movement}.json` とpackageの4 JSONもbyte一致を今回再確認。これらは元#74の基点との一致ではなく、削除前tree上の旧・新コピーの一致確認。
- 上記は関数定義・一部fixtureに対する比較。import先のengine/model/formatter/generateの変更に伴う型・処理の**全分岐の意味同値**、mock先が実際に必要な内部呼出を全て遮断しているか、全test実行時入力の網羅的検証は追跡しきれていない。386件の直接assertion・helper本文を移したという事実と、全ゲーム挙動の同値性は区別する。今回新たなhelper由来の確定不足は見つけていない。

## 維持60件のfixture/helper追加照合

- 旧`test_engine.py`、`test_simulate.py`、`test_phase1_reference_fixtures.py`、`test_validate_phase1_spec.py`、`test_fuel_metrics.py`、`test_evaluate_policies.py`、`replay_phase1_reference.py`はそれぞれ `obsolete/` のblobが基点 `208dfb099e382e695ea1b6797b8e5c12313b6a01` の旧パスと一致。旧 `fixtures/phase1_reference.json` と新 `tests/fixtures/lrs/phase1_reference.json` はともにblob `cf06bccb4988b44232025bd50427a7825500d15f` で、baseline実行SHA `7dc2c844e02097c4846b38f7ee977354b84883b1` の同fixtureとも一致。現行fixtureの入力値が旧fixtureと異なる可能性は当該LRS fixtureではない。
- 旧`test_engine.py`の `filled_cells`、`make_actual_map`、`make_state` と新 `tests/support/lrs_state.py` の同名3 helperは `simulate`→`model` のmodule aliasを正規化した関数全体のASTが一致。旧 `test_simulate.py` と現行 `tests/unit/lrs/test_topology.py` の `filled_cells`、`make_map` も同様にAST一致。module aliasが示す幅・高さ・特殊座標と総edge数は旧/newとも値・式が一致した。これは呼び先実装全体の同値性を証明しない。
- 維持60件のうち55はmethod本文ASTがmodule名正規化後に一致。残り5のうち `test_create_playable_map_rerolls_until_reachable_candidate` と `test_exhausted_generation_attempts_raise_generation_error` は旧 `engine.simulate.generate_map` / `engine.is_goal_reachable` から新 `generate.generate_map` / `generate.is_goal_reachable` にpatch先を移動。各実装がcall時に既定依存を参照すること、入力candidate sequence / falseと旧assert期待値が維持されることを静的に確認。`test_fixture_schema_mismatch_is_rejected` は旧validator例外型から現行ReferenceFixtureErrorへ置換し、同じfixtureファイルを対象に同じschema改変・例外を期待。validatorの全負例をこのcaseだけで保証するわけではない。
- 旧validatorの duplicate name と unsorted edge の2ケースは、旧 `setUp.write_valid_artifacts` が合成fixture一式を作るのに対し、新テストは実fixture複製と共通 `assert_invalid` helperを使用。重複名やedge値と例外部分文字列は同じ。unsorted edgeのmodeは旧injected・新generatedであり、上記の直接保証不足を参照。合成fixtureと実fixtureの他field値は異なる。
- 旧と新のreplay codeの差分は主にmodule参照とfixture検証器の切替。新旧検証器全分岐の動的等価性をここでは証明していない。現行旧固定fixture12件のreplayと固定baseline 12 logsは前回実行で一致。今回追加のfixture/AST/blob照合ではテストを新たに実行していない。
- 旧 `simulate.GalacticMap` と `PathResult` は新 `lrs.model` の同名dataclassとdecorator・fieldを含むASTが一致し、旧 `make_map` helperが使うfixture型の形状を確認した。
- 旧engineの `GameSettings`・`ActualMap`・`SupplySource`・`DiscoveredCell`・`GameState` と新 `lrs.model` の同名classは、`simulate` qualifier正規化後にdecorator・field・methodを含むclass ASTが一致した。


## F2・連続WARPの新旧比較（今回の独立実測）

正式baseline実行SHA `7dc2c844e02097c4846b38f7ee977354b84883b1` を `git archive` で `/tmp/ge80-srs-74` に展開し、Python 3.12で旧側を別プロセスから実行した。現行側は移行base `cf5169d0d173a0e66d146de2c1e16c13fbf5ada3` の作業treeで実行。正式baselineファイルを変更しない。

### F2: 明示不存在fixture path

両環境で同じ絶対path `/tmp/issue-80-missing-fixture.json` が存在しない条件で次を実行（旧moduleは `srs.run_fixture`、新moduleは `tools.srs.run_fixture`）。`SrsFixtureError` と出力 `missing fixture file: /tmp/issue-80-missing-fixture.json` が両側で一致。現行自動testは例外型のみ確認する。旧reference validatorの別診断を現行契約としない。

```bash
cd /tmp/ge80-srs-74
python3 -c 'from pathlib import Path; from srs.run_fixture import load_fixture; p=Path("/tmp/issue-80-missing-fixture.json");
try: load_fixture(p)
except Exception as e: print(type(e).__name__ + ": " + str(e))'
cd /home/cake/src/galactic-exodus
PYTHONPATH=src python3 -c 'from pathlib import Path; from tools.srs.run_fixture import load_fixture; p=Path("/tmp/issue-80-missing-fixture.json");
try: load_fixture(p)
except Exception as e: print(type(e).__name__ + ": " + str(e))'
```

### 連続WARP: state・event完全比較

旧 `srs.test_engine_movement.make_state()` と現行 `tests.support.srs_state.make_state()` を初期化し、N WARP拒否→その返却stateでS WARP受理。初期stateと両結果をdataclass field、enum value、mapping key、集合順に正規化しJSON比較。以下の2出力は `cmp` でbyte一致。個別イベントのpayloadの全field・拒否後および成功後stateとturnを比較する。一時的実測であり、既存自動testが全payload/成功stateをassertするという意味ではない。

```bash
PYTHONPATH=/tmp/ge80-srs-74 python3 /tmp/ge80_warp_compare.py old > /tmp/ge80-warp-old.json
PYTHONPATH=/home/cake/src/galactic-exodus/src:/home/cake/src/galactic-exodus python3 /tmp/ge80_warp_compare.py new > /tmp/ge80-warp-new.json
cmp /tmp/ge80-warp-old.json /tmp/ge80-warp-new.json
```

上記旧コマンドのcwdは `/tmp/ge80-srs-74`、新コマンドのcwdはrepository root。使用した一時スクリプトは次の通り。

```python
import dataclasses, enum, json, sys
from collections.abc import Mapping
if sys.argv[1]=='old':
 from srs.contracts import load_default_contracts
 from srs.engine import apply_srs_command
 from srs.model import Direction,SrsCommand
 from srs.test_engine_movement import make_state
 from pathlib import Path
 contracts=load_default_contracts(Path.cwd())
else:
 from galactic_exodus.srs.contracts import load_default_contracts
 from galactic_exodus.srs.engine import apply_srs_command
 from galactic_exodus.srs.model import Direction,SrsCommand
 from tests.support.srs_state import make_state
 contracts=load_default_contracts()
def cv(v):
 if isinstance(v,enum.Enum):return v.value
 if dataclasses.is_dataclass(v):return {f.name:cv(getattr(v,f.name)) for f in dataclasses.fields(v)}
 if isinstance(v,Mapping):
  pairs=[[cv(k),cv(x)] for k,x in v.items()];return sorted(pairs,key=lambda x:json.dumps(x[0],sort_keys=True))
 if isinstance(v,(set,frozenset)):return sorted((cv(x) for x in v),key=lambda x:json.dumps(x,sort_keys=True))
 if isinstance(v,(tuple,list)):return [cv(x) for x in v]
 if v is None or isinstance(v,(str,int,float,bool)):return v
 raise TypeError(type(v))
s=make_state();a=apply_srs_command(s,SrsCommand(command_type='WARP_EXIT',exit_direction=Direction.N),contracts=contracts);b=apply_srs_command(a.state,SrsCommand(command_type='WARP_EXIT',exit_direction=Direction.S),contracts=contracts)
print(json.dumps(cv([s,a,b]),sort_keys=True,ensure_ascii=False))
```

### F5 両cost modeの旧・新比較

固定7dc旧runnerと現行runnerで `move_route_basic_9x9` を読み、initialをfuel 5/max 9に置換しexpectを除いた同一payloadでTURN_ONLYとSHARED_FUELを各実行。`fixture_result_to_jsonable` の全state/log/event/summaryをJSONで正規化し、以下の `cmp` が成功した。現行自動testは各modeのfuelとevent fuel_deltaを固定する。

```bash
# cwd: /tmp/ge80-srs-74
PYTHONPATH=/tmp/ge80-srs-74 python3 /tmp/ge80_cost_compare.py old > /tmp/ge80-cost-old.json
# cwd: /home/cake/src/galactic-exodus
PYTHONPATH=/home/cake/src/galactic-exodus/src:/home/cake/src/galactic-exodus python3 /tmp/ge80_cost_compare.py new > /tmp/ge80-cost-new.json
cmp /tmp/ge80-cost-old.json /tmp/ge80-cost-new.json
```

```python
import json,sys
from copy import deepcopy
from pathlib import Path
if sys.argv[1]=='old':
 from srs.contracts import load_default_contracts
 from srs.run_fixture import FIXTURES_DIR,load_fixture,run_fixture_data,fixture_result_to_jsonable
 contracts=load_default_contracts(Path.cwd())
else:
 from galactic_exodus.srs.contracts import load_default_contracts
 from tools.srs.run_fixture import FIXTURES_DIR,load_fixture,run_fixture_data,fixture_result_to_jsonable
 contracts=load_default_contracts()
payload=deepcopy(load_fixture(FIXTURES_DIR/'move_route_basic_9x9.json'))
payload['initial']={'fuel':5,'max_fuel':9}
payload.pop('expect')
out={}
for mode in ('TURN_ONLY','SHARED_FUEL'):
 payload['cost_mode']=mode
 out[mode]=fixture_result_to_jsonable(run_fixture_data(payload,contracts=contracts))
print(json.dumps(out,sort_keys=True,ensure_ascii=False))
```

### R MOVE・INTERACT・WARPの拒否state/event比較

固定7dc旧SRSと現行SRSで未知MOVE_TO、範囲外station INTERACT、N WARP拒否をそれぞれ同一入力で実行し、初期state・result全state/events/payloadを正規化したJSONが一致した。既存自動testが全payloadを固定するわけではなく、対応表のbaseline比較を補う独立実測である。

```bash
# cwd: /tmp/ge80-srs-74
PYTHONPATH=/tmp/ge80-srs-74 python3 /tmp/ge80_reject_compare.py old > /tmp/ge80-reject-old.json
# cwd: /home/cake/src/galactic-exodus
PYTHONPATH=/home/cake/src/galactic-exodus/src:/home/cake/src/galactic-exodus python3 /tmp/ge80_reject_compare.py new > /tmp/ge80-reject-new.json
cmp /tmp/ge80-reject-old.json /tmp/ge80-reject-new.json
```

```python
import dataclasses, enum, json, sys
from collections.abc import Mapping
if sys.argv[1]=='old':
 from srs.contracts import load_default_contracts
 from srs.engine import apply_srs_command
 from srs.model import Direction,Position,SrsObjectType,SrsCommand
 from srs.test_engine_movement import make_state,place_object
 from pathlib import Path
 contracts=load_default_contracts(Path.cwd())
else:
 from galactic_exodus.srs.contracts import load_default_contracts
 from galactic_exodus.srs.engine import apply_srs_command
 from galactic_exodus.srs.model import Direction,Position,SrsObjectType,SrsCommand
 from tests.support.srs_state import make_state,place_object
 contracts=load_default_contracts()
def cv(v):
 if isinstance(v,enum.Enum):return v.value
 if dataclasses.is_dataclass(v):return {f.name:cv(getattr(v,f.name)) for f in dataclasses.fields(v)}
 if isinstance(v,Mapping):return sorted([[cv(k),cv(x)] for k,x in v.items()],key=lambda x:json.dumps(x[0],sort_keys=True))
 if isinstance(v,(set,frozenset)):return sorted((cv(x) for x in v),key=lambda x:json.dumps(x,sort_keys=True))
 if isinstance(v,(tuple,list)):return [cv(x) for x in v]
 if v is None or isinstance(v,(str,int,float,bool)):return v
 raise TypeError(type(v))
initial=make_state()
station=place_object(make_state(fuel=2,max_fuel=9),Position(4,2),SrsObjectType.STATION,'station-1')
cases=[(initial,SrsCommand(command_type='MOVE_TO',target=Position(4,1))),(station,SrsCommand(command_type='INTERACT',target_object_id='station-1')),(initial,SrsCommand(command_type='WARP_EXIT',exit_direction=Direction.N))]
out=[[s,apply_srs_command(s,c,contracts=contracts)] for s,c in cases]
print(json.dumps(cv(out),sort_keys=True,ensure_ascii=False))
```


# SRS movement未確認4 IDの再判定

基点 `7dc2c844e02097c4846b38f7ee977354b84883b1` と移行base `cf5169d0d173a0e66d146de2c1e16c13fbf5ada3`。#65 正本 `docs/design/migration_srs_validator_coverage.md` のRでは旧JSON validator拒否は履歴、指定された現役testの移管とbaseline比較を要求する。自動assertの字面を同じtestで統合する指示ではない。

| 旧ID（`srs.test_validate_phase2_srs_movement.Phase2SrsMovementValidationTests.` を省略） | 判定 | 根拠・必要な保証 |
|---|---|---|
| `test_stop_before_first_blocked_no_turn_is_rejected` | 確認済み | 対応表R指定の3 testを確認。旧SHAと現行で同一第一step停止（TURN_ONLYおよびSHARED_FUEL）と途中停止（SHARED_FUEL）の入力・全state/events/payloadを正規化比較し一致。第一stepはturn 0→1・位置(4,0)不変、shared fuel 5→5。 |
| `test_collision_cell_cost_consumption_is_rejected` | 確認済み | 同3 testと上記全state比較。途中停止は(4,0)→(4,2)、turn 0→1、fuel 5→3、STOP_BEFORE→OBSERVATION×2、raw cost 20・delta -2。旧との全payloadも一致。 |
| `test_turn_only_fuel_consumption_is_rejected` | 確認済み | 指定 `test_turn_only_does_not_consume_fuel` はfuelとeventのbefore/after/delta、`test_fuel_delta_for_turn_only_is_zero` はraw40を検証。前者の全state/eventと後者のraw40の関数値を旧SHAと同入力で比較し一致（turn 0→1、fuel 7→7、delta 0）。 |
| `test_missing_log_event_is_rejected` | 確認済み | 指定のMOVE/INTERACT/WARP payload 3 testを確認、`test_run_srs_commands_accumulates_events` はMOVE_ACCEPTED→OBSERVATION_UPDATED→INTERACT_REJECTED順を恒久検証。現行37 fixtureの `fixture_result_to_jsonable` 全結果を正式baseline `srs-results.json` とJSON正規化比較し一致。旧validator required_events JSON拒否は履歴。 |

比較は固定SHA旧実装の追加採取であり、#74に記録されていた同一caseを読み込んだという意味ではない。第一/途中停止の全field・連続eventを同一testが恒久assertするわけではない。自動テストが何をassertするかと今回の手動全field比較を区別し、全fieldの自動assert追加は仕様判断なしに必須不足に格上げしない。どの結果も製品実装の全分岐を証明しない。

## 比較再現

旧SHAは `git archive 7dc2c844e02097c4846b38f7ee977354b84883b1` から `/tmp/ge80-srs-74` に展開。次のscriptを `/tmp/ge80_stop_compare.py` として保存し、それぞれ指定cwdで実行する。旧側 `load_default_contracts(Path.cwd())` は展開した旧resourceを使い、新側はpackage resource。ファイルはbaselineではなく別々の一時出力に書く。

```bash
cd /tmp/ge80-srs-74
PYTHONPATH=/tmp/ge80-srs-74 python3 /tmp/ge80_stop_compare.py old > /tmp/ge80-stop-old.json
cd /tmp/ge80-audit-review
PYTHONPATH=/tmp/ge80-audit-review/src:/tmp/ge80-audit-review python3 /tmp/ge80_stop_compare.py new > /tmp/ge80-stop-new.json
cmp /tmp/ge80-stop-old.json /tmp/ge80-stop-new.json
```

```python
import dataclasses,enum,json,sys
from collections.abc import Mapping
from pathlib import Path
if sys.argv[1]=='old':
 from srs.contracts import load_default_contracts
 from srs.engine import apply_srs_command,fuel_delta_for_movement_raw_cost
 from srs.model import Direction,SrsCommand,Position,SectorType,SrsTerrainType,SrsObjectType,CostMode
 from srs.test_engine_movement import make_state,replace_cell_terrain,place_object
 contracts=load_default_contracts(Path.cwd())
else:
 from galactic_exodus.srs.contracts import load_default_contracts
 from galactic_exodus.srs.engine import apply_srs_command,fuel_delta_for_movement_raw_cost
 from galactic_exodus.srs.model import Direction,SrsCommand,Position,SectorType,SrsTerrainType,SrsObjectType,CostMode
 from tests.support.srs_state import make_state,replace_cell_terrain,place_object
 contracts=load_default_contracts()
def cv(v):
 if isinstance(v,enum.Enum):return v.value
 if dataclasses.is_dataclass(v):return {f.name:cv(getattr(v,f.name)) for f in dataclasses.fields(v)}
 if isinstance(v,Mapping):return sorted([[cv(k),cv(x)] for k,x in v.items()],key=lambda x:json.dumps(x[0],sort_keys=True))
 if isinstance(v,(set,frozenset)):return sorted((cv(x) for x in v),key=lambda x:json.dumps(x,sort_keys=True))
 if isinstance(v,(tuple,list)):return [cv(x) for x in v]
 if v is None or isinstance(v,(str,int,float,bool)):return v
 raise TypeError(type(v))
a=replace_cell_terrain(make_state(sector_type=SectorType.RIFT,entry_edge=Direction.S,blocked_edges=frozenset({Direction.N})),Position(4,1),SrsTerrainType.RIFT_BARRIER)
b=replace_cell_terrain(make_state(sector_type=SectorType.RIFT,entry_edge=Direction.S,blocked_edges=frozenset({Direction.N}),fuel=5,max_fuel=9),Position(4,1),SrsTerrainType.RIFT_BARRIER)
c=place_object(make_state(fuel=5,max_fuel=9),Position(4,3),SrsObjectType.STAR,'star-blocker')
d=make_state(fuel=7,max_fuel=9)
cases=[(a,SrsCommand(command_type='MOVE_ROUTE',route=(Direction.N,)),None),(b,SrsCommand(command_type='MOVE_ROUTE',route=(Direction.N,)),CostMode.SHARED_FUEL),(c,SrsCommand(command_type='MOVE_ROUTE',route=(Direction.N,Direction.N,Direction.N,Direction.N)),CostMode.SHARED_FUEL),(d,SrsCommand(command_type='MOVE_ROUTE',route=(Direction.N,)),None)]
out=[]
for s,cmd,mode in cases:
 kw={'contracts':contracts}
 if mode is not None:kw['cost_mode']=mode
 out.append([s,cmd,mode,apply_srs_command(s,cmd,**kw)])
out.append(fuel_delta_for_movement_raw_cost(40,cost_mode=CostMode.TURN_ONLY,contracts=contracts))
print(json.dumps(cv(out),sort_keys=True,ensure_ascii=False))
```

37 fixtureの比較は `srs-results.json` の全37 keyを取得し、各keyの `tests/fixtures/srs/<key>.json` を `tools.srs.run_fixture.run_fixture` で再生、`fixture_result_to_jsonable` の出力をJSON round-trip後に固定baselineと等値比較した。以前の比較報告の再実行であり、runnerがfixtureを受理したことだけでなく状態・log・eventとsummaryを比較する。

```bash
cd /tmp/ge80-audit-review
PYTHONPATH=src python3 - <<'PY'
import pathlib,json
from tools.srs.run_fixture import run_fixture,fixture_result_to_jsonable
base=json.loads(pathlib.Path('docs/evaluations/migration_baseline/srs-results.json').read_text())
actual={k:fixture_result_to_jsonable(run_fixture(pathlib.Path('tests/fixtures/srs')/(k+'.json'))) for k in base}
assert json.loads(json.dumps(actual)) == base
print(len(base), 'fixture full results equal fixed baseline')
PY
```

実行結果 `37 fixture full results equal fixed baseline`、exit 0。固定baselineの書換えはしていない。


## 履歴除外妥当かつ旧分類が代替/統合の61 ID：再監査

基準はPR #91の`68212f14a96f68d5e5814a3c27ba503b9ec9cc43`、旧testは固定基点208dfbの`obsolete/srs/test_evaluate_policies.py`相当。61件の内訳は旧SRS評価60（#65 C 8、P 42、L 10）、旧README統合1。各旧assertionの出力対象・#65 `migration_srs_evaluation_coverage.md` のC/P/Lを照合し、旧評価器の出力/選択を同値の現役契約にしない。原台帳の代替は関連する現役独立保証の所在で、旧評価APIと同値という意味ではない。

- C 8件: `DefaultEvaluationCasesTests` 5はcaseの数・識別子・選定集合、`EvaluationCaseTests` 3はmetadata/sector descriptor選択edgeの旧評価固有条件。C指定の現役7 test（blocked entry、nebula 3x3、visited非復元、resource consumed復元、TURN_ONLY/SHARED_FUEL、known/persistent復元）は成功した。ただし後述の非空activated IDのrestore後persistent fieldには現役保証不足があり、旧C assertion履歴除外と独立保証完了は同じ判断ではない。
- P 42件: `KnownStateRoutingHelperTests` 8、`ExitGreedyPolicyTests` 9、`ExploreThenExitPolicyTests` 10、`ObjectGreedyPolicyTests` 15。旧のpolicy戦略・行動順位・探索/同点解決を履歴とする #65 P と `docs/specs/srs_movement.md` MOVE_TOのknown cell・discovered target・安定順序は別。対応先の未知target拒否、known BFS、未観測参照、同known/異なる経路外未知actualの経路選択の4 testを実行し成功。後者の同一known/始点/target、通行可能経路、未知位置(0,0)のみ変更という条件は#65 Pに整合。全地図での正しさをこの4 testだけで証明するわけではない。
- L 10件: `PolicyRunLoopTests` のoutcome・command_count・policy action抑止は旧評価loop固有で履歴。#65 Lで別途要求の現行WARP/MOVE/INTERACT拒否・event順・turnは、指定の5 testと拒否→WARP受理testの合計6件を実行し成功。なお `test_rejected_command_no_turn_no_observation` はINTERACT missing object、MOVE未知targetはP指定testに含む。WARP連続testはイベント種別・outcome・拒否状態・turnのみ恒久assertし全payload/成功stateを固定しない。旧7dc基点との同一入力のstate/event完全比較が前回の一時実測として別途あり、恒久assertとは区別する。
- 旧統合1件 `test_integrated_play.IntegratedPlayCliTests.test_readme_mentions_integrated_cli`: 旧 `integrated_play.py` 名称とコマンドは#79入口変更・旧shim廃止の採用判断で履歴。`tests.unit.cli.test_main.CliTests.test_readme_describes_current_entry` が2新入口を確認し、当該testは成功。PR #90の2入口baseline比較も別証拠。

正常testは上記 P4+C7+L6+README1=18件を `/tmp/ge80-audit-review` で `PYTHONPATH=src python3 -m unittest` に完全修飾IDを指定して実行し成功。61旧IDごとの元assertionと現在の参照は `migration_80_assertion_status.tsv` に保持する。61を同値と言い換えず、C独立保証の下記欠落を解消するまで関連する現役契約が完全とは判定しない。

### 必須現役保証の欠落候補：restore後のactivated ID集合

- 該当61群: Cの8 ID全てが同じC現役独立保証を参照する。直接の旧test自身がactivated restoreをassertするとは主張しない。特に既存旧評価case値を新仕様に持ち込まない。
- 正本 `docs/specs/srs_movement.md` §known / visited / persistent state は `activated_object_ids` と `consumed_object_ids` をpersistentの維持対象として列挙。採用済み `docs/design/migration_srs_evaluation_coverage.md` Cはdiscovered・consumed/activated復元を独立テストで確認すると明記。
- 現行 `tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip` は非空IDをsnapshotしrestore後objectのactivated flagをassertするが、返却stateのpersistent.activated_object_idsは比較しない。`tests.unit.srs.test_observation.SrsObservationTests.test_restore_srs_state_restores_discovered_cells_and_known_cells` はpersistent全体を比較するが非空activated IDの入力ではない。`test_revisit_restores_activated_station_but_keeps_reusable_behavior` も復元object flagと再使用を確認し返却stateのpersistent IDをassertしない。fixture中に非空activated IDから復元する現役例は見つからない。通常操作の `station_refuel_9x9` 等のID検証はrestore条件ではない。
- 修正先候補: `tests/unit/srs/test_restored_state.py`。station objectを持つpersistent.activated_object_idsに対象IDを設定しsnapshot→restoreし、返却stateの同集合を入力persistentと等値比較、対応objectのactivatedも同一結果で確認。個別 `PYTHONPATH=src python3 -m unittest tests.unit.srs.test_restored_state.RestoredStateTests.test_known_and_persistent_state_round_trip`、両標準discovery。未知の生成・再訪機能を新設しない。
- 既存INT-04（現行stationの初回/再操作後の記録）と異なり、当該項目は**restore境界の非空activated ID維持**。必要に応じて同じ後続PRで併記できるがテスト責務は別。現行製品の不具合は未発見（現行restoreはpersistentを返す）。

### プロセス内fault injectionによる検出力の確認

製品/テストファイルは変更せず、正しい `restore_srs_state` が返した結果のうち非空 `activated_object_ids` のみ空にした値を返すwrapperを、各test module/fixture runnerのimport参照へ注入した。該当56件の試験で故障を3回注入して全件成功し、この3経路でreturn-stateのactivated ID欠落をassertで検知しないことを確認した。変異された呼出元: `test_restore_srs_state_applies_persistent_consumed_and_activated_flags`, `test_revisit_restores_activated_station_but_keeps_reusable_behavior`, `test_known_and_persistent_state_round_trip`。これは他すべてのテストや潜在的外部利用までの検出不能を証明するものではない。

`/tmp/ge80-audit-review` で実施:

```bash
PYTHONPATH=src python3 - <<'PY'
import io, unittest, inspect
from dataclasses import replace
from unittest.mock import patch
from galactic_exodus.srs import engine
from tests.unit.srs import test_observation, test_restored_state
from tools.srs import run_fixture
original = engine.restore_srs_state
calls = []
def mutant(*args, **kwargs):
    result = original(*args, **kwargs)
    if result.persistent_state.activated_object_ids:
        calls.append(next((f.function for f in inspect.stack() if f.function.startswith('test_')), 'unknown'))
        result = replace(result, persistent_state=replace(result.persistent_state, activated_object_ids=frozenset()))
    return result
suite = unittest.TestLoader().loadTestsFromNames([
    'tests.unit.srs.test_observation', 'tests.unit.srs.test_restored_state',
    'tests.unit.srs.test_fixture_regression'])
with patch.object(test_observation, 'restore_srs_state', mutant), \
     patch.object(test_restored_state, 'restore_srs_state', mutant), \
     patch.object(run_fixture, 'restore_srs_state', mutant):
    result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
print(result.testsRun, result.wasSuccessful(), calls)
PY
```

結果: 56, True, 上記3呼出。必要な現役C保証が落ちていないと全体で確定することはできない。C 8 IDの履歴除外自体は旧caseメタデータ等の処置として妥当だが、対応表で併記された現役独立保証について不足ありと別に管理する必要がある。

### 各61旧IDと対応表分類
- `test_integrated_play.IntegratedPlayCliTests.test_readme_mentions_integrated_cli`: README / #79新入口。旧保証 `self.assertIn('integrated_play.py', readme); self.assertIn('python integrated_play.py --seed 42', readme)`
- `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_case_ids_are_unique_and_stable`: C / case。旧保証 `self.assertEqual(len(case_ids), len(set(case_ids))); self.assertEqual(case_ids, [case.metadata()['case_id'] for case in self.cases])`
- `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_cases_are_not_empty`: C / case。旧保証 `self.assertTrue(self.cases)`
- `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_cases_cover_first_visit_revisit_blocked_edge_and_multiple_exits`: C / case。旧保証 `self.assertIn(RevisitMode.FIRST_VISIT, revisit_modes); self.assertTrue(any((case.revisit_mode is not RevisitMode.FIRST_VISIT for case in self.cases))); self.assertTrue(any((case.blocked_edges for case in self.cases))); self.assertTrue(any((len(case.open_exit_edges()) > 1 for case in self.cases)))`
- `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_cases_cover_required_sector_categories`: C / case。旧保証 `self.assertTrue({SectorType.NORMAL, SectorType.RESOURCE, SectorType.BASE, SectorType.RIFT}.issubset(sector_types))`
- `srs.test_evaluate_policies.DefaultEvaluationCasesTests.test_default_cases_include_turn_only_and_shared_fuel`: C / case。旧保証 `self.assertIn(CostMode.TURN_ONLY, cost_modes); self.assertIn(CostMode.SHARED_FUEL, cost_modes)`
- `srs.test_evaluate_policies.EvaluationCaseTests.test_build_sector_descriptor`: C / case。旧保証 `self.assertEqual(descriptor, SectorDescriptor(sector_id='normal-1001', sector_type=SectorType.NORMAL, sector_seed=1001, spawn_position=Position(4, 0), allowed_exit_edges=frozenset(Direction), board_edge_directions=frozenset(), rift_blocked_edges=frozenset()))`
- `srs.test_evaluate_policies.EvaluationCaseTests.test_metadata_is_stable_and_jsonable`: C / case。旧保証 `self.assertEqual(metadata, {'case_id': 'normal-turn-only-first-visit', 'sector_id': 'normal-1001', 'sector_type': 'NORMAL', 'sector_seed': 1001, 'entry_edge': 'S', 'blocked_edges': [], 'selected_exit_edge': 'N', 'cost_mode': 'TURN_ONLY', 'initial_fuel': 0, 'max_fuel': 0, 'initial_reveal_mode': 'LOCAL_MOVEMENT', 'revisit_mode': 'FIRST_VISIT'}); self.assertNotIn(str(REPO_ROOT), json.dumps(metadata))`
- `srs.test_evaluate_policies.EvaluationCaseTests.test_rejects_selected_exit_edge_that_is_blocked`: C / case。旧保証 `self.assertRaisesRegex(EvaluationCaseError, 'selected_exit_edge')`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_does_not_detour_to_objects_before_exit`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_is_deterministic_for_same_input`: P / policy。旧保証 `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,))); self.assertEqual(first, second)`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_never_returns_move_to`: P / policy。旧保証 `self.assertIsNotNone(command); self.assertNotEqual(command.command_type, 'MOVE_TO')`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_policy_name_is_stable`: P / policy。旧保証 `self.assertEqual(EXIT_GREEDY_POLICY_NAME, 'EXIT_GREEDY')`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_returns_no_action_when_known_warp_cell_is_unreachable`: P / policy。旧保証 `self.assertIsNone(choose_exit_greedy_command(state, selected_exit_edge=Direction.N))`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_returns_no_action_when_selected_exit_warp_cell_is_undiscovered`: P / policy。旧保証 `self.assertIsNone(choose_exit_greedy_command(state, selected_exit_edge=Direction.N))`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_returns_single_step_move_route_toward_nearest_known_warp_cell`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,))); self.assertEqual(command.route, (Direction.E,))`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_returns_warp_exit_when_current_cell_has_selected_exit`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='WARP_EXIT', exit_direction=Direction.S))`
- `srs.test_evaluate_policies.ExitGreedyPolicyTests.test_uses_known_state_without_actual_map`: P / policy。旧保証 `self.assertEqual(choose_exit_greedy_command(state, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_falls_back_to_exit_greedy_after_max_explore_steps`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_falls_back_to_exit_greedy_when_no_frontier_exists`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_is_deterministic_for_same_input`: P / policy。旧保証 `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,))); self.assertEqual(first, second)`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_never_returns_interact_or_move_to`: P / policy。旧保証 `self.assertIsNotNone(command); self.assertNotIn(command.command_type, {'INTERACT', 'MOVE_TO'})`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_policy_name_is_stable`: P / policy。旧保証 `self.assertEqual(EXPLORE_THEN_EXIT_POLICY_NAME, 'EXPLORE_THEN_EXIT')`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_returns_no_action_when_frontier_and_exit_are_unreachable`: P / policy。旧保証 `self.assertIsNone(choose_explore_then_exit_command(state, selected_exit_edge=Direction.N))`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_returns_single_step_move_route_toward_selected_frontier`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_selected_exit_edge_breaks_unknown_direction_ties`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_steps_into_unknown_when_current_position_is_frontier`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))`
- `srs.test_evaluate_policies.ExploreThenExitPolicyTests.test_uses_known_state_without_reading_unknown_cell_contents`: P / policy。旧保証 `self.assertEqual(choose_explore_then_exit_command(state, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.S,)))`
- `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_choose_known_target_step_applies_deterministic_tie_breaking`: P / policy。旧保証 `self.assertEqual(choose_known_target_step(Position(4, 0), [Position(4, 1), Position(5, 0), Position(3, 0)], known_cells=state.known_state.known_cells, objects=state.objects), (Position(4, 1), Direction.N)); self.assertEqual(choose_known_target_step(Position(4, 0), [Position(5, 0), Position(3, 0)], known_cells=state.known_state.known_cells, objects=state.objects), (Position(3, 0), Direction.W))`
- `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_first_known_route_step_uses_known_state_without_actual_map`: P / policy。旧保証 `self.assertEqual(first_known_route_step(Position(4, 0), Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects), Direction.N)`
- `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_iter_known_cardinal_neighbors_is_stable`: P / policy。旧保証 `self.assertEqual(iter_known_cardinal_neighbors(Position(4, 0)), ((Direction.N, Position(4, 1)), (Direction.E, Position(5, 0)), (Direction.S, Position(4, -1)), (Direction.W, Position(3, 0))))`
- `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_known_passable_cell_rejects_impassable_terrain_and_celestial_objects`: P / policy。旧保証 `self.assertFalse(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects)); self.assertFalse(is_known_passable_cell(Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects)); self.assertFalse(is_known_passable_cell(Position(4, 3), known_cells=state.known_state.known_cells, objects=state.objects)); self.assertFalse(is_known_passable_cell(Position(5, 1), known_cells=state.known_state.known_cells, objects=state.objects)); self.assertTrue(is_known_passable_cell(Position(5, 2), known_cells=state.known_state.known_cells, objects=state.objects))`
- `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_known_passable_cell_uses_known_cells_only`: P / policy。旧保証 `self.assertTrue(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects)); self.assertFalse(is_known_passable_cell(Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects))`
- `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_route_on_known_cells_does_not_cross_undiscovered_cells`: P / policy。旧保証 `self.assertEqual(route_on_known_cells(Position(4, 0), Position(5, 2), known_cells=state.known_state.known_cells, objects=state.objects), (Direction.E, Direction.N, Direction.N)); self.assertIsNone(route_on_known_cells(Position(4, 0), Position(4, 2), known_cells=state.known_state.known_cells, objects=state.objects))`
- `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_route_on_known_cells_is_deterministic_for_same_input`: P / policy。旧保証 `self.assertEqual(first, (Direction.N, Direction.E)); self.assertEqual(first, second)`
- `srs.test_evaluate_policies.KnownStateRoutingHelperTests.test_salvage_is_treated_as_known_passable`: P / policy。旧保証 `self.assertTrue(is_known_passable_cell(Position(4, 1), known_cells=state.known_state.known_cells, objects=state.objects))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_build_candidates_uses_known_cells_only`: P / policy。旧保証 `self.assertEqual(candidates, ())`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_falls_back_to_exit_greedy_when_no_object_candidates_exist`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_is_deterministic_for_same_input`: P / policy。旧保証 `self.assertEqual(first, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.W,))); self.assertEqual(first, second)`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_known_unactivated_station_is_a_candidate`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_known_unconsumed_salvage_is_a_candidate`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_never_returns_move_to`: P / policy。旧保証 `self.assertIsNotNone(command); self.assertNotEqual(command.command_type, 'MOVE_TO')`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_policy_name_is_stable`: P / policy。旧保証 `self.assertEqual(OBJECT_GREEDY_POLICY_NAME, 'OBJECT_GREEDY')`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_prioritizes_known_unconsumed_resource_cache`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='resource-cache-1'))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_rejected_object_is_not_retried`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_resource_cache_is_excluded_at_full_fuel`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_returns_interact_when_in_interaction_range`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_returns_single_step_move_route_when_out_of_range`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,))); self.assertEqual(command.route, (Direction.N,))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_station_is_candidate_for_upgrade_even_when_fuel_is_full`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='INTERACT', target_object_id='station-1'))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_station_is_excluded_at_full_fuel`: P / policy。旧保証 `self.assertEqual(command, SrsCommand(command_type='MOVE_ROUTE', route=(Direction.E,)))`
- `srs.test_evaluate_policies.ObjectGreedyPolicyTests.test_uses_known_state_without_actual_map`: P / policy。旧保証 `self.assertEqual(choose_object_greedy_command(state, contracts=self.contracts, selected_exit_edge=Direction.N), SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)))`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_action_sequence_is_recorded_in_order`: L / evaluation loop。旧保証 `self.assertEqual(result.action_sequence, (first, second)); self.assertEqual(result.command_count, 2)`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_classifies_warp_exit_accepted_as_exited`: L / evaluation loop。旧保証 `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED); self.assertEqual(result.command_count, 1); self.assertEqual(result.action_sequence, (SrsCommand(command_type='WARP_EXIT', exit_direction=Direction.S),)); self.assertEqual(result.event_log[0].event_type, WARP_EXIT_ACCEPTED)`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_interact_rejected_does_not_end_run`: L / evaluation loop。旧保証 `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED); self.assertEqual(result.event_log[0].event_type, INTERACT_REJECTED); self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_max_commands_aborts_after_reaching_command_limit`: L / evaluation loop。旧保証 `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_TURN_LIMIT); self.assertEqual(result.command_count, 1); self.assertEqual(result.action_sequence, (SrsCommand(command_type='MOVE_ROUTE', route=(Direction.N,)),))`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_max_srs_turn_aborts_before_querying_policy`: L / evaluation loop。旧保証 `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_TURN_LIMIT); self.assertEqual(result.command_count, 0)`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_move_rejected_does_not_end_run`: L / evaluation loop。旧保証 `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED); self.assertEqual(result.event_log[0].event_type, MOVE_REJECTED); self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_policy_returning_no_action_aborts_run`: L / evaluation loop。旧保証 `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_NO_POLICY_ACTION); self.assertEqual(result.command_count, 0); self.assertEqual(result.event_log, ())`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_repeated_invalid_action_is_suppressed_as_no_policy_action`: L / evaluation loop。旧保証 `self.assertEqual(result.outcome, PolicyRunOutcome.ABORTED_NO_POLICY_ACTION); self.assertEqual(result.command_count, 1); self.assertEqual(result.event_log[0].event_type, MOVE_REJECTED); self.assertEqual(result.action_sequence, (repeated_command,))`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_same_input_produces_same_run_result`: L / evaluation loop。旧保証 `self.assertEqual(first, second)`
- `srs.test_evaluate_policies.PolicyRunLoopTests.test_warp_exit_rejected_does_not_end_run`: L / evaluation loop。旧保証 `self.assertEqual(result.outcome, PolicyRunOutcome.EXITED); self.assertEqual(result.command_count, 2); self.assertEqual(result.event_log[0].event_type, WARP_EXIT_REJECTED); self.assertEqual(result.event_log[-1].event_type, WARP_EXIT_ACCEPTED)`


## 統合CLI 5 ID / LRS 1 ID の再評価

対象: `cf5169d0d173a0e66d146de2c1e16c13fbf5ada3`。旧testの形だけを必須にせず、明示的な正本・採用契約と実際の公開結果の組合せを判断する。今回は静的照合。旧injected負例は既存資料に一時実測があるが、今回新たに動的testは実行していない。

## 確認済み（3 ID）

1. `test_integrated_play.IntegratedPlayCliTests.test_parser_normalizes_commands`: 旧 `exit x` の `raw='EXIT X'` 単独assertがない。現行 `tests.unit.cli.test_main.CliTests.test_parser_normalizes_and_distinguishes_invalid_commands` は `exit x` のkind/directions、`exit e` のnormalized raw、MOVE/UNKNOWNのraw等を確認。`cli/parser.py` では判定前に無条件に同じ正規化を行い、有効/不正方向とも同じEXIT構築分岐が同じ `normalized` をrawに設定する。`docs/specs/integrated_cli.md` command parsing の空白・大小・comma・制御文字の契約はこの分割保証に対応。game/CLI内にcommand.rawの消費もない。旧の個別例のassertを繰り返すことは任意改善。一般化して未知のparser分岐すべてが保証されたとは主張しない。
2. `test_integrated_play.IntegratedPlayCliTests.test_readline_unicode_decode_error_ends_session_without_traceback`: `tests.regression.test_cli_transcript_baseline.CliTranscriptBaselineTests.test_entrypoints_match_baseline` はseed42 EOFのstdout全文（最初のRESULT/LRS/SRS/HUDとprompt）、stderr・exitを基準と比較。`tests.unit.cli.test_main.CliTests.test_decode_error_exits_cleanly` はUnicodeDecodeErrorの注入時exit=0、stderr正確値、promptを確認。`cli/main.py` は初期画面writeを両ケース共通のreadline呼出前に実行し、decode例外ではstderrだけを書いて終了する。#79「UnicodeDecodeError→中断、stderr旧文面、exit0」、統合CLI画面順は分割テストで同じ意味をカバー。decode時に旧と同じ5つのassertを追加するだけなら任意。ただしその分割保証はread前共通prefixという経路に依存しており、表示出力と例外終了を同じtestで比較していない事実を記録する。
3. `test_validate_phase1_spec.Phase1SpecValidationTests.test_unsorted_rift_edge_is_rejected`: #65 `docs/design/migration_lrs_coverage.md` fixture validator欄は逆順edge拒否と正規順受理を要求しfixture modeを指定しない。現行 `tests.regression.test_lrs_fixture_validation.LrsFixtureValidationTests.test_unsorted_rift_edge_is_rejected` はgenerated fixtureの逆順edgeで同診断を確認、`tests.regression.test_lrs_reference_replay.Phase1ReferenceReplayTests.test_all_twelve_fixtures_replay_successfully` は正順12 fixtureの受理を確認。`tools/lrs_reference_contract.py` で generated / injected は同一の `validate_injected_map` 分岐を通る。旧injected入力でも現行が拒否する一時実測は別証拠であり恒久testではない。mode固有に拒否テストを追加することは将来分岐への任意強化。固定値だけで全入力を証明したとは主張しない。

## 不足あり（3 ID、INT-06・GAME-01・GAME-02）

4. `test_integrated_play.IntegratedPlayCliTests.test_all_symbols_keep_profiles_with_rift_edges`: #78採用契約は `. / S / H / B / R / N / A / @` のmappingと非通常地形にriftがあってもprofileを変えず、actual topologyから生成する責務を明記。旧は各記号のdescriptorに加え game側生成後 `state.descriptor.sector_type` と `rift_blocked_edges` も確認。現行 `tests.unit.game.test_sector.SectorTests.test_all_symbols_keep_profiles_with_rift_edges` は8記号の生成前descriptorのみ。`tests.unit.srs.test_generate.SrsGenerateTests.test_all_profiles_preserve_objects_with_mixed_boundaries` はSRS直生成でtypeごとのterrain/object/warpを観測するが生成後 `state.descriptor` は検証しない。`tests.unit.game.test_sector_mixed.MixedSectorTests.test_mixed_profile_entry_observation_and_objects` はgame直生成で BASE/RESOURCE/NEBULA を確認し、#74固定観測も少数ケース。game→SRS実生成後のdescriptor保持はSRS engineの `rift_blocked_edges` 使用等に影響し、同じold assertion形式を求めるのではなく実行境界の保証不足。GAME-01としてgame作成経路のprofileとblocked topologyを検証する。対象候補 `tests/unit/game/test_sector.py`。検証: 該当unitと両標準discovery。依存 INT-05（混合sector実EXIT）とは実生成境界を共有するが同義ではない。
5. `test_integrated_play.IntegratedPlayCliTests.test_descriptors_follow_actual_topology_and_are_symmetric`: #78は「allowed/board/rift方向はactual topologyから構成し対称性」を採用、#79/architectureはEXIT時entryと表示を維持。旧は境界sectorでingress Sの `allowed_exit_edges` が同一座標のingress省略時と等しいことを確認。新 `tests.unit.game.test_sector.SectorTests.test_descriptors_follow_actual_topology_and_are_symmetric` はingressなしで全actual edge、`test_generation_observation_reproducibility_and_ship_carryover` はS/E/W/Nでspawnのみ、固定game観測はW ingressのみ。`sector_descriptor` の現行実装ではentry引数はspawnだけだが、恒久testは例えばS入口でallowed_exit_edgesが誤変更される回帰を検出できない。ユーザー操作可能なsector接続に係る統合契約であり、単に旧と同一fixture/構文を再現する要請ではない。対象 `tests/unit/game/test_sector.py`、非中央/境界含む実topologyでentryの違いがallowed/board/riftへ影響しないことをassert、対象単体＋両discovery。GAME-02として管理。INT-05と隣接するがdescriptor作成層の異なる不変条件。
6. `test_integrated_play.IntegratedPlayCliTests.test_interact_candidate_order_and_consumed_no_fallback`: `docs/specs/integrated_cli.md`「統合CLIの対象選択・拒否契約」は消費済み候補も対象・fallback禁止と、拒否時のLRS/SRS state不変を要求。旧は同一状態に消費済cacheと隣接stationを置き実CLI拒否の前後SRS全stateを比較。現行 `tests.unit.cli.test_main.CliTests.test_consumed_candidate_rejection_contains_identity` は同競合の実CLI拒否/ID文言のみ、`tests.integration.test_game.IntegratedGameTests.test_interact_selects_consumed_same_cell_before_stations_without_fallback` は対象選択と一回呼出を確認するがSRS応答をmock、`tests.unit.srs.test_engine_interaction.SrsEngineInteractionTests.test_resource_cache_revisit_remains_consumed` はSRS単体の実拒否全state不変（競合stationなし）。分割証拠ではgame/CLIの対象競合下で拒否後にstateを書き換える回帰は検出できない。既存 `INT-06`（実CLI操作後のgame state不変）へ対象を追加することを推奨。対象 `tests/unit/cli/test_main.py` または `tests/integration/test_game.py`、実cache+station配置でaccepted=false、対象ID・fallbackなし、全LRS/SRS state前後不変を検証。対象testと両discoveryを実行。2 station逆順は3 station正逆と2 station正順がカバーする決定順序保証の任意強化であり、同形再現だけを不足としない。
