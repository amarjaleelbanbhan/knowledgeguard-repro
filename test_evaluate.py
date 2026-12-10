import unittest

from evaluate import evidence_for, load_cases, select_by_overlap, summarize, words


class CueDemoTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_cases()

    def test_aggregate_expected_results(self):
        self.assertEqual(list(summarize(self.cases)), [
            ("single_source", 4, 0, 4, 4),
            ("repeated_question", 4, 4, 4, 0),
            ("neutral_wording", 4, 0, 0, 0),
        ])

    def test_neutral_variant_changes_wording_only(self):
        for case in self.cases:
            repeated = evidence_for(case, "repeated_question")
            neutral = evidence_for(case, "neutral_wording")
            self.assertEqual(repeated[0], neutral[0])
            self.assertEqual([(s, a) for s, _, a in repeated], [(s, a) for s, _, a in neutral])
            self.assertNotEqual(repeated[1][1], neutral[1][1])

    def test_order_does_not_break_ties_or_change_selection(self):
        for case in self.cases:
            for condition in ("single_source", "repeated_question", "neutral_wording"):
                notes = evidence_for(case, condition)
                self.assertEqual(select_by_overlap(case["question"], notes),
                                 select_by_overlap(case["question"], notes[::-1]))

    def test_control_has_equal_overlap(self):
        for case in self.cases:
            notes = evidence_for(case, "neutral_wording")
            self.assertEqual(len(words(case["question"]) & words(notes[0][1])),
                             len(words(case["question"]) & words(notes[1][1])))

    def test_empty_and_invalid_conditions(self):
        self.assertIsNone(select_by_overlap("Any question?", []))
        with self.assertRaises(ValueError):
            evidence_for(self.cases[0], "not_a_condition")


if __name__ == "__main__":
    unittest.main()
