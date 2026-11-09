# Constraint Satisfaction Problems — Python

**Language:** Python  
**Key Concepts:** Constraint Satisfaction, Backtracking Search, Constraint Propagation, Generalized Arc Consistency

## Project Overview

This project explores constraint satisfaction problems (CSPs), a foundational concept in artificial intelligence and combinatorial optimization.

The implementation uses a CSP framework to model problems through variables, domains, and constraints, and applies different propagation techniques to reduce the search space.

The project also includes constraint-based representations of arithmetic grid puzzles.

## Key Features

- **Backtracking Search:** Checks fully assigned constraints during search.
- **Forward Checking:** Prunes domain values that violate constraints with one remaining unassigned variable.
- **Generalized Arc Consistency:** Uses a constraint queue to propagate domain reductions across related variables.
- **Binary Constraint Modelling:** Represents row and column uniqueness through pairwise inequality constraints.
- **N-ary Constraints:** Models row and column uniqueness using all-different constraints.
- **Arithmetic Cage Constraints:** Supports addition, subtraction, multiplication, and division conditions for grid puzzles.

## Technical Implementation

### Constraint Propagation

The `propagators.py` module implements three propagation methods:

- `prop_BT`: Validates constraints when their variables have been fully assigned.
- `prop_FC`: Performs forward checking and removes inconsistent values from variable domains.
- `prop_FI`: Enforces generalized arc consistency using a queue of constraints, repeatedly checking value support.

### Puzzle Modelling

The `puzzle_csp.py` module provides three constraint encodings:

- `binary_ne_grid()` — Uses binary not-equal constraints.
- `nary_ad_grid()` — Uses n-ary all-different constraints.
- `caged_csp()` — Adds arithmetic cage constraints to the grid model.

These approaches demonstrate different ways to represent the same underlying constraint satisfaction problem.

### CSP Framework

The `cspbase.py` module provides the underlying infrastructure for variables, domains, constraints, and backtracking search.

The `csp_sample_run.py` module contains example CSPs, including an N-Queens formulation.

## Skills Demonstrated

- Artificial intelligence search techniques
- Constraint propagation and domain pruning
- Generalized arc consistency
- Combinatorial problem-solving
- Recursive search and backtracking
- Queue-based algorithms
- Constraint modelling and problem representation
- Python programming

## Repository Structure

```text
csp-base/
├── cspbase.py
├── propagators.py
├── puzzle_csp.py
└── csp_sample_run.py
```
