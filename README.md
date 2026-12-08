# Aditya Raunak | Software and investment research

Third-year B.Tech student at IIT Kanpur. For investment research roles, start with the [JSW Steel credit memo](ic-desk/examples/memo-2.md), the [expert-sourcing agent evaluation](https://github.com/Ar080804/Crust-data/blob/main/backend/eval/latest.json) and the [borrower shortlisting tool](ic-desk/deal_sourcing.py).

[LinkedIn](https://www.linkedin.com/in/aditya-raunak-bb88472ab) · [Email](mailto:adityark24@iitk.ac.in)

## Investment research and AI agents

### 01 · Credit Research Desk — filing to committee memo

This AI-assisted portfolio application turns financial evidence into a borrower memo with source-page links, leverage calculations and questions for analyst review. The reproducible demo covers Tata Steel and JSW Steel using six manually curated FY2025 figures. A separate local-model adapter can propose figures from text PDFs.

[Read a generated memo](ic-desk/examples/memo-2.md) · [Compare borrowers](ic-desk/examples/review_queue.csv) · [Run the application](ic-desk/)

### 02 · Sutradhar — expert sourcing and verification

Our ContextCon team built an agent that turns a research request into a shortlist of experts and checks work-history claims against Crustdata. I worked on the backend and agent. Sunil handled integrations, evaluation and onboarding, and Deepak built the frontend. Across 60 evaluation runs, the team recorded zero budget violations and caught all four planted fake profiles.

[Project and demo](https://github.com/Ar080804/Crust-data) · [Recorded evaluation](https://github.com/Ar080804/Crust-data/blob/main/backend/eval/latest.json)

### 03 · Deal sourcing — borrower shortlisting

This Python tool groups leads by issuer ID, retains their sources and explains each screening decision. In the simulated five-record example, it identifies two shortlisted borrowers, one missing-data case and one request outside the illustrative ticket range.

[Screening code and CSV fields](ic-desk/deal_sourcing.py) · [Run the sample](ic-desk/README.md#deal-sourcing)

### 04 · Financial evidence checks — memo evaluation

The Credit Research Desk test suite checks what happens when a proposed figure comes from the wrong page, conflicts with another amount or has ambiguous units. Seven test methods cover evidence validation and ratio calculations. FinQA and FinanceBench informed the design; the local tests use portfolio-specific fixtures.

[Test cases](ic-desk/test_desk.py) · [Demo evidence](ic-desk/fixtures.json) · [FinQA](https://github.com/czyssrs/FinQA) · [FinanceBench](https://github.com/patronus-ai/financebench)

### 05 · Tata Steel — downside and cash-flow analysis

The FY2026 notebook asks how far earnings could fall before leverage reached an illustrative 3× threshold. It also isolates the effect of a working-capital release on cash after capex. Calculations use Tata Steel disclosures. FinanceToolkit provides a public reference for the leverage methodology.

[Executed analysis and filing link](credit-research/credit_research.ipynb) · [FinanceToolkit](https://github.com/JerBouma/FinanceToolkit)

### 06 · AWS filing ingestion — architecture proposal

The notebook outlines how a research team could process amended filings using S3, SQS and versioned job keys. Its local replay maps three delivery events to two distinct jobs. The cloud architecture is at the design stage.

[Design and local replay](credit-research/credit_research.ipynb)

### 07 · Annual-report retrieval on AWS — external architecture case study

The public implementation by **7rohxt** uses S3-triggered ingestion, OpenSearch retrieval and Redis caching for questions about annual reports. For a credit analyst, a useful extension would be to filter by borrower and fiscal year, cite each figure’s filing page and expire cached answers when a report is amended.

[Original implementation and architecture](https://github.com/7rohxt/document-rag-llmops)

## Software and machine learning

### 08 · FlatMatch — rental search and compatibility

A React and PostgreSQL application with tenant and landlord workflows. The compatibility route matches flatmates using lifestyle preferences, while property search supports budget and location filters.

[Project and setup](FlatMatch/) · [Compatibility route](FlatMatch/backend/routes/compatibility.js)

### 09 · Bayesian modeling — posterior sampling

CGS698C coursework exploring posterior estimation. The Python sampler implements Hamiltonian Monte Carlo with leapfrog integration.

[Course project](Bayesian-Modeling-Data-Analysis/) · [Sampler](Bayesian-Modeling-Data-Analysis/bayesian_hmc.py)

### 10 · Semiconductor band gap predictor

A Streamlit app predicts band gap from formation and exfoliation energies. The random forest trains on 500 synthetic materials records; its held-out results measure recovery of the simulated relationship.

[Application, training script and setup](https://github.com/Ar080804/semiconductor-bandgap-predictor)

### 11 · Codeforces Tracker

A React frontend and Flask API look up a Codeforces handle and display its rank, current rating, highest rating and avatar.

[Project and local setup](https://github.com/Ar080804/codeforce_trackers)

### 12 · PUF modeling — CS771 coursework

Two assignments examine feature mapping and latent-variable inference for physical unclonable function data. The supporting folder holds the first assignment and submission materials.

[Coursework collection](CS771-PUF-Modeling/) · [Assignment 1 material](https://github.com/Ar080804/my-projects/tree/main/Machine%20Learning%3A%20PUF%20Modeling%20%26%20Inference%20%7C%20CS771%2C%20Major%20Assignment%20%7C%20Python%2C%20scikit-learn%20)

## Additional course and team collections

### 13 · Roomble — CS253 team project

A rental platform covering property discovery, flatmate matching and messaging. The project guide identifies the original student team and documents its features and setup.

[Project guide and team credits](roomble/README.md)

### 14 · Block Master — assignment materials

The collection contains the BlockMaster Assignment 3 PDF and its GitHub Classroom entry.

[Browse assignment materials](blockchain/)
