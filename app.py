import streamlit as st
import pickle
import re
import nltk

# Download FIRST — before using!
nltk.download('stopwords')
nltk.download('wordnet')



from nltk.corpus import stopwords
stop_words = set(stopwords.words('english'))
from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()


# Load saved models
tfidf = pickle.load(open('tfidf.pkl', 'rb'))
model = pickle.load(open('lr.pkl', 'rb'))




def clean_Review(text):
  new_text = []
  text = text.lower()
  text = re.sub(r'[^a-zA-Z\s]',' ',text)
  for word in text.split():
    if word in stop_words:
      continue
    else:
      new_text.append(lemmatizer.lemmatize(word))

  text = ' '.join(new_text)
  return text

# App Title
st.title('sentiment prediction' )

# Text Input
review = st.text_area('Enter your review here')

# Predict Button
if st.button('Predict Sentiment'):
    # Step 1 - clean the review
    cleaned = clean_Review(review)
    
    # Step 2 - transform using tfidf
    transformed = tfidf.transform([cleaned])
    
    # Step 3 - predict
    result = model.predict(transformed)
    
    # Step 4 - show result
    if result[0] == 1:
        st.success('Positive Review! 😊')
    else:
        st.error('Negative Review! 😞')