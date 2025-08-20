# Markov Chain Solver

## Overview

This repository contains a lightweight numerical solver in Python for computing the state probabilities of Continuous-Time Markov Chains (CTMCs). The solver is designed for educational and research purposes, offering a simple interface for modeling and analyzing stochastic systems.

### Features

- Solves CTMCs using matrix-based numerical methods
- Includes two sample programs:
  - **M/M/1 Queue Model**: Computes state probabilities for a basic single-server queue
  - **Vacation Model**: Simulates a system with server vacations, suitable for modeling link transmissions affected by long-term disruptions

## Installation

-  Install dependencies `scipy.linalg` and `scipy.sparse`:
	- `pip install scipy.linalg`
	- `pip install scipy.sparse`

- Clone the repository:  
    - `git clone https://github.com/riclent/markov-chain-solver.git`
    - `cd markov-chain-solver`
    - 
## Getting Started

To run the example programs, just invoke: 

- `python  test_mm1k.py`, or
- `python test_mm1kvac.py`

## Citation & Acknowledgement

If you find this software useful in your research or publications, I would be grateful if you consider citing one or both of following papers:

- R. Lent, “Analysis of bundle throughput over LTP,” in 2018 IEEE 43rd Conference on Local Computer Networks (LCN), Oct 2018, pp. 271–274.

- R. Lent, “Analysis of the block delivery time of the Licklider Transmission Protocol,” IEEE Transactions on Communications, vol. 67, no. 1, pp. 518–526, Jan 2019.

## License

This project is released under the MIT License. 