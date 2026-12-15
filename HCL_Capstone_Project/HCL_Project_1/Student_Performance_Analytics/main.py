# Project 1: Student Performance Analytics System
import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

SUBJECTS = ["maths", "python", "dbms", "os", "english"]
PASS_MARK = 40
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUTPUT = ROOT / "outputs"


class Student:
    def __init__(self, roll_no, name, department, marks):
        self.roll_no = roll_no.strip().upper()
        self.name = name.strip()
        self.department = department.strip().upper()
        if not all([self.roll_no, self.name, self.department]):
            raise ValueError("Roll number, name and department are required")
        if len(marks) != len(SUBJECTS):
            raise ValueError("Enter marks for all five subjects")
        self.marks = [check_mark(m) for m in marks]


def check_mark(value):
    try:
        mark = float(value)
    except (ValueError, TypeError):
        raise ValueError("Marks must be a number")
    if not 0 <= mark <= 100:
        raise ValueError("Marks must be between 0 and 100")
    return mark


def get_grade(average, lowest):
    if lowest < PASS_MARK:
        return "F"
    for minimum, grade in [(90, "O"), (80, "A+"), (70, "A"),
                           (60, "B+"), (50, "B")]:
        if average >= minimum:
            return grade
    return "C"


def connect(db_name=DATA / "students.db"):
    conn = sqlite3.connect(db_name)
    conn.execute("""CREATE TABLE IF NOT EXISTS students (
        roll_no TEXT PRIMARY KEY, name TEXT, department TEXT,
        maths REAL, python REAL, dbms REAL, os REAL, english REAL)""")
    return conn


def insert_student(conn, s):
    try:
        conn.execute("INSERT INTO students VALUES (?,?,?,?,?,?,?,?)",
                     [s.roll_no, s.name, s.department] + s.marks)
        conn.commit()
    except sqlite3.IntegrityError:
        raise ValueError("Roll number " + s.roll_no + " already exists")


def update_student(conn, s):
    cur = conn.execute("""UPDATE students SET name=?, department=?,
        maths=?, python=?, dbms=?, os=?, english=? WHERE roll_no=?""",
        [s.name, s.department] + s.marks + [s.roll_no])
    conn.commit()
    if cur.rowcount == 0:
        raise ValueError("Student not found")


def get_results(conn):
    df = pd.read_sql("SELECT * FROM students ORDER BY roll_no", conn)
    if df.empty:
        return df
    df["total"] = df[SUBJECTS].sum(axis=1)
    df["average"] = df[SUBJECTS].mean(axis=1)
    lowest = df[SUBJECTS].min(axis=1)
    df["grade"] = [get_grade(a, l) for a, l in zip(df["average"], lowest)]
    df["result"] = ["FAIL" if l < PASS_MARK else "PASS" for l in lowest]
    df["average"] = df["average"].round(2)
    return df


def load_csv(conn, file_name):
    try:
        data = pd.read_csv(file_name, dtype=str, keep_default_na=False)
    except (OSError, pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeError) as e:
        print("Cannot read CSV:", e)
        return 0

    needed = ["roll_no", "name", "department"] + SUBJECTS
    if not set(needed).issubset(data.columns):
        print("The file must have these columns:", ", ".join(needed))
        return 0
    if data.empty:
        print("The file has no student records")
        return 0

    count = 0
    for i, row in data.iterrows():
        try:
            s = Student(row["roll_no"], row["name"], row["department"],
                        [row[sub] for sub in SUBJECTS])
            insert_student(conn, s)
            count += 1
        except ValueError as e:
            print("Line", i + 2, "skipped:", e)
    return count


def make_report(df):
    lines = ["STUDENT PERFORMANCE SUMMARY", "-" * 40]
    passed = (df["result"] == "PASS").sum()
    lines.append(f"Total students : {len(df)}")
    lines.append(f"Passed         : {passed}")
    lines.append(f"Pass percentage: {passed / len(df) * 100:.2f}%")
    lines.append(f"Class average  : {df['average'].mean():.2f}")

    lines.append("\nSubject-wise performance")
    for sub in SUBJECTS:
        pass_percent = (df[sub] >= PASS_MARK).mean() * 100
        lines.append(f"{sub:<8} average={df[sub].mean():.2f}  "
                     f"highest={df[sub].max():.0f}  pass={pass_percent:.1f}%")

    lines.append("\nStudent results")
    cols = ["roll_no", "name", "department", "total", "average", "grade", "result"]
    lines.append(df[cols].to_string(index=False))

    lines.append("\nStudents who may need academic support")
    weak = df[(df["result"] == "FAIL") | (df["average"] < 50)]
    if weak.empty:
        lines.append("None")
    else:
        lines.append(weak[["roll_no", "name", "average", "result"]].to_string(index=False))
    return "\n".join(lines)


def draw_chart(df):
    df[SUBJECTS].mean().plot.bar(rot=0, color="steelblue")
    plt.title("Subject Averages")
    plt.ylabel("Average marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT / "performance_chart.png")
    plt.show()
    plt.close()


def input_student():
    roll_no = input("Roll number: ")
    name = input("Name: ")
    department = input("Department: ")
    marks = [input(sub + " marks: ") for sub in SUBJECTS]
    return Student(roll_no, name, department, marks)


def main():
    DATA.mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)
    conn = connect()
    while True:
        print("\n===== Student Performance System =====")
        print("1. Add student\n2. Update student\n3. Search student\n"
              "4. Display all students\n5. Load students from CSV\n"
              "6. Performance report\n7. Show chart\n8. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                insert_student(conn, input_student())
                print("Student added")
            elif choice == "2":
                print("Enter the existing roll number and the new details")
                update_student(conn, input_student())
                print("Student updated")
            elif choice == "3":
                roll_no = input("Roll number: ").strip().upper()
                df = get_results(conn)
                if df.empty or roll_no not in df["roll_no"].values:
                    print("Student not found")
                else:
                    print(df[df["roll_no"] == roll_no].T.to_string(header=False))
            elif choice in ("4", "6", "7"):
                df = get_results(conn)
                if df.empty:
                    print("No records found")
                elif choice == "4":
                    print(df.to_string(index=False))
                elif choice == "6":
                    report = make_report(df)
                    print(report)
                    with open(OUTPUT / "report.txt", "w", encoding="utf-8") as f:
                        f.write(report + "\n")
                    print("\nSaved to outputs/report.txt")
                else:
                    draw_chart(df)
            elif choice == "5":
                file_name = input("CSV path (Enter for sample): ").strip()
                print(load_csv(conn, file_name or DATA / "students.csv"), "students loaded")
            elif choice == "8":
                break
            else:
                print("Invalid choice")
        except ValueError as e:
            print("Error:", e)
    conn.close()


if __name__ == "__main__":
    main()
