#!/usr/bin/env python3
"""
verify_hodge_frames_and_weil.py -- Standalone exact rational & exterior-algebra
verifier for the Hodge Dual-Frame Projector, Cubic-Fourfold Tangent Map,
K3 Diagonal Projector, and Abelian Fourfold Weil Classes.

The five checks use the following examples:
  H1. Cubic fourfold plane lattice G = [[3,1],[1,3]] (det = 8): exact rational
      projector P_Z = G^{-1} G = I_2, hyperplane-invisible class v = (-1, 3)
      satisfying <v, h^2> = 0 and <v, v> = 24; failing twin: hyperplane-only
      reading collapses v to 0 despite <v, v> = 24 != 0.
  H2. Explicit Fermat cubic plane tangent map f|_P + 3 sum_{i=1}^3 u_i^2 l_i = 0:
      the 10 x 9 matrix over Q has rank 9. The sole missing monomial
      u_1 u_2 u_3 spans its cokernel. Proposition 3(b) uses this local
      calculation in its argument about the incidence family.
  H3. Exact rational exterior algebra Lambda^*(Z^8) verification of both Weil
      classes on A = E^4 (E = C/(Z+iZ), action (i,i,-i,-i)):
      C_{13}C_{24} - B_{13}B_{24} and B_{13}C_{24} + C_{13}B_{24} equal Re(Omega)
      and Im(Omega) coefficient by coefficient.
  H4. A three-sheet trace allows an integral diagonal part precisely when the
      sum is divisible by three. Check the rational split and the K3 projector.
  H5. Compute multiplication ranks and evaluate cup products on oriented faces.
"""
from __future__ import annotations

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")


from fractions import Fraction
from itertools import combinations, product
from math import isqrt
import sys


def rat_rank(mat):
    """Exact Gaussian-elimination rank over Q (list of lists of Fraction)."""
    A = [[Fraction(x) for x in row] for row in mat]
    rows, cols = len(A), len(A[0])
    rk = 0
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if A[r][c] != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        pv = A[rk][c]
        A[rk] = [x / pv for x in A[rk]]
        for r in range(rows):
            if r != rk and A[r][c] != 0:
                fac = A[r][c]
                A[r] = [A[r][j] - fac * A[rk][j] for j in range(cols)]
        rk += 1
    return rk


def check_h1_cubic_fourfold_frame():
    """H1: Exact cubic fourfold plane lattice G = [[3,1],[1,3]] and hyperplane-blind twin."""
    G = [[Fraction(3), Fraction(1)], [Fraction(1), Fraction(3)]]
    det = G[0][0] * G[1][1] - G[0][1] * G[1][0]
    assert det == 8
    Ginv = [[Fraction(3, 8), Fraction(-1, 8)], [Fraction(-1, 8), Fraction(3, 8)]]
    # Check Ginv * G == I_2:
    prod = [[sum(Ginv[i][k] * G[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert prod == [[1, 0], [0, 1]]
    # Hyperplane-invisible algebraic class v = 3[P] - h^2 = (-1, 3):
    v = [Fraction(-1), Fraction(3)]
    Gv = [sum(G[i][j] * v[j] for j in range(2)) for i in range(2)]
    pair_h2 = Gv[0]
    self_int = sum(v[i] * Gv[i] for i in range(2))
    assert pair_h2 == 0 and self_int == 24
    # Exchanging the two basis coefficients preserves the square because
    # the matrix is symmetric under that exchange. The hyperplane pairing
    # changes from zero to eight.
    swapped = list(reversed(v))
    Gswapped = [sum(row[j] * swapped[j] for j in range(2)) for row in G]
    assert sum(x * y for x, y in zip(swapped, Gswapped)) == self_int
    assert Gswapped[0] == 8

    def compatible_classes(degree, square):
        quotient, remainder = divmod(3 * square - degree**2, 8)
        if remainder or quotient < 0:
            return set()
        root = isqrt(quotient)
        if root**2 != quotient:
            return set()
        return {((degree-y)//3, y) for y in {root, -root} if (degree-y) % 3 == 0}

    alternatives = compatible_classes(0, 24)
    assert alternatives == {(-1, 3), (1, -3)}
    assert {G[1][0]*x + G[1][1]*y for x,y in alternatives} == {-8, 8}
    assert compatible_classes(8, 24) == {(3, -1)}
    assert compatible_classes(3, 3) == {(1, 0)}
    for degree, square in ((1, 0), (1, 1), (0, 8)):
        assert not compatible_classes(degree, square)
    return (f"H1 PASS: square {self_int}, hyperplane degree {pair_h2}: two classes, "
            f"distinguished by plane pairings +8 and -8. At degree {Gswapped[0]} "
            "the same square admits only 3h² - [P] in this integral span.")


def check_h2_fermat_tangent_rank9():
    """H2: Exact 10x9 Fermat-plane tangent map has rank 9 and unique missing monomial u1*u2*u3."""
    # Coordinates 0,1,2 denote u; 3,4,5 denote v. On the marked
    # plane v=-u, combine every term with the same restricted monomial.
    def on_plane(terms):
        coefficients = {}
        for coefficient, variables in terms:
            monomial = tuple(sorted(i % 3 for i in variables))
            sign = (-1) ** sum(i >= 3 for i in variables)
            coefficients[monomial] = coefficients.get(monomial, 0) + sign * coefficient
        return {key: value for key, value in coefficients.items() if value}

    fermat = [(1, (i, i, i)) for i in range(6)]
    cubic = (0, 1, 2)
    assert on_plane(fermat) == {}
    # These are the coefficients of t in two cubic pencils. The
    # identities hold at every t, including their common Fermat fiber.
    assert on_plane([(1, cubic), (1, (3, 1, 2))]) == {}
    assert on_plane([(1, cubic)]) == {cubic: 1}
    # All 10 cubic monomials in (u1, u2, u3) indexed by exponent triples (a,b,c), a+b+c=3:
    monomials = [(a, b, 3 - a - b) for a in range(4) for b in range(4 - a)]
    assert len(monomials) == 10
    idx = {m: i for i, m in enumerate(monomials)}
    # 9 parameters: 3 linear forms l_i(u) = c_{i,1} u1 + c_{i,2} u2 + c_{i,3} u3 (i=1,2,3)
    # contributing 3 * u_i^2 * l_i(u):
    mat = [[Fraction(0)] * 9 for _ in range(10)]
    col = 0
    for i in range(3):
        for j in range(3):
            exp = [0, 0, 0]
            exp[i] += 2
            exp[j] += 1
            mat[idx[tuple(exp)]][col] = Fraction(3)
            col += 1
    rk = rat_rank(mat)
    assert rk == 9
    # Check u1*u2*u3 = (1,1,1) row is identically zero (unique missing monomial!):
    row_111 = mat[idx[(1, 1, 1)]]
    assert all(x == 0 for x in row_111)
    # On the plane, u1²u2 is nonzero but the first linear form can cancel it.
    movable = (0, 0, 1)
    assert on_plane([(1, movable)]) == {movable: 1}
    direction = [Fraction(m == (2, 1, 0)) for m in monomials]
    assert all(value - row[1] / 3 == 0 for row, value in zip(mat, direction))
    # Add u1u2u3 to the same direction. It survives every plane motion.
    obstructed = [v + int(m == (1, 1, 1)) for v, m in zip(direction, monomials)]
    movable_rank = rat_rank([row + [v] for row, v in zip(mat, direction)])
    mixed_rank = rat_rank([row + [v] for row, v in zip(mat, obstructed)])
    pure_rank = rat_rank([row + [w - v] for row, w, v in zip(mat, obstructed, direction)])
    assert movable_rank == rk and mixed_rank == pure_rank == len(monomials)
    return ("H2 PASS: the marked plane lies on the Fermat cubic; the two pencil "
            f"directions restrict to 0 and u1*u2*u3. The tangent map has rank {rk}. "
            f"Adjoining u1²u2 keeps rank {movable_rank}; adjoining u1*u2*u3 alone "
            f"or together with u1²u2 raises it to {mixed_rank}.")


def check_h3_weil_classes_exact_exterior():
    """H3: Exact exterior-algebra verification of both divisor-intersection Weil classes on E^4."""
    # Basis of H^1(E^4, Q) = Q^8: e_0..e_7 = (dx1, dy1, dx2, dy2, dx3, dy3, dx4, dy4).
    # Represent exterior algebra elements over Q[i] as dict {bitmask: (re_frac, im_frac)}.
    def c_add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def c_mul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def wedge(A, B):
        out = {}
        for ma, ca in A.items():
            for mb, cb in B.items():
                if ma & mb:
                    continue
                # Sign = (-1)^{#{(p in ma, q in mb) : p > q}}
                inv = 0
                for p in range(8):
                    if ma & (1 << p):
                        inv += bin(mb & ((1 << p) - 1)).count("1")
                sign = -1 if (inv & 1) else 1
                m = ma | mb
                val = c_mul(ca, cb)
                if sign < 0:
                    val = (-val[0], -val[1])
                prev = out.get(m, (Fraction(0), Fraction(0)))
                nv = c_add(prev, val)
                if nv == (0, 0):
                    out.pop(m, None)
                else:
                    out[m] = nv
        return out

    def lin_comb(terms):
        out = {}
        for coef, form in terms:
            for m, v in form.items():
                nv = c_add(out.get(m, (Fraction(0), Fraction(0))), c_mul(coef, v))
                if nv == (0, 0):
                    out.pop(m, None)
                else:
                    out[m] = nv
        return out

    def dx(j):
        return {1 << (2 * (j - 1)): (Fraction(1), Fraction(0))}

    def dy(j):
        return {1 << (2 * (j - 1) + 1): (Fraction(1), Fraction(0))}

    ONE = (Fraction(1), Fraction(0))
    I = (Fraction(0), Fraction(1))
    MONE = (Fraction(-1), Fraction(0))
    MI = (Fraction(0), Fraction(-1))

    dz = {j: lin_comb([(ONE, dx(j)), (I, dy(j))]) for j in range(1, 5)}
    dzb = {j: lin_comb([(ONE, dx(j)), (MI, dy(j))]) for j in range(1, 5)}

    # Subtract the two factor contributions from the pullback of the area form.
    # Their coefficients are 1 and |s|^2, respectively.
    # For s=1: (dx_j + dx_k) ^ (dy_j + dy_k) - dx_j^dy_j - dx_k^dy_k = dx_j^dy_k + dx_k^dy_j  (= C_{jk})
    # For s=i: (dx_j - dy_k) ^ (dy_j + dx_k) - dx_j^dy_j - dx_k^dy_k = dx_j^dx_k - dy_k^dy_j = dx_j^dx_k + dy_j^dy_k (= B_{jk})
    def C_div(j, k):
        return lin_comb([(ONE, wedge(dx(j), dy(k))), (ONE, wedge(dx(k), dy(j)))])

    def B_div(j, k):
        return lin_comb([(ONE, wedge(dx(j), dx(k))), (ONE, wedge(dy(j), dy(k)))])

    # Verify exact identity dz_j ^ dzb_k = B_{jk} - i C_{jk}:
    for j, k in ((1, 3), (2, 4)):
        # Pull dx and dy back along z_j + (a+bi) z_k before taking the
        # product. The degree on the kth factor is a²+b².
        for a, b in ((0, 0), (1, 0), (0, 1), (1, 1), (-2, 1)):
            real = lin_comb([(ONE, dx(j)), ((a, 0), dx(k)), ((-b, 0), dy(k))])
            imag = lin_comb([(ONE, dy(j)), ((b, 0), dx(k)), ((a, 0), dy(k))])
            mixed = lin_comb([(ONE, wedge(real, imag)),
                              (MONE, wedge(dx(j), dy(j))),
                              ((-(a*a + b*b), 0), wedge(dx(k), dy(k)))])
            assert mixed == lin_comb([((a, 0), C_div(j, k)), ((b, 0), B_div(j, k))])
        lhs = wedge(dz[j], dzb[k])
        rhs = lin_comb([(ONE, B_div(j, k)), (MI, C_div(j, k))])
        assert lhs == rhs, f"H3 divisor identity failed at ({j},{k})"

    # For z -> s*i*z the pullback sends dx to -s*dy and dy to s*dx.
    basis_images = []
    for j, s in enumerate((1, 1, -1, -1), start=1):
        basis_images.extend((lin_comb([((-s, 0), dy(j))]), lin_comb([((s, 0), dx(j))])))

    def pullback(form):
        terms = []
        for mask, coefficient in form.items():
            image = {0: ONE}
            for axis, basis_image in enumerate(basis_images):
                if mask & (1 << axis):
                    image = wedge(image, basis_image)
            terms.append((coefficient, image))
        return lin_comb(terms)

    # The eigenvalue +i belongs to each one-form. Their product has eigenvalue i^4 = 1.
    for factor in (dz[1], dz[2], dzb[3], dzb[4]):
        assert pullback(factor) == lin_comb([(I, factor)])
    Omega = wedge(wedge(dz[1], dz[2]), wedge(dzb[3], dzb[4]))
    assert pullback(Omega) == Omega
    # Conjugating just the last factor changes the sign of the pullback.
    changed = wedge(wedge(dz[1], dz[2]), wedge(dzb[3], dz[4]))
    assert changed and pullback(changed) == lin_comb([(MONE, changed)])
    # In this family each product uses exactly one one-form from each factor.
    # Conjugating a further factor reverses the sign again, but changes the type.
    fixed_by_holomorphic_degree = [0] * 5
    for choices in product((False, True), repeat=4):
        form = {0: ONE}
        for j, holomorphic in enumerate(choices, 1):
            form = wedge(form, dz[j] if holomorphic else dzb[j])
        degree = sum(choices)
        image = pullback(form)
        assert form and image == lin_comb([(MONE if degree % 2 else ONE, form)])
        if image == form:
            fixed_by_holomorphic_degree[degree] += 1
    assert fixed_by_holomorphic_degree == [1, 0, 6, 0, 1]
    # The Hodge Weil operator acts by i on every dz and by -i on every dzbar.
    # The torus action differs on factors 3 and 4, for either choice of form.
    basis = [(j, h, dz[j] if h else dzb[j]) for j in range(1, 5) for h in (True, False)]
    agreements = 0
    for terms in combinations(basis, 4):
        form = {0: ONE}
        for _, _, factor in terms:
            form = wedge(form, factor)
        hodge_sign = MONE if sum(h for _, h, _ in terms) % 2 else ONE
        agrees = pullback(form) == lin_comb([(hodge_sign, form)])
        assert form and agrees == (sum(j >= 3 for j, _, _ in terms) % 2 == 0)
        agreements += agrees
    assert agreements == 38

    # The discrepancy survives restriction to primitive middle cohomology.
    area = {j: wedge(dx(j), dy(j)) for j in range(1, 5)}
    polarization = lin_comb([(ONE, a) for a in area.values()])
    primitive = wedge(lin_comb([(ONE, area[1]), (MONE, area[4])]), wedge(dz[2], dz[3]))
    assert primitive and not wedge(polarization, primitive)
    assert pullback(primitive) == primitive  # type (3,1) has Hodge Weil sign -1
    # Notice commuting dzb3 past dz2 gives a minus sign:
    # Omega = -(dz1 ^ dzb3) ^ (dz2 ^ dzb4) = -(B13 - i C13) ^ (B24 - i C24)
    #       = (C13^C24 - B13^B24) + i (B13^C24 + C13^B24)!!
    re_cycle = lin_comb([(ONE, wedge(C_div(1, 3), C_div(2, 4))), (MONE, wedge(B_div(1, 3), B_div(2, 4)))])
    im_cycle = lin_comb([(ONE, wedge(B_div(1, 3), C_div(2, 4))), (ONE, wedge(C_div(1, 3), B_div(2, 4)))])
    reconstructed = lin_comb([(ONE, re_cycle), (I, im_cycle)])
    assert reconstructed == Omega and len(re_cycle) == 8 and len(im_cycle) == 8
    # Failing twin: dropping the permutation sign (forgetting to commute dzb3 past dz2) fails!
    wrong_sign = lin_comb([(MONE, re_cycle), (MI, im_cycle)])
    assert wrong_sign != Omega
    return ("H3 PASS: among the 16 factor choices, the pullback fixes one (4,0), six (2,2) "
            "and one (0,4) product. The two actions agree on 38 of 70 basis products. "
            "Re(Omega)=C13^C24-B13^B24, Im(Omega)=B13^C24+C13^B24")


def check_h4_trace_lens_and_k3():
    """Check trace decompositions and the primitive K3 projection in three bases."""
    # Degree N=3 finite-flat cover over Q: q^*: x -> (x, x, x), T: (a,b,c) -> (a+b+c)/3.
    r = (Fraction(5, 2), Fraction(-1, 2), Fraction(2, 1))
    Tr = sum(r) / 3
    qTr = (Tr, Tr, Tr)
    delta = tuple(r[i] - qTr[i] for i in range(3))
    assert sum(delta) / 3 == 0
    assert tuple(qTr[i] + delta[i] for i in range(3)) == r
    # With the same degree-three cover, the only possible diagonal
    # coefficient is the mean. Its integrality varies with the class.
    for upstairs, expected in [((2, 1, 0), Fraction(1)), ((1, 0, 0), Fraction(1, 3))]:
        mean = Fraction(sum(upstairs), len(upstairs))
        assert mean == expected
        residual = tuple(x - mean for x in upstairs)
        assert sum(residual) == 0
        assert tuple(mean + x for x in residual) == upstairs
        assert all(x.denominator == 1 for x in residual) == (sum(upstairs) % 3 == 0)

    # On Z/4 take pullback and pushforward with product two. Enumerate
    # decompositions of zero from both summands, before identifying witnesses.
    for pull, push, expected in ((1, 2, {(0, 0), (2, 2)}), (2, 1, {(0, 0)})):
        witnesses = set()
        decompositions = set()
        for b in range(4):
            image = pull * b % 4
            assert push * image % 4 == 2 * b % 4
            for residual in range(4):
                if (image + residual) % 4 == 0 and push * residual % 4 == 0:
                    witnesses.add(b)
                    decompositions.add((image, residual))
        assert witnesses == {0, 2}
        assert decompositions == expected

    # P(v) = v - (<h,v>/<h,h>) h. Use the same three coordinates first
    # in (h,e,f), with e,f perpendicular to h, then in (h,h+e,f).
    def primitive(v, h, h_pairings):
        degree = sum(x * weight for x, weight in zip(h, h_pairings))
        coefficient = Fraction(sum(x * weight for x, weight in zip(v, h_pairings)), degree)
        return tuple(x - coefficient * y for x, y in zip(v, h))

    for a, b, c in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (Fraction(3, 2), 5, -7)):
        ordinary = primitive((a, b, c), (1, 0, 0), (2, 0, 0))
        assert ordinary == (0, b, c)
        # (a-b)h + b(h+e) + cf is the same input.
        tilted = primitive((a-b, b, c), (1, 0, 0), (2, 2, 0))
        assert (tilted[0] + tilted[1], tilted[1], tilted[2]) == ordinary
        assert primitive(tilted, (1, 0, 0), (2, 2, 0)) == tilted
        # In (e, h+e, f), the first basis vector pairs to zero with h;
        # h has coordinates (-1,1,0) and still has square two.
        moved = primitive((b-a, a, c), (-1, 1, 0), (0, 2, 0))
        assert moved == (b, 0, c)
        assert (moved[1], moved[0]+moved[1], moved[2]) == ordinary

    # The class h+e has coordinates (0,1,0) in the second basis.
    # Erasing its first coordinate twice fixes it, yet <h,h+e> = 2.
    assert primitive((0, 1, 0), (1, 0, 0), (2, 2, 0)) == (-1, 1, 0)
    return ("H4 PASS: degree-three diagonal coefficients 1 and 1/3; "
            "two downstairs witnesses give two or one upstairs decompositions modulo four; "
            "the primitive part of h+e is e in all three bases.")


def cup_matrix(faces, edge_values):
    """Evaluate two integral 1-cocycles on an oriented triangular 2-cycle."""
    matrix = [[0, 0], [0, 0]]
    boundary = {}
    for face in faces:
        a, b, c = sorted(face)
        inversions = sum(face[i] > face[j] for i, j in ((0, 1), (0, 2), (1, 2)))
        sign = (-1) ** inversions
        for edge, coefficient in (((a, b), 1), ((b, c), 1), ((a, c), -1)):
            boundary[edge] = boundary.get(edge, 0) + sign * coefficient
        left, right = edge_values(a, b), edge_values(b, c)
        assert tuple(x + y for x, y in zip(left, right)) == edge_values(a, c)
        for i in range(2):
            for j in range(2):
                matrix[i][j] += sign * left[i] * right[j]
    assert all(coefficient == 0 for coefficient in boundary.values())
    return matrix


def check_h5_griffiths_jacobian_and_cup_separation():
    """Compute first-order multiplication ranks and compare cup pairings
    on two spaces with the same torsion-free homology."""
    def fermat_basis(num_vars, d, deg):
        res = []
        def rec(idx, rem, cur):
            if idx == num_vars - 1:
                if 0 <= rem <= d - 2:
                    res.append(tuple(cur + [rem]))
                return
            for v in range(min(rem, d - 2) + 1):
                rec(idx + 1, rem - v, cur + [v])
        rec(0, deg, [])
        return res

    def multiplication_matrix(num_vars, d, deg_a, deg_v, alpha_dict):
        Bv = fermat_basis(num_vars, d, deg_v)
        Bt = fermat_basis(num_vars, d, deg_a + deg_v)
        t_idx = {m: i for i, m in enumerate(Bt)}
        M = [[Fraction(0)] * len(Bv) for _ in range(len(Bt))]
        for j, mv in enumerate(Bv):
            for ma, coeff in alpha_dict.items():
                prod = tuple(a + b for a, b in zip(ma, mv))
                if all(e <= d - 2 for e in prod):
                    M[t_idx[prod]][j] += coeff
        return M, Bv

    def griffiths_codim(num_vars, d, deg_a, deg_v, alpha_dict):
        matrix, basis = multiplication_matrix(num_vars, d, deg_a, deg_v, alpha_dict)
        return rat_rank(matrix), len(basis), len(matrix)

    rk_k3, dv_k3, dt_k3 = griffiths_codim(4, 4, 4, 4, {(2, 2, 0, 0): Fraction(1)})
    rk_c4, dv_c4, dt_c4 = griffiths_codim(6, 3, 3, 3, {(1, 1, 1, 0, 0, 0): Fraction(1)})
    rk_q4_6, dv_q4, dt_q4 = griffiths_codim(6, 4, 6, 4, {(2, 2, 2, 0, 0, 0): Fraction(1)})
    rk_q4_8, _, _ = griffiths_codim(6, 4, 6, 4, {(2, 2, 1, 1, 0, 0): Fraction(1)})
    rk_q4_15, _, _ = griffiths_codim(6, 4, 6, 4, {(1, 1, 1, 1, 1, 1): Fraction(1)})

    assert (dv_k3, dt_k3, rk_k3) == (19, 1, 1)
    assert (dv_c4, dt_c4, rk_c4) == (20, 1, 1)
    assert (dv_q4, dt_q4) == (90, 21)
    assert (rk_q4_6, rk_q4_8, rk_q4_15) == (6, 8, 15)

    # Each K3 residue imposes one condition, but the allowed directions
    # differ. Test the columns returned by the actual multiplication.
    a, b = (2, 2, 0, 0), (0, 0, 2, 2)
    rows = []
    for sign in (1, -1):
        matrix, basis = multiplication_matrix(4, 4, 4, 4, {a: 1, b: sign})
        row, = matrix
        va, vb = row[basis.index(a)], row[basis.index(b)]
        assert (va, vb) == (sign, 1)
        assert va - sign * vb == 0 and va + sign * vb == 2 * sign
        assert rat_rank(matrix) == 1
        rows.append(row)
    assert rat_rank(rows) == 2 and len(basis) - rat_rank(rows) == 17

    # Quotient the square lattice by x+2y = 0 mod 7. Subdivide each square
    # on its (1,1) diagonal and use clockwise orientation on both triangles.
    torus = []
    for i in range(7):
        east, north, diagonal = ((i + k) % 7 for k in (1, 2, 3))
        torus.extend(((i, north, diagonal), (i, diagonal, east)))
    steps = {1: (1, 0), 2: (0, 1), 3: (1, 1),
             4: (-1, -1), 5: (0, -1), 6: (-1, 0)}
    def lattice_edge(a, b):
        return steps[(b - a) % 7]

    product = cup_matrix(torus, lattice_edge)
    assert product == [[0, -7], [7, 0]]
    assert cup_matrix([face[::-1] for face in torus], lattice_edge) == [[0, 7], [-7, 0]]
    # Coordinates dual to the lattice periods (7,0) and (-2,1).
    # Subtracting the vertex-label difference makes the first cochain
    # integral on each edge and contributes zero around every loop.
    def integral_basis(a, b):
        dx, dy = lattice_edge(a, b)
        turns, remainder = divmod(dx + 2 * dy - (b - a), 7)
        assert remainder == 0
        return turns, dy

    for loop, period in [((0, 1, 2, 3, 4, 5, 6, 0), (1, 0)),
                         ((0, 2, 1, 0), (0, 1))]:
        increments = [integral_basis(a, b) for a, b in zip(loop, loop[1:])]
        assert tuple(map(sum, zip(*increments))) == period
    assert cup_matrix(torus, integral_basis) == [[0, -1], [1, 0]]
    # Attach two circles at vertex 0 of a tetrahedral sphere. Each circle
    # cocycle has unit period and vanishes on every edge of the sphere.
    sphere = [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)]
    def circle_edge(a, b):
        return (int((a, b) == (4, 5)), int((a, b) == (6, 7)))

    for j, loop in enumerate(((0, 4, 5, 0), (0, 6, 7, 0))):
        periods = [0, 0]
        for a, b in zip(loop, loop[1:]):
            value = circle_edge(min(a, b), max(a, b))
            orientation = 1 if a < b else -1
            for k in range(2):
                periods[k] += orientation * value[k]
        assert periods == [int(k == j) for k in range(2)]
    wedge = cup_matrix(sphere, circle_edge)
    assert wedge == [[0, 0], [0, 0]]
    det_torus = product[0][0] * product[1][1] - product[0][1] * product[1][0]
    det_wedge = wedge[0][0] * wedge[1][1] - wedge[0][1] * wedge[1][0]
    assert (det_torus, det_wedge) == (49, 0)
    return (f"H5 PASS: K3: 18 of 19 dimensions remain for either residue, 17 for both; "
            f"cubic fourfold rank {rk_c4}; quartic fourfold ranks {rk_q4_6}, {rk_q4_8}, {rk_q4_15} "
            f"from {dv_q4} deformation dimensions into {dt_q4}; "
            f"torus pairing determinant {det_torus} on lattice displacements, "
            f"1 in an integral basis; wedge determinant {det_wedge}")


def main() -> int:
    expected = {"H1", "H2", "H3", "H4", "H5"}
    observed = set()
    for fn in (
        check_h1_cubic_fourfold_frame,
        check_h2_fermat_tangent_rank9,
        check_h3_weil_classes_exact_exterior,
        check_h4_trace_lens_and_k3,
        check_h5_griffiths_jacobian_and_cup_separation,
    ):
        report = fn()
        if not isinstance(report, str):
            raise ValueError(f"{fn.__name__} returned no check report")
        case, marker, detail = report.partition(" PASS: ")
        if not marker or not detail.strip() or case not in expected or case in observed:
            raise ValueError(f"{fn.__name__} returned an unexpected or duplicate report: {report!r}")
        observed.add(case)
        print(report)
    if observed != expected:
        raise ValueError(f"missing Hodge checks: {sorted(expected - observed)}")
    print(f"ALL HODGE DUAL-FRAME, TANGENT & WEIL CHECKS PASSED ({len(observed)}/{len(expected)}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
