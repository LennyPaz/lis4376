#!/usr/bin/env python3
"""SS3 - Python Sets"""
import functions as f


def main():
    """main function for set operations"""
    f.get_requirements()
    set1 = f.create_sets()
    f.add_to_set(set1)
    f.set_length_demo(set1)
    f.set_stats(set1)


if __name__ == "__main__":
    main()
