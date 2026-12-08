# -*- coding: utf-8 -*-
"""
Created on Wed Sep 29 18:28:44 2021

@author: marianne.bezaire
"""

import check50
import check50.c

@check50.check()
def exists():
    """queuellist.c exists"""
    check50.exists("queuellist.c")

@check50.check(exists)
def compiles():
    """queuellist.c compiles"""
    #check50.include("queue.h")
    #check50.run("echo '#include \"queuellist.c\"' | cat - queuellist.c > queue.c")
    #check50.c.compile("queue.c", lcs50=True)
    check50.c.compile("queuellist.c", lcs50=True)

@check50.check(compiles)
def linenums():
    """The linked list enqueues and dequeues correctly"""
    err_null = False
    try:
        check50.run("./queuellist").stdin("62").stdin("5").stdin("31").stdin("48").stdin("1001").stdout("62\n5\n31\n48\n1001\n")
    except Exception as ME:
        raise check50.Failure("Code failed due to error", help = repr(ME))
