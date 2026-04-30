import numpy as np
from tensorflow.keras.preprocessing.text import Tokenizer

docs = [
    "Artificial intelligence is the future",
    "I love machine learning and deep learning",
    "India is growing rapidly in technology",
    "AI models are trained on large datasets",
    "Transformers are powerful neural networks",
    "Data science and AI go hand in hand",
    "OpenAI builds advanced language models",
    "Learning Python is important for AI",
    "Deep learning requires GPUs for training",
    "AI AI AI will change the world"
]


tokenizer = Tokenizer(oov_token="<nothing>")

tokenizer.fit_on_texts(docs)

