# Attention Lab

**Computational research on behavioral prediction, hidden intentions, and recommendation systems.**

> Research question: To what extent can a system predict a person's next content choice from observable interaction history, and what information remains unavailable when intentions and personal circumstances are not measured?

## Current status

**v0.1 — synthetic baseline simulator.** This repository currently supports software/model experiments with simulated participants. It does not establish claims about real people, psychology, or commercial recommendation platforms.

## Quick start

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
attention-lab run --seed 7 --participants 200 --steps 80 --warmup 15 --out results
```

Without installing the package:

```bash
PYTHONPATH=src python -m attention_lab.cli run --seed 7
```

## What's included

- A synthetic participant with latent interests, intention, energy, and mood.
- A candidate-content environment.
- Four predictors: random, popularity, recency, and contextual.
- Evaluation with accuracy, macro-F1, multiclass log loss, and multiclass Brier score.
- Reproducible runs controlled by a random seed.
- Unit tests and a written model protocol.

The recommender receives observations only. It is not passed the participant's latent intention, energy, mood, or preference parameters.

## Scientific caution

Synthetic data can test whether code behaves as specified and whether conclusions follow from explicit assumptions. It cannot demonstrate that the assumptions describe actual people.

The current participant model is deliberately simplified. Its coefficients are illustrative, not estimates from psychological research. Results must be treated as properties of this simulator, not evidence about human behavior.

Before a study with real participants, the team must prepare a protocol, obtain the required university/ethics approval, use informed consent, minimise data collection, protect records, and define withdrawal and deletion procedures. Do not collect identifiable or sensitive data for this prototype.

## Project structure

```text
src/attention_lab/   simulator, predictors, metrics, experiment runner
tests/               automated tests
docs/                research protocol and development notes
.github/workflows/   continuous integration
```

## Roadmap

- [x] v0.1: modular simulator, baseline predictors, metrics, deterministic tests
- [ ] v0.2: participant-level bootstrap confidence intervals and paired comparisons
- [ ] v0.3: sensitivity analysis of simulator assumptions
- [ ] v0.4: explicit recommendation exposure and preference-drift experiments
- [ ] v0.5: calibration, ablations, and preregistered hypotheses
- [ ] v1.0: university pilot protocol, subject to institutional review

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). We welcome students interested in programming, statistics, psychology, engineering, and research methods.
