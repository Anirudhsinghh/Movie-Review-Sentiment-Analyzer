🎬 Movie Review Sentiment Analyzer

📌 Project Overview
A machine learning web application that analyzes movie reviews and predicts whether the sentiment is Positive or Negative using NLP techniques and Logistic Regression. Built as an end-to-end data science project covering data preprocessing, model training, evaluation, and deployment.
-------------------------------------------------------------

🚀 Live Demo
👉 Click here to try the app ← https://movie-review-sentiment-analyzer-e7crlrwd9omsaknzrkjv7t.streamlit.app/
-------------------------------------------------------------

🛠️ Tech Stack
Python >> Core programming language
Pandas & NumPy >> Data manipulation
NLTK >> Text preprocessing
Scikit-learn >> ML models & TF-IDF
Matplotlib & Seaborn >> Visualization
Streamlit >> Web app deployment
Google Colab >> Model development

-------------------------------------------------------------

📊 Dataset

Source: IMDB Movie Reviews Dataset (Kaggle)
Size: 50,000 reviews
Labels: Positive (1) / Negative (0)
Balance: ~50/50 split — no class imbalance issues

-------------------------------------------------------------

🔄 NLP Pipeline
Raw Review Text
      ↓
Lowercase conversion
      ↓
Remove special characters & symbols (re library)
      ↓
Remove stopwords (NLTK)
      ↓
Lemmatization (WordNetLemmatizer)
      ↓
TF-IDF Vectorization (top 5000 features, bigrams)
      ↓
Model Prediction


-------------------------------------------------------------


🤖 Models Compared

Model               Accuracy
--------------------------------
Logistic Regression   88% 
LinearSVC             88%
Naive Bayes           85%
Random Forest         84%

---------------------------------

Best Model: Logistic Regression — chosen for highest accuracy, strong precision/recall, and faster training compared to Random Forest.

-------------------------------------------------------------
# Clone the repository
git clone Clone the repository
[git clone https://github.com/yourusername/movie-sentiment-analyzer](https://movie-review-sentiment-analyzer-e7crlrwd9omsaknzrkjv7t.streamlit.app/)



# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py

Project Structure
-------------------------------------------------------------
movie-sentiment-analyzer/
│
├── app.py                      # Streamlit web app
├── sentiment_analysis.ipynb    # Model building notebook
├── tfidf.pkl                   # Saved TF-IDF vectorizer
├── lr.pkl                      # Saved Logistic Regression model
├── requirements.txt            # Dependencies
└── README.md                   # Project documentation



-------------------------------------------------------------

 Future Improvements

Handle negation words like "not" during preprocessing
Add neutral sentiment class (3-class classification)
Fine-tune BERT for better contextual understanding
Add confidence score to predictions
Handle short reviews better with more training data



Author
Anirudh Singh

📧 [Email - Anirudhsinghh54@gmail.com]
💼 [LINKDIN - linkedin.com/in/anirudh-singh-425a47377]
🐙 [GITHUB - Anirudhsinghh(https://github.com/dashboard)]
