# 📧 MailMate – AI Email Assistant Chatbot

## 📌 Project Overview

MailMate is an AI-powered Email Assistant Chatbot developed using **Python**, **TensorFlow**, **Keras**, **NLTK**, and **Streamlit**. It helps users understand email writing concepts and generates responses related to email structure, professional communication, and different types of emails.

The chatbot uses Natural Language Processing (NLP) and a Deep Learning model trained on a custom `intents.json` dataset to identify user intents and provide appropriate responses.

---

# 🎯 Objectives

- Develop an AI-powered Email Assistant Chatbot.
- Understand Natural Language Processing (NLP).
- Train a Deep Learning model using TensorFlow and Keras.
- Deploy the chatbot using Streamlit.
- Help users learn email writing and email formats.

---

# 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- NLTK
- NumPy
- Matplotlib
- Streamlit
- JSON
- Pickle

---

# 📂 Project Structure

```
MailMate/
│
├── chatbot.py
├── email_chatbot.ipynb
├── intents.json
├── chatbot_model.keras
├── words.pkl
├── classes.pkl
├── README.md
├── requirements.txt
└── .gitignore
```

---

# ✨ Features

- AI-powered Email Assistant
- Natural Language Processing (NLP)
- Deep Learning Intent Classification
- Interactive Streamlit Web Application
- User-Friendly Interface
- Supports Multiple Email Categories
- Answers Email-related Questions
- Easy to Customize by Updating Dataset

---

# 📧 Supported Topics

The chatbot can answer questions related to:

- Greetings
- Email Format
- Subject Line
- Salutation
- Email Body
- Closing Line
- Signature
- Date in Email
- Leave Emails
- Job Application Emails
- Internship Emails
- Complaint Emails
- Apology Emails
- Thank You Emails
- Scholarship Emails
- Meeting Request Emails
- Resignation Emails
- Offer Acceptance
- Follow-up Emails
- General Email Writing Tips

---

# 🧠 Machine Learning Workflow

1. Load Dataset (`intents.json`)
2. Data Preprocessing
3. Tokenization
4. Lemmatization
5. Vocabulary Creation
6. Bag of Words
7. Prepare Training Data
8. Build Neural Network
9. Train the Model
10. Save Model
11. Deploy using Streamlit

---

# 📊 Model Architecture

- Input Layer
- Dense Layer (ReLU)
- Dropout Layer
- Dense Layer (ReLU)
- Dropout Layer
- Output Layer (Softmax)

### Optimizer

- SGD (Stochastic Gradient Descent)

### Loss Function

- Categorical Crossentropy

---

# 📦 Required Libraries

Install all required libraries using:

```bash
pip install streamlit tensorflow nltk numpy matplotlib scikit-learn
```

---

# ▶️ How to Run the Project

### Step 1

Clone or download the repository.

### Step 2

Open the project folder in VS Code.

### Step 3

Install all required libraries.

```bash
pip install streamlit tensorflow nltk numpy matplotlib scikit-learn
```

### Step 4

Run the training notebook.

```
Email_Assistant.ipynb
```

This generates:

- chatbot_model.keras
- words.pkl
- classes.pkl

### Step 5

Run the chatbot.

```bash
py -3.11 -m streamlit run chatbot.py
```

---

# 💬 Example Questions

- What is an email?
- What is a subject line?
- What is a salutation?
- Explain email body.
- What is a signature?
- Is date mandatory in email?
- How do I write a leave email?
- How do I write a job application email?
- Explain internship email.
- What is a complaint email?

---

# 🚀 Future Enhancements

- Email Generation
- Voice Input
- Text-to-Speech
- Chat History
- Dark Mode
- User Authentication
- Attachment Support
- AI-generated Professional Emails
- Integration with Large Language Models (LLMs)

---

# 🎓 Learning Outcomes

This project helped in learning:

- Natural Language Processing (NLP)
- Tokenization
- Lemmatization
- Deep Learning
- Neural Networks
- TensorFlow
- Streamlit
- Intent Classification
- Chatbot Development
- AI Application Deployment

---

# 👩‍💻 Developed By

**Juveriya Fatima**

B.E. Computer Science & Data Science

Lord's Institute of Engineering and Technology

---

# 📜 License

This project is developed for educational purposes.
