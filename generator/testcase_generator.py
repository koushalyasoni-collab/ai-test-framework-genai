import json
from llm.llm_client import generate_testcases
from llm.prompt_builder import build_login_prompt
from llm.validator import validate_testcases

OUTPUT_FILE = "data/testcases.json"


def generate_and_save():
    prompt = build_login_prompt()
    raw = generate_testcases(prompt)
    validated = validate_testcases(raw)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(validated, f, indent=4)

    print("✅ Test cases generated and saved!")


if __name__ == "__main__":
    generate_and_save()