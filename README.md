# Assignment 5b - Machine Learning in R

An end-to-end machine learning project on the Iris dataset using R and the caret package, following the tutorial by Jason Brownlee.

## Source
Tutorial: https://machinelearningmastery.com/machine-learning-in-r-step-by-step/
Author: Jason Brownlee

## Contents
```
Assignment5b-ML-R/
+-- manual/
|   +-- ML_r.ipynb  # Hand-built R ML notebook
|   +-- environment.yml
+-- ai/
|   +-- ML_r.ipynb      # AI-generated R ML notebook
|   +-- environment.yml
|   +-- PROMPTS.md
|   +-- README_AI.md
+-- README.md
```

## How to Run
conda env create -f manual/environment.yml
conda activate ml-r
jupyter lab

Then open manual/ML_r.ipynb (or ai/ML_r.ipynb for the AI version).

## Steps
1. Load libraries
2. Load Iris dataset
3. Summarize dataset
4. Visualize data
5. Evaluate 5 algorithms with 10-fold cross-validation
6. Make predictions on validation set
