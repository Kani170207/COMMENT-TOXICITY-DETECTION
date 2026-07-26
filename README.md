# 🛡️ Comment Toxicity Detection using Deep Learning

An AI-powered web application that detects whether a comment is **Toxic** or **Non-Toxic** using Natural Language Processing (NLP) and a Deep Learning LSTM model. The application provides real-time predictions through an interactive Streamlit interface.

---

## 📌 Features

- 🔍 Detects toxic and non-toxic comments
- 🧹 Text preprocessing and cleaning
- 🧠 LSTM-based Deep Learning model
- 📊 Tokenization and sequence padding
- ⚡ Real-time predictions with Streamlit
- 💻 Simple and user-friendly interface

---

## 🛠️ Tech Stack

- Python
- TensorFlow / Keras
- Streamlit
- NumPy
- Pandas
- Scikit-learn
- Pickle

---

## 📂 Project Structure

```
comment-toxicity-project/
│
├── app.py
├── requirements.txt
├── data/
├── models/
│   ├── toxicity_model.keras
│   └── tokenizer.pkl
├── notebooks/
├── src/
│   ├── preprocess.py
│   └── predict.py
└── README.md
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/comment-toxicity-project.git
```

Navigate to the project directory:

```bash
cd comment-toxicity-project
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 🧠 Model Architecture

- Text Cleaning
- Tokenization
- Sequence Padding
- Embedding Layer
- LSTM Layer
- Dropout Layer
- Dense Output Layer (Sigmoid)

---

## 📊 Dataset

The model was trained on a labeled dataset containing toxic and non-toxic comments for binary text classification.

---

## 📈 Future Improvements

- Multi-label toxicity classification
- Confidence score visualization
- Support for multiple languages
- Explainable AI using LIME/SHAP
- Model deployment on Streamlit Cloud

---

## 👨‍💻 Author

**Kanish V**

Aspiring Data Scientist | AI/ML Enthusiast | Python Developer

---

## ⭐ If you found this project useful, consider giving it a star!
