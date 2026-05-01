
# 🎬 Movie Review Sentiment Analyzer

## Project Overview
A machine learning web application that analyzes movie reviews 
and predicts whether the sentiment is positive or negative using 
NLP techniques and Logistic Regression.

## Live Demo
i will ad after creating a github reporetory

## Tech Stack
- Python Programming Language
- python Libraries-Matplotlib,Pandas,Numpy,seaborn
- Tools - streamlit for model deployment
- Google colab for model building
- vs code for creating app on stremlit

- Dataset source (Kaggle IMDB dataset)
- NLP Pipeline explanation
- Future Improvements

## Model Performance
- Best Model: Logistic Regression
- Accuracy: 88%
- recall- 89% 
- precision- 85%

## NLP Pipeline
1. Text Preprocessing — lowercase, remove symbols, stopwords, lemmatization
2. TF-IDF Vectorization — top 5000 features, bigrams
3. Model Training — compared 4 models
4. Best Model — Logistic Regression (88% accuracy)

## How To Run
1. Clone the repository
```
git clone <repo>
pip install -r requirements.txt
streamlit run app.py
```
2. Or use the Live Demo link above!

## Future Improvements
- Handle negation words like "not"
- Add neutral sentiment class
- Use BERT for better accuracy