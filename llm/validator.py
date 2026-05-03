from pydantic import BaseModel

class TestCase(BaseModel):
    test_id: str
    scenario: str
    username: str
    password: str
    expected_result: str
    priority: str


def validate_testcases(testcases):
    validated = []
    for tc in testcases:
        validated.append(TestCase(**tc).dict())
    return validated