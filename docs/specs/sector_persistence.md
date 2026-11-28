# Galactic Exodus セクター再訪・永続状態仕様

決定: #28（2026-11-28 ユーザー承認 A）
対象: Python完成版の統合run。既存SRS単体snapshot/restoreは回帰契約とし、run save/loadとは区別する。

## 固定mapと観測
同一runの各sectorは固定actual map identityを持つ。地形・warp flags・天体・初期object配置は再訪で変化しない。新規訪問でのみ生成し、再訪で再抽選しない。同一mapの決定的再構成は可。固定map identityと可変ingressの分離は #26 の技術契約に従う。
discovered_cellsと公開済み情報を維持し、固定ingressへplayerを置いて通常の入場観測を行う。visited_cellsとvisit内srs_turnは初期化する（入場観測による更新を除く）。未発見actual情報は通常表示に開示しない。

## Object
初期CACHE/SALVAGEの取得状態を維持し、消費済みobjectを復活させない。STATIONのactivated履歴を保持し、既存の再利用契約を維持する。
戦闘で生成された未取得SALVAGEは位置、ID、metadata、消費状態を保持する。取得済みdropを復活させない。初期object配置と動的追加を区別し、同じcellへの重複を許さない。
drop IDはrun内で衝突しないこと。既存enemy由来ID・visit内turnリセットによる衝突や同一drop rollの再発を #23/#3 と照合し、visit/encounter identity等の方式を実装前に設計する。既存fixtureの明示値・drop RNGを暗黙に変更しない。

## 船とrunの状態
燃料・耐久・energy・ammo・SALVAGE inventory・強化は現在の船状態を引き継ぐ。追跡圧、乱数継続状態もrun全体で維持する。過去の訪問時の値に戻さない。共有燃料は #14、追跡圧と通常遭遇は #20 に従う。
戦闘中EXIT禁止を維持するため、通常の再訪は非戦闘状態から始める。新規遭遇は既存条件で可能。戦闘中のrun保存復元は別仕様。

## 遷移と互換性
成功EXIT時のみsource snapshotとdestination生成/復元、船の費用・追跡圧更新を整合して確定する。拒否・生成/復元失敗でsource、sector保存状態、RNGを意図せず変更しない。
SRS単体のrestoreがsrs_turn/fuel/max_fuelを0に初期化する既存回帰と、統合runの船状態引継ぎを区別する。
generation metadata/schemaは #9/#26 と整合させる。具体的な動的object保存schema、identity、イベントpayloadは実装設計で確定する。run save/loadの形式は別issue。fixture明示指定優先と既存単体fixtureの意味を維持する。

## 回帰
往復・別方向進入、map identity、消費済みcache、未取得/取得済みdrop、STATION再利用、発見状態、visit turn初期化、船状態、追跡圧/RNG、失敗時原子性、再遭遇時ID衝突を検証する。
