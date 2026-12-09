from sys import exit, stderr
from argparse import ArgumentParser, Namespace, ArgumentDefaultsHelpFormatter

from .parser import check_files


def _parse_args() -> Namespace:
    """Grab the arguments passed from the command line"""
    parser: ArgumentParser = ArgumentParser(
        description="receive and parse arguments from the command line "
                    "(must be entire paths!)",
        formatter_class=ArgumentDefaultsHelpFormatter
    )
    parser.add_argument(
        "--input",
        "-i",
        default="data/input/function_calling_tests.json",
        metavar="<input_file.json>",
        help="File for the prompts (usually at data/input/)"
    )
    parser.add_argument(
        "--functions_definition",
        "-d",
        default="data/input/functions_definition.json",
        metavar="<functions_definition.json>",
        help="File for the function definitions (usually at data/input/)"
    )
    parser.add_argument(
        "--output",
        "-o",
        default="data/output/function_calling_results.json",
        metavar="<output_file.json>",
        help="File for the output "
             "(default: data/output/output.json)"
    )
    return parser.parse_args()


def main() -> int:
    """Entry point for running the program"""
    try:
        args = _parse_args()
        prompt, func_def = check_files(args.input, args.functions_definition)
    except ValueError as e:
        print(e, file=stderr)
        return 1
    except Exception as e:
        print(e, file=stderr)
        return 1
    return 0


if __name__ == "__main__":
    exit(main())
