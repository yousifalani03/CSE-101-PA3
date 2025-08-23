from copy import deepcopy
import math
import numpy as np

## Name: Yousif Alani
## PID: A18562674

#######################################################
##############       QUESTION 1 HERE   ################
#######################################################
def myCount(L):
    n = len(L)
    if n <= 1:
        return 0, L[:]

    # set up stacks for splitting
    work = [(L,)]
    results = {}

    # do recursive split manually using stack
    while work:
        piece = work.pop()
        arr = piece[0]
        if len(arr) <= 1:
            results[id(arr)] = (0, arr[:])
        else:
            mid = len(arr)//2
            left = arr[:mid]
            right = arr[mid:]
            # push parent back later
            work.append(("merge", arr, left, right))
            work.append((left,))
            work.append((right,))

        # handle merge marker
        while work and isinstance(work[-1], tuple) and len(work[-1])>1 and work[-1][0]=="merge":
            _, arr, left, right = work.pop()
            leftCnt, leftSorted = results[id(left)]
            rightCnt, rightSorted = results[id(right)]

            i=j=0
            merged=[]
            cross=0
            while i < len(leftSorted) and j < len(rightSorted):
                if leftSorted[i] <= rightSorted[j]:
                    merged.append(leftSorted[i]); i+=1
                else:
                    merged.append(rightSorted[j]); j+=1
                    cross += (len(leftSorted)-i)
            merged.extend(leftSorted[i:])
            merged.extend(rightSorted[j:])

            results[id(arr)] = (leftCnt+rightCnt+cross, merged)

    return results[id(L)]


#########################################################
##############       QUESTION 2 HERE   ##################
#########################################################
def mySimplexLP(A, B, C):
    m = len(A)
    n = len(C)

    # build tableau with slack vars
    tab = []
    for r in range(m):
        tab.append(A[r][:] + [0]*m + [B[r]])
        tab[r][n+r] = 1  # slack identity

    # objective row (neg C for max)
    tab.append([-c for c in C] + [0]*m + [0])

    # pivot until done
    while True:
        # pick entering var (most negative in obj row)
        last = tab[-1]
        col = min(range(len(last)-1), key=lambda j: last[j])
        if last[col] >= 0:
            break  # done, no neg cost

        # pick leaving var (min ratio test)
        ratios = []
        for i in range(m):
            if tab[i][col] > 0:
                ratios.append((tab[i][-1]/tab[i][col], i))
        if not ratios:
            break  # unbounded

        _, row = min(ratios)
        pivot = tab[row][col]

        # normalize pivot row
        tab[row] = [v/pivot for v in tab[row]]

        # kill other entries in col
        for i in range(len(tab)):
            if i != row:
                factor = tab[i][col]
                tab[i] = [tab[i][j] - factor*tab[row][j] for j in range(len(tab[i]))]

    # pull results
    xVals = [0]*n
    slackVals = [0]*m
    for j in range(n):
        colVals = [tab[i][j] for i in range(m)]
        if colVals.count(1) == 1 and colVals.count(0) == m-1:
            row = colVals.index(1)
            xVals[j] = tab[row][-1]
    for j in range(m):
        colVals = [tab[i][n+j] for i in range(m)]
        if colVals.count(1) == 1 and colVals.count(0) == m-1:
            row = colVals.index(1)
            slackVals[j] = tab[row][-1]

    bestVal = tab[-1][-1]
    return xVals, slackVals, bestVal