# Contributing

Contributions are welcome. Please follow the repository's [Code of Conduct](CODE_OF_CONDUCT.md).

## Report bugs or request enhancements

- Search existing issues at <https://github.com/MitchelGerman/EvictData/issues>.
- Open a bug report with reproduction steps, expected behavior, actual behavior, and a minimal example.
- Open an enhancement issue with the user problem and a concrete usage example.

## Development setup

```bash
git clone https://github.com/MitchelGerman/EvictData.git
cd EvictData
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_app.py
```

Use test data only. Do not include real tenant names, addresses, court records, credentials, or payment details.

## Workflow

1. Create a branch from the repository's current default branch.
2. Keep changes focused and avoid unrelated cleanup.
3. Update documentation for user-facing behavior.
4. Add or update pytest coverage.
5. Run formatting, lint, and tests locally.
6. Open a pull request at <https://github.com/MitchelGerman/EvictData/compare>.

Use the repository's current default branch when creating branches; do not assume a branch name from an older copy of this guide.

## Coding standards

- Follow PEP 8 for Python code.
- Use descriptive names and docstrings for non-obvious functions.
- Keep routes, data access, and timeline calculations easy to test.
- Never commit `.env`, API keys, database files, or private eviction datasets.

## Validation

Run the following before opening a pull request:

```bash
python -m pytest
flake8 app.py local_app.py simplified_app.py eviction_timeline_calculator.py models routes tests
```

For UI changes, also start `python run_app.py` and manually verify the affected page and API response.

## Pull request expectations

- Explain the problem and the implementation.
- Include test coverage or explain why coverage is not applicable.
- Link a relevant issue when one exists.
- Preserve existing user-visible behavior unless the change explicitly documents a new behavior.
