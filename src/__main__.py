from sys import exit, stderr
from argparse import ArgumentParser, Namespace, ArgumentDefaultsHelpFormatter

from .generator import generate
from .parser import check_files

def _parse_args() -> Namespace:
    """Grab the arguments passed from the command line"""
    parser: ArgumentParser = ArgumentParser(
        description="Translate natural-language prompts into function calls "
            "using an LLM with constrained decoding.",
        formatter_class=ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        "--input",
        "-i",
        default="data/input/function_calling_tests.json",
        metavar="<input_file.json>",
        help="JSON file for the prompts"
    )
    parser.add_argument(
        "--functions_definition",
        "-d",
        default="data/input/functions_definition.json",
        metavar="<functions_definition.json>",
        help="JSON file for the function definitions"
    )
    parser.add_argument(
        "--output",
        "-o",
        default="data/output/function_calling_results.json",
        metavar="<output_file.json>",
        help="where to write JSON results"
    )
    return parser.parse_args()


def main() -> int:
    """Entry point for running the program"""
    try:
        args = _parse_args()
        prompt, func_def = check_files(args.input, args.functions_definition)
        generate(prompt, func_def)
    except ValueError as e:
        print(e, file=stderr)
        return 1
    except Exception as e:
        print(e, file=stderr)
        return 1
    return 0


if __name__ == "__main__":
    exit(main())
