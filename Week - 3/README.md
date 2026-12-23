# Amazon Product Review Sentiment Analysis

## Overview

This project focuses on analyzing Amazon product reviews and classifying them as Positive or Negative using Natural Language Processing (NLP) and Machine Learning techniques.

The project uses TF-IDF for text feature extraction and compares two machine learning algorithms: Logistic Regression and Multinomial Naive Bayes.

Logistic Regression achieved the best performance with approximately 90.99% accuracy and a 91.01% F1 score.

## Objectives

- Analyze and understand customer reviews.
- Perform text preprocessing and cleaning.
- Convert textual data into numerical features using TF-IDF.
- Train and compare multiple machine learning models.
- Evaluate model performance using classification metrics.
- Predict sentiment for new customer reviews.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- NumPy
- Matplotlib
- Seaborn
- Regular Expressions (Regex)
- Natural Language Processing (NLP)

## Dataset

The project uses the Amazon Reviews dataset in FastText format.

The dataset contains customer reviews labeled as:

- `__label__1` – Negative
- `__label__2` – Positive

A reproducible sample was selected for model training and testing:

- Training samples: 100,000
- Testing samples: 25,000

## Project Workflow

### 1. Data Loading and Exploration
- Loaded training and testing datasets.
- Examined dataset dimensions and sentiment distribution.
- Checked missing values and duplicate reviews.
- Analyzed review length statistics.

### 2. Data Visualization
- Visualized sentiment distribution.
- Analyzed review length distribution using histograms.

### 3. Text Preprocessing
- Converted text to lowercase.
- Removed HTML tags and entities.
- Removed URLs.
- Removed special characters and numbers.
- Eliminated extra whitespace.

### 4. Feature Extraction

Used **TF-IDF (Term Frequency-Inverse Document Frequency)** to convert text into numerical feature vectors.

Configuration:
- Maximum features: 10,000
- N-gram range: (1, 2)
- Minimum document frequency: 2
- Maximum document frequency: 0.95

### 5. Model Training

Two machine learning algorithms were implemented:

1. Logistic Regression
2. Multinomial Naive Bayes

### 6. Model Evaluation

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Classification Report
- Confusion Matrix

### 7. Custom Predictions

Implemented a custom prediction function that accepts new product reviews and predicts their sentiment along with the model's prediction confidence.

## Model Performance

| Model | Accuracy | F1 Score |
|---|---:|---:|
| Logistic Regression | 90.99% | 91.01% |
| Multinomial Naive Bayes | 87.68% | 87.74% |

**Best Performing Model:** Logistic Regression

Logistic Regression achieved better accuracy and F1 score compared to Multinomial Naive Bayes.

## Sample Predictions

| Customer Review | Predicted Sentiment | Confidence |
|---|---|---:|
| This product is amazing! I absolutely love it. | Positive | 99.73% |
| Terrible product. Very poor quality. | Negative | 99.99% |
| Excellent quality and worth every penny. | Positive | 99.61% |
| I regret buying this product. Completely disappointed. | Negative | 99.09% |

*Note: Prediction confidence represents the probability estimated by the trained model, not guaranteed prediction accuracy.*

## Project Structure

Amazon-Review-Sentiment-Analysis/
│
├── dataset/
│   ├── train.ft.txt
│   └── test.ft.txt
│
├── images/
│   ├── sentiment_distribution.png
│   ├── review_length_distribution.png
│   ├── logistic_regression_cm.png
│   ├── naive_bayes_cm.png
│   └── model_comparison.png
│
├── sentiment_analysis.ipynb
├── requirements.txt
└── README.md

## Installation and Usage

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the Project Directory

cd Amazon-Review-Sentiment-Analysis

3. Install Dependencies

pip install -r requirements.txt

4. Download the Dataset

Place the FastText training and testing files inside the dataset/ directory.

5. Run the Notebook

Open sentiment_analysis.ipynb using Jupyter Notebook or Google Colab and execute the cells.

## Key Learnings

Understanding NLP and text classification.

Performing text preprocessing and cleaning.

Applying TF-IDF for feature extraction.

Implementing Logistic Regression and Naive Bayes.

Evaluating machine learning models using multiple metrics.

Comparing model performance.

Building a custom sentiment prediction function.

## Conclusion

This project demonstrates an end-to-end sentiment classification workflow using NLP and machine learning.

Among the two implemented algorithms, Logistic Regression achieved the best performance with approximately 90.99% accuracy.

The project provided practical experience in text preprocessing, feature extraction, model training, evaluation, and sentiment prediction.

Developed as a Machine Learning and NLP project.