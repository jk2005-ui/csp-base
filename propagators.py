'''Constraint propagators for the CSC384 CSP framework.'''

def prop_BT(csp, newVar=None):
    '''Check only constraints that have become fully assigned.'''
    if newVar is None:
        return True, []
    for con in csp.get_cons_with_var(newVar):
        if con.get_n_unasgn() == 0:
            if not con.check([v.get_assigned_value() for v in con.get_scope()]):
                return False, []
    return True, []


def prop_FC(csp, newVar=None):
    '''Prune unsupported values when one variable remains unassigned.'''
    pruned = []
    constraints = csp.get_all_cons() if newVar is None else csp.get_cons_with_var(newVar)
    for con in constraints:
        remaining = con.get_unasgn_vars()
        if not remaining:
            if not con.check([v.get_assigned_value() for v in con.get_scope()]):
                return False, pruned
        elif len(remaining) == 1:
            var = remaining[0]
            for value in list(var.cur_domain()):
                values = [value if v is var else v.get_assigned_value()
                          for v in con.get_scope()]
                if not con.check(values):
                    var.prune_value(value)
                    pruned.append((var, value))
            if var.cur_domain_size() == 0:
                return False, pruned
    return True, pruned


def prop_FI(csp, newVar=None):
    '''Enforce generalized arc consistency using a constraint queue.'''
    from collections import deque
    queue = deque(csp.get_all_cons() if newVar is None
                  else csp.get_cons_with_var(newVar))
    queued = set(queue)
    pruned = []
    while queue:
        con = queue.popleft()
        queued.remove(con)
        for var in con.get_scope():
            # Assigned variables must also have support in the constraint.
            values = ([var.get_assigned_value()] if var.is_assigned()
                      else list(var.cur_domain()))
            for value in values:
                if not con.has_support(var, value):
                    if var.is_assigned():
                        return False, pruned
                    if var.in_cur_domain(value):
                        var.prune_value(value)
                        pruned.append((var, value))
                        if var.cur_domain_size() == 0:
                            return False, pruned
                        # A domain change may invalidate support elsewhere.
                        for other in csp.get_cons_with_var(var):
                            if other is not con and other not in queued:
                                queue.append(other)
                                queued.add(other)
    return True, pruned
