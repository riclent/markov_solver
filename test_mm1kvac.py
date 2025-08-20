# This program demonstrates the M/M/1/K model with vacations, which approximates the behavior of a DTN link, i.e., link with disruptions

# Reference: R. Lent, “Analysis of bundle throughput over LTP,” in 2018 IEEE 43rd Conference on Local Computer Networks (LCN), Oct 2018, pp. 271--274.

import sys
import pylab as plt
import numpy as np

from markov_solver import CTMC


K=1000          # queue length
V=1000          # average vacation duration
C=100           # average contact duration


def run_solver(lambd, C, V, K):

    mu=1

    nu = 1/C            # rate entering vacations
    CapLambd =  1/V     # rate entering contact
    sz = (K+1)*2

    m = CTMC(sz)

    # set nu
    for i in range(0, sz, 2):
        j=i+1
        m.add_transition(i, j, nu)

    # set CapLambd
    for i in range(1, sz, 2):
        j=i-1
        m.add_transition(i, j, CapLambd)

    # set lambda
    for i in range(0, sz-2):
        j=i+2
        m.add_transition(i, j, lambd)

    for i in range(2, sz, 2):
        j=i-2
        m.add_transition(i, j, mu)

    p = m.solve()

    #m.print()
    #print(p)

    N = 0
    for i in range(1, K+1):
        N += i*(p[2*i]+p[2*i+1])
        # print(">", i, (p[2*i]+p[2*i+1]))

    ploss=p[2*K]+p[2*K+1]
    efflambd = lambd*(1-ploss)
    T = N/efflambd

    return T, N, efflambd, ploss


print("# lambda T N thruput ploss")
for lambd in np.arange(0.05, 1.05, 0.05):
    T, N, efflambd, ploss = run_solver(lambd, C, V, K)
    print(lambd, T, N, efflambd, ploss)

