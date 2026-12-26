# 📚 Book Recommendation System

A content-based Book Recommendation System that recommends the **Top 10 most similar books** based on a user-provided book. Built using NLP techniques, TF-IDF vectorization, and Cosine Similarity.

## 📁 Dataset:
The project uses `books_metadata_large.csv`, containing book information such as:
- Book titles and descriptions
- Authors and publishers
- Publication years
- Average ratings and rating counts
- Book URLs and image URLs

## 🚀 Features

- Recommends the top 10 similar books based on the selected book.
- Processes book descriptions and metadata to improve recommendation relevance.
- Uses NLP techniques for text preprocessing and feature extraction.
- Provides an interactive frontend using Streamlit.

## 🛠️ Tech Stack

- **Language:** Python
- **Data Processing:** Pandas, NumPy
- **NLP:** NLTK, LangDetect
- **Feature Extraction:** TF-IDF Vectorizer
- **Similarity Measurement:** Cosine Similarity (Scikit-learn)
- **Frontend:** Streamlit
- **Model Persistence:** Pickle

## ⚙️ Project Workflow

### 1. Data Collection & Preprocessing
- Loaded the book metadata dataset using Pandas.
- Removed irrelevant columns and handled missing values.
- Removed duplicate books, prioritizing popular versions using ratings count.
- Filtered non-English book descriptions using language detection.

### 2. NLP & Text Processing
- Applied tokenization and lowercasing.
- Removed stopwords, punctuation, numbers, and non-alphabetic tokens.
- Implemented Part-of-Speech (POS) tagging and WordNet Lemmatization.
- Extracted author IDs and processed publisher and publication-year information.

### 3. Feature Engineering & Vectorization
- Combined book descriptions, authors, publishers, publication years, and average ratings into a single text feature.
- Applied **TF-IDF Vectorization** to convert textual information into numerical representations.

### 4. Similarity & Recommendation
- Calculated pairwise similarity using **Cosine Similarity**.
- Identified the most similar books based on similarity scores.
- Retrieved the Top 10 recommendations, excluding the input book.

### 5. Frontend Development
- Developed an interactive Streamlit interface.
- Enabled users to select a book and explore recommendations.

## 💻 Installation & Setup

Clone the repository:

```bash
git clone <your-repository-url>
cd <project-folder>
```

Install dependencies:

```bash
pip install pandas numpy scikit-learn nltk langdetect streamlit
```

Download the required NLTK resources:

```python
import nltk

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger')
nltk.download('wordnet')
nltk.download('omw-1.4')
```

Run the Streamlit application (assuming the entry file is `app.py`):

```bash
streamlit run app.py
```
## 🧑‍💻 Execution Steps
- First execute "main.ipynb"
- After executing main.ipynb three new pickle files will be formed in your directory
- Then execute "streamlit run app.py" in terminal

## 🎯 Key Learnings

- Practical implementation of NLP preprocessing techniques.
- Understanding TF-IDF and text-based feature engineering.
- Applying Cosine Similarity for content-based recommendations.
- Handling large datasets and improving data quality.
- Building interactive ML applications using Streamlit.

---

**Author:** Pardhu Kakunuri

**Project:** Book Recommendation System
