from datetime import datetime

import csv
from datetime import datetime 

def process(p):
    d = {}
    
    with open(p, 'r') as f:
        r = csv.reader(f)
        next(r)  # Skip header
        
        for row in r:
            n = row[0].strip()
            c = row[1].strip()
            g = int(row[2])
            t = row[3].strip()
            
            if n not in d:
                d[n] = {'records': []}
            
            if c == "ENTER":
                if d[n]['records'] and d[n]['records'][-1][0] == "ENTER":
                    continue
            elif c == "EXIT":
                if d[n]['records'] and d[n]['records'][-1][0] == "EXIT":
                    d[n]['records'].pop()
                    
            d[n]['records'].append((c, g, t))
    
    return d

def is_student_present(recs, qt):
    qt = datetime.strptime(qt, "%H:%M:%S")
    
    stat = False
    for c, _, t in recs:
        rt = datetime.strptime(t, "%H:%M:%S")
        if rt <= qt:
            stat = (c == "ENTER")
        else:
            break
    return stat

def query_student(d):
    n = input("Enter student name: ")
    ct = input("Enter current time (HH:MM:SS): ")
    
    if n not in d:
        print("Student not found!")
        return
    
    of = n + '_records.txt'
    with open(of, 'w') as f:
        f.write(f"Records for {n}:\n")
        for rec in d[n]['records']:
            f.write(f"{rec}\n")
        
        stat = "present in" if is_student_present(d[n]['records'], ct) else "not in"
        f.write(f"\nStudent is {stat} campus at {ct}")
        
def fetch_time(d, of):
    st = input("Enter start time (HH:MM:SS): ")
    et = input("Enter end time (HH:MM:SS): ")
    
    ent = set()
    ext = set()
    
    for n, info in d.items():
        for rec in info['records']:
            c, g, t = rec
            if st <= t <= et:
                if c == "ENTER":
                    ent.add(n)
                else:
                    ext.add(n)
    
    with open(of, 'w') as f:
        f.write(f"Students who entered in between {st} and {et}:\n")
        for n in sorted(ent):
            f.write(f"{n}\n")
        
        f.write(f"\nStudents who exited in between {st} and {et}:\n")
        for n in sorted(ext):
            f.write(f"{n}\n")
            
def fetch_gate(d):
    g = int(input("Enter gate number: "))
    ent = 0
    ext = 0
    
    for info in d.values():
        for r in info['records']:
            if r[1] == g:
                if r[0] == "ENTER":
                    ent += 1
                else:
                    ext += 1
    
    print(f"\nGate {g} statistics:")
    print(f"Total entries: {ent}")
    print(f"Total exits: {ext}")
    
path='sorted_data.txt'
data=process(path)

while True:
    print("\nSelect query (1-3) or press Enter to exit:")
    print("1. Query student records")
    print("2. Query time range")
    print("3. Query gate statistics")
    
    choice = input("Enter choice: ")
    if not choice:
        break
        
    choice = int(choice)
    if choice == 1:
        query_student(data)
    elif choice == 2:
        fetch_time(data, "time_range_output.txt")
    elif choice == 3:
        fetch_gate(data)
    else:
        print("Invalid choice!")
        
    cnt = input("\nPress Enter to continue or type 'exit' to quit: ")
    if cnt.lower() == 'exit':
        break

# def _test():
#     recs1 = [
#         ("ENTER", "2024CS101", "09:00:00"),
#         ("EXIT", "2024CS101", "10:00:00"),
#         ("ENTER", "2024CS101", "11:00:00"),
#     ]
#     assert is_student_present(recs1, "09:30:00") == True

#     recs2 = [
#         ("ENTER", "2024CS102", "09:00:00"),
#         ("EXIT", "2024CS102", "10:00:00"),
#     ]
#     assert is_student_present(recs2, "10:30:00") == False

#     recs3 = [
#         ("ENTER", "2024CS103", "09:00:00"),
#         ("EXIT", "2024CS103", "09:30:00"),
#         ("ENTER", "2024CS103", "10:00:00"),
#         ("EXIT", "2024CS103", "11:00:00"),
#     ]
#     assert is_student_present(recs3, "10:15:00") == True

#     recs4 = [
#         ("ENTER", "2024CS104", "09:00:00"),
#         ("EXIT", "2024CS104", "09:30:00"),
#     ]
#     assert is_student_present(recs4, "09:00:00") == True
#     assert is_student_present(recs4, "09:30:01") == False

#     recs5 = []
#     assert is_student_present(recs5, "09:00:00") == False


# _test()