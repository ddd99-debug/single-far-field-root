"""Exact polynomial checks for R015 R_001 equation (5.4).

Standard-library only. No network, no floating point, no file writes.
This checks coefficient algebra, not the PDE theorem or a physical root.
Run: python results/R015_R/ALGEBRA_REPLAY_001.py
"""
import json

ZERO = (0, 0, 0, 0)


def const(n):
    return {} if n == 0 else {ZERO: n}


def var(j):
    e = [0, 0, 0, 0]
    e[j] = 1
    return {tuple(e): 1}


def add(*polys):
    out = {}
    for p in polys:
        for power, coefficient in p.items():
            out[power] = out.get(power, 0) + coefficient
    return {power: c for power, c in out.items() if c}


def scale(n, p):
    return {power: n * c for power, c in p.items() if n * c}


def mul(p, q):
    out = {}
    for ep, cp in p.items():
        for eq, cq in q.items():
            e = tuple(x + y for x, y in zip(ep, eq))
            out[e] = out.get(e, 0) + cp * cq
    return {power: c for power, c in out.items() if c}


def matadd(*mats):
    return [[add(*(m[i][j] for m in mats)) for j in range(2)]
            for i in range(2)]


def matscale(p, m):
    return [[mul(p, m[i][j]) for j in range(2)] for i in range(2)]


def matmul(a, b):
    return [[add(*(mul(a[i][l], b[l][j]) for l in range(2)))
             for j in range(2)] for i in range(2)]


def trans(m):
    return [[m[j][i] for j in range(2)] for i in range(2)]


def det(m):
    return add(mul(m[0][0], m[1][1]), scale(-1, mul(m[0][1], m[1][0])))


def adj(m):
    return [[m[1][1], scale(-1, m[0][1])],
            [scale(-1, m[1][0]), m[0][0]]]


def equal_mat(a, b):
    return all(a[i][j] == b[i][j] for i in range(2) for j in range(2))


def specialize(p, images):
    out = {}
    for power, c in p.items():
        term = const(c)
        for image, exponent in zip(images, power):
            for _ in range(exponent):
                term = mul(term, image)
        out = add(out, term)
    return out


def main():
    a, b, c, d = (var(j) for j in range(4))
    one = const(1)
    identity = [[one, {}], [{}, one]]
    B = [[a, b], [c, d]]
    tr = add(a, d)
    determinant = det(B)
    J = add(one, tr, determinant)
    C = matadd(matscale(tr, identity), matscale(const(-1), B))
    A1 = matadd(matscale(tr, identity), matscale(const(-1), B),
                matscale(const(-1), trans(B)))
    numerator = matadd(matmul(C, trans(C)),
                       matscale(scale(-1, determinant), identity),
                       matscale(scale(-1, add(tr, determinant)), A1))
    adj_I_B = adj(matadd(identity, B))
    lhs = matmul(adj_I_B, trans(adj_I_B))
    rhs = matadd(matscale(J, matadd(identity, A1)), numerator)
    predicates = {
        "det_I_plus_B_equals_1_trace_det": det(matadd(identity, B)) == J,
        "C_is_adj_B": equal_mat(C, adj(B)),
        "adj_I_plus_B_equals_I_plus_C": equal_mat(adj_I_B, matadd(identity, C)),
        "quadratic_metric_numerator_identity_all_four_entries": equal_mat(lhs, rhs),
        "linear_metric_is_symmetric": equal_mat(A1, trans(A1)),
        "linear_metric_is_traceless_in_dimension_two": add(A1[0][0], A1[1][1]) == {},
    }
    # B=t I with t represented by the first formal variable; no evaluation.
    dilation = [a, {}, {}, a]
    predicates["dilation_metric_correction_is_exactly_zero"] = all(
        specialize(p, dilation) == {}
        for row in numerator for p in row
    ) and all(specialize(p, dilation) == {} for row in A1 for p in row)
    predicates["dilation_J_equals_one_plus_t_squared"] = (
        specialize(J, dilation) == mul(add(one, a), add(one, a))
    )
    print(json.dumps({
        "arithmetic": "exact integers in Z[a,b,c,d]",
        "scope": "coefficient identity only; no PDE or physical-root certification",
        "predicates": predicates,
        "all_pass": all(predicates.values()),
    }, indent=2))
    if not all(predicates.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
