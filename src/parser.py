from typing import Any, Literal, TypeVar

from pydantic import (
    BaseModel, TypeAdapter, ValidationError, field_validator
)


ModelType = TypeVar('ModelType', bound=BaseModel)


class _TypeSpec(BaseModel):
    """
    Base model for parameters or return values
    from the function definitions
    """
    type: Literal["number", "integer", "string", "boolean", "null"]

    @field_validator('type', mode="before")
    @classmethod
    def unsupported(cls, value: Any) -> Any:
        """ JSON types not supported for this project (maybe) """
        if value in ["array", "object"]:
            raise ValueError(f"unsupported parameter type '{value}'")
        return value


class Prompt(BaseModel):
    """Base model for the function calls"""
    prompt: str


class FunctionDef(BaseModel):
    """Base model for the function definitions"""
    name: str
    description: str
    parameters: dict[str, _TypeSpec]
    returns: _TypeSpec


def _load_json(path: str) -> list[dict[str, Any]]:
    """Read a JSON file that must contain a list of objects."""
    adapter: TypeAdapter = TypeAdapter(list[dict[str, Any]])
    try:
        with open(path, encoding="utf-8") as f:
            return adapter.validate_json(f.read())
    except OSError as err:
        raise ValueError(f"Error opening '{path}': {err}") from err
    except UnicodeDecodeError as err:
        raise ValueError(f"Error decoding '{path}': {err}") from err
    except ValidationError as errs:
        e = errs.errors()[0]
        raise ValueError(f"Error validating '{path}': {e['msg']}") from errs


def _validate(
        data: list[dict[str, Any]], model: type[ModelType], path: str
) -> list[ModelType]:
    """Ensures that the given data is valid according to the subject"""
    if not data:
        raise ValueError(f"Error 'Malformed input': empty data in '{path}'")
    error_msg: list[str] = []
    validated: list[ModelType] = []
    for i, item in enumerate(data, start=1):
        try:
            validated.append(model.model_validate(item))
        except ValidationError as err:
            for e in err.errors():
                loc = " ".join(str(part) for part in e["loc"])
                error_msg.append(f"{i}: {loc} {e['msg']}\n"
                                 f"Input given '{e['input']}'")
    if error_msg:
        err_msg: str = "\n".join(error_msg)
        raise ValueError(f"Error 'Malformed input' in {path} -\n{err_msg}")
    return validated


def check_files(
        f_call_path: str, f_def_path: str
) -> tuple[list[Prompt], list[Functiondef]]:
    """Entry point for checking if the given files are valid"""
    func_call_json = _load_json(f_call_path)
    func_def_json = _load_json(f_def_path)
    return (_validate(func_call_json, Prompt, f_call_path),
            _validate(func_def_json, Functiondef, f_def_path))

# # delete this later
# def testing_parser() -> int:
#     print("Testing JSON files with right inputs")
#     try:
#         check_files(
#             "data/input/function_calling_tests.json",
#             "data/input/functions_definition.json"
#         )
#     except Exception as err:
#         print(err)
#         print("This error shouldn't print (something wrong with the parser)")
#         return sys.exit(0)
#
#     print("working")
#     print("Testing malformed JSON files")
#     try:
#         check_files(
#             "data/test_input/wrong_func_call.json",
#             "data/test_input/wrong_func_def.json"
#         )
#     except ValueError as err:
#         print("Something happened:", err)
#         return sys.exit(1)
#     print("Something wrong with the parser (didn't catch error)")
#     return sys.exit(0)
#
# if __name__ == "__main__":
#     testing_parser()
