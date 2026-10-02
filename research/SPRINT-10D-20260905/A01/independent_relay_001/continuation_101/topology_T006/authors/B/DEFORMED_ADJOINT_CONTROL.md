# Test beyond the old chart and the explicit missing deformed adjoint control

This supplement responds to root's scope direction after the first physical calculation. It is not C101 main success. It tests an actual geometry outside the small seed neighborhood, then states precisely why this still gives no usable estimate for an actual positive-t affine return.

## 1. A second actual geometry under the SAME fixed auxiliary source

Retain the original q0, including its original radius a=a1 in its coefficients, u=17/200 and chi=0. For integer n>=1 define
\[
T_n=(-15+\sqrt{160n^2\pi^2-375})/4,\quad
a_n=-n\pi+\sqrt{n^2\pi^2+T_n},\quad b_n=a_n+2n\pi .
\]
For a concrete beyond-neighborhood test choose n=2, not a scanned or optimized parameter. Let \(\phi_l^{(n)}=j_l(r)y_l(a_n)-y_l(r)j_l(a_n)\).
The same exact determinant as in PROOF section 2 gives \(\phi_0^{(n)}(b_n)=\phi_3^{(n)}(b_n)=0\).
All other angular modes are kept; their possible additional resonances are not assumed absent.

Set
\[
C_n=H_0(a_1)/H_0(a_n),\quad
\zeta_n=\zeta\,\frac{H_3(a_1)/H_0(a_1)}{H_3(a_n)/H_0(a_n)}.
\]
The actual inner total field for the ORIGINAL fixed q0 at A_n=B_(a_n) is
\[
U_n=C_n[\phi_0^{(n)}+\zeta_n\phi_3^{(n)}P_3].
\]
Indeed its regular part is exactly \(-iH_0(a_1)j_0-i\zeta H_3(a_1)j_3P_3=q_0\); its remainder is the complete outgoing finite Hankel field with the center inside A_n. It vanishes on both complete walls \(a_n,b_n\). Both materials are actual SC balls with positive gap; n=2 has gap 4pi, well outside a sufficiently small old gap-2pi chart. This is still t=0 and auxiliary. No new source or free complex load has been introduced.

These fields remain NONCONSTANT phase. To prove this exactly, put
\[
R(r)=H_3(r)/H_0(r)=(15/r^3-6/r)+i(1-15/r^2)=A(r)+iB(r).
\]
The seed relation \(2a_n^2b_n^2+15a_nb_n+75=5(b_n-a_n)^2\) gives \(a_n^2<5/2\), hence \(A(a_n)>0,B(a_n)<0\). At a1<5/6, the real and imaginary parts of \(\zeta R(a_1)\) are positive. The only nontrivial inequality is \(vA+uB>0\), which follows from \(u\le9/100,v=1/10,B<0\) and
\[
10r^3[A(r)+(9/10)B(r)]
=150-135r-60r^2+9r^3>0\quad(0<r<5/6).
\]
The cubic is strictly decreasing on that interval and has value 25/24 at 5/6. Dividing this first-quadrant number by \(A(a_n)+iB(a_n)\) makes \(\operatorname{Im}\zeta_n>0\). No small floating phase computation is involved.

Write \(\gamma_n=-a_n^{-2},\alpha_n=-(a_nb_n)^{-1}\), \(\beta_n=-1/(b_n^2E_3^{(n)})>0\). The actual normals are
\[
A_n^{\rm normal}=C_n\gamma_n(1+\zeta_nP_3),\quad
B_n^{\rm normal}=C_n(\alpha_n+\beta_n\zeta_nP_3).
\]
Thus the SAME physical radiating test \(\psi_N=iB_n^{\rm normal}Y_{N0}\) has the full formulas of PROOF sections 3-7 with the factor \(|C_n|^2\) in its geometric defect, and \(\bar C_n\) in its actual source pairing. For N sufficiently large the energy identity excludes any resonance at the degrees used by this density. All z,lambda,Q columns remain finite at this particular fixed-source, z=0 sphere state and are annihilated when N>=8.

For each FIXED n, let \(Q_n=a_n/b_n\), \(T^{(n)}=\sigma+\log(b_n/a_n)\). The exact N+3 coefficient contains
\[
\operatorname{Im}\zeta_n[\beta_n\operatorname{Re}E_{N+3}^{(n)}
-\alpha_n\operatorname{Re}E_N^{(n)}]
-\operatorname{Re}\zeta_n[\beta_n\operatorname{Im}E_{N+3}^{(n)}
+\alpha_n\operatorname{Im}E_N^{(n)}].
\]
The first two terms have the same sign, and the imaginary multipliers are lower order. Consequently the normalized analytic adjoint defect stays bounded away from zero and the TRUE forcing ratio for \(e_n=-M_np\) again tends to zero factorially. The exact numerator is PROOF (19) with \(\bar C_n\), \(\zeta_n\) and the actual new plane mismatch coefficients. Because \(C_n\zeta_n\ne0\), one of the two N parities has a nonzero leading plane numerator. This is a genuine numerator-versus-dual calculation outside the small old geometry chart.

There is NO claim of constants uniform as n tends to infinity, no simultaneous N,n limit, and no extension of the finite-angular rigidity theorem to all low modes of the n=2 shell without checking its extra resonances. Most importantly, this STILL does not bound all duals or yield actual affine positive-t correction.

## 2. Why the second geometry does not furnish a positive-t starter

A direct exact exclusion covers all concentric ball pairs, all finite real source centers, and all the admitted finite control coefficients at any fixed t>0.

For arbitrary radii r<R, the radial energy identity shows that every degree with l(l+1)>R^2 is nonresonant. If a regular entire incident g has an actual outgoing inner response vanishing also on the full sphere R, its regular coefficients must vanish at every such degree, because
\(j_l(R)-[H_l(R)/H_l(r)]j_l(r)=i\phi_l(R)/H_l(r)\ne0\).
Thus g has only finitely many angular degrees about the common center.

On the other hand, each q_z and Q_(j,z) is a Herglotz field with a smooth angular density: translation by z multiplies its finite original density by \(e^{iz(\omega_3-1)}\). For any finite real z,lambda,alpha at a fixed t>0, the task's affine incident has distributional angular density
\[
t\delta_{e_3}+(1-t)a_{\rm smooth}(\omega).
\]
About any other common center the delta coefficient merely acquires a nonzero plane phase. A finite regular harmonic expansion would make all high spherical-harmonic coefficients of this distribution zero, so the distribution would be a finite spherical polynomial, hence smooth. This contradicts its nonzero delta term.

For completeness the coefficient assertion uses only the complete plane expansion:
\[
e^{ir\omega\cdot\theta}=4\pi\sum_{l,m}i^lj_l(r)Y_{lm}(\omega)Y_{lm}(\theta).
\]
Pair first with finite harmonics; the regular radial functions are not identically zero, so equality of entire fields fixes every density coefficient. If all high coefficients vanish, completeness of spherical harmonics for distributions gives the finite polynomial distribution. One can also test smooth functions supported in arbitrarily small caps to see that a nonzero delta cannot equal a smooth function.

Therefore there is NO exact positive-t affine concentric-ball state of this specified source family, with or without the admitted finite controls. This is not an exclusion for deformed or nonnested SC materials and is not counted as a new main result. It explains exactly why applying the t=0 spherical calculation at a presumed positive-t sphere would be invalid.

## 3. The actual nonspherical pullback, without inventing a state

Take a genuinely GIVEN exact centered state \(\Phi=(A,B),g\) from the lead's actual state domain, if available. No beyond-chart state is constructed by this paragraph. Write actual analytic embeddings \(X_A,X_B:S^2\to\partial A,\partial B\), positive surface Jacobians \(J_A,J_B\), and pull back the actual normal traces as \(\tilde a,\tilde b\). Let \(\widetilde E\) be the FULL pulled-back outgoing transfer, and \(\widetilde E^\dagger\) its adjoint with respect to unit dω on both copies of S2. All physical Jacobian factors of the forward integral kernel belong to this operator.

For any real angular test V the true density and incoming field are
\[
\psi(X_B(\omega))=i\tilde b(\omega)V(\omega),\quad
Z(y)=\int_{S^2}G_A^-(y,X_B(\omega))i\tilde b(\omega)V(\omega)J_B(\omega)\,d\omega .
\]
The outer real constraint is zero pointwise, and the incoming Green state has the same signed physical jump as before. This is a restricted candidate family if b has zeros; it does not parametrize all possible adjoints there. Nothing is divided by a or b, and all smooth/analytic divisibility requirements of a primal real-wall solve remain in force.

The exact remaining inner coefficient and true source numerator are
\[
K_\Phi V=-\operatorname{Re}\left[
\overline{\tilde a}\,\widetilde E^\dagger(J_Bi\tilde b V)\right], \tag{D1}
\]
\[
\eta_\Phi(V)=\int_{S^2}V\,J_B\operatorname{Im}
(\overline{\tilde b}\,\widetilde e)\,d\omega. \tag{D2}
\]
The dual norm of the output functional is
\(\|W_{\rho_B}^{-1}(J_Bi\tilde b V)\|_2\), not its raw surface L2 norm.

The actual centering functional has density
\[
m_\Phi(\omega)=J_A(\omega)(X_{A,3}(\omega)-z(A))/|A|.
\]
Therefore the centered inner dual norm is EXACTLY
\[
\inf_{\rho\in\mathbb R}\|W_{\rho_A}^{-1}(K_\Phi V-\rho m_\Phi)\|_2. \tag{D3}
\]
Deleting only the spherical Y10 coefficient off the sphere would be wrong.

For the full allowed augmented source write
\(\bar q=q_z+\sum_j\alpha_jQ_{j,z}\), \(g=\epsilon\bar q+tp\).
Its exact geometry forcing is \(e=M_\Phi(\bar q-p)\). The actual columns are
\[
M_\Phi\partial_z\bar q,\quad
\epsilon M_\Phi\partial_{\lambda_i}\bar q,\quad
\epsilon M_\Phi Q_{j,z}.
\]
Thus derivatives of every Q with respect to lambda and z are retained when its coefficient is nonzero. The rescaled center variable still requires \(\dot z=s/\epsilon\).
For any one of these exact incident derivatives \(f_j\), the functional's column component is
\[
c_{j,\Phi}(V)=\int_{S^2}V\,J_B\operatorname{Im}
(\overline{\tilde b}\,\widetilde{M_\Phi f_j})\,d\omega. \tag{D4}
\]
On a nonspherical actual state these generally have infinitely many angular coefficients, even when the incident itself is finite mode. The seed's N>=8 cancellations do not survive automatically.

## 4. Explicit missing estimate, not a renamed abstract criterion

Fix one reference sphere state *, with constants and reference full operator already defined. For a state which actually admits comparison in a common positive-width atlas, the complete defect difference is the following exact three-term expression:
\[
\begin{split}
(K_\Phi-K_*)V=-\operatorname{Re}\{&
(\bar{\tilde a}-\bar a_*)\widetilde E_\Phi^\dagger(J_Bi\tilde bV)\\
&+\bar a_*(\widetilde E_\Phi^\dagger-E_*^\dagger)(J_Bi\tilde bV)\\
&+\bar a_*E_*^\dagger[i(J_B\tilde b-b_*^2 b_*^{\rm normal})V]\}.
\end{split} \tag{D5}
\]
In the last line b_* is the reference outer radius and \(b_*^{\rm normal}\) its normal trace; they are different objects. This expression includes actual geometry, field, Jacobian and ALL transfer modes.

To carry the lower-defect test uniformly along a new state family, one would at minimum need a proved estimate for (D5) on normalized V=Y_N, at the SAME actual analytic widths, small relative to \(e^{-T_*N}N^{-1/4}\), together with control of the changed centering density in (D3). No such off-chart estimate has been derived. An unweighted Ck perturbation estimate is not this bound.

To use the tests as a GEOMETRY-only cost lower bound, one must also enforce ALL (D4)=0. Adding real correction functions to V preserves the outer real constraint, but solving the resulting finite real system is legitimate only with its actual rank and inverse bound. At the seed the lambda columns vanish; at positive t they need not. No fixed-rank extrapolation or reset inverse is available. Their new tails and possible rank change are specific missing quantities, not nuisance terms to discard.

Finally (D2) loses its proved factorial estimate: analytic composition with nonspherical embeddings and the actual scattered response can produce full exponential angular tails. Bounded entire incident source norm alone does not control these coefficients relative to the adjoint defect. The required estimate is for the paired physical product \(J_B\operatorname{Im}(\bar{\tilde b}\widetilde e)\), with the SAME deformed dual and parameter corrections, rather than for q_z in source coordinates.

The exact centered translation identity can relate the possible mPhi component to the source-center column when those quantities are known. It does not estimate any of the three terms in (D5), the column tails in (D4), or the true numerator (D2). No generic range theorem is offered in place of those computations.

## 5. Answer to root's substantive gate

The explicit physical calculation survives on a second exact t=0 geometry beyond the old local chart, and it again rejects the chosen radiating tests as a cost obstruction. It does NOT supply any usable range or upper-cost estimate for the actual positive-t affine forcing. Concentric positive-t states are excluded for this incident family, so a successful return must use truly deformed walls.

The missing deformed adjoint control is now explicit: the same-width, all-mode operator/normal/Jacobian terms (D5), the actual changing centering density (D3), the finite-column leakage/rank and correction cost (D4), and their comparison with the real physical numerator (D2). No claim that these bounds hold or fail has been made. This is the finite honest boundary requested, not main-stage success or a replacement theorem.

