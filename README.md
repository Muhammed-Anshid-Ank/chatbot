# Chat AI From Scratch - Version 2

A simple conversational AI chatbot built in Python without using external AI APIs.

This project is part of my journey to understand how chatbots work internally by implementing the core concepts from scratch, including retrieval-based responses, conversation memory, context handling, and dynamic learning.

## Features

- TF-IDF based question retrieval
- Cosine similarity matching
- SQLite knowledge base
- Conversation memory
- Topic tracking
- Context-aware responses
- Dynamic learning during chat sessions
- Modular project structure

## Tech Stack

- Python
- SQLite
- scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- Object-Oriented Programming (OOP)

## Project Structure

├── chatbot.py
├── setup_db.py
├── requirements.txt
│
├── data/
│   └── knowledge.db
│
└── core/
    ├── database.py
    ├── retrieval.py
    ├── memory.py
    └── context.py
```

## How It Works

1. User enters a question.
2. Context resolver updates the query using the current conversation topic.
3. TF-IDF converts stored questions and the user query into vectors.
4. Cosine similarity finds the closest matching question.
5. The chatbot returns the corresponding answer.
6. If no answer is found, the chatbot can learn new information and store it in SQLite.


## Current Limitations

- Uses TF-IDF instead of semantic understanding
- Limited context tracking
- Single-topic conversation memory
- No web interface yet
- No deep language understanding


Built for learning and understanding the fundamentals behind conversational AI systems.