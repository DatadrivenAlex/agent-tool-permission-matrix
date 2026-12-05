# Agent Tool Permission Matrix

Evaluate predeclared agent tool requests against exact tool and resource grants.

A small, offline Python demonstration for reproducible experimentation. Inputs and outputs are local JSON. No real data, model service, or deployment is included.

## Run

Requires Python 3.11 or later; no third-party packages.

```bash
python app.py example.json
python -m unittest -v
```

Edit `example.json` or pass a different JSON file. Output is written to standard output; malformed inputs fail with an error. `test_app.py` covers edge cases and examples.

## Scope and limitations

A policy evaluator, not an OS sandbox or network firewall. It cannot prevent tools bypassing the evaluator. Resource strings are opaque exact identifiers, not URL or path security checks. Default deny.
