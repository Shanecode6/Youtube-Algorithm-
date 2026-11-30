# YouTube Recommendation Simulation

## Project Overview

This research project investigates YouTube recommendation
strategies using machine learning, YouTube Studio analytics,
and simulated AI viewer agents.

The project builds upon existing research examining
YouTube's recommendation system and filter bubbles.

## Research Question

Can a hybrid recommendation strategy combining XGBoost
video performance predictions and simulated viewer
preferences improve recommendation outcomes within
a controlled simulation?

## Technologies Used

- Python
- Google Colab
- XGBoost
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## Methodology

1. Review foundational research papers.
2. Reproduce original research visualizations.
3. Collect YouTube Studio analytics.
4. Clean and preprocess datasets.
5. Train and evaluate XGBoost models.
6. Develop simulated AI viewer agents.
7. Implement hybrid recommendation scoring.
8. Compare recommendation strategies.

## Research Notebooks

[Original Parent Paper Implementation](./parent_code/rq2-trends.ipynb)

[Modified Novel Implementation](./parent_code/rq2_trends_modified.ipynb)

[Experimental Results](./results/overall_results.csv)

## Novel Contribution

The proposed hybrid recommendation model combines
predicted video performance with viewer preferences
to investigate personalized recommendation strategies.

## Repository Structure

| Directory | Description |
|---|---|
| parent_papers | Foundational research papers |
| parent_code | Original research implementations |
| notebooks | Google Colab implementations |
| data | Dataset documentation |
| results | Experimental results and visualizations |
| report | Research paper and presentation |

## Limitations

The project does not have access to YouTube's internal
recommendation algorithm or individual viewer records.

Results are based on historical aggregate analytics
and controlled simulations.

## Run This Project in Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Shanecode6/Youtube-Algorithm-/blob/main/notebooks/YouTube_Shorts_XGBoost_Recommendation-2.ipynb)

## Run the Modified Implementation


parent-paper implementation in Google Colab.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Shanecode6/Youtube-Algorithm-/blob/main/parent_code/rq2_trends_modified.ipynb)

### Execution Instructions for both codes

1. Download Data
2. Open the notebook in Google Colab.
3. Connect to a Python runtime.
4. place the files where it ask for files
5. Select Runtime > Run all.

## Author

Shane Cumberbatch
The Pennsylvania State University

Independent Research Project
Fall 2026

