from pathlib import Path
from typing import Dict


def p1():
    f = open("inputs/inputd1.txt", "r")
    hist = dict()
    for line in f.readlines():
        num = int(line.rstrip())
        if not num in hist:
            hist[num] = 0
        hist[num] += 1
    sorted_hist = dict(sorted(hist.items(), key=lambda item: item[1], reverse=True))
    res = list(sorted_hist.keys())[0] * list(sorted_hist.keys())[1] * list(sorted_hist.keys())[2]
    
    return res

def p2():
    f = open("inputs/inputd1.txt", "r")
    hist = dict()
    for line in f.readlines():
        num = int(line.rstrip())
        if not num in hist:
            hist[num] = 0
        hist[num] += 1
    sorted_hist = dict(sorted(hist.items(), key=lambda item: item[1], reverse=False))
    res = list(sorted_hist.keys())[0] * list(sorted_hist.keys())[1] * list(sorted_hist.keys())[2]

    return res

if __name__ == "__main__":
    print(f"p1: {p1()}")
    print(f"p2: {p2()}")
