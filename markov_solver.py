#
# Simple Markov Chain solver
# 2025 Ricardo Lent (rlent@uh.edu)
#

from numpy import ones, zeros, empty
import scipy.sparse as sp
from scipy.linalg import norm
import time


class CTMC:

    def __init__(self, num_states):
        self.Q = sp.dok_matrix((num_states,num_states))
        self.num_states = num_states
        self.stats_runtime = 0
        self.stats_iterations  = 0
        
        
    def add_transition(self, frm, to, value):
        self.Q[frm, to]= value

    
    def solve(self):
        e0 = time.time()
        self.Q.setdiag( -self.Q*ones(self.num_states) )
        # Compute a suitable stochastic matrix by means of uniformization
        l = min(self.Q.values())*1.001  # avoid periodicity, see trivedi's book
        P = sp.eye(self.num_states) - self.Q/l
        # compute Pi
        P =  P.tocsr()
        pi = zeros(self.num_states);  pi1 = zeros(self.num_states)
        pi[0] = 1;
        n = norm(pi - pi1,1); i = 0;
        while n>1e-9 and i < 1e5:
            pi1 = pi*P
            pi = pi1*P   # avoid copying pi1 to pi
            n = norm(pi - pi1,1); i += 1
        #print("Method 1: ", time.time() - e0, i)
        self.stats_runtime = time.time() - e0
        self.stats_iterations = i
        return pi
        
    
    def print(self):
        buf = ""
        for i in range(self.num_states):
            for j in range(self.num_states):
                buf += "%.2f  " % self.Q[i,j]
            buf += "\n"
        print(buf)
    

