class StonicBrain:
    def __init__(self):
        self.name = "STONIC AI"
        self.status = "Ready"

    def get_status(self):
        return {
            "assistant": self.name,
            "status": self.status,
            "message": "Stonic AI Brain is ready!"
        }

    def respond(self, message):
        message = message.strip()

        if not message:
            return "सर, कृपया कुछ लिखिए।"

        return f"आपने कहा: {message}"


brain = StonicBrain()