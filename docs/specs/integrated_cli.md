# Galactic Exodus integrated CLI specification

Source issue: #1241
Implementation issues: #1242, #1243, #1244, #1245, #1250, #1252, #1255
Traceability audit: #1260
Follow-up: #1268, #1279, #1281

この文書は、Galactic Exodus integrated command-response CLI の正本仕様である。
#1268 では特に `EXIT <dir>` 制約の implemented / deferred を明確化した。
#1279 では non-EXIT command surface を補完し、SRS移動入力を `MOVE <route>` に一本化する方針を正本化する。
#1281 では、敵エンカウンター後の SRS combat phase を含む command-response loop を正本化する。

## 統合燃料の仕様境界

#14 で承認された完成版の燃料・補給・EXIT消費は [ship_state.md](ship_state.md) を正本とする。本書の minimal prototype に関する deferred / implemented 記述は実装時点の記録であり、完成版の燃料仕様を延期・上書きするものではない。実装は #5 / #15 で行う。

## CLIの基本方針

integrated CLI は、単一の command-response loop として動作する。

```text
COMMAND> <user input>
```

入力modeを LRS / SRS で分けない。
LRS map、SRS map、HUD は入力modeではなく response panel として表示する。
combat中も別入力modeには切り替えず、同じ `COMMAND>` loop のまま phase に応じて受理commandを切り替える。

## response panel順

各command後の出力順は次を基本とする。

```text
RESULT
LRS
SRS
HUD
LOG  optional
```

現行 `integrated_play.py` では `RESULT`, `LRS`, `SRS`, `HUD` を返す。
詳細LOG panelは必要に応じて後続で追加する。

combat中に target指定commandを受け付ける場合は、SRS map上で visible enemy を `e1`, `e2`, ... のような target id 付き token として直接表示する。
同じresponse内では、TARGETS panel または combat summary により、表示用 `E1` / `E2` の位置・tier・HPを補助表示する。内部 `enemy_id` は通常画面に表示しない（#58）。

```text
combat SRS map:
  visible targetable enemies are rendered as e1, e2, ...
  non-enemy cells are padded to the same cell token width

TARGETS optional:
  E1  tier=TIER1  position=(display_x,display_y)  hp=<current>/<max>
  E2  tier=TIER2  position=(display_x,display_y)  hp=<current>/<max>
```

combat display map では複数文字tokenを扱うため、cell幅を固定する。

```text
cell_token_width = max(2, longest_visible_cell_token_width)
```

通常cell symbolも同じ幅にpaddingし、列位置が崩れないようにする。
map上の `e1` / `e2` は表示tokenであり、CLI入力では case-insensitive に `E1` / `E2` を受け付ける。
TARGETS panel自体は #1281 / #1283 時点ではCLI表示契約として定義し、実装は後続issueで扱う。

## command parsing

入力は次の正規化を受ける。

```text
- 前後空白を除去
- uppercase化
- commaをspaceへ変換
- 連続空白を1つへ圧縮
- control character / backspaceを入力処理で吸収
```

CLI command surface:

| Command | 意味 | LRS position change | SRS position change |
|---|---|---:|---:|
| `MOVE <route>` | SRS内route移動 | no | yes, if accepted |
| `WAIT` | 探索・戦闘移動フェイズで移動せずSRS turnを進める | no | no |
| `INTERACT` | SRS object interaction | no | no |
| `EXIT <dir>` | SRSから隣接LRS sectorへ移動 | yes, if accepted | yes, new sector entry |
| `ATTACK <target_id>` | combat player action | no | no |
| `ATTACK <weapon> <target_id>` | weapon指定つきcombat player action | no | no |
| `SKIP` | combat player attack phaseで攻撃しない | no | no |
| `COUNTER` | enemy attackへのphaser counterattack | no | no |
| `DEFEND` | enemy attackへのdefend reaction | no | no |
| `LOOK` | 現在状態を見る | no | no |
| `STATUS` | 状態を見る | no | no |
| `HELP` | command help | no | no |
| `Q` / `QUIT` | session終了 | no | no |
| unknown command | 未知command / parser error | no | no |

`MOVE <route>` は SRS movement専用である。
LRS positionを変更するのは `EXIT <dir>` のみである。

`N` / `E` / `S` / `W` は direction token としては有効だが、standalone CLI command としては受け付けない。

```text
MOVE N        accepted as MOVE route=(N)
MOVE N E W S  accepted as MOVE route=(N,E,W,S)
N             rejected as unknown command or explicit rejected standalone direction
E             rejected as unknown command or explicit rejected standalone direction
S             rejected as unknown command or explicit rejected standalone direction
W             rejected as unknown command or explicit rejected standalone direction
```

理由:

```text
- Phase 2 baselineでは movement_points_per_turn = 4
- 1 accepted movement command = 1 SRS turn
- `N` を4回入力すると4 SRS turnを消費し、1turnに最大4step移動できる設計と直感的にずれる
- `MOVE <route>` に一本化すると、ユーザー入力単位とSRS turn境界が一致する
- 単独方向入力を後から1turnにまとめる方式は、入力途中状態 / cancel / partial preview / encounter timing が複雑になる
```

現行実装では、`parse_integrated_command(...)` が `N/E/S/W` 単独入力を `COMMAND_MOVE` として受け付ける。
これは後続実装issueで `COMMAND_UNKNOWN` または explicit rejected command へ変更する。

## non-EXIT commands

### LOOK

`LOOK` は現在状態を再表示するcommandである。

```text
accepted = true
LRS position change = no
SRS position change = no
SRS turn change = no
```

### STATUS

`STATUS` は現在のship / sector状態を確認するcommandである。

```text
accepted = true
LRS position change = no
SRS position change = no
SRS turn change = no
```

現行minimal CLIでは、`STATUS` の詳細はHUD表示に寄せている。
必要なら後続で、status専用summaryを拡張する。

### HELP

`HELP` は使用可能commandを案内するcommandである。

```text
accepted = true
LRS position change = no
SRS position change = no
SRS turn change = no
```

HELPは、現在phaseで使用可能なcommandを案内する。
EXPLORATION / COMBAT_MOVEMENT では canonical commandとして `MOVE <route>` と `WAIT` を案内する（実装は #7 / #37 の分担に従う）。
`N/E/S/W` 単独commandは案内しない。
combat phaseでは `ATTACK`, `SKIP`, `COUNTER`, `DEFEND` など、現在phaseで受理可能なcommandを案内する。

### Q / QUIT

`Q` / `QUIT` はsessionを終了するcommandである。

```text
accepted = true
should_quit = true
LRS position change = no
SRS position change = no
SRS turn change = no
```

### INTERACT

`INTERACT` は、現在のSRS positionに対して object interaction を試行するcommandである。

対象objectとrange条件は `srs_movement.md` を正本とする。

```text
RESOURCE_CACHE  SAME_CELL
SALVAGE         SAME_CELL
STATION         ADJACENT
```

accepted interaction は 1 SRS turn を消費する。
rejected interaction は SRS turn を消費しない。

#### 統合CLIの対象選択・拒否契約

決定根拠: [kkismd/tbx#1345](https://github.com/kkismd/tbx/issues/1345) §3.1–3.8 / §7。正本反映 #49、実装 #6。

canonical command は引数なしの `INTERACT` のみとする。`INTERACT <object_id>`、`I`、`USE`、`PICKUP`、`ACTIVATE` は受理しない。探索時の HELP では INTERACT を案内する。phase全体の管理は後続 #7 とする。

- EXPLORATION でのみ受理対象とする。敵が存在する（`combat_state.enemy_presence == true`）場合は CLI 側で候補探索・engine呼出前にrejectする。敵のいない combat_state が残っていることだけを理由に探索操作を拒否しない。終了済みrunの制約はphase表と [gameplay.md](gameplay.md) に従う。
- 候補は上記のrangeを満たす RESOURCE_CACHE / SALVAGE / STATION に限定する。ADJACENT は Manhattan distance == 1（斜めを含まない）。STAR / PLANET / unsupported object / range外は候補にしない。
- 複数候補の選択順は SAME_CELL を ADJACENT より優先し、次いで internal y 昇順、internal x 昇順、object_id 辞書順とする。mappingの挿入順に依存しない。同一stateなら同一objectを選ぶ。
- consumed済み RESOURCE_CACHE / SALVAGE もrange内なら候補に含め、選択後はengineの `REJECTED_ALREADY_CONSUMED` を表示する。拒否された候補から別候補へ自動的に迂回しない。activated済みSTATIONは再利用可能であり、候補から除外しない。
- 候補なしは架空object_idでengineを呼ばず、CLI側でrejectしplayerの表示座標を示す。戦闘中の拒否はその理由を示す。

選択したobject_idを `SrsCommand(command_type="INTERACT", target_object_id=...)` に渡し、`srs.engine.apply_srs_command(...)` へ委譲する。range・consumed・効果有無の最終判定、fuel / player state / object / persistent stateの更新はengineの責務とし、CLIは結果を再計算しない。

#### 引数なし操作の効果と状態保証

- RESOURCE_CACHE: [srs_movement.md](srs_movement.md) の消費・clamp・満タン時 `REJECTED_NO_EFFECT` に従う。完成版の通常回復量+5・明示metadata優先・共有燃料は [ship_state.md](ship_state.md) / #15 の契約であり、現行実装の+3を#6で変更しない。
- SALVAGE: `salvage_choice=None` をengineの既定 `STORE_ONLY` として解決する。初期配置と敵dropともに [srs_objects.md](srs_objects.md) の報酬・消費契約に従い、inventoryを増やす。選択回復を行わない。
- STATION: `base_upgrade_choice=None` とし、既存の全回復・activated・再利用契約に従う。強化は適用しない。
- 成功時はSRS turn +1、LRS turn・LRS/SRS位置・経路は不変。拒否時はLRS/SRSのゲーム状態（turn・資源・object・persistent stateを含む）を変更しない。拒否結果のsummary記録はゲーム進行と区別する。
- engineが返す最初のinteraction event（INTERACT_ACCEPTED / INTERACT_REJECTED）で成否を判定し、event sequenceの順を維持する。候補なし・combat中のCLI拒否はengine eventを捏造しない。基本表示は [display.md](display.md) のobject interaction / reward節に従う。

上記の対象選択・拒否と引数なし操作は #6 で実装済み。summaryはengine eventのobject identity、outcome、実際の資源変化を表示し、payloadにない値を補わない。回復・強化選択UIは #37、共有燃料・回復量の実装は #15、全イベント表示は #8、再訪復元は #30 で扱う。

### MOVE <route>

`MOVE <route>` は、SRS内movementのcanonical CLI commandである。

```text
MOVE <dir> [<dir> ...]
```

`<dir>` は direction token の列である。

```text
N
E
S
W
```

commaはspaceへ正規化されるため、次は同じrouteとして扱う。

```text
MOVE E,E,N
MOVE E E N
```

Phase 2 baselineでは、通常床で最大4stepまでを1 SRS turnとして解決する。
terrain movement cost、impassable cell、movement budgetにより途中停止する場合がある。
詳細は `srs_movement.md` の `MOVE_ROUTE` を正本とする。

`MOVE <route>` は1 accepted movement commandとして扱う。
routeが `movement_power` 未満で終わっても、そのcommandにより移動フェイズは終了し、SRS turn resolutionへ進む。

```text
MOVE N:
  1stepだけ移動
  movement_powerは余る
  移動フェイズは終了
  SRS turn resolutionへ進む
```

受理例:

```text
MOVE N
MOVE N E
MOVE N E W S
```

reject例:

```text
MOVE
MOVE X
MOVE N X
```

invalid directionを含む場合はrejectし、LRS / SRS positionを変更しない。

### WAIT

`WAIT` は、EXPLORATION または COMBAT_MOVEMENT で移動せずに移動フェイズを終了し、SRS turnを進めるcommandである（#55）。

```text
accepted = true, only in EXPLORATION or COMBAT_MOVEMENT
LRS position change = no
SRS position change = no
SRS turn advances = yes
encounter roll = yes, when enemy_presence is false
```

`WAIT` は「移動フェイズを任意に終了する」ための明示commandであり、movement_powerを消費しない。
探索中は通常どおりencounter判定の対象となる。戦闘中は追加encounter抽選を行わず、攻撃または敵行動へ進む。

### standalone direction token

`N` / `E` / `S` / `W` 単独入力は、CLI commandとしては非対応とする。

```text
N  rejected
E  rejected
S  rejected
W  rejected
```

ただし、これらは `MOVE <route>` と `EXIT <dir>` の direction token としては引き続き有効である。

```text
MOVE N
EXIT N
```

この区別により、SRS engine側の `MOVE_ROUTE` direction token仕様と、integrated CLI command surfaceを分離する。

### unknown command / parser error

未知commandや parser がcommandとして解釈できない入力はrejectする。

```text
accepted = false
LRS position change = no
SRS position change = no
SRS turn change = no
```

ユーザー向けsummaryは次を基本とする。

```text
COMMAND rejected: unknown command
```

standalone direction tokenを unknown command に丸めるか、次のような明示rejectにするかは後続実装issueで決める。

```text
MOVE rejected: use MOVE <route> instead of standalone direction
COMMAND rejected: use MOVE <route> for SRS movement
```

## CLI phase model

integrated CLI は、入力modeを増やさず、内部状態としてCLI phaseを持つ。

完成版は次のphaseを定義する。#55（2026-11-29ユーザー承認）で戦闘移動フェイズを復元し、旧kkismd/tbx#1281 / #1346の一律MOVE/WAIT禁止を変更する。

```text
EXPLORATION
COMBAT_MOVEMENT
COMBAT_PLAYER_ACTION
COMBAT_REACTION
GAME_OVER
```

必要なら内部処理の詳細phaseとして、後続で次を分ける。

```text
SRS_MOVEMENT_PHASE
SRS_TURN_RESOLUTION
SRS_ENEMY_ACTION_PHASE
```

phase別のcommand availabilityは次を基本とする。

| Command | EXPLORATION | COMBAT_MOVEMENT | COMBAT_PLAYER_ACTION | COMBAT_REACTION | GAME_OVER |
|---|---:|---:|---:|---:|---:|
| `MOVE <route>` | yes | yes | no | no | no |
| `WAIT` | yes | yes | no | no | no |
| `INTERACT` | yes | no | no | no | no |
| `EXIT <dir>` | yes | no | no | no | no |
| `ATTACK <target_id>` | no | no | yes | no | no |
| `ATTACK <weapon> <target_id>` | no | no | yes | no | no |
| `SKIP` | no | no | yes | no | no |
| `COUNTER` | no | no | no | 表示敵ありのみ | no |
| `DEFEND` | no | no | no | yes | no |
| `LOOK` | yes | yes | yes | yes | no |
| `STATUS` | yes | yes | yes | yes | no |
| `HELP` | yes | yes | yes | yes | no |
| `Q` / `QUIT` | yes | yes | yes | yes | yes |

phaseに合わないcommandはrejectし、LRS / SRS positionとSRS turnを進めない。COMBAT_REACTIONで全員非表示の場合、戦闘進行入力は汎用DEFENDのみ。COUNTERはengine未呼出で拒否し、pending・状態・turn・RNG不変。HELPにもCOUNTERを案内せずDEFENDのみを案内する（LOOK/STATUS/HELP/QUITは表の通り）。

## combat target identity

combat commandで使う `<target_id>` は、combat中のSRS map上に直接表示される target id と対応する。

combat中の visible enemy は `e1`, `e2`, ... のような複数文字tokenで描画する。
これは targetable enemy を map 上で直接識別するための表示契約であり、TARGETS panel はその補助情報を示す。
そのため、`ATTACK <target_id>` を受け付けるCLIは、同じresponse内で map token、表示target id、敵の位置の対応を保証する。

表示契約:

```text
SRS:
  visible targetable enemies are rendered as `e1`, `e2`, ...
  non-enemy cells are padded to the same fixed cell token width

TARGETS:
  E1  tier=<tier>  pos=(display_x,display_y)  hp=<current>/<max>
  E2  tier=<tier>  pos=(display_x,display_y)  hp=<current>/<max>
```

`E1` / `E2` はCLI表示用の短いtarget idであり、engine内部の `enemy_id` と同一である必要はない。
内部対応 `e1 -> E1 -> enemy_id` は表示と入力解決で共有するが、通常画面に内部IDを出さない。#58の可視集合のみを既存tier/insertion順で連番化し、非表示敵による欠番を作らない。射程外・資源不足の表示敵も連番の対象とする。各responseの番号は次の状態変化まで固定し、過去responseの番号を永続IDとして扱わない。
入力時は case-insensitive に `E1` / `E2` として扱う。

固定幅cell tokenは次で決める。

```text
cell_token_width = max(2, longest_visible_cell_token_width)
```

例:

```text
SRS:
  9  ?  ?  ?  ?  ?  ?  ?  ?  ?
  8  ?  ?  ?  ?  ?  ?  ?  ?  ?
  7  ?  ?  .  .  e1 ?  ?  ?  ?
  6  ?  ?  .  @  .  e2 ?  ?  ?

TARGETS:
  E1  tier=TIER1  pos=(5,7)  hp=3/3
  E2  tier=TIER2  pos=(6,6)  hp=5/5

COMMAND> ATTACK PHASER E1
```

後続実装では、parserはCLI target idを engine enemy_idへ解決してからSRS combat commandへ委譲する。
TARGETS panel / combat summaryは map 上の `e1` / `e2` を補助説明する表示として残す。

## combat phase command loop

敵エンカウンターは、新しい入力modeではなく、SRS commandの結果として戦闘へ遷移するeventとして扱う。遭遇を発生させた探索MOVE/WAITで当該turnの移動は完了しているため、同じturnの移動を繰り返さず表示され使用可能な武器で攻撃できる対象の有無に応じて攻撃または敵行動へ進む。

```text
EXPLORATION
  MOVE <route>
    -> movement resolved
    -> encounter roll if enemy_presence is false
    -> no encounter: EXPLORATION
    -> encounter: COMBAT_PLAYER_ACTION if visible target attackable with an available weapon exists, otherwise COMBAT_REACTION

  WAIT
    -> SRS turn advances
    -> encounter roll if enemy_presence is false
    -> no encounter: EXPLORATION
    -> encounter: COMBAT_PLAYER_ACTION if visible target attackable with an available weapon exists, otherwise COMBAT_REACTION

  INTERACT
    -> interaction resolved
    -> EXPLORATION

  EXIT <dir>
    -> exit resolved
    -> EXPLORATION in next sector
```

戦闘中の `MOVE` / `WAIT` は COMBAT_MOVEMENT のみ受理する。全戦闘phaseで `INTERACT` / `EXIT` は受理しない。特に `EXIT <dir>` は SRS engine側でも `combat_state.enemy_presence` によりrejectされる。

### COMBAT_MOVEMENT（#55）

engineの `PLAYER_MOVEMENT` に対応する入力phase。敵行動の解決後、敵が残りプレイヤーが生存していればこのphaseへ戻る。

- `MOVE <route>` / `WAIT` で移動フェイズを終了する。既存の移動予算・地形・観測・accepted/STOP_BEFOREと1 SRS turn計上・TURN_ONLYを用いる。未使用予算は持ち越さない。rejectはphase・状態・turnを変更しない。
- 移動後、表示敵に対して射程・LOS・武器資源をすべて満たす武器が少なくとも1つあれば COMBAT_PLAYER_ACTION、なければ COMBAT_REACTION に進む（#58 B）。自動射撃はしない。判定はengineに委譲し、CLIで再計算しない。
- 戦闘中は追加遭遇抽選を行わず、SRS移動で燃料を消費しない。ATTACK / SKIP / COUNTER / DEFEND および移動終了後のphase advanceは SRS turnを加算しない。combat_turnとenergy回復は既存敵行動解決の境界を維持する。
- 敵が0体ならEXPLORATION、船体破壊ならGAME_OVERを優先する。詳細な終了処理は [gameplay.md](gameplay.md)（#19）。
- #58で詳細契約を決定済み。engineの統合戦闘入口・遭遇handoff・占有判定は [srs_combat.md](srs_combat.md) と [srs_movement.md](srs_movement.md) に従う。#59でengine実装済み、#7でCLI接続、#23で通常遭遇handoffを接続する。#7で探索・戦闘共通のWAIT parser/処理を接続し、#37は他のCLI残件を扱う。現行単体engine/fixtureと統合CLIへの実装状況は区別する。

### COMBAT_PLAYER_ACTION

`COMBAT_PLAYER_ACTION` では、プレイヤーは攻撃するか、攻撃せずにskipするかを選ぶ。

```text
ATTACK <target_id>
ATTACK <weapon> <target_id>
SKIP
```

`ATTACK <target_id>` は既定武器PHASERを指定したものとして扱う。明示武器はPHASERとTORPEDOのみを受理し、TORPEDOを内部のPHOTON_TORPEDOへ変換する（旧kkismd/tbx#1346、#7）。魚雷しか使用できない場合も既定武器を自動変更せず、既存射程/資源不足の拒否契約に従う。明示TORPEDOで攻撃可能。

```text
ATTACK PHASER E1
ATTACK TORPEDO E1
```

ただし、`E1` はSRS map上の `e1` と対応するCLI target idであり、同じresponse内でTARGETS panelまたはcombat summaryにも対応を表示する。
`E1` が表示されていない状態で `ATTACK PHASER E1` を受け付けてはならない。

`SKIP` は、player attack phaseで攻撃せずにenemy action sequenceへ進めるcombat系commandである。
combat / enemy_presence active のため、追加のencounter rollは行わない。

```text
SKIP:
  player attack = none
  combat action sequence advances; SRS turn does not advance
  enemy action phase follows
  additional encounter roll = no, because combat / enemy_presence is active
```

### COMBAT_REACTION

`COMBAT_REACTION` では、開始時の表示敵について既存enemy行動順で `COUNTER` または `DEFEND` を選ぶ。非表示敵は自動DEFENDとする（#58 A）。全員非表示なら敵ID・個数を出さず汎用DEFENDを1回求める。

```text
COUNTER
DEFEND
```

`COUNTER` は初期モデルではphaser counterattackのみを扱う。
photon torpedo counterattackは扱わない。

```text
COUNTER:
  use phaser only in initial model
  photon torpedo counterattack = not supported
```

counterattack不能条件は [srs_combat.md](srs_combat.md) の既存reaction契約を参照する。

```text
counterattack unavailable when:
  target is out of range
  line of sight is blocked
  phaser energy is insufficient
```

counterattackが不能な場合は、`DEFEND` へfallbackする。

```text
COUNTER
  -> if available: phaser counterattack
  -> if unavailable: DEFEND fallback
```

`DEFEND` はincoming damageにdefend軽減を適用する。
具体的なdamage計算は [srs_combat.md](srs_combat.md) を正本とし、`integrated_cli.md` ではCLI入力契約のみを扱う。

#58の入力収集・状態保証:
- phase開始時の表示enemy集合・順序と対応する内部IDを固定し、CLIのpending stateに未入力順と選択済みmappingを保持する。個別選択の途中ではengineを呼ばず、ゲーム状態・turn・RNGを変えない。最後の入力で統合戦闘入口を1回呼ぶ。全員非表示時の汎用DEFENDも1回だけ呼ぶ。非表示敵の自動DEFENDはengineが保証する。
- 表示敵でも実際には移動のみのenemyはreactionを使用しない。COUNTER可否とfallbackはengineが解決する。
- LOOK/STATUS/HELP、unknown、phase不一致ではpendingを保持し、敵行動を進めない。最後の入力でengine拒否なら、その入力直前のpending（それ以前の選択を保持、最後の選択は未確定）とゲーム状態に戻し再入力可能とする。成功時はclearし次phaseをengine結果から導出。Q/QUITはsession終了。保存対象の詳細は #35 / #36。
- 通常画面のmap/TARGETS/HUD/RESULT/LAST/encounter・reaction表示で非表示敵の個体数・ID・位置・編成を公開しない。内部eventは完全保持し表示側で制限する（[display.md](display.md)）。

reaction phaseでは `SKIP` を作らない。
enemy攻撃への非反撃は `DEFEND` に寄せる。

### WAIT / SKIP / encounter roll policy

`WAIT` と `SKIP` は分けて扱う。

```text
WAIT:
  EXPLORATION / COMBAT_MOVEMENT command
  移動せずに移動フェイズを終了しSRS turnを進める
  enemy_presence が false の場合、通常どおり encounter判定対象
  enemy_presence が true の場合、追加encounterなしで攻撃または敵行動へ

SKIP:
  combat player attack phase command
  攻撃せずにenemy actionへ進む
  combat / enemy_presence active のため、追加の encounter roll は行わない
```

将来、EXPLORATION に `END_MOVE` / `SKIP_MOVE` のような探索系skip commandを追加する場合は、`WAIT` と同じくSRS turnを進め、enemy_presence が false の場合は encounter roll の対象とする。

### combat state transition

combat phaseの状態遷移は次を基本とする。

```text
COMBAT_MOVEMENT
  MOVE <route> / WAIT
    -> movement phase resolved
    -> visible target attackable with an available weapon exists: COMBAT_PLAYER_ACTION
    -> no visible target attackable with an available weapon: COMBAT_REACTION

COMBAT_PLAYER_ACTION
  ATTACK <target_id>
    -> enemy destroyed: enemy removed
    -> remaining enemy exists: COMBAT_REACTION or enemy action sequence
    -> no enemy remains: EXPLORATION

  SKIP
    -> enemy action sequence
    -> no additional encounter roll while combat / enemy_presence is active

COMBAT_REACTION
  visible enemies exist:
    COUNTER / DEFEND for next visible enemy
      -> more visible inputs required: COMBAT_REACTION (pending only)
      -> last input: resolve ENEMY_ACTION once
  no visible enemies:
    DEFEND -> resolve ENEMY_ACTION once (empty mapping)
    COUNTER -> reject (no state change)
  ENEMY_ACTION resolution:
    -> hidden enemies: DEFEND; visible enemies: selected reaction / engine fallback
    -> rejected: restore pre-input pending and game state
    -> accepted: clear pending; COMBAT_MOVEMENT / EXPLORATION / GAME_OVER

GAME_OVER
  Q / QUIT
```

combat計算本体、enemy行動順、damage計算、resource消費、enemy撃破、SALVAGE rewardは [srs_combat.md](srs_combat.md) に従う。
この文書では integrated CLI の phase / command availability / state transition のみを正本化する。

## 初期状態

新規game開始時の generated SRS は、internal coordinate `(0,0)` から開始する。

```text
internal = Position(0, 0)
display  = (1, 1)
```

EXIT後に隣接sectorへ入る場合は、entry directionに対応する外周entry positionへ置く。

```text
entry from N -> internal (4,8)
entry from E -> internal (8,4)
entry from S -> internal (4,0)
entry from W -> internal (0,4)
```

actual LRS cellsとrift_edgesからdescriptorを構築し、board外・RIFT・openを独立した方向集合に分類する。`known_routes` は生成や通行判定に使用しない。sector IDは `lrs-{x}-{y}`、seedはeffective seedである。生成後に正本の観測APIを適用する。新規fuelは16/16で、EXIT時はfuel、max_fuel、player combat stateを保持する。新sectorのturnは0、combat stateはNoneとなる。生成失敗時はエラーを伝播し、遷移元の状態を保持する。再訪時の永続復元と共有燃料・EXIT費用の完成版は後続で扱う。

## EXIT command

`EXIT <dir>` は、SRS local map上の現在cellから、指定方向の隣接LRS sectorへ移動するcommandである。

`EXIT <dir>` は、SRS内移動commandではない。
SRS外周の `warp_flags` と LRS側の移動可能性を両方確認する。

## EXIT成功条件

#1241で想定された成功条件を、#1268時点の実装状況とともに整理する。

| 条件 | 現行状態 | 実装箇所 / 備考 |
|---|---|---|
| commandが `EXIT <dir>` 形式である | implemented | parserが `EXIT` + 1方向tokenのみを `COMMAND_EXIT` にする。 |
| `<dir>` が `N/E/S/W` のいずれか | implemented | `_execute_exit_command()` で不正方向をrejectする。 |
| 現在SRS cellがmap内にある | implemented in SRS engine | `WARP_EXIT` 側が out-of-bounds をrejectする。 |
| 現在cellにmatching `warp_flags` がある | implemented | `srs_engine.apply_srs_command(... WARP_EXIT ...)` が確認する。 |
| SRS descriptor上の許可されたexitである | implemented in SRS engine | `WARP_EXIT` 側が `descriptor.allowed_exit_edges` にない方向をrejectする。 |
| LRS destinationがboard内にある | implemented | `_exit_destination()` 後に `lrs_engine.is_inside_board()` を確認する。 |
| actual RIFT edgeではない | implemented | `actual_map.rift_edges` を正本とする。 |
| accepted時にLRS positionを更新する | implemented | `_apply_lrs_exit_move()` がplayer_position, visited_cells, known_routes, turn_count, path, reveal, game_statusを更新する。 |
| accepted時に新しいSRS sectorへ入る | implemented | `create_sector()` と初期観測で生成する。 |
| combat中またはenemy presence中はexit不可 | partial | SRS engineの `WARP_EXIT` は `combat_state.enemy_presence` をrejectする。integrated minimal SRSは通常combat_stateなし。 |
| fuel / durability / resource制約 | deferred | integrated CLIのminimal prototypeではEXIT時のfuel消費・durability制約は扱わない。 |
| full generated SRS mapとの統合 | implemented | actual LRS sectorからdescriptorを構築する。 |
| LRS board外縁方向をSRS generation時点でwarp禁止にする | implemented | descriptorのboard edgeに分類する。 |

## EXIT rejected outcomes

現行integrated CLIでユーザーに返る主なrejectは次である。

```text
EXIT rejected: invalid direction
EXIT rejected: no <dir> warp point at SRS=(x,y)
EXIT rejected: <dir> would leave LRS map
EXIT rejected: <dir> edge is blocked by RIFT
```

SRS engine側にはより詳細な `WARP_EXIT_REJECTED` outcome が存在する。
ただし、現行 integrated CLI のsummaryでは、多くのSRS側rejectを `no <dir> warp point` に丸めている。
必要なら後続で、SRS event payloadに応じて次のような詳細summaryへ分ける。

```text
REJECTED_OUT_OF_BOUNDS
REJECTED_BLOCKED_EDGE
REJECTED_NO_WARP_FLAG
REJECTED_ENEMY_PRESENCE
```

## accepted時の処理順

現行 `_execute_exit_command()` の処理順は次の通りである。

```text
1. direction tokenを検証する
2. SRS `WARP_EXIT` commandを実行する
3. SRS側でrejectされた場合、integrated commandもrejectする
4. LRS destinationを計算する
5. destinationがboard外ならrejectする
6. actual RIFT edgeならrejectする
7. destination descriptorをactual mapから構築し、opposite directionをentry directionとする
8. create_sectorと初期観測を実行し、fuel / max_fuel / player_stateを引き継ぐ
9. コピーしたLRS stateの移動更新が成功した後、LRS / SRSを確定する
10. RESULT summaryを返す
```

## deferred constraints

#1268 / #1279 / #1281時点で、次は意図的に deferred とする。

```text
- integrated CLI parserからstandalone `N/E/S/W` commandを廃止する実装
- HELP summaryからstandalone `N/E/S/W` を外し、`MOVE <route>` を案内する実装
- integrated CLIに `WAIT` / `ATTACK` / `SKIP` / `COUNTER` / `DEFEND` parserを追加する実装
- integrated CLIに `cli_phase` / `pending_enemy_attack` を追加する実装
- combat中のSRS mapで `e1` / `e2` を表示する実装
- combat display mapで固定幅cell token描画を行う実装
- TARGETS panel / combat summaryで表示target idと可視敵の情報を表示し、内部enemy_idへの対応を入力解決と共有する実装
- target idをengine enemy_idへ解決してSRS combat commandへ渡す実装
- EXIT時のLRS fuel消費
- EXIT時のdurability / ship status制約
- full combat phaseとintegrated CLI command loopの実装統合
- SRS engine側reject outcomeをintegrated CLI summaryへ詳細反映すること
```

これらは、minimal command-response loop と SRS/LRS接続が安定したあとに、個別issueで扱う。

## 関連spec

| Spec | 関係 |
|---|---|
| `srs_movement.md` | `MOVE_ROUTE`, movement points, terrain movement cost, interaction lifecycleのSRS側正本。 |
| `srs_warp.md` | `warp_flags` と RIFT_BARRIER / blocked edgeのSRS側正本。 |
| `srs_map_generation.md` | minimal SRS generation と full terrain-count profile deferred範囲。 |


## 完成版のセーブ・ロード

#33 の承認済み契約は [run_save.md](run_save.md) を参照する。探索・戦闘のcommand-response境界での手動保存、起動時ロードは完成版の仕様であり、現行prototypeの実装済み機能とは区別する。
