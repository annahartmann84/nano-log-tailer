# nano-log-tailer

> Lightweight Python CLI utility (64c57b) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/annahartmann84/nano-log-tailer.git
cd nano-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "beacon| cache| ledger"
log-tailer --verbose
```

## Highlights

- Build `0.2.1` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 annahartmann84.
