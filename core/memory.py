class Memory:

    def __init__(self):

        self.history = []

        self.current_topic = None

    def add_history(
        self,
        user,
        bot
    ):

        self.history.append(
            {
                "user": user,
                "bot": bot
            }
        )

    def set_topic(
        self,
        topic
    ):

        self.current_topic = topic

    def get_topic(self):

        return self.current_topic