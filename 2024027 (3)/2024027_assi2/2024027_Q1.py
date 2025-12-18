# My understanding :- user is able to give any input first with food name then its quantity till 
# he or she will type end it will continue taking input and then at last print the final bill
def display_menu(menu):
    for item, price in menu:
        print(f"{item}: {price}")
def calculate_bill(menu):
    bill = 0
    while True:
        s = input("Enter your order (or type 'end' to finish): ")
        if s.lower() == "end":
            break
        n = int(input("Enter your quantity: "))
        available = False
        for item, price in menu:
            if item.lower() == s.lower():
                available = True
                bill += price * n
                print(f"Total for {n} {s}(s): Rs {price * n}")
                break
        if not available:
            print("NOT AVAILABLE")
    return bill
def check():
    menu = [("Samosa", 15), ("Idli", 30), ("Maggie", 50), ("Dosa", 70), 
            ("Tea", 10), ("Coffee", 20), ("Sandwich", 35), ("ColdDrink", 25)]
    display_menu(menu)
    final_bill = calculate_bill(menu)
    print(f"\nFinal Bill: Rs {final_bill}")
check()   
# def test():
#     menu = [("Samosa", 15), ("Idli", 30), ("Maggie", 50), ("Dosa", 70), 
#         ("Tea", 10), ("Coffee", 20), ("Sandwich", 35), ("ColdDrink", 25)]
#     orders = [("Samosa", 2), ("Burger", 3)]
#     assert calculate_bill(menu) == 30
# test()
