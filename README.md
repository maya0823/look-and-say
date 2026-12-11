# look-and-say

The look-and-say sequence starts with a seed like 1. Each next term is formed by reading the previous term aloud: count consecutive identical digits and say the count then the digit. This tool generates the sequence and shows either the terms or just their lengths.

You can learn how a simple local rule produces exponential growth in string length. The classic starting point 1 leads to a known growth constant around 1.303577. You also see basic string processing and command-line argument handling in pure Python.

Early versions often mixed up the scan direction or forgot to advance the index after a run. That produced wrong counts or infinite loops. Testing short prefixes against known values caught those quickly.

## How to run

Requires Python 3.7 or later. No external packages.

```
python look_and_say.py
```

Options:

```
python look_and_say.py --terms 15
python look_and_say.py --start 22 --terms 8
python look_and_say.py --lengths-only --terms 20
```

The first command prints the first 10 terms starting from 1. Use --lengths-only when terms get long.

## Notes

The sequence is also called the Conway sequence. Different starting digits produce different families, some of which eventually reach the same growth rate.

## License

MIT
