import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="llm_from_sratch CLI")
    parser.add_argument("--hello", action="store_true", help="Print a greeting")
    args = parser.parse_args()

    if args.hello:
        print("Hello from llm_from_sratch!")
    else:
        print("llm_from_sratch CLI. Use --hello to print a greeting.")








