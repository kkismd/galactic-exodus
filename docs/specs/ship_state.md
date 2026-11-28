# Galactic Exodus 統合船体リソース仕様：燃料・補給

決定: #14（2026-11-28 ユーザー承認）
実装: #5（初期値・生成接続）、#15（共有燃料・消費・補給）
対象: Python完成版の統合ゲーム。現行コードがすべて実装済みであることを意味しない。

## 燃料の正本

燃料は船の単一リソースであり、LRS、SRS、HUD は同じ値を参照する。

- 初期燃料 = 16、最大燃料 = 16
- 0 <= fuel <= max_fuel
- セクター移動、再訪では残燃料と上限を引き継ぐ。新規ゲーム以外で初期値に戻さない。
- 具体的な所有fieldとstate adapterは #15 で設計する。独立して変化する二つの燃料を許さない。

## 消費

- SRS内移動は TURN_ONLY（[srs_movement.md](srs_movement.md)）。燃料を直接消費しない。戦闘の既存燃料契約も維持する。
- 成功した `EXIT <dir>` は [lrs_gameplay.md](lrs_gameplay.md) の目的地地形費用を一度だけ支払う。
- 燃料不足、board外、RIFT、warp flag不一致、combat等による拒否時には、燃料・位置・LRS/SRS turn・永続状態を変更しない。観測やログの拒否結果は別に扱う。
- source/destinationの退出契約は [srs_warp.md](srs_warp.md) を優先する。actual RIFTは未発見でも通行不可であり、LRS単体の未知RIFT試行1燃料を統合EXITへ移植しない。
- destination生成/復元と検証の成功後に遷移と費用を確定する。失敗時に途中状態やsilent fallbackを残さない。

## 補給

B/R到着だけでは燃料を回復しない。補給はSRSの `INTERACT` による。

| 対象 | 回復量 | 再利用 |
|---|---|---|
| STATION | 最大燃料まで | 可 |
| RESOURCE_CACHE | 通常生成の `metadata["fuel_restore"] = 5`、最大燃料でclamp | 不可（実際に回復した場合に消費） |

RESOURCE_CACHEの燃料が満タンの場合は未消費・turn消費なし。fixtureの明示metadataは通常生成値より優先する。既存の1個配置を変更せず、複数cacheの配分・配置数は将来の生成profileで扱う。STATIONの耐久・energy・魚雷補給と強化契約は [srs_objects.md](srs_objects.md) に従う。操作範囲・成功時のturn計上は [srs_movement.md](srs_movement.md) に従う。

## 互換性・実装境界

LRS単体の自動補給、未知RIFT試行費用、reference fixture、GameLog schemaは変更しない。統合用のイベントには実際の費用・補給前後の値を反映し、HUDは同じ状態から導出する。既存fixtureの明示値は維持し、通常生成の期待値が変わる場合のみ理由を示して更新する。保存形式には単一燃料を反映するが、save/loadのschema設計は別issue。最終バランス調整も別issue。

勝敗判定は #16 の統合ゲーム契約に従い、LRS単体の燃料敗北判定をそのまま流用しない。
