grades = {"A+": 10, "A": 10, "A-": 9, "B": 8, "B-": 7, "C": 6, "C-": 5, "D": 4, "F": 2}
def check(course, cred, grd):
    if not course.isalnum() or not course[:3].isalpha() or not course[3:].isdigit():
        print("improper course no")
        return False
    if cred not in [1, 2, 4]:
        print("incorrect credit")
        return False
    if grd not in grades:
        print("incorrect grade")
        return False
    return True
def calc(courses):
    total_cred = sum(cred for _, cred, _ in courses)
    total_pts = sum(cred * grades[grd] for _, cred, grd in courses)
    return round((total_pts / total_cred), 2)
def _test():
    assert check("CSE101", 4, "A") == True
    assert check("CSS221", 2, "B") == True
    test_courses = [
        ("CSE101", 4, "A"),
        ("CSE102", 2, "B"),
        ("CSE103", 4, "A")
    ]
    assert calc(test_courses) == 9.60
    
data = []
while True:
    x = input("Enter course_no, credits, and grade (or press Enter to finish): ").strip()
    if not x or x.lower() == "end":
        break
    try:
        course, cred, grd = x.split()
        cred = int(cred)
        if check(course, cred, grd):
            data.append((course, cred, grd))
    except ValueError:
        print("Invalid input!!")
data.sort()
for course, _, grd in data:
    print(f"{course}: {grd}")
if data:
    print(f"SGPA: {calc(data)}")
_test()

        
    
    
    
    
    
    
    

    