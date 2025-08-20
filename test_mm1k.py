from markov_solver import CTMC

# This program demonstrates the M/M/1/K model

K=4             # max. customers in the system
lambd=0.5       # arrival rate
mu=1            # service rate

sz = (K+1)      
m = CTMC(sz)

# Add transitions (arrivals)
for i in range(0, sz-1):
    m.add_transition(i, i+1, lambd)

# Add transitions (services)
for i in range(0, sz-1):
    m.add_transition(i+1, i, mu)

# Let's have a look at the chain
m.print()

# Solve it now
p = m.solve()

# Some stats
print("\nruntime", m.stats_runtime, "s")
print("iterations", m.stats_iterations)

# Solution
print("\nProbabilities calculated by the solver:")
print(p)

print("\nTheoretical values from the well-known model:")
rho = lambd/mu
pL = []
pL.append( (1-rho)/(1-rho**(K+1)) )
for j in range(1, K+1): pL.append( pL[0] * rho**j )
print(pL)
