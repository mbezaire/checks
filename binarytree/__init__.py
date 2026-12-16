# -*- coding: utf-8 -*-
"""
Created on Wed Sep 29 18:28:44 2021

@author: marianne.bezaire
"""

import check50
import check50.c
import random

@check50.check()
def exists():
    """binarytree.c was submitted"""
    check50.exists("binarytree.c")

@check50.check(exists)
def compiles():
    """binarytree.c compiles"""
    check50.c.compile("binarytree.c", lcs50=True)

@check50.check(compiles)
def runs2():
    """binarytree.c prints a list of numbers in order"""
    nums = ""
    numbers = []
    for _ in range(random.randint(5,8)):
        numbers.append(random.randint(5, 121))
        nums += " " + str(numbers[-1])

    numbers.sort()
    numstr = ""
    for item in numbers:
        numstr += str(item) + " "
    check50.c.run("./binarytree" + nums).stdout(numstr.strip()).exit(0)


@check50.check(runs2)
def runs():
    """binarytree.c uses memory wisely"""
    nums = ""
    numbers = []
    for _ in range(random.randint(5,8)):
        numbers.append(random.randint(5, 121))
        nums += " " + str(numbers[-1])

    nums += " " + str(numbers[-1])
    numbers.sort()

    numstr = ""
    for item in numbers:
        numstr +=  str(item) + " "

    check50.c.valgrind("./binarytree" + nums).stdout(numstr.strip()).exit(0)

@check50.check(runs)
def runs3():
    """binarytree.c searches well"""
    check50.include("test_time.c")
    with open('binarytree.c') as f:
        data = f.read()

    data = data.replace("int main(void)","void other()")
    with open('binarytree.c','w') as f:
        f.write(data)


    check50.run("clang -c binarytree.c").stdout() #.exit(0)
    check50.c.compile("test_time.c", lcs50=True)
    check50.c.run("./test_time").stdout("Searching for 0, expected 0 and got 0\nSearching for 1, expected 1 and got 0\nSearching for 2, expected 0 and got 0\nSearching for 10, expected 0 and got 0\nSearching for 11, expected 1 and got 0\nSearching for 12, expected 1 and got 0\nSearching for 13, expected 0 and got 0\nSearching for 23, expected 0 and got 0\nSearching for 24, expected 1 and got 0\nSearching for 25, expected 0 and got 0\nSearching for 35, expected 0 and got 0\nSearching for 38, expected 1 and got 0\nSearching for 40, expected 0 and got 0\nSearching for 50, expected 1 and got 0\nSearching for 60, expected 0 and got 0\nSearching for 100, expected 0 and got 0\nSearching for 302, expected 1 and got 0\nSearching for 303, expected 0 and got 0\n").exit(0)
