from pathlib import Path
from typing import Dict


def p1():
    f = open("inputs/inputd2.txt", "r")
    pattern = "roygbv"
    cur_pindex = 0
    dist = 0
    for char in f.readline().rstrip():
        while 1:
            dist += 1
            cur_pindex += 1
            if cur_pindex >= len(pattern):
                cur_pindex = 0
            if pattern[cur_pindex] == char:
                break

    return dist

def p2():
    f = open("inputs/inputd2.txt", "r")
    pattern = "roygbv"
    occurances = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    
    # count color occurances
    for char in f.readline().rstrip():
        if char not in occurances:
            occurances[char] = 0
        occurances[char] += 1

    rearranged = (
        occurances['r'] * 'r' + 
        occurances['v'] * 'v' + 
        occurances['b'] * 'b' + 
        occurances['g'] * 'g' + 
        occurances['y'] * 'y' + 
        occurances['o'] * 'o')

    pattern = "roygbv"
    cur_pindex = 0
    dist = 0
    for char in rearranged:
        while 1:
            dist += 1
            cur_pindex += 1
            if cur_pindex >= len(pattern):
                cur_pindex = 0
            if pattern[cur_pindex] == char:
                break

    return dist
    

    return 42

if __name__ == "__main__":
    print(f"p1: {p1()}")
    print(f"p2: {p2()}")
