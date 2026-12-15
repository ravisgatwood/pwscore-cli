import unittest

from pwscore.scoring import character_classes, score_password


class CharacterClassTests(unittest.TestCase):
    def test_detects_all_classes(self):
        self.assertEqual(character_classes('aA1!'), ('lower', 'upper', 'digit', 'symbol'))

    def test_empty_has_no_classes(self):
        self.assertEqual(character_classes(''), ())

    def test_only_lowercase(self):
        self.assertEqual(character_classes('abc'), ('lower',))


class ScoreTests(unittest.TestCase):
    def test_short_password_is_weak(self):
        result = score_password('abc')
        self.assertEqual(result.score, 16)
        self.assertEqual(result.strength, 'weak')

    def test_long_mixed_password_is_excellent(self):
        result = score_password('CorrectHorse1!Battery')
        self.assertEqual(result.score, 100)
        self.assertEqual(result.strength, 'excellent')

    def test_score_caps_at_one_hundred(self):
        result = score_password('aA1!' + 'x' * 30)
        self.assertEqual(result.score, 100)

    def test_empty_scores_zero(self):
        result = score_password('')
        self.assertEqual(result.score, 0)
        self.assertEqual(result.length, 0)

    def test_suggestions_include_missing_classes(self):
        result = score_password('abcdefgh')
        self.assertIn('add an uppercase letter', result.suggestions)

    def test_suggestions_clear_for_long_mixed(self):
        result = score_password('CorrectHorse1!Battery')
        self.assertEqual(result.suggestions, ('keep this password unique to one account',))

    def test_non_string_rejected(self):
        with self.assertRaises(TypeError):
            score_password(123)


class EdgeCaseTests(unittest.TestCase):
    def test_whitespace_counts_as_length(self):
        result = score_password('        ')
        self.assertEqual(result.length, 8)
        self.assertEqual(result.classes, ())

    def test_single_character_score(self):
        result = score_password('a')
        self.assertEqual(result.score, 12)

    def test_unicode_is_not_symbol(self):
        result = score_password('pässwörd')
        self.assertEqual(result.classes, ('lower',))

    def test_twelve_character_bonus(self):
        result = score_password('aA1!' + 'x' * 8)
        self.assertEqual(result.score, 74)


if __name__ == '__main__':
    unittest.main()
