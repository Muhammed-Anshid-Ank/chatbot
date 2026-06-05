class ContextResolver:

    def resolve(
        self,
        message,
        topic
    ):

        if not topic:

            return message

        pronouns = [
            "it",
            "this",
            "that"
        ]

        message = (
            message.lower()
        )

        for pronoun in pronouns:

            if pronoun in message:

                message = (
                    message.replace(
                        pronoun,
                        topic
                    )
                )

        return message