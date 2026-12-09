# Paisa AI

An AI money co-pilot built in public, sprint by sprint, for the **Zero to FDE** series by DotKIOS ([@sachin.dots](https://instagram.com/sachin.dots)).

> Uses **synthetic data only**. No real bank statements, UPI IDs or personal data ever go in this repo.

## What it will do
- Categorise UPI / bank-statement spends
- Forecast next month's spending
- Flag unusual (possibly fraudulent) transactions
- Chat about your money, and answer questions from RBI rules (RAG)
- Ship online with a live link

## How it's built
One sprint per week on the [Paisa AI · Sprints](#) board: planning → a branch per ticket → pull request with review → tests in CI → deploy → review and retro.

## Status
Sprint 0: setting up.

```bash
uv sync
uv run pytest
```

## License
MIT
