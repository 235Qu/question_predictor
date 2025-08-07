# Question Predictor – NLP-based Smart Question Generator
 A Python-based AI tool that predicts possible follow-up questions using Natural Language Processing. Ideal for chatbot enhancement, FAQ builders, and intelligent tutoring systems.

---

## About the Project

The **Question Predictor** is designed to anticipate what a user might ask next. By analyzing the structure and intent of a given question, it generates meaningful follow-ups. This is especially useful in:
- Chatbots
- Customer support automation
- Learning assistants
- Interview simulation tools

---

## Features

-  Natural Language Processing (via spaCy)
-  Follow-up question generation
-  Supports custom logic for inference
-  Command-line interface for quick testing
-  Easy to extend with new models or datasets

---

## Demo

```bash
$ python question_predictor.py
```
**Example:**

**Input:**  
`"What is machine learning?"`

**Output:**  
- "How does machine learning work?"  
- "What are the types of machine learning?"  
- "Why is machine learning important?"

---

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/your-username/question-predictor.git
cd question-predictor
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Download English model for spaCy**
```bash
python -m spacy download en_core_web_sm
```
Run the file:
```bash
python question_predictor.py
```

---

## Technologies Used

- **Python 3.10+**
- **spaCy** – for linguistic analysis
- **Rule-based logic** – can be extended with ML models like transformers or BERT

---

## Project Structure

```
question-predictor/
├── question_predictor.py
├── README.md
├── requirements.txt
```

---
---

## Author

Created with by **Ajay Singh**
---

