# Exact remaining analytic estimate

UNVERIFIED internal derivation, not an actual-divergence theorem.
The normalized formal solution is constructed in PROOF_DRAFT.md. Its
complete norm majorant closes with a factorial, not a geometric bound.
This note identifies an exact unbounded row of the raw construction and
explains the missing estimate without deleting terms or kernels.

## 1. A sharp probe of the raw triangular reconstruction

Use the notation of STATEMENT_DRAFT.md. Fix l=n+3j, j>=1. Regard the
already computed polynomial V_{l-1} as an independent input to the local
three-degree algebraic block that determines A_l. This is a linear
coefficient-map probe; it is NOT asserted that arbitrary such inputs
satisfy all earlier equations. In particular it is not a counterexample
to convergence of the actual recursively correlated sequence.

Vary this input by

  delta V_{l-1}=F(theta)H_{l-1},

holding all other inputs below l fixed. The input does not affect W_l,
since its PDE uses at most l-2 and its displaced wall values at most l-3.
At degree l+1, however, its PDE contribution is -(k^2+L)F H_{l-1}.
The wall variations there are zero. Put J=k^2+L, T0=X^2+Y^2, and
sigma=cos(l alpha). Since H_{l-1}(v_2)=-sigma zeta and
H_{l+1}(v_2)=sigma zeta, the unique two-wall solution is exactly

  delta V_{l+1}=-JF [T0 H_{l-1}+H_{l+1}]/(4l).             (B1)

At compatibility degree l+3 the PDE has precisely two changed terms:

  -J delta V_{l+1} -3kappa^2 X^2 L(F H_{l-1}).              (B2)

There is no change of W_l. V_{l+2} does not enter this compatibility.
The canonical inverse of the first term in (B2) is

  J^2F [T0^2 H_{l-1}/(32l(l+1))
                          +T0 H_{l+1}/(16l(l+2))].        (B3)

It is zero at v_1 and at v_2 equals

  sigma zeta J^2F/[32(l+1)(l+2)].                         (B4)

Use 4X^2 H_{l-1}=H_{l+1}+2T0 H_{l-1}+T0^2 H_{l-3} for the
second term in (B2). Its canonical inverse has v_2 value

  3kappa^2 sigma zeta LF/[16(l+1)(l+2)],                   (B5)

and zero v_1 value. The H_{l-3} term has zero value at v_2, including
the l=6 endpoint; there is no negative harmonic index here.

The only changed wall value at l+3 comes from the fifth coefficient
acting on V_{l-1}. It is zero at the first wall and

  -(l-1)sigma cos(alpha) g F, g=epsilon cos(r theta),       (B6)

at the second wall. A quartic displacement costs three degrees and
would have to act on V_l, whose harmonic-free part did not vary.
Two displacements cost at least six degrees, so they do not involve
V_{l-1} at this degree. Thus (B2) and (B6) retain every changed term.

Divide the exact residual by K_l from (P8), retaining T_l as an
operator on all frequencies. The total block variation satisfies

  T_l delta A_l = [(J^2+6kappa^2 L)/(4kappa l)]F
       +[8(l-1)(l+1)(l+2)cos(alpha)/(kappa zeta l)]gF.      (B7)

Each output zero mode must still be treated as a compatibility equation.
For the following probe all output frequencies lie in the cone, where
the proven positive denominators permit division.

## 2. The precise derivative loss persists under cone separation

Take F=e^(i ell theta), where ell=m+r(j-1). This is inside the permitted
support of V_{l-1}. The diagonal frequency ell is unaffected by the gF
term, because r>0 and g has only the two frequencies +/-r. Let

  lambda_ell=kappa^2(1/4-ell^2),
  tau_l(ell)=kappa^2(mu(l)^2-ell^2).

The exact coefficient of e^(i ell theta) in delta A_l is

  Q_l(ell)=[(k^2+lambda_ell)^2+6kappa^2 lambda_ell]
                    /[4kappa l tau_l(ell)].              (B8)

The slope hypothesis implies sqrt(b)>r/3: take the limit x->infinity
in mu'(x)>=r/3+delta. Put c=r/3. For fixed n as j->infinity,
ell/l->c and mu(l)/l->sqrt(b). Dividing numerator and denominator
in (B8) by their appropriate powers of l gives the explicit positive
limit

  Q_l(ell)/l -> kappa c^4/[4(b-c^2)]>0.                   (B9)

Normalize F by exp(-tau|ell-m|) if using the centered coefficient norm.
The input then has norm one, and the output diagonal coefficient has
norm |Q_l(ell)|. Thus the raw row from degree l-1 to the new harmonic
degree l is unbounded in that norm, even though its entire forcing
support stays strictly away from the periodic kernel.

At a common transverse radius rho>0, the homogeneous weights rho^(l-1)
and rho^l change this ratio only by the fixed factor rho. Therefore
this raw row is also unbounded on a single fixed-radius analytic
coefficient l1 space. Passing to a smaller radius rho'<rho controls
the row because l(rho'/rho)^l is bounded, but infinitely many such
losses require an additional analytic-scale argument.

This calculation falsifies only the inference that the cone and its
quadratic multiplier gap automatically make each raw triangular row
bounded on a fixed analytic space. The input above is independent
coefficient data. It may be inaccessible to the fully compatible
recurrence, and (B9) is not a lower bound on its actual V_{l-1} or A_l.
In particular there is no asserted divergence of the constructed formal
solution. Correlations between polynomial components and earlier
amplitudes are exactly what a stronger proof would have to exploit.

## 3. A genuinely necessary cancellation is already visible

For the immediate previous free amplitude A_{l-3}H_{l-3}, its contribution
at degree l-1 is proportional to T0 H_{l-3}, by (P6), rather than
H_{l-1}. Consequently the worst probe (B1) cannot simply be iterated
as if every degree supplied independent data. Doing that would assert a
false divergence proof. The block correlations need to be retained in
any sharper bound, not discarded by a scalar norm at every step.

Similarly, taking the large-degree size of separate terms in the accepted
background R_0 can be misleading: its leading powers combine through
D=a_2-eta a_1 and the leading equation LA=c_nD A. This warns against
using a termwise growth lower bound in either direction. No raw growth
calculation here establishes failure of a resummed coordinate transport.

The precise unresolved estimate is a bound for the ACTUAL solution of
the complete correlated block map, for some B_n<infinity,

  ||V_{n+s}||_{tau,m} <= M_n B_n^s,

or a comparable bound on genuine sector slices with a positive common
radius. The simultaneous raw estimate in PROOF_DRAFT.md gives only
[C_tau(n+1)^2]^s s!. It fully accounts for composition and all derivatives,
but loses the polynomial correlations exhibited above. A proof of the
geometric bound must recover those correlations or provide a different
analytic construction. No such bound, and no actual-divergence lower
bound, has been established in this round at writing.

## 4. Literature comparison: exactly what was and was not imported

For comparison of majorant mechanisms I read Alberto Lastra and Hidetoshi
Tahara, *Maillet type theorem for nonlinear totally characteristic partial
differential equations*, arXiv:1810.06349v1 (2018), pages 1--14, including
the definitions of (N), (GP), (R), the Newton polygon, and the complete
proof of Proposition 3. Version v1 is the current listed arXiv version
as checked this round. The PDF and once-extracted text are in downloads/.

Their equations are finite-order nonlinear PDEs (t partial_t)^M u=
F(t,x,{(t partial_t)^j partial_x^a u}_{j+a<=M,j<M}) with holomorphic F
and prescribed vanishing at t=0. Under the vanishing hypothesis on the
linear x-derivative coefficients they have a polynomial indicial symbol
L(k,l). Their generalized Poincare lower bound must be combined with
the Newton-polygon condition controlling EVERY derivative term; the
bound on L alone is not their convergence hypothesis. Proposition 3's
factorial weights compensate terms lying outside that polygon.

Our reduced equation after eliminating transverse polynomials includes
analytic wall composition and derivative orders which grow during the
elimination. It has not been put into their finite-order class, and their
regular-singularity condition has not been verified. Hence none of their
convergence or Gevrey theorems is invoked as a black box or as an external
dependency of STATEMENT_DRAFT/PROOF_DRAFT. The factorial proof there is
internal. This source clarified why a standalone spectral gap is not a
complete analytic proof; it does not settle the current convergence issue.

## 5. Second direct attempt: flatten both walls, retaining the full PDE

One can remove repeated wall composition by an actual analytic coordinate
change, but the operator must change with it. Write c=cos(alpha),
t=cX+zeta Y, g=epsilon cos(r theta), and set

  u=Y-a_1 X^4,
  v=-zeta X+cY-a_2 t^4-g t^5.                            (B10)

The (X,Y) Jacobian at zero is [[0,1],[-zeta,c]], of determinant zeta.
It has an analytic inverse near zero, uniformly for theta on a sufficiently
small complex strip about the compact real circle. This follows also
by writing (B10) as its invertible linear part plus a remainder with
derivative O((|X|+|Y|)^3) and applying the contraction iteration on a
fixed smaller polydisc; the uniformly convergent analytic iteration
gives the analytic inverse. The coordinate radius depends on the wall
parameters and the chosen theta strip, not on the leading degree n.

Let W(theta,u,v)=V(theta,X,Y), with X and t now denoting the inverse
analytic coordinate functions. Put Q=4a_2 t^3+5g t^4 and B=-g' t^5,
where here primes mean theta derivatives. Direct differentiation gives

  A_uu=1+16a_1^2 X^6,
  A_uv=c+4a_1 zeta X^3+4a_1 c Q X^3-zeta Q,
  A_vv=1+Q^2,
  B_u=-12a_1 X^2,
  B_v=-12a_2 t^2-20g t^3.                               (B11)

The old theta derivative at fixed X,Y becomes D_theta=partial_theta+
B partial_v. Since D_theta t=0, D_theta B=-g''t^5. The EXACT transformed
equation is therefore

  A_uu W_uu+2A_uv W_uv+A_vv W_vv+B_u W_u+B_v W_v+k^2 W
  +kappa^2(1-kappa X)^(-2)
       [W_theta,theta+2B W_theta,v+B^2 W_vv-g''t^5 W_v+W/4]=0.  (B12)

The two wall conditions are now W(theta,0,v)=W(theta,u,0)=0, so
formally W=uv H. The degree-preserving leading operator on H is

  L_0 H=uv(H_uu+2cH_uv+H_vv)
       +2(v+cu)H_u+2(cv+u)H_v+2cH.                      (B13)

All expressions in (B11)--(B13) follow from the displayed change of
variables. In particular the mixed theta-normal terms, g'' term and
new transverse principal coefficients are retained; the flattened
problem is not treated as the old Euclidean Helmholtz equation.

This route does not yet yield a convergence theorem. The homogeneous
degree-d restriction of L_0 is a matrix of increasing size, and it has
a nonzero polynomial kernel precisely when d+2 is a positive multiple
of three: multiplying a kernel element by uv and undoing the linear
coordinate change gives a homogeneous harmonic polynomial vanishing
on the two rays. The lifted scalar T_l occurs only after solving out
the complementary components and imposing compatibility three degrees
later. One cannot replace (B13) by T_l at its leading degree or assume
an inverse for its entire kernel. The finite scalar characteristic
polynomial and regular-singularity hypotheses of the cited singular-PDE
theory have not been derived for this growing matrix problem.

Thus the second attempt reduces the wall part to a finite-order analytic
operator but leaves a precise unresolved block estimate: construct an
analytically bounded elimination of the complement of ker L_0, together
with its three-degree lifted compatibility, in norms that preserve the
radial-polynomial correlations. The explicit raw loss in (B7)--(B9)
shows why separate norms for each eliminated row do not supply that
estimate. This is a possible next analytic route, not an application
of an already applicable Fuchsian theorem.
