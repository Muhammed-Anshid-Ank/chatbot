🚀 Built a Simple Offline Chat AI from Scratch

As part of my AI and NLP learning journey, I built a basic conversational chatbot in Python.

### Features

- Intent Detection (Greetings, Thanks, Goodbye, etc.)
- Knowledge Retrieval System
- TF-IDF Vectorization
- Cosine Similarity Search
- JSON-based Knowledge Base


### Tech Stack

* Python
* scikit-learn
* JSON
* TF-IDF (Term Frequency – Inverse Document Frequency)
* Cosine Similarity
* Basic NLP Preprocessing

### How It Works

1. User enters a question.
2. The chatbot preprocesses the text.
3. TF-IDF converts questions into numerical vectors.
4. Cosine similarity compares the user's question with stored knowledge.
5. The most relevant answer is returned.

Example:

User: "Do you know Python?"

Bot: "Python is a high-level programming language."

### Current Limitations

* Does not understand context across multiple messages.
* Relies on predefined knowledge.
* Uses keyword-based similarity rather than semantic understanding.
* Cannot generate new responses like modern LLMs.
* Performance depends on the quality of stored Q&A pairs.
