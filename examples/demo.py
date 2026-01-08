import ollama
from pathlib import Path


MODEL_NAME = "gemma3-tr"
PROMPT_FILE = Path("../prompts/thinking_humanlike.txt")


def load_system_prompt() -> str:

    return PROMPT_FILE.read_text(encoding="utf-8")



def generate_response(question: str) -> str:

    system_prompt = load_system_prompt()

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
        options={
            "temperature": 0.15,
            "num_predict": 512,
        },
    )

    return response["message"]["content"]


def run_example():

    question = """
Türkiye Cumhuriyeti hangi yılda kurulmuştur?

A) 1919
B) 1920
C) 1923
D) 1927
"""

    output = generate_response(question)

    print("=== MODEL OUTPUT ===")
    print(output)
    print("====================")

# -----------------------------
# ENTRY POINT
# -----------------------------
if __name__ == "__main__":
    run_example()
