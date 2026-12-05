# 収集スクリプト

固定 SHA `7dc2c844e02097c4846b38f7ee977354b84883b1` の clean checkout または `git archive` のリポジトリルートで、各 Python ブロックを順に一時ファイルへ保存し、`mkdir -p docs/evaluations/migration_baseline` の後に `python /tmp/<保存名>.py` で実行する。採取先はその checkout 内の `docs/evaluations/migration_baseline/`。元の PR 成果と上書きしないよう別ディレクトリで採取する。採取コードの元 ID は下記の `names` と戦闘テストの ID および `selected-tests.stderr.txt` に記載する。

追加観測と runtime 契約は以下の例のように同じ固定 base で別プロセスから採取し、JSON の構造と値を比較する。下記では `reproduce.md` の該当 Python ブロックをそれぞれ `/tmp/ge74-extra.py`、`/tmp/ge74-runtime.py` に保存済みとする。実際には両 seed で byte 一致も確認した。test 実行時間、pip 環境・警告、OS、絶対パス等の環境依存ログはこの観測比較から除外する。

```sh
PYTHONHASHSEED=1 python /tmp/ge74-extra.py
cp docs/evaluations/migration_baseline/integrated-observations.json /tmp/ge74-observations-1.json
PYTHONHASHSEED=777 python /tmp/ge74-extra.py
cmp /tmp/ge74-observations-1.json docs/evaluations/migration_baseline/integrated-observations.json
PYTHONHASHSEED=1 python /tmp/ge74-runtime.py
cp docs/evaluations/migration_baseline/runtime-contracts.json /tmp/ge74-runtime-1.json
PYTHONHASHSEED=777 python /tmp/ge74-runtime.py
cmp /tmp/ge74-runtime-1.json docs/evaluations/migration_baseline/runtime-contracts.json
```

`SHA256SUMS` は成果文書を含む同ディレクトリ直下の全通常ファイルを対象とし、manifest 自身のみ除外する。これは保存済み成果の完全性確認であり、再採取した観測データとの比較とは別である。成果ディレクトリで次を実行する。

```sh
find . -maxdepth 1 -type f ! -name SHA256SUMS -printf '%f\n' | LC_ALL=C sort | xargs sha256sum > SHA256SUMS
sha256sum -c SHA256SUMS
```

## 基本収集

```python
import hashlib, json, pathlib, subprocess, sys

root = pathlib.Path.cwd()
out = root / 'docs/evaluations/migration_baseline'
out.mkdir(parents=True, exist_ok=True)
def run(name, args, input=None):
    p = subprocess.run(args, input=input, text=True, capture_output=True)
    if name in {'cli-seed42', 'cli-eof'}:
        (out / (name + '.stdout.json')).write_text(json.dumps(p.stdout, ensure_ascii=False, indent=2) + '\n')
        (out / (name + '.stdout.txt')).write_text(p.stdout.rstrip() + '\n')
    else:
        (out / (name + '.stdout.txt')).write_text(p.stdout)
    (out / (name + '.stderr.txt')).write_text(p.stderr)
    return p.returncode
results = {}
results['unittest'] = run('unittest', [sys.executable, '-m', 'unittest', 'discover', 'tests', '-v'])
results['lrs'] = run('lrs', [sys.executable, 'replay_phase1_reference.py', '--fixtures', 'fixtures/phase1_reference.json'])
exclude = {'normal_minimal_9x9','base_minimal_9x9','resource_minimal_9x9','rift_n_blocked_9x9','phase2_reference'}
for path in sorted((root / 'srs/fixtures').glob('*.json')):
    if path.stem not in exclude:
        results[str(path.relative_to(root))] = run('srs-' + path.stem, [sys.executable, '-m', 'srs.run_fixture', str(path.relative_to(root))])
results['generation'] = run('generation', [sys.executable, '-m', 'unittest', 'srs.test_generate', '-v'])
results['cli'] = run('cli-seed42', [sys.executable, 'integrated_play.py', '--seed', '42'], 'HELP\nLOOK\nSTATUS\nINVALID\nMOVE N\nQ\n')
results['cli-eof'] = run('cli-eof', [sys.executable, 'integrated_play.py', '--seed', '42'], '')
results['cli-invalid'] = run('cli-invalid', [sys.executable, 'integrated_play.py', '--seed', 'invalid'])
paths = sorted((root / 'srs/fixtures').glob('*.json')) + sorted((root / 'srs').glob('phase2_*.json')) + [root / 'fixtures/phase1_reference.json']
hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
(out / 'results.json').write_text(json.dumps({'exit_codes':results, 'sha256':hashes}, indent=2, ensure_ascii=False) + '\n')
print(json.dumps(results, indent=2))
```

## fixture の実測ログ

```python
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path.cwd()))
from replay_phase1_reference import load_fixture_file, replay_fixture
from srs.run_fixture import run_fixture, fixture_result_to_jsonable
out = pathlib.Path('docs/evaluations/migration_baseline')
fixtures = load_fixture_file('fixtures/phase1_reference.json')['fixtures']
(out / 'lrs-logs.json').write_text(json.dumps({f['name']: replay_fixture(f).to_dict() for f in fixtures}, ensure_ascii=False, indent=2) + '\n')
exclude = {'normal_minimal_9x9','base_minimal_9x9','resource_minimal_9x9','rift_n_blocked_9x9','phase2_reference'}
results = {p.stem: fixture_result_to_jsonable(run_fixture(p)) for p in sorted(pathlib.Path('srs/fixtures').glob('*.json')) if p.stem not in exclude}
(out / 'srs-results.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
```

## 追加観測

```python
import sys, pathlib, json, subprocess, copy, dataclasses, enum, unittest, io
from collections.abc import Mapping
from unittest.mock import patch
sys.path.insert(0, str(pathlib.Path.cwd()))
import integrated_play as ip
import test_integrated_play as ti
from srs import engine as se
from srs.run_fixture import run_fixture_data, load_fixture, fixture_result_to_jsonable
from srs.contracts import load_default_contracts
from srs.test_integrated_combat import IntegratedCombatTests
out = pathlib.Path('docs/evaluations/migration_baseline')
def canonical(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
def key(v):
    if isinstance(v, enum.Enum):
        return ['enum', type(v).__module__ + '.' + type(v).__qualname__, cv(v.value)]
    if dataclasses.is_dataclass(v) and not isinstance(v, type):
        return ['dataclass', type(v).__module__ + '.' + type(v).__qualname__,
                [[f.name, cv(getattr(v, f.name))] for f in dataclasses.fields(v)]]
    if isinstance(v, tuple): return ['tuple', [key(x) for x in v]]
    if isinstance(v, frozenset): return ['frozenset', sorted((key(x) for x in v), key=canonical)]
    if v is None: return ['none']
    if type(v) in (str, int, float, bool): return [type(v).__name__, v]
    raise TypeError(f'unsupported mapping key type: {type(v).__module__}.{type(v).__qualname__}')
def cv(v):
    if isinstance(v, enum.Enum): return v.value
    if dataclasses.is_dataclass(v): return {f.name: cv(getattr(v, f.name)) for f in dataclasses.fields(v)}
    if isinstance(v, Mapping):
        entries = [[key(k), cv(x)] for k, x in v.items()]
        entries.sort(key=lambda item: canonical(item[0]))
        return {'__mapping_entries__': entries}
    if isinstance(v, (set, frozenset)): return sorted((cv(x) for x in v), key=canonical)
    if isinstance(v, (list, tuple)): return [cv(x) for x in v]
    if isinstance(v, (str, int, float, bool)) or v is None: return v
    raise TypeError(f'unsupported value type: {type(v).__module__}.{type(v).__qualname__}')
def save(name, value): (out/name).write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True)+'\n')
def proc(name, argv, stdin=None):
    p=subprocess.run(argv, input=stdin, text=True, capture_output=True)
    (out/(name+'.stdout.txt')).write_text(p.stdout)
    (out/(name+'.stderr.txt')).write_text(p.stderr)
    return p.returncode
codes={}
codes['standard_suite']=proc('unittest-standard',[sys.executable,'-m','unittest','discover','tests'])
codes['no_argument']=proc('cli-no-args',[sys.executable,'integrated_play.py'])
codes['phase2_reference']=proc('phase2-validator',[sys.executable,'archive/evaluation/srs/validate_phase2_results.py','srs/fixtures/phase2_reference.json'])
codes['pip_freeze']=proc('environment-pip-freeze',[sys.executable,'-m','pip','freeze'])
data=load_fixture(pathlib.Path('srs/fixtures/nebula_observation_3x3_9x9.json'))
data['expect']['discovered_count']=999
result=run_fixture_data(data,contracts=load_default_contracts(pathlib.Path.cwd()))
save('unknown-expect.json',{'fixture':'srs/fixtures/nebula_observation_3x3_9x9.json','changed_expect_discovered_count':999,'accepted':True,'result':fixture_result_to_jsonable(result)})
records=[]
original=ip.execute_integrated_command
original_apply=se.apply_srs_command
current={'test':''}
def engine_apply(*args,**kwargs):
    r=original_apply(*args,**kwargs)
    records.append({'test':current['test'],'kind':'srs_engine_events','events':cv(r.events)})
    return r
def wrapped(state,command):
    before=cv(state)
    try:
        result=original(state,command)
    except Exception as exc:
        records.append({'test':current['test'],'command':cv(command),'before':before,'after':cv(state),'exception':str(exc),'exception_type':type(exc).__name__})
        raise
    records.append({'test':current['test'],'command':cv(command),'before':before,'after':cv(state),'result':cv(result)})
    return result
names=['test_exit_rejected_without_matching_warp_flag','test_exit_accepted_moves_lrs_east_and_enters_new_srs_from_west','test_interact_rejected_without_object_or_position_change','test_resource_cache_interact_accepted_without_changing_lrs','test_station_interact_accepted_without_changing_lrs','test_exit_preserves_ship_state_and_generation_failure_is_atomic']
stream=io.StringIO()
with patch.object(ip,'execute_integrated_command',wrapped), patch.object(se,'apply_srs_command',engine_apply):
    for name in names:
        current['test']='test_integrated_play.IntegratedPlayCliTests.'+name
        result=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.TestSuite([ti.IntegratedPlayCliTests(name)]))
        if not result.wasSuccessful(): raise RuntimeError(stream.getvalue())
original_combat=IntegratedCombatTests.apply
def combat(self,state,command,**kwargs):
    r=original_combat(self,state,command,**kwargs)
    records.append({'test':current['test'],'command':cv(command),'before':cv(state),'after':cv(r.state),'events':cv(r.events)})
    return r
with patch.object(IntegratedCombatTests,'apply',combat):
    for name in ['test_wait_selects_first_usable_visible_enemy_and_does_not_fire','test_move_stops_before_enemy_at_first_or_later_step','test_phase_advance_failure_rolls_back_movement_and_observation']:
        current['test']='srs.test_integrated_combat.IntegratedCombatTests.'+name
        result=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.TestSuite([IntegratedCombatTests(name)]))
        if not result.wasSuccessful(): raise RuntimeError(stream.getvalue())
(out/'selected-tests.stderr.txt').write_text(stream.getvalue())
save('integrated-observations.json',records)
save('additional-exit-codes.json',codes)
print(codes, 'records',len(records))
```

## seed と runtime 契約

```python
import sys, pathlib, json, dataclasses, enum, hashlib
from collections.abc import Mapping
sys.path.insert(0, str(pathlib.Path.cwd()))
import engine
from srs.contracts import load_default_contracts
root=pathlib.Path.cwd(); out=root/'docs/evaluations/migration_baseline'
def canonical(v):
    return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
def key(v):
    if isinstance(v, enum.Enum):
        return ['enum', type(v).__module__ + '.' + type(v).__qualname__, cv(v.value)]
    if dataclasses.is_dataclass(v) and not isinstance(v, type):
        return ['dataclass', type(v).__module__ + '.' + type(v).__qualname__,
                [[f.name, cv(getattr(v, f.name))] for f in dataclasses.fields(v)]]
    if isinstance(v, tuple): return ['tuple', [key(x) for x in v]]
    if isinstance(v, frozenset): return ['frozenset', sorted((key(x) for x in v), key=canonical)]
    if v is None: return ['none']
    if type(v) in (str, int, float, bool): return [type(v).__name__, v]
    raise TypeError(f'unsupported mapping key type: {type(v).__module__}.{type(v).__qualname__}')
def cv(v):
    if isinstance(v, enum.Enum): return v.value
    if dataclasses.is_dataclass(v): return {f.name: cv(getattr(v, f.name)) for f in dataclasses.fields(v)}
    if isinstance(v, Mapping):
        entries = [[key(k), cv(x)] for k, x in v.items()]
        entries.sort(key=lambda item: canonical(item[0]))
        return {'__mapping_entries__': entries}
    if isinstance(v, (set, frozenset)): return sorted((cv(x) for x in v), key=canonical)
    if isinstance(v, (list, tuple)): return [cv(x) for x in v]
    if isinstance(v, (str, int, float, bool)) or v is None: return v
    raise TypeError(f'unsupported value type: {type(v).__module__}.{type(v).__qualname__}')
(out/'seed42-lrs.json').write_text(json.dumps(engine.run_commands(42, []).to_dict(),indent=2,ensure_ascii=False)+'\n')
(out/'runtime-contracts.json').write_text(json.dumps(cv(load_default_contracts(root)),indent=2,ensure_ascii=False,sort_keys=True)+'\n')
```
