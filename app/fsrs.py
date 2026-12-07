"""FSRS-4.5 spaced-repetition scheduler (Free Spaced Repetition Scheduler).

Each card has a memory *stability* S (days until recall probability falls to 90%)
and a *difficulty* D (1..10). After every review we compute the current
retrievability R from the time since the last review, update S and D from the
rating, and schedule the next review when R is predicted to hit the target
retention (90% by default).

Ratings: 1 Again, 2 Hard, 3 Good, 4 Easy.
States:  0 New, 1 Learning, 2 Review, 3 Relearning.

Reference: https://github.com/open-spaced-repetition/fsrs4anki/wiki/The-Algorithm
(FSRS-4.5 formulas and default weights).
"""
import math
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta

W = [0.4872, 1.4003, 3.7145, 13.8206, 5.1618, 1.2298, 0.8975, 0.031, 1.6474, 0.1367,
     1.0461, 2.1072, 0.0793, 0.3246, 1.587, 0.2272, 2.8755]
DECAY = -0.5
FACTOR = 19 / 81          # chosen so that R(t = S) = 0.9
MAX_INTERVAL = 36500
AGAIN, HARD, GOOD, EASY = 1, 2, 3, 4
NEW, LEARNING, REVIEW, RELEARNING = 0, 1, 2, 3
STATE_NAMES = {NEW: "new", LEARNING: "learning", REVIEW: "review", RELEARNING: "relearning"}


@dataclass
class CardState:
    state: int = NEW
    stability: float = 0.0
    difficulty: float = 0.0
    reps: int = 0
    lapses: int = 0
    last_review: str | None = None   # ISO datetime
    due: str | None = None           # ISO datetime

    def to_dict(self):
        return asdict(self)


def _clamp(x, lo, hi):
    return max(lo, min(hi, x))


def retrievability(elapsed_days, stability):
    if stability <= 0:
        return 0.0
    return (1 + FACTOR * max(elapsed_days, 0) / stability) ** DECAY


def init_stability(rating):
    return max(W[rating - 1], 0.1)


def init_difficulty(rating):
    return _clamp(W[4] - W[5] * (rating - 3), 1, 10)


def next_difficulty(d, rating):
    d2 = d - W[6] * (rating - 3)
    return _clamp(W[7] * init_difficulty(EASY) + (1 - W[7]) * d2, 1, 10)  # mean reversion


def next_recall_stability(d, s, r, rating):
    hard_penalty = W[15] if rating == HARD else 1
    easy_bonus = W[16] if rating == EASY else 1
    return s * (1 + math.exp(W[8]) * (11 - d) * s ** (-W[9]) * (math.exp((1 - r) * W[10]) - 1)
                * hard_penalty * easy_bonus)


def next_forget_stability(d, s, r):
    return W[11] * d ** (-W[12]) * ((s + 1) ** W[13] - 1) * math.exp((1 - r) * W[14])


def next_interval(stability, retention=0.9):
    days = stability / FACTOR * (retention ** (1 / DECAY) - 1)
    return int(_clamp(round(days), 1, MAX_INTERVAL))


def _parse(ts):
    return datetime.fromisoformat(ts) if ts else None


def schedule(card: CardState, rating: int, now: datetime, retention=0.9):
    """Return (new CardState, info) for reviewing `card` with `rating` at `now`."""
    assert rating in (AGAIN, HARD, GOOD, EASY)
    last = _parse(card.last_review)
    elapsed = (now - last).total_seconds() / 86400 if last else 0.0
    c = CardState(**card.to_dict())
    c.reps += 1

    if card.state == NEW:
        c.difficulty = init_difficulty(rating)
        c.stability = init_stability(rating)
        if rating == AGAIN:
            c.state, wait = LEARNING, timedelta(minutes=1)
        elif rating == HARD:
            c.state, wait = LEARNING, timedelta(minutes=5)
        elif rating == GOOD:
            c.state, wait = LEARNING, timedelta(minutes=10)
        else:
            c.state, wait = REVIEW, timedelta(days=next_interval(c.stability, retention))
    else:
        r = retrievability(elapsed, card.stability)
        c.difficulty = next_difficulty(card.difficulty, rating)
        if rating == AGAIN:
            c.stability = next_forget_stability(card.difficulty, card.stability, r)
            if card.state == REVIEW:
                c.lapses += 1
            c.state = RELEARNING if card.state in (REVIEW, RELEARNING) else LEARNING
            wait = timedelta(minutes=5)
        else:
            c.stability = next_recall_stability(card.difficulty, card.stability, r, rating)
            if card.state in (LEARNING, RELEARNING) and rating == HARD:
                wait = timedelta(minutes=10)          # stay in the learning steps
            else:
                if card.state == REVIEW:
                    # keep Hard <= Good < Easy, all from the same starting point
                    s_hard = next_recall_stability(card.difficulty, card.stability, r, HARD)
                    s_good = next_recall_stability(card.difficulty, card.stability, r, GOOD)
                    s_easy = next_recall_stability(card.difficulty, card.stability, r, EASY)
                    i_hard = next_interval(s_hard, retention)
                    i_good = max(next_interval(s_good, retention), i_hard + 1)
                    i_easy = max(next_interval(s_easy, retention), i_good + 1)
                    days = {HARD: min(i_hard, i_good), GOOD: i_good, EASY: i_easy}[rating]
                else:
                    s_good = next_recall_stability(card.difficulty, card.stability, r, GOOD)
                    i_good = next_interval(s_good, retention)
                    days = i_good if rating == GOOD else max(next_interval(c.stability, retention), i_good + 1)
                c.state = REVIEW
                wait = timedelta(days=days)
    c.last_review = now.isoformat(timespec="seconds")
    c.due = (now + wait).isoformat(timespec="seconds")
    info = {"elapsed_days": round(elapsed, 4), "scheduled_seconds": int(wait.total_seconds())}
    return c, info


def preview(card: CardState, now: datetime, retention=0.9):
    """Interval each rating would give, for the buttons ("Good · 3d")."""
    out = {}
    for rating in (AGAIN, HARD, GOOD, EASY):
        _, info = schedule(card, rating, now, retention)
        out[rating] = info["scheduled_seconds"]
    return out


def current_retrievability(card: CardState, now: datetime):
    if card.state == NEW or not card.last_review:
        return None
    return retrievability((now - _parse(card.last_review)).total_seconds() / 86400, card.stability)
