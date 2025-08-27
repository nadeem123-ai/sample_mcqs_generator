import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

# Read the input file
with open("input/sample.txt", "r", encoding="utf-8") as f:
    text = f.read()

print("📄 Text loaded successfully:")
print(text)

# Apply spaCy NLP processing
doc = nlp(text)

# Extract noun phrases (important chunks of text)
noun_phrases = set(chunk.text.lower() for chunk in doc.noun_chunks)

print("\n🔑 Extracted Noun Phrases:")
for phrase in noun_phrases:
    print("-", phrase)

import random

def generate_mcqs(text, noun_phrases):
    questions = []
    used_terms = []

    # Split the text into sentences
    sentences = text.split(".")

    for phrase in noun_phrases:
        for sentence in sentences:
            if phrase in sentence.lower() and len(phrase.split()) > 1:
                question_text = sentence.replace(phrase, "_____")
                if len(question_text.strip()) < 10:
                    continue

                # Generate options (1 correct + 3 random)
                correct = phrase.strip().capitalize()
                distractors = random.sample(
                    [p.capitalize() for p in noun_phrases if p != phrase and len(p) > 3],
                    k=3
                )

                options = distractors + [correct]
                random.shuffle(options)

                questions.append({
                    "question": question_text.strip() + "?",
                    "options": options,
                    "answer": correct
                })

                used_terms.append(phrase)
                break  # Move to next phrase after generating 1 question

    return questions


mcqs = generate_mcqs(text, noun_phrases)

print("\n📚 Generated MCQs:\n")
for i, q in enumerate(mcqs):
    print(f"Q{i+1}: {q['question']}")
    for opt in q['options']:
        print(f"   - {opt}")
    print(f"✅ Correct Answer: {q['answer']}\n")


import pandas as pd
import os

# Make sure the output folder exists
os.makedirs("output", exist_ok=True)

# Convert MCQs into a DataFrame
df = pd.DataFrame(mcqs)

# Save to CSV
output_path = "output/generated_mcqs.csv"
df.to_csv(output_path, index=False)

print(f"\n✅ MCQs exported successfully to: {output_path}")
