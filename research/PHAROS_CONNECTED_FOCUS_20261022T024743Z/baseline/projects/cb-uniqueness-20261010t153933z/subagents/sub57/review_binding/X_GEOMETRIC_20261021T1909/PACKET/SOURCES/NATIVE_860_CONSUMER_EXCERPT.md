## 7. Enter the local class with only the first physical budget

Suppose the physical hypotheses of the statement hold and the
complete FF4 functions are equal. Fact **e069ec44db95bf21**
gives \(U_1=U_2\) on the unbounded common exterior \(E\).
The mapped overlap is connected and meets \(E\), so it is
entirely contained in \(E\); equality holds on the full local
overlap. The original inclusions and fluid-side identifications
give both Euclidean equations and both complete zero-band traces.

Each restriction \(u_j=U_j|_{\Omega_{j,\Phi}}\) is individually
in \(H^1\) on the whole local side. For \(j=1\) this follows
also from (11)--(12). For \(j=2\), the closure of the mapped
bounded side is a compact subset of \(\overline{G_2}\).
Local \(H^1\) up to the actual whole smooth wall, and interior
regularity elsewhere in \(G_2\), give a finite cover of this
compact set by patches with finite \(H^1\) integral. Their sum
is finite. This gives membership for this field only, without
any uniform norm estimate on the second side or on \(\mathcal K_2\).

For \(d_1\le\delta_{\rm loc}<1/4\), we may use the coarser
bounds that the singular values of \(D\Phi\) lie in
\([1/2,3/2]\), \(\det D\Phi\ge1/8\), and
\(\|D\Phi\|_{\rm op}^2\le9/4\). Exactly as the individual
inequality (IP4) in ab6f20c968358530,
\[
\begin{split}
N_1^2
&=\int_{\Omega_{1,\Phi}}
\frac{|u_1(y)|^2+
 |D\Phi(\Phi^{-1}y)^T\nabla u_1(y)|^2}
 {\det D\Phi(\Phi^{-1}y)}\,dy\\
&\le8\int_{\Omega_{1,\Phi}}|u_1|^2
             +18\int_{\Omega_{1,\Phi}}|\nabla u_1|^2
 \le18 A_1^2.
\end{split}
\tag{46}
\]
Thus \(N_1\le\sqrt{18}A_1\). No second norm enters this conversion.
The local proposition supplies an absolute \(P\) error at most
\(\sqrt{18}A_1\eta_P(d_1)\), or an absolute \(Q\) error at most
\(\sqrt{18}A_1\eta_Q(d_1)\) for one attained constant phase.
All subsequent propagation is on the first actual own exterior.

## 8. Reuse the accepted global module on the first field alone

This section explicitly reproduces the part of accepted fact
**ab6f20c968358530**, embedded G.P, that is consumed. Its
estimates are individual-field estimates: the sum bound in its
old statement was used only to infer
\(\|U_j\|_{H^1(\mathcal K_j)}\le A\) separately. Here every
occurrence is justified instead by (12) for \(j=1\). The old
two-field exclusion theorem itself is not being invoked with
a weakened hypothesis.

The physical identities \([\Delta,Z]=0\) and
\([\Delta+k^2,T(Z)]=0\) hold on every open set: the derivative
matrix of the linear vector field \(a\times(x-o)\) is
antisymmetric and its coefficient Laplacians vanish. No rotation
of an entire obstacle is required. The interior estimate G.P (29)
and ball iteration G.P (35) read
\[
\sum_{|\alpha|\le q}|\partial^\alpha v(c)|
                      \le E_q(k,t)\|v\|_{L^2(B_t(c))},
\tag{47}
\]
\[
\|v\|_{L^2(B_r(c_m))}
 \le HM\delta^{3^{-m}}
 \quad\text{if }\|v\|_{L^2(B_{8r}(c_l))}\le M,\ 
 \|v\|_{L^2(B_r(c_0))}\le M\delta,\ 0\le\delta\le1.
\tag{48}
\]
Centers have increments at most \(r\). These are precisely the
accepted constants in statement (13). The first is obtained from
the four-dimensional harmonic lift \(e^{kt}v\) and its Poisson
kernel. The second follows from the complete homogeneous harmonic
expansion, whose squared-ball norm is
\(\sum_{n\ge0}a_ns^{2n+4}\), \(a_n\ge0\). Its log convexity gives
the three-ball inequality
\(\|v\|_{B_{2r}}\le2e^{8kr}\|v\|_{B_r}^{1/3}\|v\|_{B_{8r}}^{2/3}\);
iteration gives the exponent and \(H=(2e^{8kr})^{3/2}\).
All degrees and the zero function are included.

For a first-chain center, or a center on \(S_b\), each
\(B_{4r}(x)\), \(x\in B_{8r}(c)\), lies in the corresponding
\(B_{16r}\) buffer inside \(\mathcal K_1\). Applying (47) to
\(U_1\) and its fixed differential coefficients gives the individual
version of G.P (30),
\[
\|T(Z)U_1\|_{L^2(B_{8r}(c))}\le D_TA_1,\qquad T=P,Q.
\tag{49}
\]

The full baseline annulus pays the entire first scattered Cauchy
data on \(S_\rho\), \(\rho=b-24r\). Apply (47) on \(B_{4r}(y)\)
for each \(y\in S_\rho\), subtract the unchanged plane, and use
\(|p|=1\), \(|\nabla p|=k\), and \(A_1\ge1\). With
\(f=s_1|_{S_\rho}\), \(g=\partial_{\nu_y}s_1|_{S_\rho}\),
\[
\|f\|_{L^2(S_\rho)}+\|g\|_{L^2(S_\rho)}
                                      \le C_{\rm cau}A_1.
\tag{50}
\]
The enclosing sphere contains all original material. For
\(\Psi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)\), the full outgoing
representation is
\[
s_1(x)=\int_{S_\rho}
\big[f(y)\partial_{\nu_y}\Psi_k(x-y)-g(y)\Psi_k(x-y)\big]\,dS_y.
\tag{51}
\]
It comes from Green's identity in the exterior annulus. On its
outer sphere of radius \(M\), the paired integrand is
\(s_1(\partial_M-ik)\Psi_k-\Psi_k(\partial_M-ik)s_1
=O(M^{-3})+o(M^{-2})\), so its integral tends to zero.
There is no local-wall replacement of either Cauchy density.

Simultaneous rotations give \(Z_x\Psi_k=-Z_y\Psi_k\), and the
radial derivative in \(y\) commutes with \(Z_y\). For
\(x=o+\ell\theta\), \(t=\ell^{-1}\), rationalizing the distance
gives
\(\ell e^{-ik\ell}\Psi_k(o+\ell\theta-y)=\mathcal A(t,\theta,y)\).
On the compact parameter set in statement (15),
\(g\ge1-\rho/r_*>0\). The kernel, including its indicated
derivatives, is smooth down to \(t=0\). Differentiate (51) on
the kernel side and use (50). This is exactly G.P (41)--(43):
\[
|T(Z)s_1(x)|\le\frac{T_TA_1}{|x-o|}\quad(|x-o|\ge r_*),
\tag{52}
\]
and \(T(Z)s_1=e^{ik\ell}\ell^{-1}a_T(\ell^{-1},\theta)\)
with \(a_T\) smooth. In particular
\((\partial_\ell-ik)T(Z)s_1=O(\ell^{-2})\).
This pays the complete outgoing property as well as the full tail.
No field norm on an enlarging exterior region has been assumed.

The full DtN calculation G.P Section 4 gives, for every
\(\ell=0,1,\ldots\),
\[
\operatorname{Im}\lambda_\ell>0,\qquad
|\lambda_\ell|\le
(k+1+b^{-1})\sqrt{1+\ell(\ell+1)/b^2}.
\tag{53}
\]
Thus \(\|\Lambda_b^{\rm out}\|_{H^{1/2}\to H^{-1/2}}
\le C_\Lambda\), with exactly the spectral norms of the statement.
Every smooth outgoing field has its complete normal trace equal
to this DtN value: each spherical harmonic has its outgoing
Hankel radial factor, and the incoming factor is excluded by
Sommerfeld. For (52) the required outgoing property has just
been paid. This is an all-mode identity, with no truncation.

## 9. The first-field \(P\) consumer, reproducing G.P (53)--(55)

First, \(P(Z)p\ne0\) whenever \(d\not\parallel a\). In fact,
write \(Zp=\ell_1(x)p\), with
\(\ell_1=ik[a\times(x-o)]\cdot d\). If \(Z^qp=R_qp\), then
\(R_{q+1}=ZR_q+\ell_1R_q\). The top homogeneous term is
\(\ell_1^q\); \(P\) is monic. The degree-zero case is \(P=1\).
For axial \(d\), \(Zp=0\), hence \(P(Z)p=P(0)p\), nonzero
exactly when \(0\notin F_K\), while \(Q(Z)p=p\).
These expressions retain the original translated plane phase.

When \(v_p=P(Z)p\ne0\), the known \(b_P\) is positive.
Otherwise its entire regular solution would have Cauchy data
\(f_p,g_p\) on \(S_b\) with \(g_p=\Lambda_b^{\rm out}f_p\).
Interior Green's identity makes \(\int g_p\overline{f_p}\) real,
whereas (53) makes its imaginary part
\(\sum_{\ell,m}\operatorname{Im}\lambda_\ell |(f_p)_{\ell m}|^2\).
Every weight is positive, so all coefficients vanish.
Then both Cauchy data vanish; Green representation makes \(v_p\)
zero inside the sphere, contrary to its nonzero polynomial times
plane expression. No lower bound uniform in \(\ell\) is required.

Let \(w_1=P(Z)U_1\) and suppose
\(\|w_1\|_{H^1(W)}\le\varepsilon_P\). Put
\(t_P=\min\{\varepsilon_P/A_1,1\}\). Its initial radius-\(r\)
norm is at most \(D_PA_1t_P\), using the observation when
\(\varepsilon_P/A_1\le1\) and (49) otherwise.
For any point \(x\in S_b\), append to the first supplied chain
the shorter great-circle arc from \(c_b\) to \(x\), with steps
at most \(r\). This adds at most \(\lceil\pi b/r\rceil+1\)
steps and all buffers lie in the full baseline annulus. There
are at most \(N_0\) steps. Applying (48) and then (47) gives
the original G.P (53) at \(j=1\),
\[
|w_1(x)|+|\nabla w_1(x)|
       \le E_1(k,r)HD_PA_1t_P^{\theta_0}.
\tag{54}
\]
For the full spectral traces, \(\|f\|_{H^{1/2}}\le\|f\|_{H^1}\)
and \(\|g\|_{H^{-1/2}}\le\|g\|_{L^2}\); the surface gradient
is bounded by the Cartesian gradient. Thus G.P (54) becomes
\[
\|\mathcal B_bw_1\|_{H^{-1/2}(S_b)}
 \le(4\pi b^2)^{1/2}(1+C_\Lambda)
       E_1(k,r)HD_PA_1t_P^{\theta_0}
 \le C_PA_1t_P^{\theta_0}.
\tag{55}
\]
The entire scattered term is outgoing by (52), so its full
DtN residual is zero. G.P (55) is consequently
\[
\mathcal B_bw_1=\mathcal B_b(P(Z)p),\qquad
0<b_P\le C_PA_1t_P^{\theta_0}.
\tag{56}
\]
There has been no use of \(U_2\) anywhere in (47)--(56).
If \(\varepsilon_P\le\varepsilon_P^*\) in statement (19),
the last upper bound is at most \(b_P/2\).
When the minimum in (19) selects one, this follows from
\(b_P\ge2C_PA_1\); in the other case it follows by substitution.
Both contradict \(b_P>0\), including zero observations.

## 10. The first-field axial \(Q\) consumer, reproducing G.P (56)--(59)

Suppose \(d\parallel a\) and \(0\in F_K\). Fix the one attained
constant phase \(\beta\) supplied on \(W\) by (OS-Q), and assume
its error is at most \(\varepsilon_Q\). Define on all of \(G_1\)
\[
h_1=\operatorname{Im}(e^{-i\beta}Q(Z)U_1).
\tag{57}
\]
This is G.P (56) for \(j=1\). Since \(k,Q\) are real and
\(\beta\) is constant, \(h_1\) solves Euclidean Helmholtz.
The phase is kept fixed at every subsequent point and radius.

For a center \(c\) with \(|c-o|\ge b\) and \(y\in B_{8r}(c)\),
all its required buffers are outside all original material.
Since \(Q(Z)p=p\), (52) gives the exact G.P (57) estimate
\[
|h_1(y)|\le1+|Q(Z)s_1(y)|
                  \le\left(1+\frac{T_Q}{b-8r}\right)A_1.
\tag{58}
\]
The radius-\(8r\) norm is at most \(D_Q^{\rm ext}A_1\),
independent of the radius of \(c\). On the original first
chain it is at most \(D_QA_1\) by (49), so \(M_QA_1\)
bounds every ball used below.

For \(L\ge2b\) and \(x=o+\ell\theta\) in
\(\mathcal A_L=\{L<|x-o|<2L\}\), append the arc on \(S_b\)
from \(c_b\) to \(o+b\theta\), followed by the radial segment
to \(x\). The respective lengths are at most \(\pi b\) and
\(2L-b\). With steps at most \(r\), there are at most \(N_L\)
steps in total. The original buffers have their declared
own-material clearance; the appended buffers lie outside
\(B_{b-16r}\), which encloses all material.
Set \(t_Q=\min\{\varepsilon_Q/A_1,1\}\).
The initial norm is at most \(M_QA_1t_Q\).
Equations (48) and (47) with \(q=0,t=r\) yield G.P (58),
\[
|h_1(x)|\le E_0(k,r)HM_QA_1t_Q^{\theta_L}
                              \le C_QA_1t_Q^{\theta_L}.
\tag{59}
\]
For \(\|v\|_{{\rm av},\mathcal A_L}
=|\mathcal A_L|^{-1/2}\|v\|_{L^2(\mathcal A_L)}\), the
same bound holds for the average norm.

The original unit plane and the same phase give G.P (59),
\[
h_1(x)=\sin(kd\cdot x-\beta)
              +\operatorname{Im}(e^{-i\beta}Q(Z)s_1(x)).
\tag{60}
\]
Its second term is bounded by the full tail (52); it is not
declared outgoing and no DtN cancellation is applied to it.
Thus, with the known-plane quantity
\[
b_{\rm ph}(L)=\min_{\gamma\bmod\pi}
          \|\sin(kd\cdot x-\gamma)\|_{{\rm av},\mathcal A_L},
\]
we have
\[
b_{\rm ph}(L)\le C_QA_1t_Q^{\theta_L}+\frac{T_QA_1}{L}.
\tag{61}
\]

For clarity, the accepted known-plane comparison is also retained
exactly. The annulus volume is \(28\pi L^3/3\), and direct radial
integration gives
\[
\frac1{|\mathcal A_L|}\int_{\mathcal A_L}e^{2ikd\cdot x}\,dx
       =e^{2ikd\cdot o}J(2kL),\qquad
J(t)=\frac{3[\sin(2t)-2t\cos(2t)-\sin t+t\cos t]}{7t^3}.
\]
Minimizing the identity for \(\sin^2\) over its constant phase
gives \(b_{\rm ph}(L)^2=(1-|J(2kL)|)/2\).
For \(t\ge2\),
\[
|J(t)|\le(6+9t)/(7t^3)\le3/7<1/2.
\]
Hence \(b_{\rm ph}(L)\ge1/2\) for \(L\ge k^{-1}\).

Now fix \(L_*\), then \(\theta_*\), then \(\varepsilon_Q^*\)
exactly as in statement (20). The tail term in (61) is at most
\(1/8\). If \(\varepsilon_Q\le\varepsilon_Q^*\), its first
term is at most \(1/4\). Equation (61) would make a number at
least \(1/2\) no larger than \(3/8\), a contradiction.

## 11. Choose the local deviation only after all physical costs

In the \(P\) branch choose \(\delta_*\le\delta_{\rm loc}\) so that
\(\sqrt{18}A_1\eta_P(\delta_*)\le\varepsilon_P^*\).
In the exceptional axial branch first fix (20), and only then
choose \(\delta_*\) with
\(\sqrt{18}A_1\eta_Q(\delta_*)\le\varepsilon_Q^*\).
Section 6 proves that such positive cutoffs exist, and its
monotonicity covers every smaller deviation. Section 7 supplies
the corresponding absolute observation error. Sections 9 and 10
contradict equal far fields in all incidence/mode cases.

The local normalization in Section 6 was only a proof of a
homogeneous estimate; (46) restores it to the actual coefficient-one
field before any physical comparison. Both full local fields,
both full walls, the exposed overlap, the complete enclosing
material and the original own-fluid corridors have been retained.
Only the first original-unit-plane norm has been consumed. No
general single-body forward bound or general X/CB closure has
been proved. The new result remains AUTHOR_UNVERIFIED pending
the separately authorized whole review.

