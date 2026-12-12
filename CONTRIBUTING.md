# Contributing

- Branch from `main` (`feat/`, `fix/`, `docs/`, `chore/`), one change per PR.
- Update `CHANGELOG.md`; for infrastructure changes also `STATUS` in `docs/diagrams.py`.
- `make fmt validate plan` must pass. Pre-commit hooks are required.
- `main` is protected: PR with a green `check`, squash merge, linear history.
