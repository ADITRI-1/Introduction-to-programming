def max_and_min_signatured(yearbook):
    count = {}
    for student, signatures in yearbook.items():
        total_signatures = 0
        for sig in signatures.values():
            total_signatures += sig
        count[student] = total_signatures
    maxi = max(count.values())
    mini = min(count.values())
    max_signatured = []
    for student, sig_count in count.items():
        if sig_count == maxi:
            max_signatured.append(student)
    min_signatured = []
    for student, sig_count in count.items():
        if sig_count == mini:
            min_signatured.append(student)
    print("Students with the most signatures:", ", ".join(max_signatured))
    print("Students with the least signatures:", ", ".join(min_signatured))
def open_file(file_path):
    yearbook = {}
    with open(file_path, 'r') as file:
        current_student = None
        for line in file:
            line = line.strip()
            if not line:
                continue
            if line.endswith(':'):
                current_student = line[:-1].strip()
                yearbook[current_student] = {}
            elif current_student:
                try:
                    name, signed = [x.strip() for x in line.split(',')]
                    yearbook[current_student][name] = int(signed)
                except ValueError:
                    continue
    return yearbook
def proceed(file_path):
    yearbook = open_file(file_path)
    max_and_min_signatured(yearbook)
file_path = "yearbook_data.txt" 
proceed(file_path)

# import os

# def _test():
#     test_file = "test_yearbook.txt"
#     test_data = """
# Alice:
# Bob, 3
# Charlie, 2

# Bob:
# Alice, 2
# Charlie, 3

# Charlie:
# Alice, 1
# Bob, 2
# """
    
#     try:
#         with open(test_file, 'w') as file:
#             file.write(test_data)
        
#         proceed(test_file)
        
#         yearbook = open_file(test_file)
#         assert len(yearbook) == 3
#         assert yearbook['Alice']['Bob'] == 3
#         assert sum(yearbook['Charlie'].values()) == 3
#     except Exception as e:
#         print(f"Test failed: {e}")
#     finally:
#         if os.path.exists(test_file):
#             os.remove(test_file)
            
# _test()

