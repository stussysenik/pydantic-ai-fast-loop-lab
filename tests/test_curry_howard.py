from typing import Never

import pytest

from proofs.curry_howard import (
    Left,
    Right,
    and_elim_left,
    and_elim_right,
    and_intro,
    compose,
    contrapositive,
    curry,
    double_neg_intro,
    identity,
    or_elim,
    or_intro_left,
    or_intro_right,
    uncurry,
)


class Explosion(Exception):
    pass


def test_identity_is_a_to_a() -> None:
    assert identity("proof") == "proof"


def test_compose_proves_implication_composition() -> None:
    def f(x: int) -> int:
        return x + 1

    def g(y: int) -> int:
        return y * 2

    h = compose(g, f)
    assert h(3) == 8


def test_and_intro_and_elim() -> None:
    pair = and_intro("left", 42)
    assert and_elim_left(pair) == "left"
    assert and_elim_right(pair) == 42


def test_or_intro_and_elim() -> None:
    left = or_intro_left("A")
    right = or_intro_right(7)

    def to_len(s: str) -> int:
        return len(s)

    def plus_ten(n: int) -> int:
        return n + 10

    assert or_elim(left, to_len, plus_ten) == 1
    assert or_elim(right, to_len, plus_ten) == 17
    assert isinstance(left, Left)
    assert isinstance(right, Right)


def test_curry_uncurry_isomorphism() -> None:
    def add_pair(pair: tuple[int, int]) -> int:
        return pair[0] + pair[1]

    curried = curry(add_pair)
    uncurried = uncurry(curried)
    assert curried(2)(5) == 7
    assert uncurried((2, 5)) == 7


def test_double_neg_intro() -> None:
    def not_five(_: int) -> Never:
        raise Explosion("negation consumed the witness")

    proof = double_neg_intro(5)
    with pytest.raises(Explosion):
        proof(not_five)


def test_contrapositive() -> None:
    def to_text(x: int) -> str:
        return f"v={x}"

    def not_text(_: str) -> Never:
        raise Explosion("contradiction")

    not_int = contrapositive(to_text)(not_text)
    with pytest.raises(Explosion):
        not_int(9)
