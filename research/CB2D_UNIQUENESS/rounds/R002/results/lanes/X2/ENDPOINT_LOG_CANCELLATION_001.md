# Split-source endpoint logarithms: exact cancellation and the smooth remainder

R002 X2 author calculation. RH_MODE=RETHLAS_ONLY. Parent RUN_ID 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. This is a diagnostic of the complete finite switching graph, not an exclusion theorem. Terminal verdict: CHECKPOINT.

## 1. Statement and hypotheses

Retain the exact original fixed k>0 coefficient-one plane wave problem. Assume the R001 nonnested reduction and its finite exposed switching graph. At an exposed switch a, each of the two incident original walls and its actual total field is C-infinity up to a from its own fluid side. The two actual fields have the same full E-side Taylor jet at a; each vanishes on its own full original wall. The envelope source on each exposed arc is its actual material-to-E normal derivative q_*. No hidden-fluid density is replaced by a free function.

Then every finite-order characteristic endpoint logarithmic coefficient of the two exposed single-layer source arcs cancels at a. The cancellation is a consequence of the common Helmholtz jet, zero wall traces, and opposite endpoint orientation signs. It applies to the complex field itself, hence simultaneously to both real phases. It supplies no additional two-phase algebraic condition on that jet.

For analytic arcs and an analytic common Helmholtz germ, the cancellation holds as an equality of convergent holomorphic logarithmic coefficients. For the actual C-infinity hypotheses, only finite-order asymptotic coefficients and formal identities are claimed. No convergence of the common jet or analyticity of a flat remainder is asserted.

## 2. Dependencies and conventions

The local input is R001/results/math/B/BOUNDARY_JET_PROOF_001.md and ROOT_TWO_PHASE_CONTACT_001.md, with ROOT_ERRATA_001.md respected. The complete source and hidden-cell system is the authoritative input together with X1/GLOBAL_SOURCE_DRAFT_002.md and X2/JOINT_CAUCHY_RANGE_001.md.

Use independent characteristic variables z=x_1+i x_2 and w=x_1-i x_2. A source point has coordinates u=y_1+i y_2, v=y_1-i y_2. The operator is 4 partial_z partial_w+k^2. Define
\[
R(z,w;u,v)=\sum_{n=0}^{\infty}
 \frac{(-k^2/4)^n(z-u)^n(w-v)^n}{(n!)^2}
 =J_0(k\sqrt{(z-u)(w-v)}).
\tag{2.1}
\]
The series, rather than a choice of square root, defines the entire function R. It solves the Helmholtz equation in either pair of variables and equals one when u=z or v=w.

With the required Phi=(i/4)H_0^{(1)}, its local complexification is
\[
\Phi(z,w;u,v)
=-\frac{1}{4\pi}R(z,w;u,v)
 [\log(z-u)+\log(w-v)]
 +A_k((z-u)(w-v)),
\tag{2.2}
\]
where A_k is entire. This follows directly from the convergent J_0,Y_0 series; its coefficient is consistent with Phi~-(1/2pi)log|x-y| and L Phi=-delta. Branch changes add holomorphic Helmholtz terms. They do not change the endpoint logarithmic coefficient computed below.

No external theorem is used as a black box in the calculation. The literature audit in section 10 records sources and their scope.

## 3. Analytic arc coefficient by an elementary integral calculation

This section is conditional on analyticity and is not imposed on an actual smooth original wall.

Let gamma be a regular analytic arc starting at (a,b), b=bar a. Its complexification can be parameterized v=T(u), with T(a)=b and nonzero derivative. Write q ds=rho(u) du for the oriented parametrization from a. For a short arc ending at u=c, the z-logarithmic integral in the layer is
\[
I_\gamma(z,w)=\int_a^c
  \rho(u)R(z,w;u,T(u))\log(z-u)\,du.
\tag{3.1}
\]
All quantities other than the logarithm are holomorphic near the relevant endpoint. Put
\[
A(z,w,t)=\int_a^t \rho(u)R(z,w;u,T(u))\,du.
\]
Integration by parts gives
\[
I_\gamma=A(z,w,c)\log(z-c)
 +\int_a^c\frac{A(z,w,u)}{z-u}\,du.
\]
Subtract A(z,w,z) in the last numerator. The difference quotient is holomorphic. Since
\[
\int_a^c\frac{du}{z-u}=\log(z-a)-\log(z-c),
\]
the coefficient of log(z-a) is exactly
\[
C_\gamma(z,w)=\int_a^z
 \rho(u)R(z,w;u,T(u))\,du.
\tag{3.2}
\]
The remaining local function is holomorphic. The remote endpoint terms are holomorphic near z=a. The coefficient for the single layer itself is -C_gamma/(4pi).

The analogous w-logarithmic coefficient is obtained by parameterizing the same arc by v and integrating its same scalar density q ds from b to w. These two coefficients must be retained separately; no physical loop is identified with a characteristic-coordinate deck transformation.

For a smooth arclength arc with u(s)=a+c_0 s+O(s^2), |c_0|=1, and q(s)=q_r s^r+O(s^{r+1}), the first nonzero z-log coefficient is therefore
\[
-\frac{q_r}{4\pi(r+1)c_0^{r+1}}(z-a)^{r+1}\log(z-a).
\tag{3.3}
\]
The w counterpart replaces c_0 by its conjugate. Formula (3.3) follows also by direct integration of s^r log(z-a-c_0s), so it does not require the entire wall to be analytic. Higher terms are justified for actual smooth arcs in section 6.

## 4. The universal coefficient for a zero Helmholtz arc

Continue the conditional analytic setting. Let U be a holomorphic Helmholtz germ with U(a,b)=0 and U(u,T(u))=0. Let the chosen unit normal on the real arc be nu=epsilon J tau, epsilon in {+1,-1}, where tau points away from the endpoint. Then
\[
q\,ds=\epsilon i(U_u\,du-U_v\,dv).
\tag{4.1}
\]
This is the exact complex-coordinate expression for the normal derivative, not an independent load.

For fixed observation coordinates (z,w), introduce the source-variable Green one-form
\[
\omega_U=(R U_u-U R_u)\,du
 -(R U_v-U R_v)\,dv.
\tag{4.2}
\]
A direct differentiation gives
\[
d\omega_U=2(U R_{uv}-R U_{uv})\,du\wedge dv=0.
\tag{4.3}
\]
On the zero arc, q R ds=epsilon i omega_U. Consequently (3.2) is epsilon i times the integral of this closed form from (a,b) to (z,T(z)) along the complexified zero arc.

Deform that path within a small bidisk first horizontally from (a,b) to (z,b), then vertically to (z,T(z)). On the vertical segment u=z, R=1 and R_v=0. Thus its integral is
\[
-\int_b^{T(z)} U_v(z,v)\,dv
=U(z,b)-U(z,T(z))=U(z,b).
\]
It follows that
\[
C_\gamma(z,w)=\epsilon i P_U(z,w),
\tag{4.4}
\]
where
\[
P_U(z,w)=U(z,b)+\int_a^z
 [R(z,w;u,b)U_u(u,b)-U(u,b)R_u(z,w;u,b)]\,du
\]
\[
=2U(z,b)-2\int_a^z U(u,b)R_u(z,w;u,b)\,du.
\tag{4.5}
\]
The final equality uses U(a,b)=0 and R(z,w;z,b)=1.

The right side is independent of the chosen zero arc. It depends only on U, a, b and the orientation epsilon. This independence is the decisive cancellation mechanism.

For the w coefficient, deform the path first vertically from (a,b) to (a,w), then horizontally to (T^{-1}(w),w). The horizontal contribution is -U(a,w). The result is
\[
D_\gamma(z,w)=-\epsilon i Q_U(z,w),
\tag{4.6}
\]
\[
Q_U(z,w)=2U(a,w)-2\int_b^w U(a,v)R_v(z,w;a,v)\,dv.
\tag{4.7}
\]
This proves both coefficient formulas with the same scalar source density and the required normal convention.

As a sign check at k=0, take U=y=(z-w)/(2i), the positive real ray, and upward normal. Then q=1, C=z-a and D=w-b. Formulas (4.4)-(4.7) give exactly these values.

## 5. Cancellation at every actual exposed switch

Choose tangents on the two envelope arcs pointing away from a. The material-to-E normals satisfy nu_1=epsilon_1 J tau_1 and nu_2=epsilon_2 J tau_2 with epsilon_1=-epsilon_2: locally E is the wedge between the two rays. This is an orientation statement, not a restriction on the corner angle.

Let U-hat be the common full Taylor jet of the actual U_1,U_2 at a. It solves the Helmholtz equation formally and vanishes formally on the respective original-wall jets. Equations (4.1)-(4.7) are identities in formal power series as well: closedness is algebraic, formal integration is coefficientwise, and a regular arc has a formal inverse in its u or v coordinate. No Schwarz function or analytic extension of the actual smooth curve is asserted by using this formal inverse.

Therefore the two formal z-log coefficients are
\[
\widehat C_1=\epsilon_1 i P_{\widehat U},
\qquad
\widehat C_2=\epsilon_2 i P_{\widehat U},
\]
and their sum is zero. Similarly their w-log coefficients sum to zero. Each coefficient of a fixed power of z-a in P is a polynomial in w-b and depends on finitely many U-jet coefficients, and conversely for Q. Thus the cancellation is an equality at each finite order, with holomorphic coefficients in the other characteristic variable. It does not assert convergence of the infinite z-series.

For the familiar first nonzero homogeneous term
U=A r^m sin(m theta), with wedge 0<theta<alpha and m alpha=ell pi, the endpoint signs are visible directly:
\[
q_0=A m r^{m-1},\quad
q_\alpha=-A m(-1)^\ell r^{m-1},\quad
c_0^m=1,\quad c_\alpha^m=(-1)^\ell.
\]
Hence q_0/(m c_0^m)+q_alpha/(m c_alpha^m)=0. The closed-form calculation proves every higher coefficient, not merely this rational-angle leading cancellation.

The same argument applies separately at all vertices of the finite graph. There is no leftover finite sum of endpoint logarithmic coefficients to constrain the phases globally. Since (4.4) and (4.6) are complex linear in U, taking real and imaginary parts adds no compatibility beyond the common complex jet.

Artificially splitting one original smooth source curve at such a point gives the same cancellation: the two tangents point in opposite directions, the normal is the same physical normal, and the epsilon signs are opposite. Thus neither exact original source representation acquires a nonzero endpoint defect merely by being cut into arcs.

## 6. Why the formal coefficients are actual finite-order asymptotic coefficients

Here is a direct justification that does not assume a convergent boundary jet. It also states exactly what is not justified.

Consider the z-log part with a smooth regular parametrization u(s),v(s),q(s), 0<=s<=epsilon, and u(0)=a, u'(0)=c_0 nonzero. Work in a closed complex z-sector whose directions from a stay a positive angular distance from the ray c_0[0,infinity). Shrink epsilon so that
\[
|z-u(s)|\ge c(|z-a|+s).
\tag{6.1}
\]
Replace u,v,q by their Taylor polynomials through order L at s=0, using a smooth cutoff to localize near the endpoint. The polynomial u has a locally analytic inverse and yields the analytic model of section 3. Sources away from s=0 contribute holomorphic terms near a.

For each n<=N, differentiating the logarithm n times costs at most a constant times (|z-a|+s)^{-n}, with the usual logarithmic bound at n=0. Replacing u by its Taylor polynomial introduces one further denominator but also a numerator O(s^{L+1}). The resulting bound is
\[
C s^{L+1}(|z-a|+s)^{-n-1}\le C s^{L-n}.
\tag{6.2}
\]
Density and v replacements have at least as much vanishing; derivatives falling on the entire R are bounded on fixed compact sets of w and the local variables. Terms with an undifferentiated logarithm have an integrable logarithmic majorant. Choose L>=N+1. Dominated convergence then gives continuous limits at z=a for all z derivatives up to order N of the difference between the actual and model z-log integrals, uniformly for w in compact sets.

Integrating these derivatives along radial segments within the sector gives an ordinary Taylor polynomial through order N plus o(|z-a|^N). The Taylor coefficients are holomorphic in w by locally uniform domination. Therefore all logarithmic terms of order at most N are exactly the model terms, determined by finite jets. A smooth cutoff changes only the holomorphic remainder because its nonconstant portion is separated from the endpoint.

Since N is arbitrary, the coefficientwise cancellation in section 5 is an actual cancellation of every finite-order endpoint logarithmic asymptotic term in such sectors. The analogous statement holds for w sectors. This proof does NOT give a convergent two-variable germ, a factorial bound, or analytic continuation of the remainder.

## 7. Flat diagnostic: absence of endpoint coefficients does not imply extension

Let f(s)=exp(-1/s^2) for 0<s<=epsilon and f(0)=0. Consider
\[
I(z)=\int_0^\epsilon f(s)\log(z-s)\,ds,
\qquad
I'(z)=\int_0^\epsilon\frac{f(s)}{z-s}\,ds.
\tag{7.1}
\]
The density is C-infinity and flat at the endpoint, so all its endpoint logarithmic asymptotic coefficients vanish.

Nevertheless I' has no holomorphic extension to any disk about zero. To prove this directly, fix x in (0,epsilon). In the integral for I', subtract f(x) near x. The subtracted integrand has matching upper/lower limits, while direct integration of f(x)/(z-s) over a short interval about x gives the nonzero upper-minus-lower jump -2pi i f(x). If an extension to a disk existed, it would agree with I' on both the upper and lower portions of the slit disk by the identity theorem and their connection around the negative real axis. Their limits on each sufficiently small positive x would agree, contradicting the jump.

One can add s^r to f for any finite r without changing this demonstration of the failure of jet determination: the two densities s^r and s^r+f have identical full jets at zero and the same entire list of endpoint logarithmic coefficients, but their potential difference is (7.1), which does not extend holomorphically.

This is a counterexample only to the intermediate analytic inference. It is not an admissible obstacle pair, not an actual q_*, and not a claim that the original full transmission system permits this remainder.

## 8. Exact original sources and what the endpoint calculation retains

For the actual filled envelope source,
\[
S_{\partial\Omega}q_*=p\quad\hbox{inside }\Omega,
\qquad
S_{\partial\Omega}q_*=p-U_*\quad\hbox{in }E.
\tag{8.1}
\]
Thus the physical interior branch equals an entire function. Its continuation does not establish that the physical exterior branch p-U_* agrees with it across an arc. The source jump separates those branches. In particular one cannot use (8.1) to turn the all-order cancellation into an analytic passage theorem for U_* at a switch.

For each original source,
\[
S_{\Gamma_j}q_j=p\quad\hbox{in }D_j,\qquad
S_{\Gamma_j}q_j=p-U_j\quad\hbox{in }G_j.
\tag{8.2}
\]
Subtracting (8.1) from (8.2), with zero extensions where appropriate, recovers the full complete-cell conormal source representation. Its distributional content is precisely the gluing/range condition in JOINT_CAUCHY_RANGE_001.md. On hidden-fluid components the actual U_j and all their cross traces remain present. No cancellation of endpoint coefficients removes those functions or authorizes a different source.

The endpoint computation proves a local necessary identity already entailed by the exact system. It does not show that every hypothetical set of formal jets extends to that system, nor that the global regular parts of all arc integrals are unconstrained. Those global regular parts retain the unpaid simultaneous Cauchy coupling. No additional scalar graph obstruction has emerged from the logarithmic terms.

## 9. First unpaid implication and route disposition

The invalid route would be:
all characteristic endpoint logarithmic coefficients cancel
=> the actual smooth remainder extends holomorphically through every switch
=> a global analytic boundary/source continuation.

The first implication is false for general smooth source arcs, as section 7 proves. Whether the two original obstacle representations together force that extension is a distinct problem; it is not supplied by this endpoint calculation or by the linearized endpoint lemmas.

The exact first open arrow for complete X2 remains:
the actual q_* from the full coefficient-one source cannot lie simultaneously in the two complete-cell conormal trace ranges on complementary envelope arcs.

Disposition: stop the endpoint-log-coefficient exclusion route. It cancels identically at all switches under already available jet matching. Do not relabel that cancellation as exclusion, analytic passage, or a whole proof. Complete X2 coverage remains NOT_COVERED.

## 10. Retrieval and primary-source audit

Native search_arxiv_theorems was called for the endpoint claim; the full actual return is raw/search_005.json. It provided no matching endpoint theorem. Its Plemelj hit is arXiv:1811.00874, Lemma 2.2, but that result is not imported: section 7 includes the elementary jump proof used here.

The web fallback is raw/web_002.json. The relevant primary paper is Tatiana Savina, On non-local reflection for elliptic equations of the second order in R^2 (the Dirichlet condition), arXiv:1009.1262, downloaded as references/Savina_1009.1262.pdf and extracted as the matching .txt. The complete extracted paper, including the full proof in section 4, was read. Its characteristic splitting and closed-form contour method informed the independently checked calculation above. No theorem from it is assumed.

Scope audit: the paper's main-result setup (3.1) uses an algebraic curve, while its local construction uses a regular real-analytic complexifiable curve. The reflected fundamental solution has two generally different logarithmic coefficient functions. The convergence proof invokes analytic curve data and a Volterra construction. None of these assumptions is available at an actual merely smooth original wall. The paper's reflected-source calculation is also not the unreflected source-arc coefficient identity proved here. In particular its reflection conclusions are not silently applied to this problem.

## 11. Reproduction

Read the exact problem and the cited R001 jet statements. Verify the series (2.1) term by term and the normal identity (4.1). Differentiate (4.2) to obtain (4.3), and integrate along the two characteristic segments to obtain (4.4)-(4.7). Apply the opposite endpoint signs at each finite switch. For any prescribed finite order N, take Taylor order L>=N+1 in section 6 and check the dominated derivative estimate (6.2). Finally compute the elementary jump in (7.1). These symbolic proofs require no floating point calculation, numerical fitting, free source, or finite-mode truncation.

No whole-problem verifier was called. The draft is an author derivation awaiting any independently scoped review.

