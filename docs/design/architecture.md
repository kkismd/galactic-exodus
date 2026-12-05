# src移行アーキテクチャ案

状態: **レビュー用提案・未承認**。対象は main `811bf95b1134dec0c4f4801a00c4f6baad4a90d6` の実装の責務移動であり、ゲーム仕様の変更や未実装仕様の実現を指示しない。ゲームルールは [仕様索引](../specs/README.md)、個別の移送先は [移植台帳](migration_inventory.md)、順序・ゲートは [移行計画](migration_plan.md) を優先する。本案は設計承認および文書PRのmain mergeまで実装着手の根拠ではない。

## 依存方向と責務

矢印は import 方向。`cli → game → lrs, srs`、`cli → lrs, srs`（読み取り・整形のみ）、各領域内では `engine → model, log, generate, topology/geometry, contracts`、`generate → model, contracts`、`log → model`。`game` は両領域の公開操作を組み合わせ、`lrs` と `srs` は互いにも `game` / `cli` にも依存しない。model は上位層、表示、ファイルI/Oをimportしない。データ読込は `srs.contracts` の境界、表示・入出力は `cli` の境界で行う。循環を避けるため共通の幾何関数は利用領域に置き、双方で本当に必要なら依存を調査してから下位へ移す。現在 `srs.engine` が `generate._has_floor_square` を参照する箇所は、双方が `geometry` を参照するよう移す候補でありprivate関数を横断参照しない。

| 配置案 | 責務 |
|---|---|
| `game.model`, `game.commands` | 統合状態、入力に依存しないコマンドと結果。文字列による表示を持たない。 |
| `game.engine`, `game.sector` | commandの統合実行、SRS生成/入場、成功EXITの検証と確定。状態所有者は `game`。 |
| `lrs.model`, `lrs.engine` | actual・known・進行状態と既存LRS操作。統合EXIT専用の状態変更もLRS側操作へ移す。 |
| `lrs.generate`, `lrs.topology`, `lrs.log` | `simulate.py` から現役の生成・辺・到達性と GameLog v3 の組立・直列化を分離。評価分析部分はランタイム生成の根拠にしない。 |
| `srs.model`, `srs.contracts`, `srs.generate`, `srs.log` | 型・検証、設定契約、セクター生成、構造化イベント。fixture用snapshotとrun saveは別契約。 |
| `srs.engine`, `observation`, `movement`, `combat`, `objects`, `encounter`, `geometry` | engineは公開コマンドの振り分け。観測、移動、戦闘、対話、遭遇、線分/距離をそれぞれ担当。呼び出し方向を実移植時に確認し循環を作らない。 |
| `cli.main`, `parser`, `render`, `lrs_render`, `srs_render`, `lrs_event_format`, `srs_event_format`, `hud` | コマンド入力、文字列化、画面、stream処理。ゲームの状態変更と乱数決定を持たない。 |
| `data` | 現在の4 JSONを内容無変更でpackage dataに格納する候補。fixturesは実行時データと区別。 |

独立した `events/` は現状不要。LRS/SRSの型とpayloadは異なり、それぞれのmodel/logが所有する。共通船体を先行実装すると現在のLRS燃料とSRS fuel/player_stateの異なる契約を暗黙に統合するため、#14 等の仕様対応まで実装しない。`persistence/` もrun saveの実装時に設計し、空パッケージを作らない。保存用アダプタは `game` の状態を読む外側に置き、engineがディスク・JSON・CLIへ逆依存しない。保存対象・原子性・再現性は [run_save.md](../specs/run_save.md) に従い、既存GameLog v3、SRS snapshot、fixture schemaをsave形式と混同しない。

## 状態と情報境界

現行 `engine.GameState` がmutableなLRS状態を所有し、`actual_map` と `known_cells` / `known_routes` / `visited_cells` を分離する。生成後の銀河実マップは固定し、表示は既知情報を参照して未発見情報を表示しない。`SrsGameState` はactual map、known state、persistent state、現在位置、objects、turn、fuelと戦闘状態を保持する。SRS処理は原則 `SrsCommandResult` の新状態と構造化eventsを返す。`game` の統合状態はLRSと現在SRSを所有し、CLIがそれらのfieldを直接変更しない。単体fixtureの明示map、観測、遭遇結果の優先順位は現行fixture契約を維持する。

現行 `integrated_play.py` は `last_event_summary` と表示文字列、LRS直接変更を保持する。提案では表示用の直近サマリーはCLIの表示状態に移し、gameは結果の種類・座標・イベント等の構造化値を返す。出力文言はCLI formatterに閉じ込め、既存snapshotを維持する。HELP/LOOK/STATUS/QUITの文字列はCLIが所有する。操作結果から表示を生成する時に未発見actual情報を漏らさない。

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
| `game.engine.create_game(seed: int, *, contracts: SrsContracts) -> IntegratedGameState`、`game.engine.apply_command(state: IntegratedGameState, command: IntegratedCommand, *, contracts: SrsContracts) -> IntegratedCommandResult` | 現行統合生成・実行の分離先案。結果はaccepted、種類、構造化events/理由、位置変更、終了指示を持ち、表示文字列を含めない。EXITの検査・生成に失敗した場合はLRS/SRSを確定しない。 |
| `cli.main.main(argv: Sequence[str] \| None = None, *, stdin: TextIO \| None = None, stdout: TextIO \| None = None, stderr: TextIO \| None = None) -> int` | 現行入出力・終了契約を保つ。入力正規化はparser、描画はrender側。 |

`run_srs_commands`、`snapshot_srs_state` / `restore_srs_state`、`run_fixture_data` および観測・経路関連の既存使用箇所も移管し、移植台帳で関数ごとに公開/内部を識別する。SRSのlegacy `COMBAT_STEP` と統合入口はpayload検証、標的可視性、occupied cell、phase進行、rollbackが異なるため、同じ関数に置き換えない。legacy snapshot/restoreの初期化と統合runの保存復元も異なる。

## RNGとイベント

LRS生成は `random.Random(seed)`、rift抽選は別の `Random(f"{seed}:rift")` を使い、実効seedと再試行の扱いが結果を決める。SRS生成はdescriptorのseed、enemy dropはsector ID・seed等から作る局所RNGを使う。現状の順序・seed派生・明示fixtureを変更しない。新しいrun所有RNGは未実装であり、将来追加時には状態継続とsaveを別設計する。グローバルRNGや時刻依存を持ち込まない。LRS `TurnEvent` / `GameLog` とSRS `SrsTurnEvent` / `SrsGameLog` は各engineが構造化して生成し、formatterが文字列化する。イベントの順序、payload、schemaと単体/統合の差を回帰として扱う。

## 配布・開発環境案

- Python **3.10以上**を推奨案とする。現行の `X | Y` 型構文や `dataclass(slots=True)` の最低版が根拠。調査環境の3.12だけを動作確認済みとして扱い、最小版・上限はCIと依存を調査しレビューで確定する。
- `pyproject.toml` に PEP 517 build backendとして `setuptools.build_meta`、`[project]` の `requires-python = ">=3.10"`、`[tool.setuptools.packages.find] where = ["src"]`、`galactic_exodus.data` の4 JSONをpackage dataとして明示する案。backendとバージョン固定は再現可能なwheelビルド検証後に承認する。
- `importlib.resources.files(...)` の `read_text(encoding="utf-8")` で配布資源を読む。JSON自体を改変せず、明示 `Path` を受けるloaderはfixture/テスト用に維持し、default loaderだけpackage資源へ切り替える。`__file__` からrepository rootを推測せず、wheel install後にリポジトリ外cwdで4ファイルの読込と整合検証を実施する。
- `python -m pip install -e .` 後、`python -m galactic_exodus --seed 42` と `galactic-exodus --seed 42` が同じ `cli.main:main` に到達する。fixture runnerはパッケージ内の明示module（例 `python -m galactic_exodus.tools.run_fixture <fixture-path>`）として設計し、明示入力パスを受ける。LRS reference replayも同様に外部入力として走らせ、schema v1の12件とGameLog v3を保つ。具体module名と後方互換期間はレビューで確定する。
- `python -m unittest discover tests` が全現役テストを重複なく収集するよう `tests` 以下の発見可能なpackageを整備し、テスト間importのhelperは `tests/support` に移す。editable install後に実行し、wheel検証は別のクリーン環境でインストール、repository外からmodule・console起動とresource読込を確認する。cwdや `sys.path` の直接変更に依存しない。
- 旧 `integrated_play.py`、`srs.run_fixture`、ルートimportの互換は提案として最終統合時の廃止を推奨する。永続shimは二重正本の原因になるため設けず、README・実行例・ツールと利用テストを同一PRで更新する。ただし外部利用者への破壊的変更であり、廃止時期・一時shimの必要性は明示承認を要する。

現行 `replay_phase1_reference.py` は `archive/evaluation/phase1_lrs/validate_phase1_spec.py` を直接利用する。履歴ディレクトリを無条件に切り離すと12件のreference replayが壊れる。利用関数とfixture schemaを検証し、現役replayが必要とする検証を現役のfixture supportへ移すか、archive依存を明示して維持するかを #74 のbaseline後に判断する。評価実装の全体を仕様や製品APIに格上げしない。

## 設計レビューで承認が必要な点

1. Python最低版とbackend（上記案、代替は対応版を狭める/別backend）。検証対象と環境保守費に影響。
2. 旧入口とimportの廃止時期（一時shim案と最終統合での廃止案）。外部利用者と移行期間中のテストに影響。
3. replayのarchive依存の扱い。機械的削除ではreference保証を失うため、依存の必要部分とライセンス・比較結果を確認する。
4. 統合結果の構造化fieldとモジュール境界。上の型は概念設計であり、現行文字列・イベントを失わずに表せる具体fieldのレビューを経て後続issueに固定する。
5. 共有船体、run保存、再訪、通常遭遇などは仕様は存在するが現行で未実装の部分がある。対応issueで設計・実装し、この移行で先取りしない。
