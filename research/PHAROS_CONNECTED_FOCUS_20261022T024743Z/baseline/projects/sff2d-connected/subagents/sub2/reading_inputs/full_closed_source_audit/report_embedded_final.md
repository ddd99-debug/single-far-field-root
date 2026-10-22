# Finite-coordinate collision, all actual sheets, and complete-wall cancellation

Author research, max2, 2026-10-22. **Unverified whole candidate and substantive
failure manuscript.** No new fact is asserted. The current TASK requests one
bounded probe and leaves any native gate to main. All deductions below are
internal to this single argument; none is adopted as a separate predecessor.

The outcome is an all-integer, distance-uniform matched expansion of the actual
two source rows and their Jacobian, followed by a concrete failure of its
absolute-envelope rank consumer. The obstruction is stronger than an unknown
sign: an exact differential transfer around the complete smooth source wall
makes each full source transform smaller than its absolute kernel envelope by
every fixed power of the escaping coordinate. The leading rank coefficient
at that envelope scale is therefore inside the error budget. This does not
refute a cancellation-resolved rank theorem, the original half moment, or the
original uniqueness claim.

## 1. Fixed actual objects and precise domain

Use the complete actual source, component, normalization, canonical logarithm,
based disk and original endpoint probability of **fact_id 62d3bf00a06845a8**:
\(D,\Gamma,G,q,a_0,\rho,S,R,\pi:\Delta\to S,\mu\).
The physical source \(q=\partial_\nu U\) is fixed by the original coefficient-one
plane wave. The second source is exactly \(\bar q\). The wall \(\Gamma\) is the
complete smooth embedded Jordan curve, with positive arclength \(ds\).
No nesting, convexity, global analyticity, or source replacement is made.

Put
\[
 \lambda={ik\over2}e^{-i\alpha},\qquad
 \eta={ik\over2}e^{i\alpha},\qquad p=e^{\lambda z+\eta w}.
\]
Take a finite cover of an exterior tubular collar of \(\Gamma\) by coordinate
charts on which \(\log(z-a_0)\) has bounded imaginary part, and a finite sector
cover for large \(w\) with bounded branches of \(\log(w-\bar a_0)\). In each
chart use
\[
 L_{\rm ref}=\log(z-a_0)+\log(w-\bar a_0),\qquad
 R=L_{\rm ref}+2\pi i n.                                      \tag{1}
\]
The integer \(n\) is the actual locally constant integer on the arriving lift.
It is never reset at an endpoint. All estimates below hold for every
\(n\in\mathbb Z\); finite changes of reference chart only change fixed constants.

Orient \(\Gamma\) counterclockwise and write its periodic unit-speed parameter
as \(a=\gamma(s)\), with \(\tau=\gamma'\) and exterior normal \(\nu=-i\tau\).
Choose a fixed sufficiently small tubular radius \(\delta_0>0\). Every point
under consideration has a unique nearest point \(b\in\Gamma\) and the form
\[
 z=b+\delta\nu_b,\quad 0<\delta\le\delta_0,\qquad
 W_b=w-\bar b,\quad T=|W_b|\longrightarrow\infty.                \tag{2}
\]
Thus \(T\asymp |w|\), uniformly in \(b\). The formulas also have the exterior
one-sided limit \(\delta=0\). They hold for every large-\(w\) direction,
in particular throughout \(|\Re(\eta w)|\le C\sqrt T\).
The reflected transition is obtained by exchanging the two coordinates and
conjugating the entire original system, as in native62.

For completeness, the entire functions used here are
\[
 J(t)=\sum_{j\ge0}{(-k^2t/4)^j\over(j!)^2},\quad
 E(t)=\left[{i\over4}-{\log(k/2)+\gamma_E\over2\pi}\right]J(t)
 -{1\over2\pi}\sum_{j\ge1}{(-1)^{j+1}h_j(k^2t/4)^j\over(j!)^2},
 \quad E^c=E-iJ/2,
\]
where \(h_j=\sum_{r=1}^j r^{-1}\) and \(\gamma_E\) is Euler's constant.
Set \(E_+=E,E_-=E^c\),
\[
 t_a=(z-a)(w-\bar a),\quad
 \Lambda_a=L_{\rm ref}+l_a(z)+l_a^*(w),\quad e^{\Lambda_a}=t_a,
\]
where \(l_a(z)\) is the holomorphic logarithm of
\((z-a)/(z-a_0)\) on \(G\) tending to zero at infinity, and
\(l_a^*(w)=\overline{l_a(\bar w)}\), precisely as in native62. Define
\[
 K_n^\sigma(t,L)=E_\sigma(t)-{J(t)\over4\pi}(L+2\pi i n),
 \qquad
 B_n^\sigma(t,L)=tE_\sigma'(t)
 -{tJ'(t)(L+2\pi i n)+J(t)\over4\pi}.                         \tag{3}
\]
Here \(\sigma\in\{+,-\}\). For a smooth density \(f\) on this same wall put
\[
 S_n^\sigma[f]=\int_\Gamma K_n^\sigma(t_a,\Lambda_a)f(a)\,ds_a.
\]
The two original equations, without division by any source amplitude, are
\[
 P_n:=S_n^+[q]=p,\qquad M_n:=S_n^-[\bar q]=p^{-1}.             \tag{4}
\]
This convention agrees with **f783607d295976c1(3)**: the integer correction
in each kernel is \(-inJ/2\). We use its kernel convention, not its
joint-infinity asymptotic outside the stated domain.

## 2. Remove the apparent collision pole before expanding

For \(z\in G,w\in G^*\), the kernel as a function of the real source parameter
is smooth and periodic. Its logarithm is periodic because both coordinate
points lie outside their complete Jordan walls. Direct differentiation gives
\[
 (K_n^\sigma)_w={B_n^\sigma(t_a,\Lambda_a)\over w-\bar a},
 \qquad
 \partial_sK_n^\sigma=-\tau(K_n^\sigma)_z-\bar\tau(K_n^\sigma)_w.
                                                                    \tag{5}
\]
The identity \(d\Lambda_a=dz/(z-a)+dw/(w-\bar a)\) uses the whole reference
logarithm. The integer in (1) is held fixed when taking these partials.
Integrating the second equation around the complete wall yields the exact formula
\[
 \boxed{\quad
 \partial_z S_n^\sigma[f]
   =S_n^\sigma[g_f]-\partial_wS_n^\sigma[h_f],\qquad
 g_f=(f/\tau)',\quad h_f=(\bar\tau/\tau)f.\quad}                \tag{6}
\]
The prime in (6) means real arclength differentiation. This operation does not
continue the source parameter into the complex plane.

At collision, \(K_n^\sigma\) has an integrable logarithm. In contrast,
\(B_n^\sigma(t,L)\to-1/(4\pi)\) as \(t\to0\) on a fixed lifted logarithm,
because \(t\log t\to0\). After division by the sheet normalization below,
the corresponding bounds are uniform in \(n\). Formula (6), rather than a
pointwise estimate of \(1/(z-a)\), gives continuous one-sided traces for the
full \(z\)-derivative. No factor \(\delta^{-1}\) or \(|\log\delta|\) is required
in the integrated estimates.

Let
\[
 N_n=\sqrt{1+n^2},\qquad a_n=N_n^{-1},\qquad b_n=nN_n^{-1}.
                                                                    \tag{7}
\]
The pair \((a_n,b_n)\) lies on the unit semicircle, including its two limit
points as \(n\to\pm\infty\). This is a normalization of the exact equations,
not a new incident coefficient or a new sheet. Both right sides in (4) become
\(p/N_n,p^{-1}/N_n\), with their original phases and moduli retained.

## 3. A matched collision/complement formula

Fix \(c_k=4(k+1)\), and, for sufficiently large \(T\), set
\[
 M=M(T)=\left({\log T\over8c_k}\right)^2.                       \tag{8}
\]
Increase the threshold so that \(M\ge1\) and \(M/T\) is inside every fixed
arclength chart used below. Other choices with \(M\to\infty\) and sufficiently
slow growth also work; (8) makes every error explicit.

If \(0\le\delta\le M/T\), take the real arclength coordinate centered at
\(b\), so that \(\gamma(0)=b\), and split the complete source at
\[
 \Gamma_{\rm in}=\{\gamma(s):|s|\le M/T\},\qquad
 \Gamma_{\rm out}=\Gamma\setminus\Gamma_{\rm in}.
\]
If \(\delta>M/T\), use \(\Gamma_{\rm in}=\varnothing\) and
\(\Gamma_{\rm out}=\Gamma\). The split is used only for pointwise formulas;
we never differentiate its moving cutoff.

In the first case set
\[
 u=Ts,\quad v=T\delta\in[0,M],\quad
 \beta_b=(W_b/T)\tau_b,\quad \xi=-u-iv,\quad t_0=\beta_b\xi.
                                                                    \tag{9}
\]
For \(v>0\), use the logarithm \(\log_-\xi\) with argument in \((-\pi,0)\).
Let \(\ell_b\) be the bounded logarithm of \(\beta_b\) determined by the
actual reference value at \(u=0\):
\[
 \ell_b=\Lambda_b-\log_-(-iv),\qquad
 L_0(u,v)=\ell_b+\log_-(-u-iv).                                \tag{10}
\]
The expression for \(\ell_b\) is independent of \(\delta>0\) in this chart.
The real logarithms \(\log T\) cancel exactly. At \(v=0\) use the limit from
\(v>0\). The singularity at \(u=0\) is integrated. In particular no Hankel
large-argument approximation is made on this segment.

Define its two universal, sheet-normalized integrals by
\[
 C_n^\sigma={1\over N_n}\int_{-M}^{M}
          K_n^\sigma(t_0,L_0)\,du,\qquad
 D_n^\sigma={1\over N_n}\int_{-M}^{M}
          B_n^\sigma(t_0,L_0)\,du.                            \tag{11}
\]
Their dependence on \(b,w,v,M\) is retained. The integer in (11) is exactly
the integer in (1); the bounded reference information is in \(\ell_b\).

On \(\Gamma_{\rm out}\) use \(u_a=\sqrt{t_a}\) with the principal square root,
and \(\operatorname{Log}t_a\) with argument in \((-\pi,\pi]\). On the cut choose
the upper value. Define the source-dependent integer
\[
 m_a={\Lambda_a-\operatorname{Log}t_a\over2\pi i},\quad j_a=n+m_a.
                                                                    \tag{12}
\]
There is a fixed bound \(|m_a|\le C_\Gamma\), uniformly throughout the collar,
all source points, and the finite reference cover. To justify the bound, the
infinity-normalized logarithm is continuous on compact off-diagonal sets. In a
small source graph chart the exterior vectors omit an inward cone and hence
have a bounded argument branch; its difference from the normalized branch is
a constant integer on each connected overlap. A finite collar cover and the
small logarithm series for large \(w\) give the uniform bound. No preimage of
a principal cut is discarded.

Put
\[
 \psi_\pm(a)=\left({2\over\pi k}\right)^{1/2}u_a^{-1/2}
                e^{\pm i(ku_a-\pi/4)},\quad
 d_\pm(a)={\pm iku_a\over2(w-\bar a)}\psi_\pm(a),
\]
\[
 \kappa_j^+={i\over4}[(1-j)\psi_+-j\psi_-],\quad
 \kappa_j^-={-i\over4}[j\psi_++(j+1)\psi_-].                  \tag{13}
\]
Let \(\dot\kappa_j^\sigma\) denote the same linear combinations with
\(\psi_\pm\) replaced by \(d_\pm\). The dot is a definition, not differentiation
of the source-dependent cut. These functions approximate the actual \(w\)
derivative at each source point, including by a chosen one-sided branch on
the cut.

For a density \(f\), define the explicit full-source approximants
with \(\mathbf1_{\rm in}=1\) in the collision case and zero otherwise:
\[
 I_n^\sigma[f]={\mathbf1_{\rm in}\over T}f(b)C_n^\sigma
       +{1\over N_n}\int_{\Gamma_{\rm out}}\kappa_{j_a}^\sigma f\,ds,
\]
\[
 J_n^\sigma[f]={\mathbf1_{\rm in}\over TW_b}f(b)D_n^\sigma
       +{1\over N_n}\int_{\Gamma_{\rm out}}\dot\kappa_{j_a}^\sigma f\,ds.
                                                                    \tag{14}
\]
Every distant source arc remains in these expressions with its actual density.

Here is an envelope used ONLY to state absolute errors:
\[
 A_{\rm out}=\int_{\Gamma_{\rm out}}|t_a|^{-1/4}
                          e^{k|\Im u_a|}\,ds_a,\quad
 A_{\rm in}={\mathbf1_{\rm in}\over T}(1+M)^6e^{c_k\sqrt M},
 \qquad A_T=A_{\rm out}+A_{\rm in}.                            \tag{15}
\]
It is positive and at most a fixed polynomial in \(T\) times \(e^{C\sqrt T}\).
It is not a lower bound for any integrated source.
Define the distance-dependent error scale
\[
 \varepsilon_T(\delta)=
 \begin{cases}
 M^{-1/2}+M/T,&0\le\delta\le M/T,\\
 (T\delta)^{-1/2},&M/T<\delta\le\delta_0.
 \end{cases}                                                   \tag{16}
\]
In particular \(\varepsilon_T\le C/\log T\) uniformly through collision.

The claimed matched estimates, proved next as part of this candidate, are
\[
 \left|{S_n^\sigma[f]\over N_n}-I_n^\sigma[f]\right|
       \le C\|f\|_{C^1}\varepsilon_T A_T,\qquad
 \left|{\partial_wS_n^\sigma[f]\over N_n}-J_n^\sigma[f]\right|
       \le {C\|f\|_{C^1}\over T}A_T,                           \tag{17}
\]
\[
 |I_n^\sigma[f]|\le C\|f\|_\infty A_T,\qquad
 |J_n^\sigma[f]|\le C\|f\|_\infty T^{-1/2}A_T.                 \tag{18}
\]
The constants are independent of \(n,b,\delta,w\) in the stated domain.
For fixed smooth \(f\), (6) consequently gives
\[
 {\partial_zS_n^\sigma[f]\over N_n}
  =I_n^\sigma[g_f]-J_n^\sigma[h_f]+O_f(\varepsilon_T A_T).
                                                                    \tag{19}
\]
The unnormalized errors in (17),(19) are exactly multiplied by \(N_n\).
The result thus has an explicit range \(n\in\mathbb Z\), with no exceptional
large-integer subset.

## 4. Proof of the matched estimates

Uniform tubular geometry gives
\(|z-\gamma(s)|\ge c(\delta+|s|)\) on the small centered arc, and a fixed
positive lower bound on its compact complement. Also
\(|w-\bar a|\asymp T\) on the entire wall. Hence on the outer set
\(|t_a|\ge cM\) in the collision case and \(|t_a|\ge cT\delta\) otherwise.
Throughout the source \(|t_a|\le CT\).

The special-function input is the following precise consequence of Gergő
Nemes, *Error bounds for the large-argument asymptotic expansions of the
Hankel and Bessel functions*, **arXiv:1606.07961v2**, Theorem 1.5,
Appendix A (A.1)-(A.2), and Proposition B.1. For fixed orders \(\nu=0,1\),
uniformly for \(|\arg u|\le\pi/2\) and large \(|u|\),
\[
 H_\nu^{(1,2)}(ku)=\left({2\over\pi k u}\right)^{1/2}
 e^{\pm i(ku-\pi\nu/2-\pi/4)}(1+O_k(|u|^{-1})).              \tag{20}
\]
Each error is relative to its own exponential. Here is the applicability
check. Theorem 1.5 bounds the remainder for the modified Bessel function
\(K_\nu(\zeta)\) after its first term by
\(|a_1(\nu)|\,|\zeta|^{-1}\sup_{r\ge1}|\Lambda_{1+\max(0,1/2-|\nu|)}(2r\zeta)|\),
where \(\Lambda_p(x)=x^p e^x\Gamma(1-p,x)\) is the continued terminant.
For \(\nu=0,1\), its hypotheses \(|\nu|<3/2\) hold. The Appendix A rotations
are \(\zeta=ku e^{\mp i\pi/2}\); they have \(|\arg\zeta|\le\pi\).
Proposition B.1 bounds the terminants uniformly there, including the limiting
values at \(\pm\pi\). Thus the principal square roots in (12) fit (20), even
on the negative \(t\)-axis. The identity \((H_0^{(1,2)})'=-H_1^{(1,2)}\)
gives the required first derivative estimate without differentiating a
nonuniform asymptotic symbol. The saved v2 proof of the remainder bound,
its coefficient integral, and the terminant contour estimate were read.

The small-argument series defining (3) and the classical defining series of
the Hankel functions give, on any logarithm sheet,
\[
 K_n^+(t,\Lambda)={i\over4}[(1-n-m)H_0^{(1)}(k\sqrt t)
                                      -(n+m)H_0^{(2)}(k\sqrt t)],
\]
\[
 K_n^-(t,\Lambda)={-i\over4}[(n+m)H_0^{(1)}(k\sqrt t)
                                     +(n+m+1)H_0^{(2)}(k\sqrt t)],
 \quad m=(\Lambda-\operatorname{Log}t)/(2\pi i).              \tag{21}
\]
This is the same exact integer identity as nativef783, checked here at each
source point rather than extending its compact-angular asymptotic.
Since \(|n+m|/N_n\le C\), (20)-(21) imply on the outer set
\[
 |K_n^\sigma/N_n-\kappa_{n+m}^\sigma/N_n|
          \le C|t|^{-3/4}e^{k|\Im\sqrt t|},
\]
\[
 |(K_n^\sigma)_w/N_n-\dot\kappa_{n+m}^\sigma/N_n|
          \le {C\over T}|t|^{-1/4}e^{k|\Im\sqrt t|}.          \tag{22}
\]
Integrating proves the outer errors in (17). The retained derivative is
bounded by \(CT^{-1/2}\) times the envelope because \(|t|\le CT\).

For the inner segment, Taylor's formula for the real smooth curve gives
\(\gamma(s)=b+\tau_b s+O(s^2)\). The straight normal displacement in (2)
implies \(|z-b-\tau_b s|\ge c(\delta+|s|)\). It follows that
\[
 t_{\gamma(s)}=t_0(1+e_s),\quad |e_s|\le C|s|,\qquad
 \Lambda_{\gamma(s)}=L_0+\log(1+e_s).                         \tag{23}
\]
At \(s=0\) both identities match exactly; for small real \(s\), the logarithm
on the right is its small branch. These estimates hold with no loss as
\(\delta\downarrow0\). They do not use complex Taylor continuation of
\(\gamma\) or of \(q\).

The absolutely convergent series, \(h_j\le j+1\), and
\((2j)!/(j!)^2\le4^j\) bound \(J,E_\sigma\) and a fixed number of Euler
derivatives by a polynomial in \(1+|t|\) times \(e^{k\sqrt{|t|}}\).
Including the lifted logarithm, the normalized kernels \(K,B\) and their
first logarithmic derivatives are bounded, on \(|t|\le3M\), by
\[
 C(1+|t|)^4 e^{2k\sqrt{|t|}}
                         (1+|\log|t||).                     \tag{24}
\]
The exponent constant in (15) is larger than the one needed for (24)
when \(|t_0|\le\sqrt2M\), \(|e_s|\le CM/T\), and \(T\) is sufficiently
large. Increasing the threshold ensures, for example, \(|t|\le2M\).
The integral of the negative logarithm of \(|-u-iv|\) over \([-M,M]\) is
uniformly bounded for \(0\le v\le M\); its positive logarithm contributes
at most \(C M\log(2+M)\). Thus the deliberately loose power \((1+M)^6\)
in (15) bounds the integrated kernels and the variations in (23).

The relative perturbation in (23) and
\(|f(\gamma(s))-f(b)|\le\|f\|_{C^1}|s|\) give an inner value error at most
\(C\|f\|_{C^1}(M/T)A_{\rm in}\). For the \(w\)-derivative, (5) and
\((w-\bar\gamma(s))^{-1}=W_b^{-1}(1+O(M/T^2))\) give an error at most
\(C\|f\|_{C^1}(M/T^2)A_{\rm in}\).
The corresponding derivative model has size at most \(CA_{\rm in}/T\).
This proves (17)-(18). Formula (6) proves (19) with the finite required
\(C^2\) norm of \(f\) and fixed wall derivatives absorbed into the constant.
All estimates pass to the exterior traces by integrability of the logarithm.

## 5. Actual paired rank: the leading coefficient and the exact rows

Write \(g_+=(q/\tau)',g_-=(\bar q/\tau)'\), and use
\(I_+=I_n^+[q], I_-=I_n^-[\bar q],
G_+=I_n^+[g_+],G_-=I_n^-[g_-]\).
The matched equations are the two separate relations
\[
 p/N_n=I_++O(\varepsilon_T A_T),\qquad
 p^{-1}/N_n=I_-+O(\varepsilon_T A_T).                         \tag{25}
\]
They have not been replaced by their product.

Let
\[
 \mathcal D_n=\det d(P_n-p,\ M_n-p^{-1})/d(z,w).
\]
Direct expansion of this determinant, with the exact plane derivatives,
gives
\[
 \mathcal D_n=P_zM_w-P_wM_z
       +\eta(p^{-1}P_z+pM_z)-\lambda(pM_w+p^{-1}P_w).        \tag{26}
\]
The plane-plane terms cancel; no density or source denominator is divided out.
Equations (17)-(19) consequently imply the ambient estimate
\[
 {\mathcal D_n\over N_n^2}
 =\eta\left({p^{-1}\over N_n}G_+
             +{p\over N_n}G_-\right)
 +O\left((\varepsilon_T+T^{-1/2})A_T
                 { |p|+|p|^{-1}\over N_n}+T^{-1/2}A_T^2\right).
                                                                    \tag{27}
\]
On a common zero, (25) bounds the plane term by \(CA_T\), and hence
\[
 {\mathcal D_n\over N_n^2}
     =\eta\mathcal C_n+O(\varepsilon_T A_T^2),\qquad
 \boxed{\mathcal C_n=I_-G_++I_+G_-.}                         \tag{28}
\]
Constants may depend on the fixed \(k,\alpha,\Gamma,q\).

At every point of the actual nonconstant common component, \(\mathcal D_n=0\).
Indeed a nonzero determinant would isolate the common zero in the ambient
bidisk; the image of a small connected neighborhood in \(S\) would be that
point, contradicting its nonconstancy by the identity theorem. This argument
also covers ramification points. The exterior derivative traces obtained in
(6) let the same necessary condition pass to every finite arrival in the
native62 full-measure set. Thus, on the original arriving sheet,
\[
 |\mathcal C_n(b,c)|\le C\varepsilon_T(0)A_T(b,c)^2.          \tag{29}
\]
An inequality in the opposite strict direction would exclude that arrival.
Section 7 explains why the present absolute remainder cannot establish it.

For explicit all-sheet dependence, let \(\mathcal S_\sigma[f]=I_0^\sigma[f]\)
and let \(\mathcal B[f]\) be the same matched functional with exact inner
kernel \(J\) and outer kernel \((\psi_++\psi_-)/2\). Then
\[
 I_n^\sigma[f]=a_n\mathcal S_\sigma[f]-{ib_n\over2}\mathcal B[f].
                                                                    \tag{30}
\]
Consequently \(\mathcal C_n=a_n^2C_0+a_nb_nC_1+b_n^2C_2\), with
\[
 C_0=\mathcal S_-[\bar q]\mathcal S_+[g_+]
          +\mathcal S_+[q]\mathcal S_-[g_-],
\]
\[
 C_1=-{i\over2}\bigl(
 \mathcal B[\bar q]\mathcal S_+[g_+]
 +\mathcal S_-[\bar q]\mathcal B[g_+]
 +\mathcal B[q]\mathcal S_-[g_-]
 +\mathcal S_+[q]\mathcal B[g_-]\bigr),
\]
\[
 C_2=-{1\over4}\bigl(
 \mathcal B[\bar q]\mathcal B[g_+]
                  +\mathcal B[q]\mathcal B[g_-]\bigr).       \tag{31}
\]
This includes the two infinite-sheet limits. Conjugate densities do not turn
these complex-coordinate integrals into absolute squares.

## 6. The complete wall enforces a stronger cancellation

There is an exact cancellation mechanism before any source asymptotic.
Put \(t(s)=(z-\gamma(s))(w-\overline{\gamma(s)})\), and let primes in this
section denote \(s\)-derivatives. For all large \(T\),
\[
 t'=-\tau(w-\bar\gamma)-\bar\tau(z-\gamma),\qquad |t'|\ge cT.
                                                                    \tag{32}
\]
Every fixed source derivative of \(t\) is \(O(T)\). Set
\[
 A={t\over(t')^2},\qquad
 B={t t''\over(t')^3}-{1\over t'},\qquad
 \mathcal L_{z,w}f=-{4\over k^2}\bigl((Af)''+(Bf)'\bigr).    \tag{33}
\]
These coefficients have no division by \(t\). All their fixed source
derivatives are \(O(T^{-1})\), uniformly as \(\delta\downarrow0\).

On each lifted logarithm sheet the total \(t\)-derivatives of (3) satisfy
\[
 t K_{tt}+K_t+{k^2\over4}K=0.                               \tag{34}
\]
This follows either coefficient by coefficient from the stated series or
from the exact Hankel identity (21); the term \(-inJ/2\) obeys the same
equation. Apply the chain rule to \(K(t(s))\):
\[
 A K_{ss}-B K_s=tK_{tt}+K_t=-{k^2\over4}K.
\]
Two integrations by parts on the complete periodic source therefore give
\[
 \boxed{\quad S_n^\sigma[f]=S_n^\sigma[\mathcal L_{z,w}f]
                  =S_n^\sigma[\mathcal L_{z,w}^{r}f]
                  \quad(r=1,2,\ldots).\quad}                \tag{35}
\]
No source boundary terms are omitted. It is essential that the whole closed
wall is used. A truncated arc would have endpoint terms and would not obey
(35). The proof first uses \(\delta>0\); the uniform coefficient bounds and
integrable logarithm then pass (35) to the exterior trace.

For every fixed integer \(r\ge0\) and every fixed smooth \(f\), the Leibniz
rule in (33) gives
\[
 \|\mathcal L_{z,w}^{r}f\|_{C^j}\le C_{r,j,f}T^{-r}
 \quad\text{for each fixed }j.                              \tag{36}
\]
The constants depend on finitely many derivatives of the actual wall and
source. Their growth with \(r\) is not controlled by a \(C^\infty\) assumption.
The operator is of second order in the source variable. Small coefficients
therefore do not make it a contraction on a fixed smoothness norm, and one
cannot send \(r\) to infinity at a fixed \(T\) in (36).
Using the absolute kernel bounds proved in section 4, (35) implies
\[
 \boxed{\quad |S_n^\sigma[f]|/N_n\le C_{r,f}T^{-r}A_T
                  \quad\text{for every fixed }r.\quad}      \tag{37}
\]
This holds for the actual \(q,\bar q,g_+,g_-\), all sheets, and the entire
collision collar. It concerns cancellation relative to an absolute envelope;
it does not assert that the source itself tends to zero.

For clarity the derivative version also follows without an unproved exchange
of limits. In the fixed analytic variables \((z,w)\), the coefficients in
(33) are holomorphic and
\(\partial_w\mathcal L^r f=O_{r,f}(T^{-r-1})\) in every fixed source norm.
Differentiate (35) under its smooth interior integral. The first term uses
\(|K_w|/N_n\le CT^{-1/2}\) times the integrated envelope, and the second
uses \(\partial_w\mathcal L^r f\). Then (6) gives
\[
 |\partial_wS_n^\sigma[f]|/N_n\le C_{r,f}T^{-r-1/2}A_T,
 \qquad
 |\partial_zS_n^\sigma[f]|/N_n\le C_{r,f}T^{-r}A_T.          \tag{38}
\]
The coordinate derivatives do not differentiate the auxiliary split in (14).

## 7. Two attempted lower-bound mechanisms and their failure

First, the collision self-term of (28) is exactly
\[
 {C_n^+C_n^-\over T^2}
 \left(q(b)(\bar q/\tau)'(b)+\bar q(b)(q/\tau)'(b)\right).
                                                                    \tag{39}
\]
Its density/geometry coefficient simplifies to
\[
 {(|q|^2)'\over\tau}-{2|q|^2\tau'\over\tau^2}.               \tag{40}
\]
The derivative of the physical phase of \(q\) cancels identically. Thus
the reviewed nonconstancy of \(\bar q/q\) does not provide a lower bound
for this collision coefficient. At the level of local smooth jets, a straight
arc with \(q(s)=A e^{i\varphi(s)}\), constant \(A>0\), makes (40) zero even
when \(\varphi'\ne0\). This is only a test of the local inference: such jets
have not been realized as the complete actual density of a bounded obstacle.
All collision/outer and outer/outer terms remain in (28),(31).

Second, try to get nonzero rank from the full leading coefficient relative to
the absolute envelope. The exact closed-wall identity shows why that argument
does not reach a lower bound. Combining (17) with (37), for each of the four
fixed densities entering (28), gives
\[
 |I_n^\sigma[f]|\le C_{r,f}(T^{-r}+\varepsilon_T)A_T.          \tag{41}
\]
Hence, uniformly even in the ambient collar without the common equations,
\[
 |\mathcal C_n|\le C_r(T^{-r}+\varepsilon_T)^2A_T^2.         \tag{42}
\]
For example with fixed \(r=2\), the right side is \(O(\varepsilon_T^2 A_T^2)\),
which is smaller than the \(O(\varepsilon_T A_T^2)\) uncertainty in (28).
Thus the coarse exclusion test from (29) becomes vacuous at large \(T\).
This is a demonstrated cancellation of this proposed leading scale, not an
assumption that an unknown determinant vanishes.

Keeping the smaller exact row sizes in the error algebra improves the error
to a scale involving \(\varepsilon_T^2 A_T^2\) and
\(\varepsilon_T T^{-r}A_T^2\); it does not produce a nonzero leading term.
Likewise any fixed number of extra Hankel terms still gives an absolute
envelope remainder, while (35) supplies arbitrarily high fixed polynomial
cancellation of the integrated source. Repeating (35) before matching can
reduce the error by \(T^{-r}\), with higher actual source derivatives; it is
not a relative error estimate for a source amplitude which can itself cancel.
No uniform control in \(r\), optimal truncation, analytic source continuation,
or source-specific nonzero residual has been established here.

The two approaches have therefore been tested at their actual point of use:
local physical phase nonconstancy misses (40), and a full-wall absolute
Laplace/Hankel envelope misses (35). Neither failure is a counterexample to
the true source equations or to the original uniqueness target.

## 8. The original endpoint consumer and what remains unpaid

No integer range has been thrown away in (17)-(42). In particular there is no
unaccounted complement \(|n|>T^{1/8}\). If a later argument does impose
\(|n|\le T^a\), it must pay its complement on the original \(\mu\): native62
gives \(Q=1+R-2\log\rho\) with positive real part, and for \(0<\theta<1\)
the positive harmonic function \(\Re Q^\theta\) yields directly by Fatou
\[
 \int|1+r-2\log\rho|^\theta d\mu
 \le{\Re(Q(s_0)^\theta)\over\cos(\pi\theta/2)}.                \tag{43}
\]
Bounded reference arguments imply \(|n|\le C(1+|\Im r|)\), so this gives
only \(O(T^{-a\theta})\) for that complement. A dyadic half-moment consumer
needs \(a\theta>1/2\); \(a=1/8\) cannot work.

For the exact unresolved shells, put \(T_j=2^j\) and fix \(\epsilon>0\).
Here \(Q_e=1+r-2\log\rho\) for the actual endpoint triple \((b,c,r)\).
The event \(\log|Q_e|>\epsilon\sqrt{T_j}\) has original mass
\(O(e^{-\theta\epsilon\sqrt{T_j}})\) by (43), summable with weight
\(\sqrt{T_j}\). The series bounds used above and the uniformly integrable
source logarithm give
\[
 |\Re(\eta c)|\le C\sqrt{1+|c|}+C\log(2+|c|)+\log(1+|n|)
 \quad(b\in\Gamma).
\]
Thus the remaining shell \(C_j\subset\mathrm{Mixed}_z\), defined by
\(T_j\le|c|<2T_j\) and \(\log|Q_e|\le\epsilon\sqrt{T_j}\), lies in a
fixed \(O(\sqrt{T_j})\) transition strip. All its points obey (25),(29),
with their actual integers and their one-sided source traces.

There is an exact possible source-set consumer, rather than a new probability
space: if Borel sets \(E_j\subset\Gamma\) are proved to contain every source
coordinate of a surviving endpoint in \(C_j\), native62 gives
\[
 \mu(C_j)\le\omega_G^{x_0}(E_j),\qquad
 \sum_j\sqrt{T_j}\,\omega_G^{x_0}(E_j)<\infty
 \ \Longrightarrow\ \sum_j\sqrt{T_j}\,\mu(C_j)<\infty.        \tag{44}
\]
Alternatively one could estimate the same surviving triples directly under
\(\mu\). A family of fixed-\(b\) discrete zeros in \(c\), or narrow target-plane
angles, gives neither bound. If one defines a projected exceptional set by
existence of \(c,n\), Borel measurability must be supplied or one must use a
Borel superset; it is not automatic from calling the set a zero set.

At the precision of this manuscript, (42) means that the coefficient test
alone supplies no smaller \(E_j\) than the whole wall. No estimate in (44),
no improved source-specific sheet tail, and no half moment is proved. The
reflected face has the same unpaid bound by native62's original reflection.
All derivatives and measures here remain those of the same \(S,\pi,\mu\).
There is no return-energy investigation in this manuscript; that is the
sibling assignment.

## 9. Status, useful next question, and evidence ledger

**Route worth continuing: uncertain.** The all-sheet normalization and exact
collision matching resolve a technical coverage issue. They do not close the
rank or endpoint consumer. Continuing by merely increasing a fixed Hankel
order against the same absolute envelope has no demonstrated payoff after
(35)-(42). A further attempt must extract a residual of the *complete actual
source* after this closed-wall cancellation and control it relatively, or
derive an original-measure estimate for its exceptional triples. A specific
analytic/Gevrey source family could make the constants in (36) usable, but
that would be an additional family hypothesis and would still need its
actual-source and original-measure consumer. No such hypothesis is imposed
on the original problem here.

Read this round: TASK and current GUIDANCE; the fixed PROBLEM; own prior
M62 transition manuscript with its exact derivative/return formulas; the
finite-coordinate source and common-component screens; the anti-Stokes
harmonic-measure screen; the substantive local-continuation/global-consumer
audit. Native62, native45 and nativef783 statements were recalled, and
native45's exact joint-infinity expansion/rank sections were reread.
Nativee4's canonical-log scope is retained through native62. Native0e9 is
only the earlier conditional return template, not a new premise here.
The R017 interface ledger, planar positive-history coverage, and C093-C095
mechanism card were reread at their relevant source/continuation passages.
Their reviewed local continuation and finite-base bounds retain their scopes;
none supplies a uniform growing-end estimate. The C093-C095 complete-feedback
lesson is respected by retaining every source arc; no three-dimensional fact
is imported and no historical corpus is re-proved.

The sharp search for the new Bessel transfer mechanism found no matching
verified fact. A targeted Matlas search returned a relevant uniform Hankel
statement in arXiv:1805.06026, Lemma 3.2, but that separate paper is not used.
The source actually used for (20) is the already saved Nemes v2, whose
terminant definition, Theorem 1.5, coefficient identity and proof, Appendix A,
and Proposition B.1 proof were reread; B.4 was also read but is not needed
for the present smaller sector. The current arXiv page still lists v2,
2 March 2017. A targeted correction search found no relevant correction;
this is not a guarantee of absence. The original paper is available at
[arXiv:1606.07961v2](https://arxiv.org/abs/1606.07961v2).

No mathematical computation was required. No extra actor, fact submission,
physical counterexample, account/model change, or outward publication was
made. The full source was never replaced by independent exponential
coefficients. This is the natural failure boundary of the bounded TASK
probe; the main U campaign and the original mathematical target remain open.
