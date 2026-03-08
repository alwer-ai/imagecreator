class ModelLoader:

    def __init__(self):
        self.model = None

    def load(self):
        print("AI model loaded")
        self.model = "dummy_model"

    def get_model(self):
        return self.model