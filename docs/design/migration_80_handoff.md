# #80 旧作業の保全と #97 への引き継ぎ

2026-12-13 時点の照合記録。これは参照用の作業メモであり、現役文書への変更、削除、仕様判断、#97 の着手許可ではない。

## 基点と保全

- 旧作業 `codex/80-migration-audit` の基点: `cf5169d0d173a0e66d146de2c1e16c13fbf5ada3`。
- 最新移行ブランチ `codex/72-src-migration`: `bd7a346fe921ae47b4071e4c27398eeda36c7dbb`（PR #91 merge）。この2点の差分は監査3資料のみ。
- ローカル退避ブランチ `codex/80-migration-audit-backup-20261213`、commit `0e84f9e52a7e9c1ddd98bf209edf07612c48ac3b`。元の追跡済み22件・未追跡2件の全24ファイルについて、保全前のファイルの SHA-256 と commit 内 blob の内容の SHA-256 の一致を確認。ステージ済み差分は元々なし。前回報告の件数から変化なし。
- この退避ブランチはローカル保全用で、実装用ではない。GitHub 上では [22文書の元差分](migration_80_handoff.patch) を参照できる。これは context 0 の差分であり、適用前の検討資料として個別に確認する。そのまま適用することを推奨しない。
- 復元・閲覧: `git show 0e84f9e52a7e9c1ddd98bf209edf07612c48ac3b:README.md` のように対象パスを指定する。全体は `git diff cf5169d0d173a0e66d146de2c1e16c13fbf5ada3 0e84f9e52a7e9c1ddd98bf209edf07612c48ac3b`。ローカルの退避 commit がない環境では上記の patch を使い、PR #91 の監査資料2件については最新版を使用する。旧2件の完全な復元にはローカル退避 commit が必要。

## 分類方法と件数

24ファイルの主分類は **引き継ぎ必要22、旧版2、反映済み0、不要0、要判断0**。これはファイルごとの主分類であり、22件に含まれる一部の文言は下表のとおり再判断が必要。反映済み0は、22ファイルの提案差分が最新ブランチ上で実施されていないことを意味し、方針や仕様が未採用という意味ではない。旧版2は、旧結果を削除すべきという判断ではない。

| ファイル・変更箇所 | 主分類・目的・最新への反映状況 | 担当と再利用時の注意 |
|---|---|---|
| `README.md`、進捗・履歴・ディレクトリ一覧 | 引き継ぎ必要。旧評価コードの案内と削除ゲートの説明を更新する案。未反映 | #97。現時点では旧評価コードは存在するため、履歴からのみ利用可能と読める文言は要判断。削除後の実状態に合わせる |
| `archive/README.md`、全文 | 引き継ぎ必要。旧実装への現役扱いの記述を改め、固定履歴へ誘導。未反映 | #97。旧説明の情報を失わないようレビュー |
| `archive/evaluation/README.md`、一覧・復元手順 | 引き継ぎ必要。旧評価19 Pythonの固定SHAリンクと再現手順。未反映 | #97。各パス存在、復元依存、削除条件を再確認。旧一覧の対応関係を無検証で失わない |
| `archive/evaluation/manual_sessions/README.md`、ファイル一覧 | 引き継ぎ必要。4ファイルを固定SHAへリンクし役割を残す案。未反映 | #97。再現手順と実際の資産状況に合わせる |
| `docs/archive/phase1_reference_fixture_plan.md`、冒頭 | 引き継ぎ必要。旧パスとTBX番号の履歴注記。未反映 | #97。各旧パスが指す版と現行入口を確認 |
| `docs/archive/phase1_spec.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。同上 |
| `docs/archive/phase2_srs_generation.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。同上 |
| `docs/design/architecture.md`、冒頭 | 引き継ぎ必要。旧パスの固定SHAと進捗issueを案内。未反映 | #97。設計資料の現役部分まで一律に履歴扱いしない |
| `docs/design/migration_inventory.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。実baseと処置状況を更新して判断 |
| `docs/design/migration_inventory_raw.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。同上 |
| `docs/design/migration_plan.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。同上 |
| `docs/design/migration_srs_evaluation_coverage.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。履歴と現行保証の区別を維持 |
| `docs/evaluations/README.md`、issue番号・末尾 | 引き継ぎ必要。旧TBX番号を完全修飾し、旧コマンドの履歴性を明示。未反映 | #97。削除前の現状を誤記しない |
| `docs/evaluations/phase1_fuel_comparison_low_initial_seed_1_1000.md`、冒頭 | 引き継ぎ必要。旧参照への履歴注記。未反映 | #97。固定版と旧パスの実在を確認 |
| `docs/evaluations/phase1_fuel_comparison_seed_1_1000.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。同上 |
| `docs/evaluations/phase1_prototype_playtest.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。同上 |
| `docs/evaluations/phase2_srs_playtest.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。同上 |
| `docs/python_inventory.md`、冒頭 | 引き継ぎ必要。同上。未反映 | #97。旧TBX番号と旧パスの対応を確認 |
| `docs/specs/README.md`、仕様索引のパス・旧issue | 引き継ぎ必要。現行正本へのパスと旧TBX番号を修正。未反映 | #97。番号の連記箇所に未修飾の番号が残るため再点検。ルール文の変更はしない |
| `docs/specs/lrs_gameplay.md`、実装・validator・fixture参照 | 引き継ぎ必要。旧実装・旧fixtureの参照先を更新。未反映 | #97。移植先の実在と意味的対応を確認し仕様本文は変えない。他の旧参照も残る |
| `docs/specs/srs_combat.md`、回帰テスト・fixture参照 | 引き継ぎ必要。移植先への参照更新。未反映 | #97。個々の移植先を確認し仕様本文は変えない |
| `docs/specs/srs_encounter.md`、回帰テスト・fixture参照 | 引き継ぎ必要。同上。未反映 | #97。同上 |
| `docs/design/migration_80_assertion_audit.md`、旧未追跡版 | 旧版。最新版に置換済み | #92 / PR #91。旧版を上書きしない。行単位比較では旧版のみにある7行は見出しのみで、固有の監査結果は確認されなかった |
| `docs/design/migration_80_inventory.tsv`、旧未追跡版 | 旧版。最新版に置換済み | #92 / PR #91、最終処置は #97。291行の順序と既存7列は全件一致し、最新版は静的・動的参照の2列を追加 |

## 注意と残作業

- [Issue #97](https://github.com/kkismd/galactic-exodus/issues/97) は README、仕様索引・実装参照、固定SHA、旧TBX番号、歴史資料の同期を対象としている。#93 の互換性判断と #94–#96 の merge を含む前提を満たしてから着手前レビューする。
- 固定SHAへの注記は旧資料の全パスがそのSHAで実在することを保証しない。歴史CSV/JSONの本文は保護し、必要な注記を入口側に置く。リンク先と実際の保持・削除状態、#69/#71との重複を #97 で検証する。
- 仕様索引の `kkismd/tbx#1083/#1089` のような複数番号の後半は未修飾である。単純な一括置換にはしない。仕様文書の変更は参照整理に限り、ゲームルールを再決定しない。
- この文書と差分の保存は #94 の対象ではない。#94 は最新移行ブランチから開始し、共有監査台帳は #94 の契約に従って更新する。
- 文書差分・24ファイルの保全確認を実施。ゲームテスト、削除前後試験、全リンクの生存確認は今回未実施。旧版との差分の機械比較は監査結果全体の独立再監査ではない。
