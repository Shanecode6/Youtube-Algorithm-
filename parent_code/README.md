# Parent Paper Implementation

This directory contains references to the original research
implementations used as the foundation of this project.

## Srba et al. (2023)

Auditing YouTube's Recommendation Algorithm for
Misinformation Filter Bubbles.

Original GitHub repository:
https://github.com/kinit-sk/yaudit-recsys-2021

## Reproduction

The original rq2-trends.ipynb notebook was executed
using Python in Google Colab.

Two visualizations were successfully regenerated:

- Top-10 recommendations by mean annotation score.
- Home page recommendations by mean annotation score.

These results establish a reproduced analytical baseline
for the proposed recommendation simulation.

All original code belongs to its respective authors.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Shanecode6/Youtube-Algorithm-/blob/main/parent_code/rq2_trends_modified.ipynb)

## Modified Implementation and Novel Contribution

### Original Parent Paper

**Title:** Auditing YouTube's Recommendation Algorithm for Misinformation Filter Bubbles

**Authors:** Srba et al. (2023)

**Original implementation:** `rq2-trends.ipynb`

The original implementation investigates YouTube recommendation trends and misinformation filter bubbles through the analysis of observed video recommendations.

### Modified Implementation

**Modified notebook:** `rq2_trends_modified.ipynb`

The proposed implementation extends the parent paper's recommendation analysis framework by incorporating XGBoost machine learning predictions and simulated viewer preferences to generate personalized Top-10 video recommendations.

### New Techniques Introduced

- XGBoost video popularity prediction.
- Historical YouTube Studio analytics.
- Four simulated viewer agents: Gaming Fan, Comedy Fan, Reaction Fan, and Mixed Viewer.
- Hybrid recommendation scoring.
- Comparative evaluation of three recommendation strategies.

### Hybrid Recommendation Formula

Hybrid Score = (0.60 × Predicted Popularity) + (0.40 × Viewer Preference)

### Experimental Results

The experiment evaluated 118 candidate videos across four simulated viewer profiles.

| Approach | Mean Popularity | Mean Preference | Category Diversity |
|---|---:|---:|---:|
| Popularity Only | 0.9154 | 0.6050 | 2.00 |
| Preference Only | 0.4249 | 0.8550 | 1.75 |
| Hybrid | 0.8762 | 0.7450 | 2.00 |

### Key Findings

- The hybrid approach improved viewer preference alignment by 23.14% compared with popularity-only ranking.
- The hybrid approach retained 95.72% of the popularity-only approach's predicted popularity score.
- Category diversity remained consistent with the popularity-only approach.
- The hybrid technique provides a balance between predicted popularity and personalization.

### Limitations

The experiment uses simulated viewer profiles rather than actual viewer-level interaction data. These results demonstrate performance within the simulation and do not establish superiority over YouTube's actual recommendation algorithm or the parent paper's original misinformation analysis.

### Reproducibility

The original and modified implementations are available in this repository. The modified implementation retrieves the exported XGBoost predictions and viewer profiles directly from GitHub.


## Implementation Links

- [Original Parent Code](./rq2-trends.ipynb)
- [Modified Code](./rq2_trends_modified.ipynb)
- [Experimental Results](../results/overall_results.csv)

### Run Modified Code

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Shanecode6/Youtube-Algorithm-/blob/main/parent_code/rq2_trends_modified.ipynb)



## Run the Modified Notebook

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Shanecode6/Youtube-Algorithm-/blob/main/parent_code/rq2_trends_modified.ipynb)
