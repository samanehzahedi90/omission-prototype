# Does de-identification change what an omission detector finds?

A small prototype with **invented stories only**. No real accounts or survivor testimony are used or needed.

## The idea

Narratives of gender-based violence are often de-identified (names removed or masked) before they are analysed. If the next step is to detect what is *missing* from an account, the de-identification itself can change the result: removing a person can break a chain of events and make a complete story look incomplete.

## The prototype

Each story is a directed graph. Nodes are people and institutions; an arrow means "told", "called", "referred" or "replied". The detector asks one question: is there a path from the Survivor to a Response? If not, it flags a *possible* omission for a human to review.

Two invented stories are tested:

- **A:** the institution replied (nothing is missing).
- **B:** the institution never replied (something really is missing).

Four policies are applied to the friend "Sara" (an invented name): `original` (no change), `remove`, `mask` (replace by a tag) and `generalize` (replace by "a friend").

## Result

```
Story                            Policy      Nodes  Flags omission  Verdict
--------------------------------------------------------------------------------
A: institution replied           original    5      False           correct
A: institution replied           remove      4      True            FALSE omission
A: institution replied           mask        5      False           correct
A: institution replied           generalize  5      False           correct
B: institution never replied     original    4      True            correct
B: institution never replied     remove      3      True            correct
B: institution never replied     mask        4      True            correct
B: institution never replied     generalize  4      True            correct
```

Removing the friend breaks the path, so the detector reports a missing response although the information was removed, not absent. Masking or generalizing keeps the path.

## Files

- `omission_prototype.py`: the whole prototype, with comments on every step.

## How to run

You need Python 3 and `networkx` (`pip install networkx`), then:

```
python3 omission_prototype.py
```

## Limits

This is a toy example on two invented stories, written to illustrate one effect. It does not measure anything at scale, does not use real data, and treats the list of "expected" elements as an assumption. Any real use would define these with survivors and the organisations that support them, and would treat the output as questions for people, not findings.

## Author

Samaneh Zahedipour
