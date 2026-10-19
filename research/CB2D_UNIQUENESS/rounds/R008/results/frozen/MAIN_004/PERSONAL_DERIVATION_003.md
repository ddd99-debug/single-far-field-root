# R008 MAIN003 — finite-corner synthesis and complete-source infinity tests

Date: 2026-10-19. SAME RUN_ID 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.
Problem cb2d/CB2D-R001-20261016. RH_MODE=RETHLAS_ONLY.
All new theorems/combinations here are AUTHOR_RESEARCH. This is not an independent acceptance of A003. The interrupted A packet is an exact draft, not its author's final self-check. This subround does not close R008.

## 0. Fixed objects and independent scope

Assume the original hypothetical strict nested equal-data pair. Keep the SAME normalized component S, canonical R, disk cover pi:D->S, base s0, and original angular mu. The full equations are
\[
 U=V-\frac{HR}{4\pi}=0,\quad
 U^\#=V^\#-\frac{H^\#R}{4\pi}=0,\quad
 e^R=(z-a_0)(w-\bar a_0).
\tag{0.1}
\]
Here p=exp(lambda z+eta w), lambda eta=-k^2/4, and the other phase has the ORIGINAL coefficient-one p^{-1}. H=-integral Jq and H#=-integral J bar q. All E/Ec and normalized source logarithms stay in V,V#. No change of q, illumination, measuring circle or obstacle is made.

R005 C is inherited only at its earlier scoped audit: this hypothetical pair forces positive Mixed mass on this exact source/S/mu. It does not remove corners, prove a nondegenerate contact, or assert positive harmonic defect in the presence of mixed arrivals.

The actual R2 first report, hash 464672829cf034fd94a79f8bd839808f4b84583d79036e65a0a21efa1f862029, binds ONLY MAIN001_v2 hash 65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe. Its conditional original-mu lower bound is sound in the scope reconstructed there:
\[
 \mu(K_I)\ge \frac{1-|\xi_*|}{1+|\xi_*|}\,\omega_V^{u_*}(I_0)>0.
\tag{0.2}
\]
The complete cap, not a conditioned measure, gives the Poisson domination; the bounded-function composition argument recovers z,w,R, not just exp R. The source and fixed-reference return formulas are only the report's stated identities. I find no new objection to that precise report. Its frozen mathematical report exists; its interrupted process had not yet supplied a normal final return at this stage's input. This is not two completed fresh reviews, and no part of that report covers MAIN002 or A003.

## 1. Compare A003 with the single-analytic-face barrier

A003_FULL_DERIVATION.md, hash 76ad878d1b7f8d359877ca699b010336d44c785a932b3af3ad9377d6eb77578f, proposes exclusion of every finite corner high-sheet cluster with H_z H_w nonzero. It does NOT simply assume the source point already lies in the physical-continuation locus A_phys.

MAIN002_v2 section 8 starts with that paid physical-continuation premise and extends one coordinate of the full fields across its source wall, retaining the other coordinate on its true fluid side. Its finite-local-branch argument then rules out arbitrarily many actual integers, with a first-exit treatment of the discrete derivative-zero exception. It is an unreviewed author proof.

A003 uses essentially the SAME analytic-source obstruction in its section 3. Its genuinely different input is the preceding actual-path argument and the subsequent forced open-arc source equations. I reconstruct those steps below. Neither their conjunction nor the extension in section 2 inherits a prior review merely because R007/A004 has a scoped report.

### 1.1 From actual high-sheet points to an interval: the domain payment

Choose one full local L0 at a proposed finite corner. With actual n_j=(R_j-L0)/(2pi i),
\[
 u_0=V-\frac{HL_0}{4\pi},\quad v_0=V^\#-\frac{H^\#L_0}{4\pi},\qquad
 H+\frac{2i}{n_j}u_0=H^\#+\frac{2i}{n_j}v_0=0.
\tag{1.1}
\]
Suppose actual interior S points tend there with |n_j|->infinity and H_z H_w nonzero at the limit. Complete one-sided source smoothness bounds every FIXED derivative. The first equation gives graphs w=phi_j(z) in a fixed real extension chart, holomorphic exactly on their genuine fluid portions, converging in C^1 to the simple entire H-zero graph phi_0. Differentiating the second equation on actual OPEN graph patches to every fixed order shows that H# vanishes on the entire local H-zero germ. Thus H#=h_ent H locally. This is division of entire functions, not analyticity of a smooth wall.

A002's sign computation, retained rather than its withdrawn A001 global claim, leaves only
\[
 \lambda_H=-\frac{H_z\tau(t_0)}{H_w\bar\tau(u_0)}>0.
\tag{1.2}
\]
The other signs give a common original-fluid compact and contradict the actual proper normalization/log lift. In tubular coordinates z=gamma(t)+r nu(t), the genuine domain in the surviving case is
\[
 |t-t_0|<\delta,\qquad 0<r<\ell_j(t),\qquad \ell_j\to\ell_0
 \text{ in }C^1,\quad \ell_0(t_0)=0.
\tag{1.3}
\]
Choose the w chart strictly larger than all graph values and the fixed r ceiling above all ell_j, after shrinking the t interval. A path on the SAME connected S from the actual point to an outside anchor must first leave this chart at a t edge. It cannot change the local integer before exit, switch from the unique local first-equation root, hit an actual source face while still on a compact segment of the path in S, escape through the w chart, or reach the chosen r ceiling.

After a subsequence the same t edge is reached. The connected positive component of ell_j therefore contains every compact subinterval J on one fixed side of t0 for all large j. If ell_0 were positive at one point of that interval, choose a fixed r strictly between 0 and ell_0 there. The connected strip transports the second phase and the actual integer to a common original-fluid compact, again impossible. Hence ell_0 is identically zero on the interval. This derives a SOURCE INTERVAL from an actual connected high-sheet family and its exits; it is not inferred from a positive-mu or flat-jet set.

The source endpoint of phi_0 traverses the second source arc with nonzero positive tangential derivative. A small interior graph above every compact subinterval is part of the original S for each sufficiently large j. Its boundary is an actual mixed collar, with its original integer and both complete zero equations.

### 1.2 An analytic physical source point contradicts the whole high-sheet family

Suppose one source point in this interval has physical continuation of the original U. The actual wall and density are analytic there: the wall follows from the analytic nodal-arc argument, and q from the continued field and analytic normal. The full source endpoint expression
\[
 \widetilde U_f=X_f-\frac i2\int_{t(z)}^T
 J((z-b(s))(w-\bar b(s)))f(s)\,ds+\frac{i\nu_f}{2}B_f
\tag{1.4}
\]
complexifies only the short initial parameter segment; the remote real arc, E/Ec-containing reference X_f and actual whole-wall correction are unchanged. Equivalently the complete Goursat transport gives a full z disk times a fixed true w-fluid cap, smooth to its source edge. Both constructions match the ORIGINAL reference on an open fluid overlap. The extension is not the zero interior layer branch.

Since H_z is nonzero, solve (1.1) for z=chi_j(w) on this common w-fluid cap. Each graph starts in an actual S patch. The second phase extends over that connected cap by identity uniqueness, with its actual n_j. At a fixed strictly fluid w*, these continued open patches lie in a common compact analytic neighborhood. The determinant
\[
 D_{\rm ext}=u_0H^\#-v_0H
\tag{1.5}
\]
is holomorphic and nonidentically zero there, because it agrees with the proper original determinant on an open overlap. Each of its finitely many normalized local curve germs that contains an actual continued patch has H not identically zero. On it u0/H is meromorphic and equals i n_j/2 on the patch. Identity uniqueness extends that constant on the connected local branch. One local branch cannot carry two different integers. Finite branches contradict unbounded n_j. Continued points are not renamed original S and no new measure is introduced.

This is the common part of A003 and MAIN002's analytic-source obstruction. It requires the full domain extension; isolation on the real source torus would not suffice.

### 1.3 Why the original plane supplies an analytic point in this particular family

The actual q cannot vanish on an open original source arc: zero Dirichlet and Neumann data would continue U as zero and contradict its original plane at infinity. Also bar q/q cannot be constant on any open arc where q is nonzero. Otherwise U#-cU has zero Cauchy data there and vanishes in G. At physical x=s d+t d_perp, as |t| tends to infinity with s fixed, both scattered parts decay, so
\[
 e^{-iks}=c e^{iks}\quad\text{for every real }s,
\tag{1.6}
\]
impossible for k>0. This uses the ORIGINAL two opposite coefficient-one planes, not varied incidence.

On a smaller subinterval choose q nonzero and the derivative of bar q/q nonzero. If any of the large-j mixed collars has Delta_j nonzero anywhere in the interval, the exact R007/B002 local history theorem yields physical continuation at that point, contradicting 1.2. Thus the high-sheet hypothesis forces
\[
 \Delta_j=q B_j-\bar q A_j\equiv0
\tag{1.7}
\]
on the WHOLE smaller interval for every sufficiently large j. Furthermore
\[
 A_j/n_j\to-iH_w/2,\quad
 P_j/n_j\to-iH_z/2,\quad
 \phi'_j\to-H_z/H_w.
\tag{1.8}
\]
Here A_j=(F_q)_w and P_j=(F_q)_z are fixed-endpoint history derivatives, not the ambient z derivative. Their difference in z is the full endpoint i q/(2tau); it is bounded and does not change (1.8). Therefore A_j,P_j,phi'_j are nonzero for large j. Equation (1.7) gives h_j=B_j/A_j=bar q/q, and h'_j is nonzero on this smaller interval. Thus the P-nonzero OPEN-ARC sector of R007/A004 applies with every denominator paid; its finite-point or positive-measure claims alone would not suffice.

To check that step directly, put X=(z,phi_j(z)), L=DF(X)X', C(eta)=overline(F(bar eta)), Y=(bar b,bar g), and Pi the phase swap. The complete history equations are
\[
 F'(\xi)=-J((\xi_1-z)(\xi_2-Y_1))L,\quad
 C'(\eta)=J((\eta_1-Y_1)(\eta_2-z))\Pi L.
\tag{1.9}
\]
On this WHOLE rank-one interval define
\[
 R_c=C_{1,\eta_2}(Y),\quad
 T_c=C_{2,\eta_2\eta_2}(Y)-h_j^{-1}C_{1,\eta_2\eta_2}(Y),\quad
 P_c=C_{1,\eta_1}(Y).
\]
The differentiated reflected identity and complete first zero equation give
\[
 Y'_2=-\frac{h'_jR_c}{h_j^2T_c},\qquad
 Y'_1=\frac{-L_2-R_cY'_2}{P_c},\quad
 T_c=\overline{A_jh'_j/\phi'_j}\ne0,\quad P_c=\bar P_j\ne0.
\tag{1.10}
\]
The h' forcing is retained. On fixed larger H-infinity field bidisks, all derivative evaluations at the smaller root disks are bounded by Cauchy estimates. Entire J and the nonzero denominators give a bounded locally Lipschitz holomorphic Banach-state vector field. Boundary-initial Picard on the smooth exterior cap has primitive norm at most C r. Its trace solves the same real-parameter ODE as the actual histories throughout the interval. Real uniqueness gives Y1(b)=bar b and Y2(b)=bar phi_j(b). Reflection/Morera extends the wall and actual graph. Goursat-Volterra reconstruction then extends both complete phase fields; reflection of the other phase supplies the transverse characteristic arm. Both finite-path integer corrections are matched to the physical germ before filling its bidisk. Consequently the actual physical field, and hence its density, continues. This is the precise physical-continuation property used in 1.2.

These state equations and their open-interval qualifications were fully read in R007/A004 and independently reconstructed in its historical C004 report. Their application to the new family (1.3), and all of A003's argument, remain NEW AUTHOR WORK, not a new audit by that old reviewer.

This contradiction reconstructs the proposed regular finite-corner exclusion. An alternative check is the limit phase-lock
\[
 h_{\rm ent}(b(t),\phi_0(b(t)))=\bar q(t)/q(t).
\tag{1.11}
\]
The left side is the restriction of a holomorphic function on a full z disk. Its nonconstant unit-modulus source trace forces an analytic source arc where its derivative is nonzero. This is consistent with the proof, but alone does not silently supply density analyticity. The full history/physical continuation above pays that additional premise.

## 2. A further author corollary: the discrete critical corners can be removed

### Precise conditional theorem

Under the original hypothetical N2 pair, ASSUMING the newly reconstructed regular-corner theorem of section 1, R is bounded on the inverse image in ORIGINAL S of every bounded subset of the closed base product cl(G) x cl(G*). In particular no actual interior sequence can have bounded base and |R| tending to infinity.

This is a new author combination, pending review of section 1 and of this extension. It is not inherited R005 C, not global properness of a coordinate projection, and not a conclusion of R2.

### Proof

The entire set
\[
 Z=\{H=H^\#=0,\ H_zH_w=0\}
\tag{2.1}
\]
is locally discrete. For completeness, on a generic irreducible curve factor H=chi^m h. If m=1, the derivative-zero condition implies chi_z chi_w=0. If m>=2, the lowest coefficient of H_zw+kappa H=0 gives the same conclusion. The curve is a characteristic line. H and H# vanish on that entire line; the exchanged reflection supplies a perpendicular zero line for H. At their intersection the recurrence
\[
 (p+1)(q+1)c_{p+1,q+1}=-\kappa c_{p,q}
\tag{2.2}
\]
and the zero axis data force H identically zero, contrary to the original radiation/source pairing. Local analytic-set finiteness excludes accumulation of isolated points. This reuses the full R005 A003 argument and its actual reflection; no finiteness of intersections of smooth walls is assumed.

Suppose a critical corner admits actual s_j with |R_j|->infinity. Choose a sufficiently small ball about its base, with bounded L0 and sphere avoiding Z, and choose an original S anchor outside the ball. For each j follow a path on that SAME S to the first base exit. The integer n_j=(R-L0)/(2pi i) is constant before exit. The compact sphere has an exit-limit point. The complete one-sided source bounds at that limit give H=H#=0 after division by n_j. If the point is interior, normalization properness bounds R. If mixed, the exact R005 M006 finite-mixed bound applies. If a corner, the sphere avoids Z, so H_zH_w is nonzero and section 1 excludes it. These are all limits of points in the original product. Thus the original critical corner cannot be a high-sheet limit.

Together with the old interior/mixed bounds and section 1, every finite closed-base point has a neighborhood with bounded R on original S. A finite cover of each bounded closed-base compact gives the assertion. This is first-exit reasoning on the ORIGINAL surface, not on its physical continuation.

### Weighted consequence, with its exact strength

Write A=R-2log rho, boundary A_b=x+iy and
\[
 f_t(y)=\frac{t y^2}{t^2+y^2}.
\]
All ordinary good arrivals have finite base and R, but this alone is insufficient for uniform integrability. The new bounded-base theorem DOES imply for every B<infinity
\[
 \lim_{t\to\infty}\int_{\max(|z_b|,|w_b|)\le B} f_t(y)\,d\mu=0.
\tag{2.3}
\]
Indeed |y| is uniformly bounded there and f_t<=y^2/t. The original full-mu weighted limits therefore have support only at coordinate infinity in the reciprocal compactification, IF section 1 is sound. This conclusion now has a new proof; it is not retroactive rehabilitation of A001's invalid old use of good corner arrivals.

If only MAIN002's one-analytic-source-face barrier is used, the same conclusion holds with z_b on a fixed compact I in A_phys and |w_b| bounded. Hence the next infinity test can be made without importing the stronger A003 candidate.

Neither (2.3) nor infinity-supported weighted loss implies ordinary corner mass zero. Ordinary Mixed may have positive mass, D may be zero or positive in the mixed case, and local finite integers do not give a global finite-sheet count.

## 3. First attack: full two-phase fibers at infinity above a paid compact source arc

Fix a nondegenerate compact I inside an actual physically extendible original source arc. The event used here is
\[
 E_I=\{\text{original good angular arrivals}:\ z_b\in I,\ w_b\in G^*\}.
\tag{3.1}
\]
It includes every actual arriving root and integer above I, not just one selected collar or conditioned measure. The original cover and original mu remain unchanged. Its portion with |w_b|<=B has zero weighted limit by the previous bounded-base argument, or already by MAIN002's one-face barrier plus M006. We ask whether its |w_b|->infinity portion also has zero weighted limit.

### 3.1 Source formula on a genuine exterior sector and actual integer

Let b in I and |w|>B0 outside the entire outer material. Cover that exterior annulus by finitely many fixed angular sectors; on each choose a bounded-argument reference log
\[
 L_{\rm ref}=\log(b-a_0)+\log(w-\bar a_0),\qquad
 R=L_{\rm ref}+2\pi i n.
\]
The n is the integer of the actual arriving lift relative to that sector, the SAME in both phases. On overlapping sectors L_ref changes by 2pi i m, n changes to n-m, and the full source is unchanged. A trajectory may cross these cuts infinitely often; n is not frozen along its entire trip.

For f_+=q_-, f_-=bar q_-, p_+=p, p_-=p^{-1}, set
\[
 S_\pm(b,w)=\int_{\Gamma_-}
 \left[E_\pm(t_a)-\frac{J(t_a)}{4\pi}
 (L_{\rm ref}+l_a(b)+l_a^*(w))\right]f_\pm(a)\,ds_a,
\quad t_a=(b-a)(w-\bar a).
\tag{3.2}
\]
E_-=E_+-iJ/2. Every integral is over the entire ORIGINAL inner wall. l_a(b) has its integrable actual logarithmic trace, and l_a*(w)=O(1/|w|) uniformly over the source. The actual two zeros are exactly
\[
 \boxed{\quad p=S_++\frac{in}{2}H,\qquad
 p^{-1}=S_-+\frac{in}{2}H^\#.\quad}
\tag{3.3}
\]
This follows from U=p-S_+-inH/2, with the same sign for the second phase. Keeping E_- matters.

Using H_j<=j+1 in the exact Hankel series and the uniform integrability of l_a(b), there are fixed constants depending on THIS source and I such that, for r=|w|,
\[
 |S_+|+|S_-|+|H|+|H^\#|
 \le C(1+r)^N(1+\log(2+r))e^{C\sqrt{1+r}}=:M_I(r).
\tag{3.4}
\]
For example the series for |J| is bounded by exp(k sqrt(|t|)), and the harmonic-number series by C(1+|t|) times that exponential. Compact b and source a give |t_a|<=C(1+r). No asymptotic phase or choice of a good ray is used in this bound.

Both planes in (3.3) now give the ALL-DIRECTION necessary inequality
\[
 |\Re(\lambda b+\eta w)|
 \le C\sqrt{1+r}+N\log(1+r)
       +\log(1+\log(2+r))+\log(1+|n|)+C.
\tag{3.5}
\]
Unlike the old fixed-sheet fiber nontriviality proof, this keeps the actual varying integer. Outside a fixed Stokes band, e.g. |Re(eta w)|>=c r, it implies for large r
\[
 1+|n|\ge \exp(c r/2).
\tag{3.6}
\]
It is a LOWER requirement on sheet size at such an escaping zero, not the upper bound needed for the tail. In a Stokes band it may give no effective n bound at all. A good ray used to show a fiber is not identically zero cannot be substituted for actual arriving paths.

The coefficient-one product adds
\[
 1-pS_--p^{-1}S_++S_+S_-+\frac{n^2}{4}HH^\#=0.
\tag{3.7}
\]
Eliminating n gives H#p-Hp^{-1}=H#S_+-HS_-. Both are exact algebraic consequences of (3.3), not new independent equations. No term is a modulus square off the physical slice. At H=0 the first equation is p=S_+ and gives no integer quotient; if also H#=0 neither point equation determines n. Such zeros remain in the actual surface/normalization constraints and cannot be removed by division or a generic lower bound.

### 3.2 Exact measure debt

For ANY restriction E of the original arrivals, split at |y|=t. Directly,
\[
 \frac12\left[t\mu(E\cap\{|y|>t\})
 +\frac1t\int_{E\cap\{|y|\le t\}}y^2\,d\mu\right]
 \le\int_E f_t(y)\,d\mu
 \le t\mu(E\cap\{|y|>t\})
 +\frac1t\int_{E\cap\{|y|\le t\}}y^2\,d\mu .
\tag{3.8}
\]
This standard two-region equivalence specifies, but does not prove, the required original weighted estimate for E_I. Equations (3.5)-(3.7) supply no bound for either quantity in (3.8). In particular finite n almost everywhere, finite ordinary mu, or mu(coordinate infinity)=0 supplies no uniform integrability.

The valid full-mu moments of A002 are
\[
 \lim_t\int f_t(y)e^{-mA_b}F_b\,d\mu=0
\tag{3.9}
\]
for m>=1 and bounded holomorphic F on original S. Restricting (3.9) to E_I leaves the negative of its complete complementary integral. Also e^{-A_b}->0 when b stays bounded and |w|->infinity, so its vanishing tests alone do not remove an infinity-supported weighted limit. I do not condition the original disk, change its mean, or infer weighted nullity from ordinary nullity.

**First unpaid step of attack 1:** deduce either term in (3.8) tends to zero from the actual source equations, including their Stokes sectors, simultaneous entire-source small values and actual winding. The derivation stops there, not at a fabricated uniform bound for n. Even if this tail were paid, D=0 in the mixed case would not itself imply M.

## 4. Second attack: the complete annular Cauchy cut, not a zero exterior replacement

This uses a different original-source input: the actual physical field on the FULL annulus A=D_+ minus cl(D_-), with U=0 on both full walls and normal traces q_-,q_+. It retains all annular resonant kernels. It is not an auxiliary scattering experiment.

Take b in I and w in G_+* sufficiently large. In the PHYSICAL source variable a in A, the kernel
\[
 \Phi_\pm(b,w;a)=E_\pm((b-a)(w-\bar a))
 -\frac{J((b-a)(w-\bar a))}{4\pi}\ell_a
\tag{4.1}
\]
solves (Delta_a+k^2)Phi=0 away from its chosen source-variable cut. Here log(b-a) has winding around the inner boundary, while log(w-bar a) is single-valued throughout the closed annulus for this w. Choose a smooth simple cut gamma from b on the inner wall to c on the outer wall, with its interior in A, and fix the two side labels so
\[
 [\ell]_{\gamma}=\ell_+-\ell_-=2\pi i,\quad
 [\Phi_\pm]_\gamma=-\frac i2 J,\quad n_\gamma:\text{minus side to plus side}.
\tag{4.2}
\]
The regular kernels have no cut jump, but REMAIN in both full wall integrals. Distinguish this source-variable cut from the actual field lift and its sector integer n.

Green's identity on the slit annulus, with small endpoint circles removed and the two cut sides retained, gives
\[
 \boxed{\quad
 \int_{\Gamma_-}\Phi_\pm f_{\pm,-}\,ds
 -\int_{\Gamma_+}\Phi_\pm f_{\pm,+}\,ds
 =-\frac i2\,{\cal C}_{\gamma,\pm}(b,w),\quad}
\tag{4.3}
\]
where U_+=U for the first phase and U_-=bar U for the second in this formula only, f_{+,\pm}=q_\pm, f_{-,\pm}=bar q_\pm, and
\[
 {\cal C}_{\gamma,\pm}
 =\int_\gamma
 \{U_{\rm phase}\,\partial_{n_\gamma}J
      -J\,\partial_{n_\gamma}U_{\rm phase}\}\,ds .
\tag{4.4}
\]
To avoid ambiguity, U_phase in (4.4) is the SAME original inner total field or its physical conjugate throughout A, never the outer interior-zero source branch.

Sign check: annulus outward normals are -nu_- and +nu_+. The physical wall contribution to integral(U d_n Phi-Phi d_n U) is the left side of (4.3). The pair of slit-side terms is minus integral_gamma(U d_n[Phi]-[Phi]d_nU). Since their total sum is zero, (4.2) gives (4.3).

Endpoint check: at b both U_phase=O(|a-b|) and the full kernel has at worst logarithmic growth, with derivative O(1/|a-b|). The small-circle terms are O(epsilon)+O(epsilon |log epsilon|), hence vanish. At c the kernel is smooth (b differs from c, w is outside the whole outer material), and the small-circle terms also vanish. The wall integrals use the two consistent cut traces and retain their actual endpoint labels. Moving c or changing the homotopy of gamma changes the cut Cauchy integral and the corresponding source arc/whole-wall branches together; it does not leave (4.3)'s source references fixed.

If w later enters the physical annulus, another characteristic source singularity a=bar w and its endpoint/cut terms enter. Formula (4.3) is NOT used in that enlarged domain without those terms. This restriction is harmless for the infinity test and prevents an illicit global contour continuation.

The original unit planes are preserved because each full source expression is p_phase minus its layer integral. Thus the left side is the difference of the two matching full reference fields with opposite sign order, not a new source. On an actual inner zero, it expresses the retained OUTER reference value by the cut Cauchy functional, with all prescribed sheet/endpoint corrections. It does not set that outer reference to zero. The entire K_tr of R007/A002 and the full restricted arc terms are another representation of these same matching corrections; (4.3) gives no reason for K_tr to vanish.

### 4.1 What happens at infinity

For a fixed compact family of such cuts and b in a compact subarc, the complete annular Cauchy traces on gamma are bounded. The exact J series and its a derivatives imply
\[
 |{\cal C}_{\gamma,+}(b,w)|+|{\cal C}_{\gamma,-}(b,w)|
 \le C(1+|w|)^{N_1}e^{C\sqrt{1+|w|}}.
\tag{4.5}
\]
The source derivative can add polynomial powers of |w| but does not change the square-root exponential order. For a path with additional windings, the corresponding periods must be added; there is no uniform claim for an arbitrarily repeated cut without those additions.

Consequently the two-wall cut formula rederives the same type of remainder as (3.4), while the actual integer multiples of H/H# survive. The original opposite planes cancel when the two complete wall representations are subtracted; they do not produce a positive leftover. Substitution in the actual two zero equations therefore yields (3.5), not an upper tail bound or a new sign. This is the precise failure of the DIFFERENT annular mechanism. It used more than an arbitrary-density model, but its output is compatible with the already retained source system.

For an independent localization check, take any smooth real chi on cl(A) and an entire source-variable Helmholtz test v. Distributionally
\[
 (\Delta+k^2)(U\,1_A)=q_-\delta_{\Gamma_-}-q_+\delta_{\Gamma_+},
\]
so
\[
 \int_{\Gamma_-}\chi q_-v-\int_{\Gamma_+}\chi q_+v
 =\int_A U\{2\nabla\chi\cdot\nabla v+(\Delta\chi)v\}\,dx.
\tag{4.6}
\]
The same holds for bar U and the conjugate actual densities. Taking chi=1 near only the chosen source subarc DOES NOT erase the right side. Even though U vanishes on the physical walls, it does not vanish in the support of grad chi. This retains hidden fluid and the entire resonant field. It also identifies why a local-source or local-mu restriction cannot be extracted from the full-wall zero balance for free.

The complete Phi tests require the cut terms in (4.3), in addition to (4.6)'s volume commutator if chi is nonconstant. Neither a zero graph pullback nor a local analytic source arc deletes such ambient terms. The preexisting variable-h forcing remains unchanged.

## 5. Paid progress, failures, and the next decision

The strongest added candidate is the finite-base sheet bound of section 2, conditional on the newly reconstructed A003 regular-corner argument. It uses actual connected paths plus the original-plane source-phase obstruction and full open-arc histories. It would remove ALL finite-base weighted concentration, including mixed arrivals accumulating at critical corners. This is stronger than MAIN002's one-paid-face barrier and has a different premise. It is AUTHOR_RESEARCH, not accepted R005 C or R2 mathematics.

The infinity attack was actually executed with both phases and all source terms. It gives the all-direction bound (3.5) with the actual n and shows why it is not the desired tail inequality. The annular cut attack was also executed, with complete source kernels and actual two-wall Cauchy data; it retains the full cut functional (4.4) and reproduces, rather than improves, that growth class. These standard identities and screened attempts are not registered as new source exclusion.

**Exactly one first open arrow toward M:** the complete original fixed-plane two-wall source system excludes the same-S, original-mu mixed witness, including its actual infinity/layer tails and the remaining singular contact possibilities.

**One next decision within the remaining R008 window:** freeze the precise finite-corner candidate for the coordinator's version-bound mathematical challenge, while concentrate the next source calculation on whether the full annular cut functional (4.4), with its actual winding increments, supplies an ORIGINAL angular tail estimate in (3.8). The concrete missing estimate is uniform integrability of f_t on E_I, not another rewrite of (4.3). This is a handoff for the ongoing round, not a request for a new model, a round closure or automatic R009. If the source-cut functional is only bounded by (4.5), that mechanism remains screened; one must not call it a successful estimate.

Layer status: corner-only C retains the earlier scoped audit; ordinary corner coexistence is not removed. Finite-corner high-sheet exclusion is a new author candidate only. Regular mixed local continuation and R2's conditional MAIN001 lower bound are scoped; neither gives null mass. Nonregular/Delta-zero mixed sectors remain. M UNPROVED; general N2 UNPROVED; X2 NOT_COVERED by this work; original CB2D UNPROVED. No whole-problem blueprint or verifier/Lean success exists.

## 6. Reproduction and dependency boundary

Read section 1 against the exact interrupted A003 body and A002 correction, not A001's withdrawn support claim. For 1.9–1.10 use the whole R007/A004 open-interval theorem, its exact C004 report and the complete R007/A001 Goursat/physical matching proof. Their scope is not R006's similarly named primitive drafts. Read R005 A003 for the entire critical set and the mixed first-exit argument; R002 M004 for ONLY normalization properness and the canonical log, not proper coordinate projections.

Verify (3.3)'s sign before dividing by H; leave H=0 blocks intact. Reproduce the exact series majorant uniformly in angular sectors, with actual integer transitions. For (4.3), check slit-side normals, both endpoint circles and the fixed w-in-G_+* domain before deforming a cut. The common full-wall H coefficients and K_tr are reused with their exact lifts. No new external theorem was imported: the targeted native and web searches were diagnostic and did not supply a usable theorem without forbidden global end assumptions.

The actual read hashes, tool returns and manifest checks accompany this file. No older result or review was overwritten.


## 7. Explicit cut-to-reference and actual-layer matching for section 4

This addition makes the complete endpoint bookkeeping in (4.3) algebraic. It is part of this same unreviewed author draft.

For each physical wall j in {-,+}, compare the kernel logarithm induced by the annular slit with that wall's originally specified fixed-cut reference:
\[
 \ell_j^\gamma(a)-\ell_j^{\rm ref}(a)=2\pi i\,m_j(a).
\]
On each source-parameter subarc away from the indicated cuts, m_j is an integer constant. It may have jumps at the ORIGINAL cut and at the new cut endpoint; it is not replaced by a single arbitrary whole-wall integer. Define for each phase
\[
 I_{j,\pm}^{\rm ref}=\int_{\Gamma_j}\Phi_\pm^{\rm ref}f_{\pm,j},\quad
 M_{j,\pm}^{\gamma}=\int_{\Gamma_j}m_j(a)J(t_a)f_{\pm,j}(a)\,ds_a,\quad
 B_\pm=\int_{\Gamma_j}J(t_a)f_{\pm,j}(a)\,ds_a=-H_\pm .
\tag{7.1}
\]
The two B values agree for the two ORIGINAL walls, but neither the densities nor the M arc corrections agree in general. Directly from the logarithm coefficient,
\[
 I_{j,\pm}^{\gamma}=I_{j,\pm}^{\rm ref}-\frac i2 M_{j,\pm}^\gamma.
\tag{7.2}
\]
Consequently the complete version of (4.3) in original references is
\[
 I_{-,\pm}^{\rm ref}-I_{+,\pm}^{\rm ref}
 =-\frac i2{\cal C}_{\gamma,\pm}
   +\frac i2(M_{-,\pm}^\gamma-M_{+,\pm}^\gamma).
\tag{7.3}
\]
At an actual inner zero with the true additional total-log integer n relative to this inner reference,
\[
 p_\pm=I_{-,\pm}^{\rm ref}-\frac{in}{2}B_\pm,
\]
so the outer fixed reference, continued to (b,w) on its specified ie chart, satisfies
\[
 \boxed{\quad
 U_{+,\pm}^{\rm ref}(b,w)
 =-\frac i2\left[
 {\cal C}_{\gamma,\pm}-M_{-,\pm}^{\gamma}
       +M_{+,\pm}^{\gamma}+nB_\pm\right].\quad}
\tag{7.4}
\]
This same n is used in both phases. The U_+ on the left means the OUTER reference field, not the physical zero interior branch; the subscript +/- after the comma denotes phase. Equation (7.4) is read initially with w outside the outer source, where the slit construction is paid. It matches the original two-wall characteristic references and their K_tr/arc correction, not a freely renormalized connector.

Changing only gamma while keeping original references fixed changes C_gamma by exactly the difference of the two M changes, as follows by subtracting (7.3). Changing a source cut changes its full reference and the corresponding M together. Changing a full field log reference by 2pi i m changes the arriving integer to n-m. In all cases the ACTUAL full source value and R stay fixed. Nonclosed root paths are not declared returned by this bookkeeping.

For a fixed family of simple cuts on compact subarcs, the finite integers m_j and all source integrals M obey the same square-root exponential upper bounds. An actual sequence with large n still contains nB in (7.4). Thus the sharper complete cut formula confirms, rather than repairs, the failed tail inference in section 3. No endpoint, regular remainder or whole-wall term has been absorbed.
