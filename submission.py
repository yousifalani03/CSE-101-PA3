from copy import deepcopy
import math
import numpy as np

## Name:
## PID:

#######################################################
##############       QUESTION 1 HERE   ################
#######################################################
def myCount(L):

  '''
    Todo: Write an algorithm that solves the counting inversion problem.

    Input:
        List[int] L: a non-empty array of distinct integers
        
    Output:
        (inversions, sortedArray): A pair of the following elements in the exact order:
        inversions: number of inversions in L - int  
        sortedArray: a sorted array containing the elements of L - List[int]
    
  '''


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