# D2 continuation01 — a weighted third-order outgoing derivative

AUTHOR CANDIDATE ONLY. No fact submission or native acceptance. The previous D2 body is preserved. This continuation was authorized directly in the current conversation after the original deadline was cancelled.

## Early concrete formula

Fix the original k>0, d in S² and p=exp(ik d·x). Let a be a unit real vector perpendicular to d, set X(x)=a×x, K=X·∇, T=d·∇−ik, and choose

\[
 v=TU=Ts,\qquad z=K^2TU=K^2Ts.
\tag{C1.1}
\]

Both are source-matched outgoing Helmholtz fields on each COMPLETE original own exterior: Tp=0 and each of K,T commutes with L=Δ+k². This is a mathematical derivative of the given field, not a new incident column. The nonaxial choice is deliberate: it retains a nonzero original-plane cross term after two rotations.

Writing t=d·ω, w=1−t, c=k/(16π²), and 𝒦=(a×ω)·∇S², their full FF4 far fields are

\[
 A=-ik wF,\qquad Z=\mathcal K^2 A,
 \qquad Z(d)=-ikF(d).
\tag{C1.2}
\]

For every enclosing sphere, with full outgoing DtN T_R and affine unit-plane load b_R=∂rp−T_Rp,

\[
 \int_\Gamma q\,\overline{z|_\Gamma}
 =2ic\int_{S^2}F\bar Z+\overline{Z(d)}
 =2ic\int F\bar Z+ik\overline{F(d)}.
\tag{C1.3}
\]

The last term is compulsory even though the original differential test annihilates p. Complete original-wall jets, the full spherical b_R contribution, and the two-wall comparison are developed below. No j_l channel, shell resonance, wall zero, or hidden-fluid component is removed.

Current first unpaid arrow: whether the complete weighted wall load in C1.3 has an original-pair sign beyond the conserved mixed flux. Mere positivity of a common radiation matrix will not be counted as separation.

## 1. Precise candidate statement and geometry

For a single original obstacle D, let Γ be its entire smooth one-sided embedded boundary, G its connected own exterior, ν the material-outward normal, U=p+s its actual sound-soft solution, and q=∂νU. The formulas below require no connectedness of D or Γ beyond these stated one-obstacle assumptions. When a same-data CB pair is discussed, these formulas are applied separately on the two COMPLETE original own exteriors. No values of U₁,U₂ in hidden common fluid are identified.

Choose a fixed unit a⊥d and the rotation field X(x)=a×x about the given origin. Put

\[
 t=d\cdot\omega,\quad w=1-t,\quad
 \eta=d\cdot(a\times\omega),\quad
 \mathcal K=(a\times\omega)\cdot\nabla_{S^2}.
\tag{C1.4}
\]

Then 𝒦t=η, 𝒦η=−t, 𝒦w=−η, and 𝒦²w=t. The rotation generator has zero surface divergence and is skew-adjoint on L²(S²).

The actual result established by the derivation below is a finite third-order mixed identity with a strictly positive real part on each complete original wall, together with an exact obstruction to using this identity for wall separation by scalar localization and zero-inner-trace outgoing source correction. This is a candidate implementation obstruction, not a general uniqueness theorem or a no-go theorem for other tests.

Define the explicit measured quantities

\[
 \begin{split}
 N&=\int_{S^2}|F|^2,\quad W=\int_{S^2}w|F|^2,\quad
 M=\int_{S^2}w|\mathcal KF|^2,\\
 P&=\int_{S^2}\eta\,\Im(\bar F\mathcal KF),\\
 \mathcal R_F&=2ckM+ckW,\qquad
 \mathcal I_F=k\Re F(d)-2ckP,\qquad c=\frac{k}{16\pi^2}.
 \end{split}
\tag{C1.5}
\]

No incident-direction derivatives occur: 𝒦 differentiates the given full observation-angle far field. The complete original-wall scalar below satisfies

\[
 \boxed{\mathcal L_\Gamma:=\int_\Gamma q\bar f_2
       =\mathcal R_F+i\mathcal I_F,\qquad
       \mathcal R_F>0.}
\tag{C1.6}
\]

Here f₂=z|Γ is explicitly calculated in §3, including every curvature and tangential derivative term. The strict part ckW=Fwd/2 already follows from the nonzero physical far field; positivity is not a two-wall ordering.

## 2. Full sphere DtN and the original b_p cross term

Fix any enclosing sphere S_R, write h_l=h_l^(1)(kR), and take complex spherical harmonics Y_lm orthonormal on the unit sphere. Sphere brackets are [f,g]_R=∫S_R f bar(g), linear in the first argument. The exact outgoing DtN eigenvalues and its imaginary part are

\[
 T_RY_{lm}=\lambda_lY_{lm},\quad
 \lambda_l=k\frac{(h_l^{(1)})'(kR)}{h_l^{(1)}(kR)},\quad
 B_R=\frac{T_R-T_R^*}{2i},\quad
 (B_R)_{lm}=\frac{1}{kR^2|h_l|^2}.
\tag{C1.7}
\]

The spherical Wronskian j_l h_l'−j_l' h_l=i/(kR)² proves this. For real kR>0, h_l≠0 since j_l,y_l cannot vanish simultaneously. For the exact coefficient-one plane,

\[
 p_{lm}(R)=4\pi i^l j_l(kR)\overline{Y_{lm}(d)},\qquad
 (b_p)_{lm}=(\partial_rp-T_Rp)_{lm}
 =-\frac{4\pi i^{l+1}\overline{Y_{lm}(d)}}{kR^2h_l}.
\tag{C1.8}
\]

If z is any smooth outgoing field with FF4 far field Z and sphere trace g, then

\[
 g_{lm}(R)=\frac{k i^{l+1}}{4\pi}h_l Z_{lm},\quad
 [B_Rs,g]_R=c\int_{S^2}F\bar Z.
\tag{C1.9}
\]

The complete original b_p term, before combining it with the plane part of B_R, is

\[
 \begin{split}
 [b_p,g]_R
 &=-\sum_{l,m}\frac{\bar h_l}{h_l}
          \overline{Y_{lm}(d)Z_{lm}},\\
 2i[B_Rp,g]_R
 &=\sum_{l,m}\frac{2j_l(kR)}{h_l}
          \overline{Y_{lm}(d)Z_{lm}}.
 \end{split}
\tag{C1.10}
\]

Since 2j_l=h_l+bar(h_l), these sum exactly to bar(Z(d)). In particular at a zero j_l(kR)=0 the second line is zero, bar(h_l)/h_l=−1, and the first line retains the WHOLE source evaluation in that channel. There is no missing zero channel, deleted real resonance, or division by j_l.

Consequently the finite-sphere mixed flux is exactly

\[
 \begin{split}
 \mathcal B_R(U,z)
 &=[T_R(U|_{S_R})+b_p,g]_R-[U|_{S_R},T_Rg]_R\\
 &=2i[B_Rs,g]_R+2i[B_Rp,g]_R+[b_p,g]_R\\
 &=2ic\int F\bar Z+\overline{Z(d)}.
 \end{split}
\tag{C1.11}
\]

This calculation retains the full real and imaginary DtN channels before their exact skew cancellation. All expansions concern smooth actual sphere traces and fixed-order derivatives, so the sums converge in their usual Sobolev pairings. No radiation-norm boundedness of point evaluation is assumed. Whole-own-exterior Green, with the fluid inner normal −ν, gives B_R(U,z)=∫Γq bar(z). This establishes C1.3 at every enclosing R, not merely as a leading radiation approximation.

For the chosen test, [L,K]=[L,T]=0 and Tp=0. Rotation about the sphere center differentiates only its angular variable, so

\[
 \begin{split}
 A&=-ikwF,\\
 Z&=-ik\{w\mathcal K^2F-2\eta\mathcal KF+tF\},\qquad Z(d)=-ikF(d).
 \end{split}
\tag{C1.12}
\]

This is why retaining the original-plane source remains necessary after applying a plane-annihilating differential operator. The test itself is outgoing; its second rotational derivative need not have zero forward amplitude.

All angular modes of F remain in these formulas. If harmonics are chosen about a, 𝒦 acts by im and its square by −m²; its genuine m=0 nullspace is retained rather than inverted. No conclusion about F is inferred by dividing by m, w, q, j_l, or an eigenvalue of a shell operator.

## 3. Every original-wall Cauchy load

This section calculates the entire trace and conormal of v, Kv and K²v on an arbitrary original wall. It uses no quotient by q and therefore includes all its zeros.

Let S=∇Γν be the shape operator, H=divΓν its trace, δ=d·ν, κ=X·ν, and X_T=X−κν. Define the following concrete scalar surface differential operators:

\[
 \mathsf A=X_T\cdot\nabla_\Gamma,\quad
 \mathsf C=\mathsf A-H\kappa,\quad
 \mathsf B=-\operatorname{div}_\Gamma(\kappa\nabla_\Gamma)-k^2\kappa.
\tag{C1.13}
\]

All products and compositions act on what follows them, including variable coefficients. For ANY smooth homogeneous Helmholtz field h in a one-sided neighborhood of Γ, with Cauchy data (f,g), the Cauchy data of Kh are

\[
 \binom{(Kh)|_\Gamma}{\partial_\nu(Kh)}
 =\begin{pmatrix}\mathsf A&\kappa\\\mathsf B&\mathsf C\end{pmatrix}
       \binom f g.
\tag{C1.14}
\]

Proof of the conormal row: the Helmholtz equation gives ∂ν²h=−Hg−ΔΓf−k²f. Its mixed Hessian is (Hess h)(ν,·)_T=∇Γg−S∇Γf. For the skew matrix B_a x=a×x, differentiation of X yields ∂νX=B_aν and

\[
 \nabla_\Gamma\kappa=S X_T-B_a\nu.
\]

Thus ∂ν(Kh)=A g−Hκg−κ(ΔΓ+k²)f−∇Γκ·∇Γf, exactly the second row. This derivation includes the differentiation of the rotation coefficients and the normal; neither is frozen.

Set d_T=d−δν. Starting with the original zero Dirichlet trace and full q,

\[
 f_0=\delta q,\qquad
 g_0=d_T\cdot\nabla_\Gamma q-H\delta q-ikq.
\tag{C1.15}
\]

These are the traces of v=TU. The complete next two pairs are

\[
 \begin{array}{ll}
 f_1=\mathsf A f_0+\kappa g_0,&
 g_1=\mathsf B f_0+\mathsf Cg_0,\\[2mm]
 f_2=\mathsf A f_1+\kappa g_1,&
 g_2=\mathsf B f_1+\mathsf Cg_1.
 \end{array}
\tag{C1.16}
\]

These finite surface differential expressions, all in the ACTUAL q, contain every wall load needed for U,z or v,z. In expanded composition form,

\[
 \boxed{
 \begin{split}
 f_2={}&\mathsf A^2(\delta q)
   -\kappa\operatorname{div}_\Gamma\!\left(\kappa\nabla_\Gamma(\delta q)\right)
   -k^2\kappa^2\delta q\\
 &+2\kappa\mathsf A g_0+(\mathsf A\kappa-H\kappa^2)g_0,\\
 g_2={}&\mathsf B\mathsf A(\delta q)+\mathsf B(\kappa g_0)
              +\mathsf C\mathsf B(\delta q)+\mathsf C^2g_0.
 \end{split}}
\tag{C1.17}
\]

No unevaluated normal jet occurs. In the original-total-field pairing U|Γ=0 exactly kills the U bar(g₂) term; it does not discard a nonzero load. The surviving whole-wall load is q bar(f₂). The companion outgoing–outgoing pairing has both terms and gives the exact check

\[
 \int_\Gamma(\bar f_0g_2-f_2\bar g_0)
 =2ic\int Z\bar A
 =-2ic\|\mathcal KA\|_{L^2(S^2)}^2.
\tag{C1.18}
\]

The final equality uses skew-adjointness of 𝒦 twice. It illustrates why a favorable sign in another derivative row does not produce a difference between original walls: both entries are conserved homogeneous Helmholtz fluxes.

## 4. The complete radiation/source calculation and its sign

Integrating 𝒦² by parts on the whole sphere gives

\[
 \begin{split}
 \int F\bar Z
 &=ik\int w\bar F\mathcal K^2F\\
 &=ik\left[-M+\int\eta\bar F\mathcal KF\right]\\
 &=-kP+ik\left[-M+\frac12\int t|F|^2\right].
 \end{split}
\tag{C1.19}
\]

Indeed Re∫η bar(F)𝒦F=(1/2)∫η𝒦|F|²=−(1/2)∫(𝒦η)|F|²=(1/2)∫t|F|². Substituting C1.19 and bar(Z(d))=ik bar(F(d)) into C1.11 yields

\[
 \begin{split}
 \Re\mathcal L_\Gamma
 &=2ckM-ck\int t|F|^2+k\Im F(d),\\
 \Im\mathcal L_\Gamma
 &=k\Re F(d)-2ckP.
 \end{split}
\tag{C1.20}
\]

The unit-plane optical theorem in this FF4 normalization is Im F(d)=cN. It follows here directly by taking z=s in C1.11: s|Γ=−p and the original source formula gives −∫Γq bar(p)=F(d), so F(d)=2icN+bar(F(d)). Thus C1.20 is exactly C1.6.

For a nonempty sound-soft obstacle, F cannot vanish identically: exterior Rellich uniqueness would force s=0, contrary to the nowhere-zero p having zero trace on Γ. Since F is continuous and nonzero on an open angular patch, W=∫(1−d·ω)|F|²>0. This proves the strict positivity without deleting the forward point or any spherical channel.

The full forward source k Im F(d)=ckN is essential. If one falsely removed b_p and its plane B_R companion, the remaining real radiation part would be 2ckM−ck∫t|F|², which is not the displayed positive scalar. The phase-sensitive term k Re F(d)−2ckP is retained as well; it has no sign claimed here.

## 5. Exact original-pair comparison, including hidden common fluid

Suppose two original obstacles have the same complete complex far field F. They share the same differential operators K,T. Define on each own exterior

\[
 v_j=TU_j,\quad z_j=K^2TU_j,\quad
 J_j=\bar z_j\nabla U_j-U_j\nabla\bar z_j.
\tag{C1.21}
\]

The divergence of J_j is zero. Its entire original-wall normal trace is J_j·ν_j=q_j bar(f₂,j), with f₂,j given by C1.15–C1.17 using that wall's actual geometry and actual q_j. Therefore

\[
 \mathcal L_{\Gamma_1}=\mathcal L_{\Gamma_2}
 =\mathcal R_F+i\mathcal I_F,\qquad \mathcal R_F>0.
\tag{C1.22}
\]

This equality is proved by the two independent own-exterior calculations. It makes NO continuation claim through material or hidden fluid.

For completeness the general spatially weighted comparison has the exact retained hidden-fluid term. Let E be unbounded common fluid, H all bounded common-fluid components, V₁=G₁∩D₂ and V₂=G₂∩D₁, disregarding boundaries of volume zero. On E, the two actual fields and their derivatives coincide. The compactly supported relative current is

\[
 J_{\rm rel}=\mathbf1_{G_1}J_1-\mathbf1_{G_2}J_2,
 \quad
 \operatorname{div}J_{\rm rel}
 =q_1\bar f_{2,1}\delta_{\Gamma_1}
       -q_2\bar f_{2,2}\delta_{\Gamma_2}.
\tag{C1.23}
\]

The distributional formula follows from whole-own-exterior integration by parts, so shared wall patches retain their respective signed densities; no edge term is invented or discarded. For every real smooth compactly supported χ,

\[
 \begin{split}
 &\int_{\Gamma_1}\chi q_1\bar f_{2,1}
       -\int_{\Gamma_2}\chi q_2\bar f_{2,2}\\
 &\quad=-\int_{V_1}\nabla\chi\cdot J_1
           +\int_{V_2}\nabla\chi\cdot J_2
           -\int_H\nabla\chi\cdot(J_1-J_2).
 \end{split}
\tag{C1.24}
\]

This is the COMPLETE weighted relation. Hidden fields are separate, and its right-hand side is not positive. The unweighted equality C1.22 follows by a cutoff identically one on the compact relative support. Boundary connectedness supplies no additional sign in this calculation.

## 6. A rigorous localization/correction obstruction for this implementation

Only this section assumes an original strictly nested same-data pair, closure(D_−) compactly contained in D_+. Let Ω=D_+ minus closure(D_−), u=U_−|Ω. The entire original field vanishes on both original walls. The same z=K²TU_− is homogeneous throughout Ω. With ν_± still MATERIAL-outward,

\[
 \int_{\Gamma_+}r\bar f_{2,+}
       -\int_{\Gamma_-}q\bar f_{2,-}=0.
\tag{C1.25}
\]

The minus sign at Γ_− is the actual outward-shell normal. Both material-normal loads, rather than one load and its negative, equal the same positive-real scalar C1.6. This is an exact reason the strict one-wall sign does not exclude the pair.

One might instead localize the test to Γ_+ to make the inner load zero. Choose ANY real smooth χ on G_− that equals zero in a full collar of Γ_− and equals one in a full neighborhood of closure(G_+). Such χ exist because the original walls are smoothly separated. Put

\[
 z_\chi=\chi z,\qquad
 C_\chi=Lz_\chi=[L,\chi]z
       =2\nabla\chi\cdot\nabla z+(\Delta\chi)z.
\tag{C1.26}
\]

The forcing is compactly supported in the actual shell, zχ has zero inner trace, and its full sphere radiation remains Z. Green on the COMPLETE shell gives the exact source cost

\[
 \boxed{
 \int_\Omega u\,\overline{C_\chi}
       =-\mathcal L_{\Gamma_+}
       =-\mathcal R_F-i\mathcal I_F,\qquad
 \Re\int_\Omega u\,\overline{C_\chi}=-\mathcal R_F<0.}
\tag{C1.27}
\]

Proof: integrate bar(zχ)Lu−uLbar(zχ)=−u bar(Cχ). Since u=0 at both walls and χ has the specified constant collars, the outer wall gives LΓ+ and the inner wall gives zero. Equivalently LΓ+=∫Ω∇χ·(bar(z)∇u−u∇bar(z)). This also checks C1.24's sign in nested geometry.

The ENTIRE complex work in C1.27 is independent of the interpolation χ. Thus no choice of this scalar transition can make its real source work zero or arbitrarily small: it equals precisely the strict positive flux the localization was intended to isolate, with opposite sign. This is an equality for the ACTUAL shell source, not an arbitrary-density estimate.

There is a second exact obstruction to correcting away this cost. Suppose h is outgoing in G_−, has zero trace on the complete inner wall, and solves

\[
 Lh=-C_\chi.
\tag{C1.28}
\]

Then

\[
 \boxed{h=-\chi z,\qquad z_\chi+h=0.}
\tag{C1.29}
\]

Indeed −χz itself satisfies all of C1.28; their difference is a homogeneous outgoing field with zero complete Dirichlet trace, hence zero by ordinary full-exterior uniqueness. Existence is explicit; no inverse on a resonant shell has been used. The corrected test loses its WHOLE far field and its WHOLE original b_p cross term. Allowing a nonzero correction trace at Γ_− would instead reintroduce an original-wall load, outside this proposed localization/correction implementation.

C1.27–C1.29 are the requested rigorous obstruction for the particular chosen higher/weighted derivative implementation. They do not rule out a different nonconserved test with independently controlled complete volume and wall work.

## 7. Exact status and first unpaid arrow

The higher test gives a finite explicit new mixed row, a compulsory nonzero original-plane cross term, all six Cauchy loads f₀,g₀,f₁,g₁,f₂,g₂ on each original wall, and a strict common real flux. The full source calculation shows why neither its common sign nor a scalar localization followed by zero-inner-trace outgoing correction separates the two original walls.

The first unpaid mathematical arrow for another implementation is a source-specific restriction on the complete weighted wall/current or on an independently nonconserved test's remaining volume work that is not the Green-transferred value already fixed by C1.27. For a general nonnested pair it must also control the exact hidden-fluid term in C1.24. No such restriction is proved here.

All j_l zeros, all real-frequency shell eigenspaces and all wall-density zeros remain. No shell inverse, nonresonance assumption, extra physical incidence, physical counterpair/root/donor search, or mathematical computation was used. N, X, CB and SC remain OPEN. Every continuation result is AUTHOR CANDIDATE until accepted through the existing native process.

Novelty is deliberately limited: full Green conservation and compensation under a cutoff are established mechanisms, not claimed new principles. The continuation's concrete output is the explicitly calculated K²T row C1.12–C1.20, its nonzero full b_p cross term, the complete wall operator C1.14–C1.17, and the exact resulting obstruction C1.27–C1.29 for this chosen implementation. It is neither the earlier two-translation positive matrix nor a list of higher positive moments.
