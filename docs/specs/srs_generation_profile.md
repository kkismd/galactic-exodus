# Galactic Exodus 完成版 SRS generation profile

決定: #24（2026-11-28 ユーザー承認 A）。旧TBX [#1088](https://github.com/kkismd/tbx/issues/1088) の9x9初期profileを採用する。
この文書は完成版の初期採用方針であり、[srs_map_generation.md](srs_map_generation.md) のminimal prototypeの実装状態とは区別する。退出方向と固定進入位置は現行の [srs_warp.md](srs_warp.md) / #9 を優先する。11x11は対象外。

## 地形個数と上限

| SectorType | 地形と個数（両端含む） | 特殊terrain合計上限（barrier除外） |
|---|---|---:|
| NORMAL | DEBRIS 0..5 | 5 |
| BASE | DEBRIS 0..4 | 4 |
| RESOURCE | DEBRIS 6..12, ASTEROID_FIELD 0..5, ASTEROID 0..2 | 16 |
| NEBULA | NEBULA 12..22, DEBRIS 0..4 | 24 |
| ASTEROID | ASTEROID_FIELD 10..18, ASTEROID 3..7, DEBRIS 0..4 | 25 |
| GRAVITY | 縦横重力場合計10..20 | 20 |
| RIFT | RIFT_DISTORTION はBarrier内側隣接候補30..60%（最低1）、DEBRIS 0..4, ASTEROID_FIELD 0..4, ASTEROID 0..2, 縦横重力場合計0..5 | 14 |

FLOORは残余。上記以外の特殊terrainを通常配置しない。RIFT_BARRIERはprofile固有の通常terrainではなく、全profileでactual `rift_blocked_edges` に従い条件付きで外周に配置し、地形個数とは別に扱う。RIFT_DISTORTIONはRIFT profileに限定する。内部通行不能セル（ASTEROID、STAR、PLANET、STATION、barrier除く）は最大10。RESOURCEでは ASTEROID_FIELD+ASTEROID <= DEBRIS count、ASTEROID sectorでは ASTEROID count <= ASTEROID_FIELD count/2。LRS symbolからprofileへの選択規則は [srs_map_generation.md](srs_map_generation.md) を参照する。

必須terrainを抽選後、任意terrainを抽選する。上限超過時は固定優先順で任意terrainを減らす。必須条件を満たせない候補は決定的に再試行する。具体的な削減順と整数丸め、候補集合と特殊地形上限が競合する場合の判定は実装前の技術契約で明示する。

## クラスタ・天体

- NEBULA、ASTEROID_FIELD、DEBRIS、重力場、RIFT_DISTORTIONは連結クラスタを基本とし、孤立セル20%以下。
- NEBULAは1..2クラスタ、各最低4セル。
- ASTEROID_FIELDを先に配置し、ASTEROIDの50%以上を内部または8近傍へ配置する（同一セルはterrain一種）。
- 重力場は縦横別にクラスタ化する。個数0の向きはクラスタなし。
- RIFT_DISTORTIONはBarrier内側隣接候補からseed付き抽選。
- STARは1個、PLANETは2..4個。天体同士はChebyshev距離2以上、外周禁止、warp flag cellから距離1以内を禁止。
- STATIONと天体は距離2以上、STATIONの8近傍をFLOOR予約する。

## 価値object（当面維持する配置数）

| SectorType | STATION | RESOURCE_CACHE | SALVAGE（初期配置） |
|---|---:|---:|---:|
| NORMAL | 0 | 0 | 1 |
| BASE | 1 | 0 | 0 |
| RESOURCE | 0 | 1 | 0 |
| NEBULA | 0 | 0 | 0 |
| ASTEROID | 0 | 0 | 0 |
| GRAVITY | 0 | 0 | 0 |
| RIFT | 0 | 0 | 1 |

通常CACHEは+5（#14）。明示fixture値優先。旧#1088の複数CACHEや追加SALVAGE配置は今回採用せず、燃料・成長バランス評価後に別判断する。現行のFLOOR・warp flagなし・spawnとの非重複・object重複禁止を維持する。旧価値objectの追加距離制約を同時適用するかは配置成立性を検証して技術契約で明記する。戦闘によるdropは別契約。

## 生成と到達性

- 現行3方向集合と固定ingressを優先し、全allowed辺の固定進入cellと必要な2x2 FLOOR領域を確保する。開始sectorの(0,0)を保護する。board外辺は通行可能、RIFTはbarrierであり、共有角の扱いは既存#9契約との競合を解消して明記する。
- actual mapは進入方向で変化しない。同じsectorの全許容spawnを事前に確保し、可変spawnをseedと固定mapの識別から分離する。persistent metadataのspawn比較は既存#9との調整が必要。
- 現行の移動規則で全通行可能cellと全有効warpを同じ連結成分に含める。必須objectへ到達できること（STATIONは通行不能のため操作可能な隣接位置へ到達）。
- FLOOR初期化、barrier、予約、必須/任意terrain、天体と価値objectの配置、warp flag導出、検証の段階を設ける。実際のwarp候補をobject配置の前に把握し、配置後にも検証する。最終的な段階順と予約の競合は技術契約で固定。
- 安定したhashと段階別派生seedを使用し、元seed+retry_indexから最大64回の試行で全体を再生成する。不安定なhash()、silent fallback、部分的な場当たり修正は不可。
- generation schemaを更新し、旧schema reject・fixture migration・明示fixture優先を維持する。generation reportは通常GameLogと分離しseed、派生seed、retry、要求/配置個数、検証結果を記録する。

## 未完了の技術契約

現行metadataとRIFT/board共有角は [srs_map_generation.md](srs_map_generation.md) の契約に従う。固定進入セルの予約、seed/descriptorの安定部分、count/clusterの具体的な抽選・丸め・削減順、fixture移行の具体的なschema version、および全profileとactual遮断辺の組合せの成立性は #26 / #27 の実装前に確定する。
