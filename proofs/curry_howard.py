"""
Curry-Howard correspondence in Python types.

Each total function is a proof:
- implication: A -> B
- conjunction: A x B
- disjunction: A + B
- negation: A -> Never
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Generic, Never, TypeVar

A = TypeVar("A")
B = TypeVar("B")
C = TypeVar("C")


@dataclass(frozen=True)
class Left(Generic[A]):
    value: A


@dataclass(frozen=True)
class Right(Generic[B]):
    value: B


Sum = Left[A] | Right[B]


def identity(x: A) -> A:
    """Proof of A -> A."""
    return x


def compose(g: Callable[[B], C], f: Callable[[A], B]) -> Callable[[A], C]:
    """Proof of (B -> C) -> (A -> B) -> (A -> C)."""
    return lambda a: g(f(a))


def and_intro(a: A, b: B) -> tuple[A, B]:
    """Proof of A -> B -> A x B."""
    return (a, b)


def and_elim_left(pair: tuple[A, B]) -> A:
    """Proof of A x B -> A."""
    return pair[0]


def and_elim_right(pair: tuple[A, B]) -> B:
    """Proof of A x B -> B."""
    return pair[1]


def or_intro_left(a: A) -> Sum:
    """Proof of A -> A + B."""
    return Left(a)


def or_intro_right(b: B) -> Sum:
    """Proof of B -> A + B."""
    return Right(b)


def or_elim(either: Sum, on_left: Callable[[A], C], on_right: Callable[[B], C]) -> C:
    """Proof of (A + B, A -> C, B -> C) -> C."""
    if isinstance(either, Left):
        return on_left(either.value)
    return on_right(either.value)


def curry(f: Callable[[tuple[A, B]], C]) -> Callable[[A], Callable[[B], C]]:
    """Proof of ((A x B) -> C) -> A -> B -> C."""
    return lambda a: lambda b: f((a, b))


def uncurry(f: Callable[[A], Callable[[B], C]]) -> Callable[[tuple[A, B]], C]:
    """Proof of (A -> B -> C) -> (A x B) -> C."""
    return lambda pair: f(pair[0])(pair[1])


def double_neg_intro(a: A) -> Callable[[Callable[[A], Never]], Never]:
    """Proof of A -> not(not(A))."""
    return lambda not_a: not_a(a)


def contrapositive(f: Callable[[A], B]) -> Callable[[Callable[[B], Never]], Callable[[A], Never]]:
    """Proof of (A -> B) -> (not(B) -> not(A))."""
    return lambda not_b: lambda a: not_b(f(a))
