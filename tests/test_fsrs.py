import pathlib
import sys
import unittest
from datetime import datetime, timedelta

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "app"))
import fsrs  # noqa: E402
from fsrs import CardState, schedule, AGAIN, HARD, GOOD, EASY, NEW, LEARNING, REVIEW, RELEARNING  # noqa: E402

T0 = datetime(2026, 1, 1, 9, 0, 0)


def days(card, now):
    return (datetime.fromisoformat(card.due) - now).total_seconds() / 86400


class FormulaTests(unittest.TestCase):
    def test_retrievability_is_90_percent_at_stability(self):
        for s in (0.5, 3, 40, 365):
            self.assertAlmostEqual(fsrs.retrievability(s, s), 0.9, places=6)

    def test_retrievability_decreases_over_time(self):
        self.assertEqual(fsrs.retrievability(0, 5), 1.0)
        self.assertGreater(fsrs.retrievability(1, 5), fsrs.retrievability(10, 5))

    def test_initial_values_follow_default_weights(self):
        self.assertAlmostEqual(fsrs.init_stability(GOOD), fsrs.W[2])
        self.assertAlmostEqual(fsrs.init_difficulty(GOOD), fsrs.W[4])
        self.assertGreater(fsrs.init_difficulty(AGAIN), fsrs.init_difficulty(EASY))
        for r in (1, 2, 3, 4):
            self.assertTrue(1 <= fsrs.init_difficulty(r) <= 10)

    def test_interval_equals_stability_at_90_percent(self):
        self.assertEqual(fsrs.next_interval(10), 10)
        self.assertEqual(fsrs.next_interval(0.2), 1)          # never less than a day
        self.assertLess(fsrs.next_interval(10, 0.95), 10)      # higher retention -> shorter interval

    def test_lapse_reduces_stability(self):
        self.assertLess(fsrs.next_forget_stability(5, 20, 0.9), 20)


class SchedulerTests(unittest.TestCase):
    def test_new_card_learning_steps(self):
        c = CardState()
        a, _ = schedule(c, AGAIN, T0)
        g, _ = schedule(c, GOOD, T0)
        e, _ = schedule(c, EASY, T0)
        self.assertEqual(a.state, LEARNING)
        self.assertEqual(datetime.fromisoformat(a.due) - T0, timedelta(minutes=1))
        self.assertEqual(g.state, LEARNING)
        self.assertEqual(datetime.fromisoformat(g.due) - T0, timedelta(minutes=10))
        self.assertEqual(e.state, REVIEW)
        self.assertEqual(round(days(e, T0)), fsrs.next_interval(fsrs.W[3]))

    def test_graduation_and_growing_intervals(self):
        c, _ = schedule(CardState(), GOOD, T0)
        now = T0 + timedelta(minutes=10)
        c, _ = schedule(c, GOOD, now)
        self.assertEqual(c.state, REVIEW)
        first = days(c, now)
        self.assertGreaterEqual(first, 1)
        prev = first
        for _ in range(4):                 # review exactly when due, always Good
            now = datetime.fromisoformat(c.due)
            c, _ = schedule(c, GOOD, now)
            gap = days(c, now)
            self.assertGreater(gap, prev)
            prev = gap
        self.assertGreater(c.stability, 21)  # "mastered" after a few successful reviews

    def test_button_order_in_review(self):
        c, _ = schedule(CardState(), GOOD, T0)
        c, _ = schedule(c, GOOD, T0 + timedelta(minutes=10))
        now = datetime.fromisoformat(c.due)
        p = fsrs.preview(c, now)
        self.assertLess(p[AGAIN], p[HARD])
        self.assertLessEqual(p[HARD], p[GOOD])
        self.assertLess(p[GOOD], p[EASY])

    def test_lapse_goes_to_relearning_and_counts(self):
        c, _ = schedule(CardState(), EASY, T0)
        now = datetime.fromisoformat(c.due)
        before = c.stability
        c2, _ = schedule(c, AGAIN, now)
        self.assertEqual(c2.state, RELEARNING)
        self.assertEqual(c2.lapses, 1)
        self.assertLess(c2.stability, before)
        self.assertEqual(datetime.fromisoformat(c2.due) - now, timedelta(minutes=5))

    def test_overdue_success_grows_stability_more(self):
        c, _ = schedule(CardState(), EASY, T0)
        due = datetime.fromisoformat(c.due)
        on_time, _ = schedule(c, GOOD, due)
        late, _ = schedule(c, GOOD, due + timedelta(days=30))
        self.assertGreater(late.stability, on_time.stability)

    def test_difficulty_moves_with_ratings_and_stays_in_range(self):
        c, _ = schedule(CardState(), GOOD, T0)
        d0 = c.difficulty
        hard, _ = schedule(c, AGAIN, T0 + timedelta(minutes=10))
        self.assertGreater(hard.difficulty, d0)
        x = c
        for i in range(30):
            x, _ = schedule(x, AGAIN, T0 + timedelta(days=i))
        self.assertLessEqual(x.difficulty, 10)

    def test_reps_increment(self):
        c = CardState()
        for i, r in enumerate((GOOD, GOOD, HARD, EASY)):
            c, _ = schedule(c, r, T0 + timedelta(days=i))
        self.assertEqual(c.reps, 4)


if __name__ == "__main__":
    unittest.main()
