import os
import unittest
import main


class TestStudent(unittest.TestCase):
    def setUp(self):
        self.conn = main.connect(":memory:")
        self.student = main.Student("cs1", "Arun", "cse", [80, 80, 80, 80, 80])

    def tearDown(self):
        self.conn.close()

    def test_duplicate_roll_number(self):
        main.insert_student(self.conn, self.student)
        with self.assertRaises(ValueError):
            main.insert_student(self.conn, self.student)

    def test_blank_name(self):
        with self.assertRaises(ValueError):
            main.Student("cs2", "  ", "cse", [50] * 5)

    def test_marks_out_of_range(self):
        for bad in [-1, 101, "abc", ""]:
            with self.assertRaises(ValueError):
                main.check_mark(bad)

    def test_failed_subject(self):
        s = main.Student("cs3", "Ravi", "cse", [90, 90, 90, 90, 30])
        main.insert_student(self.conn, s)
        df = main.get_results(self.conn)
        self.assertEqual(df.loc[0, "result"], "FAIL")
        self.assertEqual(df.loc[0, "grade"], "F")

    def test_total_and_average(self):
        main.insert_student(self.conn, self.student)
        df = main.get_results(self.conn)
        self.assertEqual(df.loc[0, "total"], 400)
        self.assertEqual(df.loc[0, "average"], 80)

    def test_empty_input_file(self):
        open("empty.csv", "w").close()
        self.assertEqual(main.load_csv(self.conn, "empty.csv"), 0)
        os.remove("empty.csv")


if __name__ == "__main__":
    unittest.main()
