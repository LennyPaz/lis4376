"""SS2 - Functions for Python Tuples"""


def get_requirements():
    """prints the program requirements"""
    print("Python Tuples")
    print()
    print("Program Requirements:")
    print("Developer: Lenny Paz")
    print("1. Tuples (Python data structure): *immutable* (cannot be changed!), ordered sequence of elements.")
    print("2. Tuples are immutable/unchangeable--that is, cannot insert, update, delete.")
    print("\tNote: can reassign or delete an *entire* tuple--but, *not* individual items or slices.")
    print("3. Create tuple using parentheses (tuple): tuple = (include below list elements here...)")
    print('4. Reassign tuple with, and w/o parentheses (), aka tuple "packing."')
    print("5. Use tuple (unpacking), that is, assign values from tuple to sequence of variables:  elem1, elem2, elem3, elem4 = my_tuple")
    print("6. Backward-engineer the following program.")
    print()


def get_tuple():
    """creates and returns my_tuple"""
    my_tuple = (1, 'test', 3.14, True)
    return my_tuple


def unpack_tuple(my_tuple):
    """unpacks the tuple and prints each element"""
    print("Print my_tuple:", my_tuple)
    print()

    elem1, elem2, elem3, elem4 = my_tuple
    print("Print my_tuple unpacking:")
    print(f"elem1={elem1}, elem2={elem2}, elem3={elem3}, elem4={elem4}")
    print()


def count_tuple(my_tuple):
    """displays the number of elements in the tuple"""
    print("Display number of my_tuple elements:")
    print(len(my_tuple))
    print()


def parse_tuple(my_tuple):
    """displays index access and slicing"""
    # access 3rd element by index
    print("Print third element in my_tuple:")
    print(my_tuple[2])
    print()

    # slice 2nd and 3rd elements (stop index is not included)
    print('Print "slice" of my_tuple (second and third elements):')
    print(my_tuple[1:3])
    print()


def reassign_tuple(my_tuple):
    """reassigns the entire tuple, with and without parentheses, and returns it"""
    my_tuple = (1, 2, 3, 4)
    print("Reassign my_tuple using parentheses.")
    print("Print reassigned my_tuple:")
    print(my_tuple)
    print()

    my_tuple = 5, 6, 7, 8
    print('Reassign my_tuple using "packing" method (no parentheses).')
    print("Print reassigned my_tuple:")
    print(my_tuple)
    print()

    return my_tuple


def remove_tuple(my_tuple):
    """deletes the tuple using del"""
    del my_tuple
    print("Delete my_tuple:")
    print("Note: will generate error, if trying to print after delete, as it no longer exists.")
