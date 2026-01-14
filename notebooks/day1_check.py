import pandas as pd
from src.config import Config


def check_setup():
    print("--- Day 1 Setup Check ---")

    # 1. Check Data
    try:
        logs = pd.read_csv('../data/hdfs_sample.log', sep=' ', header=None, on_bad_lines='skip')
        print(f"✅ Data Loaded: {len(logs)} log lines found.")
    except Exception as e:
        print(f"❌ Data Error: {e}")

    # 2. Check Keys
    keys = {
        "OpenAI": Config.OPENAI_API_KEY,
        "Claude": Config.ANTHROPIC_API_KEY,
        "Gemini": Config.GEMINI_API_KEY
    }

    for name, key in keys.items():
        status = "✅ Found" if key and len(key) > 5 else "⚠️ Missing"
        print(f"{status}: {name} API Key")


if __name__ == "__main__":
    check_setup()