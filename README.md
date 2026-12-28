# Judge agreement audit

Find disputed verdicts that a majority score can hide.

## How it works

The scanner reads JSON reports, checks positive and negative vote counts and prints the reasoning behind each disagreement.

## Run the example

Use Python 3.10 or newer. All inputs are fictional. No additional packages or credentials are required.

~~~sh
python3 votes.py examples/consistent
python3 votes.py examples/split
~~~

## Expected result

The consistent example exits with 0. The split example prints a two-to-one disagreement and exits with 1. An empty directory returns 2.

## Scope

The scanner reports disagreement. A reviewer still needs to determine which judgment is supported.
