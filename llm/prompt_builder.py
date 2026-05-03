def build_login_prompt():
    return """
    Generate test cases in JSON format for a login page.

    Fields:
    test_id, scenario, username, password, expected_result, priority

    Include:
    - positive
    - negative
    - edge cases
    - security cases

    Return ONLY JSON array.
    """