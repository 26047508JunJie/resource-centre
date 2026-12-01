# ============================================================
# Resource Centre System
# ============================================================
MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

camera = [
    ["C001", "Nikon COOLPIX L32", AVAILABLE, ""],
    ["C002", "Canon PowerShot A4000 IS", AVAILABLE, ""],
    ["C003", "Olympus TG-6 Tough", AVAILABLE, ""],
]
laptop = [
    ["L001", "Lenovo Yoga Pro 7", AVAILABLE, ""],
    ["L002", "ASUS Vivobook", AVAILABLE, ""],
    ["L003", "HP Pavilion Plus 14", AVAILABLE, ""],
]

def go():
    choice = menu()
    while choice != 0:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()
        else:
            print("Invalid choice.")
        choice = menu()
    print("Good bye.")
def count_available(items):
    return sum(1 for item in items if item[2] == AVAILABLE)


def print_header(message):
    print("\n==============================================")
    print(message)
    print("==============================================")


def menu():
    while True:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        try:
            choice = int(input("Enter your choice >"))
        except ValueError:
            print("Invalid choice, please enter a number.\n")
            continue
        if MENU_MIN <= choice <= MENU_MAX:
            return choice
        print("Invalid choice, please enter again.\n")


def choose_item_type():
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    try:
        item_type = int(input("Enter option to select item type >"))
    except ValueError:
        return None
    if item_type == TYPE_CAMERA:
        return camera
    if item_type == TYPE_LAPTOP:
        return laptop
    return None


def add_item():
    print_header("Add an item")
    items = choose_item_type()
    if items is None:
        print("Invalid item type.")
        return
    tag = input("Enter asset tag >")
    description = input("Enter description >")
    items.append([tag, description, AVAILABLE, ""])
    print("Item added.")


def display_items():
    print_header("Display available items")
    found = False
    for items in (camera, laptop):
        for item in items:
            if item[2] == AVAILABLE:
                print(item[0], item[1])
                found = True
    if not found:
        print("No items are currently available.")


def loan_item():
    print_header("Loan an item")
    items = choose_item_type()
    if items is None:
        print("Invalid item type.")
        return
    for item in items:
        if item[2] == AVAILABLE:
            print(item[0], item[1])
    tag = input("Enter asset tag >")
    selected_item = next((item for item in items if item[0] == tag), None)
    if selected_item is None or selected_item[2] != AVAILABLE:
        print("Item not found or not available.")
        return
    due_date = input("Enter due date >")
    selected_item[2] = LOANED
    selected_item[3] = due_date
    print("Item", tag, "loaned out.")


def return_item():
    print_header("Return an item")
    items = choose_item_type()
    if items is None:
        print("Invalid item type.")
        return
    tag = input("Enter asset tag >")
    selected_item = next((item for item in items if item[0] == tag), None)
    if selected_item is None or selected_item[2] != LOANED:
        print("Loaned item not found.")
        return
    selected_item[2] = AVAILABLE
    selected_item[3] = ""
    print("Item", tag, "returned.")


def display_counts():
    print("Cameras available:", count_available(camera))
    print("Laptops available:", count_available(laptop))


def main():
    while True:
        choice = menu()
        if choice == MENU_MIN:
            print("Good bye.")
            break
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == MENU_MAX:
            display_counts()


if __name__ == "__main__":
    main()
    
