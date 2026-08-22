# Predictive Modeling of PUFs (Physical Unclonable Functions)

## CS771 Course Project | Prof. Purushottam Kar

This repository contains the implementation and mathematical derivation of machine learning models designed to attack and predict the responses of various Physical Unclonable Functions (PUFs). The project is divided into two major assignments tackling different PUF architectures.

### Assignment 1: Breaking the Hamming PUF
- **Objective**: Decrypt 32-bit Hamming PUFs by modeling the non-linear relationship between challenges and responses.
- **Approach**: Mapped 32-bit challenges to a 288-dimensional feature space to linearize the Hamming PUF's cross-product boundary. Trained an optimized `LinearSVC` model on the expanded feature space.
- **Results**: Achieved **>99% prediction accuracy** on unseen challenges.

### Assignment 2: Breaking the Latent Arbiter PUF
- **Objective**: Attack a corrupted 17-bit Arbiter PUF where intermediate challenge bits were maliciously modified by a secondary hidden 16-bit PUF.
- **Approach**: Formulated a joint likelihood objective and implemented a winner-take-all **Alternating Optimization (Hard-EM)** algorithm from scratch in Python to jointly learn a dual-PUF model and recover the missing latent bits.
- **Results**: Successfully recovered the corrupted latent variables with **>99.8% training accuracy** and generalized to predict unseen Arbiter PUF responses with **99.35% test accuracy**.

## Repository Structure
- `assn1/`: Contains the code and report for Assignment 1.
- `assn2/`: Contains `submit.py` implementing the Hard-EM algorithm and the NeurIPS formatted mathematical report.

## Technologies Used
- Python, NumPy, Scikit-learn (LinearSVC, LogisticRegression)
- LaTeX (for mathematical derivations and NeurIPS formatting)
