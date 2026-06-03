import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class RetrievalBot:

    def __init__(self, knowledge_file):

        with open(knowledge_file) as f:
            self.knowledge = json.load(f)

        self.questions = list(
            self.knowledge.keys()
        )

        self.vectorizer = TfidfVectorizer()

        self.question_vectors = (
            self.vectorizer.fit_transform(
                self.questions
            )
        )

    def get_response(self, user_input):

        user_vector = (
            self.vectorizer.transform(
                [user_input]
            )
        )

        similarities = cosine_similarity(
            user_vector,
            self.question_vectors
        )

        best_match_index = similarities.argmax()

        confidence = similarities[
            0,
            best_match_index
        ]

        if confidence < 0.2:
            return None

        best_question = (
            self.questions[
                best_match_index
            ]
        )

        return self.knowledge[
            best_question
        ]