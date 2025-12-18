class Student:
    def __init__(self, roll, marks):
        self.roll = roll
        self.marks = marks
        self.total = 0
        self.grade = None

    def assign_grade(self, cutoffs):
        for g, cutoff in cutoffs.items():
            if self.total >= cutoff:
                self.grade = g
                break
        else:
            self.grade = 'F'

class Course:
    def __init__(self, name, creds, asses, policy):
        self.name = name
        self.creds = creds
        self.asses = asses
        self.policy = policy
        self.students = {}
        self.cutoffs = {}

    def upload_marks(self, fname):
        with open(fname, 'r') as f:
            for line in f:
                data = line.strip().split()
                roll = data[0]
                marks = list(map(int, data[1:]))
                self.students[roll] = Student(roll, marks)

    def calc_grades(self):
        self.calc_totals()
        self.find_cutoffs()
        for s in self.students.values():
            s.assign_grade(self.cutoffs)

    def calc_totals(self):
        for s in self.students.values():
            total = sum(m / 100 * w for m, (_, w) in zip(s.marks, self.asses))
            s.total = total

    def find_cutoffs(self):
        totals = sorted([s.total for s in self.students.values()], reverse=True)
        grades = ['A', 'B', 'C', 'D']
        
        for g, cut in zip(grades, self.policy):
            marks_range = [m for m in totals if cut - 2 <= m <= cut + 2]
            if len(marks_range) > 1:
                max_gap = 0
                cutoff = cut
                for i in range(len(marks_range) - 1):
                    gap = marks_range[i] - marks_range[i + 1]
                    if gap > max_gap:
                        max_gap = gap
                        cutoff = (marks_range[i] + marks_range[i + 1]) / 2
                self.cutoffs[g] = cutoff
            else:
                self.cutoffs[g] = cut

    def gen_summary(self):
        print(f"\nCourse: {self.name}, Credits: {self.creds}")
        print("Assessments:")
        for a, w in self.asses:
            print(f"  {a}: {w}%")
        print("\nGrade Cutoffs:")
        print(f"A: >= {self.cutoffs.get('A', 'N/A')}  |  B: >= {self.cutoffs.get('B', 'N/A')}  |  C: >= {self.cutoffs.get('C', 'N/A')}  |  D: >= {self.cutoffs.get('D', 'N/A')}  |  F: < {self.cutoffs.get('D', 'N/A')}")
        print("\nGrading Summary:")
        counts = {g: 0 for g in ['A', 'B', 'C', 'D', 'F']}
        for st in self.students.values():
            counts[st.grade] += 1
        for g, count in counts.items():
            print(f"{g}: {count}")

    def print_grades(self, fname="grades.txt"):
        with open(fname, 'w') as f:
            for st in self.students.values():
                f.write(f"{st.roll}, {st.total:.2f}, {st.grade}\n")
        print(f"Grades saved to {fname}.")

    def search_student(self, roll):
        if roll in self.students:
            st = self.students[roll]
            print(f"Roll No: {st.roll}")
            print(f"  Marks: {st.marks}")
            print(f"  Total Marks: {st.total:.2f}")
            print(f"  Grade: {st.grade}")
        else:
            print("Student not found.")

    def menu_ops(self):
        while True:
            print("\nMenu:")
            print("1: Generate Summary")
            print("2: Print Grades to File")
            print("3: Search for a Student")
            print("0: Exit")
            choice = input("Choose an option: ").strip()
            if choice == '1':
                self.gen_summary()
            elif choice == '2':
                self.print_grades()
            elif choice == '3':
                roll = input("Enter roll number: ").strip()
                self.search_student(roll)
            elif choice == '0':
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

cname = "IP"
creds = 4
asses = [("labs", 30), ("midsem", 15), ("assignments", 30), ("endsem", 25)]
policy = [80, 65, 50, 40]
course = Course(cname, creds, asses, policy)
course.upload_marks("marks.txt")
course.calc_grades()
course.menu_ops()


# def test_calc_totals():
#     students = {
#         '2024CS101': {'marks': [80, 90, 85], 'total': 0},
#         '2024CS102': {'marks': [70, 75, 80], 'total': 0},
#         '2024CS103': {'marks': [60, 65, 70], 'total': 0},
#     }
#     assessments = [('quiz', 20), ('midsem', 30), ('endsem', 50)]

#     for s in students.values():
#         total = sum(m / 100 * w for m, (_, w) in zip(s['marks'], assessments))
#         s['total'] = total

#     assert students['2024CS101']['total'] == 84.5
#     assert students['2024CS102']['total'] == 75.0
#     assert students['2024CS103']['total'] == 65.0

# def test_find_cutoffs():
#     students = {
#         '2024CS101': {'total': 84.5},
#         '2024CS102': {'total': 75.0},
#         '2024CS103': {'total': 65.0},
#     }
#     policy = [80, 65, 50, 40]
#     cutoffs = {}

#     totals = sorted([s['total'] for s in students.values()], reverse=True)
#     grades = ['A', 'B', 'C', 'D']
    
#     for g, cut in zip(grades, policy):
#         marks_range = [m for m in totals if cut - 2 <= m <= cut + 2]
#         if len(marks_range) > 1:
#             max_gap = 0
#             cutoff = cut
#             for i in range(len(marks_range) - 1):
#                 gap = marks_range[i] - marks_range[i + 1]
#                 if gap > max_gap:
#                     max_gap = gap
#                     cutoff = (marks_range[i] + marks_range[i + 1]) / 2
#             cutoffs[g] = cutoff
#         else:
#             cutoffs[g] = cut

#     assert cutoffs['A'] == 84.5
#     assert cutoffs['B'] == 75.0
#     assert cutoffs['C'] == 65.0
#     assert cutoffs['D'] == 40

# def _test():
#     test_calc_totals()
#     test_find_cutoffs()

# _test()