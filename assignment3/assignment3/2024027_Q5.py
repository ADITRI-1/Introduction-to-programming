def upload_marks(fname):
    stds = {}
    with open(fname, 'r') as f:
        for line in f:
            data = line.strip().split()
            roll = data[0]
            marks = list(map(int, data[1:]))
            stds[roll] = {
                'marks': marks,
                'total': 0,
                'grade': None
            }
    return stds

def calc_totals(stds, asses):
    for roll, std in stds.items():
        total = sum(m / 100 * w for m, (_, w) in zip(std['marks'], asses))
        std['total'] = total

def find_cutoffs(stds, pol):
    cutoffs = {}
    totals = sorted([s['total'] for s in stds.values()], reverse=True)
    grades = ['A', 'B', 'C', 'D']
    
    for g, cut in zip(grades, pol):
        marks_range = [m for m in totals if cut - 2 <= m <= cut + 2]
        if len(marks_range) > 1:
            max_gap = 0
            cutoff = cut
            for i in range(len(marks_range) - 1):
                gap = marks_range[i] - marks_range[i + 1]
                if gap > max_gap:
                    max_gap = gap
                    cutoff = (marks_range[i] + marks_range[i + 1]) / 2
            cutoffs[g] = cutoff
        else:
            cutoffs[g] = cut
    return cutoffs

def assign_grades(stds, cutoffs):
    for std in stds.values():
        for g, cutoff in cutoffs.items():
            if std['total'] >= cutoff:
                std['grade'] = g
                break
        else:
            std['grade'] = 'F'

def gen_summary(stds, cname, creds, asses, cutoffs):
    print(f"\nCourse: {cname}, Credits: {creds}")
    print("Assessments:")
    for a, w in asses:
        print(f"  {a}: {w}%")
    print("\nGrade Cutoffs:")
    print(f"A: >= {cutoffs.get('A', 'N/A')}  |  B: >= {cutoffs.get('B', 'N/A')}  |  C: >= {cutoffs.get('C', 'N/A')}  |  D: >= {cutoffs.get('D', 'N/A')}  |  F: < {cutoffs.get('D', 'N/A')}")
    
    print("\nGrading Summary:")
    counts = {g: 0 for g in ['A', 'B', 'C', 'D', 'F']}
    for std in stds.values():
        counts[std['grade']] += 1
    for g, count in counts.items():
        print(f"{g}: {count}")

def print_grades(stds, fname="grades.txt"):
    with open(fname, 'w') as f:
        for roll, std in sorted(stds.items()):
            f.write(f"{roll}, {std['total']:.2f}, {std['grade']}\n")
    print(f"Grades saved to {fname}.")

def search_student(stds, roll):
    if roll in stds:
        std = stds[roll]
        print(f"Roll No: {roll}")
        print(f"  Marks: {std['marks']}")
        print(f"  Total Marks: {std['total']:.2f}")
        print(f"  Grade: {std['grade']}")
    else:
        print("Student not found.")

def menu_ops(stds, cname, creds, asses, cutoffs):
    while True:
        print("\nMenu:")
        print("1: Generate Summary")
        print("2: Print Grades to File")
        print("3: Search for a Student")
        print("0: Exit")
        choice = input("Choose an option: ").strip()
        if choice == '1':
            gen_summary(stds, cname, creds, asses, cutoffs)
        elif choice == '2':
            print_grades(stds)
        elif choice == '3':
            roll = input("Enter roll number: ").strip()
            search_student(stds, roll)
        elif choice == '0':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


cname = "IP"
creds = 4
asses = [("labs", 30), ("midsem", 15), ("assignments", 30), ("endsem", 25)]
pol = [80, 65, 50, 40]
stds = upload_marks("marks.txt")
calc_totals(stds, asses)
cutoffs = find_cutoffs(stds, pol)
assign_grades(stds, cutoffs)
menu_ops(stds, cname, creds, asses, cutoffs)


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