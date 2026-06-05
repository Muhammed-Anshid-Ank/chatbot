from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.metrics.pairwise import (
    cosine_similarity
)


class RetrievalBot:

    def __init__(
        self,
        knowledge
    ):

        self.reload(
            knowledge
        )

    def reload(
        self,
        knowledge
    ):

        self.knowledge = knowledge

        self.questions = [
            row[1]
            for row in knowledge
        ]

        self.vectorizer = (
            TfidfVectorizer(
                stop_words="english",
                ngram_range=(1, 2)
            )
        )

        self.question_vectors = (
            self.vectorizer.fit_transform(
                self.questions
            )
        )

    def search(
        self,
        query
    ):

        user_vector = (
            self.vectorizer.transform(
                [query]
            )
        )

        similarities = (
            cosine_similarity(
                user_vector,
                self.question_vectors
            )
        )

        best_idx = (
            similarities.argmax()
        )

        confidence = (
            similarities[0][best_idx]
        )

        if confidence < 0.30:

            return None

        topic = (
            self.knowledge[
                best_idx
            ][0]
        )

        question = (
            self.knowledge[
                best_idx
            ][1]
        )

        answer = (
            self.knowledge[
                best_idx
            ][2]
        )

        return {

            "topic":
                topic,

            "question":
                question,

            "answer":
                answer,

            "confidence":
                confidence
        }