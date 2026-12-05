# #75 構造・退避の検証

基点・実 base: `208dfb099e382e695ea1b6797b8e5c12313b6a01`。正式 baseline 実行 SHA は `7dc2c844e02097c4846b38f7ee977354b84883b1`。

- [ファイル台帳](migration_75_inventory.md): 基点全 291 ファイルのうち 58 件を退避、233 件を原位置に保持。退避直後に全件の Git blob を基点と照合し一致。その後 `.gitignore` に install 生成物の除外を追加。baseline の資料・索引と manifest を保持。fixture と runtime JSON は #76 / #77 まで原本保持。
- [テスト ID 台帳](migration_75_test_ids.tsv): #74 で成功した 732 件を全件、重複なしで未移植に分類。新 ID は未対応。保証の個別移管・選別は #76–#80 と既存の移植台帳で管理する。
- Python 3.12.3 のクリーン venv で `python -m pip install -e .` とリポジトリ外からの `python -c 'import galactic_exodus'` は終了 0。
- `python -m unittest discover tests -v` は実際のゲームテスト 0 件、終了 5（NO TESTS RAN）。回帰成功ではない。unit/integration/regression 各ディレクトリに一時的な検査用テストを配置した discovery では各 1 件、重複なく 3 件を収集し、その後削除した。
- baseline 資料ディレクトリで `sha256sum -c SHA256SUMS` は終了 0。現役 `src/`, `tests/`, `tools/` および設定に obsolete 参照や sys.path 変更なし。
- CLI、LRS/SRS fixture replay とゲーム回帰は未移植・未実行。LRS の replay / validator は #76、SRS runner と必要な既知 map 描画は #77、残る CLI / tools は #79、統合 game は #78 で移植する。4 JSON の package data の実データ移管・wheel の読込は #77 で検証する。
