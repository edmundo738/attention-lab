# Experimental protocol — v0.1

## Purpose

Validate the software implementation and compare simple predictors in a controlled synthetic environment.

## Research question

How accurately can candidate-content choices be predicted from prior observable interactions and current context, without direct access to the simulated participant's latent state?

## Design

A computational benchmark with repeated simulated participants. Each recommender receives the same observation format and is evaluated after a fixed warm-up period. A master random seed generates independent participant streams.

## Data-generating assumptions

1. Each simulated participant has latent topic-interest parameters, an intention (study or relax), energy, and mood.
2. A utility function plus random noise determines a choice from the currently available candidate topics.
3. Context and noise affect the observed watch fraction.
4. Energy decreases over the session.
5. The recommender receives only previous observations and current context. Latent variables are not passed to it.

The numerical coefficients are illustrative design choices. They are not validated psychological measurements or estimates.

## Predictors

- Random: uniform probability over the current candidate set.
- Popularity: smoothed frequency of previously selected topics.
- Recency: smoothed frequency in the last five observations.
- Contextual: a heuristic based on historical watch fractions by topic and current context.

The contextual output is a heuristic probability distribution and is not yet calibrated.

## Outcomes

Primary descriptive metrics: accuracy and multiclass log loss.
Secondary descriptive metrics: macro-F1, multiclass Brier score, and mean participant-level accuracy.

## Reproducibility

Record the seed and all experiment parameters. Identical software version, seed, and parameters should reproduce identical results.

## Limitations

- This is not a validated model of human attention or intention.
- The candidate pool and topic taxonomy are artificial.
- The current model does not include recommendations changing future preferences.
- The current benchmark does not estimate uncertainty across independent populations.
- Prediction of topic choice is not the same as inference of intention or explanation of motivation.

## Next methods

Version 0.2 should add participant-level bootstrap confidence intervals and paired model comparisons. Sensitivity analysis should vary latent utility coefficients, noise, context transitions, and energy depletion. These analyses should be completed before interpreting model rankings as robust.
