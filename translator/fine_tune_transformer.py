import pandas as pd

from datasets import Dataset
from sklearn.model_selection import train_test_split
from transformers import (
    MarianMTModel,
    MarianTokenizer,    
    Seq2SeqTrainingArguments,
    Seq2SeqTrainer,
)

MODEL_NAME = "Helsinki-NLP/opus-mt-en-de"

