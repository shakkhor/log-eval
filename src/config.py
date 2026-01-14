import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    # This variable will let you toggle models for your Day 8 "Head-to-Head"
    ACTIVE_MODEL = os.getenv("ACTIVE_MODEL_NAME", "gpt-4o")

    # Data Paths
    LOG_DATA_PATH = "../data/hdfs_sample.log"
    LABEL_DATA_PATH = "../data/labels.csv"