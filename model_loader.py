from sentence_transformers import SentenceTransformer
from config import MODEL_NAME

class ModelLoader:

    def __init__(self):

        self.model = SentenceTransformer(MODEL_NAME)

    def encode(self, texts):

        return self.model.encode(texts)