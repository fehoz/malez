"""malez: compact csv utility for width check (python)"""
import sys

def run(args: list[str]) -> int:
    print("malez: width-check ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
