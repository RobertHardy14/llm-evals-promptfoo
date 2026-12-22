import pytest
from jsonschema import validate
from pathlib import Path
import yaml

CONFIG_PATH = Path(__file__).resolve().parent.parent / "promptfooconfig.codex.yaml"

with open(CONFIG_PATH, encoding="utf-8") as f:
    CONFIG = yaml.safe_load(f)

def test_contract(): 
    Schema = {
        "type": "object",
        "properties": {
            "prompts": {"type": "array"},
            "providers": {"type": "array"},
            "tests": {"type": "array"},
        },
        "required": ["prompts", "providers", "tests"],
        "additionalProperties": True
    }
    validate(CONFIG, Schema)

@pytest.mark.parametrize("caso", CONFIG["tests"])
def test_tests(caso):
    assert caso["description"].strip(), "description must not be empty"
    # assert "user_input" in caso["vars"], "user_input must be in vars" and caso["vars"]["user_input"].strip()
    assert "user_input" in caso["vars"], "user_input must be in vars"
    assert caso["vars"]["user_input"].strip(), "user_input must not be empty"
    assert len(caso["assert"]) > 0, "assert must not be empty" 
    for assertion in caso["assert"]:
        assert "type" in assertion, "type must be in assertion"
        assert "value" in assertion, "value must be in assertion"