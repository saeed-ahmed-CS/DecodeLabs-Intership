# Project 2: Data Classification Using AI

## Overview
This project is part of the DecodeLabs AI Internship. The goal is to build a basic classification model that can predict the species of an iris flower based on its physical measurements.

## Objective
Build and evaluate a simple supervised learning classification model using a small, well-known dataset (Iris dataset).

## Dataset
The **Iris dataset** was used, loaded directly from `scikit-learn`.

- **Total samples:** 150
- **Classes:** 3 species — *Setosa*, *Versicolor*, *Virginica* (50 samples each)
- **Features (4):**
  - Sepal length (cm)
  - Sepal width (cm)
  - Petal length (cm)
  - Petal width (cm)

## Tech Stack
- Python
- pandas
- scikit-learn

## Project Workflow
1. **Data Loading** — Loaded the Iris dataset and converted it into a pandas DataFrame for easier inspection.
2. **Data Splitting** — Split the dataset into training and testing sets using an 80/20 split:
   - Training samples: 120
   - Testing samples: 30
3. **Model Training** — Applied the **K-Nearest Neighbors (KNN)** classification algorithm with `k=3`, trained on the training set.
4. **Evaluation** — Used the trained model to predict species on the unseen test set and measured accuracy.

## Results
- **Model Accuracy:** 1.0 (100%)
- The model correctly classified all 30 test samples.

## Key Learnings
- How to load and structure a dataset for machine learning
- The importance of splitting data into training and testing sets to evaluate generalization
- How the KNN algorithm works: classifying a new data point based on the majority class among its nearest neighbors
- How to evaluate a classification model using accuracy score

## How to Run
```bash
pip install pandas scikit-learn
python dataClassification.py
```

## Author
Saeed — AI Internship, DecodeLabs
