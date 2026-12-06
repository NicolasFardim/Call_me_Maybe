import sys
from typing import Any

from pydantic import BaseModel, TypeAdapter, ValidationError


class Prompt(BaseModel):
    prompt: str


class FunctionDef(BaseModel):
    name: str
    description: str
    parameters: dict[str, dict[str, str]]
    returns: dict[str, str]


def load_json(path: str) -> list[dict[str, Any]]:
    """Read a JSON file that must contain a list of objects."""
    adapter: TypeAdapter = TypeAdapter(list[dict[str, Any]])
    try:
        with open(path, encoding="utf-8") as f:
            return adapter.validate_json(f.read())
    except OSError as e:
        raise ValueError(f"Error opening '{path}': {e}") from e
    except ValidationError as err:
        e = err.errors()[0]
        raise ValueError(f"Error validating '{path}': {e['msg']}") from err


def validate(data: list[dict[str, Any]], model: type[BaseModel], path: str) -> None:
    """Ensures that the given data is valid according to the subject"""
    if not data:
        raise ValueError(f"Error 'Malformed input': empty data in '{path}'")
    error_msg: list[str] = []
    for item in data:
        try:
            model.model_validate(item)
        except ValidationError as err:
            for e in err.errors():
                loc = " ".join(str(part) for part in e["loc"])
                error_msg.append(f"{loc}: {e['msg']}")
    if error_msg:
        err_msg: str = "\n".join(error_msg)
        raise ValueError(f"Error 'Malformed input' in {path} -\n{err_msg}")


def check_files(f_call_path: str, f_def_path: str) -> None:
    """Entry point for checking if the given files are valid"""
    func_call_json = load_json(f_call_path)
    func_def_json = load_json(f_def_path)
    validate(func_call_json, Prompt, f_call_path)
    validate(func_def_json, FunctionDef, f_def_path)


# delete this later
def testing_parser() -> int:
    try:
        check_files(
            "data/input/function_calling_tests.json",
            "data/input/functions_definition.json"
        )
    except Exception as err:
        print(err)
        return sys.exit(1)
    print("working")
    return sys.exit(0)

if __name__ == "__main__":
    testing_parser()