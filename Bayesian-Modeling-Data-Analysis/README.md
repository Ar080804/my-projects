# Bayesian Modeling & Data Analysis

This repository contains statistical modeling scripts for testing hypotheses and estimating posterior distributions, developed as part of the CGS698C coursework at IIT Kanpur.

## Project Overview

- **Goal:** Estimate posterior distributions for cognitive data (e.g., word recognition experiments) and build robust regression models.
- **Methods Used:** 
  - Grid Approximation
  - Markov Chain Monte Carlo (MCMC)
  - Hamiltonian Monte Carlo (HMC)
  - Bayesian Linear & Poisson Regression
- **Evaluation:** Model fits were rigorously evaluated using Log Pointwise Predictive Density (LPPD), Deviance, and Leave-One-Out (LOO) cross-validation to validate outcomes via credible intervals.

## Files
- `bayesian_hmc.py`: A custom implementation of Hamiltonian Monte Carlo (HMC) built from scratch in Python using `NumPy` and `SciPy` to sample posterior distributions. Includes leapfrog integration and gradient computation.

## Tech Stack
- **Python:** Core scripting
- **NumPy & SciPy:** Mathematical operations and probability density functions (PDFs)
- **Matplotlib:** Visualizing trace plots and posterior densities
