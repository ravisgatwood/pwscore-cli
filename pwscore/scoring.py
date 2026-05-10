'''Password strength scoring without storage.'''
from __future__ import annotations

from dataclasses import dataclass

LOWERCASE = 'abcdefghijklmnopqrstuvwxyz'
UPPERCASE = LOWERCASE.upper()
DIGITS = '0123456789'
SYMBOLS = '!@#$%^&*()-_=+[]{};:,.?/|~`<>'


@dataclass(frozen=True)
class Score:
    '''Result returned to the CLI.'''

    score: int
    strength: str
    length: int
    classes: tuple[str, ...]
    suggestions: tuple[str, ...]


def character_classes(password: str) -> tuple[str, ...]:
    '''Return the character classes present in ``password``.'''
    found = []
    if any(char in LOWERCASE for char in password):
        found.append('lower')
    if any(char in UPPERCASE for char in password):
        found.append('upper')
    if any(char in DIGITS for char in password):
        found.append('digit')
    if any(char in SYMBOLS for char in password):
        found.append('symbol')
    return tuple(found)


def _length_points(length: int) -> int:
    return min(length, 20) * 2


def _class_points(classes: tuple[str, ...]) -> int:
    return len(classes) * 10


def _length_bonus(length: int) -> int:
    if length >= 16:
        return 20
    if length >= 12:
        return 10
    return 0


def _strength(score: int) -> str:
    if score < 40:
        return 'weak'
    if score < 60:
        return 'fair'
    if score < 80:
        return 'strong'
    return 'excellent'


def _suggestions(password: str, classes: tuple[str, ...]) -> tuple[str, ...]:
    notes = []
    if len(password) < 12:
        notes.append('use at least 12 characters')
    if 'lower' not in classes:
        notes.append('add a lowercase letter')
    if 'upper' not in classes:
        notes.append('add an uppercase letter')
    if 'digit' not in classes:
        notes.append('add a digit')
    if 'symbol' not in classes:
        notes.append('add a symbol')
    if not notes:
        notes.append('keep this password unique to one account')
    return tuple(notes)


def score_password(password: str) -> Score:
    '''Score a password from 0 to 100 without keeping a copy.'''
    if not isinstance(password, str):
        raise TypeError('password must be a string')
    classes = character_classes(password)
    raw = _length_points(len(password)) + _class_points(classes) + _length_bonus(len(password))
    score = max(0, min(100, raw))
    return Score(
        score=score,
        strength=_strength(score),
        length=len(password),
        classes=classes,
        suggestions=_suggestions(password, classes),
    )
