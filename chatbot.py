import streamlit as st
import random
import json
import pickle
import numpy as np
import nltk

from nltk.stem import WordNetLemmatizer
from tensorflow.keras.models import load_model

# -----------------------------
# Download NLTK Resources
# -----------------------------
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()

# -----------------------------
# Load Model and Files
# -----------------------------
model = load_model("chatbot_model.keras")

with open("intents.json") as file:
    intents = json.load(file)

words = pickle.load(open("words.pkl", "rb"))
classes = pickle.load(open("classes.pkl", "rb"))

# -----------------------------
# Functions
# -----------------------------

def clean_up_sentence(sentence):
    sentence_words = nltk.word_tokenize(sentence)

    sentence_words = [
        lemmatizer.lemmatize(word.lower())
        for word in sentence_words
    ]

    return sentence_words


def bag_of_words(sentence):

    sentence_words = clean_up_sentence(sentence)

    bag = [0] * len(words)

    for s in sentence_words:
        for i, word in enumerate(words):
            if word == s:
                bag[i] = 1

    return np.array(bag)


def predict_class(sentence):

    bow = bag_of_words(sentence)

    result = model.predict(np.array([bow]), verbose=0)[0]

    ERROR_THRESHOLD = 0.70

    results = []

    for i, probability in enumerate(result):

        if probability > ERROR_THRESHOLD:
            results.append([i, probability])

    results.sort(key=lambda x: x[1], reverse=True)

    intents_list = []

    for r in results:
        intents_list.append({
            "intent": classes[r[0]],
            "probability": str(r[1])
        })

    return intents_list


def get_response(intents_list):

    if len(intents_list) == 0:
        return "❌ Sorry! I don't understand that question yet. Please ask another email-related question."

    tag = intents_list[0]['intent']

    for intent in intents['intents']:

        if intent['tag'] == tag:

            return random.choice(intent['responses'])

    return "Sorry, no response found."


# -----------------------------
# Streamlit Page
# -----------------------------

st.set_page_config(
    page_title="MailMate",
    page_icon="📧",
    layout="centered"
)

st.title("📧 MailMate")
st.subheader("Your Personal Email Writing Assistant")

st.write("---")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Previous Messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input

prompt = st.chat_input("Ask something...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    intents_list = predict_class(prompt)

    response = get_response(intents_list)

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )