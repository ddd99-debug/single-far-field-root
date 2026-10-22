# Proof and stress tests of the complete second-wall probe

execution_backend: PHAROS. stage11b round17.
**AUTHOR_UNVERIFIED; no native gate.** The statement is S.md.
All new deductions below are internal to this one proof attempt.
No unverified finding is adopted as an accepted predecessor.

## 1. Physical domain and exact outgoing solutions

All notation and hypotheses are defined in S.md. Fix the finite positive
\(h\), not a limit. A compactly supported normal graph on \(P\) extends
in a tubular neighborhood of the actual outer wall to a smooth ambient
diffeomorphism. For small positive and negative parameter it fixes the
ports, the cavity and the inner deformation, and preserves the entire
material and fluid topology. Small independent normal graphs on
\(\Sigma\) preserve its legal bounded side and positive separation.
The construction needs only a sufficiently small parameter for each
fixed smooth direction; no uniform high-frequency size is asserted.

The region \(\Omega=E\setminus\overline D\) is connected. To see this,
join any of its points to infinity by a fluid path in the connected
\(G\), chosen transverse to \(\Sigma\) at its first crossing. Before
that crossing the path stays in \(\Omega\). The interior collar of
the complete connected \(\Sigma\), disjoint from \(\overline D\), is
connected. Every component of \(\Omega\) therefore meets this same
collar. This includes all fluid reached through the positive channels.

Write \(\Phi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)\) and
\(S_A f(x)=\int_A\Phi_k(x-y)f(y)\,dS_y\) for a complete surface \(A\).
The double layer uses the source normal derivative of this same kernel.
The complete exterior Dirichlet problems, not shell Dirichlet
problems, define every solution operator in S.md. A direct construction
uses the combined layer \(D_k-i\zeta S_k\), with real nonzero \(\zeta\),
on the entire smooth wall. Its trace operator is one half the identity
plus operators of order minus one. It is Fredholm of index zero.
A null density gives a zero-trace outgoing exterior solution; its
imaginary Green identity gives zero far field, and the full outgoing
spherical expansion gives zero solution. The interior layer field has
a homogeneous impedance boundary condition with nonzero imaginary
coefficient. Its imaginary Green identity gives zero boundary value;
zero Cauchy data and continuation make it zero. The layer jumps then
give zero density. This proves invertibility at every positive real
\(k\) and does not suppress interior resonances.

Smoothness to a smooth wall follows from local Dirichlet regularity.
After a smooth graph is pulled back to the fixed wall, differentiated
layer kernels contain displacement differences at their singularity;
these compensate the extra kernel derivative. Consequently the
pulled-back operators are twice differentiable on the smooth Sobolev
scale along every fixed smooth direction. The identity for the
difference of inverses gives the same differentiability of their
solutions. Interior evaluation at the separated \(\Sigma\) is smooth.
This is the standard carrying calculation reproduced in reviewed
C067 P, dependency §§1--3; here it concerns the same single complete
\(\Gamma_D\). We use neither C067's original target nor its old
homogeneous-adjoint conclusion.

For the new adjoint, start with the free-space layer
\(S_\Sigma\overline T\), whose equation is
\(L S_\Sigma\overline T=-\overline T\delta_\Sigma\), and subtract the
outgoing solution with its complete trace on \(\Gamma\).
This gives the unique \(v\), smooth on each side, with continuity and
jump as stated. Uniqueness follows by taking the difference, which is
an outgoing homogeneous zero-Dirichlet field on the entire \(G\).

We use native fact **edce6d1507222d53, part 1**, only at its exact scope:
the complete source representation
\(U=p-S_\Gamma g\), \(S_\Gamma g=p\) in \(D\) and by continuity on
\(\Gamma\), and the outgoing FF4 Green/flux normalization. No other
part of that fact, and no whole accepted target uniqueness theorem,
is needed.

## 2. Material variations and the full distributional sources

Along the material graph \(x+t\rho n+\frac12t^2\alpha n\), differentiate
the exact condition that the total physical field vanish on the
moving complete wall. Its first derivative is
\[
                  w_\rho|_\Gamma=-\rho g.
\]
Because the incident plane is fixed, \(w_\rho\) is homogeneous outgoing.
Its derivative on the original wall is
\(\partial_nw_\rho=-\Lambda_\Gamma(\rho g)\). A second differentiation
gives
\[
 a_{\rho,\alpha}|_\Gamma
       =-2\rho\partial_nw_\rho-\rho^2\partial_n^2U-\alpha g.
\]
On a zero-Dirichlet wall, the boundary Laplacian identity is
\(\partial_n^2U+H_\Gamma g=0\). This proves (2.1).

For two different directions, the mixed Eulerian boundary value is
\[
 a_{12}|_\Gamma=
 \rho_1\Lambda_\Gamma(\rho_2g)
 +\rho_2\Lambda_\Gamma(\rho_1g)
 +H_\Gamma\rho_1\rho_2g.
\]
Thus the diagonal statement also specifies the entire symmetric
second derivative by polarization. The operator is the complete
outgoing \(\Lambda_\Gamma\), including all cavity/channel feedback.

For a piecewise homogeneous field \(u\) with fluid boundary value \(f\)
and fluid normal derivative \(h\), extension by zero into the material
satisfies
\[
 L(\mathbf1_Gu)=h\delta_\Gamma+
                   \operatorname{div}(f n\delta_\Gamma)
                   +\mathbf1_G Lu. \tag{2.8}
\]
Test against a smooth compactly supported function: Green's identity
gives the boundary pairing
\(\int_\Gamma(h\varphi-f\partial_n\varphi)\), which proves the signs.
In particular \(U\) has the complete normal source \(g\delta_\Gamma\);
\(v\) has \(q\delta_\Gamma-\overline T\delta_\Sigma\).
Both \(w_\rho\) and \(a_{\rho,\alpha}\) retain the normal source over
all of \(\Gamma\), together with their generally nonzero Dirichlet
double-layer term. A zero Dirichlet value off \(P\) does not erase the
induced conormal source there.

The Eulerian fields \(w,a\) describe the original physical solution.
They are not derivatives of the n28 fixed-\(A\) effective expression.
Fixing \(\mathsf B_0\) removes retuning multipliers because there is no
matrix constraint in this chart. It frees neither the incident load
nor the radiation Gram. No assertion about a uniform
\(A_h(f)-A_h(0)\) budget is used in this proof.

## 3. Surface transport, adjoint duality, and reference area

Since the old normal \(N(x)\) is fixed in the graph chart, direct
chain differentiation at each reference \(x\in\Sigma\) gives (2.2).
No derivative of \(N\) occurs in this expression; the tangential
geometry is already contained in the Helmholtz identity for
\(\partial_N^2U\). For an arbitrary parametrized ambient curve the
usual term \(\nabla U\cdot A_\Sigma\) is present. We have specified
the normal-graph curve, for which it is \(\beta r\).
We do not assert that a tangential reparametrization leaves this
fixed-reference-area objective unchanged.

For any homogeneous outgoing \(w\) with complete value \(f\) on
\(\Gamma\), Green's bilinear identity with \(v\), split at \(\Sigma\),
is
\[
                    \int_\Sigma\overline T\,w
                          =\int_\Gamma f q. \tag{3.5}
\]
In fact the volume/source side of the identity for \(wLv-vLw\)
is \(-\int_\Sigma w\overline T\). The complete material boundary,
with fluid-outward normal \(-n\), contributes
\(-\int_\Gamma f q\). The outgoing-outgoing infinity terms cancel
bilinearly. Taking \(f=-\rho g\) proves (2.3).
Taking \(w=a\) will give its contribution to the Hessian.

It is important to differentiate the adjoint for this objective
with the correct measure. At the new surface \(X_t(\Sigma)\), the
source distribution is defined by
\[
 \langle\mu_t,\varphi\rangle
   =\int_\Sigma\overline{U_t(X_t(x))}\varphi(X_t(x))\,dS_x.
\]
As a physical-area layer its density is \(\overline{T_t}/J_t\).
Its derivative at zero is
\[
 \dot\mu=(\overline{W_\rho}+\eta\overline r)\delta_\Sigma
                    -\operatorname{div}
                         (\eta\overline T\,N\delta_\Sigma).
\]
Differentiating \(Lv_t=-\mu_t\) and the zero moving material
boundary proves (2.6) and the value \(-\rho q\) on \(\Gamma\).
Equivalently continuity differentiated at the moving interface gives
\([\dot v]=-\eta[\partial_Nv]=\eta\overline T\).
The derivative of the physical density includes
\(+H_\Sigma\eta\overline T\) in the differentiated negative jump.
The shifted second normal derivative has exactly the same term,
because \([\partial_N^2v]=H_\Sigma\overline T\).
The differentiated normal's tangential term has zero jump, since
the tangential gradient of the continuous v agrees on both sides.
The curvature terms cancel, giving
\([\partial_N\dot v]=-\overline{W_\rho}-\eta\overline r\).
Discarding the reciprocal area Jacobian would incorrectly leave a
curvature source in this fixed-reference problem.

## 4. Whole Hessian, its degeneracies, and the local mechanism

Direct differentiation gives
\[
 K''=\|\dot T\|^2+
                     \operatorname{Re}\int_\Sigma\overline T\,\ddot T.
\]
Pair \(a\) by (3.5) and (2.1). Its curvature and acceleration
terms are the integrals of
\((H_\Gamma\rho^2-\alpha)\operatorname{Re}(gq)\).
They vanish at material stationarity. The observation acceleration is
\(\int_\Sigma\beta\operatorname{Re}(\overline T r)\), which vanishes
at whole-wall stationarity. Expansion of the remaining squared norm
gives exactly (2.4).

The identity
\[
 \partial_N^2U=-H_\Sigma r-\Delta_\Sigma T-k^2T
\]
and
\(\operatorname{Re}(\overline T\Delta_\Sigma T)
 =\frac12\Delta_\Sigma|T|^2-|\nabla_\Sigma T|^2\)
prove (2.5). At a zero of \(T\), in particular,
\(c_\Sigma=|r|^2\); no exceptional set has been discarded.

A negative value of \(c_\Sigma\) persists on an open patch.
A nonzero real bump \(\eta\) there, with \(\rho=0\), has negative
second variation. Fix that smooth bump and then take sufficiently
small nonzero parameter; this is an actual descent.

When \(c_\Sigma\ge0\), complete the square where it is positive.
For a fully justified degenerate interpretation use the smooth
test \(\eta_\epsilon=B_\rho/(c_\Sigma+\epsilon)\). Then
\[
 2\int\eta_\epsilon B_\rho-\int c_\Sigma\eta_\epsilon^2
 =\int B_\rho^2
             \frac{c_\Sigma+2\epsilon}{(c_\Sigma+\epsilon)^2}.
\]
The integrand increases to \(B_\rho^2/c_\Sigma\) as
\(\epsilon\downarrow0\), with the infinite convention at a zero
where the numerator is nonzero. If \(B_\rho=0=c_\Sigma\), its
value is zero. Monotone convergence, together with the pointwise
completed-square upper bound, proves the supremum formula, including
the possibility of infinite value. Smoothness ensures that a nonzero
\(B_\rho\) at an isolated zero of \(c_\Sigma\) cannot be missed:
near that minimum \(c_\Sigma\le C\,\operatorname{dist}^2\), and
the two-dimensional surface integral diverges. Hence the
extended formulation retains such zeros as well.
Taking the infimum in \(\eta\) proves the equivalence asserted after
(2.7). It proves no sign for the resulting difference.

We record the connection with C067 without repeating its density
theorem. Locally write \(\Lambda_\Gamma=R_{\rm op}+iI_{\rm op}\)
by entrywise real and imaginary kernels. The outgoing/incoming
single-layer difference has a smooth kernel. A local parametrix of
the elliptic order-minus-one single layer therefore gives a real
bilinearly symmetric \(R_{\rm op}\) of order one with principal
symbol \(-|\xi|\), and a smoothing symmetric \(I_{\rm op}\).
This is a local parametrix, not an inverse of a resonant single layer.

Where \(g=u+i a=|g|e^{i\theta}\ne0\), material stationarity writes
\(q=i b\overline g\), with real \(b\). Expansion of
\(2\operatorname{Re}\int\rho q\Lambda_\Gamma(\rho g)\) gives the
real symmetric operator
\[
\begin{split}
 \mathscr A={}&M_a[M_b,R_{\rm op}]M_u
                    -M_u[M_b,R_{\rm op}]M_a\\
 &-M_{bu}I_{\rm op}M_u-M_uI_{\rm op}M_{bu}
  -M_{ba}I_{\rm op}M_a-M_aI_{\rm op}M_{ba}.
\end{split}
\]
There is no order-zero diagonal remainder: the first line is
\(M_a[[M_b,R_{\rm op}],M_u]
 -M_u[[M_b,R_{\rm op}],M_a]\).
The principal double-commutator symbol is
\[
 \frac{|g|^2}{|\xi|}
 \big(db\cdot d\theta-(db\cdot\widehat\xi)
                         (d\theta\cdot\widehat\xi)\big)
 =\frac{|g|^2}{|\xi|}db(\tau)d\theta(\tau).
\]
The separated observation map \(\rho\mapsto W_\rho\) is smoothing.
Thus the fixed finite-frequency real oscillatory directions in
C067 E apply to this new *material-only Hessian* after the actual
adjoint and full-source duality above have been supplied. The
radiation terms in \(I_{\rm op}\) remain present. Nothing in this
calculation signs the null-symbol terms or supplies uniform steps.

The usual fixed-plane Cauchy argument is applicable to \(g\):
it cannot vanish or have constant phase on an open wall patch.
In the first case \(U\), and in the second a real component of a
constant phase multiple of \(U\), has zero Cauchy data. Zero
extension across that smooth patch is distributionally homogeneous;
analyticity and continuation in \(G\) give a globally zero field
or component, contradicted by \(U=p+O(|x|^{-1})\).
Hence phase-regular points are dense on each nonzero-\(g\) chart.
This does not assert a global phase or a classification at its zeros.

## 5. Exact global identities for the surface-source adjoint

Let \(V=v|_\Sigma\) and let \(F_v\) denote its FF4 far field.
The same-normal jump and exterior uniqueness give
\[
          \partial_Nv|_{\rm in}
                      =\Lambda_\Sigma V+\overline T. \tag{5.1}
\]
Green's identity for \(U\) on \(\Omega\) gives the real energy
and conserved current
\[
 \int_\Omega(|\nabla U|^2-k^2|U|^2)
       =\operatorname{Re}\int_\Sigma\overline T r,\qquad
                 \operatorname{Im}\int_\Sigma\overline T r=0. \tag{5.2}
\]
The entire inner wall is zero Dirichlet and contributes zero, not
an omitted source. Under whole-wall stationarity both parts of
\(\int_\Sigma\overline T r\) vanish.

For clarity two positive outgoing identities also survive, with their
sources retained:
\[
 F_v(-d)=M,\qquad
 \frac{k}{16\pi^2}\|F_v\|^2
                       =\operatorname{Im}\int_\Sigma T V. \tag{5.3}
\]
Here is a source proof of the first identity. Formula (2.8) and
outgoing uniqueness give
\(v=S_\Sigma\overline T-S_\Gamma q\).
Its far field at \(-d\) is
\(\int_\Sigma p\overline T-\int_\Gamma p q\).
The actual zero wall gives
\(S_\Sigma\overline T=S_\Gamma q\) on \(\Gamma\).
By symmetry of the single-layer kernel and the accepted
\(S_\Gamma g=p\) there,
\[
 \int_\Gamma p q
  =\int_\Gamma g\,S_\Gamma q
  =\int_\Sigma\overline T\,S_\Gamma g
  =\int_\Sigma\overline T(p-U).
\]
This proves \(F_v(-d)=M\), with no new incident direction used as
physical data. The second identity follows by testing the equation
of \(v\) against its conjugate in a truncated complete exterior,
retaining \(-\overline T\delta_\Sigma\), and taking the imaginary
part. Its boundary-at-infinity limit is
\(k\|F_v\|^2/(16\pi^2)\). Neither identity says that \(v\)
is nonradiating.

Now fix a real scalar \(c\), form \(z_c\) and its traces as in S.md,
and substitute
\[
 V=i c\overline T+Z_c,\qquad
 \partial_Nv|_{\rm in}=i c\overline r+t_c
\]
in (5.1). This yields the exact boundary equation
\[
 i c(\Lambda_\Sigma\overline T-\overline r)
                  +\Lambda_\Sigma Z_c-t_c=-\overline T. \tag{5.4}
\]
Multiply bilinearly by \(T\), integrate over the COMPLETE surface,
and use (5.2). Put
\[
 A_\Sigma(T)=\int_\Sigma T\Lambda_\Sigma\overline T .
\]
The result is \(i cA_\Sigma(T)+C_c=-M\).
For the homogeneous outgoing auxiliary
\(\mathcal E_\Sigma\overline T\), the full FF4 flux identity is
\[
 \operatorname{Im}A_\Sigma(T)
           =\frac{k}{16\pi^2}
                   \|\mathcal F_\Sigma\overline T\|^2.
\]
Taking real and imaginary parts proves (3.2), including all signs.

Unlike the old imaginary optical test, the quantity
\(\operatorname{Re}A_\Sigma(T)\) below has an independently
evaluable strict sign in a stated geometry. Equations (5.3) alone
do not provide that sign.

## 6. A constant lock stops at the surface, then obeys its jump

Suppose \(q=i c\overline g\) on a nonempty open patch, with a real
constant \(c\). In a neighborhood of the patch on its fluid side,
\(z_c=v-i c\overline U\) is homogeneous and has zero value and
normal derivative on the patch. Extension by zero through the
patch is distributionally homogeneous (both source terms in (2.8)
are zero). Constant-coefficient elliptic analyticity and continuation
therefore give \(z_c=0\) on the connected \(\Omega\).

We make no continuation through the source surface. At \(\Sigma\)
instead \(V=i c\overline T\), and (5.4) reduces to
\[
                i c(\Lambda_\Sigma\overline T-\overline r)
                             =-\overline T. \tag{6.1}
\]
The scalar \(c\) cannot be zero: otherwise \(v=0\) in \(\Omega\),
its zero trace makes its exterior outgoing continuation zero, and
the jump gives \(T=0\), contrary to \(M>0\).

The outgoing field with boundary \(\overline T\ne0\) has nonzero
far field: zero far field would force it to vanish outside a
large sphere and then everywhere outside \(E\), contradicting its
boundary value. Divide (6.1) by \(ic\), pair with \(T\), and use
(5.2). The resulting complex identity is
\(A_\Sigma(T)=iM/c\). Its imaginary part gives
\[
 \frac{k}{16\pi^2}\|\mathcal F_\Sigma\overline T\|^2=M/c .
\]
It follows that \(c>0\). Taking the real part gives
\(\mathfrak E_\Sigma(T)=0\).
This proves (3.4) without using an invalid homogeneous path to
infinity. In particular any independently computed nonzero value
of \(\mathfrak E_\Sigma(T)\) excludes this exact constant-lock
configuration.

## 7. Complete spherical sign, with every radial mode retained

Let \(\Sigma=S_R(x_0)\), with the same material-outward radial normal.
Use an orthonormal spherical-harmonic basis on the physical sphere.
The full outgoing exterior solution with coefficient \(f_{\ell m}\)
has radial factor
\[
     \frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kR)},\qquad
 \Lambda_R f_{\ell m}
       =\lambda_\ell f_{\ell m},\quad
 \lambda_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)} .
\]
No finite harmonic truncation is made. We prove
\(\operatorname{Re}\lambda_\ell\le-1/R\) for every integer
\(\ell\ge0\) and every positive real \(kR\).

For an elementary complete verification put \(L_\ell=\ell(\ell+1)\).
Substituting a finite inverse-power ansatz into the radial ODE gives
\[
 h_\ell^{(1)}(z)=(-i)^{\ell+1}\frac{e^{iz}}z
   \sum_{j=0}^{\ell}
        \frac{(\ell+j)!}{j!(\ell-j)!}
                        \left(\frac{i}{2z}\right)^j .
\]
The expression solves the radial equation, has the outgoing leading
term, and thus specifies the outgoing radial solution. For
\(u(z)=z h_\ell^{(1)}(z)\) on the positive real line,
\[
 u''+(1-L_\ell/z^2)u=0.
\]
Its squared modulus \(P(z)=|u(z)|^2\) is a finite polynomial in
\(z^{-1}\), has leading constant one, and satisfies
\[
 P'''+4(1-L_\ell/z^2)P'+4L_\ell z^{-3}P=0. \tag{7.1}
\]
The odd inverse-power coefficients vanish because the coefficients
of the polynomial multiplying \(e^{iz}\) alternate real/imaginary:
the term at each odd total degree in its product with its conjugate
cancels with the swapped term. Write
\(P(z)=\sum_{j=0}^{\ell}a_{\ell j}z^{-2j}\).
Equating the coefficient of \(z^{-2j-3}\) in (7.1) gives
\[
 a_{\ell0}=1,\qquad
 a_{\ell,j+1}
  =\frac{(2j+1)(L_\ell-j(j+1))}{2(j+1)}a_{\ell j}
        \quad(0\le j<\ell).
\]
Every coefficient is positive. Equivalently,
\[
 a_{\ell j}=\frac{(\ell+j)!}{(\ell-j)!}
                         \frac{(2j)!}{2^{2j}(j!)^2}.
\]
It follows directly, with no possible real zero in the denominator,
that
\[
 \operatorname{Re}\lambda_\ell
 =-\frac1R-\frac1R
       \frac{\sum_{j=0}^{\ell}j a_{\ell j}(kR)^{-2j}}
            {\sum_{j=0}^{\ell}a_{\ell j}(kR)^{-2j}}
 \le-\frac1R. \tag{7.2}
\]
Finite harmonic sums prove the corresponding quadratic inequality.
For a smooth trace the complete series converges on the natural
\(H^{1/2}\)-to-\(H^{-1/2}\) scale; alternatively (7.2) also bounds
\(-\operatorname{Re}\lambda_\ell\le(\ell+1)/R\), so the real
quadratic series converges absolutely in that trace norm. Density
extends it to \(H^{1/2}\). This proves (4.1).

Literature corroboration, not an unexpanded carrying black box:
Gräßle and Sauter, *Dirichlet-to-Neumann operator for the Helmholtz
problem with general wavenumbers on the n-sphere*,
arXiv:2503.18837v3 (19 June 2026), equation (4.13),
Theorem 4.1(ii), Lemma 4.2 and its proof give the same bound.
Their equation is \(-\Delta+s^2\), their infinity condition is
\(\partial_ru+su=o(r^{-1})\) in dimension three, and their normal
points out of the ball. Thus \(s=-ik\), \(\nu=(3-2)/2=1/2\),
and their coefficient \(z_{\ell,\nu}(sR)/R\) is our
\(\lambda_\ell\). Their inequality
\(-\operatorname{Re}z_{\ell,\nu}\ge\nu+1/2=1\) is exactly (7.2)'s
needed bound. The version and proof passages were actually read;
no statement about arbitrary surfaces is imported.

Apply (4.1) to \(f=\overline T\). Since \(M>0\),
\(\mathfrak E_\Sigma(T)\le-M/R<0\), contradicting (3.4).
This is the spherical constant-lock exclusion. Combining the same
strict bound with (3.2) proves (4.2).

Finally, on a phase-regular patch where the hypothesized lock obeys
\(db=\lambda\,d\theta,\lambda\ge0\), the smooth function \(\lambda\)
cannot vanish on a nonempty open subset: that would make \(b\)
constant there. Hence its positive set is dense in the phase-regular
patch. This proves only the stated density, not pointwise strictness
at every phase-critical point or at every zero of \(g\).

## 8. Attempts to extend the conclusion and exact failures

**Attempt A: use imaginary optical positivity for arbitrary locks.**
The complete identities are (5.3). They retain the nonzero source
pairing \(\operatorname{Im}\int TV\). They neither set that pairing
to zero nor turn \(q=i b\overline g\) with variable \(b\) into a
global constant multiple. This repeats the scope of the old optical
obstruction, now with its correct layer source; it is not a new
contradiction.

**Attempt B: extend the spherical real sign to every enclosing wall.**
The full principal symbol of \(\operatorname{Re}\Lambda_\Sigma\) is
negative, but that alone does not sign its complete quadratic form.
No theorem or actual counterexample establishing an arbitrary-wall
sign was found in this bounded probe. The exact identity, for any
larger enclosing sphere \(S_R\) and \(w=\mathcal E_\Sigma\overline T\),
is
\[
 \mathfrak E_\Sigma(T)
 =\operatorname{Re}\int_{S_R}\overline w\Lambda_R w
       -\int_{B_R\setminus\overline E}
                              (|\nabla w|^2-k^2|w|^2).
\]
The retained finite-annulus energy has no supplied sign. Thus a
negative outer-sphere form alone cannot settle arbitrary \(\Sigma\).
We do not claim that this shows the arbitrary-wall assertion false.

**Attempt C: transfer the constant-lock conclusion to variable \(b\).**
For each \(c\) the exact defect has zero value on the complete
\(\Gamma\), but on \(P\) its normal derivative is
\(i(b-c)\overline g\). Unique continuation does not set this to zero.
The actual boundary return \(C_c\) in (3.2) remains.
On a sphere its imaginary part must be at least \(cM/R\) for \(c>0\).
Neither \(db=\lambda d\theta,\lambda\ge0\), nor the complete local
symbol calculation, bounds this entire return from above.
Producing such a bound would require new global information, not
deleting the defect or replacing it by a local Cauchy solution.

**Attempt D: use the joint Hessian to declare all remaining points
unstable.** Formula (2.7) is exact, but the actual sign of
\(Q_P-S_\rho\) is not paid. If a finite direction makes it negative,
the usual fixed-direction Taylor argument gives genuine descent.
The formula alone is not that direction, an inverse, or a budget.
The old null-symbol localization cost still applies, and no
negative-\(k^2\)-only shortcut is asserted.

The counterexample screen therefore has two different outcomes.
The naive extension of the constant continuation argument is
logically invalid because of the explicit nonzero defect. The
universal variable-lock exclusion is **not refuted and not proved**:
we have no actual finite-\(h\) configuration satisfying the full
stationary system. Local CK models, halfspaces, freely chosen
densities, and a detached radial illumination are not offered as
counterexamples to it.

## 9. What this proof does and does not consume

The sign in §7 is supplied independently of the local material
Hessian, on the actual complete exterior of a spherical observation
wall. It removes the constant-lock possibility that the source jump
prevented one from excluding by C067's old infinity argument.
The nonzero return (4.2) is a precise remaining global quantity for
variable locks, with all its sources fixed.

No bound on that return from variable monotonicity is supplied.
Thus this is a scoped stationary-stage advance and an exact
global-defect frontier, not a solution of the full question for
arbitrary \(\Sigma\). The only statements made about local minima
beyond first stationarity are necessary second-variation tests.
Nothing supplies an enclosing complex-zero seed or convergence
to zero. The physical original \(k,d,p\), positive channels, full
fluid, matrix path, and FF4 convention have stayed fixed throughout.
