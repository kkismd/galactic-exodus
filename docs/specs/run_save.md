# Galactic Exodus 統合runのセーブ・ロード仕様

決定: #33（2026-11-28 ユーザー承認 A）
対象: Python完成版の統合run。sector再訪の [sector_persistence.md](sector_persistence.md)、LRS GameLog v3、reference fixture、generation schemaとは独立した契約。

## 操作・保存境界

- 手動保存のみ。探索中、戦闘中のcommand-response境界で保存できる。処理途中のsnapshotは不可。
- 起動は `python integrated_play.py --seed 42` または `python integrated_play.py --load save01.json`。新規開始と再開の指定は排他的。
- プレイ中の保存は `SAVE <path>` を基本とする。path解析、上書き確認の具体仕様は実装設計で固定する。
- 保存はturn、資源、RNG、発見状態、敵行動を進めない。失敗もゲーム状態を変更しない。
- QUITは中断で自動保存しない。未保存変更が失われることを明示する。
- 勝敗確定済みrunのプレイ再開は不可。結果保存は別途設計し、本契約では必須としない。

## 保存データ

ローカルJSONの独立したversion付きrun save schemaを採用する。既存GameLog、fixture、generation schema versionを流用しない。必要な状態を欠落なく記録する。

| 分類 | 保存対象 |
|---|---|
| LRS | actual map・航路、既知情報、訪問履歴、現在位置、turn、進行判定に必要な設定 |
| 船 | 燃料・上限、耐久、energy、ammo、SALVAGE inventory、強化と容量 |
| 現在SRS | 実map/識別情報、descriptor、現在player位置、発見/訪問済みcell、visit turn、objectと状態 |
| 訪問済みsector | 固定mapの復元に必要な情報、消費/activated、発見、動的dropのID・位置・metadata |
| 戦闘 | enemy roster、HP・位置、drop決定、phase、combat turn、target、保留中reaction等、次のcommand解決に必要な状態 |
| run | status、追跡圧、seed、乱数継続状態、識別子/イベント順序カウンタ、適用rules/generation schema情報 |

不変mapを等価に復元できる表現は可。全過去イベントの保存は必須でないが、後続状態・イベント・乱数の再現に必要な状態は保持する。内部の単一リソースを複数の正本として保存しない。具体field、座標表現、version、RNG表現は実装設計で明記する。

## 復元と再現性

保存時の位置、turn、戦闘phase、状態から開始する。sector再訪の初期化処理を流用して位置やturnをリセットしない。再入場観測、補給、遭遇抽選、敵行動を発生させない。同一保存時点から同一の後続commandで同一ゲーム状態・ゲームイベント・乱数結果を得ること（保存/ロード自体の管理メッセージを除く）。

## 検証・原子性・情報境界

書込みは同じ保存先への原子的置換を用い、失敗時に既存保存を破壊しない。ロードは全体を検証してからstateを採用する。破損JSON、未知version、不整合、非対応generation schema/rules、終了済みrunのプレイ再開を明示rejectし、推測変換しない。互換移行は明示設計する。pickle等の任意コード実行を伴う形式は使わない。

保存には未発見actual情報が含まれ得るが通常UIに開示しない。既存GameLog/fixtureは回帰用途で維持する。クラウド同期、複数スロット管理UI、オートセーブ、ランキング、暗号化は対象外。

## 検証方針

探索、戦闘各command境界、再訪・補給・追跡圧変更後のround-trip、同一後続commandとイベント/RNGの一致、破損/未知version/矛盾、書込失敗時の既存保存維持、終了済みrunの拒否、情報非公開を検証する。具体schema、path/上書き、RNG方式、戦闘reaction境界は実装開始前に設計する。
