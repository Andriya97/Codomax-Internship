import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)
import matplotlib.pyplot as plt
import seaborn as sns

# Dataset paths
train_path = "dataset/train.ft.txt"
test_path = "dataset/test.ft.txt"

# Function to load FastText dataset
def load_dataset(file_path):

    reviews = []
    sentiments = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line in file:
            line = line.strip()

            if not line:
                continue

            label, review = line.split(" ", 1)

            sentiment = 1 if label == "__label__2" else 0

            sentiments.append(sentiment)
            reviews.append(review)

    return pd.DataFrame({
        "review": reviews,
        "sentiment": sentiments
    })


# Load datasets
train_df = load_dataset(train_path)
test_df = load_dataset(test_path)

# Display dataset information
print("Training Dataset:")
print(train_df.head())

print("\nTesting Dataset:")
print(test_df.head())

print("\nTraining Shape:", train_df.shape)
print("Testing Shape:", test_df.shape)

print("\nSentiment Distribution:")
print(train_df["sentiment"].value_counts())


# Dataset information
print("\nDataset Information:")
print(train_df.info())

# Check missing values
print("\nMissing Values:")
print(train_df.isnull().sum())

# Check duplicate reviews
print("\nDuplicate Reviews:", train_df.duplicated().sum())

# Review length analysis
train_df["review_length"] = train_df["review"].apply(len)

print("\nReview Length Statistics:")
print(train_df["review_length"].describe())

# Sentiment distribution visualization
plt.figure(figsize=(7, 5))

sns.countplot(data=train_df, x="sentiment")

plt.title("Amazon Review Sentiment Distribution")
plt.xlabel("Sentiment (0 = Negative, 1 = Positive)")
plt.ylabel("Number of Reviews")

plt.savefig("images/sentiment_distribution.png")
plt.show()

# Review length distribution
plt.figure(figsize=(8, 5))

sns.histplot(
    data=train_df.sample(10000, random_state=42),
    x="review_length",
    hue="sentiment",
    bins=40
)

plt.title("Review Length Distribution")
plt.xlabel("Review Length (Characters)")
plt.ylabel("Frequency")

plt.savefig("images/review_length_distribution.png")
plt.show()

import re
import html

# Create reproducible samples
train_sample = train_df.sample(
    n=100000,
    random_state=42
).copy()

test_sample = test_df.sample(
    n=25000,
    random_state=42
).copy()


# Text cleaning function
def clean_text(text):

    # Convert HTML entities
    text = html.unescape(text)

    # Convert to lowercase
    text = text.lower()

    # Remove HTML tags
    text = re.sub(r'<.*?>', ' ', text)

    # Remove URLs
    text = re.sub(r'http\S+|www\S+', ' ', text)

    # Remove special characters and numbers
    text = re.sub(r'[^a-z\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


# Apply text cleaning
train_sample["cleaned_review"] = train_sample["review"].apply(clean_text)

test_sample["cleaned_review"] = test_sample["review"].apply(clean_text)


# Display original and cleaned reviews
print("\nOriginal Review:")
print(train_sample["review"].iloc[0])

print("\nCleaned Review:")
print(train_sample["cleaned_review"].iloc[0])

print("\nTraining Sample Shape:", train_sample.shape)
print("Testing Sample Shape:", test_sample.shape)

print("\nText preprocessing completed successfully!")


# Initialize TF-IDF
tfidf = TfidfVectorizer(
    max_features=10000,
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.95
)

# Fit and transform training reviews
X_train = tfidf.fit_transform(
    train_sample["cleaned_review"]
)

# Transform testing reviews
X_test = tfidf.transform(
    test_sample["cleaned_review"]
)

# Extract sentiment labels
y_train = train_sample["sentiment"]
y_test = test_sample["sentiment"]

# Display results
print("TF-IDF Vectorization Completed!")

print("Training Feature Shape:", X_train.shape)
print("Testing Feature Shape:", X_test.shape)

print("Number of Features:", len(tfidf.get_feature_names_out()))

# Initialize Logistic Regression
lr_model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

# Train the model
print("Training Logistic Regression...")

lr_model.fit(X_train, y_train)

print("Logistic Regression training completed!")

# Initialize Naive Bayes
nb_model = MultinomialNB()

# Train the model
print("\nTraining Multinomial Naive Bayes...")

nb_model.fit(X_train, y_train)

print("Naive Bayes training completed!")

# Logistic Regression predictions
lr_predictions = lr_model.predict(X_test)

# Naive Bayes predictions
nb_predictions = nb_model.predict(X_test)

def evaluate_model(model_name, y_true, y_pred):

    print(f"\n===== {model_name} =====")

    print("Accuracy:", accuracy_score(y_true, y_pred))

    print("Precision:", precision_score(y_true, y_pred))

    print("Recall:", recall_score(y_true, y_pred))

    print("F1 Score:", f1_score(y_true, y_pred))

    print("\nClassification Report:")
    print(classification_report(y_true, y_pred))


# Evaluate Logistic Regression
evaluate_model(
    "Logistic Regression",
    y_test,
    lr_predictions
)

# Evaluate Naive Bayes
evaluate_model(
    "Multinomial Naive Bayes",
    y_test,
    nb_predictions
)


# Generate confusion matrices
lr_cm = confusion_matrix(y_test, lr_predictions)
nb_cm = confusion_matrix(y_test, nb_predictions)

# Logistic Regression
plt.figure(figsize=(6, 5))

sns.heatmap(
    lr_cm,
    annot=True,
    fmt="d",
    cmap="Blues"
)

plt.title("Logistic Regression - Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.savefig("images/logistic_regression_cm.png")
plt.show()


# Naive Bayes
plt.figure(figsize=(6, 5))

sns.heatmap(
    nb_cm,
    annot=True,
    fmt="d",
    cmap="Greens"
)

plt.title("Naive Bayes - Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.savefig("images/naive_bayes_cm.png")
plt.show()


# Model comparison data
comparison = pd.DataFrame({
    "Model": ["Logistic Regression", "Naive Bayes"],
    "Accuracy": [
        accuracy_score(y_test, lr_predictions),
        accuracy_score(y_test, nb_predictions)
    ],
    "F1 Score": [
        f1_score(y_test, lr_predictions),
        f1_score(y_test, nb_predictions)
    ]
})

print("\nModel Comparison:")
print(comparison)

# Visualization
comparison.set_index("Model").plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("ML Model Performance Comparison")
plt.ylabel("Score")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("images/model_comparison.png")
plt.show()

def predict_sentiment(review):

    # Clean the input review
    cleaned = clean_text(review)

    # Convert text into TF-IDF features
    features = tfidf.transform([cleaned])

    # Predict sentiment
    prediction = lr_model.predict(features)[0]

    # Get prediction probability
    probability = lr_model.predict_proba(features)[0]

    sentiment = "Positive" if prediction == 1 else "Negative"

    confidence = max(probability) * 100

    print("\nReview:", review)
    print("Predicted Sentiment:", sentiment)
    print(f"Prediction Probability: {confidence:.2f}%")


# Test reviews
predict_sentiment("This product is amazing! I absolutely love it.")

predict_sentiment("Terrible product. Very poor quality.")

predict_sentiment("Excellent quality and worth every penny.")

predict_sentiment("I regret buying this product. Completely disappointed.")