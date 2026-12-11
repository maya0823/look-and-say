#!/usr/bin/env python3
"""Generate the look-and-say sequence."""

import argparse


def next_term(term: str) -> str:
    """Return the next term in the look-and-say sequence."""
    if not term:
        return ""
    result = []
    i = 0
    while i < len(term):
        count = 1
        while i + 1 < len(term) and term[i] == term[i + 1]:
            count += 1
            i += 1
        result.append(f"{count}{term[i]}")
        i += 1
    return "".join(result)


def generate_sequence(start: str, terms: int) -> list[str]:
    """Generate a list of terms starting from the given string."""
    sequence = [start]
    current = start
    for _ in range(terms - 1):
        current = next_term(current)
        sequence.append(current)
    return sequence


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate the look-and-say sequence."
    )
    parser.add_argument(
        "--start",
        default="1",
        help="Starting term (default: 1)",
    )
    parser.add_argument(
        "--terms",
        type=int,
        default=10,
        help="Number of terms to generate (default: 10)",
    )
    parser.add_argument(
        "--lengths-only",
        action="store_true",
        help="Print only the length of each term",
    )
    args = parser.parse_args()

    if args.terms < 1:
        raise SystemExit("Number of terms must be at least 1")

    sequence = generate_sequence(args.start, args.terms)

    for i, term in enumerate(sequence, start=1):
        if args.lengths_only:
            print(f"{i}: {len(term)}")
        else:
            print(f"{i}: {term}")


if __name__ == "__main__":
    main()
