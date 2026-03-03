# Curry-Howard: Code as Proof

This project includes an executable proof sketch in:

- `proofs/curry_howard.py`

Core idea:

- proposition = type
- proof = total function of that type
- proof checking = type checking

## Mapping

- `identity(x: A) -> A`
  - proposition: `A -> A`

- `compose(g, f)`
  - proposition: `(B -> C) -> (A -> B) -> (A -> C)`

- `and_intro(a, b)`
  - proposition: `A -> B -> A x B`

- `and_elim_left`, `and_elim_right`
  - proposition: `A x B -> A` and `A x B -> B`

- `or_intro_left`, `or_intro_right`
  - proposition: `A -> A + B` and `B -> A + B`

- `or_elim(either, on_left, on_right)`
  - proposition: `(A + B, A -> C, B -> C) -> C`

- `double_neg_intro(a)`
  - proposition: `A -> not(not(A))`

- `contrapositive(f)`
  - proposition: `(A -> B) -> (not(B) -> not(A))`

## Limits

This follows intuitionistic logic. Some classical principles (for example excluded middle `A or not A`) are not constructively derivable in pure Curry-Howard style without extra axioms.

## Run the proof tests

```bash
.venv/bin/pytest tests/test_curry_howard.py
```
