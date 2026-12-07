import sys
from .parser import check_files, FunctionDef, Prompt
from argparse import ArgumentParser

def main() -> int:
    try:
        prompt, f_def = check_files()
    except ValueError as e:
        print(e)
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    sys.exit(main())