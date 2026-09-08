Run_id: 20260908T172415Z_3cb625146bcf. Statement: For the original fixed \(k>0,d\), the two-center proof's proposed next
step does not extend merely by eliminating independent phases from:

1. the complex zero equation;
2. real differential rank at most one;
3. the fixed modulus of each monopole term.

This packet gives an explicit three-center example for which the
algebraic system consisting of exactly those conditions has a locally
unique Nash phase branch over an OPEN spatial neighborhood. Therefore
these pointwise conditions alone cannot force a nontrivial Nash
hypersurface constraint there.

The example uses three distinct real collinear centers parallel to \(d\)
and three fixed nonzero complex coefficients. At its specified point,
the actual outgoing Helmholtz field satisfies the zero and first-rank
conditions exactly. Its next tangential derivative is nonzero, so its
actual local zero set is a circle, not a two-dimensional surface.
The discrepancy between the feasible algebraic phase branch and the
prescribed physical phases is also computed exactly.

Separately, Section 7 proves the algebraic-exponential finishing step:
an actual finite sum of real-center monopoles plus the fixed plane
cannot vanish on a Nash surface patch. In particular this holds for
three monopoles in arbitrary geometry. The missing general step is
extracting such a patch from an arbitrary \(C^1\) zero surface.

These are a precise failure certificate for a proposed elimination
route, an exact local test of one three-center field, and a conditional
Nash-surface exclusion. They do not settle the existence of an arbitrary
complete smooth zero boundary for three centers, and do not settle the
original inverse-obstacle problem.

Verify all exact constants and conclusions of Sections 2-7: the exhibited field for every original k,d, the locally open Nash feasible phase projection for the algebraic first-jet relaxation, its discrepancy from actual outgoing phase transport, the actual isolated meridional zero and local circle, and the no-Nash-two-dimensional-zero-patch proposition for any finite number of real monopole centers. No arbitrary-C1 no-surface theorem for three or more centers is asserted.

The direction is explicitly unit d in S^2. In the corrected Section 6, differentiated feasibility implies only a kernel condition in general; equivalence to phase transport explicitly requires injectivity of the phase Jacobian.. Proof:
# Three real monopoles: an exact barrier to first-order phase elimination

Contract A_INDEPENDENT_RELAY_V1_20260908. Independent A-only bounded
research packet, 2026-09-09. No native verifier is called here.

V2 narrowly repairs the final paragraph of Section 6 and makes the
unit incident direction explicit. The frozen V1 and its actual M26
native wrong response are preserved. This repaired version has not
been submitted to a native verifier by this repair packet.

## 1. Complete conclusions and scope

For the original fixed \(k>0\) and \(d\in S^2\), the two-center
proof's proposed next step does not extend merely by eliminating
independent phases from:

1. the complex zero equation;
2. real differential rank at most one;
3. the fixed modulus of each monopole term.

This packet gives an explicit three-center example for which the
algebraic system consisting of exactly those conditions has a locally
unique Nash phase branch over an OPEN spatial neighborhood. Therefore
these pointwise conditions alone cannot force a nontrivial Nash
hypersurface constraint there.

The example uses three distinct real collinear centers parallel to \(d\)
and three fixed nonzero complex coefficients. At its specified point,
the actual outgoing Helmholtz field satisfies the zero and first-rank
conditions exactly. Its next tangential derivative is nonzero, so its
actual local zero set is a circle, not a two-dimensional surface.
The discrepancy between the feasible algebraic phase branch and the
prescribed physical phases is also computed exactly.

Separately, Section 7 proves the algebraic-exponential finishing step:
an actual finite sum of real-center monopoles plus the fixed plane
cannot vanish on a Nash surface patch. In particular this holds for
three monopoles in arbitrary geometry. The missing general step is
extracting such a patch from an arbitrary \(C^1\) zero surface.

These are a precise failure certificate for a proposed elimination
route, an exact local test of one three-center field, and a conditional
Nash-surface exclusion. They do not settle the existence of an arbitrary
complete smooth zero boundary for three centers, and do not settle the
original inverse-obstacle problem.

## 2. The exact three-center physical field

Fix \(k>0\) and the unit incident direction \(d\in S^2\).
Choose a unit vector \(e\perp d\). Set
\[
 a_1=-4d/k,\qquad a_2=0,\qquad a_3=4d/k,\qquad x_*=3e/k.
 \tag{2.1}
\]
The fixed coefficients are
\[
 c_1=c_3=\frac{-25+5i}{4k}e^{-5i},\qquad
 c_2=\frac{9-3i}{2k}e^{-3i}.                             \tag{2.2}
\]
Define the actual field
\[
 U(x)=e^{ikd\cdot x}
        +\sum_{j=1}^3c_j\frac{e^{ik|x-a_j|}}{|x-a_j|}.
 \tag{2.3}
\]
It has the coefficient-one incident plane and is an exact outgoing
Helmholtz correction on the complement of the three real centers.

Use dimensionless cylindrical variables
\[
 \rho=k|(I-dd^T)x|,\qquad z=kd\cdot x,\qquad
 A_1=-4,\ A_2=0,\ A_3=4,\qquad
 R_j=\sqrt{\rho^2+(z-A_j)^2}.
 \tag{2.4}
\]
Let \(\widehat U(\rho,z)\) denote (2.3) in these variables. The incident
field is \(e^{iz}\). At \((\rho,z)=(3,0)\),
\[
 (R_1,R_2,R_3)=(5,3,5),\qquad
 w_1=w_3=\frac{-5+i}{4},\quad w_2=\frac{3-i}{2},
 \tag{2.5}
\]
where \(w_j\) is the actual value of the \(j\)-th outgoing term.
Consequently
\[
 \widehat U=0,\qquad
 \widehat U_\rho=\frac{8i}{75},\qquad
 \widehat U_z=i.                                        \tag{2.6}
\]
The real differential has rank exactly one. Azimuthal derivatives
vanish by axial symmetry, so this is also the ambient rank in three
dimensions. In physical coordinates the derivatives in (2.6) acquire
one factor \(k\).

To check (2.6), the radial derivative of a monopole term \(u(R)\) is
\[
 u'(R)=(i-R^{-1})u(R).
 \tag{2.7}
\]
At the base point these derivatives are
\[
 u'_1=u'_3=-13i/10,\qquad u'_2=5i/3,
 \tag{2.8}
\]
and the distance gradients in the \((\rho,z)\) plane are
\[
 (3/5,4/5),\qquad(1,0),\qquad(3/5,-4/5).
 \tag{2.9}
\]
Equations (2.5), (2.8), (2.9), together with the incident derivative
\(i\), give (2.6).

## 3. The exact algebraic relaxation of the phase problem

To remove the incident exponential from the pointwise system, work with
the source-to-plane ratios \(v_j=u_j/e^{iz}\). Their actual values are
\[
 v_j^{\rm act}(\rho,z)
 =\frac{R_j^0 w_j}{R_j}
       e^{i(R_j-R_j^0-z)},\qquad (R_1^0,R_2^0,R_3^0)=(5,3,5).
 \tag{3.1}
\]
Their fixed moduli are
\[
 |v_j|^2=\frac{B_j}{R_j^2},\qquad
 (B_1,B_2,B_3)=(325/8,\ 45/2,\ 325/8).
 \tag{3.2}
\]

In a first-order phase elimination, replace the three unknown phases by
independent real Cayley variables \(t_j\) and write
\[
 v_j(\rho,z,t)
 =\frac{R_j^0w_j}{R_j}\frac{1+it_j}{1-it_j}.
 \tag{3.3}
\]
This parametrizes a neighborhood of each prescribed phase on its fixed
modulus circle and enforces (3.2) exactly. All real and imaginary
components in (3.3) are Nash functions of \(\rho,z,t\) near
\((3,0,0)\).

Define the formal first derivatives prescribed by the outgoing monopole
law:
\[
 \begin{aligned}
 G_\rho(\rho,z,v)
   &=\sum_j(i-R_j^{-1})\,\frac{\rho}{R_j}v_j,\\
 G_z(\rho,z,v)
   &=i+\sum_j(i-R_j^{-1})\,\frac{z-A_j}{R_j}v_j.
 \end{aligned}                                         \tag{3.4}
\]
For the actual ratios (3.1) these equal
\(\widehat U_\rho/e^{iz}\) and \(\widehat U_z/e^{iz}\).
Thus the exact pointwise zero and rank equations, with the moduli
already imposed by (3.3), are the three real Nash equations
\[
 \begin{aligned}
 F_1&=\operatorname{Re}(1+v_1+v_2+v_3)=0,\\
 F_2&=\operatorname{Im}(1+v_1+v_2+v_3)=0,\\
 F_3&=\operatorname{Im}(G_\rho\overline{G_z})=0.
 \end{aligned}                                         \tag{3.5}
\]
Because the field is axially symmetric, the single last equation
captures all rank-two minors. In a sufficiently small neighborhood the
formal \(G_z\) remains nonzero, so the feasible rank is exactly one.

It is essential to distinguish these algebraic first-jet data from an
integrable field. For an arbitrary phase choice in (3.3), the functions
(3.4) are prescribed first-jet values; they need not be the derivatives
of the function built by varying that choice with \((\rho,z)\).
The missing compatibility is computed in Sections 5--6 below.

## 4. Exact open projection certificate

First use phase angles \(\phi_j\) at the base point, so that variation
is \(v_j=w_je^{i\phi_j}\). The phase Jacobian of (3.5), at
\((\rho,z,\phi)=(3,0,0)\), is exactly
\[
 J_\phi=
 \begin{pmatrix}
 -1/4&1/2&-1/4\\
 -5/4&3/2&-5/4\\
 -2509/3750&5/3&-3341/3750
 \end{pmatrix},
 \qquad
 \det J_\phi=-\frac{104}{1875}\ne0.                     \tag{4.1}
\]
Here is a direct verification of its third row. A phase derivative
multiplies the corresponding source contribution to each \(G\) by \(i\).
For the outer source phase columns,
\[
 (\partial_{\phi_j}G_\rho,\partial_{\phi_j}G_z)
  =(39/50,\ \pm26/25);
\]
for the middle column it is \((-5/3,0)\).
Using \(G_\rho=8i/75,\ G_z=i\), differentiation of the last equation
in (3.5) gives
\[
 \partial_{\phi_j}F_3
 =-\operatorname{Re}\partial_{\phi_j}G_\rho
      +(8/75)\operatorname{Re}\partial_{\phi_j}G_z,
\]
which gives (4.1).

The Cayley variable is \(t_j=\tan(\phi_j/2)\), so
\[
 J_t=2J_\phi,\qquad
 \det J_t=-\frac{832}{1875}\ne0.                         \tag{4.2}
\]
The analytic implicit function theorem supplies a unique analytic
branch \(t=t^{\rm alg}(\rho,z)\), with \(t^{\rm alg}(3,0)=0\), solving
all three equations (3.5) for every \((\rho,z)\) in an OPEN neighborhood.
This branch is Nash: in sufficiently small semialgebraic coordinate
boxes its graph is exactly the unique zero branch of the Nash equations,
and is therefore semialgebraic. The analytic-semialgebraic graph
criterion makes its components algebraic. The criterion is, for example,
Ishikawa--Yamashita, Lemma 2.2, whose primary statement was read in the
preceding two-center subtask.
[Primary manuscript](https://arxiv.org/pdf/1509.08261).

The azimuthal variable is free, so this is an open feasible projection
in the full three-dimensional spatial neighborhood of \(x_*\).
In particular, if a real analytic Nash expression \(H(x)\) were forced
to vanish solely by the algebraic system (3.2), (3.5) near this point,
it would vanish on that entire open neighborhood and would be locally
identically zero. Those constraints cannot force a nontrivial Nash
hypersurface there.

This is a constructive local certificate, stronger than a count of
equations and unknowns. It does not assert that the feasible Nash
phase branch equals the prescribed physical branch (3.1).

## 5. The actual field fails the next necessary condition

The real gradient of \(\widehat U\) at the base point is zero, while
the imaginary gradient is \((8/75,1)\). Hence the real equation
\(\operatorname{Im}\widehat U=0\) defines a unique local surface of
revolution
\[
 z=\psi(\rho),\qquad
 \psi(3)=0,\quad\psi'(3)=-8/75.
 \tag{5.1}
\]
Any embedded two-dimensional zero patch through the base point would
be locally open in this surface, and
\(\operatorname{Re}\widehat U(\rho,\psi(\rho))\) would vanish identically.

The necessary second-order test is particularly simple. The actual
real Hessian in meridional coordinates is
\[
 \operatorname{Re}\operatorname{Hess}_{\rho,z}\widehat U
 =\begin{pmatrix}-3/5&0\\0&3/5\end{pmatrix}
       \quad\text{at }(3,0).                            \tag{5.2}
\]
To derive it, the second radial derivative is
\[
 u''(R)=(-1-2i/R+2/R^2)u(R).
\]
At the base point, every \(u'_j\) is purely imaginary by (2.8);
therefore the real Hessian terms involving second derivatives of
\(R_j\) vanish. Moreover
\(\operatorname{Re}u''_1=\operatorname{Re}u''_3=5/4\) and
\(\operatorname{Re}u''_2=-3/2\). Multiply these values by the outer
products of the three vectors in (2.9), and add the incident real
Hessian \(\operatorname{diag}(0,-1)\), to obtain (5.2).

Set \(T=(1,-8/75)\). The vanished real gradient means that the second
derivative along (5.1) has no acceleration contribution. Hence
\[
 \frac{d^2}{d\rho^2}
     \operatorname{Re}\widehat U(\rho,\psi(\rho))\Big|_{\rho=3}
 =T^T\operatorname{Re}\operatorname{Hess}\widehat U\,T
 =-\frac{5561}{9375}\ne0.                              \tag{5.3}
\]
Thus no two-dimensional zero patch passes through this point. In fact,
analyticity and (5.3) show that the restricted real part has an isolated
zero at \(\rho=3\). The actual local common zero set is precisely the
circle \(\rho=3,z=0\), or its local arc in a small ambient neighborhood.
This is not a complete enclosing zero boundary.

In physical spatial derivatives, the second derivative in (5.3) is
multiplied by \(k^2\). The statement holds for the given arbitrary fixed
\(k\), not for a changed frequency.

## 6. Explicit phase-transport mismatch

For an actual source-to-plane ratio, differentiation must obey
\[
 dv_j=\big[(i-R_j^{-1})\,dR_j-i\,dz\big]v_j.
 \tag{6.1}
\]
Equivalently its relative phase has differential \(dR_j-dz\).
The physical Cayley branch is
\[
 t_j^{\rm act}
 =\tan\big((R_j-R_j^0-z)/2\big).
 \tag{6.2}
\]
At the base point and along the necessary meridional zero tangent \(T\),
\[
 D_T t^{\rm act}
   =(233/750,\ 83/150,\ 99/250).                         \tag{6.3}
\]

The actual derivative of the rank residual along this tangent is
\[
 D_T\operatorname{Im}
       (\widehat U_\rho\overline{\widehat U_z})
       =\frac{5561}{9375}\ne0.                          \tag{6.4}
\]
Indeed at the base point it is the negative of (5.3):
\[
 -\operatorname{Re}\widehat U_{\rho T}
       +(8/75)\operatorname{Re}\widehat U_{zT}
       =-T^T\operatorname{Re}\operatorname{Hess}\widehat U\,T.
\]
By contrast all three constraints vanish identically on the feasible
Nash branch. Differentiating that identity and subtracting the actual
branch derivative gives
\[
 J_t\big(D_Tt^{\rm act}-D_Tt^{\rm alg}\big)
       =(0,0,5561/9375)^T.
 \tag{6.5}
\]
Solving this exact rational system yields
\[
 D_Tt^{\rm act}-D_Tt^{\rm alg}
   =(5561/4160,\ 0,\ -5561/4160).                        \tag{6.6}
\]
This is the precise missing compatibility: the algebraically feasible
phases cannot even track the prescribed outgoing phases along the
necessary zero-surface tangent at the exhibited point.

On a general proposed actual zero surface, the phase-transport
identities (6.1), restricted to its tangent directions, are necessary.
The tangential derivatives of both the zero equations and the rank
conditions must also vanish. These differentiated constraints are not
asserted to imply phase transport on an arbitrary singular phase branch.

More precisely, in the local algebraic system (3.5), let a differentiable
feasible lift \(\tau\) satisfy \(F(x,\tau(x))=0\), where
\(x=(\rho,z)\) and \(F=(F_1,F_2,F_3)\). For a spatial tangent
\(T\), put \(J=D_tF(x,\tau(x))\) and let \(p_T\) be the Cayley
phase velocity prescribed by (6.1), namely
\((p_T)_j=(1+\tau_j^2)(D_TR_j-D_Tz)/2\). Define the prescribed
physical derivative of the full constraint vector by
\(D_T^{\rm phys}F=D_xF[T]+Jp_T\). Differentiating the feasible
branch and subtracting gives exactly
\[
 D_T^{\rm phys}F=J(p_T-D_T\tau).
\]
Thus vanishing of all the differentiated constraints yields only
\(p_T-D_T\tau\in\ker J\). If \(J\) is injective, it yields
\(p_T=D_T\tau\), which is the phase-transport condition for the lift;
the converse follows from the same identity. The exhibited branch
has this injectivity by (4.2). No injectivity or separate kernel
argument is supplied for arbitrary singular branches here, so phase
transport must remain a separate necessary compatibility there.

The first-order elimination system alone omits this compatibility.
Equation (6.4) is an explicit second-order obstruction, not an
assumption of generic complex codimension.

## 7. The algebraic-exponential finishing step does hold

Here is a complete conditional result independent of the preceding
special coefficients.

**Proposition.** Fix \(k>0\) and \(d\in S^2\). For any fixed finite
number of real centers, nonzero complex monopole coefficients, and the
coefficient-one plane
\(e^{ikd\cdot x}\), the exact field has no embedded Nash
two-dimensional zero patch away from its centers.

A Nash patch means one with a local real analytic parametrization whose
coordinate functions are algebraic. This proposition alone does not
give such a patch inside a general smooth zero surface.

We first prove the needed exponential independence statement. If
\(h_1,\ldots,h_m\) are holomorphic Nash functions, exponentials belonging
to different classes modulo constant differences are linearly independent
over holomorphic Nash functions. Work locally and restrict to a generic
complex line preserving every nonconstant difference and every nonzero
coefficient under consideration. On a common compact algebraic covering,
all phases and coefficients are meromorphic. Choose a relation with the
fewest nonzero terms and divide by its last term:
\[
 1+\sum_{j<m}b_j e^{g_j}=0.
\]
Differentiation gives a relation with fewer terms unless
\(db_j/b_j=-dg_j\) for every \(j\). But a nonconstant meromorphic \(g_j\)
has a pole with \(dg_j\) of order at least two, whereas a logarithmic
derivative has only simple poles. Thus all \(g_j\) are constant,
contrary to the distinct phase classes. This proves the independence.
It is the same compact-curve mechanism as the single-exponential Nash
lemma; the primary Huang--Yuan Lemma 2.2 supplied that mechanism in the
preceding subtask.
[Primary manuscript](https://arxiv.org/pdf/1410.3556).

Now assume an actual zero field has a Nash surface chart. On it all
distances \(r_j=|x-a_j|\) and \(z=d\cdot x\) are Nash, and
\[
 e^{ikz}+\sum_j(c_j/r_j)e^{ikr_j}=0.                     \tag{7.1}
\]
The preceding independence statement makes the coefficient sum in each
constant-difference phase class vanish separately. The class of the
incident phase must contain at least one source, and it gives
\[
 r_j-z=b_j\quad(j\in I),\qquad
 1+\sum_{j\in I}\frac{c_je^{ikb_j}}{z+b_j}=0.             \tag{7.2}
\]
Here \(I\) is a nonempty finite set and the \(b_j\) are real constants.
The rational function of an independent variable
\[
 1+\sum_{j\in I}\frac{c_je^{ikb_j}}{\xi+b_j}
\]
is not identically zero, because it tends to one at infinity. Therefore
(7.2) forces the analytic function \(z\) on the connected chart to be
constant: otherwise its values contain an interval and would give
infinitely many zeros of that nonzero rational function.
At least one distance \(r_j=z+b_j\) is then constant too. A plane
\(d\cdot x=z_0\) and a sphere with positive radius have intersection
dimension at most one, contradicting a two-dimensional chart.
The proposition is proved.

Thus the algebraic-exponential conclusion is available once a valid Nash
surface has been obtained. The open projection in Section 4 shows why
the three first-order conditions do not supply that conclusion by
themselves in the stated three-center subclass.

## 8. Certificate, reproducibility, and remaining tasks

The script check_three_center_certificate.py uses only the existing
Python standard library, with fractions.Fraction. It computes and
asserts the source values, actual zero and first derivatives, the full
phase Jacobian and its determinant, the Cayley determinant, the real
Hessian, the second tangential derivative, and the phase-transport
mismatch. Its raw output is CERTIFICATE_OUTPUT.txt.
All assertions pass with exact rational arithmetic; there is no
floating-point or sampled-boundary premise.

The unconditional conclusion here is a local failure of the proposed
first-order spatial elimination, plus a local actual-field exclusion at
the exhibited zero circle. It does not exclude all zero surfaces of
that particular three-source field elsewhere, much less all complete
smooth boundaries for all three-center configurations.

A further argument must control the differentiated rank/phase transport,
including singular phase-Jacobian branches, or otherwise produce a Nash
subpatch. The Nash proposition in Section 7 finishes the route only
after that missing step. No such general step is claimed here.

The frozen two-monopole files were not modified. No recursive team,
native verification, installation, paid API, B action, or publication
was performed. Root coordinates any fresh verification.


# Complete accompanying file: check_three_center_certificate.py

```python
"""Exact rational certificate for a three-monopole first-jet obstruction."""
from fractions import Fraction as F
from itertools import permutations
import sys


def c(re=0, im=0):
    return (F(re), F(im))


def add(*zs):
    return (sum((z[0] for z in zs), F(0)),
            sum((z[1] for z in zs), F(0)))


def mul(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])


def scale(a, z):
    return (F(a)*z[0], F(a)*z[1])


def conj(z):
    return (z[0], -z[1])


def determinant(matrix):
    ans = F(0)
    for perm in permutations(range(len(matrix))):
        sign = (-1) ** sum(perm[i] > perm[j]
                          for i in range(len(perm)) for j in range(i+1, len(perm)))
        term = F(sign)
        for row, col in enumerate(perm):
            term *= matrix[row][col]
        ans += term
    return ans


def solve(matrix, rhs):
    a = [list(row)+[rhs[i]] for i, row in enumerate(matrix)]
    for col in range(len(a)):
        pivot = next(i for i in range(col, len(a)) if a[i][col])
        a[col], a[pivot] = a[pivot], a[col]
        q = a[col][col]
        a[col] = [x/q for x in a[col]]
        for row in range(len(a)):
            if row != col:
                q = a[row][col]
                a[row] = [x-q*y for x, y in zip(a[row], a[col])]
    return [row[-1] for row in a]


rho = F(3)
axial_offsets = (F(4), F(0), F(-4))  # z-a_j at the base point z=0
radii = (F(5), F(3), F(5))
values = (c(F(-5, 4), F(1, 4)),
          c(F(3, 2), F(-1, 2)),
          c(F(-5, 4), F(1, 4)))
radial_d = [(rho/r, b/r) for r, b in zip(radii, axial_offsets)]
first = [mul(c(-1/r, 1), value) for r, value in zip(radii, values)]
second = [mul(c(-1+2/(r*r), -2/r), value)
          for r, value in zip(radii, values)]
gradient = [
    add(*(scale(dr[0], u) for dr, u in zip(radial_d, first))),
    add(c(0, 1), *(scale(dr[1], u) for dr, u in zip(radial_d, first)))
]
U = add(c(1), *values)
rank_residual = mul(gradient[0], conj(gradient[1]))[1]

jacobian = [[-u[1] for u in values], [u[0] for u in values], []]
for dr, u_prime in zip(radial_d, first):
    derivative_gradient = [scale(dr[a], mul(c(0, 1), u_prime)) for a in range(2)]
    derivative_rank = add(
        mul(derivative_gradient[0], conj(gradient[1])),
        mul(gradient[0], conj(derivative_gradient[1]))
    )[1]
    jacobian[2].append(derivative_rank)

hessian = [[c() for _ in range(2)] for _ in range(2)]
hessian[1][1] = c(-1)  # incident plane at z=0
for r, dr, u_prime, u_second in zip(radii, radial_d, first, second):
    for a in range(2):
        for b in range(2):
            d2r = (F(int(a == b))-dr[a]*dr[b])/r
            hessian[a][b] = add(hessian[a][b],
                                scale(dr[a]*dr[b], u_second),
                                scale(d2r, u_prime))

tangent = (F(1), F(-8, 75))
second_tangent = add(*(scale(tangent[a]*tangent[b], hessian[a][b])
                       for a in range(2) for b in range(2)))
derivative_gradient = [
    add(*(scale(tangent[b], hessian[a][b]) for b in range(2)))
    for a in range(2)
]
derivative_rank_actual = add(
    mul(derivative_gradient[0], conj(gradient[1])),
    mul(gradient[0], conj(derivative_gradient[1]))
)[1]
cayley_jacobian = [[2*x for x in row] for row in jacobian]
phase_mismatch = solve(cayley_jacobian, [F(0), F(0), derivative_rank_actual])
physical_cayley_tangent = [(dr[0]+tangent[1]*dr[1]-tangent[1])/2
                           for dr in radial_d]

assert U == c()
assert gradient == [c(0, F(8, 75)), c(0, 1)]
assert rank_residual == 0
assert determinant(jacobian) == F(-104, 1875)
assert determinant(cayley_jacobian) == F(-832, 1875)
assert [[v[0] for v in row] for row in hessian] == [[F(-3, 5), F(0)], [F(0), F(3, 5)]]
assert second_tangent[0] == F(-5561, 9375)
assert derivative_rank_actual == F(5561, 9375)
assert phase_mismatch == [F(5561, 4160), F(0), F(-5561, 4160)]

print(f"Python {sys.version.split()[0]}; arithmetic: exact fractions.Fraction")
print("Dimensionless coordinates: rho=3, z=0; center heights=(-4,0,4)")
print("Source values (Re,Im):", values)
print("U (Re,Im):", U)
print("Gradient (rho,z), as (Re,Im):", gradient)
print("First rank residual:", rank_residual)
print("Phase Jacobian rows:")
for row in jacobian:
    print("  ", " ".join(str(x) for x in row))
print("Phase Jacobian determinant:", determinant(jacobian))
print("Cayley Jacobian determinant:", determinant(cayley_jacobian))
print("Real Hessian rows:")
for row in hessian:
    print("  ", " ".join(str(x[0]) for x in row))
print("Meridional zero-equation tangent:", tuple(str(x) for x in tangent))
print("Real second derivative on that tangent:", second_tangent[0])
print("Actual derivative of rank residual along tangent:", derivative_rank_actual)
print("Actual Cayley-phase derivatives along tangent:",
      tuple(str(x) for x in physical_cayley_tangent))
print("Actual minus feasible Nash Cayley-phase tangent:",
      tuple(str(x) for x in phase_mismatch))
print("All exact certificate assertions passed.")

```


# Complete accompanying file: CERTIFICATE_OUTPUT.txt

```text
Python 3.12.14; arithmetic: exact fractions.Fraction
Dimensionless coordinates: rho=3, z=0; center heights=(-4,0,4)
Source values (Re,Im): ((Fraction(-5, 4), Fraction(1, 4)), (Fraction(3, 2), Fraction(-1, 2)), (Fraction(-5, 4), Fraction(1, 4)))
U (Re,Im): (Fraction(0, 1), Fraction(0, 1))
Gradient (rho,z), as (Re,Im): [(Fraction(0, 1), Fraction(8, 75)), (Fraction(0, 1), Fraction(1, 1))]
First rank residual: 0
Phase Jacobian rows:
   -1/4 1/2 -1/4
   -5/4 3/2 -5/4
   -2509/3750 5/3 -3341/3750
Phase Jacobian determinant: -104/1875
Cayley Jacobian determinant: -832/1875
Real Hessian rows:
   -3/5 0
   0 3/5
Meridional zero-equation tangent: ('1', '-8/75')
Real second derivative on that tangent: -5561/9375
Actual derivative of rank residual along tangent: 5561/9375
Actual Cayley-phase derivatives along tangent: ('233/750', '83/150', '99/250')
Actual minus feasible Nash Cayley-phase tangent: ('5561/4160', '0', '-5561/4160')
All exact certificate assertions passed.

```


# Fresh complete verification boundary

Independently verify the entire exact statement and full proof plus rational certificate. V1 is preserved with the actual wrong verdict (0 critical errors, 1 gap): its final Section 6 asserted phase-transport equivalence without phase-Jacobian injectivity. V2 supplies the exact chain-rule identity and only asserts the equivalence under injectivity. No prior scoped approvals are premises. In particular check finite-center Nash exponential independence, the actual zero circle, all coefficients, and the separation between feasible and physical phase branches. This does not assert arbitrary-C1 exclusion for all three-center geometries or resolve the original Goal.


Use AGENTS.md to verify the above proof for the statement.