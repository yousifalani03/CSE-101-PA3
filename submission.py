from copy import deepcopy
import math
import numpy as np

## Name:
## PID:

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
  '''
    Todo: Implement the Simplex algorithm.

    Input:
        A: an m x n array of integers
        B: an m-item list of integers
        C: an n-item list of integers
    
    return:
        optimal: array of length n with optimal values for x1, ..., xn
        slack: array of length m with slack variable values for s1, ..., sm
        value: objective value of the optimal solution
  
  '''