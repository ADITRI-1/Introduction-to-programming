import json
import os
book = {}
file = "addrbook.txt"
def add():
    n = input("Name: ")
    addr = input("Address: ")
    ph = input("Phone number: ")
    em = input("Email address: ")
    ent = {"address": addr, "phone": ph, "email": em}
    if n not in book:
        book[n] = []
    book[n].append(ent)
def remove():
    n = input("Enter the name to delete: ")
    if n in book:
        del book[n]
        print("Entry deleted.")
    else:
        print("No entry found.")
def find():
    part = input("Enter partial name to search: ")
    found = False
    for n, info in book.items():
        if part.lower() in n.lower():
            print(f"Name: {n}, Info: {info}")
            found = True
    if not found:
        print("No entry found.")
def search():
    ph = input("Enter phone number (leave empty if unknown): ")
    em = input("Enter email address (leave empty if unknown): ")
    found = False
    for n, ents in book.items():
        for ent in ents:
            if (ph and ent.get('phone') == ph) or (em and ent.get('email') == em):
                print(f"Name: {n}, Info: {ent}")
                found = True
                break
    if not found:
        print("No entry found.")
def exit():
    save()
    print("Address book saved. Exiting.")
    return "exit"
def save():
    with open(file, 'w') as f:
        json.dump(book, f, indent=4)
def open_file():
    global book
    book = json.load(open(file)) if os.path.exists(file) else {}
ops = {"1": add, "2": remove, "3": find, "4": search, "5": exit}
def run():
    open_file()
    while True:
        opts = [
            ("Insert a new entry", 1),
            ("Delete an entry", 2),
            ("Find entries by partial name", 3),
            ("Find entry by phone or email", 4),
            ("Save & Exit", 5)
        ]
        for desc, code in opts:
            print(f"{code}: {desc}")
        op = input("Enter your operation number as assigned: ")
        task = ops.get(op)
        if task:
            result = task()
            if result == "exit":
                break
run()
# def test():
#     book.clear()
#     book["Rajesh"] = [{"address": "123 MG Road", "phone": "9876543210", "email": "rajesh@example.com"}]
#     assert "Rajesh" in book
#     assert book["Rajesh"][0]["phone"] == "9876543210"
#     assert book["Rajesh"][0]["email"] == "rajesh@example.com"
# test()



       