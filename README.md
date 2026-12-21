# tiny-hash-verifier

> Lightweight Python CLI utility (a755f1) for hash verifier with clean stdout formatting.

## Installation

```bash
git clone https://github.com/lukasf27/tiny-hash-verifier.git
cd tiny-hash-verifier
pip install .
```

## Usage

```bash
hash-verifier --input "cobalt| amber| quartz"
hash-verifier --verbose
```

## Highlights

- Build `0.5.0` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 lukasf27.
