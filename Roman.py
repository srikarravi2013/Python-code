#!/usr/bin/env python3

def numeral(x):
    x = int(input("Enter a number: "))
    numerals = {
        1: "I",
        5: "V",
        9: "IX",
        10: "X",
        50: "L",
        100: "C",
        500: "D",
        1000: "M",
    }

    if x in numerals:
        return numerals[x]   


x = int(input("Enter a number: "))

print(numeral(x))
