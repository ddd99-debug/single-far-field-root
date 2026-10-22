# Proof of the integrated transfer theorem

**AUTHOR_UNVERIFIED.** All new claims below are internal steps in this
one candidate. No unverified local-stability result is invoked and no
new fact has been submitted.

Use the definitions in STATEMENT.md. A radius without an indicated
center is centered at \(o\), except for the balls in a chain.
The bound defining \(F_K\) bounds both \(m^2\) and \(n^2\), hence makes
the set finite; its dependence on \(m^2\) makes it symmetric.
Pairing \(m\) and \(-m\) gives the real factors \(t^2+m^2\) in \(P\),
with a possible additional factor \(t\); the printed \(Q\) is real
and has \(Q(0)=1\).

## 1. Interior derivatives with only a baseline field norm

Let \(v\in H^1(B_t(c))\) solve \((\Delta+k^2)v=0\).
The lift
\[
 H_v(x,z)=e^{kz}v(x)
\]
is distributionally harmonic in \(B_t(c)\times\mathbb R\), hence in the
four-dimensional ball \(B_t^4(c,0)\). The usual harmonic mean-value
argument, applied first to mollifications on smaller balls and then
passed to the distributional limit, makes this a smooth harmonic
representative. It also justifies the Poisson formula used next.
For complex \(v\) apply the same argument to its real and imaginary
parts.

By coarea there is a radius \(s\in[t/2,t)\) with
\[
 \|H_v\|_{L^2(\partial B_s^4)}^2
       \le(2/t)\|H_v\|_{L^2(B_t^4)}^2.
 \tag{27}
\]
The radius-\(s\) Poisson kernel scales as
\({\cal P}_s(z,\zeta)=s^{-3}{\cal P}_1(z/s,\zeta/s)\).
Differentiate its integral formula at the center, then use
Cauchy--Schwarz on \(\partial B_s^4\). For a spatial multiindex
\(\alpha\) this gives
\[
 |\partial_x^\alpha v(c)|
 \le c_\alpha t^{-|\alpha|-2}\|H_v\|_{L^2(B_t^4)}
 \le\sqrt2 c_\alpha e^{kt}t^{-|\alpha|-3/2}
                         \|v\|_{L^2(B_t^3(c))}.
 \tag{28}
\]
Indeed the surface factor is
\(|\mathbb S^3|^{1/2}s^{3/2}\), the differentiated kernel is bounded by
\(s^{-3-|\alpha|}\max|\partial^{(\alpha,0)}{\cal P}_1(0,\cdot)|\),
and (27) supplies \((2/t)^{1/2}\). The definition of \(c_\alpha\)
in (7) is exactly a sufficient constant for these factors.
The last inequality uses
\(\|H_v\|_{L^2(B_t^4)}\le(2t)^{1/2}e^{kt}\|v\|_{L^2(B_t^3)}\).
Summing (28) proves
\[
 \sum_{|\alpha|\le q}|\partial^\alpha v(c)|
       \le E_q(k,t)\|v\|_{L^2(B_t(c))}.
 \tag{29}
\]
This proves every finite-order interior estimate used here, with its
radius and frequency dependence; no higher norm has been assumed.

For a prescribed center \(c=c_{j,l}\) and \(x\in B_{8r}(c)\), the ball
\(B_{4r}(x)\) is contained in \(B_{16r}(c)\subset{\cal K}_j\).
The same containment holds for centers on \(S_b\), since
\(B_{16r}(c)\subset{\cal C}_b\).
The coefficient expansion in (8), (29), and (6) therefore give
\[
 \|T(Z)U_j\|_{L^2(B_{8r}(c))}\le D_T A,\qquad T=P,Q.
 \tag{30}
\]
For all such centers, \(|c-o|\le S\) and
\(|x-o|\le S+8r\), as required by \(A_T(S+8r)\).
The real or imaginary part after multiplication by any constant of
modulus one has no larger norm.

The identities \([\Delta,Z]=0\) and
\([\Delta+k^2,T(Z)]=0\) hold as Cartesian differential identities:
the linear coefficient matrix of \(Z\) is antisymmetric, so its
contraction with the symmetric Hessian vanishes and its coefficient
Laplacians vanish. Thus all the fields in (30) solve Helmholtz on their
own actual domains. No rotation orbit is required to stay in a domain,
and no wall condition is assigned to a differentiated field.

## 2. A proved three-ball estimate and its complete iteration

If \(v\) solves Helmholtz near \(\overline{B_{8r}(c)}\), consider the
same lift \(H_v\). A harmonic function in a ball has an expansion into
homogeneous harmonic polynomials. This follows, for example, by
expanding the explicit Poisson kernel on any slightly larger concentric
sphere. Their restrictions of different degree are orthogonal on
\(\mathbb S^3\). Hence
\[
 \|H_v\|_{L^2(B_s^4)}^2=\sum_{n\ge0} a_n s^{2n+4},\qquad a_n\ge0.
 \tag{31}
\]
All degrees are retained. Hölder's inequality on this nonnegative
series, including the identically zero case, proves log convexity in
\(\log s\). Since \(4r=r^{1/3}(8r)^{2/3}\),
\[
 \|H_v\|_{B_{4r}^4}
       \le\|H_v\|_{B_r^4}^{1/3}\|H_v\|_{B_{8r}^4}^{2/3}.
 \tag{32}
\]
The product \(B_{2r}^3(c)\times(-2r,2r)\) lies in \(B_{4r}^4(c,0)\).
Consequently its integral and the elementary upper cylinder bounds give
\[
 (4r)^{1/2}e^{-2kr}\|v\|_{B_{2r}^3}
 \le \|H_v\|_{B_{4r}^4},\qquad
 \|H_v\|_{B_s^4}\le(2s)^{1/2}e^{ks}\|v\|_{B_s^3}.
 \tag{33}
\]
Combining (32)--(33) yields
\[
 \|v\|_{B_{2r}(c)}
 \le\sqrt2 e^{23kr/3}\|v\|_{B_r(c)}^{1/3}
                          \|v\|_{B_{8r}(c)}^{2/3}
 \le c_3\|v\|_{B_r(c)}^{1/3}\|v\|_{B_{8r}(c)}^{2/3}.
 \tag{34}
\]
Here and below unsubscripted ball norms in propagation are \(L^2\).
The exponential frequency factor is not dropped.

Now take any sequence of centers with increments at most \(r\),
and suppose \(\|v\|_{B_{8r}(c_l)}\le M\) at all centers. Since
\(B_r(c_{l+1})\subset B_{2r}(c_l)\), if
\(\|v\|_{B_r(c_0)}\le M\delta\), \(0\le\delta\le1\), iteration gives
\[
 \|v\|_{B_r(c_m)}
 \le c_3^{1+1/3+\cdots+3^{-(m-1)}}M\delta^{3^{-m}}
 \le H M\delta^{3^{-m}}.
 \tag{35}
\]
This also holds for \(m=0\). If there are at most \(J\) steps, replace
\(3^{-m}\) by \(3^{-J}\); the inequality is preserved because
\(\delta\le1\). The terminal point and its gradient can now be bounded
by (29), with radius \(r\). In particular the \(H^1(W)\) observation
pays the starting \(L^2(B_r(c_*))\) norm and the derivative/trace loss
is paid at the terminal point by the equation.

## 3. Full baseline Cauchy control and the full outgoing representation

The sphere \(S_\rho\), \(\rho=b-24r\), encloses all original material.
For \(y\in S_\rho\), \(B_{4r}(y)\subset{\cal C}_b\). Applying (29)
to the complete \(U_j\), subtracting the unchanged plane, and using
\(|p|=1\), \(|\nabla p|=k\), \(A\ge1\), proves
\[
 f_j=s_j|_{S_\rho},\quad g_j=\partial_\nu s_j|_{S_\rho},\qquad
 \|f_j\|_{L^2(S_\rho)}+\|g_j\|_{L^2(S_\rho)}
       \le C_{\rm cau}A.
 \tag{36}
\]
The factor 2 in (9) is a harmless upper bound when passing from
pointwise estimates to this sum of norms. In particular normal
derivative control is derived from the field norm on a two-sided
fluid collar of the sphere, not presumed from an arbitrary \(H^1\)
trace at a boundary.

Let \(\Phi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)\), with
\((\Delta+k^2)\Phi_k=-\delta\). Green's identity on the annulus outside
\(S_\rho\), with a small ball about \(x\) removed, gives
\[
 s_j(x)=\int_{S_\rho}
 \left[f_j(y)\partial_{\nu_y}\Phi_k(x-y)
                   -g_j(y)\Phi_k(x-y)\right]\,dS_y,
 \qquad |x-o|>\rho.
 \tag{37}
\]
For completeness, the normal on the inner boundary of the exterior
annulus is \(-\nu_y\), which gives exactly the signs in (37).
The outer boundary integral vanishes in the limit: for fixed \(x\),
\(\Phi_k(x-y)=O(M^{-1})\) and
\((\partial_M-ik)\Phi_k(x-y)=O(M^{-2})\) on \(|y-o|=M\).
The outgoing hypotheses on \(s_j\) make the paired integrand
\[
 s_j(\partial_M-ik)\Phi_k
          -\Phi_k(\partial_M-ik)s_j
       =O(M^{-3})+o(M^{-2}).
 \]
Its surface integral tends to zero. No source has been restricted to a
local wall: (37) uses the complete field enclosing all material.

Simultaneous rotations of \(x\) and \(y\) about the axis through \(o\)
leave \(\Phi_k(x-y)\) invariant. Thus
\[
 Z_x\Phi_k=-Z_y\Phi_k,\qquad
 Z_x^q\Phi_k=(-1)^q Z_y^q\Phi_k.
 \tag{38}
\]
The radial derivative in \(y\) commutes with \(Z_y\). In fact, writing
\(Z_y=(J_a\eta)\cdot\nabla_\eta\) for the antisymmetric matrix
\(J_a\eta=a\times\eta\) and \(n=\eta/|\eta|\), one has
\(Z_y n=J_a\eta/|\eta|=(n\cdot\nabla_\eta)(J_a\eta)\), so the commutator
vanishes. The radial derivative also commutes with \(Z_x\). Therefore
\[
 T(Z_x)\partial_{\nu_y}\Phi_k
       =T(-Z_y)\partial_{\nu_y}\Phi_k.
 \tag{39}
\]
In (38)--(39) derivatives are applied to the kernel; no derivative of
\(f_j\) or \(g_j\) is required.

Write \(x=o+\ell\theta\), \(\ell=|x-o|\), and \(t=1/\ell\).
A direct rationalization of \(|\ell\theta-\eta|-\ell\) gives
\[
 \ell e^{-ik\ell}\Phi_k(o+\ell\theta-y)
       ={\cal A}(t,\theta,y),
 \tag{40}
\]
with (10). On the specified compact set,
\(g\ge1-\rho/r_*>0\). The formula remains smooth in a full
neighborhood of \(S_\rho\), uniformly down to \(t=0\).
All the finite \(y\) derivatives in (11) are therefore continuous
and bounded on a compact set. This proves \(G_T<\infty\) directly,
including at infinity; it is not an appeal to a field-dependent
far-field constant.

Differentiate (37) using (38)--(40), then use Cauchy--Schwarz and (36).
For \(\ell\ge r_*\) the result is
\[
 |T(Z)s_j(o+\ell\theta)|
       \le \ell^{-1}G_T
          \big(\|f_j\|_2+\|g_j\|_2\big)
       \le T_T A/\ell.
 \tag{41}
\]
This proves (15), and its supremum on \({\cal A}_L\) proves (16).

It also proves the required outgoing assertion, rather than merely
pointwise decay. More precisely (37)--(40) write
\[
 T(Z)s_j(o+\ell\theta)=
       \frac{e^{ik\ell}}{\ell}\,a_{T,j}(\ell^{-1},\theta),
 \tag{42}
\]
where \(a_{T,j}\) is smooth on the compact \(t,\theta\) parameter set:
it is the full integral of the smooth kernels against the fixed
\(L^2\) Cauchy data. Differentiation under this compact integral is
justified at every finite order. Hence
\[
 (\partial_\ell-ik)T(Z)s_j
   =-\frac{e^{ik\ell}}{\ell^2}
         [a_{T,j}(t,\theta)+t\partial_t a_{T,j}(t,\theta)]
   =O(\ell^{-2}).
 \tag{43}
\]
Its complete centered FF4 coefficient is
\(F_{T,j,o}(\theta)=4\pi a_{T,j}(0,\theta)\); in the original
origin convention it is
\(F_{T,j}(\theta)=e^{-ik\theta\cdot o}F_{T,j,o}(\theta)\).
All angular modes of the original Cauchy data remain in this formula.

No unbounded-region forward norm is concealed here. For example the
same compact formula with one Cartesian derivative shows
\(|s_j|+|\nabla s_j|\le C A/\ell\) for \(\ell\ge r_*\), with \(C\)
determined by the known kernel. This follows by writing
\(\nabla_x=\theta\partial_\ell+\ell^{-1}\nabla_{\mathbb S^2}\)
in (42) for \(T=1\). Thus the full \(H^1\) norm of \(U_j\) on
\(\{b<|x-o|<2L+16r\}\) is at most
\(C' A(1+L)^{3/2}\). The plane contributes the volume term and the
scattered term contributes at most a constant times \(A L^{1/2}\).
The sharper per-ball bound used in the axial propagation below does
not need even this volume factor.

## 4. The entire outgoing DtN map, including its operator norm

Here is a direct verification of the facts about (17) needed in the
proof. For each integer \(\ell\ge0\), the outgoing radial solution can
be written
\[
 h_\ell^{(1)}(t)=
 (-i)^{\ell+1}\frac{e^{it}}{t}
 \sum_{q=0}^{\ell}
    \frac{i^q(\ell+q)!}{q!(\ell-q)!(2t)^q}.
 \tag{44}
\]
Substituting the finite polynomial in the radial equation verifies
\[
 h''+2t^{-1}h'+[1-\ell(\ell+1)t^{-2}]h=0.
 \tag{45}
\]
For clarity, after factoring \(e^{it}/t\), the polynomial \(B(t)\)
satisfies \(B''+2iB'-\ell(\ell+1)t^{-2}B=0\);
the coefficient recursion is
\(b_{q+1}=i(\ell-q)(\ell+q+1)b_q/[2(q+1)]\), \(b_0=1\).
This gives exactly (44) and terminates at \(q=\ell\).

Let \(F_\ell(t)=|t h_\ell^{(1)}(t)|^2\).
It is an even polynomial in \(t^{-1}\): coefficients in (44) have
the form \(i^q\) times real numbers, so odd powers in the product with
its conjugate cancel. Its constant term is one.
Writing \(w=th_\ell^{(1)}\) and \(L_\ell=\ell(\ell+1)\), equation
\(w''+(1-L_\ell/t^2)w=0\) implies
\[
 F_\ell'''+4(1-L_\ell/t^2)F_\ell'
                    +4L_\ell t^{-3}F_\ell=0.
 \tag{46}
\]
This follows by differentiating \(w\overline w\) three times and
substituting the real-coefficient equation for both factors.
Equating coefficients in (46) gives
\[
 F_\ell(t)=\sum_{q=0}^{\ell}c_{\ell q}t^{-2q},\qquad c_{\ell0}=1,
 \quad
 c_{\ell,q+1}=
 \frac{(2q+1)(\ell-q)(\ell+q+1)}{2(q+1)}c_{\ell q}>0
 \quad(q<\ell).
 \tag{47}
\]
In particular \(h_\ell^{(1)}(t)\ne0\) for every real \(t>0\).

The radial current
\(t^2\operatorname{Im}(\overline h h')\) is constant by (45);
the leading term of (44) at infinity sets it equal to one.
Consequently
\[
 \operatorname{Im}\frac{h'}h=\frac1{F_\ell(t)}\in(0,1],
 \qquad
 \operatorname{Re}\frac{h'}h
  =-\frac1t+\frac{F_\ell'}{2F_\ell}
  \in[-(\ell+1)/t,-1/t].
 \tag{48}
\]
It follows that
\[
 \operatorname{Im}\lambda_\ell>0,\qquad
 |\lambda_\ell|\le k+(\ell+1)/b
 \le (k+1+b^{-1})\sqrt{1+\ell(\ell+1)/b^2}.
 \tag{49}
\]
The last inequality uses
\(\ell+1\le\sqrt{\ell(\ell+1)}+1\).
With precisely the norms (18), (49) proves the bounded extension
\(\|\Lambda_b^{\rm out}\|_{H^{1/2}\to H^{-1/2}}\le C_\Lambda\).
No uniform large-degree asymptotic or finite cutoff is being assumed.

For any smooth outgoing Helmholtz field outside \(S_\rho\), expansion
in the complete orthonormal spherical harmonics reduces the equation
of each coefficient to (45), with argument \(k|x-o|\).
Its two independent solutions are \(h_\ell^{(1)}\) and its conjugate
on positive real arguments. The Sommerfeld condition eliminates the
incoming conjugate: its \((\partial_r-ik)\) term has a nonzero
multiple of \(e^{-ikr}/r\), which is not \(o(r^{-1})\).
Thus its radial logarithmic derivative at \(b\) is \(\lambda_\ell\)
for every coefficient. Smooth traces and the boundedness just proved
give equality of the whole normal trace and \(\Lambda_b^{\rm out}\)
in \(H^{-1/2}\). This proves the claimed full outgoing DtN property.
For the fields \(T(Z)s_j\), smoothness and the required outgoing
condition have already been paid in (42)--(43).

## 5. The nonzero known-plane threshold

Write \(Zp=\ell_1(x)p\), where
\(\ell_1(x)=ik[a\times(x-o)]\cdot d\) is a linear polynomial.
If \(Z^q p=R_q(x)p\), then
\[
 R_0=1,\qquad R_{q+1}=ZR_q+\ell_1R_q.
 \tag{50}
\]
The operator \(Z\) does not increase polynomial degree. If \(d\) is
not parallel to \(a\), \(\ell_1\ne0\), and induction in (50) shows
that the top homogeneous term of \(R_q\), in \(x-o\), is
\(\ell_1^q\). Since \(P\) is monic, \(P(Z)p/p\) has the same nonzero
top term with \(q=\deg P\). The degree-zero case is \(P=1\).
For axial \(d\), \(Zp=0\), so \(P(Z)p=P(0)p\).
The symmetric factors in \(F_K\) give \(P(0)\ne0\) precisely when
\(0\notin F_K\). They give \(Q(Z)p=Q(0)p=p\) in every axial case.
All of these identities retain the original translated phase
\(e^{ikd\cdot o}\).

Let \(v=P(Z)p\ne0\). It is an entire Helmholtz solution, equal to a
polynomial times the fixed plane. Suppose \({\cal B}_b v=0\).
Put \(f=v|_{S_b}\) and \(g=\partial_r v|_{S_b}\). Interior Green's
identity gives
\[
 \int_{S_b}g\overline f
       =\int_{B_b}(|\nabla v|^2-k^2|v|^2)\in\mathbb R.
 \tag{51}
\]
On the other hand \(g=\Lambda_b^{\rm out}f\), and (49) gives
\[
 0=\operatorname{Im}\int_{S_b}g\overline f
       =\sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}
                 \operatorname{Im}\lambda_\ell\,|f_{\ell m}|^2.
 \tag{52}
\]
The smoothness of \(f\) justifies this sum. Every coefficient weight
is strictly positive, so all \(f_{\ell m}\) vanish. Thus \(f=0\)
and \(g=0\). The interior Green representation with both zero Cauchy
data makes \(v=0\) in \(B_b\); its polynomial factor must then be the
zero polynomial. This contradicts the choice of \(v\).
It proves \(b_P>0\) without presuming any lower bound on
\(\operatorname{Im}\lambda_\ell\) uniform in \(\ell\).

## 6. Propagation to the full sphere, trace loss, and \(P\) exclusion

Fix \(x\in S_b\). Append to each supplied own-fluid chain the shorter
great-circle arc on \(S_b\) from \(c_b\) to \(x\), subdivided into
arclength pieces at most \(r\). Its length is at most \(\pi b\).
All its \(B_{16r}\) buffers lie in \({\cal C}_b\) and outside all
material. The resulting number of steps is at most \(N_0\).
Every center has the a priori \(L^2(B_{8r})\) bound \(D_PA\) from
(30).

For \(w_j=P(Z)U_j\), the initial radius-\(r\) norm is at most
\(\varepsilon_P\), and also at most \(D_PA\). With
\(\delta=t_P=\min\{\varepsilon_P/A,1\}\) and \(D_P\ge1\), it is
at most \(D_PA\delta\). Formula (35), followed by (29), proves,
uniformly for every point of the entire sphere,
\[
 |w_j(x)|+|\nabla w_j(x)|
       \le E_1(k,r)H D_P A\,t_P^{\theta_0}.
 \tag{53}
\]
This pointwise argument does not introduce a sphere-covering number
or omit any part of the sphere.

For the spectral norms in (18),
\(\|f\|_{H^{1/2}}\le\|f\|_{H^1}\), where the square of the latter is
the surface integral of \(|f|^2+|\nabla_{S_b}f|^2\);
also \(\|g\|_{H^{-1/2}}\le\|g\|_{L^2}\).
The tangential gradient is bounded by the Cartesian gradient in
(53). Thus
\[
 \|{\cal B}_b w_j\|_{H^{-1/2}}
 \le (4\pi b^2)^{1/2}(1+C_\Lambda)
       E_1(k,r)H D_P A\,t_P^{\theta_0}
 \le C_PA\,t_P^{\theta_0}.
 \tag{54}
\]
These are the full value and normal-derivative trace costs, derived
from the original baseline norm and the local observation.

Section 3 makes \(P(Z)s_j\) outgoing, and Section 4 makes
\({\cal B}_b(P(Z)s_j)=0\) on the entire sphere. Therefore
\[
 {\cal B}_b w_j={\cal B}_b(P(Z)p).
 \tag{55}
\]
Equations (51)--(55) prove (20). For (21), the choice of threshold
makes the upper bound in (20) at most \(b_P/2\), even when the
minimum in (21) selects 1. This contradicts \(b_P>0\).
The argument is valid if the observation is zero; no division by an
observation or an unknown field norm occurs.

## 7. Axial propagation with a fixed phase and a paid exterior extension

Suppose now \(d\parallel a\), \(0\in F_K\), and choose the single
constant \(\beta\) in (22). The map from the compact phase circle
to the maximum of the two \(H^1(W)\) norms is continuous, so a
minimizer, when used, exists. Having chosen it, define on the
whole actual own domain
\[
 h_j=\operatorname{Im}(e^{-i\beta}Q(Z)U_j).
 \tag{56}
\]
Because \(k\) and \(Q\) are real and \(\beta\) is constant,
\((\Delta+k^2)h_j=0\). One does not change this phase at any
later center, radius, or angle.

For any center \(c\) with \(|c-o|\ge b\), all of \(B_{16r}(c)\)
is outside all material. For \(y\in B_{8r}(c)\), (41) and \(Q(Z)p=p\)
give
\[
 |h_j(y)|\le 1+|Q(Z)s_j(y)|
       \le\left(1+\frac{T_Q}{b-8r}\right)A.
 \tag{57}
\]
Thus the full \(L^2(B_{8r}(c))\) norm is at most
\(D_Q^{\rm ext}A\), independently of how far out \(c\) lies.
This is a derived exterior bound on the entire field, not a new
forward hypothesis on an enlarging region. On the original supplied
chain, (30) gives \(D_QA\), so \(M_QA\) controls every ball used.

For any \(x=o+\ell\theta\in{\cal A}_L\), append two paths to the
supplied chain: a great-circle arc on \(S_b\) from \(c_b\) to
\(o+b\theta\), then the radial segment to \(x\).
Their lengths are at most \(\pi b\) and \(2L-b\).
Subdivision gives increments at most \(r\) and at most \(N_L\)
steps in total. The original portion has the declared own-material
clearance; every appended buffer lies outside \(B_{b-16r}\),
which contains all material strictly inside it. This proves the
entire long-corridor cost, instead of inferring it from baseline
connectedness or assuming a fixed chain length as \(L\) grows.

The initial radius-\(r\) norm is at most \(M_QA\,t_Q\), by the
same minimum argument used for \(P\). Apply (35) with \(M=M_QA\),
then (29) with \(q=0,t=r\):
\[
 |h_j(x)|\le E_0(k,r)H M_QA\,t_Q^{\theta_L}
       \le C_QA\,t_Q^{\theta_L}.
 \tag{58}
\]
The bound holds at every point in the annulus. Its
volume-normalized \(L^2\) norm has exactly the same upper bound.
This proves (23), with the full deterioration \(3^{-N_L}\)
and no unproved power law for a local geometry modulus.

## 8. Phase-uniform plane lower bound and the strict axial comparison

The actual decomposition, with the same phase, is
\[
 h_j(x)=\sin(kd\cdot x-\beta)
              +\operatorname{Im}(e^{-i\beta}Q(Z)s_j(x)).
 \tag{59}
\]
Its second term need not be outgoing; no DtN identity is used for it.
The triangle inequality, (16), and (23) already imply the upper
bound for \(b_{\rm ph}(L)\) in (24).

We compute and bound that known-plane norm independently. The
volume of \({\cal A}_L\) is \(28\pi L^3/3\). For any \(\sigma>0\),
integrating first over directions parallel and perpendicular to \(d\)
gives
\[
 \int_{|y|<\sigma}e^{2ikd\cdot y}\,dy
       =\frac{4\pi}{(2k)^3}
              [\sin(2k\sigma)-2k\sigma\cos(2k\sigma)].
 \tag{60}
\]
Indeed the angular integral at radius \(u\) is
\(4\pi\sin(2ku)/(2ku)\), and its radial integral is (60).
Subtract the radius-\(L\) ball from the radius-\(2L\) ball, divide
by the annulus volume, and restore the original center \(o\).
The average of \(e^{2ikd\cdot x}\) is
\(e^{2ikd\cdot o}J(2kL)\), with \(J\) as in (25).
Since \(\sin^2 z=(1-\cos 2z)/2\), minimizing over the constant
phase gives exactly (25).

The modulus of this average is strictly below one: equality in the
triangle inequality for the average of unit complex numbers would
force \(e^{2ikd\cdot x}\) to be constant almost everywhere on the
open annulus, and then everywhere there by continuity. Its nonzero
directional derivative \(2ik e^{2ikd\cdot x}\) in direction \(d\)
rules this out. Hence \(b_{\rm ph}(L)>0\) at every positive \(L\).
For \(t=2kL\ge2\), the explicit expression gives
\[
 |J(t)|\le\frac{6+9t}{7t^3}\le\frac37<\frac12.
 \tag{61}
\]
It follows that \(b_{\rm ph}(L)^2\ge2/7>1/4\), in particular
the simpler bound \(b_{\rm ph}(L)\ge1/2\) used in the statement.

Finally fix \(L_*\) from (26), after \(A\) and the baseline geometry
have been supplied. The tail in (24) is then at most \(1/8\).
Its propagation exponent is the already paid
\(\theta_* = 3^{-N_{L_*}}\). Only now choose the local threshold
\(\varepsilon_Q^*\). If (22) holds with
\(\varepsilon_Q\le\varepsilon_Q^*\), (23) is at most \(1/4\).
Equation (59) would make a plane norm of at least \(1/2\) at most
\(1/4+1/8=3/8\), a contradiction.

This completes the integrated proof at author level. Each step used
the original complete fields, fixed \(k,d,p\), and explicitly
buffered actual-fluid regions. The argument never identified fields
on hidden common-fluid components, crossed an original material
wall, removed any original source, or rescaled the incident
coefficient. Whether the hypotheses can be supplied for a given
matching CB pair is the separate consumer question in RESULT.md.
