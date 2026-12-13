# Three periodic phase-current regions for a simply connected sound-soft obstacle with one incident plane

## Statement

Fix \(k_*>0\) and \(d\in S^2\). There is a single bounded real-analytic sound-soft solid of revolution \(A\), diffeomorphic to a closed three-ball after taking its closure, and an open interval \(I\ni k_*\), with the following property. For each \(k\in I\) and for either incident plane \(e^{\pm ikd\cdot x}\), the true physical current
\[
                     J=\operatorname{Im}(\bar U\nabla U)
\]
has three disjoint bounded invariant open solid tori in the connected physical exterior. In each torus the core is a regular zero circle of the complex field. Every other point is on a periodic, nonstationary current line, with phase gain \(2\pi\) in one positive circuit. The positions of the tori can depend on the frequency and the sign. The two experiment signs are treated separately.

The construction uses a single polar opening in a spherical Dirichlet screen, followed by approximation with positive-thickness smooth spherical-type solids. The chamber field at the first order of the aperture size has constant complex phase. Its next independent real direction comes from the angular derivative of a single Poisson kernel and the angular variation of the *physical* full-ball conormal. The construction excludes almost-everywhere phase-current escape as an argument for uniqueness even when the material and its wall have trivial fundamental group. An exact competing Dirichlet wall would impose zero field on that additional wall. The invariant tori here have nonzero field on their boundaries.

## The physical aperture trace

Rescale and rotate so that \(k_*=1\), \(d=e_3\). Write \(S_R=\partial B_R\), \(p=R e_3\), and \(t=1-y_3/R\) on \(S_R\). Remove a single open geodesic cap \(D_\epsilon\) of radius \(\epsilon\) around \(p\), and write \(\Gamma_\epsilon=S_R\setminus D_\epsilon\). For now fix \(R>0\) such that the unit-wavenumber interior Dirichlet problem on \(B_R\) is nonresonant. The two incident directions have polar conormals \(q(t)\) for the true Dirichlet full ball. Each conormal is real-analytic in \(t\) near zero, with complex values. Write
\[
                  q(t)=q_0+q_1t+O(t^2),\qquad
                  \Delta=\operatorname{Im}(\bar q_0q_1).
\]
We will verify \(\Delta\ne0\) for both incident directions and the same \(R\). Constants below may depend on this fixed \(R\).

Let \(X_\epsilon\) be the closed subspace of \(H^{1/2}(S_R)\) supported on \(\overline{D_\epsilon}\), with its inherited norm. The screen field has common trace \(g\in X_\epsilon\). With radial derivatives on both sides its equation is
\[
          \langle T g,h\rangle=\int_{D_\epsilon}q\bar h,\qquad
          T=T_i-T_e,\quad h\in X_\epsilon,                         \tag{1}
\]
where \(T_i\) is the interior Dirichlet-to-Neumann operator and \(T_e\) the outgoing exterior one. This follows by matching radial derivatives of the interior solution of trace \(g\) and the full-ball physical solution plus the exterior outgoing extension of \(g\). On the screen their traces vanish. The supported trace space for the smooth cap is the closure of compactly supported smooth cap tests in the whole-sphere \(H^{1/2}\) norm. Its smooth rim is a curve of zero three-dimensional \(H^1\)-capacity, by logarithmic tubular cutoffs. Thus (1) enforces the usual Dirichlet screen problem.

In the real spherical harmonic basis decompose \(T=H+iC\) into real operators by splitting its multipliers into real and imaginary parts. The operator \(H\) is real symmetric. It differs from the zero-frequency difference \(L\) by an operator bounded on \(L^2(S_R)\). Indeed the multipliers of \(L\) are \((2\ell+1)/R\), while those of \(T\) are \(j_\ell'(R)/j_\ell(R)-h_\ell'(R)/h_\ell(R)\), \(h_\ell=j_\ell+i y_\ell\). The usual derivative recurrences and fixed-argument large-order estimates give a difference \(O_R(1/\ell)\). The multipliers of \(C\) are \(-1/(R^2|h_\ell(R)|^2)\) by the spherical Wronskian. They decay factorially, hence \(C\) has a smooth kernel.

The embedding \(H^{1/2}(S_R)\hookrightarrow L^4(S_R)\) and the cap area give
\[
          \|f\|_2\le C_R\epsilon^{1/2}\|f\|_{H^{1/2}},\qquad
          \|f\|_1\le C_R\epsilon^{3/2}\|f\|_{H^{1/2}}
                  \quad(f\in X_\epsilon).                           \tag{2}
\]
Since \(L\) induces an equivalent \(H^{1/2}\) energy, the \(H-L\) form on \(X_\epsilon\) is \(O(\epsilon)\) relative to this energy. The restricted real form \(H_\epsilon\) is uniformly coercive and bounded for small \(\epsilon\). Write \(N_\epsilon=H_\epsilon^{-1}\) on the dual of \(X_\epsilon\). By (2) the restricted \(C\) has operator norm \(O(\epsilon^3)\) from \(X_\epsilon\) to its dual, as its kernel is bounded. Thus (1) has a uniformly bounded inverse in these norms.

Let \(w_n=N_\epsilon(t^n)\), interpreting each real density as a surface-integration functional. Since \(t=O(\epsilon^2)\) on the cap, \(\|w_n\|_{H^{1/2}}=O(\epsilon^{3/2+2n})\). Equation (1), the \(O(\epsilon^3)\) imaginary operator and the Taylor remainder in \(q\) give
\[
              g=q_0 w_0+q_1w_1+O_{H^{1/2}}(\epsilon^{9/2}).         \tag{3}
\]
The forcing Taylor remainder has dual norm \(O(\epsilon^{11/2})\). The imaginary operator applied to the two displayed leading terms is \(O(\epsilon^{9/2})\). This proves (3) without assuming a real aperture trace.

Set
\[
 a=\int w_0,\qquad b=\int t w_0=\int w_1,\qquad c=\int t w_1 .
\]
Equality in the definition of \(b\) is the symmetry of \(N_\epsilon\). The real \(2\)-by-\(2\) Gram matrix of \(1,t/\epsilon^2\) through \(N_\epsilon\) has both eigenvalues between \(c_1\epsilon^3\) and \(c_2\epsilon^3\), uniformly for small \(\epsilon\). The upper bound follows from (2). For the lower bound, choose two fixed nonnegative bumps in different radial portions of the unit tangent disk, with different weighted means of the squared radius. Rescale each bump by the geodesic chart \(y=\exp_p(\epsilon \eta)\). Its energy norm squared is \(O(\epsilon)\) by the two-dimensional fractional seminorm scaling. The \(2\)-by-\(2\) matrix of the integrals of \(1,t/\epsilon^2\) against these bumps, divided by \(\epsilon^2\), tends to an invertible real matrix, since \(t/\epsilon^2\to |\eta|^2/(2R^2)\). For each real linear combination of the two functionals with coefficient vector of Euclidean norm one, one of its two tests has absolute pairing \(\ge c\epsilon^2\). The dual energy therefore has squared norm \(\ge c'\epsilon^3\). In particular
\[
      a\asymp\epsilon^3,\quad b=O(\epsilon^5),\quad
      c=O(\epsilon^7),\quad ac-b^2\asymp\epsilon^{10}.             \tag{4}
\]

Let \(M_n=\int t^n g\). For \(n=0,1\), (2) and (3) give
\[
 M_0=q_0a+q_1b+O(\epsilon^6),\qquad
 M_1=q_0b+q_1c+O(\epsilon^8).
\]
When \(\Delta\ne0\), \(q_0\ne0\), \( |M_0|\asymp\epsilon^3\), and
\[
 \operatorname{Im}(\bar M_0 M_1)
      =\Delta(ac-b^2)+O(\epsilon^{11}),\qquad
 \alpha_\epsilon:=\operatorname{Im}(M_1/M_0),\quad
 |\alpha_\epsilon|\asymp\epsilon^4.                                \tag{5}
\]
One also has \(\|g/M_0\|_1=O(1)\) and
\(\|\operatorname{Im}(g/M_0)\|_1=O(\epsilon^2)\). Indeed
\(q_0/M_0=a^{-1}(1+O(\epsilon^2))\), \(w_0/a\) is real and has bounded \(L^1\) norm, and the remaining terms in (3) divided by \(M_0\) have \(L^1\) norm \(O(\epsilon^2)\).

## The two real limits of the chamber field

The solution is axisymmetric. Denote the azimuthal average of the real interior Helmholtz Poisson kernel by \(P(x,t)\), where the boundary point is at colatitude \(\arccos(1-t)\). It is analytic in \(t\) near zero, uniformly with all fixed \(x\)-derivatives on compact interior sets. For example, in the spherical series its angular factor is \(P_\ell(\mu)P_\ell(1-t)\), \(\mu=x_3/|x|\), by the addition theorem. On fixed compact interior sets the radial quotient decays geometrically in \(\ell\), which justifies all fixed derivatives at and near \(t=0\). Put \(P_0(x)=P(x,0)\), \(P_1(x)=\partial_tP(x,0)\). The chamber field is \(U_\epsilon(x)=\int P(x,t)g(y)\,dS_y\). Taylor expansion and (5) give for every fixed \(j\) on such a compact set
\[
 \operatorname{Re}(U_\epsilon/M_0)=P_0+O_{C^j}(\epsilon^2),\qquad
 \frac{\operatorname{Im}(U_\epsilon/M_0)}{\alpha_\epsilon}
                         =P_1+O_{C^j}(\epsilon^2).                 \tag{6}
\]
For the second identity the constant term has exactly zero imaginary part and the linear term is exactly \(\alpha_\epsilon P_1\). The imaginary integral of the quadratic remainder is \(O_{C^j}(\epsilon^4)\|\operatorname{Im}(g/M_0)\|_1=O_{C^j}(\epsilon^6)\), giving the claimed error after division. Thus the variation of the true complex weight across one aperture yields two independently detected real fields.

Up to the common factor \(4\pi R^2\), these fields are
\[
 \begin{split}
 H_0(r,\mu)&=\sum_{\ell\ge0}(2\ell+1)\frac{j_\ell(r)}{j_\ell(R)}
                                      P_\ell(\mu),\\
 H_1(r,\mu)&=-\sum_{\ell\ge1}\frac{\ell(\ell+1)}2(2\ell+1)
             \frac{j_\ell(r)}{j_\ell(R)}P_\ell(\mu).
 \end{split}                                                       \tag{7}
\]
At \(R_0=2\pi\) only the radial denominator \(j_0(R_0)\) vanishes. The finite recurrence at the end verifies nonvanishing in degrees 1 through 8. In all degrees \(\ell\ge9\), and at \(0<x\le2\pi\), the alternating series yields
\[
 \frac{x^\ell}{(2\ell+1)!!}
 \left(1-\frac{x^2}{2(2\ell+3)}\right)
 \le j_\ell(x)\le\frac{x^\ell}{(2\ell+1)!!}.
\]
These bounds remain valid on a fixed small upward enlargement of \(2\pi\) with squared upper radius below \(40\). For \(r\) near \(\pi\) all positive-degree expansions in (7) are therefore regular at \(R_0\), with differentiated convergence on the indicated real angular intervals, by local geometric decay and the standard Bessel and Legendre derivative recurrences. Multiplication of \(H_0\) by \(j_0(R)\) gives a smooth extension with value \(j_0(r)\) at \(R_0\). The radial derivative \(j_0'(\pi)\ne0\). Thus the \(H_0=0\) graph \(r=r_R(\mu)\) tends in \(C^1\) to \(r=\pi\) on each of the three closed intervals below as \(R\to R_0\), \(R\ne R_0\). The radial derivative of \(H_0\) on the graph is nonzero.

On that limiting graph the angular field is \(B(\mu)=\sum_{\ell\ge1}c_\ell P_\ell(\mu)\), with \(c_\ell=-\ell(\ell+1)(2\ell+1)j_\ell(\pi)/(2j_\ell(2\pi))\). It has a simple zero in each of
\[
     [-0.6834,-0.6829],\qquad [0.3088,0.3094],\qquad
     [0.9305,0.9309].                                               \tag{8}
\]
For completeness, truncate at degree 22. The explicit rational test below checks the opposite endpoint signs with a margin exceeding \(1/100\) and the midpoint derivative bound \(|B_{22}'(\mu_{\rm mid})|>5+300000\,|I|/2\). Its signs on the three intervals are respectively negative, positive and negative for the derivative. The bound \(\sum_{\ell\le22}|c_\ell|\ell^4<300000\), together with two applications of the polynomial Markov inequality \(\|P_\ell\|_\infty=1\), controls the variation of \(B_{22}'\) there. For \(\ell\ge23\), the Bessel bounds give \(|c_\ell|\le b_\ell=(2\ell+1)\ell(\ell+1)2^{-\ell}\). Both \(b_\ell\) and \(b_\ell\ell^2\) have consecutive ratios below \(2/3\) starting at degree 23. Hence the full function tail costs at most \(3b_{23}<1/100\) and the derivative tail at most \(3b_{23}23^2<5\). This proves (8). For every sufficiently close nonresonant \(R\), the field \(H_1(r_R(\mu),\mu)\) retains all three transverse zeros. Consequently the two real fields in (7) have three transverse common zeros in the positive-radius meridian.

## The two conormal slopes are physical and nonzero

For the axial incidence sign \(\sigma=\pm1\) the full-ball conormal on the north cap has the expansion
\[
 q(t)=\sum_{\ell\ge0}\sigma^\ell v_\ell P_\ell(1-t),\qquad
 v_\ell=(2\ell+1)i^\ell\frac{-i}{R^2 h_\ell(R)} .
\]
This is the Wronskian formula for the genuine plane plus the outgoing full-ball scattered field. In particular \(q_1=-\sum_\ell \ell(\ell+1)\sigma^\ell v_\ell/2\). At \(R=2\pi\) the rigorous enclosures are
\[
 \begin{array}{c|c}
 \sigma&\operatorname{Im}(\bar q_0q_1)\\ \hline
 +1&(-0.148,-0.147)\\
 -1&(27.52,27.53).
 \end{array}                                                       \tag{9}
\]
The exterior problem is regular at this radius. For the finite sums use degrees \(0,\ldots,25\). The Neumann recurrence gives \(y_{25}/y_{24}>25/R\), \(y_{24},y_{25}<0\), and \(51/(R^2|y_{25}|)<10^{-11}\), checked in the code. The first ratio propagates to \(y_\ell/y_{\ell-1}\ge\ell/R\) for all \(\ell\ge25\). Thus consecutive \(v_\ell\) modulus *majorants* \((2\ell+1)/(R^2|y_\ell|)\) decrease by a factor below \(1/3\) there. After weighting by \(\ell(\ell+1)/2\) their consecutive ratios are below \(1/2\). The total omissions have modulus below \(10^{-11}\) and \(10^{-8}\) for \(q_0\) and \(q_1\), respectively. This proves (9) with the rational arithmetic below. Exterior continuity in \(R\), also immediate from the locally uniform Hankel series, preserves both determinants. Choose a single sufficiently close nonresonant \(R\) satisfying this condition and (8).

For each axial direction, (6) implies all three regular meridional zeros persist in the single-window *physical screen field* for sufficiently small \(\epsilon>0\). Indeed choose pairwise disjoint compact disks about the three limiting points where the Jacobian is invertible and the boundary degree is nonzero. The normalized pair in (6) is an invertible real-linear change of the complex pressure values for each fixed small \(\epsilon\). Its \(C^1\) convergence preserves both conditions on the disks, so there is a true complex zero in each. A common \(\epsilon\) works for both signs.

## A spherical-type thick solid and the phase flow

Fix this \(\epsilon\). A nested family of regular neighborhoods of the screen is obtained by writing \(\mu=z/r,\ c_0=\cos(\epsilon/R)\) and
\[
 \Phi(\mu)=
 \begin{cases}0,&\mu\le c_0,\\ \exp[-1/(\mu-c_0)],&\mu>c_0.\end{cases}
 \qquad
 K_h=\{(r-R)^2+\Phi(\mu)\le h^2\}.
\]
Take this definition on \(R/2<r<3R/2\) at sufficiently small \(h>0\). Both spherical faces close regularly at the south axis. The level boundary is regular by its radial derivative except at \(r=R\), where \(\Phi'\ne0\). The positive-radius meridian has one smooth wall arc between two regular contacts on the south portion of the axis. The meridian section is the disk between this arc and its axis segment. Rotation gives a smooth spherical wall bounding a closed three-ball with connected exterior.

To justify the physical field limit, work in an enclosing ball with the exact outgoing boundary condition. The \(H^1\) spaces of zero extensions through \(K_h\) increase as \(h\downarrow0\), with dense union in the Dirichlet screen space. Indeed smooth functions vanishing in a neighborhood of the screen belong to the solid space for sufficiently small \(h\), and define the screen-space closure. The equivalence to imposing zero trace on the two faces follows since the smooth rim has zero capacity. A common Gårding inequality holds for the enclosing-ball forms. An unbounded sequence of physical norms, after normalization, has a weak \(H^1\), strong \(L^2\) limit solving the homogeneous outgoing screen problem, by testing on the dense union. Rellich uniqueness and the connectedness of the one-window sphere complement give zero, and the Gårding bound contradicts normalization. Applying the same test argument to the bounded solutions gives strong \(L^2\) convergence to the screen field and, by interior elliptic regularity, \(C^j\) convergence near the three fixed meridian disks. Thus the actual positive thickness can be chosen to retain all six incidence-specific regular zeros. The geometry remains exactly rotationally invariant.

Write \(U=u+iv\) near one regular meridian zero \((\rho_0,z_0)\), with \(\delta=\partial_\rho u\,\partial_zv-\partial_z u\,\partial_\rho v\ne0\). Axisymmetry gives no azimuthal current, and \(\operatorname{div}J=0\) gives a local stream function \(\psi_\rho=\rho J_z,\ \psi_z=-\rho J_\rho\). At the zero,
\[
 D(J_\rho,J_z)=\delta
 \begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 D^2\psi=\rho_0\delta I.
\]
The Morse lemma gives a meridian disk foliated, off its center, by regular closed stream curves. Rotation gives an invariant open solid torus. Each regular current orbit inside is periodic, encloses a single complex meridian zero of local degree of absolute value one, and gains exactly \(2\pi\) because \(d(\arg U)(J)=|J|^2/|U|^2>0\). Choose nonoverlapping disks for the three distinct radii or latitudes for each fixed sign.

Both sets of three rank-two zeros persist for every sufficiently small rotational smooth shape perturbation and all frequencies in an open interval about \(k_*\). The genuine total fields on their fixed compact fluid disks vary in \(C^1\) jointly with the frequency and shape. This follows by pulling the truncated exterior variational problem to its original domain by a collar diffeomorphism, using continuity of the inverse with the exact outgoing enclosing-sphere condition and then interior elliptic regularity near the disks. Approximate the smooth meridian by an analytic spherical-type meridian in this neighborhood. For example double the physical meridian by reflection of the radial coordinate across its axis to form a regular smooth closed plane curve. Fourier truncations of a symmetric arclength parametrization preserve reflection and transverse intersections with the axis. They also converge as smooth rotated walls at both poles: the height is an even smooth function of radial distance there, and each fixed Cartesian derivative of its radial extension is controlled by finitely many derivatives of the even height. The resulting analytic solid proves the stated theorem after rescaling and rotation.

The further choice that this *same* real-analytic reference is identifiable among all original smooth obstacles at **every** positive-frequency single-plane experiment follows on applying the existing spherical-type analytic density theorem to this open meridian neighborhood. Its admissible profiles have the same fixed axis. The phase-current construction and the shape and frequency openness above are independent of that density result. [Spherical-type analytic density theorem, revised complete source](./axis-touching-analytic-profiles-interior-sector-controls-all-single-planes-v2.md) and [native verification of the revised result](./axis-touching-analytic-profiles-all-single-planes-review-02/verification.json).

## Reproducible rational coefficient checks

In the stand-alone Python code below all elementary interval operations round their endpoints outward. The analytic tail bounds above extend the finite computations to their full series.

```python
from fractions import Fraction as Q
D = 10**38
class I:
    def __init__(self, a, b=None):
        a, b = Q(a), Q(a if b is None else b)
        self.a, self.b = Q((a*D)//1,D), Q(-((-b*D)//1),D)
    @staticmethod
    def c(x): return x if isinstance(x,I) else I(x)
    def __neg__(s): return I(-s.b,-s.a)
    def __add__(s,t):
        t=I.c(t); return I(s.a+t.a,s.b+t.b)
    __radd__=__add__
    def __sub__(s,t): return s+-I.c(t)
    def __mul__(s,t):
        t=I.c(t); w=[u*v for u in (s.a,s.b) for v in (t.a,t.b)]
        return I(min(w),max(w))
    __rmul__=__mul__
    def __truediv__(s,t):
        t=I.c(t); assert t.a*t.b>0
        return s*I(1/t.b,1/t.a)
    def __rtruediv__(s,t): return I.c(t)/s
def ai(q,n):
    a=sum(Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    b=a+Q((-1)**n,(2*n+1)*q**(2*n+1))
    return I(min(a,b),max(a,b))
pi=16*ai(5,40)-4*ai(239,14)
R=2*pi
def rec(x,v0,v1,L):
    a=[I.c(v0),I.c(v1)]
    for l in range(1,L): a.append((2*l+1)*a[l]/x-a[l-1])
    return a
def bounds(x,a,b):
    assert Q(a)<x.a and x.b<Q(b),(float(x.a),float(x.b),a,b)
j=rec(R,0,-1/R,25)
y=rec(R,-1/R,-1/(R*R),25)
for l,lo,hi in [(1,'-.160','-.159'),(2,'-.077','-.075'),(3,'.098','.100'),
               (4,'.185','.187'),(5,'.167','.169'),(6,'.107','.109'),
               (7,'.054','.056'),(8,'.023','.025')]:
    bounds(j[l],lo,hi)
assert (y[25]/y[24]-25/R).a>0
bounds(51/(R*R*(-y[25])),0,'1e-11')
qp=[I(0),I(0)]
qm=[I(0),I(0)]
for l in range(26):
    g=(2*l+1)/(R*R*(j[l]*j[l]+y[l]*y[l]))
    a,b=-g*y[l],-g*j[l]
    for _ in range(l%4): a,b=-b,a
    for n,v in enumerate((a,b)):
        qp[n]=qp[n]+v
        qm[n]=qm[n]+(-1)**l*v
tail=I(Q(-1,10**11),Q(1,10**11))
qp=[v+tail for v in qp]
qm=[v+tail for v in qm]
for v,lo,hi in zip(qp+qm,['.00817','-.07735','.30015','-2.03692'],
                       ['.00818','-.07733','.30017','-2.03690']):
    bounds(v,lo,hi)

# Single-window moments of the two axial illuminations.
dqplus=[I(0),I(0)]
dqminus=[I(0),I(0)]
for l in range(26):
    g=(2*l+1)/(R*R*(j[l]*j[l]+y[l]*y[l]))
    a,b=-g*y[l],-g*j[l]
    for _ in range(l%4): a,b=-b,a
    for n,v in enumerate((a,b)):
        s=Q(-l*(l+1),2)*v
        dqplus[n]=dqplus[n]+s
        dqminus[n]=dqminus[n]+(-1)**l*s
rtail=I(Q(-1,10**8),Q(1,10**8))
for q,dq,lo,hi in [(qp,dqplus,'-.148','-.147'),(qm,dqminus,'27.52','27.53')]:
    dq=[v+rtail for v in dq]
    bounds(q[0]*dq[1]-q[1]*dq[0],lo,hi)

# Zeros of the angular derivative of the single-pole Poisson kernel.
p=rec(pi,0,1/pi,22)
C=[I(0)]+[Q(-(2*l+1)*l*(l+1),2)*p[l]/j[l] for l in range(1,23)]
assert sum(max(abs(v.a),abs(v.b))*l**4 for l,v in enumerate(C)) < 300000
def angular(mu):
    mu=I(mu); p0,p1,d0,d1=I(0),I(1),I(0),I(0)
    val,dval=I(0),I(0)
    for l,c in enumerate(C):
        val,dval=val+c*p1,dval+c*d1
        d0,d1=d1,((2*l+1)*(p1+mu*d1)-l*d0)/(l+1)
        p0,p1=p1,((2*l+1)*mu*p1-l*p0)/(l+1)
    return val,dval
for low,high,sign in [('-.6834','-.6829',-1),('.3088','.3094',1),('.9305','.9309',-1)]:
    low,high=Q(low),Q(high)
    left=angular(low)[0]; right=angular(high)[0]; slope=angular((low+high)/2)[1]
    assert (sign*left).b < Q(-1,100) and (sign*right).a>Q(1,100)
    assert (sign*slope).a > 5 + 300000*(high-low)/2
b23=Q(47*23*24,2**23)
assert 3*b23<Q(1,100) and 3*b23*23**2<5
print('single-window angular signs and both physical phase slopes passed')
```

