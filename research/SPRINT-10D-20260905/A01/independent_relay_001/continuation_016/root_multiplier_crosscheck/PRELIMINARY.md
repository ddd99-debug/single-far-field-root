# Preliminary independent check

Status: AUDIT_FINDING_ONLY / CANDIDATE CROSSCHECK. Written after reading the complete root multiplier candidate and exact original obstacle problem, before reading any separate actual-source proof or executing a finite diagnostic. No native signed-transform work has been read.

The displayed triangular formula appears consistent with L w^n=(n+1)(n+2)w^n+n(n-1)w^(n-2). Within a parity the distinct lambda nodes are separated by at least 10, so the stated Lagrange bound M/(5^j j!) appears valid, including j=0. The reindexing n=h+2j gives the displayed entire growth majorant.

The appended S_l' coefficient ratio also appears correct: all coefficients of i^(-l)P_l(iw) are positive, and multiplying the differentiated coefficient by its Taylor factorial leaves 2^(-l)(2l-2s)!/[s!(l-s)!]. The stated ratio reduces exactly to a product of 1/[2(2l-2v-1)]. Factorial spectral coefficients therefore give convergence in the stated Taylor norm when sigma>2K.

A useful strengthening to verify is ||T_q f||_sigma <= M exp(sigma^2/5)||f||_sigma. It follows by summing the output Taylor norm directly, and gives a bounded operator on the same weighted l1 coefficient space, rather than only compact convergence. This is a scoped operator fact; it does not establish sharp type contraction, a nonlinear lower bound, QTAIL, or either alternative of the original obstacle problem.

Pending work: independently derive the exact diagonalization identity and test arbitrary rational multipliers using two separate exact Fraction constructions; check every low-degree and parity convention; give a complete proof of the bounded extension and the factorial-Legendre identification, and distinguish the abstract factorial premise from its actual physical instantiation.
