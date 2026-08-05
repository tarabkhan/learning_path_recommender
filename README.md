# Personalized Learning Path Recommendation System

## Overview

This project is a Django-based retrieval system that recommends the Top-10 most relevant learning paths for a given review using TF-IDF and Nearest Neighbors.

The application allows users to upload training and testing datasets, preprocesses the text automatically, generates recommendations, and exports the final submission CSV.

---

## Features

- Upload Train and Test CSV files
- Automatic Dataset Validation
- Automatic Text Preprocessing
- TF-IDF based Retrieval
- Top-10 Learning Path Recommendation
- Submission CSV Generation
- Interactive Dashboard

---

## Technologies Used

- Python 3.13
- Django 6
- Pandas
- NumPy
- Scikit-learn
- NLTK

---

## Project Structure

```
Retrieval Platform/
│
├── config/
├── dashboard/
├── ml/
├── static/
├── templates/
├── media/
│   ├── uploads/
│   └── processed/
├── outputs/
├── manage.py
├── requirements.txt
└── README.md
```

---

# Installation

## Step 1

Clone or extract the project.

---

## Step 2

Create a Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

---

## Step 3

Install Dependencies

```bash
pip install -r requirements.txt
```

Expected Time

**2–5 minutes**

---

## Step 4

Download NLTK Resources

```python
import nltk

nltk.download("stopwords")
nltk.download("wordnet")
nltk.download("omw-1.4")
```

Expected Time

**30–60 seconds**

---

## Step 5

Run the Django Server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

# Application Workflow

## Step 1

Open the Upload Dataset page.

---

## Step 2

Upload

- train.csv
- test.csv

Click **Upload**.

Expected Time

**5–15 seconds**

depending on system speed.

---

## Step 3

Dataset Validation

The application checks:

- Required columns
- Missing columns
- Dataset format

Expected Time

**1–3 seconds**

---

## Step 4

Automatic Text Preprocessing

Operations performed:

- Lowercase conversion
- Punctuation removal
- Stopword removal
- Lemmatization
- Clean review generation

Output

```
media/processed/

train_processed.csv

test_processed.csv
```

Expected Time

**30–60 seconds**

for the provided dataset.

---

## Step 5

Generate Recommendations

Go to

```
Models
```

Click

```
Generate TF-IDF Submission
```

The system:

- Loads processed datasets
- Builds TF-IDF vectors
- Finds Top-10 nearest neighbors
- Creates submission CSV

Expected Time

**20–40 seconds**

---

## Step 6

Submission File

Generated automatically at

```
outputs/submission.csv
```

---

# Retrieval Model

Algorithm

- TF-IDF Vectorization
- Cosine Similarity
- Nearest Neighbors

---

## Best Score

Leaderboard Score

**75.40**

---

# Input Dataset

Training Dataset Columns

```
Index
Reviews
Course
```

Testing Dataset Columns

```
Index
Reviews
```

---

# Output

```
Index
Index_list
```

Example

```
0,"[1234, 251, 778, ...]"
```

---

# Notes

- Uploading a new dataset automatically replaces the previous train.csv and test.csv.
- Processed files are overwritten automatically.
- The submission file is overwritten each time a new submission is generated.
- No duplicate uploaded files are created.

---

# Author

Tarab Khan