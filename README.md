# Galactic Exodus

Galactic Exodus is a Python text/ASCII space roguelite under active development. The goal is to complete the Python game, including LRS gameplay, SRS gameplay, and the integrated command-response CLI. A TBX port is outside the current project scope. The current gameplay specification lives under [`docs/specs/`](docs/specs/).

## Development guidance

- [AGENTS.md](AGENTS.md): shared rules for design, implementation, testing, and review.
- [docs/project-instructions.md](docs/project-instructions.md): instructions for the ChatGPT project.

## Status

- LRS gameplay engine: available
- SRS gameplay engine / fixtures: available
- `integrated_play.py`: integrated game CLI
- Phase 1 LRS-only `play.py` and completed evaluation scripts: archived under `archive/evaluation/`
- Development is ongoing; completion criteria and remaining work are tracked in GitHub issues.

## Quick start

Run these commands from the repository root:

```bash
python integrated_play.py --seed 42
python -m unittest discover tests
```

## Available entrypoints

### Integrated LRS / SRS CLI

- Script: [`integrated_play.py`](integrated_play.py)
- Summary: command-response game CLI that combines LRS, SRS, and HUD flows
- Specification: [`docs/specs/integrated_cli.md`](docs/specs/integrated_cli.md)

Example:

```bash
python integrated_play.py --seed 42
```

### Non-interactive LRS engine

- Module: `engine`
- Main APIs: `create_game`, `apply_command`, `run_commands`
- Specification: [`docs/specs/lrs_gameplay.md`](docs/specs/lrs_gameplay.md)

### Phase 1 reference fixture replay

- Script: [`replay_phase1_reference.py`](replay_phase1_reference.py)
- Fixtures: [`fixtures/phase1_reference.json`](fixtures/phase1_reference.json)
- Implementation history: [`docs/archive/phase1_reference_fixture_plan.md`](docs/archive/phase1_reference_fixture_plan.md)

Example:

```bash
python replay_phase1_reference.py \
  --fixtures fixtures/phase1_reference.json
```

### SRS fixture runner

- Module entrypoint: `srs.run_fixture`
- Fixtures: [`srs/fixtures/`](srs/fixtures/)

Example:

```bash
python -m srs.run_fixture \
  srs/fixtures/resource_cache_single_9x9.json
```

### Map generation and historical evaluation

- [`simulate.py`](simulate.py): current deterministic LRS map generation helper used by the engine.
- [`docs/evaluations/README.md`](docs/evaluations/README.md): historical evaluation evidence. Archived scripts are not current gameplay implementations or specification authorities.

## Tests

Standard test command:

```bash
python -m unittest discover tests
```

## Documentation

### Specifications

- Index: [`docs/specs/README.md`](docs/specs/README.md)
- Integrated CLI: [`docs/specs/integrated_cli.md`](docs/specs/integrated_cli.md)
- SRS map generation: [`docs/specs/srs_map_generation.md`](docs/specs/srs_map_generation.md)
- SRS movement: [`docs/specs/srs_movement.md`](docs/specs/srs_movement.md)
- SRS objects: [`docs/specs/srs_objects.md`](docs/specs/srs_objects.md)
- SRS warp: [`docs/specs/srs_warp.md`](docs/specs/srs_warp.md)
- LRS gameplay: [`docs/specs/lrs_gameplay.md`](docs/specs/lrs_gameplay.md)
- SRS combat: [`docs/specs/srs_combat.md`](docs/specs/srs_combat.md)
- Display: [`docs/specs/display.md`](docs/specs/display.md)
- SRS encounter: [`docs/specs/srs_encounter.md`](docs/specs/srs_encounter.md)

### Evaluations

- [`docs/evaluations/README.md`](docs/evaluations/README.md)
- Evaluation documents are evidence and reproduction notes, not the current gameplay specification

### Design

- [`docs/design/galactic_exodus_display_samples.md`](docs/design/galactic_exodus_display_samples.md)
- Design references are not the gameplay specification

### Archive

- [`docs/archive/README.md`](docs/archive/README.md)
- Archive documents are implementation history, not the current source
- [`archive/README.md`](archive/README.md)
- Archived code is historical evaluation support, not current runtime or operator tooling

### Traceability

- [`docs/spec_traceability.md`](docs/spec_traceability.md)
- Use this to track issue, legacy document, and current spec mappings

## Repository layout

| Path | Purpose |
|---|---|
| `engine.py` / `integrated_play.py` | LRS engine and current integrated game entrypoint |
| `simulate.py` | Current deterministic Phase 1 map generation helper |
| `fixtures/` | Phase 1 reference fixtures |
| `srs/` | SRS implementation, fixtures, and tests |
| `archive/evaluation/` | Completed evaluation support scripts retained for reference |
| `docs/specs/` | Current gameplay specifications |
| `docs/evaluations/` | Evaluation reports and reproduction notes |
| `docs/design/` | Design references and display samples |
| `docs/archive/` | Archived implementation history |
| `docs/spec_traceability.md` | Traceability between issues, legacy docs, and current docs |
| `results/` / `srs/results/` | CSV, JSON, and other raw outputs |

## Authority

この README は実行方法と文書への導線を提供する entrypoint であり、gameplay 仕様の正本ではありません。現行仕様は `docs/specs/` を参照してください。評価根拠は `docs/evaluations/`、設計資料は `docs/design/`、履歴資料は `docs/archive/` に分離されています。
