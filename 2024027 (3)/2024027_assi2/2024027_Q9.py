def create_mega_list():
    return [[] for _ in range(26)]
def index(char):
    return ord(char.lower()) - ord('a')
def add_word(mega_list, word):
    if not word:
        return
    first_char_index = index(word[0])
    if word in mega_list[first_char_index]:
        return
    mega_list[first_char_index].append(word)
    mega_list[first_char_index].sort()
def delete_word(mega_list, word):
    if not word:
        return
    first_char_index = index(word[0])
    if word in mega_list[first_char_index]:
        mega_list[first_char_index].remove(word)
        print(f"'{word}' deleted successfully!")
    else:
        print("No such word found!")
def search_prefix(mega_list, prefix):
    if not prefix:
        return []
    first_char_index = index(prefix[0])
    return [word for word in mega_list[first_char_index] if word.startswith(prefix)]
def count_substring(mega_list, substring):
    count = 0
    for letter_list in mega_list:
        for word in letter_list:
            if substring in word:
                count += 1
    return count
def add(mega_list):
    words = input("Enter words (space-separated): ").split()
    for word in words:
        add_word(mega_list, word)
    print("Words added successfully!")
def search_words(mega_list):
    prefix = input("Enter prefix to search: ")
    results = search_prefix(mega_list, prefix)
    print(f"Found words: {results}")
def count_words(mega_list):
    substring = input("Enter substring to count: ")
    count = count_substring(mega_list, substring)
    print(f"Count: {count}")
def remove_word(mega_list):
    word = input("Enter word to delete: ")
    delete_word(mega_list, word)
def exit_program():
    print("Goodbye!")
    return "exit"
def check():
    mega_list = create_mega_list()
    operations = {"1": add,"2": search_words,"3": count_words,"4": remove_word,"5": exit_program}
    while True:
        requirements = [("Add multiple words", 1),("Search by prefix", 2),("Count words with substring", 3),("Delete a word", 4),("Exit", 5)]
        for description, code in requirements:
            print(f"{code}: {description}")
        operation_number = input("\nEnter your operation number as assigned: ")
        task = operations.get(operation_number)
        if task:
            if operation_number == "5":
                result = task()
                if result == "exit":
                    break
            else:
                task(mega_list)
        else:
            print("Invalid choice! Please try again.")
check()
# def test():
#     mega_list = create_mega_list()
#     add_word(mega_list, "cat")
#     add_word(mega_list, "car")
#     assert "cat" in mega_list[index("c")]
#     assert "car" in mega_list[index("c")]
#     assert "cat" in search_prefix(mega_list, "ca")
#     assert "car" in search_prefix(mega_list, "ca")
#     assert count_substring(mega_list, "ca") == 2
#     delete_word(mega_list, "cat")
#     assert "cat" not in mega_list[index("c")]
#     delete_word(mega_list, "dog")  
# test()


