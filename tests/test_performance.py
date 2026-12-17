
import unittest

from original_code import remove_duplicates_slow
from optimized_code import remove_duplicates_fast


class TestDuplicateRemoval(unittest.TestCase):

    def setUp(self):
        self.students = [
            {"student_id": 101, "name": "Rahul"},
            {"student_id": 102, "name": "Priya"},
            {"student_id": 101, "name": "Rahul"},
            {"student_id": 103, "name": "Amit"},
            {"student_id": 102, "name": "Priya"}
        ]

        self.expected = [
            {"student_id": 101, "name": "Rahul"},
            {"student_id": 102, "name": "Priya"},
            {"student_id": 103, "name": "Amit"}
        ]

    def test_original_removes_duplicates(self):
        result = remove_duplicates_slow(self.students)
        self.assertEqual(result, self.expected)

    def test_optimized_removes_duplicates(self):
        result = remove_duplicates_fast(self.students)
        self.assertEqual(result, self.expected)

    def test_both_implementations_match(self):
        original = remove_duplicates_slow(self.students)
        optimized = remove_duplicates_fast(self.students)
        self.assertEqual(original, optimized)

    def test_empty_records(self):
        self.assertEqual(remove_duplicates_slow([]), [])
        self.assertEqual(remove_duplicates_fast([]), [])

    def test_single_record(self):
        single = [{"student_id": 101, "name": "Rahul"}]

        self.assertEqual(remove_duplicates_slow(single), single)
        self.assertEqual(remove_duplicates_fast(single), single)

    def test_no_duplicates(self):
        records = [
            {"student_id": 101, "name": "Rahul"},
            {"student_id": 102, "name": "Priya"}
        ]

        self.assertEqual(remove_duplicates_slow(records), records)
        self.assertEqual(remove_duplicates_fast(records), records)

    def test_preserves_first_occurrence(self):
        records = [
            {"student_id": 101, "name": "Rahul"},
            {"student_id": 101, "name": "Rahul Updated"}
        ]

        expected = [
            {"student_id": 101, "name": "Rahul"}
        ]

        self.assertEqual(remove_duplicates_slow(records), expected)
        self.assertEqual(remove_duplicates_fast(records), expected)


if __name__ == "__main__":
    unittest.main()
