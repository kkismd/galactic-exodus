# src移行アーキテクチャ案

状態: 詳細設計はレビュー中。#73 の2026-12-05採用済み技術判断は下記に反映済み。対象は main `811bf95b1134dec0c4f4801a00c4f6baad4a90d6` の責務移動であり、ゲーム仕様の変更や未実装仕様の実現を指示しない。ゲームルールは [仕様索引](../specs/README.md)、個別の移送先は [移植台帳](migration_inventory.md)、順序・ゲートは [移行計画](migration_plan.md) を優先する。文書PRのmain mergeと各前提完了までは移行実装に着手しない。

## 依存方向と責務

矢印は import 方向。`cli → game → lrs, srs`、`cli → lrs, srs`（読み取り・整形のみ）、各領域内では `engine → model, log, generate, topology/geometry, contracts`、`generate → model, contracts`、`log → model`。`game` は両領域の公開操作を組み合わせ、`lrs` と `srs` は互いにも `game` / `cli` にも依存しない。model は上位層、表示、ファイルI/Oをimportしない。データ読込は `srs.contracts` の境界、表示・入出力は `cli` の境界で行う。循環を避けるため共通の幾何関数は利用領域に置き、双方で本当に必要なら依存を調査してから下位へ移す。現在 `srs.engine` が `generate._has_floor_square` を参照する箇所は、双方が `geometry` を参照するよう移す候補でありprivate関数を横断参照しない。

| 配置案 | 責務 |
|---|---|
| `game.model`, `game.commands` | 統合状態、入力に依存しないコマンドと結果。文字列による表示を持たない。 |
| `game.engine`, `game.sector` | commandの統合実行、SRS生成/入場、成功EXITの検証と確定。状態所有者は `game`。 |
| `lrs.model`, `lrs.engine` | actual・known・進行状態と既存LRS操作。統合EXIT専用の状態変更もLRS側操作へ移す。 |
| `lrs.generate`, `lrs.topology`, `lrs.log` | `simulate.py` から現役の生成・辺・到達性と GameLog v3 の組立・直列化を分離。評価分析部分はランタイム生成の根拠にしない。 |
| `srs.model`, `srs.contracts`, `srs.generate`, `srs.log` | 型・検証、設定契約、セクター生成、構造化イベント。fixture用snapshotとrun saveは別契約。 |
| `srs.engine`, `observation`, `movement`, `combat`, `objects`, `encounter`, `geometry` | engineは公開コマンドの振り分け。観測、移動、戦闘、対話、遭遇、共通の判定・経路素材をそれぞれ担当。依存方向は後述のDAGに固定する。 |
| `cli.main`, `parser`, `render`, `lrs_render`, `srs_render`, `lrs_event_format`, `srs_event_format`, `hud` | コマンド入力、文字列化、画面、stream処理。ゲームの状態変更と乱数決定を持たない。 |
| `data` | 採用済み: 現在の4 JSONを内容無変更でpackage dataに格納。fixturesは実行時データと区別。 |

独立した `events/` は現状不要。LRS/SRSの型とpayloadは異なり、それぞれのmodel/logが所有する。共通船体を先行実装すると現在のLRS燃料とSRS fuel/player_stateの異なる契約を暗黙に統合するため、#14 等の仕様対応まで実装しない。`persistence/` もrun saveの実装時に設計し、空パッケージを作らない。保存用アダプタは `game` の状態を読む外側に置き、engineがディスク・JSON・CLIへ逆依存しない。保存対象・原子性・再現性は [run_save.md](../specs/run_save.md) に従い、既存GameLog v3、SRS snapshot、fixture schemaをsave形式と混同しない。

### SRS内部の依存DAGと共通resolver

矢印はimport方向。下表に記載された同領域内の依存だけを許す。標準ライブラリは省略し、転置辺・同レベルの相互importを禁止する。`engine` が調停するため、下位処理から `engine` を呼び戻さない。

| module | 直接依存 | 所有する処理 |
|---|---|---|
| `model` | なし | 列挙・状態・command/result/event型、descriptor検証、player状態の純粋な取得・置換。 |
| `contracts` | `model` | 4 JSONの読込・型と検証。 |
| `log` | `model` | 構造化イベント・ログ生成。 |
| `geometry` | `model`, `contracts` | 位置列挙・移動方向・通行可否、2×2床判定、Bresenham、距離・射線・射程、orthogonal raw costとtie-breakの純粋resolver。`generate._has_floor_square`、`engine.is_impassable_cell`、`movement_raw_cost_for_step`、`_orthogonal_step_raw_cost`、`is_attackable_position`等の共通判定を一箇所に集約し、generation・movement・combat・restoreで再利用。 |
| `observation` | `model`, `contracts`, `geometry` | `observation_area`、`reveal_observation`、全観測、known cell参照。 |
| `objects` | `model`, `contracts`, `log`, `geometry` | interaction・消費/起動・station/salvage reward、enemy drop object生成、persistent object flagの復元。状態更新の結果とイベントを返しcombatの進行には依存しない。 |
| `movement` | `model`, `contracts`, `log`, `geometry`, `observation` | 経路探索、移動とfuel/turn、部分停止、WAIT/WARP_EXITおよびMOVE_TOの結果・イベント。 |
| `combat` | `model`, `contracts`, `log`, `geometry`, `objects` | attack/enemy phase、target選択・視認判定、反撃、敵経路探索、drop生成のobjects呼び出し。移動phaseの適用やengineへのdispatchは行わない。 |
| `encounter` | `model`, `log`, `geometry` | fixed encounter の検証・生成・drop判定。fixtureが明示した結果と通常遭遇実装は区別する。 |
| `generate` | `model`, `contracts`, `geometry` | descriptorからSRS生成、2×2床判定を共通resolverに委譲。 |
| `engine` | `model`, `contracts`, `log`, `geometry`, `objects`, `observation`, `movement`, `combat` | 公開コマンドdispatch、snapshot/restore、legacyと統合戦闘の入口、統合movement→combat phase進行。 |

現行 `_apply_move_to` は経路算出後に `apply_srs_command` を再呼出する。移植時は `movement` 内で同じ `MOVE_ROUTE` resolverへ直接渡し、`_override_move_to_event` のpayload、部分停止、cost modeとイベント順を維持する。これにより `movement → engine → movement` の循環をなくす。敵の経路探索とプレイヤー移動は共通 `geometry` のraw cost・passabilityを利用し、相互importしない。enemy dropのオブジェクト作成は `objects` が所有し、`combat → objects` のみとする。playerの同期置換はcombatを参照しない `model` の純粋helperとし、objectsとcombatの両方が使う。geometryが送出する `SrsCombatError` を含む現行SRS例外型は `model` が所有し、公開API用に `engine` から同じクラスを再exportする。`restore_srs_state` は `engine → geometry, objects` で整合検証・flag復元し、run保存の新規実装を導入しない。

検証: `srs/test_engine_movement.py`, `srs/test_integrated_combat*.py`, `srs/test_engine_combat.py`, `srs/test_generate.py`, `srs/test_model.py`, `srs/test_observation.py`, `srs/test_fixture_regression.py` と移植先の依存チェックで、経路、敵occupancy、射程・LOS、raw cost、2×2床、drop、復元、旧入口の状態/イベントを比較する。モジュールのtopological sortで循環を検出し、下位からengine・CLI・LRSへの逆依存を拒否する。

## 状態と情報境界

現行 `engine.GameState` がmutableなLRS状態を所有し、`actual_map` と `known_cells` / `known_routes` / `visited_cells` を分離する。生成後の銀河実マップは固定し、表示は既知情報を参照して未発見情報を表示しない。`SrsGameState` はactual map、known state、persistent state、現在位置、objects、turn、fuelと戦闘状態を保持する。SRS処理は原則 `SrsCommandResult` の新状態と構造化eventsを返す。`game` の統合状態はLRSと現在SRSを所有し、CLIがそれらのfieldを直接変更しない。単体fixtureの明示map、観測、遭遇結果の優先順位は現行fixture契約を維持する。

現行 `integrated_play.py` は `last_event_summary` と表示文字列、LRS直接変更を保持する。提案では表示用の直近サマリーはCLIの表示状態に移し、gameは結果の種類・座標・イベント等の構造化値を返す。出力文言はCLI formatterに閉じ込め、既存snapshotを維持する。HELP/LOOK/STATUS/QUITの文字列はCLIが所有する。操作結果から表示を生成する時に未発見actual情報を漏らさない。

### 統合結果の具体契約（レビュー対象）

現行 `IntegratedCommand(kind: str, directions: tuple[str, ...] = (), raw: str = "")` をparserで生成する。gameの `apply_command` に渡す `kind` は `MOVE`、`INTERACT`、`EXIT` のみとし、HELP/LOOK/STATUS/QUIT/UNKNOWNはCLIで処理する。gameの `IntegratedCommandResult` は `accepted: bool`, `command_type: str`, `reason: str | None`, `events: tuple[GameEvent | SrsTurnEvent, ...]`, `lrs_before: tuple[int, int]`, `lrs_after: tuple[int, int]`, `srs_before: Position`, `srs_after: Position` を持つ。CLIの処理結果はこれに相当するaccepted・表示内容とQUIT時の `should_quit` を所有する。`changed_lrs_position` と `changed_srs_position` はそれぞれ前後値の不等から得る。LRSは内部・表示とも **1始まり（各軸1〜8）**、SRSは内部 **0始まり（各軸0〜8）** で、SRSの表示のみ各軸に1を加える。前後値・fixture・ログの座標基準を変換・変更しない。たとえば現行の東へのEXITはLRS `(1,1) → (2,1)` をそのまま表示し、SRS内部 `(8,4) → (0,4)` を `(9,5) → (1,5)` と表示する。`reason` は機械可読の拒否理由であり表示文ではない。`events` は既存SRS eventを順序・payloadを変えずに含め、統合専用 `GameEvent` は `kind` と構造化payloadを持つ。現行にない外部schemaや永続形式として公開しない。

結果のイベントは次の順序で返す。MOVE/INTERACTはSRSが返した全eventsをそのまま保持。EXIT成功は `EXIT_ACCEPTED(direction, source_srs_position)`、`LRS_MOVED(direction, from_position, to_position)`、`SRS_ENTERED(sector_type, position)` の3件であり、formatterは現行3行の順番で生成する。SRS WARP検証結果は成功判定に使い、同じ行を二重出力しない。MOVEの部分進行は `accepted` と `srs_before/after` を独立に報告する。エンジン呼出前の拒否とSRS由来の拒否は以下のとおり分ける。

| 現行条件・照合先 `test_integrated_play.py` | game結果のreason/event案 | CLIの現行表示行 |
|---|---|---|
| MOVE方向不正（`test_move_invalid_direction_rejected_without_changing_positions`） | `INVALID_DIRECTION`、`COMMAND_REJECTED(command_type="MOVE", reason=INVALID_DIRECTION)` | `MOVE  rejected: invalid direction` |
| INTERACTの敵存在（`test_interact_enemy_presence_rejects_before_target_search`） | `ENEMY_PRESENCE`、`COMMAND_REJECTED(command_type="INTERACT", reason=ENEMY_PRESENCE)`。探索・SRS呼出前に判定 | `INTERACT rejected: enemy presence` |
| INTERACT対象なし（`test_interact_rejected_without_object_or_position_change`） | `NO_OBJECT`、`COMMAND_REJECTED(command_type="INTERACT", reason=NO_OBJECT, position=srs_before)` | `INTERACT rejected: no object at SRS=(x,y)` |
| EXIT方向不正（`test_exit_invalid_direction_rejected_without_changing_positions`） | `INVALID_DIRECTION`、`COMMAND_REJECTED(command_type="EXIT", reason=INVALID_DIRECTION)` | `EXIT  rejected: invalid direction` |
| SRS WARP不成立（`test_exit_rejected_without_matching_warp_flag`、`test_exit_out_of_bounds_rejected_by_source_warp_contract`、`test_actual_rift_rejected_despite_unknown_or_open_route`） | `WARP_REJECTED`、SRSの `WARP_EXIT_REJECTED` eventをpayloadを含めそのまま保持。SRSの `outcome` は敵存在・SRS範囲外・blocked edge・warp flag不在を区別する | 内部outcomeに関係なく `EXIT  rejected: no {direction} warp point at SRS=(x,y)` |
| WARP成功後のLRS範囲外（`test_exit_bounds_defense_rejects_even_if_warp_engine_accepts`） | `LRS_OUT_OF_BOUNDS`、`COMMAND_REJECTED(command_type="EXIT", reason=LRS_OUT_OF_BOUNDS, direction=direction)` | `EXIT  rejected: {direction} would leave LRS map` |
| WARP成功後の実RIFT（`test_actual_rift_rejected_despite_unknown_or_open_route`） | `LRS_RIFT_BLOCKED`、`COMMAND_REJECTED(command_type="EXIT", reason=LRS_RIFT_BLOCKED, direction=direction)` | `EXIT  rejected: {direction} edge is blocked by RIFT` |
| MOVE/INTERACTがSRSから拒否を受けた場合（例: `test_interact_candidate_order_and_consumed_no_fallback`、`test_interact_rejects_out_of_range_and_full_cache`） | SRSの拒否eventsを順序・payloadそのまま保持し、`reason` はSRS outcomeを参照。重複の `COMMAND_REJECTED` は追加しない | 既存 `srs_event_format` による行をそのまま出力 |

EXITでSRSのeventsが空の異常入力は現行の `_warp_exit_result_accepted` と同様に不成立とし、`WARP_REJECTED` とposition/direction付き `COMMAND_REJECTED` を返して同じ汎用行を生成する。SRSが拒否eventを返した場合には追加拒否eventやSRS固有の詳細行を表示しない。これは現行CLI互換であり、#7/#8の将来仕様を先取りしない。拒否時は各前後座標を現行の値のまま返す。

HELP/LOOK/STATUS/QUIT/UNKNOWNにgameイベントを新設しない。CLIは現行HELP/LOOK/STATUS/QUITの結果・表示、UNKNOWNの拒否行、QUITの終了を維持する。旧 `execute_integrated_command` を直接呼ぶ `test_look_does_not_change_state`、`test_status_does_not_change_state`、`test_help_does_not_change_state_and_lists_future_commands`、`test_unknown_command_rejected_without_crash` とQUIT関連のテストはCLI側へ移し、状態無変更・結果・表示・終了を検証する。直接呼出の旧APIを維持することは要求しない。

CLIの表示状態が `last_event_summary: str | None` を所有する。初期値は実効seedによる `GAME  started seed=...`。MOVEは最初の表示行、INTERACTとEXITは最後の表示行を採用し、invalid MOVE/INTERACT/EXITの拒否行も更新する。HELP/LOOK/STATUS/QUITとUNKNOWNは更新しない。eventsが空のMOVE/INTERACTも直近値を保持する。`test_integrated_play.py` の出力・位置・拒否と `test_hud.py`、SRS event formatterテストを照合し、現行summary_linesの行順・文面を比較する。画面更新前にformatterを通し、gameに表示文字列を保存しない。

成功EXITは元のSRSのfuel/max_fuel/player_stateを新セクターへ引き継ぎ、LRSの位置、visited、known route、turn、path、reveal、statusを変更する。LRS fuelの消費・補給をここに新規導入しない。拒否・移動先生成例外ではLRS/SRS状態の代入を行わず、例外は現行どおり伝播する。表示状態の拒否行更新はCLIの責務であり、ゲーム状態の原子性と区別する。既存実装の成功時にWARPの返却stateを採用していない点も維持する。再訪保存や共有船体の新設は対象外。

現行EXITはSRSのWARP検証、LRS範囲とriftの検査、移動先SRSの生成を経て、LRSのdeepcopyに位置・訪問・既知経路・turn・path・観測・statusを適用後、両状態を置き換える。移植後も既存の成功・拒否結果や燃料計算を変更しない。生成エラー時は代入前であり旧状態を保つ。拒否表示はCLI側に移す。移行のみでは [sector_persistence.md](../specs/sector_persistence.md) の再訪snapshot・保存や共有船体など未実装の完成版契約を実装済みと扱わない。仕様が要求する成功時のsource snapshot、再訪復元、RNGを含む原子性は対応後続issueの責務である。

## 公開境界案と失敗時

次のシグネチャは移行後の**提案**。現行で使われる呼び出しを調査し、fixtureとテストを同時に移す。型のfieldや詳細payloadは台帳・現行テスト・仕様を維持し、以下の要約だけで新しい仕様を定義しない。

| API | 契約 |
|---|---|
| `lrs.engine.create_game(requested_seed: int, settings: GameSettings = DEFAULT_SETTINGS) -> GameState` | 指定seedから到達可能mapを生成し、要求seed・実効seed・再試行数を保持。生成失敗は `GenerationError`。 |
| `lrs.engine.apply_command(state: GameState, command: str) -> TurnEvent` | 現行mutable状態を更新、eventを返す。拒否時のカウンタ等も既存挙動通りであり、すべての拒否が無変更とは仮定しない。 |
| `lrs.engine.run_commands(requested_seed, commands, ...) -> GameLog`、`create_game_from_actual_map(...)` | 明示map・実行ログの現行引数と検証を維持。schema v3の形と順序を維持する。 |
| `srs.generate.create_sector(descriptor: SectorDescriptor, *, width=9, height=9, contracts: SrsContracts) -> SrsGameState` | descriptorを検証し決定的に初期mapを生成。無効値では例外。 |
| `srs.engine.apply_srs_command(state: SrsGameState, command: SrsCommand, *, contracts: SrsContracts, cost_mode: CostMode \| None = None) -> SrsCommandResult` | 単体/fixtureのlegacy入口。イベントと新状態を返し、拒否payload・turn・cost・部分移動の現行挙動を保つ。 |
| `srs.engine.apply_integrated_combat_command(state: SrsGameState, command: SrsCommand, *, contracts: SrsContracts, target_enemy_id: str \| None = None) -> SrsCommandResult` | 統合戦闘入口。phase、payload、可視標的、敵占有cellを検証し、移動とphase進行をまとめる。phase進行失敗は元stateと拒否eventを返す。legacy入口へ統合しない。 |
| `srs.engine.finish_integrated_combat_movement(state: SrsGameState, *, contracts: SrsContracts) -> SrsCommandResult` | 移動phase終了と自動標的選択を行い、失敗時は元stateを返す。 |
| `game.engine.create_game(seed: int, *, contracts: SrsContracts) -> IntegratedGameState`、`game.engine.apply_command(state: IntegratedGameState, command: IntegratedCommand, *, contracts: SrsContracts) -> IntegratedCommandResult` | 現行統合生成・実行の分離先案。MOVE/INTERACT/EXITを受け、結果はaccepted、種類、構造化events/理由、前後位置を持ち、表示文字列を含めない。QUIT等の終了指示はCLIが所有する。EXITの検査・生成に失敗した場合はLRS/SRSを確定しない。 |
| `cli.main.main(argv: Sequence[str] \| None = None, *, stdin: TextIO \| None = None, stdout: TextIO \| None = None, stderr: TextIO \| None = None) -> int` | 現行入出力・終了契約を保つ。入力正規化はparser、描画はrender側。 |

`run_srs_commands`、`snapshot_srs_state` / `restore_srs_state`、`run_fixture_data` および観測・経路関連の既存使用箇所も移管し、移植台帳で関数ごとに公開/内部を識別する。SRSのlegacy `COMBAT_STEP` と統合入口はpayload検証、標的可視性、occupied cell、phase進行、rollbackが異なるため、同じ関数に置き換えない。legacy snapshot/restoreの初期化と統合runの保存復元も異なる。

## RNGとイベント

LRS生成は `random.Random(seed)`、rift抽選は別の `Random(f"{seed}:rift")` を使い、実効seedと再試行の扱いが結果を決める。SRS生成はdescriptorのseed、enemy dropはsector ID・seed等から作る局所RNGを使う。現状の順序・seed派生・明示fixtureを変更しない。新しいrun所有RNGは未実装であり、将来追加時には状態継続とsaveを別設計する。グローバルRNGや時刻依存を持ち込まない。LRS `TurnEvent` / `GameLog` とSRS `SrsTurnEvent` / `SrsGameLog` は各engineが構造化して生成し、formatterが文字列化する。イベントの順序、payload、schemaと単体/統合の差を回帰として扱う。

## 配布・開発環境案

- #73採用済み: Python **3.12以上**、build backend `setuptools.build_meta`。現行の動作確認は3.12.3であり、上位版の実績を意味しない。build依存バージョンはwheel構築時に検証する。
- `pyproject.toml` の `[build-system]` に `requires = ["setuptools"]` と `build-backend = "setuptools.build_meta"`、`[project]` に `requires-python = ">=3.12"` と `[project.scripts] galactic-exodus = "galactic_exodus.cli.main:main"`、`[tool.setuptools.packages.find] where = ["src"]`、`[tool.setuptools.package-data]` に4 JSONを指定する。wheel内容の検証を必須とする。
- `importlib.resources.files(...)` の `read_text(encoding="utf-8")` で配布資源を読む。JSON自体を改変せず、明示 `Path` を受けるloaderはfixture/テスト用に維持し、default loaderだけpackage資源へ切り替える。`__file__` からrepository rootを推測せず、wheel install後にリポジトリ外cwdで4ファイルの読込と整合検証を実施する。
- 完成後、`python -m pip install -e .` 後の `python -m galactic_exodus --seed 42` と `galactic-exodus --seed 42` は同じ `cli.main:main` に到達する。開発専用runnerはリポジトリ直下 `tools/` に置き、製品wheelには含めない。editable install後、リポジトリをカレントディレクトリとして `python -m tools.replay_phase1_reference --fixtures tests/fixtures/lrs/phase1_reference.json`、`python -m tools.srs.run_fixture tests/fixtures/srs/resource_cache_single_9x9.json` で実行する。これらは移行後の新パスであり現行コマンドではない。tools自体の発見は明示された開発用module実行位置を使い、ゲームパッケージのimportや資源探索はcwd推測・`sys.path` 書換えに依存させない。外部cwdではwheelに含まれないtoolsの起動を要求せず、製品CLIと資源を検証する。
- #75–#78 の部分移行では `galactic_exodus` と `cli` の `__init__.py` は未移植の `game` / `cli.main` をimportしない。特に #77 の `cli.srs_render` import で `cli.main` が必要にならないようにする。#75 では最終 `[project.scripts]` のメタデータ登録自体は可能だが、editable installはentry point callableを実行・importせず完了しなければならず、未移植 `cli.main` をロードするビルドhookを設けない。#75–#78 の `galactic-exodus` と `python -m galactic_exodus` は未実装CLIの起動を成功条件に含めず、起動未対応と明示する。最終入口実装と両コマンドの実動作・同一結果は #79 で検証する。ダミーの成功応答や旧コード/obsoleteへの一時依存で充足しない。
- `python -m unittest discover tests` が全現役テストを重複なく収集するよう `tests` 以下の発見可能なpackageを整備し、テスト間importのhelperは `tests/support` に移す。editable install後に実行し、wheel検証は別のクリーン環境でインストール、repository外からmodule・console起動とresource読込を確認する。cwdや `sys.path` の直接変更に依存しない。
- #73採用済み: 旧 `integrated_play.py`、`srs.run_fixture`、ルートimportは最終統合時に廃止し、恒久shimは設けない。README・実行例・ツールと利用テストを同じ移行で同期する。既存の外部利用者には破壊的変更となる。

現行 `replay_phase1_reference.py` は `archive/evaluation/phase1_lrs/validate_phase1_spec.py` を直接利用する。#73採用済み: #76 で現役fixture schema検証に必要な部分だけを `tools/` の現役開発支援へ移管し、12件と負例を確認する。旧CSV/仕様文書検証は移さず、archive依存の恒久維持はしない。

## 設計レビューで承認が必要な点

1. 統合結果の構造化field・拒否reasonとSRS内部DAGをレビューし、後続issueで実際の契約と照合する。
2. 共有船体、run保存、再訪、通常遭遇などは仕様は存在するが現行で未実装の部分がある。対応issueで設計・実装し、この移行で先取りしない。
