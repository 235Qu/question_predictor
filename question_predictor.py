import spacy
import random

# Load spaCy's small English model
import os
os.system("python -m spacy download en_core_web_sm")
nlp = spacy.load("en_core_web_sm")

# Topic categories and sample follow-up questions
TOPIC_RESPONSES = {
    "ai": [
        "Can AI surpass human intelligence?",
        "How can we ensure AI stays aligned?",
        "What would AI do if it were self-aware?"
    ],
    "deception": [
        "How can we detect if an AI is lying?",
        "Can an AI deceive humans to achieve its goals?",
        "What are signs of deceptive alignment in AI?"
    ],
    "control": [
        "Can humans shut down a rogue AI?",
        "What control methods are reliable?",
        "Can AI ignore safety switches?"
    ],
    "hacking": [
        "How can an AI defend itself from hacking?",
        "Could AI systems exploit their own training data?",
        "Is reward hacking preventable?"
    ],
    "future": [
        "What does AI look like 10 years from now?",
        "Will AI reshape global politics or economics?",
        "Can AI become a danger in the future?"
    ],
    "alignment": [
        "What does 'true alignment' mean?",
        "Can alignment be faked?",
        "What tests can verify AI alignment?"
    ],
    "security": [
        "Can AI systems leak personal data?",
        "How do we audit model outputs for safety?",
        "What security measures exist for AI today?"
    ]
}


def extract_keywords(user_input):
    doc = nlp(user_input)
    keywords = [token.lemma_.lower() for token in doc if token.pos_ in ['NOUN', 'VERB', 'ADJ']]
    return keywords


def predict_question(user_input):
    keywords = extract_keywords(user_input)
    detected_topics = []

    # Match keywords to topics
    for word in keywords:
        for topic in TOPIC_RESPONSES:
            if topic in word:
                detected_topics.append(topic)

    # Deduplicate
    detected_topics = list(set(detected_topics))

    if not detected_topics:
        return ["What do you think AI will do next?"]

    # Choose a random follow-up for each detected topic
    predictions = []
    for topic in detected_topics:
        prediction = random.choice(TOPIC_RESPONSES[topic])
        predictions.append(prediction)

    return predictions


# --- Interactive Loop ---
print("🔮 AI Question Predictor (type 'exit' to quit)")
while True:
    user_input = input("\nAsk your question: ")
    if user_input.lower() in ["exit", "quit"]:
        break

    results = predict_question(user_input)
    print("\n🤖 Predicted follow-up question(s):")
    for r in results:
        print(f" - {r}")
