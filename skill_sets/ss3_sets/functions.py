"""SS3 - Functions for Python Sets"""


def get_requirements():
    """prints the program requirements"""
    print("Python Sets - like mathematical sets!")
    print()
    print("Program Requirements:")
    print("Developer: Lenny Paz")
    print("1. Sets (Python data structure): mutable, heterogeneous, unordered sequence of elements, CANNOT contain duplicate values.")
    print("2. Sets are mutable/changeable--that is, can insert, update, delete.")
    print("3. While sets are mutable/changeable, they *cannot* contain other mutable items like list, set, or dictionary--")
    print("\tthat is, elements contained in set must be immutable.")
    print("4. Also, since sets are unordered, CANNOT use indexing (or, slicing) to access, update, or delete elements.")
    print("5. Two methods to create sets:")
    print("\ta. Create set using curly brackets {set}: set1 = {include below set elements here...}")
    print("\tb. Create set using  set() function: set1 = set(<iterable>)")
    print()
    print("\tExamples:")
    print("\tset2 = set([include below set elements here...]) # set with list")
    print("\tset3 = set((include below set elements here...)) # set with tuple")
    print('\tNote: An "iterable" is *any* object, which can be iterated over--that is, lists, tuples, or even strings.')
    print("6. Backward-engineer the following program.")
    print()


def create_sets():
    """creates sets in different ways and prints them, returns set1"""
    print('***Note***: All three sets below print as "sets" (i.e., curly brackets), *regardless* of how they were created!')
    print()

    # create set using curly brackets
    set1 = {2, 'test', 3.14, True}
    print("Print set1 created using curly brackets:")
    print('Note: Following values used: 2, "test", 3.14, True')
    print("Note: Value sequence *used* not guaranteed!")
    print(set1)
    print()

    print("Print set1 type:")
    print(type(set1))
    print()

    # create set from a list
    set2 = set([2, 'test', 3.14, True])
    print("Print set2 created using set() function with list:")
    print(set2)
    print()

    print("Print set2 type:")
    print(type(set2))
    print()

    # create set from a tuple
    set3 = set((2, 'test', 3.14, True))
    print("Print set3 created using set() function with tuple:")
    print(set3)
    print()

    print("Print set3 type:")
    print(type(set3))
    print()

    return set1


def add_to_set(set1):
    """adds elements to set1 using add() and update()"""
    print("Display number of set1 elements:")
    print(len(set1))
    print()

    # add one element
    set1.add(5)
    print("Add set element (5) using add() method:")
    print(set1)
    print()

    print("Display number of set1 elements:")
    print(len(set1))
    print()

    # add several elements at once, duplicates are ignored (True==1)
    set1.update([1, 2, 3, 4])
    print("Display updated set1 elements:")
    print("Note: Updated with following values: 1, 2, 3, 4")
    print("Note: Sets can ONLY contain unique elements! (Note: True=1, and value 2 already exist!)")
    print(set1)
    print()

    print("Display number of set1 elements:")
    print(len(set1))
    print()


def set_length_demo(set1):
    """demonstrates set length with discard() and remove()"""
    set1.discard(4)
    print("Discard 4:")
    print(set1)
    print()

    print("Length of set1:")
    print(len(set1))
    print()

    set1.remove('test')
    print("Remove 'test':")
    print(set1)
    print()

    print("Length of set1:")
    print(len(set1))
    print()

    print("Note: When deleting set element that doesn't exist, discard() ignores it, but remove() raises KeyError!")
    print()


def set_stats(set1):
    """displays min, max, sum and clears set1"""
    print("Display minimum value (Note: True=1):")
    print(min(set1))
    print()

    print("Display maximum value:")
    print(max(set1))
    print()

    print("Display set1 elements:")
    print(set1)
    print()

    print("Display sum of values (*must* be numeric, or able to convert to numeric):")
    print(sum(set1))
    print()

    # clear set1
    set1.clear()
    print("Delete all set elements:")
    print(set1)
    print()

    print("Length of set1:")
    print(len(set1))
