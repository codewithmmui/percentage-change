"""Percentage Change."""
import argparse

def calculate(old, new):
    return round((float(new) - float(old)) / float(old) * 100, 2)

def main():
    parser = argparse.ArgumentParser(description="Percentage Change")
    parser.add_argument("old")
    parser.add_argument("new")
    values = vars(parser.parse_args())
    print(calculate(**values))

if __name__ == "__main__":
    main()
