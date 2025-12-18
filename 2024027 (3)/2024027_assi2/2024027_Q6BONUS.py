import os
import json
def merge(f1="addrbook.txt", f2="friend_addrbook.txt", merged="merged_addrbook.txt"):
    if os.path.exists(f1):
        with open(f1, 'r') as file:
            book1 = json.load(file)
    else:
        book1 = {}
    if os.path.exists(f2):
        with open(f2, 'r') as file:
            book2 = json.load(file)
    else:
        book2 = {}
    merged_book = book1.copy() 
    for name, entries in book2.items():
        if name in merged_book:
            existing_entries = merged_book[name]
            for entry in entries:
                if entry not in existing_entries:
                    existing_entries.append(entry)
        else:
            merged_book[name] = entries
    with open(merged, 'w') as file:
        json.dump(merged_book, file, indent=4)
    print(f"Merged address book saved to {merged}.")
merge()
# def test_merge():
#     book1 = {"Rajesh": [{"address": "123 MG Road", "phone": "9876543210", "email": "rajesh@example.com"}]}
#     book2 = {"Rajesh": [{"address": "456 MG Road", "phone": "9876543211", "email": "rajesh.friend@example.com"}]}
#     with open("addrbook.txt", 'w') as file:
#         json.dump(book1, file)
#     with open("friend_addrbook.txt", 'w') as file:
#         json.dump(book2, file)
#     merge(f1="addrbook.txt", f2="friend_addrbook.txt", merged="merged_addrbook.txt")
#     with open("merged_addrbook.txt", 'r') as file:
#         merged = json.load(file)
#     assert "Rajesh" in merged
#     assert len(merged["Rajesh"]) == 2
#     assert merged["Rajesh"][1]["phone"] == "9876543211"
# test_merge()


