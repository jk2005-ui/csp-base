'''FunPuzz constraint satisfaction encodings.'''
from cspbase import CSP, Variable, Constraint
import itertools


def _make_grid(fpuzz_grid):
    n = fpuzz_grid[0][0]
    domain = list(range(1, n + 1))
    grid = [[Variable('V{}{}'.format(r + 1, c + 1), domain)
             for c in range(n)] for r in range(n)]
    csp = CSP('FunPuzz', [v for row in grid for v in row])
    return csp, grid


def binary_ne_grid(fpuzz_grid):
    '''Enforce unique values in each row and column using binary constraints.'''
    csp, grid = _make_grid(fpuzz_grid)
    n = len(grid)
    domain = range(1, n + 1)
    unequal = [(a, b) for a in domain for b in domain if a != b]
    for r in range(n):
        for c in range(n):
            for k in range(c + 1, n):
                row_con = Constraint('row_{}_{}_{}'.format(r, c, k),
                                     [grid[r][c], grid[r][k]])
                row_con.add_satisfying_tuples(unequal)
                csp.add_constraint(row_con)
                col_con = Constraint('col_{}_{}_{}'.format(r, c, k),
                                     [grid[c][r], grid[k][r]])
                col_con.add_satisfying_tuples(unequal)
                csp.add_constraint(col_con)
    return csp, grid


def nary_ad_grid(fpuzz_grid):
    '''Enforce row and column uniqueness with all-different constraints.'''
    csp, grid = _make_grid(fpuzz_grid)
    n = len(grid)
    valid = list(itertools.permutations(range(1, n + 1)))
    for i in range(n):
        for name, scope in [('row', grid[i]),
                            ('col', [grid[r][i] for r in range(n)])]:
            con = Constraint('{}_{}'.format(name, i), scope)
            con.add_satisfying_tuples(valid)
            csp.add_constraint(con)
    return csp, grid


def _cage_matches(values, target, operation):
    if operation == 0:
        return sum(values) == target
    if operation == 3:
        product = 1
        for v in values:
            product *= v
        return product == target
    # Subtraction and division may use any ordering of cage values.
    for ordering in set(itertools.permutations(values)):
        result = ordering[0]
        for v in ordering[1:]:
            if operation == 1:
                result -= v
            elif operation == 2:
                if v == 0 or result % v != 0:
                    break
                result //= v
            else:
                break
        else:
            if result == target:
                return True
    return False


def caged_csp(fpuzz_grid):
    '''Add cage arithmetic constraints to the binary grid encoding.'''
    csp, grid = binary_ne_grid(fpuzz_grid)
    n = len(grid)
    for i, cage in enumerate(fpuzz_grid[1:]):
        if len(cage) == 2:
            cells, target, operation = [cage[0]], cage[1], None
        else:
            cells, target, operation = cage[:-2], cage[-2], cage[-1]
        scope = [grid[cell // 10 - 1][cell % 10 - 1] for cell in cells]
        con = Constraint('cage_{}'.format(i), scope)
        candidates = itertools.product(range(1, n + 1), repeat=len(scope))
        valid = (values for values in candidates
                 if (values[0] == target if operation is None
                     else _cage_matches(values, target, operation)))
        con.add_satisfying_tuples(valid)
        csp.add_constraint(con)
    return csp, grid
