Run_id: 20261221T161835Z_580201e76ac7. Statement: In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Write $\Phi=-\Im\operatorname{tr} V$. Prove Theorem U in the final chapters U1–U12, including all the preliminary proofs from the distinct N and V geometry, Z and the other sections that are actually used. The aperture argument features a new reference layer, its own interior doublet, and the different sequence of large envelopes of U2. In particular the triple from F through N is not to be asserted for the new domains. Verify each limit for the actual two fields, full pressures, interior room and original unit incidence. Here (NC1) for the graph means the bounded holomorphic extension under the (S1) bounds as in V. No exact equality in the open face, no limit geometry within the class and no CB counterexample is asserted.
# An internal doublet, all seam grades and full pressure approximation

## U1. Statement

**Theorem U.** There is a sequence of finite legal one-seam mirror pairs $A_j,MA_j$ in model units, using the same unit pure incident wave $e^{iz}$, with the following simultaneous properties. We use $\Sigma_j$ for the exposed open face of the connected chamber $Q_j$ inside the negative half of the envelope $O_j$, $Z_j$ for the actual Dirichlet exterior field of $O_j$ and $g_j$ for the pair of real pressures of $Z_j$ into the exterior. The notation $j$ is now a sequence index, not the quadrature index.

1. The materials and chambers are topological balls, $JA_j=A_j$, there is no hidden common fluid and $|A_j\triangle MA_j|$ is bounded below by a positive constant. All the geometry lies in one bounded set. The envelopes converge smoothly on their parameterized faces to a fixed one-seam envelope, keeping the same circular seam and the first six graph coefficients. Each open exposed face is real analytic without a rotational open patch. The positive graph has the bounded holomorphic extension in (NC1) with parameters allowed to depend on $j$.
2. The complete Dirichlet levels on $Q_j$ satisfy
$$
                    \lambda_1<1=\lambda_2=\lambda_3<\lambda_4 ,
$$
with uniform adjacent gaps. Both eigenfunctions at one are even under $J$. There is a real basis $v_{1j},v_{2j}$ of this **actual** doublet such that, with the common direction of differentiation from $Q_j$ into the exterior, the discrepancy
$$
           f_j=\partial_{\nu_{Q_j}}(v_{1j},v_{2j})|_{\Sigma_j}-g_j   \tag{U.1}
$$
extends smoothly to the closed face and vanishes with **every derivative** at every point of the circle. The exterior has no logarithms at any degree there, and the two independent real leading directions of the actual $g_j$ have a uniform nonzero margin on two fixed arcs.
3. For every fixed $s\ge0$ integer,
$$
                           \|f_j\|_{C^s(\bar\Sigma_j)}\longrightarrow0 .
                                                                    \tag{U.2}
$$
The norms may use the smoothly converging face charts. The construction retains a collar of positive depth at the exposed face in smooth collar charts, including the quadrant chart at the seam. The two-dimensional resonant region is wholly internal to the negative half of the housing. The limit of the chambers in the volume and Dirichlet compactness sense below is a fixed layer and a separated smooth internal room. No shrinking radius of the circular seam or shrinking thickness of the exposed layer is required.
4. In particular the actual full Robin loss tends to zero for any family of impedances in the question with a common strictly positive coercivity constant on the imaginary parts. The full far fields of the two physical materials tend to one another. Their actual interior fields have unbounded energy in the sense detailed at the end of the proof.

The assertions in (U.1) and (U.2) apply to the same basis on the same chamber and to its own physical $Z_j$. The radiating exterior solutions are never chosen from auxiliary incident data. The cost of the construction includes degeneration of the interior passages and unbounded modal normalization. No exact zero of the remaining smooth open-face discrepancy is asserted.

Use the rim chapters F through N and V, the analytic extension estimates of S and the fixed-collar transfer proof Z2–Z6 of [ports-body.md](../cr-20261221/ports-body.md). We give the changes, including the true simultaneous approximation needed to keep the seam equations solvable. The housing and the spectral placement here are different from those in Z1 and F2.


In addition prove Theorem SN on signed analytic finite-grade controls. AS2 and AS3 of the fixed-strip proof are included for the estimates utilized. In those estimates B2 refers to the angular norm defined just before AS2. $\Theta_d$ denotes the complex strip $|\Im\theta|<d$ modulo $2\pi$. Theorem SN makes its own approximation after U9. No assertion here of analytic signed geometry on a single all-orders solution, of the other conclusions of AS, or about necessary regularity from a hypothetical match. Mentions of further edge results B, M and N on that latter issue are context only and are not required for SN.
# Analytic signed changes for the true pressure equations

## ST1. Result and issue with radial scale

Use the notation of E, the outer chapters F through N and U, and the constant-strip estimates of AS2–AS3. We keep the complete isolated doublet and the actual same-plane exterior of U. The new problem here is to permit **only a single jointly real analytic signed graph through the edge**, in a neighborhood of the full circle. The two signed arms cannot be independently patched or assigned different flat functions there. This is the regularity forced in a hypothetical match by B, M and N of the edge chapters under their hypotheses.

**Theorem SN.** At every sufficiently high fixed even grade $m$ the actual finite-grade solutions (U.12) of U9, with their strict low pivot conditions, can be approximated by solutions of the **same entire angular equations** $\mathcal F_m=0$ with a real analytic signed wall near the circle and a real analytic connected open positive arm. The fixed first six coefficients, the spectral and framing assertions and the strict real costs in U9 can be retained. The approximation can be as close as prescribed in any fixed finite smooth norms of the graph and frame, with convergence of the true pressures in any requested order $s$ for which U9 uses this grade. One may keep the nonrotation witness on the open positive arm. In particular one can take a sequence with $m\to\infty$ and errors as in (U.2), with analytic signed graphs on each member. This assertion concerns exact angular equations at **finite** radial grade on each member.

The proof gives a local linear response construction which is also applicable apart from this sequence. At a fixed grade the loss in angular frequency of the real graph norms is polynomial. On a small signed complex disk in a fixed chart the loss can be kept below the exponential supplied by a fixed angular strip. In contrast, using analytic versions of profiles of width $|n|^{-D}$ at angular frequency $n$ and continuing those particular profiles to a fixed complex disk could cost vastly more. We match their **responses**, not the profiles. This distinction is needed even with no requirement on the radius as the grade increases.

This chapter supplies the signed chart and the principal table estimate. SK constructs decaying singular tests. SR shows how to replace angular modes of the table by actual analytic shapes. The last chapter SN implements the nonlinear corrections. The statements are local on the real physical geometry, with all ports, retunings and normalization factors of a fixed real member allowed in the constants.


Prove in addition HS, HP and Theorem HN below on a single fixed analytic signed seed from SN with the full isolated doublet and no odd kernel. References to FR2 in the last chapters require only fixed angular continuation estimates in the translated collar, as also proved by AS2 and HS3 here. HL4 is included just for the proof of the exponential real-interval estimate from the contour estimate. In LM and BL only the low triangular algebra and the indicated fixed log coefficients are needed, not a nonlinear infinite correction. Check the singular and regular expansions with all logarithms including the global and retuning terms, separation of real and complex readings, normalized high-degree estimates, and nonlinear correction on the actual physical geometry. This has only growing finite angular bandwidth and an unchanged block of lower readings, with no simultaneous infinite prescription or claim of an exact match.
# Nonlinear pressure blocks on one actual envelope

## HN1. Result

Use HP in the actual physical pressure parameter $q$. Fix a signed real analytic member of the finite construction SN with the low data in HS. Its true exterior experiment, the chamber doublet, the three buried spectral adjustments and the two interior frame tests are fixed in advance. Take $1/2<\sigma<1$, $\delta=M^{-\sigma}$, and $K=\lfloor M^\varepsilon\rfloor$ as in HP. For an even $n$, let the reading be the $K+1$ real even Fourier coefficients of each component of the actual pressure coefficient multiplying
$$
                             q^{n-1}(\log q)^0 .
$$
Use the same sign, scaling and conormal direction on the actual exterior and chamber readings. The choice includes the original physical conormal after the fixed scaling. No higher-log term is combined with the reading. The fields themselves include all powers and logs.

**Theorem HN.** A constant $A_*>0$ can be chosen so that for every sufficiently large even $M$ one can change the buried wall of this same fixed member, keeping its entire envelope and its prescribed plane unchanged, to satisfy simultaneously the following exact conditions.

* For all even $2\le n<A_* M/\log M$ the indicated chamber readings are unchanged from the fixed member.
* For all even $A_* M/\log M\le n\le M$ the indicated chamber readings agree with the readings of the **actual exterior**.
* The complete doublet, the frame tests and the neighboring spectral gaps persist. The far three real retunings and the wall changes cost at most $C_a e^{-cM}$ in every fixed smooth order $a$. Outside the retuning supports the changed wall is supported within $\delta/2<s<2\delta$ as in HS. In particular the signed analytic boxes of FR of radius $R=c_0\delta$ are unchanged, and $M R\to\infty$.

In the second item one may instead prescribe arbitrary real readings of size at most $C_0^n n^{n/2}$ at each listed grade, for a fixed $C_0$, with adjusted constants. The result is not by successive changes to the preceding member. Each new room is made directly from the one fixed seed. The unchanged readings at low grades need not agree with the exterior except at grades where this is known at the seed. The theorem does not give vanishing pressure discrepancy jets through $M$.


Prove in addition HE for the moving positive analytic arm of the same signed seed, including the full two-sided actual logarithmic rows stated there, the inverse cost, tail corrections in the nonlinear ball and preservation of the specified finite readings. No claim involving the angular frequencies beyond the indicated band or exact infinite pressure matching is made.
# A coupled exterior and chamber block with analytic open faces

## HE1. Moving the actual envelope

Use HS, HP and HN. Fix an SN member with its signed analytic graph at the whole circle and analytic connected open exposed face. Use the actual plane $e^{iz_{\rm phys}}$ at unit frequency, the prescribed symmetries, the true complete isolated chamber pair with no additional modes at one, the three buried spectral controls and the interior frame tests. Use the nondegenerate leading $c,\omega$ of HS for the chamber and also for the exterior. The two leading data agree at the seed and the regular polynomials are ordinary through eight. Higher true exterior logs are allowed.

On the exposed wall $\Sigma$ use the physical dimensionless ray parameter $q=a$ of the second ray of the exterior quadrant, also the second ray of the chamber, with the unit fixed as in F1. All readings use the two actual conormal components in the **same** direction and the same physical scaling. The notation $[q^j(\log q)^k]$ means the coefficient in that variable in the full power-log expansion. Write $P_E$ for the exterior pressure and $P_Q$ for the pressure of the retuned frame. For an even grade $n$ consider
$$
 \begin{array}{ll}
   d_n=[q^{n-1}(\log q)^0](P_Q-P_E), & n=2,4,6,\ldots,\\[2pt]
   e_n=[q^{n+3}\log q]P_E, & n=6,10,14,\ldots,\\[2pt]
   e_2=[q]P_E .
 \end{array}                                                     \tag{HE.1}
$$
The first family uses every even grade and the second uses the indicated parity. The single $e_2$ is a pair. The notation $[q]$ means log degree zero.

**Theorem HE.** Fix $3/4<\sigma<1$. For some $\varepsilon>0$ and all sufficiently large even $M$ put
$$
                \delta=M^{-\sigma},\qquad K=\lfloor M^\varepsilon\rfloor.
$$
Use all even Fourier coefficients through frequency $K$ of each of the two real components in (HE.1) at grades through $M$. There is a finite-dimensional chart of actual coupled wall directions with the following properties.

1. Normalize each reading by $\delta^{n-1}/n$. The real derivative onto the whole normalized list has a right inverse with cost at most $C_a M^{C_a} C^M$ in every fixed real order $a$, with common exponential base. The normalized nonlinear image about the seed contains a ball of radius $e^{-A M}$ in the increments. The movements retain an analytic open positive wall and signed analyticity in a collar of radius $c\delta$.
2. Consequently, for a sufficiently large fixed $A_*$ all the specified readings at $A_*M/\log M\le n\le M$ can be set **exactly to zero**, keeping all specified readings at $n<A_*M/\log M$ equal to the seed values. The cost can be bounded by $C_a e^{-cM}$ in each fixed real wall order, preserving the isolation of the whole pair, its frame conditions and all physical material requirements. The signed wall jets through $M+6$ are unchanged. The positive chart can be kept uniformly analytic on compact parts of the open face and on a fixed small sector of half-width greater than $\pi/2$ at the edge with a fixed angular strip, with its uniform cubic bound there. The incident wave is never changed.

If a low exterior log was already nonzero and its reading lies in the retained prefix, this operation retains that failure. The new result permits moving the **exterior log coefficients themselves** with the chamber readings. It does not make an arbitrary fixed seed one with all low failures removed. In particular the physical meanings of $e_n$ at higher orders must not be confused with highest independent first obstructions if earlier logs are present. They are the indicated actual log coefficients even in that case. As in HN, all other angular readings, the lower prefix, and the nonlinear iteration remain separate issues.


In addition prove HT, HW/HJ/HQ, HD/HI/HV, HX/HY and HZ of the annexes. In particular check the physical two-phase separation, moving inverse, losses of radius, repeated nonlinear payment and exact retention assertions, including all low-grade input hypotheses in HT and HZ. The claimed conclusion is the extension on real finite signed members of the stated pressure and logarithmic blocks; no infinite equality or uniform low-grade prefix is asserted.
# A growing list of nonlinear blocks on the same material

## HD1. Multi-scale conclusion

Use the geometry, frame, true plane, full doublet and analytic signed start of HE. As in HW it can and will be chosen with the two leading pairs close, after fixed real nonsingular normalizations, to $(1,\cos\theta)$ in $C^3$. Thus in particular
$$
                  (\omega')^2-\omega\omega''\ge c>0,
              \qquad (\omega')^2+\omega^2\ge c>0.
                                                               \tag{HD.1}
$$
Only an open condition is needed. To obtain it, F3 in U2 gives the initial normalized exterior direction with convergence in each fixed angular order by the azimuthal expansion there. U2 uses $O(b)$ starting error in each prescribed finite angular norm and the low norms of the M3 corrections can be made small by decreasing $b$ before the selection. Include the needed fixed $C^3$ direction norm in the protected orders in N5 and U9, using their local extraction continuity. Finally use SN at sufficiently high fixed grade with that finite tolerance. The leading pairs then agree after the fixed sign conversion. The inequalities follow since $\omega=-\sin\theta$ for the limiting pair and a constant invertible real change multiplies $\omega$ by its nonzero determinant. We give an actual sequence of nonlinear corrections for **each** large final grade $M$. In this result we do not require exact preservation of the low prefix. We make its movement exponentially small at a rate which suffices for HT.

**Theorem HD.** Fix $3/4<\sigma<1$ and use even $M$. There exists a fixed $\beta<1$, $\beta>\sigma$, for which the following holds. Put
$$
             J=2\lceil M^\beta/2\rceil,\quad
             K=\lceil M^\sigma\log M\rceil,\quad
             \delta=M^{-\sigma}.
$$
For every sufficiently large $M$ start with the same fixed member and use a finite succession of real changes to both faces and exact retunings. One can realize all of (i)–(iv).

(i) The final actual readings $d_n$ and $e_n$ of (HE.1) vanish in every cosine mode through $K$ on both components for their respective lists of indices in $[J,M]$. Already at each completed step they vanish throughout the part of this block reached by then. The number of successive enlargements can tend to infinity with $M$.

(ii) For a fixed $c_0>0$ put $R=c_0\delta$. At $2\le n<J$ the change from the original physical readings satisfies
$$
          R^n\|\Delta d_n\|_{L^2}
                  + R^{n+4}\|\Delta e_n\|_{L^2}
                                 \le C e^{-c J}
                                                               \tag{HD.2}
$$
where the absent tests are omitted. This low estimate uses the full angular functions.

(iii) The sum of all real movements along this sequence, in each fixed smooth order, is at most $C_a e^{-c J}$. One can preserve the analytic positive margins and obtain a fixed angular strip in the real collar on both sides as in HQ3. In a signed disk of radius $R$ the analytic cubic bound holds with a fixed constant on that angular strip. The jets of the wall through $J+6$ do not change. The frame and spectral requirements and all physical conditions of HE hold.

(iv) The resulting $M,K,R$ meet
$$
                MR^2\to0,\qquad KR\to\infty .
$$
The error of (HD.2) is below the tolerance of (HT.3) with $S=K$ for large $M$. Thus any use of the criterion of HT with this tolerance still requires the **initial** readings below $J$. The construction makes no such claim about this initial prefix.

The enlargement of one block to the next will require changing the radius by a large fixed factor. This limits how small $\beta$ can be, even though it is strictly below one, and the constants of the initial member cannot be varied without checking the estimates. The result does not select a signed analytic start paying the remaining prefix.



# The first paid grade below the reciprocal signed radius

## HX1. The refinement

There is a useful improvement of HD when $\sigma$ is chosen near one. In HD the first grade $J$ is greater than the angular frequency cutoff. We now take $J$ much smaller and obtain
$$
                         JR\longrightarrow 0,\qquad
                         KR\longrightarrow\infty .
                                                               \tag{HX.1}
$$
In particular this enlarged block starts below the reciprocal signed radius of the final construction.

**Theorem HX.** On the same fixed signed analytic member as HD, there are constants $7/8<\sigma_*<1$ and $C_0>0$ with the following property. Fix $\sigma_*<\sigma<1$. For $M$ even going to infinity take any sequence $l_M\to\infty$ with $l_M=o(\log M)$. Use
$$
   \delta=M^{-\sigma},\qquad
   K=\lceil M^\sigma l_M\rceil,\qquad
   J=2\left\lceil\frac{C_0 K}{2\log M}\right\rceil .
                                                               \tag{HX.2}
$$
Conclusions (i)–(iv) of HD hold with these choices and (HX.1), with the following strengthening. The movement bound (HD.2) and the real movement estimates in (iii) hold with $e^{-3K}$ in place of $e^{-cJ}$. The same analytic margins and physical conditions hold.

There are two changes to the proof. Start at an upper grade of order $K$, paying its whole inverse with the unusually small initial high coefficients on the fixed signed member. For the next steps the preceding achieved upper grade supplies the cost again. Separate the angular estimate on the contour from the angular estimate for real interpolation. The latter needs a fixed strip, while the former can be computed on a strip of width comparable to $J/K$. This is how to avoid an $e^{C K}$ loss in estimating a contour tail beginning at grade comparable to $J$.



# Simultaneous exact retention of the earlier pressure tests

## HY1. A graded angular cutoff

In HX one can retain exactly, including in the nonlinear corrections, almost the whole earlier projected list. The only discarded frequencies are at the low end of the **radial** grades and high end of the angular indices.

**Theorem HY.** Fix $0<\tau<1/16$. For $\sigma$ sufficiently close to one, depending on $\tau$ and the member, the conclusions of HX hold with the following additional condition at every completed step. Put
$$
             B=M^{\sigma-\tau},\qquad
             K_n=\min(K,\lfloor B\sqrt n\rfloor).
                                                               \tag{HY.1}
$$
At every earlier grade $2\le n<J$, all the readings of (HE.1) in angular modes through $K_n$ are **exactly equal** to their initial values. This includes $e_2$. In particular the full cutoff $K$ applies except possibly at
$$
                            n<(K/B)^2=O(M^{2\tau}l_M^2).
$$
The movement estimate of HX also applies to the unretained angular tail. The constants and the lower threshold for $M$ in HX can be increased for this conclusion.

We prove the additional rank and uniformity statements required by the earlier rows. The enlargement of the list uses no new hypothesis about the values of those rows. We still use the genuine pretuned member as in HE, with (HD.1) and with the simple zeros of $\omega$ at $0,\pi$ already used in HS6. The latter properties for the normalized pair hold by the same closeness and evenness as in HD1.

Choose the working $\epsilon_0$ smaller than $\tau/8$ throughout HX. Enforce $\sigma$ near one at the end so the choice of $A$ in HX4 still gives $A(1-\sigma)<\epsilon_0/2$. Then in addition to (HX.3) we have for some $\gamma_0>0$ independent of $\sigma$
$$
           h B\log^2 M\le M^{-\gamma_0},
              \qquad B\ge\sqrt M,\qquad K_n=K\quad(n\ge J).
                                                               \tag{HY.2}
$$


Verify HT1a–1c and use HZ2 only under its independent priors in the revised annexes. The initial sector and impedance definitions apply where needed and no uniform bound on the whole initial prefix is claimed.
. Proof:
# theorem thm:extend_bands_actual

## statement
In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. In (1) below $v_j$ solves the Helmholtz equation in $Q$, zero on $I$, $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$, where $\gamma$ is trace there and $C=R+iH$ for bounded real symmetric $L^2$ operators acting by complex linear extension with $H$ strictly positive coercive. Put $V_{ij}=\int_\Sigma g_i\gamma v_j$.


Write $\Phi=-\Im\operatorname{tr} V$. Prove Theorem U in the final chapters U1–U12, including all the preliminary proofs from the distinct N and V geometry, Z and the other sections that are actually used. The aperture argument features a new reference layer, its own interior doublet, and the different sequence of large envelopes of U2. In particular the triple from F through N is not to be asserted for the new domains. Verify each limit for the actual two fields, full pressures, interior room and original unit incidence. Here (NC1) for the graph means the bounded holomorphic extension under the (S1) bounds as in V. No exact equality in the open face, no limit geometry within the class and no CB counterexample is asserted.
# An internal doublet, all seam grades and full pressure approximation

## U1. Statement

**Theorem U.** There is a sequence of finite legal one-seam mirror pairs $A_j,MA_j$ in model units, using the same unit pure incident wave $e^{iz}$, with the following simultaneous properties. We use $\Sigma_j$ for the exposed open face of the connected chamber $Q_j$ inside the negative half of the envelope $O_j$, $Z_j$ for the actual Dirichlet exterior field of $O_j$ and $g_j$ for the pair of real pressures of $Z_j$ into the exterior. The notation $j$ is now a sequence index, not the quadrature index.

1. The materials and chambers are topological balls, $JA_j=A_j$, there is no hidden common fluid and $|A_j\triangle MA_j|$ is bounded below by a positive constant. All the geometry lies in one bounded set. The envelopes converge smoothly on their parameterized faces to a fixed one-seam envelope, keeping the same circular seam and the first six graph coefficients. Each open exposed face is real analytic without a rotational open patch. The positive graph has the bounded holomorphic extension in (NC1) with parameters allowed to depend on $j$.
2. The complete Dirichlet levels on $Q_j$ satisfy
$$
                    \lambda_1<1=\lambda_2=\lambda_3<\lambda_4 ,
$$
with uniform adjacent gaps. Both eigenfunctions at one are even under $J$. There is a real basis $v_{1j},v_{2j}$ of this **actual** doublet such that, with the common direction of differentiation from $Q_j$ into the exterior, the discrepancy
$$
           f_j=\partial_{\nu_{Q_j}}(v_{1j},v_{2j})|_{\Sigma_j}-g_j   \tag{U.1}
$$
extends smoothly to the closed face and vanishes with **every derivative** at every point of the circle. The exterior has no logarithms at any degree there, and the two independent real leading directions of the actual $g_j$ have a uniform nonzero margin on two fixed arcs.
3. For every fixed $s\ge0$ integer,
$$
                           \|f_j\|_{C^s(\bar\Sigma_j)}\longrightarrow0 .
                                                                    \tag{U.2}
$$
The norms may use the smoothly converging face charts. The construction retains a collar of positive depth at the exposed face in smooth collar charts, including the quadrant chart at the seam. The two-dimensional resonant region is wholly internal to the negative half of the housing. The limit of the chambers in the volume and Dirichlet compactness sense below is a fixed layer and a separated smooth internal room. No shrinking radius of the circular seam or shrinking thickness of the exposed layer is required.
4. In particular the actual full Robin loss tends to zero for any family of impedances in the question with a common strictly positive coercivity constant on the imaginary parts. The full far fields of the two physical materials tend to one another. Their actual interior fields have unbounded energy in the sense detailed at the end of the proof.

The assertions in (U.1) and (U.2) apply to the same basis on the same chamber and to its own physical $Z_j$. The radiating exterior solutions are never chosen from auxiliary incident data. The cost of the construction includes degeneration of the interior passages and unbounded modal normalization. No exact zero of the remaining smooth open-face discrepancy is asserted.

Use the rim chapters F through N and V, the analytic extension estimates of S and the fixed-collar transfer proof Z2–Z6 of [ports-body.md](../cr-20261221/ports-body.md). We give the changes, including the true simultaneous approximation needed to keep the seam equations solvable. The housing and the spectral placement here are different from those in Z1 and F2.


In addition prove Theorem SN on signed analytic finite-grade controls. AS2 and AS3 of the fixed-strip proof are included for the estimates utilized. In those estimates B2 refers to the angular norm defined just before AS2. $\Theta_d$ denotes the complex strip $|\Im\theta|<d$ modulo $2\pi$. Theorem SN makes its own approximation after U9. No assertion here of analytic signed geometry on a single all-orders solution, of the other conclusions of AS, or about necessary regularity from a hypothetical match. Mentions of further edge results B, M and N on that latter issue are context only and are not required for SN.
# Analytic signed changes for the true pressure equations

## ST1. Result and issue with radial scale

Use the notation of E, the outer chapters F through N and U, and the constant-strip estimates of AS2–AS3. We keep the complete isolated doublet and the actual same-plane exterior of U. The new problem here is to permit **only a single jointly real analytic signed graph through the edge**, in a neighborhood of the full circle. The two signed arms cannot be independently patched or assigned different flat functions there. This is the regularity forced in a hypothetical match by B, M and N of the edge chapters under their hypotheses.

**Theorem SN.** At every sufficiently high fixed even grade $m$ the actual finite-grade solutions (U.12) of U9, with their strict low pivot conditions, can be approximated by solutions of the **same entire angular equations** $\mathcal F_m=0$ with a real analytic signed wall near the circle and a real analytic connected open positive arm. The fixed first six coefficients, the spectral and framing assertions and the strict real costs in U9 can be retained. The approximation can be as close as prescribed in any fixed finite smooth norms of the graph and frame, with convergence of the true pressures in any requested order $s$ for which U9 uses this grade. One may keep the nonrotation witness on the open positive arm. In particular one can take a sequence with $m\to\infty$ and errors as in (U.2), with analytic signed graphs on each member. This assertion concerns exact angular equations at **finite** radial grade on each member.

The proof gives a local linear response construction which is also applicable apart from this sequence. At a fixed grade the loss in angular frequency of the real graph norms is polynomial. On a small signed complex disk in a fixed chart the loss can be kept below the exponential supplied by a fixed angular strip. In contrast, using analytic versions of profiles of width $|n|^{-D}$ at angular frequency $n$ and continuing those particular profiles to a fixed complex disk could cost vastly more. We match their **responses**, not the profiles. This distinction is needed even with no requirement on the radius as the grade increases.

This chapter supplies the signed chart and the principal table estimate. SK constructs decaying singular tests. SR shows how to replace angular modes of the table by actual analytic shapes. The last chapter SN implements the nonlinear corrections. The statements are local on the real physical geometry, with all ports, retunings and normalization factors of a fixed real member allowed in the constants.


Prove in addition HS, HP and Theorem HN below on a single fixed analytic signed seed from SN with the full isolated doublet and no odd kernel. References to FR2 in the last chapters require only fixed angular continuation estimates in the translated collar, as also proved by AS2 and HS3 here. HL4 is included just for the proof of the exponential real-interval estimate from the contour estimate. In LM and BL only the low triangular algebra and the indicated fixed log coefficients are needed, not a nonlinear infinite correction. Check the singular and regular expansions with all logarithms including the global and retuning terms, separation of real and complex readings, normalized high-degree estimates, and nonlinear correction on the actual physical geometry. This has only growing finite angular bandwidth and an unchanged block of lower readings, with no simultaneous infinite prescription or claim of an exact match.
# Nonlinear pressure blocks on one actual envelope

## HN1. Result

Use HP in the actual physical pressure parameter $q$. Fix a signed real analytic member of the finite construction SN with the low data in HS. Its true exterior experiment, the chamber doublet, the three buried spectral adjustments and the two interior frame tests are fixed in advance. Take $1/2<\sigma<1$, $\delta=M^{-\sigma}$, and $K=\lfloor M^\varepsilon\rfloor$ as in HP. For an even $n$, let the reading be the $K+1$ real even Fourier coefficients of each component of the actual pressure coefficient multiplying
$$
                             q^{n-1}(\log q)^0 .
$$
Use the same sign, scaling and conormal direction on the actual exterior and chamber readings. The choice includes the original physical conormal after the fixed scaling. No higher-log term is combined with the reading. The fields themselves include all powers and logs.

**Theorem HN.** A constant $A_*>0$ can be chosen so that for every sufficiently large even $M$ one can change the buried wall of this same fixed member, keeping its entire envelope and its prescribed plane unchanged, to satisfy simultaneously the following exact conditions.

* For all even $2\le n<A_* M/\log M$ the indicated chamber readings are unchanged from the fixed member.
* For all even $A_* M/\log M\le n\le M$ the indicated chamber readings agree with the readings of the **actual exterior**.
* The complete doublet, the frame tests and the neighboring spectral gaps persist. The far three real retunings and the wall changes cost at most $C_a e^{-cM}$ in every fixed smooth order $a$. Outside the retuning supports the changed wall is supported within $\delta/2<s<2\delta$ as in HS. In particular the signed analytic boxes of FR of radius $R=c_0\delta$ are unchanged, and $M R\to\infty$.

In the second item one may instead prescribe arbitrary real readings of size at most $C_0^n n^{n/2}$ at each listed grade, for a fixed $C_0$, with adjusted constants. The result is not by successive changes to the preceding member. Each new room is made directly from the one fixed seed. The unchanged readings at low grades need not agree with the exterior except at grades where this is known at the seed. The theorem does not give vanishing pressure discrepancy jets through $M$.


Prove in addition HE for the moving positive analytic arm of the same signed seed, including the full two-sided actual logarithmic rows stated there, the inverse cost, tail corrections in the nonlinear ball and preservation of the specified finite readings. No claim involving the angular frequencies beyond the indicated band or exact infinite pressure matching is made.
# A coupled exterior and chamber block with analytic open faces

## HE1. Moving the actual envelope

Use HS, HP and HN. Fix an SN member with its signed analytic graph at the whole circle and analytic connected open exposed face. Use the actual plane $e^{iz_{\rm phys}}$ at unit frequency, the prescribed symmetries, the true complete isolated chamber pair with no additional modes at one, the three buried spectral controls and the interior frame tests. Use the nondegenerate leading $c,\omega$ of HS for the chamber and also for the exterior. The two leading data agree at the seed and the regular polynomials are ordinary through eight. Higher true exterior logs are allowed.

On the exposed wall $\Sigma$ use the physical dimensionless ray parameter $q=a$ of the second ray of the exterior quadrant, also the second ray of the chamber, with the unit fixed as in F1. All readings use the two actual conormal components in the **same** direction and the same physical scaling. The notation $[q^j(\log q)^k]$ means the coefficient in that variable in the full power-log expansion. Write $P_E$ for the exterior pressure and $P_Q$ for the pressure of the retuned frame. For an even grade $n$ consider
$$
 \begin{array}{ll}
   d_n=[q^{n-1}(\log q)^0](P_Q-P_E), & n=2,4,6,\ldots,\\[2pt]
   e_n=[q^{n+3}\log q]P_E, & n=6,10,14,\ldots,\\[2pt]
   e_2=[q]P_E .
 \end{array}                                                     \tag{HE.1}
$$
The first family uses every even grade and the second uses the indicated parity. The single $e_2$ is a pair. The notation $[q]$ means log degree zero.

**Theorem HE.** Fix $3/4<\sigma<1$. For some $\varepsilon>0$ and all sufficiently large even $M$ put
$$
                \delta=M^{-\sigma},\qquad K=\lfloor M^\varepsilon\rfloor.
$$
Use all even Fourier coefficients through frequency $K$ of each of the two real components in (HE.1) at grades through $M$. There is a finite-dimensional chart of actual coupled wall directions with the following properties.

1. Normalize each reading by $\delta^{n-1}/n$. The real derivative onto the whole normalized list has a right inverse with cost at most $C_a M^{C_a} C^M$ in every fixed real order $a$, with common exponential base. The normalized nonlinear image about the seed contains a ball of radius $e^{-A M}$ in the increments. The movements retain an analytic open positive wall and signed analyticity in a collar of radius $c\delta$.
2. Consequently, for a sufficiently large fixed $A_*$ all the specified readings at $A_*M/\log M\le n\le M$ can be set **exactly to zero**, keeping all specified readings at $n<A_*M/\log M$ equal to the seed values. The cost can be bounded by $C_a e^{-cM}$ in each fixed real wall order, preserving the isolation of the whole pair, its frame conditions and all physical material requirements. The signed wall jets through $M+6$ are unchanged. The positive chart can be kept uniformly analytic on compact parts of the open face and on a fixed small sector of half-width greater than $\pi/2$ at the edge with a fixed angular strip, with its uniform cubic bound there. The incident wave is never changed.

If a low exterior log was already nonzero and its reading lies in the retained prefix, this operation retains that failure. The new result permits moving the **exterior log coefficients themselves** with the chamber readings. It does not make an arbitrary fixed seed one with all low failures removed. In particular the physical meanings of $e_n$ at higher orders must not be confused with highest independent first obstructions if earlier logs are present. They are the indicated actual log coefficients even in that case. As in HN, all other angular readings, the lower prefix, and the nonlinear iteration remain separate issues.


In addition prove HT, HW/HJ/HQ, HD/HI/HV, HX/HY and HZ of the annexes. In particular check the physical two-phase separation, moving inverse, losses of radius, repeated nonlinear payment and exact retention assertions, including all low-grade input hypotheses in HT and HZ. The claimed conclusion is the extension on real finite signed members of the stated pressure and logarithmic blocks; no infinite equality or uniform low-grade prefix is asserted.
# A growing list of nonlinear blocks on the same material

## HD1. Multi-scale conclusion

Use the geometry, frame, true plane, full doublet and analytic signed start of HE. As in HW it can and will be chosen with the two leading pairs close, after fixed real nonsingular normalizations, to $(1,\cos\theta)$ in $C^3$. Thus in particular
$$
                  (\omega')^2-\omega\omega''\ge c>0,
              \qquad (\omega')^2+\omega^2\ge c>0.
                                                               \tag{HD.1}
$$
Only an open condition is needed. To obtain it, F3 in U2 gives the initial normalized exterior direction with convergence in each fixed angular order by the azimuthal expansion there. U2 uses $O(b)$ starting error in each prescribed finite angular norm and the low norms of the M3 corrections can be made small by decreasing $b$ before the selection. Include the needed fixed $C^3$ direction norm in the protected orders in N5 and U9, using their local extraction continuity. Finally use SN at sufficiently high fixed grade with that finite tolerance. The leading pairs then agree after the fixed sign conversion. The inequalities follow since $\omega=-\sin\theta$ for the limiting pair and a constant invertible real change multiplies $\omega$ by its nonzero determinant. We give an actual sequence of nonlinear corrections for **each** large final grade $M$. In this result we do not require exact preservation of the low prefix. We make its movement exponentially small at a rate which suffices for HT.

**Theorem HD.** Fix $3/4<\sigma<1$ and use even $M$. There exists a fixed $\beta<1$, $\beta>\sigma$, for which the following holds. Put
$$
             J=2\lceil M^\beta/2\rceil,\quad
             K=\lceil M^\sigma\log M\rceil,\quad
             \delta=M^{-\sigma}.
$$
For every sufficiently large $M$ start with the same fixed member and use a finite succession of real changes to both faces and exact retunings. One can realize all of (i)–(iv).

(i) The final actual readings $d_n$ and $e_n$ of (HE.1) vanish in every cosine mode through $K$ on both components for their respective lists of indices in $[J,M]$. Already at each completed step they vanish throughout the part of this block reached by then. The number of successive enlargements can tend to infinity with $M$.

(ii) For a fixed $c_0>0$ put $R=c_0\delta$. At $2\le n<J$ the change from the original physical readings satisfies
$$
          R^n\|\Delta d_n\|_{L^2}
                  + R^{n+4}\|\Delta e_n\|_{L^2}
                                 \le C e^{-c J}
                                                               \tag{HD.2}
$$
where the absent tests are omitted. This low estimate uses the full angular functions.

(iii) The sum of all real movements along this sequence, in each fixed smooth order, is at most $C_a e^{-c J}$. One can preserve the analytic positive margins and obtain a fixed angular strip in the real collar on both sides as in HQ3. In a signed disk of radius $R$ the analytic cubic bound holds with a fixed constant on that angular strip. The jets of the wall through $J+6$ do not change. The frame and spectral requirements and all physical conditions of HE hold.

(iv) The resulting $M,K,R$ meet
$$
                MR^2\to0,\qquad KR\to\infty .
$$
The error of (HD.2) is below the tolerance of (HT.3) with $S=K$ for large $M$. Thus any use of the criterion of HT with this tolerance still requires the **initial** readings below $J$. The construction makes no such claim about this initial prefix.

The enlargement of one block to the next will require changing the radius by a large fixed factor. This limits how small $\beta$ can be, even though it is strictly below one, and the constants of the initial member cannot be varied without checking the estimates. The result does not select a signed analytic start paying the remaining prefix.



# The first paid grade below the reciprocal signed radius

## HX1. The refinement

There is a useful improvement of HD when $\sigma$ is chosen near one. In HD the first grade $J$ is greater than the angular frequency cutoff. We now take $J$ much smaller and obtain
$$
                         JR\longrightarrow 0,\qquad
                         KR\longrightarrow\infty .
                                                               \tag{HX.1}
$$
In particular this enlarged block starts below the reciprocal signed radius of the final construction.

**Theorem HX.** On the same fixed signed analytic member as HD, there are constants $7/8<\sigma_*<1$ and $C_0>0$ with the following property. Fix $\sigma_*<\sigma<1$. For $M$ even going to infinity take any sequence $l_M\to\infty$ with $l_M=o(\log M)$. Use
$$
   \delta=M^{-\sigma},\qquad
   K=\lceil M^\sigma l_M\rceil,\qquad
   J=2\left\lceil\frac{C_0 K}{2\log M}\right\rceil .
                                                               \tag{HX.2}
$$
Conclusions (i)–(iv) of HD hold with these choices and (HX.1), with the following strengthening. The movement bound (HD.2) and the real movement estimates in (iii) hold with $e^{-3K}$ in place of $e^{-cJ}$. The same analytic margins and physical conditions hold.

There are two changes to the proof. Start at an upper grade of order $K$, paying its whole inverse with the unusually small initial high coefficients on the fixed signed member. For the next steps the preceding achieved upper grade supplies the cost again. Separate the angular estimate on the contour from the angular estimate for real interpolation. The latter needs a fixed strip, while the former can be computed on a strip of width comparable to $J/K$. This is how to avoid an $e^{C K}$ loss in estimating a contour tail beginning at grade comparable to $J$.



# Simultaneous exact retention of the earlier pressure tests

## HY1. A graded angular cutoff

In HX one can retain exactly, including in the nonlinear corrections, almost the whole earlier projected list. The only discarded frequencies are at the low end of the **radial** grades and high end of the angular indices.

**Theorem HY.** Fix $0<\tau<1/16$. For $\sigma$ sufficiently close to one, depending on $\tau$ and the member, the conclusions of HX hold with the following additional condition at every completed step. Put
$$
             B=M^{\sigma-\tau},\qquad
             K_n=\min(K,\lfloor B\sqrt n\rfloor).
                                                               \tag{HY.1}
$$
At every earlier grade $2\le n<J$, all the readings of (HE.1) in angular modes through $K_n$ are **exactly equal** to their initial values. This includes $e_2$. In particular the full cutoff $K$ applies except possibly at
$$
                            n<(K/B)^2=O(M^{2\tau}l_M^2).
$$
The movement estimate of HX also applies to the unretained angular tail. The constants and the lower threshold for $M$ in HX can be increased for this conclusion.

We prove the additional rank and uniformity statements required by the earlier rows. The enlargement of the list uses no new hypothesis about the values of those rows. We still use the genuine pretuned member as in HE, with (HD.1) and with the simple zeros of $\omega$ at $0,\pi$ already used in HS6. The latter properties for the normalized pair hold by the same closeness and evenness as in HD1.

Choose the working $\epsilon_0$ smaller than $\tau/8$ throughout HX. Enforce $\sigma$ near one at the end so the choice of $A$ in HX4 still gives $A(1-\sigma)<\epsilon_0/2$. Then in addition to (HX.3) we have for some $\gamma_0>0$ independent of $\sigma$
$$
           h B\log^2 M\le M^{-\gamma_0},
              \qquad B\ge\sqrt M,\qquad K_n=K\quad(n\ge J).
                                                               \tag{HY.2}
$$


Verify HT1a–1c and use HZ2 only under its independent priors in the revised annexes. The initial sector and impedance definitions apply where needed and no uniform bound on the whole initial prefix is claimed.

## proof
## Explicit common definitions for the sector and the true moving impedance

Throughout the analytic construction (S1) means that in the **positive** coordinate
$$
 0<|u|<r_0,\quad |\arg u|<\pi/2+\epsilon_0,\quad
               |\Im\theta|<c\sqrt{|u|},\qquad |H(u,\theta)|\le C|u|^2 .
 \tag{S1}
$$
All constants are positive, fixed for the chosen envelope. They can depend on that selection. The infinite series in S and V uses a common smaller domain once the initial analytic charts are fixed. Both the coordinate perturbation and graph there are of second order with a bounded second-order norm. To check reversion in V3, take strictly smaller angular and sector constants and small $r_0$. For a target $u$ the disk of radius $\delta|u|$ around it, with sufficiently small fixed $\delta>0$, stays in the original sector and retains the angular strip for that target since $|u'|\ge(1-\delta)|u|$. Cauchy on a smaller disk bounds the derivative of the perturbation by $C'|u|$. Thus a map $u'\mapsto u'+O((u')^2)$ can be inverted by contraction in that disk with holomorphic dependence and inverse $u+O(u^2)$. Fixed linear changes of units merely change the constants. In the rotational reference graph parameterization the angle is unchanged. The reverted graph still has the quadratic bound on this smaller domain. In particular at real angles $\Re u>D|u|^2$ lies inside for sufficiently large $D$, giving exactly the wall-disk requirement called (NC1) here. This does not assert that arbitrary deformed smooth graphs retain these complex estimates.

Here and in all four-power experiments use a real smooth cutoff $\chi$ equal to one near zero and vanishing outside the common small arclength collar of $\Sigma$ in MV4, with $s$ the actual intrinsic distance to the rim on the current face. In the actual surface measure set
$$
 \begin{split}
 (\alpha_p)&=(34,35,38,44)/128,\qquad
 (i(p))=(1,2,1,2),\qquad (\zeta_p)=(1,1,i,i),\\
 a_p&=\chi(s)s^{\alpha_p},\quad (f\otimes g)w=f\int_\Sigma gw\,dS,\\
 S_p&=a_p\otimes g_{i(p)}+g_{i(p)}\otimes a_p,\qquad
 C=i\,{\rm Id}+\epsilon\sum_{p=1}^4\zeta_p S_p .
 \end{split}                                                       \tag{5}
$$
Always take $g_1,g_2$ from the real and imaginary parts of the **new** true exterior conormal. The phase coordinates for the interior tests do not change these data. Choose
$\epsilon=[16(1+\sum_p\|a_p(0)\|_2\|g_{i(p)}(0)\|_2)]^{-1}$
once on the reference face, or a smaller fixed positive constant. For a motion of the buried face alone nothing changes here.

To detail the argument of MV4, write $P_u$ for the face map and $J_u$ for its area ratio. The isometry back to the old $L^2$ space sends $f$ to $J_u^{1/2} f\circ P_u$, conjugating each tensor into the tensor of the transported factors, by change of variables and reality of $J_u$. For $\delta=a^{-6}\|u\|_{C^2}=o(1)$, MV4 gives $J_u=1+O(\delta)$, and the true pressure estimate there gives $O(\delta)$ in $L^2$ for the change of either transported component. For distances where either cutoff is active the ratio of distances is $1+O(\delta)$ by metric comparison. Thus the change of the power factor including cutoff is bounded by $C\delta s^{\alpha_p}$ in old coordinates by the ordinary mean value estimate for the smooth cutoff and for $(1+x)^{\alpha_p}$ near zero. These bounds are square integrable since $2\alpha_p>-1$ and the reference area density in collar coordinates is bounded. They persist with the half-density factor. Each $S_p$ has norm at most twice the product of the two factor norms. Subtracting the transported tensors one factor at a time gives an operator norm change $O(\delta)$ and a uniform bound. In particular the sum of factor norm products on new faces is at most the reference sum plus one for late members, so $H=\Im C$ in real symmetric components is at least $\mathrm{Id}/2$ throughout. In a form pulled back without half-densities there are just the extra bounded multiplications by $J_u^{1/2}=1+O(\delta)$ on the two entries. The trace bounds in MV4 therefore give an $O(\delta)$ change of this term in the scaled form, with the same uniform bounds and coercivity in MV5. These are the specific impedance properties used there; there is no implication of continuity for an arbitrary family of coercive operators.


# True exterior edge coefficients in the reflected circular geometry

All assertions here concern a single local geometry in the model units $k=1$, $d=e_z$. The exterior of the auxiliary union is denoted by $E$. Its boundary is Dirichlet. Its physical total field $Z$ has incident $e^{iz}$ and outgoing scattered part. The reflection $M$ changes $x$ to $-x$ and preserves $E$ and the incidence. Uniqueness gives $Z\circ M=Z$. Only this symmetry, the field equation, $H^1$ locally up to the boundary and the two Dirichlet traces enter the local expansion. Its free coefficients must be read from the specified physical $Z$.

## Theorem E

Use $z+iy=\rho e^{i\theta}$, $b>0$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. Near the entire circle $u=a=0$ suppose
$$
 E=\{a>h(u,\theta),\ u>h(a,\theta)\},
 \qquad h(0,\theta)=h_u(0,\theta)=0.
$$
The two faces are obtained by taking equality in one inequality at a time. Only nonnegative arguments of $h$ on the faces are needed. Use any smooth extension across argument zero when writing the inequalities. Let $h$ be smooth. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad \xi=t+ix=r e^{i\varphi},\qquad
 L(t)=1+(b+t)^{-2}(\partial_\theta^2+1/4).
$$
Use the branch about the positive real axis. The positive-$x$ face is $\xi=e^{i\pi/4}(u-ih(u,\theta))$. On the negative face $\Sigma$ use the reflected expression. In these coordinates
$$
 (\partial_t^2+\partial_x^2+L(t))W=0.                         \tag{E1}
$$
Indeed $\partial_\rho^2+\rho^{-1}\partial_\rho$ conjugates to $\partial_t^2+1/(4\rho^2)$. This retains both circular curvature and all azimuthal modes.

For each integer $N\ge 1$ the actual field admits a finite expansion
$$
 W=\sum_{m=2}^N r^m P_m(\varphi,\theta,\log r)
       +O_{\rm ann}(r^{N+1/2}).                              \tag{E2}
$$
Here $P_m$ is even in $\varphi$, smooth in both angles up to and a little beyond the two limiting sides, polynomial in its last variable and complex valued. The remainder estimate holds for every fixed finite number of applications of $r\partial_r,\partial_\varphi,\partial_\theta$, on the true closed sector at positive radii, uniformly around the circle. The only possible new free amplitudes are one complex smooth periodic function at each
$$
 m=2,6,10,\ldots.
$$
Given all lower orders, the freedom at $m$ adds $c_m(\theta) r^m\cos(m\varphi)$ locally. Fix the other terms at such $m$ by setting their coefficient at $\varphi=0$, log degree zero, equal to zero. This is a normalization of local particular solutions. The physical choice of $c_m$ is unique.

Until the first nonzero obstruction all terms can be taken as ordinary homogeneous polynomials in $(t,x)$. The following algorithm includes the order of the first obstruction. Write $D_l$ for the known polynomial at degree $l$, with $D_0=D_1=0$. Set $L_j=[t^j]L(t)$. Form the unique even polynomial $D_m^*$ of degree $m$, zero at $x=0$, satisfying
$$
 \Delta_{t,x}D_m^*=-\sum_{j+l=m-2}t^j L_j D_l .              \tag{E3}
$$
Use the accumulated trace
$$
 T_m=[u^m]\left(D_m^*+\sum_{l<m}D_l\right)
       \bigg|_{(t,x)=((u+h)/\sqrt2,(u-h)/\sqrt2)}.           \tag{E4}
$$
For $\cos(m\pi/4)\ne0$ set $D_m=D_m^*-(T_m/\cos(m\pi/4))\Re(\xi^m)$. Here $\Re$ acts on the indicated monomial alone. For $m=2\bmod 4$ set $D_m=D_m^*+c_m\Re(\xi^m)$ and include the additional term
$$
 \frac{4T_m}{\pi\sin(m\pi/4)}
 r^m\{\log r\cos(m\varphi)-\varphi\sin(m\varphi)\}.          \tag{E5}
$$
If $T_m=0$, continue the polynomial algorithm. Otherwise higher terms use the logarithmic recurrence below. In particular, through the first such $m$,
$$
 c_m(\theta)=\lim_{t\downarrow0}t^{-m}
 \left(W(0,t,\theta)-\sum_{l<m}D_l(t,0,\theta)
 -\frac{4T_m}{\pi\sin(m\pi/4)}t^m\log t\right).              \tag{E6}
$$
The arguments on $W$ here are $(x,t,\theta)$. Changing the length inside the logarithm affects only the convention for the regular coefficient at and after that order.

Suppose from now on that
$$
 h(u,\theta)=u^3/(4b^2)-\sqrt2\,u^4/(192b^3)
                 +u^5/(120b^2)+O(u^6).                      \tag{E7}
$$
The calculation in the companion sheet on the tenth order shows $T_2=T_6=0$ for *all* $c_2,c_6$. Thus $T_{10}$ is the first possible obstruction. It uses the physical $c_2,c_6$ in (E6), even if those functions vanish at some angles. If $s$ denotes geodesic distance on $\Sigma$ to the circle in a collar, and the angular variable is propagated on its normal geodesics, then the normal derivative $q$ into $E$ has expansion
$$
 q=2c_2 s+\sum_{j=2}^9 q_j(\theta)s^j+
             \frac{40}{\pi}T_{10}s^9\log s
               +O_{\rm ann}(s^{9+1/2}).                     \tag{E8}
$$
In particular $q$ belongs to $L^2$ on the compact face, smooth away from the seam. If $T_{10}\ne0$ as a function, *no* smooth buried wall forming a legal mirror pair in this geometry can give equal far fields. This test concerns every such completion of the fixed exterior. It provides no sufficiency claim at $T_{10}=0$.

## Uniform estimates and dependence

All estimates for a given finite truncation use only finitely many derivatives of the graph, a fixed local tube with $b$ bounded above and away from zero, uniform coordinate bounds and the $H^1$ norm of the field on a slightly larger tube in $E$. Norms for the field and for its expansion coefficients are linear bounds in that $H^1$ norm. They hold uniformly on bounded sets with these controls. One useful low regularity version is as follows.

For integer $j\ge0$, assume the graph has bounded continuous derivatives $\partial_u^i\partial_\theta^l$ for $0\le i\le6$ and $0\le l\le j+18$ with (E7). The two functions $c_2,c_6$ have bounded $H^{j+1}(S^1)$ norms with the preceding linear bound. If after the flattening below the field is an analytic family into $H^1$ and the graphs are analytic into this mixed space, both extracted coefficients are analytic into $H^{j+1}(S^1)$, hence into $C^j$. Analytic dependence means locally real analytic with Banach space parameters. This also works in the scaled variables $T=t/b,X=x/b$ with fixed tube, where the operator has $L(T)=b^2+(1+T)^{-2}(\partial_\theta^2+1/4)$ and the two center coefficients are $b^2c_2,b^6 c_6$. In this form a parameter $b$ can tend to zero provided the scaled equation, graph bounds, (scaled) fixed first five coefficients with their continuous $b=0$ values, and field bounds persist. No physical scattering statement at zero frequency is required.

More generally, for $N\ge6$, graph bounds in $C_u^N C_\theta^{j+2N+6}$ (all the indicated mixed derivatives) give the same conclusions for every extracted coefficient through order $N$. This includes the log degree zero free coefficients even in the presence of lower logarithms. The graph jets beyond order one need not be fixed for this estimate. The analytic dependence requires the $H^1$ pullback in the actual collar chart used below. The remainder estimate at this regularity is in scaled transverse $H^2$ with $H^{j+1}$ angular regularity.

## Proof of the expansion

### Flattening and strip estimates

Set
$$
 u=U+h(A,\theta),\qquad a=A+h(U,\theta),\qquad U,A>0.
$$
This map is a diffeomorphism in a uniform collar. Its transverse Jacobian is the identity plus $O(R)$, $R=(U^2+A^2)^{1/2}$. For example the difference $a-h(u,\theta)$ is $A+O(A^2)$, and the other difference is $U+O(U^2)$. Reflection swaps $U,A$. Set
$$
 ((U+A)+i(U-A))/\sqrt2=R e^{i\psi},\qquad
 w=-\log R,\qquad |\psi|<\pi/4.
$$
Write $\widetilde W$ for the pullback. In these variables the PDE takes the form
$$
 (\partial_w^2+\partial_\psi^2)\widetilde W
       ={\cal E}\widetilde W .                              \tag{E9}
$$
The operator on the right has order at most two in $w,\psi,\theta$, with coefficients $O(e^{-w})$. To see this, multiply the flattened nondivergence equation by $R^2$. Transverse second derivative errors have coefficients $O(R)$ before scaling, mixed and pure $\theta$ coefficients are bounded, and first derivative coefficients are bounded. Each transverse derivative costs $R^{-1}$ in passing to $w,\psi$, while $R^2\Delta_{U,A}=\partial_w^2+\partial_\psi^2$. The coefficient bounds hold also after any fixed number of scaled derivatives in the smooth setting and for $\partial_\theta^l$, $l\le j+2N+4$, in the finite version. A pulled back inhomogeneity in (E1) is multiplied by $R^2$.

Here are details of the initial regularity estimates used in (E9).

1. In the Cartesian variables $U,A,\theta$, use the divergence form obtained by changing variables in (E1) in its weak form. Its principal matrix is uniformly positive, the Jacobian and its inverse are bounded, and all lower terms are bounded. Interior cutoffs can meet both faces because the Dirichlet data are zero. For nested smaller collars one obtains
$$
 \|\partial_\theta^l\widetilde W\|_{H^1}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}.   \tag{E10}
$$
Indeed apply one periodic difference quotient to the equation for the derivative of order $l-1$. The coefficient differences in commutators through order $l$ are bounded, multiplying gradients or values of lower derivatives. For terms already containing a coefficient derivative, a new quotient on the field uses at most order $l-1$ in $H^1$. Test by the new quotient times a squared radial cutoff, conjugating the quotient. Ellipticity and Cauchy's inequality absorb half the localized gradient energy. The remaining $L^2$ norm of that quotient is bounded by the previous $H^1$ norm. Taking weak limits gives (E10), including the zero traces. This uses at most $l+1$ angular derivatives of $h$ and proves (E10) through $l=j+2N+5$ in the finite version. The same estimate holds on small complex parameter balls by taking real parts, since accretivity persists there.

2. The transverse energy in (E10) becomes the integral of the squared $w,\psi$ derivatives in $dw\,d\psi\,d\theta$. Poincaré in $\psi$ supplies the unweighted $L^2$ norm of the field. We use $H^d_\perp H^l_\theta$ on strips of length one in $w$, with $d$ derivatives in $(w,\psi)$, $l$ in $\theta$, and mixed derivatives included. On each strip far enough down the collar,
$$
 \|\widetilde W\|_{H^2_\perp H^l_\theta}
       \le C_l\|\widetilde W\|_{H^1(\text{larger collar})}
       \qquad(0\le l\le j+2N+3) .                           \tag{E11}
$$
For clarity, isolate the divergence operator in the two transverse variables on a strip enlarged by a fixed amount. It is uniformly elliptic with bounded Lipschitz coefficients. Mixed terms, pure angular terms and first order terms are in $L^2$ by step 1 after expanding derivatives. One can obtain the divergence form directly on each strip by writing transverse second derivatives of (E9) in divergence form and transferring first derivatives to the right. For almost every $\theta$ the transverse Dirichlet equation then holds weakly. A local estimate on the strip follows by taking a $w$ difference quotient and testing with the negative backward quotient of the cutoff-squared times that quotient. The source pairs with an $L^2$ function bounded by a constant times the localized gradient of the quotient plus the old $H^1$ norm. The matrix commutator is bounded by its Lipschitz constant times this same expression times the old gradient norm. Absorption bounds $\partial_w\nabla_\perp\widetilde W$, and the equation with nonzero $\partial_\psi^2$ coefficient supplies the last second derivative. Integrate in $\theta$. For $l>0$ repeat on the differentiated equation by induction in $l$, using the just established transverse second derivatives at lower orders in all commutators. At most $l+2$ angular derivatives from step 1 are used. In the smooth case the argument gives all higher transverse derivatives as well. Specifically, differentiate tangentially in $w$, use the same estimate with differentiated source, and solve for derivatives with two or more $\psi$ factors successively from the equation. For the mixed terms it suffices to have lower transverse order with additional angular derivatives, known by induction for every angular order. Use nested strips of fixed enlarged width at each finite step.

These proofs also give the usual constant-coefficient strip estimate used below, with a bound in $H^2_\perp H^l_\theta$ by the $L^2_\perp H^l_\theta$ norms of the solution and source on a larger strip, for zero face traces. In this case a cutoff energy test first controls the transverse $H^1$ norm. All angular derivatives commute. The proof by differentiation works for higher transverse regularity with corresponding source bounds.

### Extraction on the straight strip

Let $v$ be even, zero on the two faces, with finite unweighted strip energy and $L^2$ norm on a half-strip $w>w_0$. Suppose
$$
 (\partial_w^2+\partial_\psi^2)v=F,\qquad
 \|F\|_{L^2_\perp H^l_\theta([w,w+1])}=O(e^{-\delta w})
$$
for $\delta>0$ different from all $\nu=2+4p$, $p=0,1,\ldots$. Then after moving $w_0$ in a fixed amount,
$$
 v=\sum_{\nu<\delta} e^{-\nu w}d_\nu(\theta)\cos(\nu\psi)
                       +O(e^{-\delta w})                     \tag{E12}
$$
in $H^2_\perp H^l_\theta$ on unit strips. We assume the angular regularity through $l$ in the energy bound as obtained above. The coefficient norms are controlled by the source bound and the energy near $w_0$.

Indeed the normalized cosines are the even Dirichlet basis. For frequency $\nu$ take the particular solution
$$
 -\frac1{2\nu}\int_{w_0}^\infty
      e^{-\nu|w-\lambda|} F_\nu(\lambda,\theta)\,d\lambda.
$$
The complementary growing solution is excluded by square integrability. For $\nu<\delta$, extract the multiple of $e^{-\nu w}$ obtained by integrating $e^{\nu\lambda}F_\nu$ all the way to infinity in the past part. Both remaining tails are $O(e^{-\delta w})$ by Cauchy on unit intervals and a convergent geometric sum. For the frequencies above $\delta$ use the operator norm bound $C e^{-\nu_*|w-\lambda|}$ on their joint convolution kernel with $\nu_*=\min\{\nu>\delta\}$. This gives the same remainder bound at once in $L^2_\psi H^l_\theta$. The decaying homogeneous terms have coefficients controlled at an initial section by the $H^1$ strip bound and the particular solution there. The high homogeneous terms therefore decay at least as fast as $e^{-\nu_* w}$ up to an initial shift. Apply the preceding constant-coefficient estimate to the remainder. Higher regularity follows with analogous source bounds. This argument is linear and continuous in the indicated norms.

### Physical rather than flattened coefficients

Write $q_0=\log r$ for the formal log variable in this paragraph. Assume degrees below $m$ have been found. Compute the uncancelled coefficient $F_{m-2}(\varphi,\theta,q_0)$ of degree $m-2$ in the left side of (E1), and the coefficient $G_m(\theta,\log u)$ of degree $m$ in the positive face trace, using all known terms. Reflection gives the same trace coefficient on the other face. We need a polynomial in $q_0$ satisfying
$$
 \{(\partial_{q_0}+m)^2+\partial_\varphi^2\}P_m=-F_{m-2},
 \qquad P_m(\pm\pi/4,\theta,q_0)=-G_m(\theta,q_0).
                                                               \tag{E13}
$$
Indeed on that graph $r/u=1+O(u^2)$ and $\varphi-\pi/4=O(u)$. Subtract the constant-in-$\varphi$ lift of the boundary values. On the orthogonal complement of the possible Dirichlet kernel, start with the highest log coefficient and invert $\partial_\varphi^2+m^2$ with zero boundary values and even symmetry, then proceed downwards. When a kernel is present, the projected equation is instead $(2m\partial_{q_0}+\partial_{q_0}^2)p=f$ on polynomials. For $m>0$ this is surjective with the constant free, as follows by integrating once and triangular inversion of $2m+\partial_{q_0}$. The solutions extend smoothly a little past both endpoints by the ordinary differential equation. In fact their angular factors are analytic in $\varphi$ on a common neighborhood for any fixed finite truncation by induction in (E13). They are finite sums of fixed analytic angular factors times functions of $\theta$ and powers of $q_0$. Choose the free constant initially by the zero center convention above.

If the lower terms are polynomials in $(t,x)$, (E3) is solved by determining successively the $x^2,x^4,\ldots$ coefficients, so the polynomial exists uniquely. The missing even harmonic is a multiple of $\Re(\xi^m)$, with trace coefficient $\cos(m\pi/4)$. The expression inside (E5) including $r^m$ is harmonic by differentiation of $r^\lambda\cos(\lambda\varphi)$ in $\lambda$ at $\lambda=m$. Its trace coefficient is $-(\pi/4)\sin(m\pi/4)$ at the resonant degree. This proves the stated formulas for the particular terms and their signs.

It remains to prove that this construction actually expands $\widetilde W$. For $m=0$ apply (E12) with $\delta=1/2$ to (E9) using (E11). There is no term to extract and the remainder is $O(R^{1/2})$. For $m=1$ the same argument gives $O(R^{3/2})$. Suppose after order $m-1$ the remainder is $O(R^{m-1/2})$ in the strip norms. Subtract the pulled back particular solution $r^mP_m$ in (E13) as well. Call the resulting remainder $v_*$. It still has this last bound. The scaled equation (E9) for $v_*$ has right side
$$
 {\cal E}v_*+O(R^{m+1}(1+|\log R|)^K)
             =O(R^{m+1/2})                                  \tag{E14}
$$
in the source norms, for a finite $K$. The first equality follows by cancellation of the physical equation through degree $m-2$ before pulling back and multiplying by $R^2$. The two traces of $v_*$ coincide and are $O(R^{m+1}(1+|\log R|)^K)$ with their scaled derivatives. Subtract this exact trace extended constantly in $\psi$. The lifted function and its two transverse derivatives have the latter bound, so the new zero-trace equation still has source $O(R^{m+1/2})$.

Apply (E12) at $\delta=m+1/2$. No terms with $\nu<m$ can occur, by the old remainder bound. For $\nu=m$ the extracted term is
$$
 d_m R^m\cos(m\psi)=d_m r^m\cos(m\varphi)+O(R^{m+1}).
$$
Thus we obtain exactly the allowed free term, including its true physical normalization. The lift and this replacement error enter the remainder. This proves the induction. In the smooth setting one can use arbitrary finite orders of strip estimates in this induction, since the indicated smooth source bounds follow from the preceding remainder estimates with two more derivatives. Sobolev embedding on fixed-width strips and the uniform changes of variables yield (E2) in the stated pointwise sense.

For the finite version keep $H^2_\perp H^{l_m}_\theta$ after step $m$, with $l_m=j+2N+1-2m$. The loss of two angular derivatives in (E14) is covered by the preceding bound, starting from (E11). In (E13) the source uses physical terms of degrees at most $m-2$, with two angular derivatives. The trace uses terms through $m-1$, without angular derivatives. Hence the particular solution still has at least $l_m+2$ angular derivatives before (E14). The trace remainders use at most the Taylor polynomial of $h$ through degree $N-1$. Indeed the first nonzero field degree is at least two. Replacing $h$ by that polynomial in the face trace creates an error $O(R^{N+1}(1+|\log R|)^K)$ since the wall derivative of each field term starts at degree at least one up to log factors. The same bound holds under up to two applications of $R\partial_R$, by Taylor's estimate for $h$ and its first two derivatives. This proves all claimed finite bounds. For the center limits, the $H^2_\perp$ bound gives transverse point evaluation on a strip into the indicated angular Sobolev space.

For analytic families, complexify locally in the parameter. The equation in the fixed chart, its zero traces and reflection continue as identities from the real family. The estimates above persist on a sufficiently small ball with uniform coefficient bounds and accretivity. For complex graphs the substitutions for $r/R$, $\log(r/R)$ and $\varphi-\psi$ are interpreted by the local analytic formulas near $1,0,0$ respectively, with the square root of the sum of squares in the complexified real coordinates. The harmonic polynomial convention uses $(\xi^m+(t-ix)^m)/2$. The analytic angular extensions just proved make all finite substitutions valid on a sufficiently small collar. The residual identities persist there, or follow directly by the same chain rules. Thus the extracted coefficients are locally bounded in the stated norms also for complex parameters.

Here is one explicit analytic extraction argument. After the lower degrees and the particular term have been subtracted, project the pullback onto $\cos(m\psi)$ at resonant $m$, multiply by $e^{mw}$ and average over a unit strip going to infinity, dividing by the squared angular basis norm. The averages converge to $d_m$ uniformly on the parameter ball with error $O(e^{-w/2})$ in $H^{l_m}_\theta$. For each fixed strip they are holomorphic into $L^2_\theta$ by the $H^1$ family hypothesis and induction. Their limit is holomorphic into $L^2_\theta$ and locally bounded into $H^{l_m}_\theta$. This gives holomorphy into the latter space too. Indeed apply the one-variable Cauchy estimates along every parameter line to finite Fourier projections, in the stronger norm, then pass to the supremum of the projections. The Taylor coefficients have the same bounds in the stronger norm and are continuous homogeneous polynomials by polarization. The series converges there on each smaller ball. This proves the assertion.

### Pressure and the zero test

On $\Sigma$, one has $\varphi=-\pi/4+O(r)$ and the unit normal into $E$ is the positive angular unit vector up to $O(r)$. In the geodesic collar $r=s+O(s^2)$ and the physical azimuth differs smoothly from its initial value by $O(s)$. Normal differentiation of the factor between $W$ and $Z$ contributes zero times the Dirichlet trace. At leading degree $W=c_2(t^2-x^2)=2c_2ua$ up to higher orders. In (E5) at $m=10$, the normal angular derivative of $\cos(10\varphi)$ has factor $-10\sin(-10\pi/4)=10$ before division by $r$. This proves (E8), including the sign, with the differentiated remainder controlled by (E2).

For equal far fields, Rellich uniqueness gives equality of the two physical totals on the connected exterior $E$ of the union. The restrictions there have zero Dirichlet trace on both open faces and belong locally to $H^1$ up to the edge. By exterior Dirichlet uniqueness they agree there with $Z$. The total for $A$ is smooth up to the complete smooth wall of $A$ by Dirichlet boundary regularity. Its normal derivative along the smooth face $\Sigma$ therefore has a one-sided smooth extension to the edge. This contradicts (E8) at any point with $T_{10}\ne0$, by Taylor's theorem through degree nine in $s$. No continuation of the solution through an entire difference room is used.


# The prescribed five-jet, the actual tenth obstruction and higher triangular terms

Use the coordinates and normalizations of Theorem E. This chapter also gives the elementary geometric checks for the radial trial in part four of the stage question. It keeps the trial separate from any modified exterior.

## Local construction

Take the analytic even comparison field $T/\sqrt b$ independent of $\theta$ with the prescribed Cauchy data (MT, rooms-04, PC11). The local analytic equation is solved by Cauchy–Kowalevski at the noncharacteristic plane $x=0$. Only a finite polynomial calculation is needed here. If $D_n=\sum_j p_{n,j}t^{n-j}x^j$, the recurrence at even $j\ge2$ is
$$
 p_{n,j}=-\frac{(n-j+2)(n-j+1)p_{n,j-2}
             +\sum_{k=0}^{n-j}L_k p_{n-2-k,j-2}}
                     {j(j-1)}.                               \tag{T1}
$$
All odd $j$ are zero and missing lower terms count as zero. For the Cauchy data use
$$
 p_{2,0}=1/2,\qquad p_{4,0}=1/(4b^2)-(1+1/(4b^2))/24
$$
and all others zero. The leading term is $ua$. Substitute $a=u\eta$ and divide by $u^2$. The resulting analytic equation has derivative one in $\eta$ at $(0,0)$ and therefore defines the analytic sheet through the $u$ axis. At trace degree $n$ its new coefficient $h_{n-1}$ has multiplier one from $ua$. For the trace through degree six the successive residuals are
$$
 h_2,\quad h_3-1/(4b^2),\quad h_4+\sqrt2/(192b^3),\quad
 h_5-1/(120b^2),                                              \tag{T2}
$$
each evaluated after setting the earlier residuals to zero. One direct check is to insert
$$
 H_3=1/2,\quad H_4=-1/48,\quad H_5=B_0/30,\qquad
 B_0=b^2,\quad y_0=u/(\sqrt2 b),\quad
 H=h/(\sqrt2 b)=\sum H_i y_0^i.
$$
Then $t/b=y_0+H$, $x/b=y_0-H$. For the comparison field divided by $b^2$ the scaled center coefficients required by the traces at orders $3,4,5$ are $0,1/4-(B_0+1/4)/24,0$ with center coefficient $1/2$ at order two. With these values the order six trace vanishes. This follows by (T1) and is reproduced in the last checks of the script **edge-ten.py**. The triangular multiplier one proves (T2) and determines the five-jet without making any assignment to the actual sixth center coefficient.

## The physical recurrence

From now on take the actual exterior $W=\sqrt{\rho/b}Z$ and write $c=c_2$, $d_6=c_6$. All lower obstructions can be tested without dividing by $c$. Under (E7), at resonant degree $m=2\bmod4$ suppose the lower resonances have been made compatible. Vary the free center coefficient $c_m$ by a smooth complex $C$ at fixed graph, keeping all preceding data fixed. For $n=m+4$ one has the exact variation
$$
 \Delta T_n=
 \sigma\,\frac{m(m-2)(m+6)}{120 b^2(m+1)(m+3)}\,C,
 \qquad \sigma=\sin(m\pi/4).                                  \tag{T3}
$$
These are changes of the local algebraic recurrence. The physical free coefficients themselves are determined by the radiation problem. Equation (T3) describes how that true choice enters the obstruction.

To verify (T3), abbreviate $Y=\partial_\theta^2+1/4$, $L_0=1+b^{-2}Y$, $L_1=-2b^{-3}Y$, $L_2=3b^{-4}Y$. The changes at degrees $m$ and $m+1$ are $C r^m\cos(m\varphi)$ and zero. At degree $m+2$ the change is
$$
 r^{m+2}\left[
       -\frac{L_0 C}{4(m+1)}\cos(m\varphi)
                 +m h_3 C\cos((m+2)\varphi)\right].
$$
Indeed the trace correction of the first harmonic at this degree is $\sigma m h_3 C$, while $\cos((m+2)\pi/4)=-\sigma$. The degree $m+3$ change will have no effect at $m+4$ because $h_2=0$. At degree $m+4$ invert the Laplacian against $-L_0$ times the displayed degree $m+2$ term and $-L_2 t^2$ times the degree $m$ term. For a source at angular frequency $j$ the inverse denominator is $(m+4)^2-j^2$. Only frequencies $m+2,m-2$ contribute to the trace. In $t^2 r^m\cos(m\varphi)$ they have coefficients $1/4,1/4$. The two denominators are $4(m+3)$ and $12(m+1)$, with cosine trace factors $-\sigma,\sigma$. The trace changes from degrees $m,m+2$ are $\sigma m h_5 C$ and $-\sigma m h_3 L_0 C/(4(m+1))$. The sum is
$$
 \sigma m \left[
 h_5 C-\frac{h_3 L_0 C}{2(m+1)(m+3)}
                 +\frac{L_2 C}{24(m+1)(m+3)}\right],
$$
giving (T3) by cancellation of $Y$. In particular $T_2=T_6=0$ for arbitrary $c$ since at $m=2$ the operator vanishes and the lower equations are linear homogeneous. For $m\ge6$ the operator is an invertible scalar. This agrees with PC2 and PC12 of MT, rooms-04. In that notation $\alpha=0$, $d=h_3=1/(4b^2)$, $E=0$, $\mu=h_5=d/30$ and $\lambda_m=(m+1)(m+3)$. The trace multiplier here equals the PC12 multiplier $2b^2d(\lambda_m/15-1)$ times $\sigma m/(4b^2\lambda_m)$. We have computed it directly in the physical harmonic and center convention of (E3)–(E6). Thus at every subsequent resonance it is the **preceding** physical free coefficient that has to take a specified value. Formal solvability from PC12 gives no such equality for the outgoing field.

## Complete formula at degree ten

Use dimensionless functions
$$
 A_0=b^2 c,\qquad L=b^6 d_6,\qquad H_j=(\sqrt2 b)^{j-1}h_j.
$$
For compactness in the next display only put $A=A_0$, $B=B_0$, $K=H_7-2H_6$. Primes are $\theta$ derivatives. We obtain
$$
\begin{aligned}
 32 b^{10} T_{10}
  ={}&A\left(-\frac{143}{51840}+\frac{2881}{15120}B
              -\frac{407}{14175}B^2+\frac{2}{567}B^3\right)\\
    &+A''\left(\frac1{48}-\frac{158}{945}B+\frac4{567}B^2\right)
           +A''''\left(\frac1{405}+\frac2{567}B\right)\\
    &+ A\left(4H_9+\frac{H_6}{18}-\frac{1+4B}{9}H_7\right)
       +\frac{2 A K''+4 A' K'-4 A''K}{9}
       -\frac{128}{105} B L .                                \tag{T4}
\end{aligned}
$$
In particular the coefficient on $d_6$ in $T_{10}$ is $-4/(105 b^2)$. Denote by $T_{10}^{(0)}$ the expression at $d_6=0$ with the actual $c$. The order-ten compatibility equation is
$$
             d_6=\frac{105 b^2}{4}\ T_{10}^{(0)}.              \tag{T5}
$$
It holds exactly when the logarithm at that degree vanishes. The true logarithm coefficient is $4T_{10}/\pi$ in $W$, including its phase. For $\sqrt\rho\, Z$ every field coefficient is multiplied by $\sqrt b$.

To reproduce the full algebra of (T4), work in $t/b,x/b$. In (T1) replace $L_k$ by $(-1)^k(k+1)Y+\mathbf1_{k=0}B_0$. Start at each degree with center coefficient zero. The provisional trace at degree $n$ is exactly
$$
 \sum_{\ell\le n,\ j\ {\rm even}}p_{\ell,j}
        [y_0^n](y_0+H)^{\ell-j}(y_0-H)^j .
$$
Only $H_i$ through $i=n-1$ can occur. The trace divisor for a new center harmonic is $\sum_{j\ {\rm even}}\binom nj (-1)^{j/2}$, since its value is taken at $(1,1)$. If this is nonzero take the negative provisional trace divided by that divisor, otherwise retain $A_0$ at degree two and $L$ at degree six. For the degree-ten provisional trace divide by $(\sqrt2 b)^{10}=32b^{10}$. These finite sums are an alternative exact expression for (T4). The script **edge-ten.py** evaluates them over rational polynomial coefficients including the angular product rule. Its output **edge-ten.txt** gives all the center values and the unscaled trace before division. The center printed at degree ten is the provisional zero and carries no physical assignment.

## Direct graph term and the effect of recalculating the exterior

For $n=10,14,\ldots$ with all previous resonances compatible fix the previous free coefficients and change just
$$
 \Delta h_{n-4}=s_0,\qquad\Delta h_{n-3}=f,\qquad
 \Delta h_{n-2}=e_0,\qquad\Delta h_{n-1}=g.
$$
These high coefficients cannot disturb a lower resonance at fixed free data. Then
$$
\begin{aligned}
 \Delta T_n={}&2cg+\frac{L_0(cf)}{2(n-1)}-\frac{f L_0 c}{6}\\
 &+(2n-16)h_4 c s_0+
 \frac1{\sqrt2}\left[\frac{L_1(c s_0)}{2(n-1)}
                         -\frac{s_0 L_1 c}{6}\right].         \tag{T6}
\end{aligned}
$$
To prove this, $D_2=2cua$, $D_3=0$, and
$$
 D_4/r^4=-\frac{L_0 c}{12}\cos(2\varphi)+2h_3 c\cos(4\varphi).
$$
Its $a$ derivative at $a=0$ is $-u^3L_0 c/6$. Similarly (E3) with source $-t L_1 D_2$ gives
$$
 D_5/r^5=-\frac{L_1 c}{32}\cos(3\varphi)
          -\frac{L_1 c}{48}\cos\varphi
          +(2\sqrt2 h_4 c+L_1 c/96)\cos(5\varphi).
$$
Its $a$ derivative there is $u^4(-10h_4 c-L_1 c/(6\sqrt2))$. For $D_4$, the correction to this derivative from moving to the old face has order at least five in $u$. These are all direct contributions together with $2cg$, since the new powers are at least $n-4$ and products of two such changes start above $n$.

Write $\tau=\sin(n\pi/4)$. The earliest changes to the field polynomials are
$$
 \Delta D_{n-3}=-2\sqrt2\tau c s_0\,\Re(\xi^{n-3}),\qquad
 \Delta D_{n-2}=-2\tau c f\,\Re(\xi^{n-2}).
$$
Indeed the harmonic divisors are $\tau/\sqrt2$ and $\tau$. The trace change of the former at degree $n$ is $2(n-3)h_4 c s_0$ by its angular derivative. The latter contributes zero there since $\sin((n-2)\pi/4)=0$. Degree $n-1$ cannot contribute by $h_2=0$, in particular $e_0$ is absent. For the degree $n$ equation the new source is
$$
             -L_0\Delta D_{n-2}-t L_1\Delta D_{n-3}.
$$
Only its angular frequency $n-2$ contributes to the trace, as $\cos((n-4)\pi/4)=0$. The factor from inversion and tracing is $\tau/(4(n-1))$. Adding these changes gives (T6).

In particular, writing $\omega=\Im(\bar c c')$, $\widehat f=f-\sqrt2 s_0/b$ and taking real wall coefficients gives
$$
 \Im(\bar c\,\Delta T_n)=
 \frac{\omega\widehat f'-(n-4)\omega'\widehat f/6}{(n-1)b^2}. \tag{T7}
$$
No extra real phase is available from the direct $s_0$ term. The transverse equation (T7) degenerates at zeros of the Wronskian. This calculation alone gives no surjectivity there.

For actual changes of the exterior use the full chain rule. At fixed $b$ and fixed (E7), let $\mathcal B_h c=T_{10}^{(0)}$ in (T4). Along a differentiable family with differentiable fixed-chart physical pullback, the linearized value is
$$
 \dot T_{10}=(\dot{\mathcal B}_h)c
       +\mathcal B_h\dot c-\frac4{105b^2}\dot d_6.             \tag{T8}
$$
Here $(\dot{\mathcal B}_h)c$ is precisely (T6) at $n=10$ for the wall velocities, while $\dot c,\dot d_6$ are derivatives of the actual exterior center values. For analytic pullbacks this follows directly from Theorem E. For $C^1$ pullbacks with smooth spatial control the same estimates apply to differences and their first derivatives by the linear strip construction. More explicitly one may apply the analytic argument to the local solution map taking both the graph and outer cutoff data as inputs. On a sufficiently thin fixed flattened collar with zero traces on its sides and ends, the local divergence form is coercive by transverse Poincaré. Multiply the pulled back field by a fixed radial cutoff equal to one near the edge and vanishing before the outer end. The commutator with the differential operator is a bounded analytic map of the graph and an $H^1$ input into $H^{-1}$ supported away from the edge, using the weak divergence form. Inversion by a local Neumann series gives an analytic $H^1$ family agreeing near the edge with the original field at the prescribed inputs. Theorem E thus applies on the smaller collar. Take the input even and with both face traces zero, which is preserved by the fixed chart. Composition with a $C^1$ family proves the claim. The same argument gives a uniform local Lipschitz estimate on bounded small neighborhoods. In particular, a far-cap displacement leaves only the last two terms of (T8). Ignoring those terms for a fixed actual displacement would give only a partial derivative.

## The finite radial trial

On the profile above write $r_0=R_0/b$. Then
$$
 r_0^2=1+2y_0+2H+2y_0^2+2H^2,\qquad
 v=(y_0-H)/r_0 .
$$
To check the conversion put $w=r_0^2-1$ and use $\log r_0=\frac12\sum_{j=1}^5(-1)^{j+1}w^j/j$ and $r_0^{-1}=\sum_{j=0}^5\binom{-1/2}{j}w^j$ modulo $y_0^6$. Subtract the current residual coefficient at degree $j$ times $v^j$, successively for $j=1,\ldots,5$, since $v=y_0+O(y_0^2)$. The coefficients, also obtained by **edge-ten.py**, give
$$
 P_5(v)=v+v^2+\frac{11}{6}v^3+\frac{95}{24}v^4+
                   \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5.
$$
Consider the material interior to the radial graph
$$
 R(\omega)=b\exp\left(\frac{P_5(v)}{1+(2v)^6}
                +\frac{v^7}{2}+v^6 f(\omega)\right),
 \quad f(\omega)=(\omega_y+2\omega_z+\omega_y\omega_z)/10,
 \qquad v=\omega_x.                                         \tag{T9}
$$
It is positive and real analytic on the sphere, including the poles. The first five coefficients are unchanged. The map between its logarithm and the wall graph has an invertible linear change at the seam by $v=y_0+O(y_0^2)$ and the nonzero radial component of the normal. Thus the actual graph satisfies (E7). The degree-six angular part is nonconstant since $f$ is nonconstant at $v=0$, and its multiplier at fixed $u$ is nonzero. For instance at the seam radial displacement $\delta R$ at fixed direction changes $a$ by $\delta R/\sqrt2$, with no adjustment from the leading slope $h_u(0)=0$.

The reflection $M$ preserves $f$. The odd part of the displayed exponent is strictly positive for $v>0$, so $R(\omega)>R(M\omega)$ on that hemisphere. Both bodies are smooth embedded radial balls with connected one-sided full walls and connected exteriors. The room between the two radii in $v<0$ has positive volume and is connected, being parametrized by the open hemisphere times the open interval. It has exactly the two smooth faces of the question and the circle seam. The common fluid above the larger radius is connected. The two walls have orthogonal normal directions there by (E7).

No open patch of this analytic trial can be rotational about any line. If a rotation generator is tangent on an open patch of the wall, its scalar product with the analytic normal vanishes everywhere by analytic continuation. In coordinates $(x,Y)$ with $Y=(y,z)$ the generator is of the form
$$
   (\alpha+w\cdot Y,\ \beta-xw+K_0Y),\qquad K_0^\top=-K_0 .
$$
The wall in a collar is $\rho=b+x+O(x^3)$, with angular dependence only from order six. At $x=0$ tangency gives $\beta\cdot n=\alpha+b w\cdot n$ for every planar unit vector $n$, hence $\alpha=0$, $\beta=b w$. Differentiate the tangency condition in $x$ at fixed angle. This gives $-w\cdot n=w\cdot n$ since $\rho_{xx}=0$ there and the angular derivative term is $O(x^6)$. Thus $w=0$. The remaining planar rotation would require angular independence, already contradicted at order six. This proves the claim for both reflected walls and both open exterior faces.



# A real outer pressure test with the complete chamber doublet

## O1. Scope

Use model units $k=1$, $p=e^{iz}$ and the involutions $M(x,y,z)=(-x,y,z)$, $J(x,y,z)=(x,-y,z)$. The edge variables are
$$
 z+iy=\rho e^{i\theta},\quad t=\rho-b,\quad
 u=(t+x)/\sqrt2,\quad a=(t-x)/\sqrt2 .
$$
The material $A$ is on the side $a<H(u,\theta)$, $B=MA$. We use precisely the five-jet
$$
 H_5^{\rm fix}=\frac{u^3}{4b^2}-\frac{\sqrt2\,u^4}{192 b^3}+\frac{u^5}{120b^2}.
$$
Here and below $h_i=[u^i]H$ are ordinary power coefficients. The common unbounded fluid has a right angle, bounded locally by the positive arm and its reflection. Its total field is $Z$ with unit incident coefficient. Put
$$
 W=\sqrt{\rho/b}\,Z,\qquad c=[t^2]W(0,t,\theta),\qquad d_6=[t^6]W(0,t,\theta),
 \qquad \omega=\Im(\overline c\,c').
$$
We use the *actual* exterior coefficients. Primes on circle functions indicate $\partial_\theta$. We use the edge expansion chapter for the existence and estimates of these coefficients, for the automatic compatibility in degree six and for the degree-ten obstruction $T_{10}$. In particular the leading term is $2cau$, and a change of $h_9$ alone by $g$ at fixed $c,d_6$ changes $T_{10}$ by $2cg$. The equation with a nonzero $T_{10}$ has a nonremovable logarithm in degree ten. The estimates used below are continuous control of $c,d_6$ through any fixed angular order from the local pulled-back field in $H^1$ and the graph through six radial derivatives and sufficiently many angular derivatives. A scaled version at wave number zero follows from the identical estimates with the bounded zeroth-order coefficient $b^2$ in the scaled equation. We specify the pullbacks below.

**Theorem O.** There exist finite, $J$-symmetric, smooth one-seam pairs as above with the following properties simultaneously.

* Each material is a topological ball with embedded connected smooth boundary and connected exterior. The chamber $Q=B\setminus\overline A$ is connected in $x<0$, with just the two specified faces. The common fluid is connected. The symmetric difference has positive volume.
* The full Dirichlet eigenvalue at $1$ on $Q$ has multiplicity exactly two. There is one lower eigenvalue. This property can be retuned under sufficiently small $J$-symmetric deformations by changing the buried face alone.
* $c$ is nowhere zero and $\omega/\sin\theta$ extends smoothly without zeros. In particular the two real phases of the leading pressure are independent on two edge arcs, with a quantitative bound below.
* $h_6$ is nonconstant and $T_{10}\not\equiv0$. One can require no open patch of either outer face to be a surface of revolution about any line.

For these fixed envelopes **every** admissible buried wall fails the true equal-far-field test. Indeed equality would identify $Z$ on the exterior with the restriction of the true smooth-wall total field of $A$, by Rellich, reflection and exterior uniqueness. Smooth boundary regularity gives a Taylor expansion to order ten up to the seam, contradicting the logarithm.  This last observation is pointwise in the wall. The optional quantitative O7 is outside this theorem.

## O2. Small center, fixed incident wave

In terms of $v$ equal to the $x$-component of a unit direction, take the central $A$-body with radius
$$
 b\exp L_b(v),\qquad L_b(v)=v+\chi(v)(P_5(v)-v),
$$
where $\chi$ is even, smooth, equal to one near zero, between zero and one, and supported in $|v|<1/4$. Here
$$
 P_5(v)=v+v^2+\frac{11}6v^3+\frac{95}{24}v^4+
        \left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5.
$$
Substitution of $v=x/\sqrt{x^2+\rho^2}$ gives the fixed jet above as verified in the edge computation. The odd difference is strictly positive for $v>0$. Reflect this body in $x=0$, taking the regular union as central envelope. After scaling by $1/b$, its shape is an analytic family in $b^2$ near zero. The dimensionless coordinates in this section are $(X,Y,Z_*)=(x,y,z)/b$, $\rho_*=\rho/b$, $T=t/b$, $a_*=a/b$, $u_*=u/b$. The center's rotation symmetry is used only to prove a nondegeneracy estimate. It is removed at the seam in O6.

Here are details of the low-frequency argument. On a fixed enclosing sphere of radius $L$ in scaled units the exact exterior outgoing Dirichlet-to-Neumann multiplier on degree $l$ is
$$
 N_{b,l}=-(l+1)/L+ib+b P_l'(bL)/P_l(bL),\qquad
 P_l(w)=\sum_{j=0}^l\frac{(2l-j)!\,l!}{(2l)!\,j!\,(l-j)!}(-2iw)^j .
$$
This follows by substitution of $r^{-l-1}e^{ibr}P_l(br)$ into the radial equation. Each coefficient has magnitude at most $1/j!$. Thus the family is analytic uniformly near zero after subtracting $N_0$, including between the $H^{1/2}$ and $H^{-1/2}$ trace spaces. At zero, the negative boundary term $-N_0$ and the gradient energy give coercivity. At each fixed positive frequency the same truncation gives an invertible Dirichlet scattering problem on a bounded Lipschitz exterior with connected fluid. For clarity, $P_l(w)\to e^{-iw}$ locally uniformly with derivatives, and $P_l$ has no positive real zero by the nonzero flux of its radial outgoing solution. Hence $N_b-N_0$ is bounded in $L^2$, a compact perturbation in the variational form by compactness of the trace. The homogeneous problem vanishes by the exterior radiation identity, Rellich and continuation. This reasoning also applies to a finite number of disjoint components.

In a seam neighborhood pull back by
$$
 (U,D,\theta)\longmapsto (u_*,a_*,\theta)
 =(U+H_*(D,\theta),D+H_*(U,\theta),\theta),
 \quad H_*(s,\theta)=H(bs,\theta)/b
$$
on the quadrant. Use the relative map from the old to the new collar and interpolate away from the edge in smooth face charts, keeping the enclosing sphere fixed. More explicitly the prescribed displacement on each open face away from this collar can be given by a transverse graph, with parametrization chosen to agree on the overlap by blending the tangential reparametrizations in a face coordinate. Extend by a tubular cutoff, using the collar map on the smaller collar. For radial families analytic in $b^2$ the central seam graph is analytic jointly near the seam, and one may use radial maps on the remaining surface, interpolating the two face parametrizations within the overlap where both are analytic in surface variables. These maps are small in Lipschitz norm relative to the identity. For isolated jet perturbations supported in a smaller collar the quadrant displacement already cuts off in its own argument. Multiply each displacement by a second cutoff in the transverse argument, identically one over the entire relevant strip on the face. Then no tangential interpolation is needed. The pulled-back energy forms depend analytically in operator norm under analytic Lipschitz displacements by the Jacobian formula. Invertibility persists by the Neumann series. The incident data enter on the sphere by $\partial_r p_*-N_b p_*$. The same construction gives continuity under smooth convergence of graphs and local parametrizations.

Let $A_0,B_1$ be the quadratic edge coefficients of $\sqrt{\rho_*}$ times the static total fields with respective harmonic incidents $1,Z_*$ on the limiting central envelope, factoring out $\cos\theta$ in the second case. Scattered parts decay. We claim
$$
                         A_0>0,\qquad B_1>0.                       \tag{O.1}
$$
The constant-incident solution is positive by the maximum principle. The dipole-incident solution is odd in $Z_*$ and positive on the exterior with $Z_*>0$. To check the latter at infinity, its decaying correction is $O(1/r)$ with derivative $O(1/r^2)$ by the exterior harmonic representation. For $Z_*\le r/2$ integrate the derivative from the plane $Z_*=0$ to bound the correction by $O(Z_*/r^2)$. For $Z_*>r/2$ its value bound suffices. Apply the maximum principle. Rotation invariance about $X$ separates exactly the zero and first cosine modes. After multiplication by $\sqrt{\rho_*}$ the two positive meridian functions solve
$$
 {\cal L}_m w=\left(\Delta_{a_*,u_*}+(1/4-m^2)/\rho_*^2\right)w=0,
 \quad m=0,1.
$$
Write $h$ for the limiting positive graph and suppress stars on $a,u$. In the small angular sector the function
$$
                 (a-h(u))(u-h(a))(1+a+u)
$$
is positive inside, zero on the arms, and has $\mathcal L_m$ strictly positive, since its Laplacian is $2(a+u)+O(a^2+u^2)$ and $h=O(u^3)$. A small positive multiple is dominated by $w$ on the outer circular arc, including near its endpoints by the ordinary boundary point lemma on the open arms. Comparison holds on this small sector by testing with the negative part and using the Dirichlet Poincaré bound on the containing disk. Evaluation on the bisector proves (O.1).

Consequently, if the regular physical incident field near zero is even under both $M,J$ and has Taylor data $C+D z+O(|(x,y,z)|^2)$, the scaled edge coefficient for this isolated center has expansion
$$
             b^2c=A_0 C+b(K C+B_1D\cos\theta)+O_{C^j}(b^2)          \tag{O.2}
$$
for every fixed $j$. Here $K$ is a constant accounting for the first derivative of the radial radiation problem on constant data. Indeed on the scaled sphere the regular field and its derivatives have the two displayed orders, with the sphere forcing expanded by the multiplier formula. The shape and interior equation have no first variation at zero. The only angular first harmonic in the first derivative comes from the incident linear term. The edge estimates give the expansion in $C^j$ by applying them to difference quotients, or by analytic dependence. For the latter argument with fixed physical background, the regular incident solution is analytic in a ball about zero. The construction of this background and the correction due to scattering back to it follow next.

## O3. Three attachments and two pressure directions

Choose three directions
$$
 e_\ell=(1/2,(\sqrt3/2)\sin(2\pi\ell/3),(\sqrt3/2)\cos(2\pi\ell/3)),
 \qquad 0\le\ell<3 .
$$
First take all six balls of radius $\pi$ with centers $R e_\ell,R M e_\ell$, without necks or center. At $R>9$ they are disjoint and strictly on their respective sides. For this six-ball problem alone the true total field near the origin is
$$
                   C(R)+D(R) z+O(|(x,y,z)|^2)
$$
by $M,J$ symmetry. Both coefficients are real analytic in $R$ by local translations of the obstacles, cut off before the origin and a truncating sphere, and the invertible exterior equation of O2. Interior derivative evaluation is continuous by elliptic regularity. As $R\to\infty$, $(C,D)\to(1,i)$. To see this, solve for the six scattered components using isolated outgoing solution operators from Dirichlet $H^{1/2}$ traces. The off-diagonal trace operators are $O(1/R)$ by Green representation on translating spheres of fixed radius, including one spatial derivative, while each individual incident trace is bounded. A Neumann series and the same representation at the origin prove the limit. Hence choose a finite $10<R<12$ with
$$
                     \mu=A_0 B_1\Im(\overline C D)\ne0 .              \tag{O.3}
$$
This specifies an existence construction, for instance taking the first successful rational in any enumeration with a certified strict test. No numerical lower bound for this choice of $R$ is assumed.

Now insert the central envelope. In scaled coordinates the incoming field there is the six-ball background plus a regular return of size $O(b)$ in fixed physical $C^j$ norms near zero. Here is a direct estimate. On scaled incident Dirichlet and derivative data on the fixed sphere at $L$, use the product $H^{1/2}\times H^{-1/2}$ norm. For regular Helmholtz data the isolated scattered field's Cauchy traces there are bounded by a uniform constant times this norm, by O2. Their outgoing representation at fixed physical distance has kernel $b\,e^{i|X_{\rm ph}-bY|}/(4\pi|X_{\rm ph}-bY|)$ in scaled sphere variables $Y$, and its scaled normal derivative. All required derivatives on the remote balls are $O(b)$. Solving the six-ball return problem therefore sends these data to regular solutions of size $O(b)$ on a fixed physical neighborhood, with all fixed derivatives controlled. Restriction back to the scaled sphere is bounded. Sum the resulting norm-convergent series. Superposition solves the exact scattered problem by its traces, so no independent extra incidents have been introduced. The return contributes $O(b)$ constant data and $O(b^2)$ variation at the scaled center, hence
$$
 \widehat c:=b^2 c=A_0 C+b(K_b+B_1D\cos\theta)+O_{C^j}(b^2),
                    \qquad |K_b|=O(1).                              \tag{O.4}
$$
In particular $\Im(\overline{\widehat c}\,\widehat c')/\sin\theta=-b\mu+O(b^2)$ uniformly. For the division at the two endpoints use evenness under $J$, which forces the numerator to vanish there, and take $j\ge2$ in (O.4).

Use the two arcs $\cos\theta>3/4$ and $\cos\varphi<-3/4$. Choose $b>0$ sufficiently small. By (O.4) and (O.3) we may allow a further sufficiently small $J$-even $C^2$ perturbation of $\widehat c$ and still have
$$
 \begin{split}
  &A_0|C|/2<|\widehat c|<2 A_0|C|,\qquad
  |\Im(\overline{\widehat c}\,\widehat c')/\sin\theta|>b|\mu|/2,\\
  &|\Im(\overline{\widehat c(\theta)}\widehat c(\varphi))|>b|\mu|
          \quad\hbox{on the two arcs}.
 \end{split}                                                        \tag{O.5}
$$
These strict inequalities can also be imposed on the closed arcs. The leading pressure vector on the exposed $\Sigma$ is $G=2(\Re c,\Im c)^{\mathsf T}$, since the exterior direction on that arm is increasing $u$ to leading order, and arclength from the seam agrees with $a$ to first order. For the two-column matrix $[G(\theta),G(\varphi)]$, the determinant divided in absolute value by the Frobenius norm gives
$$
                  \sigma_{\min}\ \ge\ \frac{|\mu|}{\sqrt2\, b A_0 |C|}.
                                                                    \tag{O.6}
$$
This bound involves the actual finite background of (O.3) and the two static coefficients of (O.1). It does not import a prescribed edge phase from a different obstacle.

## O4. Connecting the materials and tuning the full spectrum

Fix the small $b>0$ just chosen. Vary the common satellite radius $s$ over a sufficiently small closed interval containing $\pi$ in its interior. By continuity we retain (O.5) with room on that interval. Join each positive-side ball to the central $A$ by a tube of radius $\eta$ along its ray, with smooth flares of size $O(\eta)$ at both ends. Reflect to obtain $B$. This surgery is equivariant under the dihedral group generated by the $2\pi/3$ rotation about $x$ and $J$. For specificity, the ray is transverse at both attachment points. In small end charts flatten the original boundary as a graph over the plane perpendicular to the ray, translating along the ray by its graph height minus the axial value. This leaves transverse distances unchanged. Join the plane to the cylinder by a scaled smooth quarter bend, with planar and cylindrical ends, and undo the flattening. One obtains such a bend by integrating a unit tangent whose turning angle increases smoothly from zero to $\pi/2$, constant near the two ends, and translating to set the final radius and initial height. The charts and all attachments for fixed small $\eta$ may vary smoothly in $s$. All changes from the disconnected bodies lie in an $O(\eta)$ neighborhood of the joining segments. Attachments are disjoint and away from the seam and the opposite material. In particular the new parts of the positive body lie strictly on the side where it was already the larger one, away from $\overline B$.

Before attachment each central body and the regular union are radial balls. Their positive and negative radial inequalities are strict away from the unique equatorial seam. The central chamber fibers as a nonempty radial interval over the open negative hemisphere. The attachments join balls along a tree on each side, by boundary disks, giving three-dimensional balls for the two materials and the regular union, and adding three connected lobes to the central chamber. In particular the complement of each closed material and that of the closed union are connected by separation for an embedded sphere. There is only one chamber on the negative side and no hidden common fluid. Positive asymmetric volume follows already from an interior ball in one lobe. These properties persist for all sufficiently small smooth changes below. Near the seam this uses the fixed transverse first jet and small $C^1$ graph changes, away from it disjoint compact pieces have positive clearance. Equivalently, the collar maps for both crossing graphs and ordinary smooth tubular charts away from the seam yield a small ambient diffeomorphism carrying all the regions.

As $\eta\downarrow0$, the exterior coefficients converge in each fixed $C^j$ to the disconnected values for $s$ in the selected interval. Here are details to handle the vanishing necks. Truncate on a common enclosing sphere and extend zero through the obstacles into the ball. The exact variational forms satisfy a common Gårding estimate on these zero-trace subspaces by O2 and the compact trace on the fixed ball. Any bounded sequence, with $s\to s_*$, has a weak $H^1$ limit vanishing in the limiting obstacles, and is strongly precompact in $L^2$ and in $L^2$ on the enclosing sphere. Tests smooth up to the enclosing sphere, vanishing near all limiting obstacles and joining segments, pass to the limit. These are dense among tests vanishing on the limiting obstacles. Indeed the Lipschitz walls give the usual zero-trace density away from the obstacles, while a segment can be cut out with a logarithmic cutoff in its distance between radii $\tau^2,\tau$. Its squared gradient integral is $O(1/|\log\tau|)$ by cylindrical integration and the two end caps. If the norms were unbounded, divide the solutions by their norms to obtain a homogeneous limiting solution, zero by uniqueness, contradicting the Gårding estimate. For the actual bounded sequence uniqueness then identifies the limit. In a fixed seam collar with unchanged graph, testing the homogeneous difference with a cutoff times its conjugate upgrades local $L^2$ convergence to local $H^1$ convergence. The edge estimates now apply. This subsequence proof gives uniformity in $s$ and ensures (O.5) for small positive $\eta$.

On the chamber the Dirichlet spectrum tends to the direct sum of the central chamber spectrum and three isolated ball spectra. Indeed compactly supported smooth approximations to finitely many limiting modes give the upper min-max bound, and bounded-energy normalized families extended by zero into a fixed ball have strongly convergent $L^2$ subsequences vanishing off the limiting components almost everywhere. Their limits belong to the zero-trace spaces by Lipschitz regularity. The lower bound follows by applying weak lower semicontinuity to linear combinations. The same argument with interior test functions identifies individual limits as eigenfunctions. These arguments also hold along $s\to s_*$.

The central chamber lies in a ball of radius $O(b)$, so its lowest eigenvalue is arbitrarily high for small $b$. The first single-ball eigenvalue is $\pi^2/s^2$, simple by positivity, with a fixed gap to the second on our small interval. Thus the first three chamber eigenvalues form the entire cluster near $1$. For small $\eta$ the projection of their span onto the three isolated ball ground states, in a common ambient $L^2$ space, is an isomorphism. Failure along a subsequence would produce a normalized limit in the three-dimensional ground space orthogonal to that space. The projection intertwines the dihedral action, so the cluster is the permutation representation. The positive simple first eigenfunction spans the invariant line because $Q$ is connected. Its orthogonal complement in the cluster carries the irreducible real plane representation, on which the symmetric chamber operator is scalar. Hence $\lambda_2=\lambda_3$ exactly. The two endpoint values of the common eigenvalue straddle $1$, by the uniform small-neck limit. Varying $s$ is continuous by the variational principle on smoothly deformed domains, so fix a positive $\eta$ and an interior $s$ giving $\lambda_2=\lambda_3=1$.

## O5. Maintaining the whole doublet by buried corrections

At the selected geometry the doublet splits into one even and one odd line under $J$, with real normalized eigenfunctions $\psi_+,\psi_-$. Under small $J$-equivariant changes of the full geometry each restricted eigenvalue stays simple and is differentiable in a Lipschitz pullback near the identity. Indeed the pulled-back Dirichlet and mass forms vary analytically in a $W^{1,\infty}$ neighborhood, the resolvent is obtained by inversion of the form pencil away from the spectrum, and integration on an isolating contour gives a differentiable one-dimensional eigenprojection in each parity space.

For a real $J$-even speed $h$ compactly supported on the open buried face, with positive direction outward from $Q$, differentiation gives
$$
        D\lambda_\pm[h]=-\int_I h\,(\partial_{\nu_Q}\psi_\pm)^2 .
                                                                    \tag{O.7}
$$
For example, the Eulerian derivative has boundary data $-h\partial_{\nu_Q}\psi_\pm$ and the differentiated equation has right side $D\lambda_\pm\,\psi_\pm$ for the operator $-\Delta-\lambda_\pm$. Testing against $\psi_\pm$ gives (O.7). The displacement is zero near the edge, so the nonzero derivative trace has a lifting in smooth boundary charts, and the remaining zero-trace test uses the weak equation. No edge normal trace is used in (O.7).

On any open buried patch the two squared derivatives are independent. Otherwise on some open subset one derivative is a constant real multiple of the other, or one vanishes identically. This follows by taking the ratio where a denominator is nonzero and using continuity. Zero Cauchy data there force the corresponding eigenfunction combination to vanish, by extension by zero and interior continuation. This contradicts independence. The squares are $J$-even, so two symmetrized test speeds give an invertible two-by-two derivative matrix. Fix those speeds in buried charts disjoint from the seam. The implicit function theorem gives small buried adjustments restoring *both* eigenvalues exactly to $1$ for small $J$-symmetric changes. The cluster gap to every other mode persists. Since the adjustments are supported strictly inside $B$, with their reflected copies strictly inside $A$, they do not change the outer field. All modifications below can be made in this one neighborhood. The clearance and spectral gaps are fixed before decreasing their sizes.

## O6. Moving the obstruction and removing rotation patches

First change $h_6$ by a small nonzero multiple of $\cos\theta$, supported in the seam collar by a smooth cutoff equal to one on both sides of $u=0$ near zero. This retains (O.5) and the spectral correction neighborhood. Then add
$$
              \lambda u^9\chi_0(u/\delta)
$$
to $H$, with a smooth even cutoff $\chi_0=1$ near zero, supported in $(-1,1)$. These are deformations of one smooth $A$-wall, reflected to get $B$, and thus also of the real exterior. Let $T^0,c^0$ be the actual values before this last deformation. Uniformly for $0\le\lambda\le1$ we have
$$
       T_{10}(\lambda,\delta)=T^0+2\lambda c^0+o_{C^0}(1),
       \qquad
       \partial_\lambda T_{10}(\lambda,\delta)=2c^0+o_{C^0}(1)
                      \quad(\delta\downarrow0).                    \tag{O.8}
$$

Indeed the graph displacement and its parameter derivative are $O(\delta^3)$ in $C_u^6 C_\theta^m$ for every fixed $m$. The pulled-back exterior solution and its parameter derivative differ from the base and zero by $O(\delta^3)$ in $H^1$ by O2. Apply the edge estimates to $c,d_6$ through the angular orders in the degree-ten formula. The only remaining direct term is $2\lambda c$ by the trace recursion. More generally, for any differentiable exterior change preserving the five-jet, the derivative of $T_{10}$ is the differential of that trace polynomial in $(h_6,\ldots,h_9,c,d_6)$ evaluated on the real graph changes and the two actual coefficient derivatives. The latter come from the differentiated pulled-back problem. In the fluid interior the Eulerian derivative of $Z$ is outgoing, has no varying incident term, and has Dirichlet data $-V\cdot\nabla Z$ on both open faces for displacement $V$, by differentiating the zero trace. This proves (O.8) without treating either free edge coefficient as independent of the shape.

Because $c^0$ is nowhere zero, either $\lambda=0$ or $\lambda=1$ gives a nonzero obstruction, with a positive margin at a chosen point. Fix such a choice and a small finite $\delta$. This argument detects a true exterior logarithm through the direct action of a wall jet together with a bound on its physical feedback. It does not assert that the original trial graph in the question has that logarithm.

To remove all rotational open patches without an analyticity assumption, use arbitrarily small $J$-symmetric smooth normal graphs on the positive outer arm $M\Sigma$ flat to infinite order at its boundary. Extend by zero to the rest of the $A$-wall and reflect to make $B$. The space of such scalar graphs on the closed face is a closed Fréchet subspace of smooth functions. On each member of a countable basis of open subpatches of the positive arm, chosen away from $y=0$ and with closures disjoint from their $J$-images, require that at some six points the rows
$$
                (\mathbf n,\ \mathbf X\times\mathbf n)
$$
span $\mathbb R^6$, where $\mathbf X$ and $\mathbf n$ are the perturbed positions and unit normals. This is an open dense requirement in a sufficiently small open neighborhood of zero in the graph space. Here are details of density. At any small starting graph and any such open patch, the collection of possible rows, varying the point and the graph one-jet by arbitrarily small amounts locally, spans the full space. Otherwise the affine field $v+\Omega\times \mathbf X$ of some nonzero pair would be orthogonal to an open set of normals at every such $\mathbf X$, since variations of the slope sweep an open set. The positions sweep a three-dimensional open set by varying the point and graph height. An affine field zero there is identically zero. Select six independent rows with distinct base points by openness. At those points the determinant is a nontrivial real analytic function of the six one-jets using the graph formula for normals. It can therefore be made nonzero by arbitrarily small changes of the six jets, implemented by fixed smooth bumps and their reflections. They can be as small as needed in any prescribed finite family of seminorms.

Baire's theorem gives graphs meeting every requirement. Any rotational open patch would admit a nonzero infinitesimal rotation tangent everywhere on one of these subpatches, impossible by the six rows. The same holds by reflection on the other outer arm. Work in an open neighborhood preserving the strict nonzero test, (O.5) and the spectral correction neighborhood. The first two follow by O2 and the edge estimate. Finish with the buried retuning of O5, which leaves the exterior unchanged. This proves Theorem O.


## O8. Removing chamber parity and making the actual pressure projection invertible

There is an independent obstruction at the $J$-symmetric example of Theorem O. The two real pressure components are even under $J$, while the doublet has just one even direction. Equality of the mirror far fields would yield two independent even real chamber modes, by restriction of the true solution and its symmetry. Thus that particular pair was already excluded by parity. The following refinement avoids that rank defect while retaining the *same* exterior and the nonzero logarithm.

**Refinement.** After arbitrarily small buried changes dropping the requirement $JA=A$, one can keep the full isolated doublet at one and arrange
$$
        \det P\ne0,\qquad
        P_{ij}=\int_\Sigma g_i\,\partial_{\nu_Q}\psi_j,\quad
        g_1=\Re q,\quad g_2=\Im q,                                \tag{O.11}
$$
for a real orthonormal basis of the doublet. This remains possible after sufficiently small general smooth outer changes, with the entire two-by-two symmetric cluster matrix restored by buried corrections. In particular the pressure test can exclude a mirror pair passing the complete cluster dimension and projection-rank checks. Mirror reflection alone then gives no half-turn assertion.

First, for an unrestricted small geometric change use the rank-two spectral projection to transport a real basis and orthonormalize in the changed mass form. The energy matrix minus the identity in this basis is a smooth function of the shape, and its differential at the tuned pair on compact buried speeds is
$$
        -\left(\int_I f p_i p_j\right)_{ij},\qquad
                       p_j=\partial_{\nu_Q}\psi_j|_I .
$$
Indeed differentiate energy minus mass on any fixed linear combination of the transported basis. Terms from the changing basis vectors with zero trace cancel at the common eigenvalue. On the support of the speed, the Eulerian derivative has trace $-f\partial_{\nu_Q}\psi$, giving twice the negative of the boundary energy term, while differentiating the domain contributes that term once positively. This proves the formula by polarization. On any open patch the three products $p_1^2,p_1p_2,p_2^2$ are independent. A relation would give a finite set of possible ratios on a patch where a denominator is nonzero, contradicting zero-Cauchy uniqueness there. Hence three compact buried controls give an isomorphism onto the symmetric matrices. The implicit function theorem restores the full matrix under all small deformations. Every compact speed annihilating the three products is tangent to an exact preserving curve with the correcting controls of order two. In the even subproblem use the two diagonal controls of O5.

We record two points on the buried surface at the tuned dihedral geometry of O4. On the central buried collar take a fixed circle at $u<0$ close to but separated from the seam. The odd mode $\psi_-$ is a first Dirichlet eigenfunction in the half chamber $Q\cap\{y>0\}$. Indeed the odd subspace is identified with that half-chamber problem by reflection, and the ground state of $Q$ is even. The half chamber is connected by the central radial intervals, the positive-$y$ lobe and the cut half of the in-plane lobe with their tubes. The negative-$y$ lobe and its tube stay on the opposite side. Thus $\psi_-$ has one sign there, and $p_-$ is nonzero by the boundary point lemma on the open semicircle. Its rotational image under the dihedral group enjoys the corresponding nonvanishing off its own mirror plane. At $\theta=0,\pi$ on the buried circle one has $p_-=0$ but the rotated odd derivative is nonzero. Since the rotation acts in the doublet, $p_+$ is nonzero there. Also
$$
           \sum_{\ell=0}^2 p_+(\theta+2\pi\ell/3)=0
$$
on this circle by the absence of an invariant vector of the cyclic action on the doublet. Thus $p_+$ takes both signs, and by evenness it has opposite signs at two interior points of the upper semicircle. Between them $p_-$ is bounded away from zero.

These strict tests persist through the sufficiently small changes of O5–O6. The positive-arm, edge and retuning changes can be supported away from this buried circle. For retuning choose controls in another patch. The modes converge in the energy space under small $C^1$ deformations by their spectral projections, and in $C^1$ on a neighborhood of the test circle by local smooth boundary estimates since the wall there is unchanged. Hence we retain points where $p_-=0$, $p_+\ne0$ by parity and points where $p_+=0$, $p_-\ne0$ by the intermediate value theorem. This argument requires no axial symmetry after the perturbations.

Here and below the face pairings also have the weak meaning given by lifting Dirichlet data. They agree with the displayed integrals. Indeed the chamber Dirichlet eigenfunctions have local $H^2$ regularity up to the edge. One direct verification uses the flattened right angle, tangential difference quotients in the seam variable as in the exterior expansion, and the transverse Dirichlet estimate in a quadrant. With a transverse cutoff the flat estimate follows by odd reflection across both axes. The leading transverse coefficient error is arbitrarily small in a sufficiently small collar. For a weak solution one can justify absorption by adding a large positive constant to the negative transverse Laplacian and inverting on the quadrant at each fixed seam angle. The inverse maps $L^2$ into $H^2\cap H^1_0$ with a uniform Hessian estimate by the reflected Fourier multiplier and with gradient bound $O(\lambda^{-1/2})$ at shift $\lambda$. The transverse coefficient perturbation, cut off outside the collar, is then a contraction in the shifted equation. Derivatives of coefficients are bounded and all mixed and tangential terms are in $L^2$ by the difference quotient estimates. Weak uniqueness for the shifted transverse operator identifies the constructed strong solution. The same estimate on a fixed collar gives continuity for smooth parameter changes. The $g_i$ vanish linearly at the seam with bounded first derivatives by the exterior expansion, so their zero extensions onto $I$ belong to the Dirichlet trace space.

Suppose a nonzero combination $h$ of the $g_i$ annihilates the whole doublet in (O.11). By the Dirichlet Fredholm alternative there exists a real $Y$ satisfying
$$
      (\Delta+1)Y=0,\qquad Y|_I=0,\qquad Y|_\Sigma=h .
$$
Indeed lift these data and test the resulting zero-trace forcing against the doublet. Its compatibility conditions are precisely the two pairings with $h$. One may choose $Y$ even in the even geometry. For a normalized doublet vector $\psi$ transported along a preserving curve of buried speed $f$, the derivative of the corresponding pairing is
$$
             \frac{d}{d\tau}\bigg|_0
               \int_\Sigma h\,\partial_{\nu_Q}\psi(\tau)
              =-\int_I f\,p_\psi\,p_Y,\qquad
                  p_Y=\partial_{\nu_Q}Y|_I .                      \tag{O.12}
$$
The Eulerian derivative solves the homogeneous equation, has trace $-f p_\psi$ on $I$ and zero on $\Sigma$. Apply Green's identity with $Y$. One can differentiate the pairing by a lifting supported away from the compact control supports, hence the formula needs no variation of an edge normal trace. Adding a doublet vector to $Y$ has no effect along a preserving speed.

If the even column of $P$ vanishes, use $h=g_1$ and $\psi=\psi_+$, keeping $J$ for this step. Both columns then vanish by parity, and $h$ is nonzero by (O.5). If every even preserving speed gave zero in (O.12), the linear functional on even speeds would factor through the two diagonal constraints. All products in this relation are even, so
$$
                        p_+p_Y=A p_+^2+B p_-^2
$$
pointwise on the open buried wall. At a zero of $p_+$ with $p_-\ne0$ we get $B=0$. Consequently $Y-A\psi_+$ has zero Cauchy data on an open patch and vanishes in $Q$, contradicting $h\ne0$. Thus an arbitrarily small preserving even change gives a nonzero even column. The point on the mirror plane with $p_-=0$, $p_+\ne0$ persists by parity and smooth dependence near that point.

The odd column still vanishes. Take $h$ from the nontrivial left kernel and now let $\psi=\psi_-$, admitting all compact buried speeds preserving the full symmetric matrix to first order. The same argument would give
$$
                  p_-p_Y=A p_+^2+B p_+p_-+D p_-^2
$$
if the derivative vanished for all these speeds. The point with $p_-=0$, $p_+\ne0$ forces $A=0$. On a patch with $p_-\ne0$ this gives the Cauchy data of $B\psi_++D\psi_-$ for $Y$, again impossible. Some actual preserving curve therefore has nonzero derivative of the odd column against the left kernel. At the rank-one matrix with nonzero even column this is a nonzero determinant derivative up to a fixed nonzero scalar. Taking a sufficiently small nonzero step proves (O.11). Independence of the real data used in this argument follows from (O.5).

Small further general smooth changes preserve the open determinant condition after full retuning by continuity of the cluster and pressure. One may also see continuity of (O.11) under $C^1$ pullback convergence of the chamber if the zero-extended pressures converge in the pulled-back $H^{1/2}$ trace norm. Use a fixed bounded trace lifting and the weak eigenfunction identity to evaluate the pairing. This completes the refinement. In particular (O.11) precludes exclusion solely by a rank argument, while the degree-ten test still excludes the entire fixed-envelope family.


# Effect of an exterior annulus on the physical free coefficients

## P1. Statement

We retain the model, $W$, $H$, $c=c_2$ and the reflected, five-jet-fixed edge of Theorem O and the expansion theorem E. Put
$$
 L_0=1+b^{-2}(\partial_\theta^2+1/4),\qquad m=6,10,14,\ldots,\qquad
 \sigma=\sin(m\pi/4).
$$
The letter $m$ here is the degree of a free exterior amplitude. Thus $m+4$ is the order at which that amplitude participates in the next obstruction. Use the log-degree-zero center normalization of Theorem E even in the presence of earlier logarithms. All coefficients come from the outgoing solution with the prescribed incident wave.

Choose a real bump $\chi\in C^\infty_c(1,2)$ such that
$$
                   \int s^{-m}\chi(s)\,ds=0,\qquad
                   \int s^{2-m}\chi(s)\,ds=1.                    \tag{P.1}
$$
Two bumps in disjoint subintervals suffice by the strict increase of $s^2$. For a real smooth periodic $D(\theta)$ change the positive arm and its mirror by changing the positive argument part of $H$ to
$$
          H_\lambda(u,\theta)=H(u,\theta)+\lambda F_\delta(u,\theta),
       \qquad F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta).
                                                                    \tag{P.2}
$$
The buried arm is unchanged. For each fixed $\delta$ this motion is flat at the seam.

**Lemma P.** For $\delta\downarrow0$ and $\lambda$ in any fixed bounded interval, the lower free coefficients $c_l$, $l<m$, change by $o(1)$, and
$$
 \begin{split}
 c_m[H_\lambda]-c_m[H]
    &=\lambda\,{\cal D}_m(c,D)
       +{\bf1}_{m=6}\lambda^2 \kappa\,cD^2+o(1),\\
 {\cal D}_m(c,D)&=-\frac{8\sigma}{\pi}
        \left\{\frac{L_0(cD)}{4(m-1)}-\frac{D L_0 c}{12}\right\}.
 \end{split}                                                        \tag{P.3}
$$
Here $\kappa$ is real. Remainders are small in every fixed $C^j(S^1)$ and after one $\lambda$ derivative. The assertion also holds for a baseline varying with $\lambda,\delta$ in fixed smooth charts and tending to a fixed smooth baseline in every required finite norm, including its first two parameter derivatives. In this version the coefficients on the right are evaluated at the varying baseline and a derivative differentiates both the baseline and the annular motion. Only finitely many chart and parameter derivative bounds are needed for any given output norm.

The quadratic term is relevant at $m=6$ but makes no contribution to the projection by $\Im(\bar c\,\cdot)$. In particular
$$
 \Im(\bar c\,{\cal D}_m(c,D))
   =-\frac{4\sigma}{\pi(m-1)b^2}
        \bigg(\omega D'-\frac{m-4}{6}\omega'D\bigg),
                \qquad \omega=\Im(\bar c c').                      \tag{P.4}
$$
This identifies a transport coefficient different from that of a direct jet in the order $m+4$ trace.

## P2. Bounds for localized perturbations

First hold the baseline fixed. In its flattened collar coordinates $(U,A,\theta)$ of E, namely $u=U+H(A,\theta), a=A+H(U,\theta)$, implement (P.2) by
$$
        (u,a)\longmapsto
       \big(u+\lambda F_\delta(A,\theta)\beta(U/\delta),
             a+\lambda F_\delta(U,\theta)\beta(A/\delta)\big),
$$
where $\beta=1$ near zero, supported in $[0,1/2)$ on the nonnegative axis. The angular variable is unchanged. Denote the displacement per unit parameter by $V$. Its support lies at $c_0\delta<r<C_0\delta$ for fixed constants $0<c_0<C_0$ and $r^2=u^2+a^2$. The first derivatives are $O(\delta^{m-4})$, also with any fixed number of $\theta$ derivatives in these charts. The scaled derivatives $\delta\partial_U,\delta\partial_A$ preserve all these bounds. Use the weighted equation (E1) in this collar. One can realize it in the global weak problem by conjugating with the factor $\sqrt{\rho/b}$ near the seam, continued as a smooth positive multiplier equal to one away from the seam and near the enclosing sphere. The change in the weak problem is entirely local.

Pull the perturbed field back by this displacement. For a complex perturbation parameter $z$ in $|z|\le \epsilon\delta^{4-m}$, $\epsilon$ sufficiently small, the pulled-back operator is an analytic small perturbation of the baseline by the Jacobian formulas. For real parameters it is the exact exterior equation. As in O2, the truncated outgoing inverse is uniformly bounded and the incident datum on the enclosing sphere does not change. The unperturbed field and all its tangential derivatives have $H^1$ norm $O(\delta^2)$ on the perturbation shell by the leading degree in E. It follows that the difference of the pulled-back fields has $H^1$ norm $O(\delta^2)$ throughout the truncated domain on this parameter disk. The same holds after any fixed number of angular derivatives in a smaller fixed collar. In fact the right side of the difference equation is the changed form acting on the old field, supported on the shell, with angular derivatives bounded by $C_j\delta^2$ as divergence-form data. Apply angular difference quotients in the baseline chart as in (E10). The coefficient commutators are bounded uniformly in $\delta$ since only angular derivatives of first derivatives of the displacement occur, and the localized energy estimate closes by induction.

Let $Y_j^{\rm mat}$ be the coefficient of $z^j$ for $j\ge1$, with no extra factorial. Cauchy's estimates give
$$
        \|Y_j^{\rm mat}\|_{H^1}\le C(C'\delta^{m-4})^j\delta^2       \tag{P.5}
$$
and the corresponding estimates with finitely many angular derivatives in the collar. The same estimates hold in every fixed scaled $C^k$ on enlarged shells containing the motion and bounded away from the edge in scaled variables. To see this, on such shells scale both transverse variables by $\delta$ and retain $\theta$. Transverse gradient energy is invariant and the transverse $L^2$ bound follows from angular-section Poincaré in the wedge using the zero wall traces. The equation there has uniformly elliptic transverse principal part with bounded scaled derivatives. Tangential and mixed terms can be moved to the right as in (E11) using the already obtained angular bounds. The coefficients are uniformly smooth in the scaled variables, even on the parameter disk after taking $\epsilon$ small. The source for the pulled-back difference has the same scaled smooth bounds of order $\delta^2$ by E. The strip estimates of (E11), differentiation along the sides and solution for the normal second derivative give the stated bounds on smaller shells. The estimates are uniform up to their smooth faces. Cauchy's formula applies first in the energy topology and yields the stronger bounds by the local estimates or weak integration of the uniformly bounded derivatives.

The Eulerian first and second coefficients $Y_1,Y_2$ equal the material ones off the support and satisfy
$$
 \begin{split}
    Y_1&=Y_1^{\rm mat}-V\cdot\nabla W,\\
    Y_2&=Y_2^{\rm mat}-V\cdot\nabla Y_1-\tfrac12 V^{\mathsf T}\nabla^2 W V .
 \end{split}
$$
All derivatives here are in $(u,a)$ at fixed $\theta$. Thus (P.5) and the scaled shell bounds persist for $Y_1,Y_2$, by the scaled bounds on the original field. Each solves (E1) on the baseline domain in the collar. Differentiating the exact Dirichlet trace gives on the positive face
$$
 Y_1=-F_\delta W_a,\qquad
 Y_2=-F_\delta (Y_1)_a-\tfrac12 F_\delta^2 W_{aa},                   \tag{P.6}
$$
and the reflected formulas hold on the other face. In particular the coefficients of these Eulerian fields at the seam are identical to those of the material derivatives there. The equalities use deformation by the straight graph displacement (P.2), with no alteration of the incident field.

We record a direct consequence of the strip proof for extracting coefficients close to the edge. Suppose an even field $Y$ solves (E1) on $r<c_0\delta$, has zero wall traces there, and the energies of the requisite flattened angular derivatives are bounded in norm by $E_0$. For $l\le m$ the extracted free amplitudes satisfy
$$
             \|c_l[Y]\|_{C^k}\le C_k\delta^{-l}
                         (1+|\log\delta|)^N E_0                    \tag{P.7}
$$
for a finite $N$ depending on the extraction order. Indeed rescale $r=\delta R$. The rescaled graph $H(\delta s,\theta)/\delta$ is uniformly smooth in the required finite norms. The scaled equation has angular and potential operator $\delta^2 L(\delta T)$ where $T=t/\delta$. No inverse power of its angular coefficient is needed. The input to (E11) is provided directly by the assumed tangential energy, and the strip equation and all subsequent estimates in E use only transverse ellipticity and upper bounds for the other coefficients. The transformed scaled $L^2$ bound in the inner collar follows from the zero-trace Poincaré inequality in angular sections as above. Thus all scaled log coefficients through degree $m$ are bounded by $C_k E_0$. Undoing $\log r=\log\delta+\log R$ gives (P.7).

Apply (P.7) to (P.5), or to the Taylor remainder by summing the energy estimates on $|z|$ bounded. For $l\le m-4$ all changes are $O(\delta^2(1+|\log\delta|)^N)$. At $l=m$, terms from order two on are $O(\delta^{m-6}(1+|\log\delta|)^N)$ and from order three on $O(\delta^{2m-10}(1+|\log\delta|)^N)$. These estimates allow one derivative on bounded parameter intervals. It remains to calculate the linear term at all $m$ and the quadratic term at $m=6$.

## P3. A local singular test with an integrable residual

For any smooth periodic test $\psi(\theta)$ construct a local even function $K$ with zero face traces, supported in the collar, starting as
$$
 K=r^{-m}\psi\cos(m\varphi)+
 r^{2-m}\left(\frac{L_0\psi}{4(m-1)}\cos(m\varphi)
              -m h_3\psi\cos((m-2)\varphi)\right)
           +O_{\rm ann}(r^{3-m}(1+|\log r|)^N).                    \tag{P.8}
$$
Here $\varphi=\arg(t+ix)$ and $h_3=1/(4b^2)$. The residual $(\Delta_{t,x}+L(t))K$ is in $L^2$ in the collar. To construct $K$, use the angular recurrence (E13) from degree $-m$ through degree $2$. There is no degree $1-m$ correction since the faces have no quadratic wall term and the first lower-order operator is of relative degree two. The particular coefficient at $2-m$ follows from $(2-m)^2-m^2=-4(m-1)$. The leading wall error at that order is $\sigma m h_3\psi$ and $\cos((m-2)\pi/4)=\sigma$, giving the other term in (P.8). At higher orders the same polynomial-in-log recurrence works at negative resonant degrees by invertibility of $2l+\partial_{\log r}$ on polynomials for $l\ne0$. Degree zero has no Dirichlet angular kernel. Choose any fixed zero convention for free terms. Subtract the remaining equal traces on the two actual faces as a function of $(r,\theta)$ constant in $\varphi$. These traces are $O_{\rm ann}(r^3(1+|\log r|)^N)$ since the two faces can be parametrized by $r$. A smooth radial cutoff then gives the claimed test. Its residual is $O_{\rm ann}(r(1+|\log r|)^N)$ near zero. All these constructions are linear combinations of finitely many $\theta$ derivatives of $\psi$ with smooth coefficients away from the edge and the indicated bounds after fixed angular differentiations of the coefficients.

For $Y=Y_1,Y_2$ apply Green's identity on a collar cut at $r=\epsilon$, with volume $du\,da\,d\theta$ in (E1) and bilinear pairings. The conormal on the positive arm times the coordinate measure is $(H_u\partial_u-\partial_a+\rho^{-2}H_\theta\partial_\theta)\,du\,d\theta$. Since $K$ vanishes there, its conormal is $-(1+H_u^2+\rho^{-2}H_\theta^2)K_a$ in this measure. The two arms contribute equally. At the inner cylinder the constant term involving $c_m[Y]$ in the integral of $K\partial_\nu Y-Y\partial_\nu K$ is
$$
 -2m\int_{-\pi/4}^{\pi/4}\cos^2(m\varphi)\,d\varphi
             \int \psi c_m[Y]\,d\theta
                   =-\frac{m\pi}{2}\int\psi c_m[Y]\,d\theta .
$$
All other constant terms are finite differential pairings with free coefficients of strictly lower degrees. Indeed insert E through order $m$ and (P.8) with its finite continuation, expanding the angular endpoints at $r=\epsilon$. The only occurrence of $c_m[Y]$ uses the leading term of $K$ and the constant endpoints. Powers below zero or logarithms at exponent zero cancel in the integrated identity since the remaining integrals have limits. The contribution of all other constant terms tends to zero with $\delta$ by (P.7). The bulk residual paired with $Y$ tends to zero by (P.5). Therefore
$$
 \int\psi c_m[Y]\,d\theta=
        \frac4{m\pi}\int Y(u,H,\theta)K_a(u,H,\theta)
                     (1+H_u^2+\rho^{-2}H_\theta^2)\,du\,d\theta+o(1).
                                                                    \tag{P.9}
$$
Here the error is small in any fixed $C^j$ as a function paired against $\psi$. For the finite lower terms integrate derivatives of $\psi$ by parts on the circle and use (P.7) at higher angular orders. For the bulk residual first pull the integration back to the fixed quadrant, transfer the finite angular derivatives of $\psi$ there and use Cauchy–Schwarz, (P.5) and angular Sobolev embedding. This gives the bound directly in the indicated strong norms.

On the true positive wall,
$$
 \begin{split}
 K_a&=m\sigma u^{-m-1}
        \left(\psi+\frac{u^2L_0\psi}{4(m-1)}
              +O(u^3(1+|\log u|)^N)\right),\\
 W_a&=2cu-\tfrac16 u^3 L_0 c+O(u^4),\qquad W_{aa}=O(u^2).
 \end{split}                                                        \tag{P.10}
$$
Indeed the angular derivative of the last cosine in (P.8) vanishes on the straight face, and evaluation of the leading derivative at $a=H=O(u^3)$ instead of zero gives only relative order four because the leading harmonic is odd across the straight face. For $W$ the degree-three term vanishes and degree four is
$$
       -\tfrac1{12} L_0 c\,r^4\cos(2\varphi)+2c h_3 r^4\cos(4\varphi).
$$
The second term has zero normal derivative at the straight face. These formulas prove (P.10).

Substitute $Y_1$ from (P.6) into (P.9), noting the metric factor is $1+O(u^4)$. The order $\delta^{-2}$ term vanishes by the first moment in (P.1), there is no order $\delta^{-1}$, and the next term is
$$
    -\frac{8\sigma}{\pi}\int D\left(
                     \frac{c L_0\psi}{4(m-1)}
                    -\frac{\psi L_0 c}{12}\right)d\theta .
$$
Moving $L_0$ onto $cD$ gives the first linearly varying term of (P.3). The shell remainder in (P.10) contributes $O(\delta(1+|\log\delta|)^N)$ with any prescribed number of angular derivatives after the same integrations by parts.

## P4. The real quadratic correction

Let $m=6$. On compact meridian annuli in scaled variables $s=u/\delta,\ v=a/\delta$ the functions $\delta^{-4}Y_1$ converge, up to the moving sides and with every fixed number of derivatives in scaled charts, to
$$
                        c(\theta)D(\theta)\,{\cal U}(s,v) .
$$
The real function $\mathcal U$ is harmonic on the positive quadrant, has finite transverse Dirichlet energy, and traces $-2s\chi(s)$ and its reflection. In fact the estimates of P2 give local smooth compactness on the annuli containing the displacement. On any other fixed scaled annulus the same estimates follow from (P.5) and the scaled transverse equation on a larger annulus with zero traces, or with traces given by (P.6) using a smooth lifting. The transverse $L^2$ bound on annuli with nonzero trace follows by subtracting the displayed displacement term $V\cdot\nabla W$ from the zero-trace material coefficient. The coefficients of the meridian equation tend to those of the flat Laplacian, with the other terms suppressed by $\delta^2$. The boundary limit follows from (P.6) and (P.10). The total transverse gradient energy in the limit is finite by (P.5) and scaling, also at each $\theta$ by the angular estimates.

For existence of the finite-energy profile, lift the indicated compact traces in an annulus and solve for the zero-trace correction on the infinite strip in $\log\sqrt{s^2+v^2}$ and the polar angle. Dirichlet energy is invariant under these coordinates and angular Poincaré gives coercivity. Uniqueness of a finite-energy solution follows by the same argument for the difference, which lies in $H^1$ on the strip by Poincaré. This proves convergence of the entire scaled family. In particular on the moving positive wall
$$
      \delta^{-3}(Y_1)_a(\delta s,H(\delta s,\theta),\theta)
            =cD\,{\cal U}_v(s,0)+o(1)
$$
on the support of $\chi$. In (P.6) the $W_{aa}$ term is $O(\delta^8)$. Thus (P.9) for $Y_2$ gives precisely the additional term in (P.3) with
$$
             \kappa=-\frac{4\sigma}{\pi}
                         \int s^{-7}\chi(s){\cal U}_v(s,0)\,ds
                    \in\mathbb R.                                 \tag{P.11}
$$

Finally consider varying baselines as in P1. Label the baseline parameter separately by $\tau$ while taking the Taylor expansion in the annular amplitude $z$. Throughout P2–P4 the estimates at the indicated sizes, before passing to limits, hold also with up to two derivatives in $\tau$ in fixed flattened coordinates. For precision, the unperturbed family and its derivatives are bounded in energy by differentiating the truncated inverse in fixed charts. Estimates in E for the coefficients and scaled strip remainders can be differentiated with respect to smooth charts. One way to see the bounds is to extend the baseline graph in a small complex ball of the required finite mixed norm, use the accretive strip estimates and analytic substitutions in the proof of E, and apply Cauchy's estimates. The same reasoning applies to (P.7) using the rescaled collar. The small size on the perturbation shell persists for the unperturbed fields and their derivatives by the degree-two start in E. For (P.5) pull back simultaneously by the baseline chart and the shell motion above. Even on its complex amplitude disk, the changed form, minus the baseline form, and its baseline derivatives have bounded coefficients supported on a fixed scaled shell, since the motion was defined in the baseline coordinates. Differentiating the inverse difference equation therefore retains the $O(\delta^2)$ energy bound. With the angular difference quotients and scaled shell estimates already proved, this gives the same bounds for derivatives through order two in $\tau$. Equivalently all the bounds through (P.7) before taking real angular projections hold on a small complex baseline neighborhood. The shell cutoffs are functions of the fixed chart variables, and the chosen baseline inverse stays invertible there.

The Green identity (P.9) is only needed on real baselines. Its lower and bulk terms and (P.10) have the same derivative bounds by the explicit finite constructions and integration in the baseline charts. The sole compactness limit in P4 holds in $C^1$ of the real baseline parameter by the two-derivative bounds and uniqueness of the limiting profile. For example every subsequence admits a further subsequence converging on compact scaled annuli with one parameter derivative by the uniform estimates and Arzelà–Ascoli. Its values are fixed by the preceding uniqueness argument, hence so is its derivative. Take $\tau=\lambda$ in the real family after evaluating the Taylor expansion at $z=\lambda$. This proves the varying-baseline statement. Formula (P.4) follows from $\Im(\overline c\, c'')=\omega'$.



## D4. The two-ball background and reference center

Let $r_*$ be the unique root of $\sin r-r\cos r=0$ in $(\pi,3\pi/2)$. The Dirichlet ball of radius $r_*$ at frequency one has exactly one lower eigenvalue, then the degree-one angular triplet at one and a strict gap above it. Indeed the radial sector has eigenvalues $j^2\pi^2/r_*^2$, $j\ge1$. The degree-one regular radial function at frequency one is $(\sin r-r\cos r)/r^2$, positive before its first root $r_*$ by the derivative $r\sin r$ of its numerator. The higher angular sectors have strictly larger first eigenvalues by the positive increase of the angular potential $l(l+1)/r^2$ in the radial Rayleigh quotient. Each function in the triplet extends to an entire Helmholtz solution decaying at spatial infinity, for example by differentiating the translated regular radial solution $\sin r/r$.

Use the central construction O2. Instead of the three attachments of O3, take one ball centered at $(R,0,0)$ and its reflected partner at $(-R,0,0)$, initially of radius $r_*$. The background now consists of these two balls alone. Its jets $C+D_z z$ at zero have $\Im(\overline C D_z)\ne0$ for a choice $12<R<14$. Indeed the analytic translation argument in O3 applies on $R>10$ and the same limiting value at infinity is one. The two reflections $M,J$ still hold for this background. Thus O2 and the return estimate of O3 give (O.4)–(O.6) for this new construction, with the corresponding constants of the two-ball problem, at sufficiently small fixed $b$. Also choose $b$ small enough that the entire negative half of the central union has first Dirichlet eigenvalue greater than $2$, by containment in a ball of radius $O(b)$. All inequalities can be retained with strict room.


## R2. Shape derivative at the ball

At the ball of radius $r_*$ itself the unit-level triplet has an orthonormal basis with normal derivatives $a n_i$ for the three coordinate functions of the unit normal and a common real $a\ne0$. This follows from the regular radial degree-one solutions and the simple zero of the radial factor. The first splitting matrix at this ball for a real outward normal displacement $v(n)$, by the energy-minus-mass differentiation of O8, is
$$
             -r_*^2 a^2\left(\int_{S^2} v(n)n_i n_j\,dS\right)_{ij}.
$$
Only this formula at the undeformed ball is used in F2. The ball here has radius exactly $r_*$ before the separate connections and tunings in F2.

## R4. Uniform retuning argument for varying Dirichlet domains
We give the argument with a limiting interior domain $B_*$ and a doublet. Here the degenerating parts outside that domain are assumed to have volume tending to zero. In F2 below the central part instead has a fixed positive volume for each fixed $b$, so one uses the separated direct sum and the independent energy gap of that part as in O4, and the triplet replaces the doublet. The frame proof applies with the corresponding dimension and the indicated parity restriction on the matrix entries.

First omit the restoring deformations. Each fixed-index Dirichlet eigenvalue of $Q_\tau$ tends to the corresponding one of $B_*$. To verify the upper bound, use compactly supported approximations to the limiting eigenfunctions inside $B_*$. For the lower bound use bounded-energy zero extensions into $D$ and strong $L^2$ compactness. A weak limit vanishes almost everywhere outside $B_*$ since the layer and tube have volume tending to zero and the interior domain tends to $B_*$ off its boundary. Thus the limit belongs to $H^1_0(B_*)$, and the min-max lower bound follows. Interior tests give the actual limiting eigenvalue equations. Along subsequences, normalized eigenfunctions converge strongly also in the extended $H^1_0(D)$ norm since the gradient norms converge to those of the limits.

Choose three fixed smooth compactly supported deformations on a patch of the interior piece disjoint from the pole and the equator as in R2. They are given by a common small ambient diffeomorphism depending analytically on three real parameters near zero, with initial speeds the chosen independent speeds. Place a fixed small contour around one excluding every other limiting eigenvalue. For small $\tau$ the enclosed cluster has dimension two with a uniform gap to the other spectrum. We justify the uniform matrix correction at this possibly split starting cluster.

Use the energy norm on $H_0^1(Q_\tau)$, uniformly controlling the mass norm by inclusion in $D$. On the contour the inverse of the energy-minus-spectral-parameter-times-mass pencil is uniformly bounded from the dual to the energy space. Indeed expansion in the Dirichlet basis gives the bound by $\sup_j\lambda_j(Q_\tau)/|\lambda_j(Q_\tau)-z|$ there. The pullback variation of the two forms is uniformly small for small parameters, with uniformly bounded derivatives through order two, by the common diffeomorphism. Thus the contour inverse and the spectral projection obtained by integrating it against the mass operator have uniform bounds through two derivatives. Start with frames in the unperturbed clusters converging to an orthonormal basis of the limiting doublet. One may obtain these by projecting the two limiting basis functions in ambient $L^2(D)$ onto the extended cluster, then orthonormalizing. Convergence and conditioning follow from the preceding compactness for every orthonormal pair of modes. The resulting frames converge strongly in energy by the same argument. Project the frames into the transported cluster, and mass-orthonormalize by the positive inverse square root of their two-by-two Gram matrix. These operations have uniform derivative bounds in a common parameter neighborhood.

Let $M_\tau$ be the energy matrix minus identity in these frames. It tends to zero at the parameter origin. Its differential there converges to the three-control matrix of O8 on $B_*$. Indeed differentiating the two forms on the fixed initial frames passes to the limit by energy convergence. Terms from varying frames are paired with energy minus mass on a cluster whose two eigenvalues tend to one. They are bounded by a constant times the maximum distance of those eigenvalues to one since the frame derivatives are bounded. Hence they tend to zero. On the limiting domain the differential is exactly the negative matrix of integrated normal derivative products from O8, invertible by the choice of speeds. The uniform second derivative bound now gives a zero of $M_\tau$ at parameters tending to zero. Explicitly, subtract from the parameters the residual multiplied by the inverse derivative at the origin. On a sufficiently small fixed ball this is a contraction with factor below $1/2$ for all small $\tau$ and with center drift tending to zero. This fixes the entire cluster at one, with the strict neighboring gaps preserved.



# A prototype for the actual two-phase rim equation

## F1. Variables and the target

This and the following rim chapters have a different target from the logarithm test. Here the leading amplitudes on **both** sides of $\Sigma$ are those of the actual problems on the very same finite geometry. The outer problem uses the prescribed pure wave, and the interior one uses the genuine Dirichlet modes at one. We seek equality as functions on the entire edge, with no prespecified angular band. The coordinate conventions and signs below apply only to the rim chapters.

Use the one-seam geometry with $\rho=(y^2+z^2)^{1/2}$ and $z+iy=\rho e^{i\theta}$. In a central neighborhood of size $b$, scale all lengths by $1/b$. Write
$$
 X=x/b,\quad R_c=\rho/b,\quad T=R_c-1,\quad
           u=(T+X)/\sqrt2,\qquad a=(T-X)/\sqrt2 .
$$
The scaled wall is $a=h(u,\theta)$ with fluid $a>h$. The unscaled wall is $H(s,\theta)=b h(s/b,\theta)$. The five-jet of $H$ is fixed as in O1, so
$$
                  h(u,\theta)=u^3/4-\sqrt2\,u^4/192
                                  +b^2u^5/120+O(u^6).
$$
All geometries in these chapters are $J$-symmetric, so the chosen data are even in $\theta$. Use the real and imaginary parts of $Z$ as a real column. An invertible real matrix $T_b$ on this column will provide well-conditioned local coordinates for the two phases. In formulas identifying a real pair with a complex number, multiplication by $i$ is the real quarter turn of the pair. The change $T_b$ is used only for comparison. We do not change the incoming wave in the physical problem.

For the exterior let $(p,q)=(u,a)$ and $W_E=\sqrt{R_c}\,T_b(\Re Z,\Im Z)^{\mathsf T}$. For the chamber let $(p,q)=(-u,a)$ and $W_Q=\sqrt{R_c}\,(\Psi_0,\Psi_1)^{\mathsf T}$ with a chosen pair of real Dirichlet modes. The equations near the edge have the form
$$
 \left(\Delta_{p,q}+b^2+(1+T)^{-2}(\partial_\theta^2+1/4)\right)W=0,
 \qquad T=(q\pm p)/\sqrt2,                                      \tag{F.1}
$$
with plus for the exterior, minus for the chamber. Both cut out right angles between smooth walls, with zero value on them. Write their leading terms as $2c_E pq$ and $2c_Q pq$, respectively. The desired equation here is
$$
                             c_E=c_Q .                           \tag{F.2}
$$
The physical chamber pair for comparison in the original real coordinates is $-T_b^{-1}(\Psi_0,\Psi_1)^{\mathsf T}$. The minus sign compensates for $p=-u$ in the chamber. Thus (F.2) equates the two leading conormals in the **same** direction through $\Sigma$, in both original quadratures.

We shall use the following local consequences of the edge proof E. They also hold without transverse interchange symmetry. In the chamber use the flattened quadrant with the separate graphs of the two walls. The coefficient and tangential estimates (E9)–(E11) are unchanged with separate graphs. In (E12) use all the angular Dirichlet frequencies $2,4,6,\ldots$ on an interval of width $\pi/2$. Unequal face traces are lifted by linear interpolation in the angular variable instead of a constant lift. The polynomial-in-log inversion (E13) works at each of those frequencies by the same scalar inversion on its simple kernel. No symmetry across the bisector is used in these replacements. In particular the coefficients through degree four, their fixed angular derivatives and the finite remainder estimates are bounded by the local $H^1$ norm on a larger scaled tube for bounded graph norms. Analytic dependence on pulled-back forms follows exactly as in E. The degree-four calculation is given explicitly in the next chapter.

Throughout take a sufficiently high **fixed finite** collar norm, denoted by $\mathcal X$. It is the $C^K$ norm in $(u,\theta)$ including mixed derivatives of total order at most $K$, on even-in-$\theta$ perturbations $H_1$ compactly confined to a fixed smaller collar and with zero jets at $u=0$ through order $K$. All actual steps will use smooth perturbations flat at zero. One can take $K$ larger than all the finitely many derivative orders used for E through degree four, and for the local singular test below through degree two with ten angular derivatives of its coefficients. No increasing sequence of these norms is needed for the angular tail argument. We use nested fixed scaled collars, always well away from the axial neck. The exact quadrant pullback adding the two graph displacements in the two transverse coordinates, with cutoffs away from the corner as in O2, is a bounded extension into ambient charts. All pullbacks can be chosen equivariant under simultaneous rotations of the angular variable, geometry and data.

## F2. A small central receiver and one nearly spherical end

Use the rotational central pair of O2 and attach a single ball at $(R,0,0)$ along the $x$-axis by a straight thin round tube, with the reflected negative ball and tube as in D4. For now the radius of the spherical end is $r_*$ of D4 and the tube radius is $\eta$ in physical units. The positive-side attachment is on $A$ and the negative one on $B$. The chamber consists of the central crescent, the negative tube and the negative ball. In the $1/b$ scaling the central part has fixed shape up to the analytic $b^2$ dependence, with a connected meridian and a nonempty negative-axis segment inside it. The central radial functions are $\exp L_b(v)$ and $\exp L_b(-v)$ with strict ordering on the open hemisphere. These facts give the connected meridian and an axial segment between the two negative poles. The tube joins at the further pole of this segment. The end flares may use fixed scaled profiles as in O4 in $O(\eta)$ neighborhoods of the attachment points, smooth and rotational. In particular the straight tube length is $L_b^*+O(\eta)$ where $L_b^*>0$ is the distance along the axis between the unconnected pole points.

At fixed small $b$, let $\eta\downarrow0$. The complete cluster of the chamber at one in the limit is the three-dimensional first angular triplet of the negative ball. The central chamber has first eigenvalue greater than two. As in O4 and R4, Dirichlet zero extension, compactness and the min-max principle give convergence of the eigenvalues and strong energy convergence of projected frames to the limiting triplet. Hence there is one lower eigenvalue, a three-level cluster and a positive gap to the rest. These two gaps can be bounded below independently of small $b$ by taking $\eta$ sufficiently small depending on $b$. The perturbations below always respect the *whole* cluster.

Take four fixed smooth end deformations near the negative sphere on an annulus away from both its axial poles, with corresponding reflected displacement of the positive end. At the spherical limit the differential of energy minus mass on the triplet uses products of $n_x,n_z,n_y$ by the calculation in R2, in that order, even-even-odd under $J$. The four independent products for the allowed symmetric matrix entries are $n_x^2,n_z^2,n_y^2,n_xn_z$. Choose two rotational speeds on the end annulus to distinguish $n_x^2$ and $n_z^2+n_y^2$, a cosine first harmonic for $n_xn_z$, and a cosine second harmonic for $n_z^2-n_y^2$. They can be chosen with an invertible derivative: writing $n_z=\sqrt{1-n_x^2}\cos\theta$ and $n_y=\sqrt{1-n_x^2}\sin\theta$ proves this by ordinary angular integration and independence of $n_x^2$ and $1-n_x^2$ on any open latitude interval. Use ambient displacements in fixed charts of finite angular bandwidth in the rotating cylindrical frame.

First keep axial rotation symmetry and use just the two rotational speeds. On the cluster the rotationally invariant line and the rotating plane persist, by equivariance of the projection and its isomorphism with the limiting triplet. The two scalar eigenvalues can be returned exactly to one with parameters tending to zero, by the uniform contour and form argument of R4 on the two sectors. In detail the form inverse on an isolating contour and its first two derivatives are uniformly bounded using the Dirichlet basis and the fixed end charts. The projected mass-normalized frames converge in energy, and the differentiated energy-minus-mass matrices converge to the limiting shape matrix since the frame derivative terms are bounded by the shrinking distance of the cluster to one. Therefore the two-by-two derivative tends to the indicated invertible matrix. The uniform second derivative bound gives a zero by contraction in a small parameter ball as in R4. We call this the **base geometry** at $(b,\eta)$. Its four-control derivative for subsequent $J$-even changes is uniformly invertible, and its full Dirichlet spectrum at one is exactly a triplet.

## F3. Exterior normalization and a uniform local inverse

Choose $12<R<14$ as in D4 for the two-ball background, so the origin coefficients in $C+D_z z+O(|(x,y,z)|^2)$ satisfy $\Im(\overline C D_z)\ne0$. First remove the tubes. Take $T_b$ carrying the mean and the first cosine coefficient of the real pair of *scaled* central exterior amplitudes of this disconnected geometry to $(1,0)^{\mathsf T}$ and $(0,1)^{\mathsf T}$. By (O.4) this is well defined with
$$
                 \|T_b\|\le C'/b,\qquad\|T_b^{-1}\|\le C',
\qquad
                 c_E=1+i\cos\theta+O_{C^j}(b)                      \tag{F.3}
$$
in the pair notation for every fixed $j$. The entire transformed field in a bounded scaled central neighborhood has bounded $H^1$ norm there. Indeed the expansion behind (O.2)–(O.4) holds in this local energy norm before extraction. Its leading term is $C$ times a real static solution and the remaining field is $O(b)$. Since the mean of the untransformed coefficients is $A_0 C+O(b)$ with $A_0>0$, $T_b$ acts boundedly on $C$. This proves the assertion. The same estimate holds for small complex rotations of the incident data about the $x$-axis in the complexification of the real pair. The two-ball and central disconnected bodies are rotational, so the constant background value $C$ at the origin is unchanged by real rotations and hence by analytic continuation. The incident real pair on any fixed physical enclosing sphere is uniformly bounded under these complex rotations. In the shrinking central scale the linear and higher background terms cost $O(b)$ as before, uniformly by the same exterior inverse. No observation or physical comparison uses a changed incidence.

Here and below a local inverse takes a forcing on a fixed scaled central collar, acting on $H^1$ tests there with the required Dirichlet traces, to the solution restricted to a fixed scaled central collar. The weak input in physical energy units is $b$ times that scaled functional, since the gradient form scales by $b$. Collars can be nested arbitrarily within a fixed central region separated from the attachments. All estimates hold also for the conjugated equation (F.1), since the scaling multiplier $\sqrt{R_c}$ and its reciprocal have bounded derivatives there. Choose them equal to one outside a slightly larger central region where necessary.

For the disconnected exterior the local outgoing inverse, **before** application of $T_b$, is a real static local inverse acting separately on each quadrature plus $O(b)$ in the indicated dual-energy to energy norm. To verify this, first solve on the central obstacle alone at scaled frequency $b$ on a scaled enclosing sphere. O2 gives this estimate by the multiplier expansion and the analytic $b^2$ shape. The outgoing field generated by any such forcing has bounded Cauchy norms on that sphere, using a slightly larger empty annulus or the exact outgoing multiplier. Its trace on the remote balls is $O(b)$ in $H^{1/2}$ by the same representation and derivative bounds used for (O.4). The return field is $O(b)$ in the scaled central region by the fixed two-ball inverse and the central inverse, and subsequent returns are bounded by the convergent series. This proves the local operator estimate. Conjugating the two-component operator by $T_b$ leaves its real static part unchanged and keeps the norm of the remainder bounded. Thus the normalized local inverse is bounded uniformly for small $b$.

For fixed $b$ the localized untransformed inverse of the connected base converges in operator norm on these collars to the disconnected one as $\eta\downarrow0$. We detail the norm conclusion in addition to the weak convergence in O4. The truncated outgoing inverses are uniformly bounded at fixed $b$ by the same contradiction proof with zero extensions and the segment cutoff of O4: a normalized homogeneous limiting sequence with right sides tending to zero has zero weak limit and then zero norm by the common Gårding bound. For an arbitrary bounded sequence of local input functionals one can pass to a weakly convergent subsequence of them on the unchanged collar. On both geometries the solutions have the same weak limit, using the segment cutoff for test density, weak compactness and limit uniqueness. Their difference solves the homogeneous equation with zero wall traces on the common central tube because the local right sides are identical. Compactness in $L^2$ followed by a cutoff energy estimate gives strong local $H^1$ convergence of the difference on the smaller collar. This proves norm convergence by the sequential criterion.

It follows by taking $\eta$ small depending on $b$ that the normalized local inverse on the connected base is bounded by a common constant. The normalized base fields themselves retain the preceding local energy bounds and (F.3), including an $O(b)$ error, by the same convergence, E and the compact family of rotated incident data. Enlarge the fixed constants if necessary. For fixed $b$ all other inverse blocks between the two end control regions and the central collars in these units are bounded by a constant $C(b)$ independent of small $\eta$ by the truncated inverse bound. These latter constants need not be uniform in $b$.

## F4. Two different exponential rates in the neck

Let $j_0,j_1$ be the first positive zeros of $J_0,J_1$. We need
$$
                    j_1<2j_0 .
$$
For completeness $j_0>2$: for $0\le z\le2$ the series for $J_0$ with $v=z^2/4$ is bounded below by $1-v+v^2/4-v^3/36>0$. At $z=4$ the series for $2J_1(z)/z$ has the strictly negative upper bound $1-4/2+16/12-64/144+256/2880$ by the decreasing tail. Thus $j_1<4$. The usual ordering $j_0<j_1$ also follows by $J_0'=-J_1$ and $(zJ_0')'=-zJ_0$ before the first zero. Choose
$$
                  j_1/2<\alpha<j_0,\qquad j_1<\beta<2\alpha .      \tag{F.4}
$$
The constants below are uniform in sufficiently small $\eta$ for fixed $b$ unless stated otherwise.

Every unit $L^2$ Dirichlet mode at one on the base geometry has physical $H^1$ norm on the central part bounded by
$$
                        C(b)\exp(-\alpha L_b^*/\eta).              \tag{F.5}
$$

For the proof choose $\alpha'$ strictly between $\alpha$ and $j_0$. In the straight tube let $s$ increase from the sphere end toward the central part. Use a multiplier $\phi$ equal to $e^{\alpha's/\eta}$ times a cutoff rising from zero to one in the first $O(\eta)$, constant at its final value from the last straight section throughout the central part. It vanishes upstream. Testing the eigenmode $\psi$ against $\phi^2\psi$ gives
$$
      \int|\nabla(\phi\psi)|^2-\int|\phi\psi|^2
                                     =\int|\nabla\phi|^2|\psi|^2 .
$$
The support has volume $O(b^3+\eta^2)$, so the mass is bounded by $C(b^3+\eta^2)^{2/3}$ times the gradient energy by the whole-space Sobolev inequality after zero extension. Past the initial cutoff the right side costs at most $(\alpha'/j_0)^2$ times the gradient energy by the transverse disk Poincaré inequality. In the initial cutoff it costs at most a fixed constant times the original energy by the same inequality. The disk eigenvalue $j_0^2/\eta^2$ follows from the positive radial Dirichlet ground mode $J_0(j_0\rho/\eta)$. For small $b$ and then $\eta$ absorb these terms to obtain a bounded weighted energy, proving (F.5). The estimate continues to hold under small real changes confined to the central region and the far controls if the eigenvalue remains one and the straight tube stays fixed.

The converse estimate we need concerns just the two base even modes. Write them as $U_0(x,\rho)$ and $U_1(x,\rho)\cos\theta$, with unit three-dimensional $L^2$ norm. Select their signs as below. We claim their leading scaled coefficients in (F.1) are positive constants $a_0,a_1$, with the cosine factored out in the second case, satisfying
$$
             a_i\ge c(b)\exp(-\beta L_b^*/\eta),\qquad i=0,1.       \tag{F.6}
$$
After division by $a_i$, the scaled fields have uniformly bounded local $H^1$ norm on a fixed seam neighborhood, independently of small $b$ and sufficiently small $\eta$.

To see this, use the rotational variable $\rho$ in the meridian, and for order $i$ lift $U_i/\rho^i$ to the rotational domain with $2i+2$ transverse coordinates instead of two. In the interior it solves the ordinary Helmholtz equation in dimension $2i+3$ at wave number one, by the radial identity
$$
  (\partial_\rho^2+\rho^{-1}\partial_\rho-i^2/\rho^2)(\rho^i V)
       =\rho^i\big(\partial_\rho^2+(2i+1)\rho^{-1}\partial_\rho\big)V .
$$
At the axis smoothness of the original solution and its rotation character give the smooth even radial extension for the quotient. This follows also by taking Taylor expansions in the transverse Cartesian variables and using the order-one component or the invariant component at each degree. The same reasoning in smooth invariant charts applies at smooth boundary poles. The letter $i$ in this radial identity is an integer index.

Cut the negative sphere by a fixed plane perpendicular to the axis a small distance inside its pole facing the tube. On this section each lifted eigenmode is positive in the interior and vanishes with a strict inward derivative at the rim after the indicated sign choice. Indeed the limit modes are the first angular modes of the ball pointing along the axial coordinate and the transverse $z$ coordinate. Their radial factors are strictly positive inside and vanish simply on the ball. The axial component has a strict sign on the section and the transverse order-one factor after division by $\rho$ is positive there. On a neighborhood of the section the smooth convergence of the eigenmodes, including up to the unchanged smooth boundary or its small end adjustment, follows from energy convergence and local smooth elliptic estimates. It persists for the divided factor by the above smooth quotient, or by integrating its Cartesian derivative from the axis.

The portion downstream of this section has first Dirichlet eigenvalue greater than one also in the lifted dimensions. Its volume can be made as small as desired by choosing the cap shallow, $b$ small and then $\eta$ small. Use the whole-space Sobolev inequality in the respective dimension on the zero extension. Thus comparison by testing with the negative part and the strong minimum principle for nonnegative solutions give positivity of each lifted mode in the entire downstream portion.

Fix $0<\vartheta<1$ so close to one that $j_1/\vartheta<\beta$. On the transverse disk of radius $\vartheta\eta$ just inside the straight tube at the sphere end, each lifted mode is bounded below by $c(b)\eta^N$ for some finite $N$. Here and at the other end only polynomial losses are required. To justify the estimate, start at a fixed interior point between the cut and the pole where the limiting mode is strictly positive. Along the inward normal axis toward the pole, the unaltered smooth spherical cap contains balls of radius a fixed fraction of the remaining distance to the pole up to distance $C\eta$. The scaled flares between there and the straight tube come from one fixed bend in the smooth transverse charts. After scaling by $1/\eta$ they contain a connected chain of interior balls of radii bounded below leading to the smaller transverse disk, whose distance from the wall in scaled units is positive. The same holds on lifting. A chain with geometrically decreasing sizes thus uses at most $C(b)(1+|\log\eta|)$ overlapping balls with fixed relative overlap. Interior Harnack for positive Helmholtz solutions has a uniform factor on such bounded balls, for instance by lifting with $e^t$ in one extra coordinate to positive harmonic functions. This proves the polynomial bound, also uniformly on that smaller disk. At the other end the same argument in the smooth attachment chart of the central body for fixed $b$ costs only another polynomial factor to reach a fixed interior point of the scaled central meridian. A finite chain within that meridian then reaches an interior point of the seam collar.

For the intervening straight cylinder restrict to transverse radius $\vartheta\eta$. The positive transverse ground mode normalized to maximum one has eigenvalue $j_i^2/(\vartheta\eta)^2$ in the lifted transverse dimension $2i+2$ by radial separation. A lower comparison is that mode times the entrance lower bound times
$$
       \frac{\sinh(\kappa_i(\ell-s))}{\sinh(\kappa_i\ell)},\qquad
       \kappa_i=\sqrt{j_i^2/(\vartheta\eta)^2-1}.
$$
Here $s=0$ is the selected entrance and $\ell=L_b^*+O(\eta)$ is the interval to the selected exit section. Comparison holds by the transverse eigenvalue and the nonnegative true values on the side and exit. At distance $\eta$ before the exit the bound on the axis is at least $c(b)\eta^N\exp(-j_i L_b^*/(\vartheta\eta))$. The other-end chain above, and returning from the lift at positive scaled radius, still give a lower bound by $c(b)\exp(-\beta L_b^*/\eta)$ at the fixed interior point. The strict gap in the exponent absorbs all polynomial losses.

We give local details relating an interior value to the edge coefficient with uniform constants. In the scaled meridian collar, away from the axis, remove the angular factor and multiply by $\sqrt{R_c}$. The positive factor $w_i$ solves a two-dimensional equation $\Delta w_i+V_i w_i=0$ with uniformly bounded $V_i=b^2+(1/4-i^2)/R_c^2$. The two faces are $q=f(p),p=g(q)$ with $f,g=O(s^3)$ uniformly in a smooth chart. On a sufficiently small fixed sector the function
$$
                   (q-f(p))(p-g(q))(1+p+q)
$$
has strictly positive image under $\Delta+V_i$, since the Laplacian is $2(p+q)+O(p^2+q^2)$. On an outer circular arc of the sector, $w_i$ is bounded below by a uniform positive multiple of its value at a fixed interior reference point times the distance to the faces. For the middle part use interior Harnack on fixed compact sets. Near the endpoints use uniform interior tangent disks at the open faces away from the edge. On the smaller concentric disks use Harnack, and on the outer annulus compare with a fixed positive radial solution of $\Delta v-Cv=0$ taking one on the inner circle and zero on the outer one, where $C\ge\sup|V_i|$. The inequality $(\Delta-C)w_i\le0$ gives the claim along the inward normals by the strictly positive inward derivative of that comparison. Thus a uniform multiple of the displayed barrier times the reference value is below $w_i$ by the small-sector comparison principle as in O2. The leading coefficient is at least a fixed multiple of that reference value by evaluating on the bisector. This proves (F.6).

For the reverse bound on a smaller collar one may use the following elementary boundary estimate. Normalize the positive lifted mode by its reference value, working in the scaled lifted domain. Its equation has wave number $b$. Multiply by $e^{bt}$ in one more variable and work in a compact piece of the resulting local cylinder. The positive harmonic function vanishes on the two faces. The chart has a uniform exterior cone and is uniformly bi-Lipschitz to an orthant times a tangential chart. At a point of distance $d$ to these faces in a smaller patch its value is bounded by $C d^{-M}$ for fixed $C,M$ from interior Harnack along a chain of $O(1+|\log d|)$ balls. Such a chain is obtained by doubling the distance to the faces toward the interior in the orthant chart, then joining a fixed interior neighborhood. Use finitely many angular patches on the lifted circle or sphere.

On each ball centered at a face point, contained in the larger patch, zero extension is nonnegative subharmonic. Indeed the positive part above any small positive level extended by zero is locally subharmonic across the faces by continuity and zero trace, and increases to that extension as the positive level $\epsilon$ decreases to zero. The error is between zero and $\epsilon$ everywhere, hence convergence is uniform and passage to the limit in the sub-mean inequality gives the subharmonic extension. Continuity up to the edge for each fixed mode follows from the expansion, or from the zero boundary cone barrier. The mean-value inequality and the uniform exterior volume fraction therefore bound the maximum in a ball of one quarter the radius by a fixed factor less than one times the maximum in the original ball. Iterate a fixed number of times to obtain a factor below $1/3$. If at an interior point of distance $d$ the value were $M_0$ very large, this would supply a point within $C' d$ with value at least $2M_0$. Repetition would stay inside the larger patch because the successive distances sum to at most a constant times $\sum_{j\ge0}(2^jM_0)^{-1/M}$ by the Harnack bound. Unbounded growth on that compact patch is impossible. This gives a uniform bound on the smaller collar. Returning from the lift costs only bounded ratios since $R_c$ stays away from zero there. A cutoff energy estimate gives the local $H^1$ bound after division by the leading coefficient. This completes F4.

## F5. Exact retuning with a uniformly controlled normalized frame

Take three fixed real smooth $L^2$ tests $\ell_j$ supported well inside the negative ball, of the corresponding rotation types, with a uniformly invertible matrix of pairings against the base triplet. One can cut off the limiting triplet radially inside that ball. Write $\ell w=(\int\ell_j w)_j$ and $J_\ell a=\sum\ell_j a_j$. None of the collar or end control motions reaches this support. The following variational system uses the Dirichlet space on the current domain and $L$ denoting energy minus mass, pulled back to the base for variations:
$$
                      Lw-J_\ell t=F,\qquad \ell w=a .              \tag{F.7}
$$
It has a uniformly bounded inverse near the base from the dual energy norm and Euclidean norm into the energy norm and Euclidean norm, in physical units. At the base, testing against the triplet first determines $t$ by the pairing matrix. The orthogonal complement is uniformly invertible by the spectral gaps using the Dirichlet basis as in R4. Its solution and then the triplet component are bounded, the latter from $\ell w=a$. The energy norm uniformly controls the mass by containment in one fixed ball. Under the central perturbations in scaled coordinates and the four far controls $r\in\mathbb R^4$, the variations of the pulled-back forms are small in operator norm uniformly since the physical Lipschitz displacement is small. Thus (F.7) remains invertible, also for small complexified parameters, by the Neumann series. Use complex bilinear continuation for the symmetric forms.

Let $P_j$ solve (F.7) with $F=0$, $a$ the $j$th coordinate vector. Their matrix of coefficients $t$ is
$$
                         M_{ij}=L(P_i,P_j)
$$
by testing against them. It is symmetric, with two-by-two even block and one odd entry for $J$-even motions. Its vanishing gives precisely the full triple at one: (F.7) with $M=0$ gives three independent modes, and any further mode with zero test pairings would violate invertibility. No adjacent spectrum can enter the cluster for small changes by the uniform form bound and min-max, or by the common resolvent contour.

At zero the derivative in the four distant control parameters is uniformly invertible by F2 and the bounded basis change. At arbitrary nearby parameters
$$
                       \dot M_{ij}=\dot L(P_i,P_j)                 \tag{F.8}
$$
since $\ell\dot P_j=0$. For a central graph perturbation $H_1$ alone, the change from the base solution $P_j^0$ in the physical energy norm is bounded by
$$
             C(b)e^{-\alpha L_b^*/\eta}\|H_1\|_{\mathcal X}
$$
by applying (F.7) to the form difference on $P_j^0$, supported centrally, and using (F.5). This argument works on the complex ball as well. Integrating (F.8) gives a bound $C(b)e^{-2\alpha L_b^*/\eta}\|H_1\|_{\mathcal X}$ for the matrix with $r=0$. Uniform bounds on form derivatives and (F.7) give uniform second derivative bounds for $M$, so a small base neighborhood independent of $b,\eta$ suffices for the implicit correction. Equivalently use the contraction in $r$ from the four-by-four derivative at the origin. The resulting analytic retuning satisfies
$$
                  |r(H_1)|\le C(b)e^{-2\alpha L_b^*/\eta}
                                                   \|H_1\|_{\mathcal X}.
                                                                    \tag{F.9}
$$
The bound is understood for small $b$ and then sufficiently small $\eta$ depending on $b$.

Use the even solutions of (F.7) on this restored geometry with the same fixed interior moments as those of the corresponding two base modes divided by $a_i$ from F4. Call this pair $\Psi(H_1)$. Its scaled local field has a uniformly bounded $H^1$ norm. To verify this despite the large global normalization, subtract the base pair in the pullback. The central form change on that pair costs at most $C\sqrt b\,\|H_1\|_{\mathcal X}$ in the physical dual energy norm by F4 and the gradient scaling. For the far part the global norm of a base member is at most $C(b)e^{\beta L_b^*/\eta}$ by (F.6). By (F.9) the far cost is at most
$$
             C(b)e^{-(2\alpha-\beta)L_b^*/\eta}
                                             \|H_1\|_{\mathcal X}.
$$
By (F.4) take $\eta$ sufficiently small that this is bounded by $\sqrt b\,\|H_1\|_{\mathcal X}$. Invert (F.7) and return to the central scaled collar. The factor in the local energy estimate is at most $C b^{-1/2}$, using the zero wall Poincaré bound on the fixed scaled collar, or the whole-space Sobolev inequality for Dirichlet extensions. This proves the claim uniformly, also for the complexified central graph.

We allow a further real invertible two-by-two matrix $B$ near identity acting on $\Psi(H_1)$, writing the resulting real pair as the two functions used in $W_Q$. This is a change of basis within the *true* chamber eigenspace. For the exterior at nonzero $H_1$ the central bounds of F3 also persist after (F.9). Here are details. On the base pulled-back geometry use two component fields normalized by $T_b$. The real local Dirichlet energy and mass variations commute with that constant matrix; the same is true of their complexification. In the central collar those variations have dual-energy norm bounded in scaled units by $C\|H_1\|_{\mathcal X}$ times the scaled local field norm. At the end the bound is $C|r|$ times the physical local norm. Use the base outgoing inverse on these two local form differences. Its central-to-central block is uniformly bounded by F3, and every other block has norm at most $C(b)$ as there. Eliminating the end block by its small self-interaction costs at most $C(b)|r|$ in the remaining central equation and source, with $C(b)$ allowed to increase. This is arbitrarily small by (F.9) for small $\eta$. The central self-interaction is absorbed in a common small graph ball. This proves a uniform central bound for the normalized true field and for the normalized local inverse on the changed geometry. It also bounds responses to distant smooth cap motions in the central collar by $C(b)$ times their size. The argument applies to the complexification of the real pair, using both outgoing and conjugate radiation as determined by the real system. Treating the real and imaginary normalized components as independent outgoing scalar waves would in general be incorrect.

We summarize the choices. There is a common radius $\epsilon_*>0$ and a prescribed fixed finite collar norm $\mathcal X$ such that for arbitrarily small $b>0$ and then sufficiently small $\eta>0$ the following hold.

* For $\|H_1\|_{\mathcal X}+\|B-\operatorname{Id}\|<\epsilon_*$ there are actual $J$-symmetric legal geometries with the indicated fixed interior-moment frame on a complete triple at one. Their central graph is changed by $H_1$ and the two ends by the four-control rule (F.9).
* The normalized scaled fields and free coefficients used in (F.2) have bounded local energy and bounded fixed finite angular norms of the coefficients, respectively. The coefficient maps are analytic on a common complex parameter ball, by E and the bounds above. The local inverse blocks needed for the exterior and for the chamber system (F.7) are uniformly bounded. For the chamber this last assertion follows directly by the two scaling factors $\sqrt b$ and $1/\sqrt b$ for local inputs and outputs.
* At zero perturbation $c_Q=1+i\cos\theta$, while $c_E=1+i\cos\theta+O(b)$ in every prescribed fixed finite angular norm as in (F.3). All later uses need just a fixed finite set of such orders. The small initial size can therefore be chosen *after* the uniform local constants.

## F6. A uniform tail for trigonometric wall inputs

Suppose $H_1$ is a trigonometric polynomial in $\theta$ of bandwidth at most $M\ge2$ for every $u$, still small in $\mathcal X$. Then $c_E,c_Q$ are bounded holomorphic functions on a strip
$$
                              |\Im\theta|<c_*/M                     \tag{F.10}
$$
with $c_*>0$ and a common bound after decreasing the admissible radius if needed. Importantly, no smallness in angular norms of unbounded order is assumed.

For real angular shifts $\zeta$ rotate the whole problem, including the incident pair, the frame test values and the end control patterns. Since the base is rotational and the pullbacks are equivariant, the resulting coefficient functions are the translates by $\zeta$ of the original ones. One need not retune on a translated graph. The selected far controls themselves rotate, with only angular orders zero through two, and obey the small estimate (F.9) also on a fixed complex strip after increasing its constant. The interior test vector for the even basis rotates by mixing its two first angular real directions and leaving the axial test fixed. For complex $\zeta$ these coefficients are still bounded multiples of the respective base normalizations $1/a_0,1/a_1$ on that strip. The two order-one base directions have identical estimates by rotation. The F5 proof of local bounds for (F.7) therefore applies with these prescribed rotated data. The base exterior bound with the rotated incident pair was verified in F3. The same two-block argument gives its local bound for the perturbed problem.

Indeed the rotated central graph on the complex strip $|\Im\zeta|\le c_*/M$ has norm at most $e^{c_*}\|H_1\|_{\mathcal X}$ by the trigonometric polynomial maximum bound applied to each derivative in the norm. This follows by multiplying the Laurent polynomial by the appropriate $M$th power on the interior or exterior of the unit disk. Hence both problems are analytic and uniformly bounded in these parameters as in F5. Extraction by E and evaluation at a real angle give the required holomorphic continuation in that angle, agreeing on real translations by the preceding covariance. Thus the Fourier coefficient tails are exponentially controlled at rate $c_*/M$. This supplies an estimate for the exact fields, without a finite-mode assumption on them.


# Paired annular controls for the true two-phase pressure

## G1. The first new row and its physical feedback

Use the normalized pair, the actual spectral retuning and the scaled coordinates of F. The graph perturbation is always made on the smooth wall of $A$ and reflected to obtain its mirror mate. We write $B$ for the adjustable matrix on the chamber basis as in F5.

Put
$$
       R=c_E-c_Q,\qquad c=(c_E+c_Q)/2,\qquad
                       L_0=b^2+1/4+\partial_\theta^2.
$$
Choose real $\chi_0,\chi_1\in C^\infty_c(1,2)$ with
$$
 \left(\int s^{-2}\chi_0,\ \int\chi_0\right)=(1,0),\qquad
 \left(\int s^{-2}\chi_1,\ \int\chi_1\right)=(0,1).
$$
Two separated radial bumps suffice. For real even functions $X_1,Y_1$ put
$$
    F(s,\theta)=\delta\chi_0(s/\delta)X_1(\theta)
                    +\delta^{-1}\chi_1(s/\delta)Y_1(\theta).
$$
Consider the following derivative in the **physical** scaled graph variable:
$$
              \dot h(-s,\theta)=F(s,\theta),\qquad
              \dot h(s,\theta)=-F(s,\theta),\qquad s>0 .            \tag{G.1}
$$
Thus the chamber is shrunk on *both* sides by the displacement $F$ in its respective graph coordinates, and the common exterior is expanded on both sides. In addition use the actual end correction derivative of F5, keeping the entire triple at one. Allow the real infinitesimal basis displacement $\dot B=i\mu B$, $\mu\in\mathbb R$, where $i$ has the real-pair meaning in F1.

**Lemma G.** In the uniform small neighborhood of F5,
$$
  \dot R=\frac{16}{\pi}
         \left[cX_1+\frac{L_0(cY_1)}4-\frac{Y_1 L_0 c}{12}\right]
                          -i\mu c_Q+\mathcal E .                    \tag{G.2}
$$
There are fixed finite constants $C_0,k_0$ independent of the small $b$ and subsequently small $\eta$ of F such that each Fourier coefficient of the error satisfies
$$
       |\widehat{\mathcal E}(l)|
            \le C_0(1+|l|)^{k_0}\delta^{1/2}
                                      (\|X_1\|_\infty+\|Y_1\|_\infty).
                                                                    \tag{G.3}
$$
All derivatives here act on true outgoing or true spectral solutions. In particular the unknown non-mirrored fourth harmonic of the actual chamber field will cancel between its two faces.

## G2. Bulk bound for a large derivative on a thin annulus

Write $M_0=\|X_1\|_\infty+\|Y_1\|_\infty$. We first take $\mu=0$. The Eulerian derivative of either pair, written in scaled coordinates and multiplied by $\sqrt{R_c}$, will be denoted by $Y$. It solves (F.1) on the unperturbed open collar. On the face represented by a graph $q=f(p,\theta)$ its data are
$$
               Y=\epsilon F\,W_q,\qquad
             \epsilon=+1\ \text{for }E,\quad -1\ \text{for }Q,     \tag{G.4}
$$
and on the other face use the $p$ derivative. These identities follow by differentiating the exact zero traces, using the straight graph displacements. The additional end corrections have disjoint support. The field derivatives exist by analyticity of the pulled-back states in F5 and ordinary interior regularity. At the seam the graph is unchanged on a smaller neighborhood for each fixed $\delta$, so the derivative of the extracted coefficients equals the extraction of the Eulerian derivative there. In the chamber the interior moment constraints on the derivative are zero by F5, with support away from every motion. The derivative is homogeneous in the full chamber since the complete cluster remains exactly at one. The exterior has no additional incident wave.

We claim on a fixed scaled subcollar
$$
                         \|Y\|_{L^2}\le C\delta^{1/2}M_0 .          \tag{G.5}
$$
First bound the end feedback. The unit-test chamber solutions $P_i$ of F5 after retuning have physical $H^1$ norm on the central region at most $C(b)e^{-\alpha L_b^*/\eta}$ by (F.5) and their bounded global mass. By E in its quadrant version their scaled normal derivatives near the seam are bounded by $C(b)e^{-\alpha L_b^*/\eta}s$ on either arm. Formula (F.8), applied on the open arms supporting the pulse, is the Hadamard integral of the two conormals times the normal speed, with a minus sign for outward speed as in O8. The identity on these smooth supports follows by the same differentiation, since the solutions have common eigenvalue one. The physical conversion factors can be absorbed into $C(b)$. The support length is $O(\delta)$, speed bounded by $C\delta^{-1}M_0$ in scaled units and both derivatives have a factor $s$. The inverse four-control derivative is uniformly bounded. Therefore
$$
                   |\dot r|\le C(b)e^{-2\alpha L_b^*/\eta}
                                                    \delta^2 M_0.  \tag{G.6}
$$

This end motion contributes at most $C\delta^2M_0$ to (G.5). For the exterior, the response from the end is bounded by $C(b)|\dot r|$ by F3–F5 and smooth open-face estimates there. For the chamber the normalized global field has energy bounded by $C(b)e^{\beta L_b^*/\eta}$ by F4–F5, with corresponding open-face derivative bounds on the fixed smooth end control patches. Use a lifting of the differentiated boundary data there and (F.7) with zero prescribed interior moments. The resulting central bound is at most $C(b)e^{\beta L_b^*/\eta}|\dot r|$. The equations used to split the central and end data are the bordered equations (F.7), with the extra unknown $t$ allowed in each part. The sum has $t=0$ by the true differentiated equation. The positivity of $2\alpha-\beta$ in (F.4) permits the asserted bound by taking $\eta$ sufficiently small depending on $b$, with no dependence on $\delta$.

For the remaining central data, (G.4) has $L^2$ face norm at most $C\sqrt\delta M_0$ in scaled units by $W_q=O(s)$ and its companion on the other wall. To obtain (G.5) from this estimate use the adjoint of the local inverse. We detail the norm and regularity argument since the $H^1$ norm of the varied field need not have a small bound. Test the scaled field on the collar against any $L^2$ function of norm one with support there. The adjoint zero-wall solution for this test has $H^1$ norm bounded in a larger scaled collar by the transposed local inverse bound in F5. In scaled weak units this means that the test enters the physical form as $b$ times its local pairing, with the resulting physical Green identity divided by $b$. The same factor arises on the central boundary term by the gradient and surface scaling. In the chamber use the adjoint bordered inverse with zero interior moments. Its multipliers are supported on the fixed interior test region, outside the collar. In the exterior the real pair adjoint uses the transpose of the full truncated radiation form. The local inverse estimate applies by duality since the primal bound holds for arbitrary dual-energy data supported in the collar, including the larger collar. In particular the bound is for the transformed operator itself, with no further factor of $\|T_b\|$. The local differential operator on the collar is the same diagonal scalar operator on both components.

This adjoint solution has a uniform local $H^2$ bound up to the two faces. To recall the estimate, in the fixed scaled quadrant multiply by a cutoff inside the larger collar. An angular difference quotient energy test as in (E10) gives one angular derivative in $H^1$ for $L^2$ right sides. For the forcing term the backward quotient on the test is bounded by its angular derivative, so no derivative of the $L^2$ forcing is required. Coefficients of the flattened equation have bounded first derivatives. Thus mixed and pure angular terms may be placed on the right of a transverse Dirichlet equation in $L^2$. On a sufficiently small collar the transverse second-derivative matrix is uniformly close to identity since the angle is fixed and the graph slopes vanish at zero. The shifted flat negative Laplacian on the quadrant maps $L^2$ to zero-trace $H^2$ with a shift-independent Hessian bound by odd reflections on both axes and the Fourier multiplier. The gradient and mass bounds there are $O(\lambda^{-1/2})$ and $O(\lambda^{-1})$ at shift $\lambda$. Extend the coefficient error by cutoff, absorb the small Hessian perturbation and take the shift large for the bounded lower terms. Weak uniqueness of this shifted transverse equation identifies the constructed $H^2$ solution. Integrate the estimate in $\theta$, treating the added shifted multiple of the original field on the right. All constants are uniform in the fixed scaled charts. In particular the scaled conormals are bounded in $L^2$ on the supporting faces of (G.4).

Testing the solution with the adjoint now pairs its inhomogeneous Dirichlet data with these conormals. Formally this is Green's identity. Rigorously lift the central data in the collar, subtract that lifting and use the adjoint variational equation for the zero-trace remainder. The lifting avoids the interior moment tests and the truncation sphere, so the only remaining term is the stated boundary pairing. This proves (G.5) including the end bound.

## G3. The degree-two singular test and the cancellation

In either quadrant let $\varphi=\arg(p+iq)$, $r^2=p^2+q^2$. Both faces have the same cubic graph coefficient $h_*$. It is $1/4$ for the exterior, $-1/4$ for the chamber since the graphs in the latter case are $q=h(-p)$ and $p=-h(q)$. Abbreviate the corresponding leading coefficient by $c_*$ for this paragraph. The actual field has no cubic term and has expansion
$$
 W=c_* r^2\sin(2\varphi)
    +r^4\left(-\frac{L_0c_*}{12}\sin(2\varphi)
               -2h_*c_*\cos(4\varphi)+d_*\sin(4\varphi)\right)
                  +O_{\rm ann}(r^{4+1/2}).                       \tag{G.7}
$$
Indeed the leading term is $2c_*pq$, the walls have no quadratic error and degree three is nonresonant. At degree four the displayed particular solution cancels the leading lower operator, and the two trace errors are both $2h_*c_*$, cancelled by the cosine term. Thus there is no logarithm at this order. One may take the remainder through one further order, giving $O_{\rm ann}(r^5)$ since degree five is nonresonant. In the exterior $d_*=0$ by interchange symmetry, while no such assertion is needed for the chamber. The increasing-coordinate derivatives at the two faces are respectively
$$
     2c_* s+s^3(-L_0c_*/6+4d_*)+O(s^4),\qquad
     2c_* s+s^3(-L_0c_*/6-4d_*)+O(s^4).
                                                                    \tag{G.8}
$$

For a circle test $\psi$ use the singular function
$$
       K=r^{-2}\psi\sin(2\varphi)+
                 L_0\psi\,\sin(2\varphi)/4-2h_*\psi
                  +O_{\rm ann}(r(1+|\log r|)^k) .                  \tag{G.9}
$$
It has zero values on both actual faces and $L^2$ residual for the operator in (F.1). In fact the two terms of degree zero give the correction to the equation and the common trace error from degree $-2$. Continue through degree two with the angular recurrence of P3, now using the full quadrant Dirichlet spectrum and separate endpoint traces. At degree zero the angular operator has no kernel. At degree two use the polynomial-in-log solve if needed. Subtract the remaining exact traces by angular interpolation between the two actual angular endpoints at each $(r,\theta)$, and multiply by a fixed collar cutoff. The lift is $O_{\rm ann}(r^3(1+|\log r|)^k)$ and its residual is integrable in $L^2$. The residual norm and all required bounds of (G.9) are controlled by a uniform constant times a fixed finite $C^{k_0}$ norm of $\psi$, increasing the fixed collar norm in F1 if necessary.

Write $K_{\rm in}$ for the increasing-coordinate derivative on either arm at the point of face parameter $s$. We have
$$
 K_{\rm in}=2s^{-3}\psi+\tfrac12 s^{-1} L_0\psi
                          +O((1+|\log s|)^k\|\psi\|_{C^{k_0}}).
$$
The leading term is odd across each straight face, so evaluating its derivative on the cubic graph costs only relative order four. Each conormal has the graph factor $1+O(s^4)$ as in P3, with the appropriate sign from the outward normal.

In Green's formula on the punctured collar the inner cylinder constant for $K\partial_\nu Y-Y\partial_\nu K$ is $-\pi\int\psi\,\dot c_*$. Indeed the coefficient is $-4\int_0^{\pi/2}\sin^2(2\varphi)\,d\varphi=-\pi$. There are no lower amplitudes at this degree. Moving it to the other side and using (G.5), we obtain
$$
 \int\psi\,\dot c_*=
  \frac1\pi\sum_{\text{two faces}}\int
       Y|_{\rm face}\ K_{\rm in} (1+O(s^4))\,ds\,d\theta
       +O(\|\psi\|_{C^{k_0}}\delta^{1/2}M_0).
$$
Substitute (G.4) and (G.8). The $\pm4d_*$ terms cancel between the two faces due to the same signed graph motion in this quadrant. The moment $s^{-2}$ selects $X_1$ with coefficient $8\epsilon c_*/\pi$. The constant moment selects $Y_1$ with the pairing
$$
        \frac{8\epsilon}{\pi}\int
                Y_1\left(\frac{c_* L_0\psi}{4}
                                      -\frac{\psi L_0 c_*}{12}\right)d\theta .
$$
All higher terms cost at most $C\|\psi\|_{C^{k_0}}\delta(1+|\log\delta|)^k M_0$, absorbed into the displayed error. Integrate $L_0$ by parts and take the exterior derivative minus the chamber derivative, giving the factor $16/\pi$ and the average $c$. Finally the chamber basis motion contributes $-i\mu c_Q$. Testing against the Fourier characters proves (G.2)–(G.3).



# Exact whole-circle matching of the two real leading conormals

## W1. The theorem

**Theorem W.** In the model mirror problem there are genuine finite smooth one-seam pairs $A,MA$ with no hidden common fluid, with both individual exteriors connected, with $JA=A$ and with the fixed five-jet of O1, for which the following assertions hold on the **same** difference chamber and outer envelope.

1. The complete chamber Dirichlet spectrum satisfies
$$
                  \lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5 .
$$
Its even part at one with respect to $J$ has dimension two.
2. The true exterior pressure under the sole unit wave $e^{iz}$ has leading coefficient $G(\theta)$ in $g=sG+O(s^2)$, with two independent directions. Here $s$ is distance on $\Sigma$ from the edge. There are two independent real functions $v_1^*,v_2^*$ from the genuine even part of that complete eigenspace such that
$$
       \partial_{\nu_Q}(v_1^*,v_2^*)^{\mathsf T}|_\Sigma
                              =s G(\theta)+O(s^2)
                  \quad\text{on the entire circle}.                \tag{W.1}
$$
The agreement is exact in every angular frequency at this order, including the constant mode. Neither pure-wave quadrature is replaced by freely chosen exterior data.
3. At the time of the leading-order alignment the graph displacements on the central wall may be taken flat at the seam, including on the buried side. The chamber and the true exterior are recomputed at all steps, including the distant end movements restoring the spectrum.

This statement concerns the first coefficient in the distance variable, not the entire face or infinitely many distance orders. The proof alone does not enforce $T_{10}=0$ or any analytic continuation criterion on the open exposed face. In particular it is distinct from the all-order *exterior-only* theorem. Here we use smooth controls compactly supported on successively smaller annuli. A positive-side analyticity requirement of an exact mirror solution would be a further issue for those controls.

## W2. Solving the principal two-function system with one real basis rotation

Use F and G. We seek $R=c_E-c_Q=0$. Take current even functions $c=(c_E+c_Q)/2$, $c_Q$ close to $1+i\cos\theta$ in $C^2$, as in F5 on a smaller fixed neighborhood. For the estimates first replace $c,c_Q,R$ by trigonometric polynomials $\widetilde c,\widetilde q,\widetilde R$ of bandwidth $N$ by Fourier truncation. We shall control the discarded tails below. The two approximating amplitudes are assumed close in $C^2$ to $1+i\cos\theta$. Write $\omega=\Im(\overline{\widetilde c}\,\widetilde c')$ so that $\omega/\sin\theta$ is strictly negative and bounded away from zero with smooth extension at the endpoints.

We solve the principal equation exactly for these truncated inputs:
$$
 \widetilde c X_1+\frac14 L_0(\widetilde c Y_1)
                 -\frac1{12} Y_1 L_0\widetilde c
              =-\frac{\pi}{16}(\widetilde R-i\mu\widetilde q).      \tag{W.2}
$$
Projecting by the imaginary part against $\overline{\widetilde c}$ gives
$$
      \omega Y_1'+\frac13\omega'Y_1=F,\qquad
 F=-\frac\pi8\left(\Im(\overline{\widetilde c}\,\widetilde R)
                               -\mu\Re(\overline{\widetilde c}\,\widetilde q)\right).
                                                                    \tag{W.3}
$$
On $0<\theta<\pi$ this is equivalent to
$$
          (|\omega|^{1/3}Y_1)'=\frac{F|\omega|^{1/3}}{\omega}.
$$
Thus take
$$
           \mu=
           \frac{\int_0^\pi \Im(\overline{\widetilde c}\,\widetilde R)
                                      |\omega|^{-2/3}\,d\theta}
                {\int_0^\pi \Re(\overline{\widetilde c}\,\widetilde q)
                                      |\omega|^{-2/3}\,d\theta}.
$$
The weight is integrable and the denominator is bounded below since the real product is strictly positive. Integrate from zero and divide by $|\omega|^{1/3}$. The choice of $\mu$ also permits integration from the right endpoint with the reversed sign, so there is a regular solution at both ends. Finally solve for the real $X_1$ by taking the real part of (W.2) against $\overline{\widetilde c}$ and dividing the resulting difference by $|\widetilde c|^2$.

We verify uniform regularity and bandwidth estimates for this solve. Use a complex strip $|\Im\theta|<a/N$ with fixed small $a>0$. Real products with conjugation on the real axis are continued by the polynomial $P^\#(\theta)=\overline{P(\bar\theta)}$. The uniform $C^2$ closeness of $\widetilde c,\widetilde q$ on the real circle persists with a bounded factor on the strip by the trigonometric maximum estimate in F6. In particular their products have the needed nonvanishing and $\omega/\sin\theta$ stays close to $-1$ there. Near either endpoint this last assertion follows by factoring the zero using the integral of the derivative on a straight segment. The zeros at the endpoints hold by evenness. The same analytic bounds give $\|\widetilde R\|_{\rm strip}\le C N E_0$ where $E_0=\|R\|_\infty$.

Near a zero use the signed angular coordinate $x$ centered there and write $\omega=xw(x)$. Then $w$ is even and uniformly close to a nonzero real constant on a fixed small real interval thickened to the strip. Put $W=|w|$ on the real interval, analytically extended with its fixed sign. The regular solution is
$$
       Y_1(x)=W(x)^{-1/3}
               \int_0^1 t^{-2/3}
                      \frac{F(tx)W(tx)^{1/3}}{w(tx)}\,dt .         \tag{W.4}
$$
This is holomorphic, even, and bounded by $C N E_0$. Away from the zeros ordinary integration in a zero-free strip gives the same bound using paths of bounded length and the already bounded endpoint values. The two solutions agree by the compatibility integral and uniqueness of analytic continuation. Thus $Y_1$ is a real even circle function with this strip bound, and the equation for $X_1$ by Cauchy estimates gives
$$
    |\mu|+\|X_1\|_{\rm strip/2}+\|Y_1\|_{\rm strip/2}
                                      \le C N^3 E_0.               \tag{W.5}
$$

## W3. A convergent sequence of actual deformations

Let $N_0$ be large and define integers
$$
         M_j=\lceil N_j(\log N_j)^2\rceil,\qquad
         N_{j+1}=\lceil N_j(\log N_j)^4\rceil .
$$
At step $j$ take $N=N_j$, $M=M_j$, $N'=N_{j+1}$. The accumulated central graph perturbation has angular bandwidth at most $M_{j-1}$ with initial bandwidth zero. While it and the basis displacement remain in a sufficiently small fixed neighborhood, F5–F6 show that the true current $c_E,c_Q$ are uniformly close to $1+i\cos\theta$ in $C^2$ and their tails beyond $N$ are bounded in $C^2$ by
$$
                             C e^{-c_1(\log N)^2}.                 \tag{W.6}
$$
Indeed for a holomorphic bounded function of strip width $\sigma$ the Fourier coefficients are bounded by $C e^{-|l|\sigma/2}$ by shifting the contour. Here $\sigma\ge c_*/M_{j-1}$ for $j>0$, and $N_j/M_{j-1}$ is bounded below by a fixed multiple of $(\log N_j)^2$. The polynomial losses in $N$ in summing the tail with two derivatives are absorbed by decreasing $c_1$. For the initial step use the fixed strip in F6. This proves the assumptions made for the truncated inputs in W2.

Solve (W.2), and truncate its resulting $X_1,Y_1$ at $M$ to get $X_1^\flat,Y_1^\flat$. By (W.5) their discarded tails through two angular derivatives are bounded by
$$
                           C e^{-c_2(\log N)^2}E_0 .               \tag{W.7}
$$
Each retained input has $C^k$ norm at most $C_k N^{2k+5}E_0$ for fixed $k$ by the mode count, enlarging $N_0$ if needed since $M\le N^2$. The choices of the truncations concern only the proposed motions. The actual PDE is never projected onto these modes.

Take $\delta=N^{-D_0}$ with a fixed integer $D_0>4k_0+40$ for the Fourier loss $k_0$ of (G.3). Add the displacement (G.1) built from the retained inputs, update $B$ by adding $i\mu B$, and use the **actual** four-control retuning at the new graph. The $\mathcal X$ norm of the central displacement plus the Euclidean norm of the basis change is bounded by
$$
                              C N^{L} E_0                          \tag{W.8}
$$
for a fixed $L$, for instance $L=D_0(K+1)+2K+6$ with the collar norm order $K$ of F1. In every other fixed $C^r$ norm the same bound holds with $K$ replaced by $r$ and a constant depending on $r$. Each pulse vanishes on an open seam neighborhood.

Let $E_{\rm new}$ be the supremum norm of the new *true* residual. We claim
$$
 E_{\rm new}
      \le C\left(e^{-c_3(\log N)^2}
                        +N^{-4} E_0+N^{2L} E_0^2\right),            \tag{W.9}
$$
with fixed $c_3>0$ and constants independent of the small prototype parameters. Assume the update has norm small enough to stay in a closed smaller neighborhood of F5. Taylor's formula with the uniform analytic bounds there supplies the quadratic remainder $C N^{2L} E_0^2$ in $C^2$, hence in the sum norm of Fourier coefficients by two integrations by parts. Apply (G.2)–(G.3) to the genuine linear term. In frequencies $|l|\le N'$, the sum of the weak errors in (G.3) is bounded by
$$
           C (1+N')^{k_0+1} N^{-D_0/2}N^5 E_0\le C N^{-4} E_0
$$
since $N'\le N^2$. Substituting the truncated amplitude data and the untruncated controls into the principal expression costs at most $C e^{-c_3(\log N)^2}$ on those frequencies in sum norm: use (W.6)–(W.7), the two derivatives in $L_0$, the retained polynomial bounds, and sum at most $2N'+1$ coefficients. The small neighborhood bounds $E_0$ by a constant. With these substitutions the new first-order residual cancels by (W.2), up to the old residual tail in (W.6). This estimates the low part of the updated residual. Its complement beyond $N'$ is estimated directly on the new solution by F6 with bandwidth $M$, giving (W.6) at the next scale. This proves (W.9).

Set $P=2L+8$. Choose $N_0$ sufficiently large in terms of the preceding **uniform** constants that (W.9) maps $E_0\le N^{-P}$ into $E_{\rm new}\le (N')^{-P}$. Indeed $N'/N$ is only a power of $\log N$ up to rounding, whereas the extra powers of $N$ on the right are strict and the exponential is smaller than any fixed power of $N^{-1}$. Also require the series of the bounds (W.8) with $E_0=N^{-P}$ to fit strictly into the chosen small neighborhood. Now choose the small $b$ and subsequently $\eta$ by F2–F5 so the initial mismatch from (F.3) is at most $N_0^{-P}$. These are **fixed positive** parameters from this point on. No limit of vanishing central scale or disconnected bodies is taken in the solution.

Induction proves these bounds at every step. Moreover for every $p\ge P$ the current residual is eventually bounded by $N^{-p}$. Starting from $P$, if the assertion holds for $p$, (W.9) gives it for $p+1$ after increasing the first index, since $(N')^{p+1}$ times the right side tends to zero. This proves the assertion for arbitrarily large integers $p$. Thus (W.8) at every fixed order gives summable changes in that norm. The central graph converges smoothly to a graph flat **relative to the starting one** at the seam. The finite far parameters converge by continuity of the same retuning map, and the basis stays invertible and converges by the total cost. The uniformly gapped cluster remains the complete triplet and all physical solution coefficients converge by F5. In particular the limit has $R=0$ pointwise on the entire circle. The angle between the two leading directions near $\theta=0,\pi$ stays nonzero by $C^2$ closeness of the normalized pair to $1+i\cos\theta$ and the invertibility of $T_b$.

The deformations preserve the single crossing, the tree attachment topology, absence of hidden fluid, positive asymmetric volume and both individual connected exteriors as in O4. They occur only on the chosen fixed scaled central collar and distant end patches, away from the very thin tube. The common smallness radius here is valid even as $\eta$ is initially chosen small: both kinds of patches have uniform clearance in their own units and do not meet the attachment neighborhoods, and the local crossing is protected by its fixed first jet. The opposite arms of $A$ join smoothly, and $J$ is preserved by the even inputs and the parity-preserving full retuning. By F1 the two physical comparison modes are the entries of $-T_b^{-1}(\Psi_0,\Psi_1)^{\mathsf T}$ after the solved basis change. Converting from the scaled distance to physical distance multiplies both leading coefficients by $b^{-2}$. This proves (W.1).

## W4. The next row

The sign conversion in F1 permits one additional direct check. In chamber coordinates $p=-u$, $q=a$ the necessary continued Taylor polynomial of the *normalized chamber pair* is $-W_E(-p,q)$. In (G.7) the cubic graph coefficient changes sign between the two quadrants and $\sin(2\varphi)$ changes sign under this reflection while $\cos(4\varphi)$ does not. Thus after (F.2) all degree-four terms in (G.7) already agree except the free chamber coefficient
$$
                              d_Q(\theta)=0 .                      \tag{W.10}
$$
This is the next required equation. It contributes at order three of the normal pressure, with no new arbitrary choice of a mode outside the complete triplet. The argument above cancels $d_Q$ in a derivative formula; it does **not** cancel its actual value in the field. No claim of full-face compatibility follows.


# Rotational starting geometry with its fourth chamber row already balanced

## B1. Purpose

In the scaled chamber coordinates of F1, $p=-u$, $q=a$, let $c_Q,d_Q$ denote the two coefficients in (G.7). We strengthen the *starting* geometry of F, before its subsequent paired deformations, so that
$$
                   c_Q=1+i\cos\theta,\qquad d_Q=0.                \tag{B.1}
$$
The outer estimate $c_E=1+i\cos\theta+O(b)$, the full rotational triplet at one and the uniform estimates of F will still hold. There are new fixed positive length ratios in this geometry. They are chosen before $b$ and the final axial tube radius $\eta$, with constants allowed to depend on the new fixed ratios.

The idea is to open a short annular passage in the central crescent. The region near the seam, on an additional scale $\varepsilon$, approaches a rounded quarter disk with access through a small arc at its bisector. Positivity of the two meridian factors from F4 makes the normalized corner data close to those of the Poisson kernel at that arc. Two fixed rotational deformations tune the fourth coefficient at the two different effective potentials. We give the details because a common scalar tuning of the two angular orders would not suffice.

## B2. An invertible two-by-two derivative on a quarter disk

Use planar coordinates $(P,Q)$, $P+iQ=\varrho e^{i\varphi}$, and the unit quarter disk
$$
                D_0=\{0<\varrho<1,\ 0<\varphi<\pi/2\}.
$$
The distinguished point $P_*$ is on the unit arc at $\varphi_*=\pi/4$. For a constant potential $\lambda$ close to zero let $K_\lambda$ be the Dirichlet Poisson kernel of $\Delta+\lambda$ for a unit boundary point mass at $P_*$. Near the vertex the solution has coefficients $c,d$ in
$$
       c\varrho^2\sin(2\varphi)
         +\varrho^4\left(-\lambda c\,\sin(2\varphi)/12+
                                             d\sin(4\varphi)\right)+\cdots.
$$
Here $c>0$ and $d=0$ by symmetry and separation. For a wall displacement at the arc away from $P_*$ write $\mathcal D=d/c$ for the changed ratio.

For a smooth outward normal speed $f$ supported on the interior of the arc away from $P_*$, the variation of $\mathcal D$ is
$$
          D_f\mathcal D(\lambda)
            =-a(\lambda)\int_0^{\pi/2}
                   f(\varphi)\,\sin(4\varphi)\,
                              \partial_\varrho K_\lambda(1,\varphi)\,d\varphi ,
                                                                    \tag{B.2}
$$
where $a(\lambda)$ is analytic and nonzero near zero. In fact the differentiated solution has Dirichlet data $-f\partial_\varrho K_\lambda$ and no variation of the point source, as is shown also by the cutoff construction in B3. For boundary data on the circular arc the fourth coefficient is obtained by projection onto $\sin(4\varphi)$ and multiplication by the leading coefficient of the regular radial order-four solution normalized to one at radius one. The latter factor equals one at $\lambda=0$. The denominator $c$ is nonzero and $d=0$, proving the formula.

The two densities for the value and first $\lambda$ derivative of (B.2) are independent even on the one side of the bisector. To check this, use the angular sine expansion for the Dirichlet data on the arc. For $l=2,4,\ldots$ the radial solution normalized at one has expansion at $\lambda=0$
$$
       \varrho^l\left[1+\lambda(1-\varrho^2)/(4(l+1))+O(\lambda^2)\right]
$$
by substitution in the radial equation. Hence at zero potential the two kernels $\partial_\varrho K_\lambda$ and $\partial_\lambda\partial_\varrho K_\lambda$ on the arc have sine series with respective coefficients
$$
              \frac4\pi \sin(l\varphi_*)\,l,\qquad
               -\frac4\pi\frac{\sin(l\varphi_*)}{2(l+1)} .
$$
These expressions hold distributionally by testing on smooth data supported inside the arc, or by radial limits and separation. Away from the pole they are ordinary smooth kernels by local boundary regularity. Their singularities at $\varphi_*$ are different. For clarity use the product-to-sum identity for the two sines and put $l=2j$. The leading part of the first series there is a nonzero multiple of $\sum_{j\ge1}j\cos(2j(\varphi-\varphi_*))$ in the Abel sense, equal away from zero to $-1/(4\sin^2(\varphi-\varphi_*))$ by the differentiated geometric series. The second has a nonzero logarithmic leading term since replacing $1/(2j+1)$ by $1/(2j)$ costs a bounded remainder and $\sum_{j\ge1}\cos(2jx)/j=-\log(2|\sin x|)$. The terms at $\varphi+\varphi_*$ stay bounded near $\varphi_*$. Thus the two kernels are independent on a punctured interval adjoining the bisector. The common factor $\sin(4\varphi)$ is nonzero there. The derivative of $a$ adds only a multiple of the first density.

Choose two fixed smooth arc speeds $f_1,f_2$ supported in this interval, away from its endpoints, for which these two rows are independent. Let $\xi=(\xi_1,\xi_2)$ denote the two small wall parameters on the arc. Then the map
$$
             \xi\longmapsto
          \big(\mathcal D(\xi,0),\ \partial_\lambda\mathcal D(\xi,0)\big)
                                                                    \tag{B.3}
$$
vanishes at zero and has invertible derivative there.

## B3. Kernel stability, rounding and two angular potentials

Here are the facts about kernels and changes of domain used below. All the planar domains have two right-angle arms at the origin, smooth near the distinguished point, and keep the same circular arc near that point. All are in a fixed bounded set. Consider a smooth real potential $V$ small in supremum norm so the Dirichlet energy minus potential is coercive by the enclosing-set Poincaré bound. Near an interior point $Y$ of the unchanged arc use a smooth localized version $K^0$ of
$$
                        \frac{1-|X|^2}{2\pi |X-Y|^2}
$$
in the unit disk, with the cutoff equal to one in a neighborhood of $Y$ and supported in the circular patch. The interior function $(-\Delta-V)K^0$ is in $L^p$ for $1<p<2$ since its only singular part there is $-V K^0$. It defines an $H^{-1}$ input by two-dimensional Sobolev embedding. Subtract its zero-boundary inverse from $K^0$ to obtain $K_V(\cdot,Y)$. For any compactly supported smooth interior test $f$, the zero-boundary solution $w_f$ of $(-\Delta-V)w_f=f$ satisfies
$$
                       \int K_V(\cdot,Y) f=-\partial_\nu w_f(Y).
$$
Indeed integrate the cutoff disk kernel against $-\Delta w_f$ using the disk Poisson identity applied to the product of $w_f$ and the cutoff. The cutoff commutator and potential terms are precisely the interior forcing subtracted above. This proves the representation and its normalization. Positivity follows by the weak maximum principle and the boundary point lemma for $w_f$ when $f\ge0$ is nonzero, and interior positivity by the strong maximum principle. In particular $c[K_V]>0$ in the vertex charts here by the corner barrier of F4.

These kernels depend continuously on $Y$ on a smaller fixed arc in $H^1$ near the vertex, since their displayed singular parts and interior forcings vary continuously in $L^p$ and they vanish away from their patch before applying the inverse. Varying the potential in smooth bounded families and varying the domains smoothly by charts equal to the identity near the pole gives the same continuity, including first potential derivatives and the first and mixed shape derivatives in the smooth controls of B2. This follows by differentiating the pulled-back coercive form and forcing. Near the corner the coefficients and their derivatives then converge by the local quadrant expansion of E as adapted in F1. For clarity, a differentiating parameter can first be complexified in a small chart neighborhood of a fixed smooth domain. The energy estimates on the inverse and the extraction bounds are uniform there, so Cauchy estimates give convergence also for derivatives under locally uniform convergence in the parameter. Equivalently the linear strip recurrence may be differentiated on the fixed chart. Here the coefficient $d$ is always taken with the free $\sin(4\varphi)$ convention of (G.7).

Round the two arc endpoints of the quarter disk symmetrically on successively smaller neighborhoods, inward, keeping the selected speeds and a neighborhood of the pole unchanged. A smooth bend in endpoint charts, tangent to the original curves at its two ends, suffices. The map (B.3) at the symmetric center still vanishes by the exchange of $P,Q$. Its derivative matrix converges to that of B2. To check convergence on these changing domains, use the localized kernel subtraction just described. For the subtracted zero-trace solve, extend by zero into the quarter disk. Energy bounds, compactness and testing on compact interiors give the unique limiting solve, and convergence of energies gives strong $H^1$. The same argument applies to the differentiated solves since shape changes are supported on fixed patches and potentials and their derivatives are bounded. For example use the fixed small control diffeomorphisms on the original planes and their pullbacks, with the shapes unaltered near the rounded corners. The differentiated forcing consists of derivatives of forms on already converging solutions, plus the differentiated kernel forcing, hence converges in the dual norm. The unchanged vertex then gives convergence of the extracted coefficients. Thus fix a symmetric rounding for which the derivative is still invertible. It can be chosen so that the two sides of the resulting meridian are graphs over $S=(P+Q)/\sqrt2$ off the pole. In the transverse coordinate $T'=(Q-P)/\sqrt2$ the original sides are the two signs of $\min(S,\sqrt{1-S^2})$. Round the bends of these graphs while preserving single-valuedness. The two controls avoid the pole and retain this property when small.

Now place this rounded domain with its controls at the local rim scale
$$
                   p=\varepsilon P,\qquad q=\varepsilon Q .
$$
Near the vertex make the two walls exactly $q=h(-p)$ and $p=-h(q)$ with the five-jet polynomial of F1 used as $h$ on both sides of zero. Use a fixed cutoff in the small variables $P,Q$ on the straight parts of the arms, with both changes $O(\varepsilon^2)$ in any fixed smooth norm. The resulting meridian still has the two graphs in $S$ just described. By (F.1), the two angular sectors $i=0,1$ in this cell use the potentials
$$
          V_i=\varepsilon^2\left(b^2+
                    \frac{1/4-i^2}{(1+\varepsilon T')^2}\right).
$$
In computing the corner ratios $\mathcal D_i$ of the two corresponding kernels at $P_*$ the degree-four basis includes the graph correction in (G.7) with its scaled coefficient. In particular the ratio for these scaled variables equals $\varepsilon^2$ times the ratio in $(p,q)$.

Uniformly for $\xi$ in a sufficiently small compact ball and $b$ in a bounded small interval, we have
$$
       \left(\mathcal D_0,\,
                   \frac{\mathcal D_0-\mathcal D_1}{\varepsilon^2}\right)
            \longrightarrow
       \left(\mathcal D(\xi,0),\,\partial_\lambda\mathcal D(\xi,0)\right)
                   \quad(\varepsilon\downarrow0)                 \tag{B.4}
$$
on the fixed rounded reference. Indeed both sectors have the same varied shape. Integrate the derivative of the coefficient ratio in the potential along the segment from $V_1$ to $V_0$ and use
$(V_0-V_1)/\varepsilon^2=(1+\varepsilon T')^{-2}\to1$.
The convergences and derivative continuities follow from the coercive inverse and the corner estimates above. In particular no division by a small error from changing the domain is used.

## B4. A positive real connecting passage and the physical tuning

In normalized coordinates $(S,T')$ open an arc of size $O(\ell)$ about $P_*=(1,0)$ on the outer boundary of the cell, leading to a straight narrow passage $|T'|<\ell$ in the increasing $S$ direction. Here $\ell>0$ is small, unrelated to the moment tests of F5. For example flatten the circular arc by translating $S$ by $1-\sqrt{1-(T')^2}$, attach a smooth outward quarter bend on scale $\ell$ at each side of the passage, and undo the translation. The bend enlarges the chamber outward. The original open cell lies inside the new chamber, and its boundary agrees with that of the chamber except on the opened arc. The two perturbed branches remain graphs over $S$: on the upper branch the flattened $S$ increases as $T'$ decreases through the bend, and undoing the translation only increases $S$ further as $T'$ approaches zero. On the straight part $T'$ is constant. The lower branch has the reflected property at the passage.

At $S$ between $2$ and $4$ join the two sides smoothly to the old rotational central crescent of F2, which in these coordinates already has upper and lower graphs $T'=\pm S+O(\varepsilon^2)$ on that interval. This can be done by a smooth cutoff between the two respective pairs of graphs, keeping strict ordering. The physical meridian radius there is $R_c=1+\varepsilon T'$ and $-X=\varepsilon S$. Thus the passage is annular around the $x$-axis. It does not introduce a boundary crossing or another fluid component. Indeed near the seam the upper graph is the exposed negative-side wall and the lower graph the buried one. Prescribe these graphs for negative $x$, and use their reflections for the corresponding positive-side walls. The two pieces of the single $A$-wall join by the chosen five-jet polynomial on a full smaller neighborhood. At each nonzero axial location in the modified region the two ordered radii are positive, with the same strict ordering as before. The modification is supported over a small axial interval in the old graph chart. It preserves the two solid cores, the connected meridian of the chamber, the topological ball property of the two materials and union, and the same visible seam. In particular the modification can be interpolated with the old radii while preserving ordering and the transverse first jet.

For each such positive-width assembly restore the exact rotational triplet by the two end controls of F2. The central change leaves all its arguments valid: the central piece is still contained in a ball of radius $O(b)$, the limiting triplet is on the same negative sphere, and the convergences follow by the same compactness proof. Use the small root of the contraction in F2, so the chosen parameters and the normalized real meridian modes depend continuously on $\xi$. The isolated one-dimensional radial sectors can be oriented by the same limiting signs. The lifted positivity in the entire downstream part used in F4 is unchanged, since the cap cut is fixed and the downstream volume still tends to zero with the small parameters. These statements hold uniformly for $\xi$ in the fixed small compact ball. For example any sequence failing the required convergence as $\eta\to0$ at fixed $b$ has a subsequence with $\xi$ converging, and the same limiting spherical mode and control argument then applies.

Restrict each positive meridian factor, conjugated by $\sqrt{R_c}$, to the original unopened cell. It solves $(\Delta+V_i)w=0$ there with zero traces except on the small opened arc, where the real boundary values are nonnegative and positive on an open subarc. Its corner ratio is a positive weighted average of the ratios of the kernels with poles on that arc. To justify the assertion, test with arbitrary smooth compactly supported interior functions. Integration against their zero-boundary inverse gives the representation as an integral of $K_{V_i}(\cdot,Y)$ times the trace in boundary measure by the identity of B3. The inverse is smooth near the arc, so this argument only uses a lifting there and zero traces elsewhere. On the vertex neighborhood the representation is also an energy-space integral by the uniform kernel bounds, and both corner coefficients pass through it by linearity and continuity. Divide by the positive leading coefficient. The weights are the product of the trace with the positive kernel leading coefficient. Consequently the true ratio differs from $\mathcal D_i$ for the centered pole by $o(1)$ as $\ell\downarrow0$, uniformly for the indicated parameters at fixed $\varepsilon$. This comparison needs no lower bound on the data escaping through the passage.

Fix the small parameter ball for (B.3) on the rounded reference so that subtracting the image times the inverse derivative at zero maps it into the concentric ball of half its radius. This is possible since the value at zero is zero and the derivative is invertible. The same map built with any sufficiently uniform approximation maps the closed original ball into itself, giving a zero by Brouwer's theorem. First fix $\varepsilon>0$ sufficiently small in (B.4), then $\ell>0$ sufficiently small for the normalized ratios of the actual modes to make the divided pair in (B.4) such an approximation. The factor $\varepsilon^{-2}$ is now just a fixed number. For each sufficiently small $b$ and then sufficiently small $\eta$ this gives a $\xi$ for which both actual fourth coefficients vanish. There is no need to differentiate the small passage transmission with respect to $\xi$.

For these fixed $\varepsilon,\ell$ all uniform arguments in F apply on the compact family of central shapes. In particular the scaled central domains are smooth away from the seam with fixed local charts and depend smoothly on $b^2$ with a uniform $O(b^2)$ change from their static shapes. The isolated static monopole and first angular response have strictly positive leading coefficients by the maximum principle and the sector barrier of O2, uniformly by compactness. Neither argument requires star-shapedness. The background at the origin from the remote pair alone has not changed. Take the normalizing $T_b$ of F for each such isolated shape, held fixed after its selection. The return estimate and normalized inverse proof of F3 are uniform in these parameters. The Harnack chain of F4 within the central piece may use constants depending on the fixed two small cell parameters but is uniform in the remaining compact family. The required central collar in F can be restricted to lie strictly inside the new polynomial vertex chart. The axial tube away from this chart and the four end controls are unchanged. Thus all estimates of F with fixed finite norms are available, with uniform constants chosen before $b,\eta$, and (B.1) holds exactly. This proves the balanced prototype.


# Matching the fourth chamber coefficient as well as the leading pair

## H1. Statement

**Theorem H.** The whole-circle matching in Theorem W can be arranged with the additional exact condition
$$
                              d_Q(\theta)=0
                       \quad\text{on the entire circle},           \tag{H.1}
$$
in the coordinates of (G.7). Consequently, on the same physical geometry the two real pressure components of the true exterior and the two corresponding Dirichlet conormals from the actual even part of the complete chamber triplet agree through order four in the normal distance to the seam on $\Sigma$. The order-six free field coefficients are not prescribed by this result.

We use the balanced prototype B and the uniform estimates of F, including the uniform angular strip for the extracted coefficients. The local expansion is needed through order six here, so increase the fixed finite $K$ of F once if necessary. All finite norms used in this chapter are fixed before the choices of $b$ and $\eta$. In particular the estimates are uniform even though the chosen normalized chamber modes can be large on the remote ball. We start at (B.1), before the iteration of W, and perform one joint iteration.

## H2. Two independent wall motions and their four moments

Use $s>0$ for the coordinate on each ray in the scaled charts, not physical arclength. In the chamber let the two increasing-coordinate face displacements be
$$
     F_I=P+T,\qquad F_\Sigma=P-T,\qquad
       \dot h(-s)=P+T,\qquad \dot h(s)=-P+T .
$$
Here $P,T$ are real even-in-$\theta$ functions supported at $\delta<s<2\delta$. Thus the exterior has the two identical graph displacements $-P+T$. We continue to use the same full triplet correction and basis increment $\dot B=i\mu B$ as in G.

Write $[F]_j=\int s^{-j}F(s,\theta)\,ds$. We prescribe the following moments:
$$
 \begin{array}{c|cccc}
           &4&2&1&0\\ \hline
     P&0&A&0&B_1\\
     T&X&Y&0&D
 \end{array}
 \qquad A=A_1+Y/2,\qquad B_1=B_2+D/2 .                            \tag{H.2}
$$
The profiles exist as actual smooth radial bumps. The functions $s^{-j}$ for $j=4,2,1,0$ are independent on $(1,2)$, and taking their Gram matrix against a positive interior bump gives smooth dual functions $\chi_j$ there. For a prescribed moment of index $j$ use $\delta^{j-1}\chi_j(s/\delta)$ times its amplitude. The largest radial size is $O(\delta^{-1})$ as in G. Thus (G.5) and (G.6) hold with $M_0$ replaced by the sum $M_*$ of the supremum norms of $A_1,B_2,X,Y,D$. We use separate subscripts to distinguish the angular control $B_1$ from the basis matrix $B$.

Set $d=d_Q$ and
$$
           \mathcal B(C_1,V)=L_0(C_1V)/4-V L_0 C_1/12 .
$$
The degree-two extraction of G3 now gives, modulo errors of the same form as (G.3),
$$
 \begin{split}
   \dot c_E&=\frac8\pi\{c_E(A-Y)+\mathcal B(c_E,B_1-D)\},\\
   \dot c_Q&=-\frac8\pi\{c_Q A+\mathcal B(c_Q,B_1)+2dD\}
                                                    +i\mu c_Q .
 \end{split}
$$
In fact the $d$ terms in (G.8) cancel for the $P$ displacement and add for the $T$ displacement. Consequently
$$
 \dot R=\frac{16}\pi\{c A_1+\mathcal B(c,B_2)\}-i\mu c_Q
       -\frac4\pi\{R Y+\mathcal B(R,D)\}+\frac{16}\pi dD
       +\mathcal E_2 .                                           \tag{H.3}
$$
The last two explicit terms contain current mismatches, to be estimated in the iteration. In particular the leading controls for $d$ do not interfere with the degree-two principal solve.

## H3. The fourth singular test

Use just the chamber for this section, with the letter $k$ denoting its common cubic graph coefficient $-1/4$ in scaled units. Its two quartic graph coefficients are opposite, and the quintic coefficients are equal. In (F.1) the term of degree one in the lower operator is antisymmetric under exchanging $p,q$ while the degree-two term is symmetric. Let $e$ denote the coefficient of $\sin(6\varphi)$ in the ordinary homogeneous degree-six polynomial in $W_Q$, in the angular harmonic decomposition on the unit circle. This is a local normalization, and $e$ is extracted from the true chamber field.

There is no logarithm through order six for **any** current chamber pair. To verify this, the data with leading coefficient $c_Q$ and $d=0$ are realized locally to that order by reflecting and negating the exterior polynomial recursion with arbitrary leading data $c_Q$. The two wall polynomials then agree with the chamber wall jets, by the smooth single graph through degree five, and the exterior sixth obstruction vanishes identically as proved in E and the trace calculation. This concerns polynomial solvability, not actual continuation. The additional mode $d r^4\sin(4\varphi)$ has no degree-five effect, and its degree-six contribution can be taken to be
$$
 r^6\left(-\frac{L_0d}{20}\sin(4\varphi)-4 k d\cos(6\varphi)\right).
                                                                    \tag{H.4}
$$
Indeed the radial divisor is $36-16=20$ and the two wall errors are $\pm4 k d$, cancelled by the displayed cosine. The order-six homogeneous freedom is the indicated $e$. Through degree six the contributions independent of $d$ are symmetric in $p,q$ at even degrees and antisymmetric at degree five. This follows directly from the equal cubic and quintic terms, opposite quartic terms, and the parity of the lower operator coefficients. The first free harmonic at six is symmetric too. There is no claim that the actual choice $e$ equals the choice required by the exterior.

For a periodic test $\psi$ take the singular function starting at degree $-4$:
$$
 \begin{split}
   K_{-4}&=r^{-4}\psi\sin(4\varphi),\qquad K_{-3}=0,\\
   K_{-2}&= r^{-2}\left(\frac{L_0\psi}{12}\sin(4\varphi)
                                      -4 k\psi\cos(2\varphi)\right).
 \end{split}                                                       \tag{H.5}
$$
The harmonic correction cancels the opposite order $-2$ traces from the leading term. No free multiple of $r^{-2}\sin(2\varphi)$ is included. Continue as in G3 and P3 to degree two, with zero actual face traces by lifting the remaining errors and then cutting off radially. At degree $-1$ and zero there is no Dirichlet angular kernel. There is no log through degree zero. Under $p,q$ interchange $K_{-4},K_{-2},K_0$ are antisymmetric and $K_{-1}$ symmetric by the same coefficient parities. At degree zero its part of highest angular differential order is exactly
$$
                    \frac{L_0^2\psi}{192}\sin(4\varphi) .           \tag{H.6}
$$
Indeed the source for this term is $-L_0^2\psi\sin(4\varphi)/12$ and the angular divisor is $-16$. The term itself vanishes on both straight rays. All other terms at degree zero, including the boundary correction, involve at most two angular derivatives of $\psi$ with real coefficients.

As in G3, the test has a residual bounded in $L^2$ by a fixed finite norm of $\psi$. The inner cylinder contributes the constant
$$
                          -2\pi\int\psi\,\dot d .
$$
To verify the absence of lower cross terms, take the shape derivative with the basis held fixed for now. Its degree-two and degree-four terms have the form (G.7) with differentiated amplitudes, since the annulus misses the seam for each fixed $\delta$. The leading product of $K_{-4}$ and the degree-two derivative integrates to zero on the straight angular interval by orthogonality. The shifts of the endpoints of order $r^2$ make a vanishing error after multiplication by $r^{-2}$, since both straight angular factors vanish there. At total degree zero the degree-two field term paired with $K_{-2}$ and the symmetric parts at degree four paired with $K_{-4}$ integrate to zero by opposite interchange parities. The only remaining term uses $\sin^2(4\varphi)$ with factor $-8$, giving the displayed constant.

## H4. Face products through the constant term

Form the face products $M_I,M_\Sigma$ of the increasing-coordinate derivatives of $W_Q$ and $K$, times the conormal factor $1+f_s^2+R_c^{-2} f_\theta^2$ for the appropriate graph $f$. Write
$$
                         M_2=\frac23(c_Q L_0\psi-\psi L_0c_Q).
$$
The face expansions are
$$
 \begin{split}
 M_I &=8c_Q\psi\,s^{-4}+(M_2+16d\psi)s^{-2}
                  +A_{-1}s^{-1}+H+J_d+O(s^{1/2}),\\
 M_\Sigma &=-8c_Q\psi\,s^{-4}+(-M_2+16d\psi)s^{-2}
                  +B_{-1}s^{-1}-H+J_d+O(s^{1/2}),\\
 J_d&=\frac43 d L_0\psi-\frac45\psi L_0d .
 \end{split}                                                       \tag{H.7}
$$
The errors use a fixed finite norm of $\psi$. The two terms of order $s^{-1}$ will not be used by (H.2). There is no order $s^{-3}$ since the cubic solution term and the relative first singular correction both vanish and the graph starts at cubic order.

Here $H$ is completely specified as the constant coefficient in $M_I$ using $d=0$ at fixed $c_Q,e$. For explicit computation take $W_Q$ through degree six by the recursive wall trace and equation with those coefficients, and $K$ through degree zero by (H.5) and the same singular recursion. Multiply their $q$ derivatives at $q=h(-p)$, $p=s$, by the metric factor and retain degree zero. To check (H.7), the two leading test derivatives on the first face are $4\psi s^{-5}$ and $(L_0\psi)s^{-3}/3$. They change sign on the second face. Combine with (G.8) and (H.4), using the fact that the derivative of the $\cos(6\varphi)$ term in (H.4) vanishes on both straight rays. This gives the displayed $s^{-4},s^{-2}$ and $J_d$ terms. Corrections from evaluating the derivative of the $d$ harmonic at the cubic graph have relative order four by oddness across the straight face, so do not enter $J_d$. The other degree-zero terms in the two products have opposite signs. Indeed through relative order four an odd change of graph or operator coefficient occurs first at relative order three and cannot pair with an order-one change. The remaining coefficients, including the leading order-four metric correction, preserve the even-degree interchange parities of H3. The angular term of $e$ is symmetric, so it too enters with opposite signs. The remainder bound follows from the degree-six field expansion with remainder of order $6+1/2$ and the singular expansion through zero with all subsequent terms bounded by $O_{\rm ann}(r^{1/2})$.

Define the differential expression $\mathcal H(D;c_Q,e)$ by
$$
                     \int\psi\,\mathcal H(D;c_Q,e)
                                    =\int D H .
$$
This is a finite differential expression obtained by integration by parts on the circle. We need its endpoint behavior. The part of $H$ containing four angular differentiations distributed over $c_Q,\psi$, keeping the indicated $L_0$ operators, is
$$
      \frac{c_Q L_0^2\psi}{24}
               -\frac{(L_0 c_Q)(L_0\psi)}{18}
               +\frac{\psi L_0^2 c_Q}{48}.                         \tag{H.8}
$$

In fact the first term comes from (H.6), the second from the product of the two order-two relative corrections, and the third from the particular degree-six field contribution $r^6 (L_0^2 c_Q)\sin(2\varphi)/(12\cdot32)$. Its radial divisor is $36-4=32$. These particular terms already vanish on the straight rays, so the trace adjustments cost at most two angular derivatives. The remaining degree-zero terms consist of $24e\psi$ and expressions using $c_Q,\psi$ with at most two total angular derivatives and real coefficients. This also follows from the recursion, since using a nonconstant term of the lower operator or a geometry correction consumes additional radial degree without adding angular order.

Let $\omega_Q=\Im(\bar c_Q c_Q')$. At $\theta_*=0,\pi$ and for even $D$ with $D(\theta_*)=0$, we have
$$
       \Im\big(\bar c_Q\,\mathcal H(D;c_Q,e)\big)(\theta_*)
                  =\frac7{36}\,\omega_Q'(\theta_*)D''(\theta_*).
                                                                    \tag{H.9}
$$
Indeed $D'=0$ and $c_Q'=0$ there by parity. In the lower part only a real multiple of $c_Q D''$ may survive, with zero transverse projection. In (H.8) integration by parts yields the terms
$$
       L_0^2(c_QD)/24-L_0(DL_0 c_Q)/18+D L_0^2c_Q/48 .
$$
The terms with $c_Q D^{(4)}$ or constant multiples of $c_QD''$ are again parallel. The coefficient of $c_Q''D''$ is $6/24-1/18=7/36$, proving (H.9). The term with the unknown actual $e$ does not enter that endpoint coefficient.

Use the Green formula with $K$, remembering that the chamber boundary derivative trace of a positive graph displacement is minus that displacement times the increasing-coordinate derivative. The $-2\pi$ normalization above and the two signed products in (H.7) give
$$
 \begin{split}
 \dot d={}&-\frac1\pi\left[
        8c_Q X+\frac23\{L_0(c_QY)-Y L_0c_Q\}
                       +\mathcal H(D;c_Q,e)\right]\\
 &-\frac1\pi\left[16d A+\frac43 L_0(dB_1)-\frac45 B_1 L_0d\right]
                              +i\mu d+\mathcal E_4 .               \tag{H.10}
 \end{split}
$$
The bulk error uses (G.5), the wall error uses the support and size in (H.2), and the order $s^{-1}$ terms have zero moments. Thus both $\mathcal E_2$ and $\mathcal E_4$ satisfy (G.3) with $M_*$ and possibly a larger fixed finite $k_0$. The last basis term in (H.10) has now been included.

## H5. Joint exact iteration

Take the same angular sequence of W3 with $N=N_j$, $M=M_j$, $N'=N_{j+1}$. Put
$$
                             E_*=\|R\|_\infty+\|d\|_\infty .
$$
Truncate all current coefficient data $c_E,c_Q,d,e$ at order $N$. Their tails satisfy (W.6) through every required fixed finite angular order by F6, increasing the fixed extraction order and decreasing the exponential constant if necessary. Use tildes for the truncated quantities. Products, conjugation and real or imaginary parts are continued to the complex angular strip as in W2.

First solve (W.2) for $A_1,B_2,\mu$ instead of $X_1,Y_1,\mu$, with exactly the same right side. This removes $\widetilde R$ in the first two principal terms of (H.3). Next solve
$$
        8\widetilde q X+\frac23\{L_0(\widetilde qY)-Y L_0\widetilde q\}
              +\mathcal H(D;\widetilde q,\widetilde e)
                        =\pi\widetilde d,\qquad
                          \widetilde q=\widetilde c_Q .             \tag{H.11}
$$
For $D$ take $\sin^2\theta(a_*+b_*\cos\theta)$. Its second derivatives at $0,\pi$ are $2(a_*+b_*)$ and $2(a_*-b_*)$, so by (H.9) choose $a_*,b_*$ to solve the two transverse endpoint equations exactly. The coefficients $\widetilde\omega_Q'(\theta_*)$ are bounded away from zero by $C^2$ closeness to $1+i\cos\theta$.

Now solve
$$
        \frac43\widetilde\omega_Q Y'
             =\Im\left(\overline{\widetilde q}
                        [\pi\widetilde d-\mathcal H(D;\widetilde q,\widetilde e)]\right).
$$
The right side vanishes at both endpoints and is even. The Wronskian has only these simple zeros and is odd. The quotient is regular, odd and periodic, hence has zero circle integral and a periodic even primitive. Use $Y(0)=0$. The real part against $\overline{\widetilde q}$ now gives $X$ by division by $8|\widetilde q|^2$. This supplies a real even solution of (H.11), including its endpoints.

All these solved controls are bounded by $C N^{L_0'}E_*$ on a strip of width $a'/N$ for fixed constants $a'>0,L_0'<\infty$. For the first two functions and the scalar this follows from (W.5). For the others all coefficients on the starting strip have at most polynomial bounds in $N$ by their finite bandwidth and the common bounds of F. The truncated $\widetilde d$ has strip bound $C N E_*$. Operations producing $\mathcal H$ are a fixed number of differentiations and products. Division by $\widetilde\omega_Q$ uses the same endpoint factorization as in W2; for the numerator vanishing at an endpoint, factoring out the endpoint variable costs at most a constant times $N$ on a smaller strip by Cauchy's estimate. Integration for $Y$ costs only a bounded length. Subsequent differentiations on smaller strips cost further fixed powers of $N$. This proves the bound and gives (W.7) with $E_*$ and the required finite derivatives for the truncation of all five functions at $M$.

Implement the truncated controls (H.2) with $\delta=N^{-D_0}$, the same basis update and the same actual end retuning as in W3. Their cost in the fixed graph norm and basis norm is at most $C N^L E_*$ for some fixed finite $L$ after fixing $D_0$. Their cost in any fixed $C^r$ norm is bounded by the analogous estimate with a possibly larger finite exponent depending on $r$. The finitely many powers in $N$ for the *angular amplitudes* are independent of $D_0$. Thus $D_0$ can be chosen first to make the sum of both (G.3) errors through frequency $N'$ at most $C N^{-4} E_*$. The terms involving $R,d$ explicitly in (H.3) and on the second line of (H.10) cost at most
$$
                       C N^{L'} E_*^2+C e^{-c_4(\log N)^2}
$$
in that finite sum for some fixed $L',c_4>0$. Indeed the truncated discrepancies with any required derivatives have bounds by fixed powers of $N$ times $E_*$, and the discarded tails are exponentially small in $(\log N)^2$. Each of these explicit terms multiplies a discrepancy or its derivative by a control or its derivative. The same tail estimates justify using the truncated coefficient data to solve the principal equations.

All remaining estimates of W3 now apply to the pair of discrepancies. Specifically the uniform analytic dependence of F provides the genuine quadratic Taylor remainder also for $d$ via E in the chamber. The rotated exact fields in F6 give the new tail beyond $N'$ on both components. Increasing $L$ if necessary gives
$$
           E_{\rm new}\le C\left(e^{-c_5(\log N)^2}
                         +N^{-4}E_*+N^{2L}E_*^2\right).
$$
As in W3 choose the initial $N_0$ and smallness threshold with the fixed uniform constants, then choose $b,\eta$ and the actual balanced reference of B. Its initial $E_*$ is $O(b)$ because (B.1) holds exactly. The iteration remains small, crosses every fixed polynomial decay rate in $N_j$, and converges with summable costs in every fixed smooth norm. Both discrepancies vanish in the same limit by continuity. The physical and full spectral assertions of W persist.

Finally at exact $R=d=0$ the two normalized polynomials related by $W_Q(p,q)=-W_E(-p,q)$ agree through degree four by (G.7). They also agree at degree five since the two boundary traces and differential equations are then the same through this order and there is no degree-five Dirichlet harmonic. Both have no logarithm through degree six by H3. Differentiating and returning to the common physical normal and geodesic distance shows agreement through order four in the two pressures, with remainder $O(s^5)$. This proves H. The next equation concerns the actual free $\sin(6\varphi)$ coefficient in the continued polynomial. Neither its equality nor the degree-ten exterior log equation is imposed by H.


## C2. A real transport equation with one scalar compatibility condition

Let $m=6,10,14,\ldots$, $n=m+4$, $\gamma=m/6$. We use even circle functions for the $J$-symmetric geometry. Put $\omega=\Im(\bar c c')$. This is odd under $\theta\mapsto-\theta$ and by (C.1) has just two zeros, simple at $0,\pi$. For even $F$ define
$$
 \ell_\omega(F)=\operatorname{FP}\int_0^\pi
                           \frac{F}{\omega|\omega|^\gamma}\,d\theta .
                                                                    \tag{C.2}
$$
The finite part subtracts the diverging powers at the two endpoints, using the ordinary distance to each endpoint. An integral value by this convention is equivalent to the constant term after separate cutoffs tend to zero. There are no logarithmic endpoint integrals because $\gamma=1+2j/3$ for $j\in\mathbb N_0$, and an integral $\gamma$ is always odd, while the Taylor indices of the smooth factors at the endpoints are even.

For integer $q>\gamma$ the equation
$$
                      \omega f'-\gamma\omega'f=F                   \tag{C.3}
$$
has an even $C^q$ solution exactly when $\ell_\omega(F)=0$, for $F\in C^q$ even and $\omega\in C^{q+1}$ odd as above. The solution is unique. Indeed on the open interval $(f/|\omega|^\gamma)'=F/(\omega|\omega|^\gamma)$. At the left endpoint $x=\theta$ write $|\omega|=x w(x)$ with $w>0$ even, and $B=F/(\operatorname{sign}(\omega)w^{1+\gamma})$. The unique branch with even regularity there is
$$
 f(x)=w(x)^\gamma\left[
          \sum_{0\le j<q,\ j\ {\rm even}}\frac{B_j x^j}{j-\gamma}
          +\int_0^1 t^{-1-\gamma}\big(B(tx)-P_{q-1}B(tx)\big)\,dt
                              \right] .                             \tag{C.4}
$$
Here $P_{q-1}B$ is the Taylor polynomial and $B_j$ its coefficients. After $l\le q$ derivatives the differentiated remainder is bounded by a constant times $\|B\|_{C^q} t^q x^{q-l}$ before multiplication by $t^{-1-\gamma}$. Thus the solution is bounded in $C^q$. The other homogeneous branch, a nonzero multiple of $|\omega|^\gamma$, has no even $C^q$ extension. At the right endpoint use $x=\pi-\theta$ and a reversed sign for $B$. Agreement of the two primitives is exactly (C.2) equal to zero.

These operations are real analytic in the stated norms locally, by the formulas, bounded division of odd functions by the endpoint variable with loss of one derivative, and smooth pointwise powers of positive functions. To define an analytic solution map for general right sides, choose a smooth nonnegative nonzero $\eta$ compactly supported in $(0,\pi)$, extended evenly to the circle. Apply (C.4) and the interior primitive to
$$
                F-\eta\,\ell_\omega(F)/\ell_\omega(\eta) .
$$
Denote the result by $\mathcal S_\omega F$. This map is consistent as $q$ increases, by uniqueness of the even solution for the corrected right side.

# Starting the sixth-degree comparison and the degree-ten exterior test

## J1. Normalizations and the small-frequency limit

Use the scaled variables of F, the fourth coefficient of G, and the harmonic coefficient of H3 at degree six. Write $e_E,e_Q$ for the coefficients of $r^6\sin(6\varphi)$ in the respective normalized fields, taking the other particular terms with no such harmonic. They are defined independently of whether the two amplitudes $c_E,c_Q$ agree. If $c_E=c_Q$ and $d_Q=0$, continuation of the ordinary polynomials at degree six requires $e_E=e_Q$. Indeed negating and reflecting as in W4 preserves the sign of this sine harmonic.

Let $T$ denote the degree-ten exterior obstruction, taking the coefficient in the **scaled** positive coordinate $u$ of F and using the normalized real pair. By real linearity $T=0$ is precisely the physical exterior test. Write $h_j$ for the coefficients in this scaled graph. In the present proof $h_6=0$ and we vary $h_7,h_9$, with $h_8$ immaterial. The trace calculation gives the direct variation
$$
      2c_E g+\Lambda(f;c_E),\qquad
      \Lambda(f;c_E)=L_0(c_E f)/18-f L_0c_E/6,
      \quad L_0=b^2+1/4+\partial_\theta^2,                         \tag{J.1}
$$
for $\Delta h_7=f,\Delta h_9=g$ at fixed actual free data. In terms of the two amplitudes $c_E,e_E$, $T$ is a linear differential expression in these data for fixed graph. In the trace calculation the scaled free center coefficient at degree six equals $-e_E$ plus a fixed differential expression in $c_E$ since $\sin(6\pi/4)=-1$. Its multiplier in $T$ is $-4b^2/105$ by (T3) after rescaling. In particular this multiplier vanishes at $b=0$.

At $b=0$ with **constant** $h_7=f_0,h_9=g_0$, one has
$$
            T=C_4\, c_E^{(4)}+C_2(f_0)c_E''+C_0(f_0,g_0)c_E ,
              \qquad C_4=1/(32\cdot405)\ne0.                     \tag{J.2}
$$
Here the value of $C_4$ is the coefficient in the trace formula with $32T$ and $H_j=(\sqrt2)^{j-1} h_j$ in model-scaled variables. Formula (J.1) shows the slope of $C_2$ in $f_0$ is $-1/9$ and that of $C_0$ in $g_0$ is $2$. Fix $f_0,g_0$ by $C_2=C_4$ and $C_0=0$. Then
$$
        T=C_4(\partial_\theta^4+\partial_\theta^2)c_E               \tag{J.3}
$$
at this static reference, annihilating $1+i\cos\theta$. We use (J.3) for a derivative at the reference, without setting the wave number to zero in the final exterior problem.

We record a refinement of F3 for a compact smooth rotational family of scaled central bodies, with the same end construction. On the isolated scaled central body at $b=0$ let $E_i$ be the ratio of the degree-six harmonic to the leading coefficient of the two positive meridian factors of the static constant and transverse dipole solutions of O2, $i=0,1$. The cosine factor is removed in order one. Then, with the same normalization by the disconnected mean and first cosine as in F3,
$$
         c_E=1+i\cos\theta+O(b),\qquad
         e_E=E_0+i E_1\cos\theta+O(b).                            \tag{J.4}
$$
The estimates are in every prescribed fixed finite angular norm, first on the disconnected configuration and then on the actual base for sufficiently small $\eta$ depending on $b$. Here the static body is taken at the limiting scaled shape at $b=0$. In the families used below the chart change is $O(b^2)$ in each fixed norm, including the small change in the quintic coefficient.

To prove the second formula, work in fixed charts at $b=0$, absorbing this $O(b^2)$ change by the local analytic estimates, and examine the entire outgoing response on the scaled central collar through first order before normalization. The physical incident from the remote two-ball background has the form $C+bD_z Z_*+O(b^2)$ there, $Z_*$ the scaled axial coordinate of incidence. By O3 the return contributes an $O(b)$ constant and an $O(b^2)$ variation. At fixed scaled shape the interior equation has no first derivative in $b$ at zero. The spherical radiation multiplier derivative at zero is supported on the constant spherical harmonic: in O2 the linear coefficient of $P_l$ for $l\ge1$ is $-i$, cancelling the derivative of the exponential factor. Thus the derivative of the constant-input solution has constant right side on that sphere in the truncated boundary condition and zero wall trace. It is a scalar multiple of the static constant-input field by uniqueness, since the static input constant has nonzero constant forcing there. Accordingly the total through order one is a scalar multiple $C+O(b)$ of the static monopole solution plus $bD_z$ times the static transverse dipole solution, with $O(b^2)$ remainder in local energy and the extracted fixed orders by E. This applies with bounded regular incident returns by the same linear estimates. Using the mean and first cosine to define $T_b$ and $\|T_b\|=O(1/b)$ gives (J.4). At fixed $b$ use the convergence on unchanged central collars in F3 to pass to the connected base within the stated error. This proof uses the whole pure-wave background, including its return.

## J2. A symmetric radial pulse inside the balanced prototype

Keep the meridian construction of B on the fixed small cell scale $\varepsilon$, with the two arc controls $\xi$ in their small compact ball. The meridian passage width $\ell$ will be taken small later. Inside a still smaller scaled collar of the vertex, use the rotational displacement
$$
 \Delta h(-s)=F(s),\qquad \Delta h(s)=-F(s),\qquad
 F(s)=\sigma^5\chi_6(s/\sigma)X+\sigma^3\chi_4(s/\sigma)Y,
                       \quad s>0 .                               \tag{J.5}
$$
Here $X,Y$ are real scalars in a fixed bounded set, and the two smooth profiles supported in $(1,2)$ are dual to $s^{-6},s^{-4}$ in that order. Thus $\int s^{-6}F=X$ and $\int s^{-4}F=Y$. Use $\sigma$ small compared to the fixed cell size. The chamber is shrunk equally in both transverse graph coordinates and the exterior expanded equally.

We compare two pairs of normalized scalar problems separately for $i=0,1$.

* The exterior factors are those defining $E_i$ in J1 in the isolated scaled static domain.
* The interior factors are the Poisson kernels on the **unopened** cell of B at $b=0$, at the centered pole, with their scaled potentials $(1/4-i^2)/R_c^2$ in $(p,q)$ units. All ratios in J2 use the $(p,q)$ units, so a fourth ratio computed in B3 variables is divided by $\varepsilon^2$ and a sixth ratio by $\varepsilon^4$.

In each case divide the original factor by its positive leading coefficient. In the newly perturbed solution divide again by its own new leading coefficient. In these conventions (J.5) has the following effects on the sixth ratios, with $L_i=1/4-i^2$:
$$
 \begin{split}
    \Delta E_i&= \frac8\pi(X-L_iY/30)+\kappa_* Y^2+o(1),\\
    \Delta e_{Q,i}^{\rm cell}
             &=-\frac8\pi(X-L_iY/30)+\kappa_* Y^2+o(1).
 \end{split}                                                       \tag{J.6}
$$
The constant $\kappa_*$ is real and the same in both lines and both orders. Each fourth ratio changes by $o(1)$. Both comparison problems here use the limiting shape at $b=0$, including its vanishing quintic coefficient.

To prove (J.6), first note that the unperturbed normalized local norms in a fixed vertex neighborhood are uniformly bounded, even as $\ell$ decreases. For the cell this follows from B3 at fixed $\varepsilon$ by compactness. For the exterior the static monopole and transverse dipole factors are positive by O2. One can use the proof in the final three paragraphs of F4 locally. For the dipole divide by the scaled cylindrical radius before lifting, which is harmless on this patch. The collar and a smaller reference point for this estimate can be chosen independently of the passage width, as can the local sector barrier giving the lower bound on the leading coefficient in terms of the reference value. Thus E bounds the needed coefficients, including $E_i$, uniformly. The cutoff near the vertex will be chosen inside the fixed polynomial arm portions before the deformations (J.5).

The inverse for a compactly supported perturbation of the exterior static problem has uniform local energy bounds as well. For the difference field use the whole-space Dirichlet integral and the closure of smooth compactly supported exterior functions, extending by zero for the Sobolev bound of the local $L^2$ norm. The form is coercive with this norm regardless of the outer shape, and the data from the graph variation are supported in the fixed patch. This works for each angular factor by rotational invariance. For the cell use the coercive inverse of B3 after subtracting the singular part supported away from the perturbation, with fixed nonzero kernel normalization. Hence the estimates (P.5)–(P.7) apply with $m=6$, $\delta=\sigma$ and with constants uniform in the parameters just discussed. For precision, the norm of the local graph derivative is $O(\sigma^2)$, so on the complex disk of radius $c\sigma^{-2}$ the pulled-back operator difference is small in the energy form norm, and the changed form on the unperturbed normalized field has dual norm $O(\sigma^2)$. The substitution and scaled regularity proof of P2 is unchanged, with the separate two quadrant walls in the cell. No angular estimates are needed beyond the fixed two sectors. The inner expansions through degree six are ordinary polynomials by H3. It follows that at field degree $l=2,4,6$ the Taylor coefficients of order $j\ge1$ in a scalar parameter multiplying (J.5) are bounded by
$$
                          C\sigma^{2-l}(C'\sigma^2)^j .
$$
In particular the new leading coefficient is $1+O(\sigma^2)$. At degree four it remains to show that the linear term tends to zero. Use (H.5) and its face formula, with $\psi=1$ after removing each fixed angular factor, using the corresponding scalar $L_i$. The leading singular densities are opposite, so cancel on the equally displaced faces. All remaining densities are $O(s^{-2})$ on the support, and their integrals against $F$ are $O(\sigma^2)$. The bulk term is $O(\sigma^4)$ by the Eulerian form of (P.5). The same proof applies with the exterior wall coefficient or one can use the exact symmetry there.

For $e$ use the singular test beginning
$$
   r^{-6}\sin(6\varphi)+
    r^{-4}\left(\frac{L_i}{20}\sin(6\varphi)-6k\cos(4\varphi)\right),
$$
where $k$ denotes the common cubic coefficient in the relevant quadrant. Continue by P3 with separate wall corrections, lifting and cutting off as in G3. Indeed the order $-4$ trace error of the first term is $6k$ on each ray, cancelled by the displayed cosine. Both leading derivatives are $6s^{-7}$. As in (P.9) the inner constant from $e$ is $-3\pi$ times its change. The other constants pair only lower changes, already $o(1)$. On multiplying the increasing-coordinate derivatives with the conormal graph factor on each arm, the leading density is $12s^{-6}$, followed by zero at $s^{-5}$ and by
$$
                          (3L_i/5-L_i\ \pm24d)s^{-4}
$$
at the next order by (G.8). The $d$ terms cancel. The remaining densities are $O(s^{-3}(1+|\log s|)^k)$ for some fixed power here. With the two opposite domain signs of (J.5), Green's formula gives exactly the two linear terms in (J.6), up to $o(1)$.

The only other nonvanishing term can be the quadratic one at degree six. As in P4, in the meridian scaled by $\sigma$ the first Eulerian variation divided by $\sigma^4$ converges on the annulus to $\pm Y$ times the unique finite-energy harmonic function on the quadrant with traces $-2s\chi_4(s)$ on both rays, the sign being that of the graph motion. The $X$ term is smaller by $\sigma^2$. For any sequence of parameters compactness on scaled annuli follows by the same energy and smooth estimates, with uniqueness by the logarithmic strip argument, so convergence is uniform. Formula (P.6) for the second coefficient now gives the same limiting scaled trace on both domains and in both orders, since the sign occurs twice. The term containing the second field derivative is smaller because the order-two field is $2pq$ and has zero second derivative in the displacement coordinate. Only the $6s^{-7}$ leading singular test derivative survives. This proves the common real multiple $\kappa_*Y^2$. Terms of order at least three vanish by the coefficient bound above, and division by the slightly altered leading coefficients changes the bounded resulting ratios by $o(1)$. This proves (J.6).

## J3. Simultaneous initial smallness, with exact triplet

Also add the rotational displacement
$$
              \zeta(u/\tau)(f_0u^7+g_0u^9)
$$
on both signs of the graph variable, with $\zeta$ smooth, supported on $(-1,1)$ and equal to one near zero. This gives the desired exact jets of J1. The change of all ratios through degree six is $o(1)$ for fixed $\sigma$ as $\tau\downarrow0$, uniformly on the same families. Indeed the graph change has $C^6$ norm $O(\tau)$ and the local chart and energy estimates used above, followed by E with $N=6$, give the claimed continuity. One can keep the annulus (J.5) outside this new collar. The comparison in the exterior remains uniform as $\ell$ decreases by the same local estimates and static coercivity. With $\sigma,\tau$ sufficiently small the displacements preserve the graph properties of B4. Their sizes divided by the distance to the seam and their first derivatives are uniformly small. Each is rotational. Retain the identical formulas at positive $b$, with the original polynomial through degree five from F1.

Here are the simultaneous parameter choices. Use the pair of divided fourth ratios in (B.4) for the **true** two chamber sectors. Use as the other pair the difference of the two **static** exterior ratios $E_i$ on the perturbed limiting shapes and the corresponding **actual** chamber ratios $e_{Q,i}$ in $(p,q)$ units. In all four entries the chamber sectors are on the triplet corrected by the two end controls, and the ratios are continuous in $(\xi,X,Y)$ by F2, F4 and B4. The static shaped exterior used in these entries need not include the corrected far ends. Their physical effect on the normalization has already been taken into account in (J.4).

Choose the compact ball of $\xi$ and then $\varepsilon>0$ as in B4, allowing strict margins for the self-map there. At fixed $\varepsilon$ the unperturbed centered kernel ratios and the unperturbed static exterior ratios are uniformly bounded by J2 independently of $\ell$. Put
$$
                    \mathcal L(X,Y)_i=\frac{16}{\pi}(X-L_iY/30).
$$
This map is invertible since $L_0-L_1=1$ in the scalar notation of J2. Choose the closed ball for $(X,Y)$ large enough that applying $\mathcal L^{-1}$ to the unperturbed ratio differences plus any error of size at most one lands strictly inside it. Next choose $\sigma$ and then $\tau$ small. By (J.6) and its fourth-order estimate, the pair of centered fourth data stays within the strict error margin of B4 and the static exterior minus centered kernel sixth difference differs from its unperturbed value plus $\mathcal L(X,Y)$ by less than $1/3$. Here the unperturbed values are evaluated at the same $\xi,\ell$, and the fixed powers of $\varepsilon$ in the fourth pair do not affect the choices.

Fix $\ell>0$ sufficiently small, then $b>0$ sufficiently small and finally $\eta>0$ sufficiently small depending on $b$. The actual chamber ratios approximate those of the comparison kernels uniformly on the two compact balls. Indeed on the unopened cell B4 expresses **both** ratios as weighted averages over the small arc, and B3 gives uniform continuity in the pole for the compact family with $\varepsilon,\sigma,\tau$ fixed. The change of the centered kernel ratios from $b=0$ is uniformly small by continuity in shape and potential. The physical inputs are positive on the passage by F4 with the small cap cut as before. Hence the two prescribed error margins hold with the true chamber ratios. Subtract from $(\xi,X,Y)$ the two actual residual pairs multiplied respectively by the inverse derivative of (B.3) and by $\mathcal L^{-1}$. This continuous map takes the product of closed balls into itself. A fixed point gives
$$
             d_Q=0,\qquad c_Q=1+i\cos\theta,\qquad
                          e_Q=E_0+iE_1\cos\theta .                \tag{J.7}
$$
The two sector amplitudes here are normalized afresh as in F4 before freezing the reference moments and choosing the initial identity basis.

All newly selected shape parameters other than $b,\eta$ lie in compact sets, with the three additional scales fixed strictly positive. Consequently all estimates of F hold uniformly in the same sense as in the last paragraph of B4. In particular for each prescribed finite set of angular orders we obtain on these starting configurations
$$
      \|c_E-c_Q\|+\|d_Q\|+\|e_E-e_Q\|+\|T\|=O(b) .                \tag{J.8}
$$
This uses (J.4), (J.7) and (J.3), with the remaining coefficients in the tenth trace bounded and smooth in $b^2$. The small-frequency comparison establishes a uniform starting estimate for actual **positive** $b$ with the original physical wave number one. The desired zeros of the four entries require a further nonrotational, physical iteration.


# Actual pressure alignment through degree six and simultaneous vanishing of the tenth exterior obstruction

## J4. Claim and the enlarged moment table

**Theorem J.** One can obtain the physical assertions of Theorem H on one and the same finite $J$-symmetric geometry, together with
$$
                  e_E=e_Q,\qquad T=0
                             \quad\text{on }S^1.                   \tag{J.9}
$$
Use the precise normalization in J1. The two physical conormals in each phase then agree through degree six in the distance to the seam, and the true exterior expansion has no logarithm through degree ten. The graph has the same five-jet as in F1, with possibly changed seventh and ninth jets. This statement does not impose the next free chamber harmonic, or the interior-face conditions needed for a zero of the Robin loss.

We give the proof as a single iteration starting with J3. In F1 take the norm order $K$ sufficiently large for the fixed extractions and formulas below. In the space $\mathcal X$ allow changes with zero jets through **six** instead of $K$, keeping the same $C^K$ norm. The graph pullbacks, smallness estimates and the rotated analytic bounds of F5–F6 hold without the extra vanishing conditions. Indeed their form estimates use only the small first derivatives and the fixed leading geometry. For coefficient estimates we use E in the quadrant formulation of F1 through degree eight, permitting logs, with a fixed finite number of angular derivatives. The trace formula J1 is then an analytic function of these data and two additional graph jets. The usual basis and end correction will be made for every graph change. Retain $h_6=0$ throughout, with all functions even in $\theta$.

Use $R=c_E-c_Q,\ d=d_Q,\ S=e_E-e_Q$ and the actual $T$ of J1. The symbol $T_{\rm a}$ below denotes the antisymmetric displacement called $T$ in H2. Introduce the enlarged table with $P,T_{\rm a}$ having exactly the displacement meanings in H2:
$$
 \begin{array}{c|rrrrrr}
              j&6&4&3&2&1&0\\ \hline
        [P]_j      &X_6&Y_6&0&A&0&B_1\\
        [T_{\rm a}]_j&0&X&0&Y&t_1\cos(3\theta)&D .
 \end{array}                                                       \tag{J.10}
$$
Here $A=A_1+Y/2,\ B_1=B_2+D/2$. In addition the moments against $\log s$ are set to zero. Smooth dual profiles on $(1,2)$ exist by linear independence of the listed powers and the logarithm. Use the construction in H2 and add a multiple of the log dual, scaled by $\delta^{-1}$, of amplitude $-(\log\delta)$ times the prescribed zeroth moment. This realizes the absolute log moment exactly on $(\delta,2\delta)$. The maximal size is now at most $C\delta^{-1}(1+|\log\delta|)M_*$, where $M_*$ is the sum of the amplitude supremum norms, including the scalar $|t_1|$.

In what follows a weak error means a quantity bounded on Fourier character $l$ by
$$
                   C (1+|l|)^k\delta^{1/3}M_*                    \tag{J.11}
$$
for some fixed finite $k$. It includes errors multiplied by fixed-order differential operators with uniformly bounded sufficiently smooth coefficients, by testing on the adjoint applied to the character. Estimates G2 and H4 apply with the additional logarithmic factor, absorbed into (J.11). In using the face expansions one may first take one extra radial degree if necessary, so all terms of positive degree with fixed log powers are $O(s^{1/2})$.

The individual $c$ equations preceding (H.3), (H.3) itself and (H.10) hold with weak errors also for (J.10). The additional index $6$ is absent from those products. Index $4$ for $P$ cancels by the opposite coefficients in (H.7). At index $1$ in (H.7) one has $A_{-1}=B_{-1}$. Indeed this uses only the degree-five field against the leading test, the degree-two field against the degree $-1$ test, and possible face evaluation corrections. Under exchange of the two arms the degree-five field is antisymmetric, the leading test antisymmetric, the degree-two field symmetric and the degree $-1$ test symmetric. The asymmetry of the weight at this order is already included in those recursions. The graph correction to an increasing-coordinate derivative of a leading harmonic starts at relative order four, and there is no relative first correction to pair with a second one. The conormal factor likewise starts changing at relative order four. Thus opposite displacements at index $1$ cancel from $d$. These facts justify the two earlier solves without assuming that $d$ is zero in the iteration.

## J5. The sixth extraction on both sides

We specify a finite linear expression for the individual changes of $e_E,e_Q$, modulo (J.11). This also specifies the terms of these responses used in the tenth exterior equation. In each quadrant take the singular function
$$
 K_6=r^{-6}\psi\sin(6\varphi)+r^{-4}
       \left((L_0\psi)\sin(6\varphi)/20-6k\psi\cos(4\varphi)\right)+\cdots ,
                                                                    \tag{J.12}
$$
where $k$ is the common cubic graph coefficient in this quadrant. Continue through degree two by the separate-trace recursion of G3, setting the free sine harmonic at each later resonance equal to zero, using the angular harmonic convention for trigonometric polynomials. More generally if a particular solution is not trigonometric, one can use zero orthogonal projection on the angular kernel after subtracting a fixed endpoint lift. Use the polynomial convention whenever trigonometric. In the applications through degree zero one may equivalently use the construction below. Subtract the exact residual face traces as in G3 and cut off. The $L^2$ residual estimate is uniform with finitely many derivatives of $\psi$.

There is no logarithm through degree zero in (J.12). The cubic graph gives the displayed $-4$ term and there is no $-5$ term. The only remaining possible resonance through zero is at $-2$. Its possible log is a multiple of $r^{-2}\log r\sin(2\varphi)$. Pair the test by Green's identity with a local field polynomial through degree six having arbitrary smooth leading datum $c$, constructed as in H3. Its equation error is $O(r^5)$ and its two traces are $O(r^7)$, so all bulk and side integrals have limits at the vertex. The only log at power zero in the inner cylinder pairing is then a nonzero constant times the integral of $c$ against this multiple. Hence the multiple vanishes identically.

For clarity one can make a fixed smooth linear choice at all these orders without any piecewise convention. The negative orders in the **exterior** are Laurent polynomials in $z=p+iq,\bar z$ with coefficients differential in $\theta$. To see this start with pure powers $z^{-6},\bar z^{-6}$ and invert monomials by raising both exponents by one and dividing by their product times four. Through relative degree five, each term starting from a pure negative power at a lower step keeps its negative exponent strictly negative after these operations. In fact a starting total degree $-a$ has at most $a-1$ degrees left to add, and all exponent increments are nonnegative. The argument includes pure negative harmonic corrections. The particular terms therefore exist, and are symmetric under $p,q$ interchange. The trace corrections use symmetric homogeneous harmonics of each degree with equal traces, except when the residual is already zero at a resonance. Choose no free sine at such a resonance. Through degree $-1$ the chamber test can be chosen by negating and reflecting this exterior Laurent polynomial in $p$. The wall jets on its two sides give the reflected equations through those degrees. This prescription gives (J.12) in the chamber and fixes the lower resonant choices smoothly. At degree zero and beyond use the linear angular solve with endpoint lifts and a fixed kernel convention. We use these choices below.

Here is the precise response algorithm. Set the basis speed to zero during the following Green pairing.

1. Form the face products of the increasing-coordinate derivatives of $W$ and $K_6$, times $1+f_s^2+R_c^{-2}f_\theta^2$ on the corresponding graph. Denote them by $M_i^E,M_i^Q$, with the two faces indexed by $i$. Use the field data through degree eight, test data through degree zero, and all current graph coefficients contributing through the constant product term. Retain every nonpositive power of $s$, including its logarithmic part. The possible field log at degree eight is at most first power by H3 and the next simple resonance. Thus these are only the moments listed in (J.10), including $\log s$. There is no $s^{-5}$ term.
2. For each quadrant sum the two integrated products against the following displacements with the indicated signs:
$$
     E:\ (P-T_{\rm a}, P-T_{\rm a}),\qquad
     Q:\ (-P-T_{\rm a},-P+T_{\rm a})\quad (I,\Sigma).
$$
Here the signs include the Dirichlet differentiation. Integrate by parts in $\theta$ to pair against $\psi$.
3. Add the constant term of the inner cylinder integral
$$
        \int\!\int (Y\,\partial_r K_6-K_6\,\partial_r Y)\,r\,d\varphi\,d\theta
$$
using the two actual angular endpoints expanded at small $r$. In this instruction $Y$ denotes the differentiated **field**, computed through degree six by (G.7) and H3, with differentiated $c,d$ taken from the individual H2 formulas and (H.10) at $\mu=0$, omitting weak errors. Set its free sixth harmonic to zero for this calculation. Only graph jets through degree five are needed in this instruction, since the most singular product has power $-4$. The $c,d$ data enter by finite differential expressions.
4. Divide the resulting function paired against $\psi$ by $3\pi$. Finally add $i\mu e_Q$ to the chamber response only.

Indeed the omitted inner harmonic contributes exactly $-3\pi\int\psi\,\dot e$. The lower changes used in step 3 differ from the actual ones by weak errors, giving weak errors again. The bulk is bounded by G2 and the residual estimate, and the omitted positive-power terms on the annulus contribute at most (J.11). All endpoint and trace expansions here use bounded finite derivatives by F1. This proves the algorithm on actual varied fields including end retuning, without an unknown matching term at the current sixth order.

In particular the additional moments $X_6,Y_6$ enter the derivative of $S$ by
$$
    \frac4{3\pi}\left(12c X_6+\frac35 L_0(cY_6)-Y_6 L_0c\right),
                    \qquad c=(c_E+c_Q)/2 .                       \tag{J.13}
$$
They do not affect the inner lower terms. The face calculation is exactly that of J2 with $c$ restored, taking $\psi$ arbitrary and averaging over the two quadrants with opposite domain signs. The $d$ terms cancel. Projecting the expression in parentheses against $\bar c$ by imaginary part gives
$$
          \frac65(\omega Y_6'-\omega'Y_6/3),\qquad
                          \omega=\Im(\bar c c').
$$
The range on real even functions therefore has one scalar condition, (C.2) with $\gamma=1/3$, by the proof of C2 verbatim for this nonintegral exponent. We next show that the $t_1$ direction supplies the missing scalar.

## J6. A scalar missed by the principal sixth transport

Compute at the reference data $b=0,\ c_E=c_Q=1+i\cos\theta,\ d=0$. These are reference *coefficients* of the linear response, to be used by continuity on the actual configurations. No restriction on $e_E,e_Q$ is needed for this calculation. The $s^{-1}$ product, at relative order five in J5, is independent of the sixth free field harmonic, since the relative first corrections are zero and the homogeneous sixth harmonic creates no degree-seven term. It uses only the graph through degree six, with $h_6=0$.

Denote the relative order five exterior density by $M_5^E$, common to its two faces. On $\Sigma$ the chamber density at this order is $M_5^E$ and on $I$ it is $-M_5^E$. Indeed we can use zero sixth free harmonic on both sides for this coefficient. Then the field polynomials through degree seven are negatives of one another after $p$ reflection, by H3 and the nonresonant seventh equation. The tests are so related through degree $-1$ by J5. On $\Sigma$ reflection leaves the face parameter unchanged. On $I$ it evaluates the exterior Laurent density at $-s$, changing the sign of the $s^{-1}$ coefficient. Thus the $t_1$ derivative of $S$ paired against $\psi$ is
$$
                       -\frac4{3\pi}\int\cos(3\theta) M_5^E .
                                                                    \tag{J.14}
$$
There is no inner lower change for this control by J4.

We give reproducible exact arithmetic for (J.14). Use $P=p/\sqrt2,\ Q=q/\sqrt2,\ z=P+iQ$, and in these coordinates start the regular field and singular test with respective coefficient one at degrees $2,-6$ for their positive angular sines. The scaled graph divided by $P$ is
$$
                          H=P^2/2-P^3/48+O(P^6)
$$
at this reference. For angular Fourier order $j$ the lower operator is $2(1/4-j^2)(1+P+Q)^{-2}$. For either starting degree $a=2,-6$, form each homogeneous term $V_n$ up to $a+5$ as follows.

* Invert the source
$$
       -\sum_{r=0}^{n-a-2}2(1/4-j^2)(-1)^r(r+1)
                                          (P+Q)^r V_{n-2-r}
$$
by replacing $z^d\bar z^e$ with $z^{d+1}\bar z^{e+1}/(4(d+1)(e+1))$. At these degrees the denominators are nonzero as in J5.
* Subtract the order $n$ trace coefficient of the partial sum at $Q=PH$ times
$$
               \frac{\Re z^n+\Re(i\bar z)^n}{1+\cos(n\pi/2)}
$$
when the denominator is nonzero. When it is zero the trace vanishes, and use zero additional harmonic.

For input order $j$ and test order $l$ write $a_{j,l}$ for the coefficient at relative order five of the resulting product of $Q$ derivatives on the graph times $1+((PH)')^2$. This convention removes a common factor $2^{-5/2}$ from the corresponding physical scaled coefficient. Indeed the two fields contribute factors $2$ and $2^{-3}$ from their respective leading homogeneous normalizations, the two derivatives another $2^{-1}$, and $P^{-1}=\sqrt2\,s^{-1}$. The recurrence yields
$$
                    a_{1,2}-a_{0,3}=14/15,\qquad
                    a_{1,4}-a_{0,3}=-472/15.                       \tag{J.15}
$$
The accompanying standard-library script [outer-rim-lattice.py](outer-rim-lattice.py) implements these finite sums with rational pairs for Gaussian rationals. To reproduce its trace operation by hand, use $z^d\bar z^e=P^{d+e}(1+iH)^d(1-iH)^e$ and retain the binomial factors only through $H^2$ at relative order five.

In the imaginary projection against $1-i\cos\theta$, omitting the common factors $-4/(3\pi)$ and $2^{-5/2}$, the result is
$$
     \tfrac12[(a_{1,2}-a_{0,3})\cos(2\theta)
                       +(a_{1,4}-a_{0,3})\cos(4\theta)] .
$$
Indeed the imaginary input is $\cos\theta$ and the real input one, with the test-side derivatives transferred onto the products. Here $\omega=-\sin\theta$. Let $\ell$ denote the functional (C.2) for $\gamma=1/3$. Applying it to the transport of $\cos(n\theta)$ for $n=1,3$ shows
$$
       \ell(\cos 2\theta)=2\ell(1),\qquad
       \ell(\cos4\theta)=\tfrac54\ell(\cos2\theta).
$$
In fact the transport gives $(n+\gamma)\cos((n-1)\theta)/2-(n-\gamma)\cos((n+1)\theta)/2$. Also $\ell(1)\ne0$ since $\ell(\sin^2\theta)$ is an ordinary nonzero integral. Thus the displayed projected density has period $-(192/5)\ell(1)\ne0$. The choice $\cos\theta$ in place of $\cos 3\theta$ would fail this test.

The nonzero scalar persists under small perturbations in sufficiently high fixed angular norms of the lower data and for small positive $b$. This follows directly from J5 and (C.4) with $\gamma=1/3$, which also gives continuity of the finite part by subtracting the constant terms of the integrand after factoring out the endpoint singularities. At general current data the $t_1$ response is computed by the full J5 prescription. In particular no rotational or artificial standing-wave hypothesis is made on that data.

## J7. Supplying the missing scalar of the tenth test uniformly

The eighth and higher true coefficients are not external knobs in computing $T$. A direct jet control will change $T$ via (J.1), and the annular controls via the actual changes of $c_E,e_E$. Write this latter derivative as
$$
                   T_{\rm a}'=T_c\dot c_E+T_e\dot e_E ,
$$
using the individual H2 and J5 formulas with weak errors suppressed. Here $T_c,T_e$ are exactly the linear operators specified in J1 for fixed current graph coefficients. The direct transverse variation is $(\omega_E f'-\omega_E'f)/9$, where $\omega_E=\Im(\bar c_E c_E')$. Thus (C.2) with exponent one leaves one scalar again. Using $T_e$ alone would lose uniformity since it vanishes as $b\to0$. We instead use a free direction of the earlier $D$ control.

Work at the same reference as J6 with
$$
 c=1+i u,\quad u=\cos\theta,\quad \omega=u'=-\sin\theta,\quad
            e_Q=E_0+i E_1 u
$$
for arbitrary bounded real $E_0,E_1$, and take $h_7=f_0,h_9=g_0$ as in J1. We calculate a homogeneous direction of the principal solves of W2, H5 and J5–J6. Choose $A_1=B_2=\mu=0$. First take an arbitrary real smooth $D$ compactly supported inside $(0,\pi)$ and extend evenly. It contributes nothing at the two endpoints in (H.9). Choose $Y(0)=0$ and $X,Y$ from (H.11) with zero right side. Thus
$$
  Y'=-\tfrac18D'''-\tfrac7{48}\cot\theta\,D''
                               +aD'+b_*\cot\theta\,D                \tag{J.16}
$$
with bounded real constants $a,b_*$. Indeed (H.8) gives
$$
 \Im(\bar c\,\mathcal H)=\omega D'''/6+(7/36)\omega'D''
                                +a_1\omega D'+a_2\omega'D .
$$
The first two terms follow by differentiating the three products following (H.9). Every remaining term has the indicated lower form: the other operators have constant real coefficients in this angular model and use even total angular derivative order at most two, except for the multiple $24e_QD$ whose transverse part is a constant times $uD$. Solving $(4/3)\omega Y'+\Im(\bar c\,\mathcal H)=0$ yields (J.16). Use $t_1,X_6,Y_6$ from J6 and (J.13) to restore the sixth response to zero. This last operation leaves the earlier $c_E$ response unchanged.

Now $\dot c_E=-4(cY+\mathcal B(c,D))/\pi$. Apart from the factor $-4/\pi$ this is the pair
$$
                   F+i(uF+\omega D'/2-uD/6),\qquad
                    F=Y+D''/4+D/24.
$$
At this reference the tenth response is $C_4 L\dot c_E$, $L=\partial_\theta^4+\partial_\theta^2$ by J1. Its transverse period up to a nonzero fixed factor is
$$
 \int_0^\pi\frac{[L,u]F+L(\omega D'/2-uD/6)}{\sin^2\theta}\,d\theta,
 \qquad [L,u]F=4\omega F'''+6\omega'F''-2\omega F'.                 \tag{J.17}
$$
This is an ordinary integral because $F$ is constant near either endpoint and $L$ kills both $u$ and constants.

We check nonvanishing by integration by parts against $D$. At $x=\theta\downarrow0$ the leading coefficient on $D$ in (J.17) is
$$
                         -\frac{1235}{3}x^{-6}+O(x^{-4}).
$$
Indeed the first term of (J.17), after transferring derivatives to leave $F'$, has coefficient $-20x^{-3}+O(x^{-1})$. The two most singular contributions use $F'=D'''/8-7\cot\theta\,D''/48+\cdots$, giving $-150+175/3$ at $x^{-6}$. The second term uses $L(\sin^{-2}\theta)=120x^{-6}+O(x^{-4})$ and $-xD'/2-D/6$ at leading order, giving $-300-20$. The lower terms are uniformly bounded at the stated order for bounded $E_0,E_1$, by the convergent endpoint Laurent expansions. There is no cancellation. Choose a fixed nonnegative nonzero $D$ supported in a sufficiently small interval just inside zero to make this scalar bounded away from zero uniformly on the compact range needed in J3.

For the iteration take instead a fixed even trigonometric polynomial $D_*$ with $D_*=D_*''=0$ at both endpoints, retaining this nonzero scalar. To obtain it approximate the even smooth quotient of the chosen compact function by $\sin^4\theta$ by its Fourier polynomials in a sufficiently high fixed norm and multiply back by $\sin^4\theta$. Continuity here follows by the endpoint quotient in H5, by (J.17) understood as finite part for general even smooth inputs, and by C2. All coefficients used in these steps are bounded in the required norms uniformly in the compact range of the parameters. Thus the same scalar pivot persists for nearby data, with $b>0$ small. More explicitly for such data solve the earlier homogeneous principal equations with $D=D_*$, including the sixth solve of J6. Form the actual principal $T_{\rm a}'$ and take (C.2) of $\Im(\bar c_E T_{\rm a}')$ at $\omega_E,\gamma=1$. This scalar depends continuously on the input data in fixed finite norms, since all operations are finite differentiations, endpoint quotients, integrations, the finite-part operations of C2, and divisions by quantities bounded away from zero. Its value at the reference is the nonzero test just proved. In particular the higher current coefficients in J5 may be arbitrary in bounded sets: their contribution to the tenth pivot is multiplied by $T_e=4b^2/105$. There are no growing $\log\delta$ coefficients in these solves by the last moment condition in J4.

## J8. The simultaneous physical iteration

Here we describe the exact order of one linear solve, the tail estimates and the actual common update. Choose data as in J3 and restrict to a common small graph and frame neighborhood as in F5. In addition to the uniform fixed finite bounds, require the closeness conditions of W2, H5 and J6–J7 for all the pivots. This can be done uniformly. The reference values $(E_0,E_1)$ range over a fixed compact set by J3. All needed closeness apart from the bounded higher coefficients follows at the start from J1–J3, including the jets $h_7,h_9$. All maps of these data have uniform derivative bounds by F5, E, and the finite graph-jet evaluations. Even if an enlarged fixed norm raises the constants, these choices precede the final choice of $b,\eta$.

Use W3's $N,M,N'$, and define
$$
        E_*=\|R\|_\infty+\|d\|_\infty+\|S\|_\infty+\|T\|_\infty .
$$
Truncate current true data at $N$, including the four discrepancies separately. All input coefficients through degree eight, the needed graph jets and the data of $T$ have discarded tails bounded by $C e^{-a(\log N)^2}$ in any of the required fixed finite norms. In fact F6 and the same E estimate extend to all these inputs, and the graph itself has bandwidth bounded by the previous $M$, with trigonometric end motions as there. At the initial rotational graph the incident wave is still the prescribed one, and F6 gives a fixed-width strip. Products used in computing $T$ require only a fixed number of derivatives; either retain these derivatives in the uniform strip estimates or shrink the strip by a fixed factor, at polynomial cost in its inverse width. In particular the pivots stay away from zero on the truncated real data for all large $N$. In the following solve all coefficient data and discrepancies mean these truncations. The solve itself operates on whole angular functions.

1. Use (W.2) for $A_1,B_2,\mu$ as in H5. In $\dot R$ omit terms involving the products of $R,d$ with controls, and in $\dot d$ omit the terms involving $d$ times controls, as in H5. Take
$$
               D=\sin^2\theta(a_*+b_*\cos\theta)+t_*D_* .
$$
Choose $a_*,b_*$ by H5 to solve both transverse endpoint conditions. The scalar $t_*$ is free by the endpoint vanishing of $D_*$ and (H.9). Solve for $X,Y$ by (H.11) with this $D$.
2. Compute the full J5 response to the controls so far. Determine $t_1$ by compatibility of $\dot S=-S$ after transverse projection of (J.13), using J6. Solve for $Y_6$ by (C.4) at $\gamma=1/3$, then $X_6$ by real projection. These variables leave the preceding two solves unchanged. The individual change $\dot e_E$ used next includes all contributions, even from the earlier controls.
3. Determine $t_*$ by imposing (C.2) with $\gamma=1$ on
$$
                   \Im(\bar c_E[-T-T_{\rm a}']) .
$$
All previous answers are affine in $t_*$ and the coefficient here is bounded away from zero by J7. Substitute this scalar into **all** earlier answers. Solve (J.1) with right side $-T-T_{\rm a}'$ by (C.4) with $\gamma=1$ on its transverse equation, then use the real part to determine $g$. In forming the two individual responses in $T_{\rm a}'$ retain the H2 and J5 expressions before taking any differences.
4. Use the annular motions (J.10) and add on the full signed graph
$$
                \zeta(u/\delta)(u^7 f(\theta)+u^9 g(\theta)),
                                                                    \tag{J.18}
$$
with the cutoff from J3. This last motion implements the direct jets exactly. Its other linear responses in $c_E,c_Q,d,e_E,e_Q$ are bounded in any requisite fixed angular norm $C^j$ by
$$
                   C\delta(\|f\|_{C^{j+18}}+\|g\|_{C^{j+18}}).
$$
Indeed the graph in (J.18) has that bound in the mixed $C^6_u C^{j+18}_\theta$ norm. The proof of F5 for the variation of the local fields and retuning uses only first graph derivatives, and E in the version for the low mixed norm applies to the derivatives of the pulled-back fields. More explicitly the analytic form and coefficient estimates hold on a common ball in that mixed norm with these six fixed jets, so Cauchy's estimate gives the derivative bound. Thus the contribution of (J.18) to $T$ through the lower responses, beyond its direct jet term, has the same small factor with a fixed extra angular loss.

Each angular control above has norm at most $C N^{L_1}E_*$ on a strip of width $a_1/N$, for fixed $L_1,a_1>0$. The finite-dimensional scalars have the same bound. Indeed W2 and H5 apply, and all smooth input data have polynomial bounds on the initial strip, the discrepancies bounded by $CN E_*$ there. For (C.2) and (C.4), factor the endpoint zero of the odd Wronskian as in W2. On each endpoint rectangle use the Taylor subtraction in (C.4), taking a fixed integer $q>\gamma$. The differentiated remainder estimate there also holds on complex segments in the rectangle and costs at most a fixed power of $N$ by Cauchy's estimates on slightly smaller rectangles. For the finite part integrate the subtracted expression over the real interval, including the explicit finite parts of the subtracted powers. Away from the endpoints the primitive uses bounded paths on a zero-free strip, with the same real-sign choice of powers of the Wronskian analytically continued as in W2. The pieces agree by the scalar compatibility. These estimates and a fixed number of products, differentiations and nonvanishing divisions prove the claimed strip bounds. The homogeneous coefficient for $t_*$ can be computed separately with unit scalar and zero discrepancies, with polynomial bounds and the uniform inverse bound already proved. The radial factor $\log\delta$ in realizing (J.10) enters none of the principal equations.

Truncate the **solved controls** at $M$, including $f,g$, with the corresponding tail estimate (W.7) through all fixed derivatives used. Take $\delta=N^{-D_0}$ and implement one actual graph update, one basis update as in W3 and one retuning by the full four-dimensional map of F5 on this total graph. Recompute the true exterior and interior data. The combined graph and frame cost in the working norm is bounded by $C N^L E_*$ for a finite $L$ after fixing $D_0$, since all radial derivatives cost fixed powers of $\delta^{-1}$ and the log costs at most one extra such power. In any other fixed smooth norm the analogous bound has an exponent depending on the norm.

We detail how the estimates close on this **single new geometry**. In the low frequencies $|l|\le N'$ all weak errors (J.11) sum to at most $C N^{-4}E_*$ for sufficiently large $D_0$. Indeed their exponent $k$ and all angular polynomial losses are fixed independently of $D_0$, and $N'\le N^2$. The same estimate applies to the indirect linear error from (J.18), including the finite derivatives used in $T_c$. Truncation of input data or of solved controls in the principal formulas costs $C e^{-a_2(\log N)^2}$ after decreasing $a_2$, since the formulas use only fixed finite derivatives and products once the controls have been solved. The discarded discrepancy products from H5 cost $CN^{L_2}E_*^2+C e^{-a_2(\log N)^2}$ by its proof. The uniform analytic estimates of F5 and E in the working norm bound the true nonlinear Taylor remainder by $C N^{2L}E_*^2$ in $C^2$ for all four residuals, increasing $L$ if needed. Beyond $N'$ use F6 on the actual new fields with angular bandwidth parameter $M$ for the graph, and on the new jets and their finite differential expressions. Summing the tails gives a further $C e^{-a_3(\log N)^2}$ as in W3. Hence
$$
          E_{\rm new}\le C(e^{-a_4(\log N)^2}+N^{-4}E_*+N^{2L}E_*^2)
                                                                    \tag{J.19}
$$
with common constants for the starting family. In particular no uniform relative bound of the Fourier tails by their current discrepancy was needed.

Choose $N_0$ as in W3 with these constants, then choose $b,\eta$ and the starting member of J3 giving $E_*\le N_0^{-2L-8}$. The induction of W3 using (J.19) yields superpolynomial decay in the current $N$ and summable costs in every fixed smooth norm. All four discrepancies tend to zero on a common limiting graph. The sum can be made arbitrarily small in the working norm by increasing $N_0$ first. The actual triplet, exact normalization and physical hypotheses persist as in W3. The signed jets (J.18) and the smooth limit preserve the single smooth wall on both sides of zero.

The order-six and order-seven normalized chamber polynomials now agree with the negatives of the corresponding exterior polynomials after $p$ reflection. At degree six this uses $S=0$ and H3. At degree seven there is no angular kernel, the reflected equations and traces agree, and the lower data have already matched. Through degree seven there is no logarithm, and (J.9) also rules out the tenth-order exterior logarithm. Returning to physical units and differentiating in the common direction on $\Sigma$ gives agreement of the conormals through order six, with an $o(s^6)$ remainder. The first further free harmonic in the chamber occurs at degree eight. No equality of that coefficient or of the full pressures on the open face follows here. This proves Theorem J.


### Exact finite-sum check

```python
"""Exact Laurent check for the paired sixth-order transport.
Coordinates P=p/sqrt(2), Q=q/sqrt(2), z=P+iQ.
All values are fractions over the rational Gaussian field.
"""
from fractions import Fraction as F
from math import comb
from functools import lru_cache

def z(a=0,b=0): return F(a),F(b)
Z=z(); O=z(1); I=z(0,1)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def powi(e):return (O,I,z(-1),z(0,-1))[e%4]
def put(L,key,val):L[key]=add(L.get(key,Z),val)
def sumz(it):
    a=Z
    for t in it:a=add(a,t)
    return a
def genbin(e,n):
    if n<0:return 0
    t=1
    for j in range(n):t=t*(e-j)//(j+1)
    return t
def extend(A,B):return {k:A.get(k,F(0))+B.get(k,F(0)) for k in set(A)|set(B)}
def times(A,B,bound=5):
    H={}
    for k,x in A.items():
        for l,y in B.items():
            if k+l<=bound:H[k+l]=H.get(k+l,F(0))+x*y
    return H

# Five-jet in scaled variables at zero wave number.
h={2:F(1,2),3:F(-1,48)}
hprime={k:(k+1)*v for k,v in h.items()}
metric=extend({0:F(1)},times(hprime,hprime))
hpows=[{0:F(1)}]
for _ in range(3):hpows.append(times(hpows[-1],h))

@lru_cache(None)
def trace_monomial(a,b,j):
    if j<0:return Z
    assert j<=5
    return sumz(mul(powi(n),z(H.get(j,0)*sum(
         (-1)**(n-l)*genbin(a,l)*genbin(b,n-l) for l in range(n+1))))
        for n,H in enumerate(hpows))

def trace(A,n):
    v=sumz(mul(val,trace_monomial(a,b,n-a-b)) for (a,b),val in A.items() if n>=a+b)
    assert v[1]==0
    return v[0]

def diffQ(A):
    B={}
    for (a,b),v in A.items():
        if a:put(B,(a-1,b),mul(v,z(0,a)))
        if b:put(B,(a,b-1),mul(v,z(0,-b)))
    return B

@lru_cache(None)
def tl(j):
    if j==0:return {(0,0):O}
    B={}
    for (a,b),v in tl(j-1).items():
        put(B,(a+1,b),mul(v,z(F(1,2),F(-1,2))))
        put(B,(a,b+1),mul(v,z(F(1,2),F(1,2))))
    return B

def even_harmonic(n):
    if n%4==2:return {}
    # Re z^n + Re(i bar z)^n has equal traces on axes.
    a=add(O,powi(-n));b=add(O,powi(n))
    d=2 if n%4==0 else 1
    return {(n,0):mul(z(F(1,2*d)),a),(0,n):mul(z(F(1,2*d)),b)}

@lru_cache(None)
def derivative(k,n0):
    A={}
    m=abs(n0)
    A[n0]={(n0,0):z(0,F(-n0,2*m)),(0,n0):z(0,F(n0,2*m))}
    for n in range(n0+1,n0+6):
        T={}
        for j in range(n-n0-1):
            ell=2*(F(1,4)-k*k)*(-1)**j*(j+1)
            for (a,b),v in A[n-2-j].items():
                for (p,q),w in tl(j).items():
                    aa=a+p+1;bb=b+q+1
                    assert aa*bb!=0
                    put(T,(aa,bb),mul(mul(v,w),z(-ell/(4*aa*bb))))
        A[n]=T
        s=sum(trace(B,n) for B in A.values())
        if n%4==2:assert s==0,(k,n0,n,s)
        else:
            for key,v in even_harmonic(n).items():put(T,key,mul(v,z(-s)))
    return {j:sum(trace(diffQ(B),n0-1+j) for B in A.values()) for j in range(6)}

def density(k,l):
    return times(metric,times(derivative(k,2),derivative(l,-6)))

def projected(j,n):
    assert n%2==1
    return [density(1,l).get(j,0)-density(0,n).get(j,0) for l in [n-1,n+1]]

if __name__=='__main__':
    for k,l in [(0,1),(1,0),(1,2)]:print(k,l,density(k,l))
    for j in (2,3,5):
        for n in (1,3,5):
            a,b=projected(j,n)
            print('order',j,'frequency',n,'pair',a,b,'weighted',a+(F(n)+F(1,3))/(F(n)-F(1,3))*b)

```


# Finite rows of the actual two-sided pressure problem

## K1. Data and graded equations

This chapter and the next ones extend the rim construction through higher distance orders. We use the scaled geometry, coordinate $p+iq=r e^{i\varphi}$, frame, retuning and unit-wave normalization in F. In particular the real pair is written as a complex function in these coordinates. The chamber has the **full** corrected triplet at eigenvalue one throughout. The actual comparison pair in the original real coordinates is $-T_b^{-1}$ times the chosen even frame, as in F1. The $J$ symmetry, smooth graph through zero, fixed five-jet and $h_6=0$ are retained.

For even $l\ge2$ denote by $y_l$ the coefficient of the harmonic $r^l\sin(l\varphi)$ in the quadrant expansion of the field. At an ordinary homogeneous polynomial use its full trigonometric harmonic decomposition. To make this a fixed linear convention even when there are logarithms, use the degree-zero log coefficient at order $l$ and apply to it the linear functional dual to $\sin(l\varphi)$ in the Gram matrix of the independent trigonometric functions
$$
                 1,\ \cos(j\varphi),\ \sin(j\varphi),
                              \quad j=2,4,\ldots,l
$$
on $[0,\pi/2]$. This convention agrees on ordinary homogeneous polynomials. There is a simple sine kernel for the quadrant at each such degree, so prescribing $y_l$ defines the free coefficient. In the exterior $y_l^E$ vanishes for $l=0\bmod4$ by interchange symmetry. In particular $y_2=c$, $y_4^Q=d$, $y_6=e$ in each corresponding quadrant.

Put
$$
       R_l=y_l^E-y_l^Q\quad(l=2\bmod4),\qquad
       D_l=y_l^Q\quad(l=0\bmod4).
$$
For $l=6,10,\ldots$ include also the row $T_{l+4}$ at grade $l$. This is the polynomial trace obstruction (E4) in scaled $u$, using (F.1), actual free exterior data through $l$ in the just defined convention and current graph jets. For a provisional calculation when a lower obstruction is nonzero, omit the logarithmic addition in computing subsequent polynomials as in C3, always setting each free sine coefficient to the actual $y_j^E$. This defines smooth differential polynomials even at intermediate geometries. When the previous exterior rows vanish, these are the actual obstructions by E. At grades through six the four rows are just the four equations of J.

Write $\mathcal F_n$ for all rows through even grade $n$. If all these rows vanish, then in the two quadrants the actual weighted field polynomials through degree $n+1$ agree by
$$
                           W_Q(p,q)=-W_E(-p,q)                     \tag{K.1}
$$
at the level of these polynomials. Indeed there is no exterior log at these orders by the included trace equations and the fixed automatic low rows. The reflected exterior polynomials satisfy the chamber equations and traces degree by degree by the single smooth graph through the seam. The indicated negation and reflection preserve the $\sin(l\varphi)$ coefficient at even $l$, and these are exactly the chamber coefficients. Polynomial solvability rules out an additional logarithm at each resonance by the angular recurrence. The odd equations have no kernel. This proves (K.1) to the asserted finite order, without continuing an actual solution across the open face.

In this convention, with other inputs fixed, the coefficient of $y_l^E$ in $T_{l+4}$ is
$$
                 \beta_l=\frac{b^2l(l-2)(l+6)}{120(l+1)(l+3)}
                       \ne0\qquad(l=6,10,\ldots) .                 \tag{K.2}
$$
Indeed the center amplitude has the extra factor $\sin(l\pi/4)$ multiplying $y_l^E$ plus terms of lower order, and (T3) has the same sign factor. The scaling multiplies the physical coefficient by $b^4$. Higher direct jets $h_{l+1},h_{l+3}$ enter with the exact change
$$
       \Lambda_l(f;c_E)+2c_E g,\qquad
       \Lambda_l(f;c)=\frac{L_0(cf)}{2(l+3)}-\frac{fL_0c}{6},
                 \qquad L_0=b^2+1/4+\partial_\theta^2 .            \tag{K.3}
$$
This is the scaled (T6). Both assertions concern the actual test whenever lower tests vanish. For provisional calculations one can use the same polynomial identities by linearity, since the part affected by the last free harmonic or by those high jets has no lower obstruction of its own.

## K2. A finite system of real graph directions

Fix $n$ throughout this chapter. Work in the actual neighborhood of F5 as enlarged in J4, with graph fixed through order six. Use $s>0$ as in H2. The two independent functions $P,U$ represent the variations
$$
             \dot h(-s)=P+U,\qquad \dot h(s)=-P+U.
$$
Thus $U$ is the displacement called $T_{\rm a}$ in J4. Denote the prescribed moment values by $P_j,U_j$, using $j=0,\dots,n$. For the annular part require
$$
            \int s^{-j}(P,U)\,ds=(P_j,U_j),
       \qquad \int s^{-j}(\log s)^k(P,U)\,ds=0,\quad 1\le k\le k_n .
                                                                    \tag{K.4}
$$
Here $k_n$ is a fixed sufficiently large integer covering all products in the Green procedure below. All moment amplitudes are real, even in $\theta$. All use the same support $\delta<s<2\delta$.

We also implement signed graph-jet changes $v_j u^j$ on both sides of zero, $7\le j\le n+3$, equal to these polynomials near zero. For these controls require **zero** finite parts for all the moments in (K.4), including those at $k=0$. Unless explicitly noted the finite part means the constant term when the integral from a small positive cutoff to infinity is expanded in powers of the cutoff and its logarithm.

All these requirements are compatible. The functions $t^{-j}(\log t)^k$ for $0\le j\le n,\ 0\le k\le k_n$ are independent on $(1,2)$ by putting $x=\log t$ and using independence of the exponential polynomials. For example successively applying the factors $(\partial_x+j)^{k_n+1}$ except one proves this. Thus dual smooth compactly supported functions exist as in H2. After scaling $t=s/\delta$ the log powers transform by an invertible triangular matrix polynomial in $\log\delta$ with polynomial inverse. A single prescribed moment at index $j$ uses profiles of size $O(\delta^{j-1}(1+|\log\delta|)^C)$ times its amplitude. For a jet of degree $j$ start with $u^j\zeta(u/\delta)$ as in J3. Its finite moment at index $l$ is $\delta^{j+1-l}$ times a polynomial in $\log\delta$, by direct integration including $l=j+1$. Correct these moments by the same dual profiles. This uses size $O(\delta^j(1+|\log\delta|)^C)$ times the amplitude and leaves the jet unchanged. In both statements the estimates persist under every fixed number of scaled derivatives $\delta\partial_s$, and the profiles are angularly independent. The constants and fixed log powers can depend on $n$. These are genuine smooth motions, with both arms of $A$ joined at the original circle.

Allow also the basis direction $i\mu B$ and always include the actual four-parameter end correction of F5 for the total graph change. Write $\mathcal V$ for the finite list of angular amplitudes and the real scalar, $\|\mathcal V\|_j$ for the sum of their $C^j$ norms and absolute scalar value, and $\mathcal P_\delta\mathcal V$ for the graph motion. In uses where the scalar is held separate, take zero scalar in $\mathcal P_\delta$.

## K3. The physical derivative and its finite leading expression

For each fixed $n$ there is a finite linear differential expression $\mathcal A_n(\mathcal V)$ giving the derivative of $\mathcal F_n$ under these physical graph and basis directions, up to errors $\mathcal E$ satisfying
$$
          |\widehat{\mathcal E}(l)|\le
               C(1+|l|)^k\delta^{1/3}\|\mathcal V\|_0 .            \tag{K.5}
$$
The expression is independent of $\delta$. It uses the actual paired field data through degree $n+2$, a fixed finite number of graph jets, and a fixed finite number of angular derivatives. We detail its construction to include all effects of moving the jets. At first take $\mu=0$.

For either quadrant and even $m\le n$, take the singular test beginning with $r^{-m}\psi(\theta)\sin(m\varphi)$, for a smooth periodic $\psi$. Use the actual operator of (F.1) and graph, continue to degree two by the recurrence of P3 and G3 and lift the final separate face errors with an angular interpolation. Use fixed linear inversion conventions for the regular angular parts at resonances, setting the free sine to zero. For the first negative corrections one may use the Laurent convention of J5 whenever the displayed recursions below give such polynomials. Choose the conventions to commute with exchange of the two sides whenever there is symmetry, by taking the symmetric or antisymmetric component. In particular use exactly G3, H3 and J5 at the first three grades. The test, cut off in a fixed subcollar, has zero face traces and $L^2$ residual. All computations use only finite expansions. The resulting actual derivative is independent of the intermediate conventions.

Write $Y$ for the Eulerian field variation at fixed coordinates, including the end restoration. It has zero incoming data in the exterior. It obeys the homogeneous equation in the unchanged interior of each quadrant and its traces are obtained by differentiating the Dirichlet condition. In the singular Green pairing $K\partial_\nu Y-Y\partial_\nu K$, each arm therefore contributes the increasing-coordinate derivative product of $W$ with $K$, times the conormal graph factor of J5, integrated against the following signed velocities:
$$
             E:\ (P-U,P-U),\qquad
             Q:\ (-P-U,-P+U) \quad (I,\Sigma) .                    \tag{K.6}
$$
All motion, including the jet profiles, is included in these velocities. In the graph $q=f(p,\theta)$ the conormal factor is $1+f_s^2+R_c^{-2} f_\theta^2$, and likewise on the other graph. Retain the products through $s^0$ including all log powers. There is no power below $s^{-m}$ because the regular field starts at degree two. Use (K.4), including its finite-part prescription for the jets, for the resulting integrals with a cutoff in the arm variable $s$. For a jet there may be an additional constant for the actual cylinder cutoff $r=\epsilon$. **Include** the constant term of the integral from $s=s_i(\epsilon)$ to $s=\epsilon$ of each such product times its velocity jet, where $s_i$ solves
$$
                 s_i^2+f(s_i,\theta)^2=\epsilon^2 .
$$
This is a finite local expression by $s_i=\epsilon+O(\epsilon^5)$. For a jet of order $m-1$ or higher it vanishes even with log factors.

Add the constant of the inner cylinder integral as in J5, using the two actual angular endpoints expanded at fixed $r=\epsilon$. Use the expansion for $Y$ through degree $m$ by formally differentiating the expansion of the actual field in **fixed** $p,q$ coordinates. This includes the differentiated graph jets and the differentiated free data at lower orders. In computing this constant set $\dot y_m=0$. To justify the differentiated expansion, for each fixed positive $\delta$ first use the exact moving quadrant chart as in F1, with local analytic dependence of the pulled-back field and finite expansions by E. The derivative at fixed coordinates subtracts the chart velocity dotted with the field gradient. The velocity vanishes to order at least seven at the seam. Thus the differentiated remainder still suffices for the constant extraction, and the result on the angular functions of the expansion is precisely the formal derivative at fixed coordinates. Equivalently differentiate the composed finite expansion in the exact chart and cancel its derivative from the coordinate change. Removing the free $\dot y_m$ term omits exactly $-(m\pi/2)\int\psi\dot y_m$ in this pairing.

The rest of the cylinder pairing uses lower responses, computed inductively by the same rules. Divergent terms do not enter the resulting equality of constants. Indeed the exact Green identity holds at every positive cutoff and the bulk integral has a finite limit. Transfer all derivatives of $\psi$ by integration by parts and multiply the total retained constant by $2/(m\pi)$. This specifies the individual response of $y_m$ with the claimed error. Restore the basis velocity by adding $i\mu y_m^Q$ to each individual chamber response. Form differences and differentiate the formal exterior trace polynomials with the corresponding actual graph-jet labels. This is $\mathcal A_n$.

Here are the error bounds. The total arm speed has size bounded by $C\delta^{-1}(1+|\log\delta|)^C\|\mathcal V\|_0$, supported in $0\le s<2\delta$. Consequently G2 gives an $L^2$ bound for $Y$ on the local subcollar of size $C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_0$. This use of G2 allows the jets to reach the edge. For each fixed $\delta$ the proof by approximation is direct: delete the velocity inside $s<\epsilon$ by a scaled cutoff, then let $\epsilon\downarrow0$. The speeds converge in $C^1$ since all new jets start at order seven. The retuning derivatives, pulled-back solutions in energy and Eulerian derivatives in $L^2$ converge by F5, so the same G2 bound holds. The constants of the cutoff-velocity estimates depend only on the velocity size, support and G2 geometry bounds. This proves the bound for the omitted bulk term. On the arms the discarded product is $O(s^{1/2})$ using E through order $m+2$ and the singular construction with its two further orders. Its integral costs at most $C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_0$ times a fixed finite norm of $\psi$. The same weak bounds apply in the induction over the inner lower responses, by taking the finite differential adjoints on the test. Absorbing the fixed logarithms into the small power and using Fourier characters proves (K.5).

We note a strong version on a bounded smooth baseline for the restricted high-grade motions specified below, with a fixed finite loss for each chosen output index $j$:
$$
               \|\mathcal E\|_{C^j}\le C\delta^{1/3}
                                                \|\mathcal V\|_{K_j}. \tag{K.7}
$$
For the later use of (K.7) it suffices to consider indices of moments at least $m-5$ at a top grade $m\ge14$, jets of order at least $m-1$, and zero basis variation. In this version a simpler proof gives the strong bulk estimate. The largest profile and first derivatives in the physical scaled chart cost $C\delta^{m-7}(1+|\log\delta|)^C$ times the corresponding amplitude norm, and their fixed angular derivatives have the same bound with a finite angular loss. The proof of F5 applied to the derivative gives this bound in local energy for the material variation, as the differentiated form uses only first derivatives. Angular difference quotients on nested collars give it with any prescribed finite number of angular derivatives. Indeed the forcing is a form derivative on the baseline field, and the angular derivatives of both factors have these bounds in the coefficient and energy norms, respectively, by the same induction as (E10). Taking the Eulerian variation gives at least the same $L^2$ bounds. In the integrated bulk term pull back to the fixed quadrant and transfer all angular derivatives of the test to the residual coefficients and the varied field. The coefficients, with these derivatives, have the same $L^2$ estimates by the finite construction. Cauchy–Schwarz in transverse variables and Sobolev embedding in the angle give the required strong bounds. The arm remainders also have strong estimates by the differentiated E estimates and integration by parts as in P3. Induct through the lower responses to give (K.7) in this version. No general strong estimate for unbounded-speed variations is needed below.

## K4. Dependence on finite regularity bounds

The preceding estimates are uniform on the compact starting families in bounded fixed graph norms as in J8. We record an extension for one already fixed physical pair, with $b,\eta$ fixed and with a possibly large upper bound $D\ge2$ for the required high graph norms. Work inside a common small $C^2$ neighborhood in the central graph and frame, so the two physical solution inverses, the complete cluster retuning and the $H^2$ estimate in G2 stay bounded. The support stays inside the original fixed central collar. For each fixed truncation order and finite set of required angular derivatives one can use bounds polynomial in $D$ for the following:

* the field coefficients, the necessary finite derivatives of the trace polynomials, the analytic bounds for the nonlinear quadratic error, and the constants of the weak estimate (K.5),
* the strip bounds from F6 for all these coefficient data on trigonometric inputs, with the same inverse-bandwidth strip width up to a fixed constant.

For (K.5) in this statement take the support scale $\delta<c D^{-C}$ with suitable fixed $c,C>0$. We provide the details since constants depending arbitrarily on a thin annulus would not serve in the higher-order step.

Use first the true local energy estimates in F5. On the fixed scaled collar the quadrant coefficients have finite derivatives bounded by powers of $D$ by the graph substitutions, with the Jacobian bounded away from zero. In the estimates by angular difference quotients as in (E10), the constants are sums of products of those bounds, the fixed local coercivity constants and the norms for earlier angular derivatives on slightly larger collars. This is polynomial at each fixed finite order. Real solutions and their pulled-back complexified families near admissible graphs obey the same estimates. Shrink the transverse radius to $r_0=c D^{-C}$, taking for instance $C\ge2$ large enough. In the coordinates divided by $r_0$, the graph $f(r_0 s,\theta)/r_0$ is uniformly bounded in every required fixed derivative norm, since the zeroth and first graph jets are zero and all high derivatives were included in $D$. For zero and first radial derivatives use Taylor with two radial derivatives, also after tangential differentiation. The angular part of the differential operator is now suppressed by $r_0^2$. Use the scaled version of the E argument exactly as in (P.7), with angular energy estimates already supplied. Transverse gradient energy in two dimensions is scale invariant, and the scaled $L^2$ bound follows by Poincaré since the material fields have zero traces. The strip recurrence uses only upper bounds on the suppressed angular coefficients. It gives bounds by powers of $D$ on the scaled coefficients and remainders. Returning to the original units at finite orders costs powers of $1/r_0$ and $1+|\log r_0|$, also polynomial. This works for the separate quadrant walls and all required remainder derivatives. The coefficients through degree $n+2$ therefore have the asserted bounds. The singular tests on the same small radius have bounds polynomial in $D$ as well, by their finite recurrence, the exact lift and the scaled cutoff costs. Their bulk residual norms and the constants on the two arms obey the same rule. This proves the polynomial claim for (K.5).

For the nonlinear remainder, use the field and graph-jet estimates on a common small complex ball in the requisite high norm about the graph in question. The form inverses require small perturbations only in Lipschitz norm and the scaled regularity reasoning just given applies to the pulled-back expansions as in E. The analytic estimates on the ball are therefore polynomial, and Cauchy's estimate gives the same for the first two derivatives. Alternatively a radius bounded below by a fixed inverse power of $D$ suffices. For a graph of angular bandwidth $M$, the smallness in the low norm and the bound $D$ in the high norm both persist with fixed factors on the complex rotations in F6 by the polynomial maximum estimate. The high derivative argument applies to the rotated solutions there. This gives the asserted strip statement, in which smallness of the central perturbation in the fixed low norm suffices, independently of $D$. The end changes are treated exactly as in F6, with the moments rotated together with the physical solution data. The rotation identity need only be applied to coefficients evaluated at real angles in fixed charts and then analytically continued in the shift.


# Higher rows, transverse equations and their scalar compatibility tests

## L1. The relevant face coefficients

Use the finite physical leading expression $\mathcal A_n$ of K3. For solving the principal system only, make the replacement
$$
                     c_Q\ \mapsto\ c_E=c,\qquad d_Q\ \mapsto\ 0
                                                                    \tag{L.1}
$$
in its coefficient data, recomputing all polynomials from the free data. All other true free data can be retained. We call the resulting linear map the principal system. On a matched configuration it gives the same result. More generally the replacement costs a finite differential expression bounded by the low discrepancies and their derivatives times the controls and their derivatives, with polynomially bounded coefficients on bounded sets by K4. This is a quadratic error when applying the system to solve for corrections, as in H5. The use of (L.1) never changes the fields in an actual residual evaluation.

Fix even $m\ge 6$ and use the **positive** quadrant $(p,q)=(u,a)$ for the following calculation, even when considering a test of an order absent from the symmetric exterior. Use the regular exterior polynomial through degree seven and the singular test starting at degree $-m$. Both walls have the same graph in this quadrant. The test has exchange parity
$$
                              \tau_m=(-1)^{m/2+1}.
$$
Define $M_j(V)$ by pairing against $\psi$, using the coefficient of relative order $j$ in the product of increasing derivatives on $q=h(p)$ times the conormal graph factor, integrated against $V$ on the circle. The leading power of the product is $s^{-m}$, so the moment for $M_j$ is of index $m-j$. Here we use $j=0,2,3,5$, for which no logarithm enters. As in J5 the test may be constructed by homogeneous Laurent polynomials through relative degree three. At degree four a log is allowed. The relative fifth source uses only the coefficients up to relative order three by the equation and by the cubic start of the wall, hence it contains no log. At this odd correction order there is no angular resonance. When $m\ge8$ the Laurent inversion of J5 still applies at relative order five. A degree-four correction of the test cannot contribute to the relative fifth product because the first regular correction is zero, and shifting from a straight ray starts at relative degree two. For the same reason the regular sixth free harmonic has no effect on $M_5$. The case $m=6$ at order five was used in J6.

In the chamber take the formal negated $p$ reflection of these test coefficients through relative order three and for the order-five term. This choice obeys the chamber equations and traces at those orders. At relative order four use the chamber angular recursion with possible logarithms, preserving exchange parity $\tau_m$ in the chamber at that relative order. This is possible because the operator and graph corrections of even relative order through four are symmetric under exchange and those of odd relative order through three are antisymmetric. In particular the quartic wall coefficients are opposite. For the regular field use H3 and (L.1), with negated reflection through the relevant terms. It need not have the same sixth coefficient as the exterior, since the separate harmonic does not enter these four products.

Consequently the individual **face** contributions to $(m\pi/2)\dot y_m$ for $l=m-j$ are
$$
 \begin{split}
     E &: \quad 2M_j(P_l-U_l) \qquad (m=2\bmod4),\\
     Q &: \quad -(-1)^j M_j(P_l+U_l)-\tau_m M_j(P_l-U_l).
 \end{split}                                                       \tag{L.2}
$$
Indeed the product on $I$ is the positive quadrant product at $-s$ and the one on $\Sigma$ uses exchange parity, as in J6. In addition the relative-four product on the two chamber sides has ratio $\tau_m$, even including its possible log terms, since the regular polynomial through relative order four has the parity in H3 at $d=0$. The relative-one products vanish.

Two cylinder observations will be useful. When the only lower free changes occur at degree $m-2$, their contribution to the inner pairing at grade $m$ is zero. The leading degree $m-2$ harmonic has parity $-\tau_m$, and its degree $m$ particular term determined by the order-two relative correction has that same opposite parity. The order-two test correction has parity $\tau_m$, so the cross integrals at total degree zero vanish. Changing the angular endpoints by $O(r^2)$ in the product of the two straight Dirichlet harmonics costs $o(1)$ after multiplication by $r^{-2}$. This uses the zero free convention at the current grade, and holds also for a chamber in which the lower harmonic is not symmetric. Second, when $m=0\bmod4$, changing the single signed jet $h_{m-1}$ directly has no such inner contribution to $\dot y_m^Q$. Its two graph variations in the chamber are identical, so the induced degree-$m$ trace corrections to the leading regular term are symmetric. A symmetric cosine solves this trace change with zero free sine. It pairs to zero against the antisymmetric leading test. The arm cutoff correction in K3 also vanishes for this jet. Higher jets have no direct inner effect at grade $m$. Thus these observations cover all the inner terms of the new directions used in L3–L4 below, while general earlier controls acting on higher grades must still use K3 in full.

## L2. A universal third-derivative term

Put $\omega=\Im(\bar c c')$ and write $M_j^\perp(V)=\Im(\bar c M_j(V))$. The following identities hold, with $m$ implicit in $M_j$:
$$
 \begin{split}
  M_0(V)&=2m c V,\\
  M_2(V)&=\frac{m}{2(m-1)}L_0(cV)-\frac m6 V L_0c,\\
  M_3(V)&=-\sqrt2\,M_2(V)+\kappa_m cV,\\
  M_2^\perp(V)&=\frac m{m-1}
            (\omega V'-\gamma_m\omega' V),\qquad \gamma_m=(m-4)/6 .
 \end{split}                                                       \tag{L.3}
$$
The constant $\kappa_m$ is real, smooth in $b^2$. The needed part of $M_5$ for $m\ge8$ is
$$
 M_5^\perp(V)
     =2^{-5/2}a_m[4\omega V'''+(6+b_m/a_m)\omega' V'']
                              +\alpha V'+\beta V ,
 \qquad
 a_m=-\frac{m}{(m-3)(m-1)},\quad b_m=\frac{2m}{3(m-1)} .             \tag{L.4}
$$
Here $\alpha,\beta$ are smooth, $\alpha$ odd and $\beta$ even. All unshown terms are fixed by the finite product rule in K3. Crucially
$$
                      4\gamma_m+6+b_m/a_m=16/3.                   \tag{L.5}
$$

The first two formulas are the leading product and the order-two computation of P3 or J5, using the sine normalization. The projection uses $\Im(\bar c c'')=\omega'$. To verify the higher constants, temporarily write $P=p/\sqrt2$, $Q=q/\sqrt2$ as in J6, with $\varphi=\arg(P+iQ)$. In these coordinates give the two leading harmonics coefficient one and use $P$ as the face parameter. The coefficient at relative order $j$ so computed must be multiplied by $2^{-j/2}$, by homogeneity including the two derivatives. The lower angular operator is now $2b^2+2(1+P+Q)^{-2}(\partial_\theta^2+1/4)$. Denote a highest angular derivative pair by $D=\partial_\theta^2$ in this calculation only.

For the regular field the coefficients of $D$ in the increasing derivative at relative orders two and three are $-1/3$ and $2/3$. The first follows from (G.7), the second by solving the degree-five equation with highest angular source $8(P^2Q+PQ^2)$ and zero ray values, giving $2(P^4Q+PQ^4)/3$. For the singular test the corresponding coefficients are $m/(2(m-1))$ and $-m/(m-1)$. Here are the details including the next iteration of the same calculation. The order-two relative term for $D$ is the sine harmonic of angular frequency $m$ times radial power $2-m$ divided by $2(m-1)$. At relative order three, omit the common radial power and use the angular functions
$$
 \begin{split}
   B_+ &=\sin((m+1)\varphi)-\cos((m+1)\varphi),\\
   B_- &=\sin((m-1)\varphi)+\cos((m-1)\varphi),\\
   B_3 &=\cos((m-3)\varphi)-\sin((m-3)\varphi).
 \end{split}
$$
The coefficients are
$$
       -1/[4(m-1)],\qquad -1/[2(m-2)],\qquad m/[4(m-2)(m-1)] .
$$
Indeed the source is $4(\cos\varphi+\sin\varphi)\sin(m\varphi)$, the first two terms use the divisors $(m-3)^2-(m\pm1)^2$, and the last term kills the ray traces. Differentiating at zero gives the asserted order-three coefficient. This proves the third formula of (L.3), since the angular derivative terms at this order have the common ratio $-2$ before the $2^{-j/2}$ conversion. All remaining terms there are real scalar multiples of the product of undifferentiated data.

At relative order five the $D^2$ source is $-2$ times the just computed order-three term plus $4(\cos\varphi+\sin\varphi)$ times the order-two term. Thus the three coefficients after dividing by the new angular divisors are
$$
     E_+=-\frac1{8(m-2)(m-1)},\qquad
     E_-=-\frac{2m-3}{8(m-3)(m-2)(m-1)},\qquad
     E_3=\frac m{8(m-4)(m-2)(m-1)} .
$$
Add $(E_+-E_--E_3)(\cos((m-5)\varphi)+\sin((m-5)\varphi))$ for the two ray values. Differentiation at zero gives
$$
        2(m-2)E_++4E_--2(m-4)E_3=-m/[2(m-3)(m-1)].
$$
This is multiplied by the regular leading derivative coefficient two, giving $a_m$. The two order-two times order-three products give $b_m$. There are no wall corrections to the highest angular terms at these orders. Every geometry substitution costs at least two relative degrees and no angular differentiation, and the graph is rotational through the relevant jets. For example a fifth-order term with four angular derivatives already uses two operator insertions of relative orders two and three. A term using four derivatives on the regular factor alone supplies no derivative on the control $V$. Hence the terms of total angular order four in the adjoint product are $a_m(cV)^{(4)}+b_m(Vc'')''$ and a multiple of $V c^{(4)}$, before scaling. Of the lower terms the only ones with $V''$ are parallel to $c$. This proves (L.4) and (L.5).

## L3. Scalar tests for the higher equations

The functions $c$ are even, with $|c|$ and $|\omega/\sin\theta|$ bounded away from zero as in W2. For $\gamma>0$ write
$$
                 \mathcal L_\gamma V=\omega V'-\gamma\omega'V .
$$
If $\gamma$ is not an even integer, use the scalar functional $\ell_\gamma$ of (C.2), with this exponent. The proof of C2 applies verbatim. The even solution is unique if the scalar vanishes.

If $\gamma$ is a positive even integer there are instead two endpoint tests. In the notation of (C.4) require the coefficient of $x^\gamma$ in the even Taylor expansion of $B$ to vanish at each endpoint. Indeed the integral for the local primitive has a logarithm precisely from that coefficient. If it vanishes, the same (C.4) with this summand omitted gives a regular solution near each end for $q>\gamma$. One may add any multiple of $|\omega|^\gamma$ there. This homogeneous term is smooth and even in the present case. On $(0,\pi)$ choose the primitive with $V(\pi/2)=0$, matching the two regular endpoint solutions by addition of the appropriate homogeneous multiples. Reflection gives a regular even periodic solution. This fixes a linear bounded choice with the same finite derivative and strip estimates as in J8. One can also compute the two constants by matching at fixed interior points, where the homogeneous solutions are bounded away from zero.

Composition of these tests with $M_5^\perp(D)$ gives independent real scalar directions in $D$ for every $m\ge8$. In the nonresonant case of one scalar, integrate by parts on smooth functions supported compactly in $(0,\pi)$. With $x=\theta$ near zero and $\omega=w x+O(x^3)$, $w\ne0$, the resulting density is
$$
  2^{-5/2} a_m |w|^{-\gamma_m}
      (\gamma_m+1)(\gamma_m+2)
               (4\gamma_m+6+b_m/a_m)x^{-3-\gamma_m}
                             +O(x^{-1-\gamma_m}) .                \tag{L.6}
$$
The coefficient follows by transferring the derivatives in (L.4) to the weights. The lower terms have the lower order indicated since $\alpha$ is odd. This is nonzero by (L.5). In the resonant case the coefficient of the freely prescribed $x^{\gamma_m+2}$ term of even $D$ in the endpoint test is a nonzero factor times
$$
          (\gamma_m+2)(\gamma_m+1)(4\gamma_m+6+b_m/a_m).
$$
This follows by applying (L.4) to $x^{\gamma_m+2}$ near the endpoint. At the right endpoint the possible sign reversal does not affect nonvanishing. Values of those jets can be assigned independently at the two endpoints.

For $m=0\bmod4$, let $k=m-2$ and $\lambda=k/6$. We can impose **in addition**
$$
                          \ell_\lambda(M_2^{k,\perp}(D))=0,         \tag{L.7}
$$
where a superscript $k$ means use order $k$ instead of $m$ in (L.3). In fact $\lambda$ is not an even integer. On compactly supported $D$ the left side is
$$
      \frac{k}{k-1}(\lambda-\gamma_k)
              \int_0^\pi D\,\frac{\omega'}{\omega}|\omega|^{-\lambda}
                                                       \,d\theta  \tag{L.8}
$$
by integration by parts. Its nonzero leading singular power $x^{-1-\lambda}$ is different from (L.6). This proves independence for one scalar, and in the resonant case it is independent of the endpoint tests since a compact interior function changes neither of them. The resulting finite-dimensional choices can always be made in the space of real even trigonometric polynomials. Approximate the finitely many smooth functions giving an invertible matrix in high enough angular norms. All the tests are continuous in such fixed norms by the Taylor-subtraction argument of C2, including for nearby $\omega$. In particular the chosen matrices remain invertible on a neighborhood of any given admissible $c$. For a uniform family with $c$ sufficiently close to $1+i\cos\theta$ in the relevant finite norms the same choices work. The finite-part test at exponent $\lambda$ here has deliberately been imposed without multiplication by $b^2$.

## L4. Adding a grade divisible by four

Let $m=8,12,\ldots$, $k=m-2$, and suppose the principal equations through $k$, including $T_{m+2}$, have been solved for a desired infinitesimal correction. Compute their response on $D_m$ by K3 in full. We describe adjustments leaving those earlier answers unchanged and solving for any required extra response on $D_m$. In the formulas set all unlisted directions to zero, taking superposition with earlier directions if some indices coincide. Use
$$
 \begin{array}{c|rrrr}
          j&m-5&m-4&m-2&m\\ \hline
         P_j&D&D/\sqrt2&Y/2-\kappa_k D/(4k)&0\\
         U_j&0&0&Y&X .
 \end{array}                                                       \tag{L.9}
$$
Here $D$ satisfies (L.7). At grades below $m-4$ only the index $m-5$ could enter, but it exceeds the last such even field degree. The grade $m-4$ is unchanged by the missing relative first term and by cancellation of $P_{m-4}$ on its two sides. The exterior rows through the one involving $y_{m-6}^E$ do not change either. At $k$ the relative third, second and zeroth terms of (L.2)–(L.3) show
$$
       \dot R_k=0,\qquad
       \frac{k\pi}{2}\dot y_k^E=
                    -\sqrt2 M_2^k(D)+\kappa_k cD-2k cY .          \tag{L.10}
$$
Indeed the difference response multiplied by $k\pi/2$ is
$$
     2M_3^k(D)+4M_2^k(D/\sqrt2)
                  +4M_0^k(Y/2-\kappa_kD/(4k))-2M_0^k(Y)=0 .
$$
There is no inner change at this grade. Equation (L.7) is exactly the transverse condition for compensating $\beta_k\dot y_k^E$ in $T_{m+2}$ by (K.3) using jets $h_{m-1},h_{m+1}$. Indeed
$$
        \Im(\bar c\Lambda_k(f;c))=\mathcal L_{k/6}f/(k+3).
$$
Solve for $f$ by C2, and for the real $g$ by projection onto $c$ and division by $2|c|^2$. These two compensating jet changes are bounded by a fixed multiple of $b^2$ times the size of (L.10) with a finite angular loss. They preserve the earlier exterior rows.

At grade $m$ the cylinder observations of L1 show that neither the common lower free change at $k$ nor the jet compensation contributes to the current inner term. The relative-four product on the two chamber sides is antisymmetric, so $P_{m-4}$ cancels even at that order. The resulting extra response is
$$
                 \frac{m\pi}{2}\dot D_m
                      =2M_5(D)-2M_2(Y)-2M_0(X).                  \tag{L.11}
$$
For any desired right side choose $D$ by the one or two scalar tests of L3 to make the transverse equation solvable, imposing (L.7) simultaneously. Solve for $Y$ by L3 and (L.3), then for $X$ by real projection. Use these results also in (L.10) and the compensating jet equations. This supplies all new rows without an inverse power of $b$.

## L5. Adding a grade equal to two modulo four

Let $m=10,14,\ldots$. After solving the preceding grades take the additional directions
$$
 \begin{array}{c|rrrr}
          j&m-5&m-3&m-2&m\\ \hline
         P_j&0&V&Y&X\\
         U_j&D&0&0&0 .
 \end{array}                                                       \tag{L.12}
$$
All earlier rows are unchanged. At $m-4$ the only possible term has relative order one. At $m-2$ the term at relative order three cancels for $U_{m-5}$, the order one is absent, and $P_{m-2}$ cancels by antisymmetry. The earlier exterior rows use only data through $m-4$. By (L.2) the additional response is
$$
                  \frac{m\pi}{2}\dot R_m
                =4M_0(X)+4M_2(Y)+2M_3(V)-4M_5(D).                \tag{L.13}
$$
First take $V=0$ and solve for $D,Y,X$ by the $M_5$ tests in L3, the transport and real projection. On adding a free $V$, change $Y$ by $V/\sqrt2$ and $X$ by $-\kappa_m V/(4m)$. This leaves (L.13) unchanged and changes the individual exterior response by
$$
              \frac{m\pi}{2}\Delta\dot y_m^E
                              =-\sqrt2 M_2(V)+\kappa_m cV .        \tag{L.14}
$$
For fixed $b>0$, use (K.2) and (L.8) with $k=m$ to choose this $V$ as a scalar times a fixed polynomial supplying the compatibility of the desired $T_{m+4}$ response. Then take the two direct jet changes of (K.3), now at orders $m+1,m+3$, to obtain that response. The prescribed lower grades and (L.13) are unaffected. This solves the new grade. The direct use of (L.14) costs an inverse power of $b^2$. For the uniform small-$b$ starting theorem below only $m=10$ needs a different construction, supplied in the next chapter.

## L6. Quantitative use of the principal solve

At each fixed final grade $n$, use J8 for the rows through six under (L.1), then L4 or L5 for each successive grade. At every step all effects of the earlier controls on the new rows are computed by K3. The special tables only prescribe how to add the missing responses, and do not discard the earlier effects. These tables and their compensating jets give a linear right inverse of the principal system. All orders in this assertion are finite, and for now the constants may depend on $b>0$. It is sufficient that the low data lie in the pivot neighborhoods of J and that the transport tests chosen in L3 remain invertible.

The angular estimates used in J8 continue to hold. For input trigonometric polynomials of bandwidth $N$, bounded in low norms as required for the Wronskian and scalar pivots, with all other required fixed norms bounded by powers of $N$, the answer has norm at most $C N^L$ times the size of the prescribed trigonometric residuals on a strip of width $a/N$. This follows successively from J8, the real scalar inverses, the endpoint and primitive formulas of L3 and fixed finite differential operations. For clarity, finite-data factors in the latter may cost powers of $N$, while nonvanishing divisions by $|c|^2$ and the signed endpoint factors of $\omega$ use the uniform closeness in $C^2$ and the holomorphic trigonometric estimate of W2. High derivatives needed for finite-part tests cost only fixed powers by Cauchy estimates. The input residual size may be measured on the real axis, since extending a bandwidth $N$ residual costs a bounded factor on the indicated strip. Truncating functions individually rather than preserving products is justified exactly as in J8 by using the exact low derivatives of the truncated data and estimating the differences by tails. For the scalar tests depending on derivatives of $c$ of high but fixed order, we will keep closeness in that order to the chosen reference in each application. These estimates concern right inverses of the finite principal expressions. An actual solution with the physical fields also requires controlling (K.5), the true high frequencies and the nonlinear errors.


# Uniform small-frequency construction through grade twelve

## M1. The additional uniform scalar at grade ten

We prove that the solution method of J can be started with all grades through twelve, on the same true fields. By L6 there is one potentially nonuniform scalar here, the compatibility of $T_{14}$ at grade ten. We first give a uniform substitute for (L.14). The data for the pivot calculation are
$$
           b=0,\qquad c=1+i u,\quad u=\cos\theta,\quad \omega=u',
$$
with the constant seventh and ninth graph coefficients of J1 and zero eighth coefficient. The scaled notation of the trace calculation gives $H_7=119/2880,\ H_9=127/69120$ since $H_j=(\sqrt2)^{j-1}h_j$. At this reference the part of $128 T_{14}$ due to a change $V$ of the center coefficient at grade six, the earlier grade-two data held fixed, is
$$
                 \frac{64}{9009}V+\frac{244}{45045}V''
                                           -\frac4{1287}V^{(4)}.   \tag{M.1}
$$
Here is a finite recurrence for the constants, implemented with exact fractions in [outer-rim-fourteen.py](outer-rim-fourteen.py). Write $X=\partial_\theta^2$, $a_{rj}$ for the polynomial in $X+1/4$ multiplying $t^{r-j}x^j$ for the variation at center degree six. For total degrees $r=6,\ldots,14$ start the $j=0$ entry at zero and use
$$
  j(j-1)a_{rj}=-(r-j+2)(r-j+1)a_{r,j-2}
       -(X+1/4)\sum_{q=0}^{r-j}(-1)^q(q+1)a_{r-2-q,j-2}
$$
for positive even $j\le r$, with missing entries zero. Substitute $t=y+H(y),x=y-H(y)$ with $y=u_{\rm graph}/\sqrt2$ and the coefficients above together with $H_3=1/2,H_4=-1/48$, other required coefficients zero. At each $r<14$ subtract the resulting trace coefficient of order $r$ divided by $\Re(1+i)^r$ times the homogeneous harmonic $\Re(t+ix)^r$ when the denominator is nonzero. At the resonances use the center values one at six and zero at ten. Both intervening resonant traces vanish, and the degree fourteen result is (M.1). Higher wall jets above degree nine cannot contribute here. At $b=0$ there is no contribution from changing the actual tenth free amplitude by (K.2), and a change of $e_E$ alone at grade six changes this $V$ by its negative.

Take the homogeneous direction (L.9) at $m=8$, so $D$ must satisfy both
$$
            \ell_{2/3}(M_5^{8,\perp}(D))=0,\qquad
            \ell_1(M_2^{6,\perp}(D))=0 .                           \tag{M.2}
$$
Solve (L.11) with zero right side. The compensation of $T_{10}$ is zero at $b=0$ by (K.2); for small positive $b$ it is $O(b^2)$ for bounded data. The earlier changes in $c,d$ vanish. This direction leaves free the issue of the grade-ten **difference**, which can always be compensated by (L.12)–(L.13) with $V=0$ without changing the grade-six value or the lower jets. At $b=0$ that compensation has zero effect on $T_{14}$. The following calculation proves that the direction of (M.2) can change its transverse period.

Let $a=\sqrt2/20$. By (L.3)–(L.4), the $Y$ in (L.9) obeys
$$
      Y'-\tfrac23\cot\theta\,Y
          =-2a\left(D'''+\tfrac23\cot\theta\,D''+
                                                A D'+B D\right), \tag{M.3}
$$
where $A$ is smooth bounded and $B=O(1/x)$ at an endpoint of distance $x$, smooth in the interior with a smooth numerator divided by $\sin\theta$. The leading coefficient follows from $4\cdot2^{-5/2}a_8\cdot7/8=-2a$. By (L.10), apart from the common nonzero scalar $-12/(3\pi)$, the variation of $e_E$ is
$$
              F+i\big(uF+2a\omega D'-\tfrac23 a\omega'D\big),
                      \qquad F=Y+aD''+a_0D,                       \tag{M.4}
$$
where $a_0$ is a real constant.

For compactly supported $D$ satisfying (M.2) inside a short interval near $\theta=0$, the solution $Y$ in (M.3) is supported inside the same interval since the regular homogeneous solutions at the endpoints are zero. The transverse period at exponent $10/6$ is, up to a nonzero factor,
$$
   \int \sin^{-h}\theta\,\left\{
         [L,u]F+L(2a\omega D'-\tfrac23a\omega'D)\right\}d\theta ,
       \quad h=8/3,\quad L=\partial_\theta^4+\alpha\partial_\theta^2+\beta ,
                                                                    \tag{M.5}
$$
where the constants in $L$ come from making (M.1) monic. We show (M.5) does not vanish identically subject to (M.2).

Rescale $\theta=\xi t$ with $1<t<2$ and small $\xi>0$, and use $D(\theta)=d(t)$ with $d$ in a fixed finite-dimensional smooth compactly supported space. The rescaled two tests (M.2), after multiplication by $\xi^{11/3-1}$ and $\xi^{2-1}$, respectively, converge to nonzero multiples of the integrals of $d$ against $t^{-11/3},t^{-2}$ by (L.6), (L.8). For a family in their common kernel with $d$ converging to $d_0$, the functions $\xi^2 Y(\xi t)$ converge smoothly on this interval to the solution $Y_0$ with zero initial data of
$$
        Y_0'-\tfrac23 t^{-1}Y_0
                              =-2a\left(d_0'''+\tfrac23 t^{-1}d_0''\right).
$$
This follows directly from (M.3) and the scaled lower bounds there. The solutions vanish off a common compact subinterval. The rescaled period (M.5) multiplied by $\xi^{h+3}$ tends to
$$
            \frac{358}{27}\,a\,h(h+1)(h+2)(h+3)
                                  \int t^{-h-4}d_0(t)\,dt .        \tag{M.6}
$$
For verification, the principal commutator is $-4t\partial_t^3-6\partial_t^2$, whose adjoint on $t^{-h}$ gives $-(4h+2)h(h+1)t^{-h-2}$. Multiplying the $Y_0$ equation by $t^{-h-1}$ and integrating by parts yields
$$
 \int t^{-h-2}Y_0=-2a\frac{h+1+2/3}{h+1-2/3}(h+2)(h+3)
                                                    \int t^{-h-4}d_0 .
$$
Adding $a d_0''$ leaves the factor $-17a/9$ times $(h+2)(h+3)$ in this integral. The other term in (M.5) uses $\partial_t^4 t^{-h}$ against $-2at d_0'+(2/3)a d_0$. The remaining factor is therefore $(4h+2)17/9-2(h+3)+2/3=358/27$, proving (M.6).

The three functions $t^{-11/3},t^{-2},t^{-h-4}$ are independent on $(1,2)$. Choose three smooth compactly supported tests dual to them. Keep the third with coefficient one and adjust the first two to satisfy the two actual conditions (M.2) after rescaling. The two coefficients converge to zero, and (M.6) is nonzero in the limit. Fix such a positive $\xi$. Approximate these three angular inputs by even trigonometric polynomials after even extension, re-solving the two linear conditions with the same normalization. Continuity in fixed finite norms of the tests and of the solution in L3 keeps the desired last scalar nonzero. This gives a fixed finite-dimensional choice, adjustable at the nearby current $c$.

We have obtained a direction preserving all principal rows through eight which, after restoring $R_{10}$, supplies the scalar for $T_{14}$ uniformly near this reference. At nearby data, use (M.2) with current coefficients, perform all compensations including (K.3) at $k=6$ and the new $R_{10}$ response, then compute the resulting $T_{14}$ derivative by K3. The changes in the two low jets are $O(b^2)$, and changes in $y_{10}^E$ carry the factor $\beta_{10}$, again $O(b^2)$. All unused higher data may lie in a bounded set. Thus the pivot remains uniformly nonzero for sufficiently small positive $b$ with the low data sufficiently close. Choose the scalar in this direction and the direct eleventh and thirteenth jets for $T_{14}$, now without any inverse small-frequency loss. This is the only change needed to L6 through grade twelve.

## M2. More rotational controls at the initial finite scales

Use the comparison problems of J2 on the $b=0$ limiting shapes. Both centered kernel and static exterior factors are always divided by their own leading coefficient for each meridian order $i=0,1$. For the exterior take the constant and transverse dipole factors. The quantities $y_l$ are now ratios in each sector. The two values of the static scalar potential on the seam are $L_i=1/4-i^2$. The fixed small cell scale is as in B3.

Add a new rotational annulus at a still smaller scale $\sigma$ for each $m=8,10,12$, with real scalar controls $X,Y$ specific to the grade. For $m=8,12$ use
$$
       U_m=X,\quad U_{m-2}=Y,\quad P_{m-2}=Y/2,\quad P_m=0,
                                                                    \tag{M.7}
$$
and for $m=10$ use $P_m=X,\ P_{m-2}=Y,\ U_m=U_{m-2}=0$. Here use just dual profiles for $s^{-m},s^{2-m}$ as in J2, scaled as in H2. No other moment cancellation is needed. In particular the size of this graph change is $O(\sigma^{m-3})$ in the zeroth norm for bounded controls. The lower free data through grade $m-4$ change by $o(1)$ as $\sigma\downarrow0$. At grade $m-2$ the two individual changes are both $-4Y/\pi+o(1)$ for $m=8,12$, and the chamber change is $o(1)$ for $m=10$. The exterior vanishes at that latter grade. At the new grade put $a_m^*=(m-4)/(12(m-1))$. Then
$$
  \begin{split}
    \Delta D_{m,i}
       &=-\tfrac8\pi\big(X-a_m^*L_iY+d_iY\big)+o(1),
                                                    &&m=8,12,\\
    \Delta R_{m,i}
       &=\tfrac{16}\pi\big(X-a_m^*L_iY\big)+o(1),
                                                    &&m=10 .
 \end{split}                                                       \tag{M.8}
$$
Here $d_i$ is the prior fourth chamber ratio. These estimates are uniform for the compact previously chosen controls and scales, also as the width $\ell$ of the future passage decreases.

To justify (M.8), the proof of J2 applies on the new fixed vertex patch remaining after all previous changes, with the growth estimate for Taylor coefficients of degree $l$ in the graph amplitude of index $j\ge1$ now given by
$$
                  C\sigma^{2-l}(C'\sigma^{m-4})^j
                                      (1+|\log\sigma|)^k .
$$
This follows by the same energy inverse, with complex disk of radius $c\sigma^{4-m}$ and the scaled extraction (P.7) retaining possible logs. Subsequent normalized exterior ratios remain bounded before each new pulse. For each fixed set of earlier scales the local positivity and collar bounds of J2 or F4 apply on a smaller sector independently of $\ell$, and the fixed cell kernel estimates of B3 are unchanged. Terms of second order and higher at the new grade are $O(\sigma^{m-6}(1+|\log\sigma|)^k)=o(1)$. All lower changes through $m-4$ vanish by the same bounds. At $m-2$ only the leading test densities matter, giving the two changes just stated. At $m$ the cylinder cross pairing with those changes vanishes as in L1, and only the leading and relative-second densities matter. The remaining terms on the annulus cost $O(\sigma(1+|\log\sigma|)^k)$ and the bulk tends to zero by the energy estimate. Use (L.2)–(L.3) on each fixed sector with $c=1$ after angular separation. The scalar value of $M_2(Y)$ is $m(4-m)L_iY/(6(m-1))$. At $d_i\ne0$ the additional relative-second densities on the two chamber sides are $4m d_i$ and $-4m\tau_m d_i$ by (G.8). These cancel for the equal displacements at $m=10$ and give $-4m d_iY$ in the response multiplied by $m\pi/2$ for $m=8,12$. This proves (M.8) even before the lower controls are balanced. Renormalization by the slightly changed leading coefficients affects only the vanishing errors. The comparison involves real sectors only at this preliminary step and never replaces the incident wave.

To accommodate $T_{14}$ also add direct rotational jets of orders eleven and thirteen with a common small radial cutoff as in J3, after the annulus at $m=10$ and before the one at $m=12$. For bounded jet controls $f,g$, the effects on all ratios through degree ten tend to zero with the cutoff width. This follows from E in the $C_u^{10}$ version for extraction through degree ten, with fixed meridian sectors and the local energy estimates of J2. At frozen normalized input data the direct changes of the two static rows at fourteen are
$$
                             -\tfrac5{39}L_i f+2g
$$
by (K.3) with $l=10$. This matrix is invertible. On the actual static shaped exteriors one must include their change of the lower data as well, which is $o(1)$ by the preceding cutoff estimate. At $b=0$ the tenth exterior free value does not enter by (K.2).

We make precise the joint selection in the enlarged product of parameter balls. Preserve the divided fourth rows of B and the sixth comparison of J3. For grades eight and twelve use the centered comparison rows
$$
                         D_{m,i}+\tfrac8\pi\,d_iY_m
$$
with $d_i$ evaluated on the final shape, $Y_m$ the parameter at that grade. This operation eliminates the bounded $d_iY_m$ contamination of (M.8) and does not change the requested simultaneous zeros. Include the two comparison differences at grade ten and the two static test values at fourteen. At this point all comparisons are made on the static exterior and the centered kernels of the unopened cell. Use the following order of choices.

* First fix the control balls and scales through J3 except for $\ell,b,\eta$, retaining strict margins in the Brouwer self-map conditions there, with enough margin for further small errors. The static tenth test is identically zero in these two sectors by J1 and the seventh and ninth jets.
* For each of grades eight and ten in order, use the respective matrix in (M.8) after the fourth-row elimination. It is invertible since $a_m^*\ne0$ and $L_0\ne L_1$ in the scalar notation of this section. All earlier parameters lie in compact sets and the new unperturbed comparison rows are uniformly bounded. Thus choose a large ball for the new pair to contain the negatives of the inverse matrix times those unperturbed values plus a fixed bounded error, strictly inside. Then choose the new scale so small that (M.8) gives that margin and the previous rows keep their self-map margins. At grade eight the change of both sixth ratios is the same up to $o(1)$, so their difference remains within its margin.
* Use the direct pair for fourteen by the same ball and small-width choice. Now choose the last pair and annular scale at twelve. The grade-ten difference is unchanged up to $o(1)$, and the static test at fourteen changes by $o(1)$ because it is independent of the tenth free value. The lower margins persist. With only finitely many choices the allotted errors may always be taken less than half of the currently remaining margins at each choice.

All unperturbed bounds invoked in these choices are uniform before fixing $\ell$ by the argument after (M.8), using successively smaller unchanged sectors. The graph sectors preserve ordering because each change has arbitrarily small first derivative and vanishes at the vertex. Finally fix $\ell>0$ sufficiently small, then $b>0$ sufficiently small and then $\eta>0$ as in J3. Replace the centered kernel ratios in the equations by the **actual** normalized chamber coefficients on the corrected rotational triplet. Use the static isolated exterior on the limiting shape for the exterior comparison terms at this selection step only. All self-map conditions still hold. For the chamber replacement use the positive weighted averages of B4 at all the finitely many orders. This representation for the linear coefficient functionals at finite grades includes the cases with lower logs by the fixed convention of K1 and the local estimates of E. For the passage from $b=0$ to small positive $b$ in the centered kernels use continuity as in B3. Compactness holds with all extra scales now fixed. There is no estimate here dividing a small field by a lower bound at the exit of the narrow passage.

Subtract from each parameter pair its residual multiplied by the corresponding inverse matrix, using the original B4 map for the divided fourth pair. The product of the closed balls maps into itself by construction. Brouwer gives a simultaneous zero. Thus all three actual chamber coefficients at grades four, eight and twelve vanish, and both actual chamber coefficients at grades six and ten equal the corresponding normalized static exterior ratios. The normalized static test at fourteen vanishes for both angular orders. The normalized leading coefficient of the chamber is as in (B.1).

The physical exterior comparison of J1 applies without change through all these fixed finite orders. Indeed the same two-term local energy expansion, with the graph varying by $O(b^2)$, gives the expansion of each linear extracted coefficient by E and K1. The normalized errors are $O(b)$ after applying $T_b$, first on the disconnected rotational reference and then on the connected base by the convergence in F3. The formal test rows use only finite differential polynomials and the graph jets are those of the chosen limiting shape up to $O(b^2)$. Therefore the starting error $\|\mathcal F_{12}\|$ is $O(b)$ in every required fixed angular norm. The static values of $e_Q$ and the static comparison data for (M.1) lie in bounded sets as required. All constants are chosen before the final small $b,\eta$ by the compact-family argument of J3.

## M3. The actual grade-twelve limit

**Theorem M.** On one finite legal geometry satisfying the physical and full spectral properties of W1, with the same five-jet and $h_6=0$, one can achieve
$$
                             \mathcal F_{12}=0
                            \quad\text{on }S^1 .                  \tag{M.9}
$$
Thus both conormals of that physical chamber frame and of the true exterior agree through order twelve, and the exterior test rows through fourteen vanish.

Indeed use the single iteration of J8, now on all rows through grade twelve, starting with M2. All moment and direct-jet profiles can be replaced by K2. For the grade-six and lower solves the K3 expressions are exactly those in J4–J8. The extra zero moments against powers of logs cause no change in the principal answers there. In particular the direct jets of J8 are higher than six and their effects on the earlier free responses are zero in K3, since there is no finite part or cylinder term for them at those grades. The required near-reference hypotheses for all the new scalar matrices hold by M1–M2 and L3. The altered constants $E_0,E_1$ in J7 are still uniformly bounded, as required there. The full principal solve uses L6 with the substitution of M1 at grade ten. This solve is uniform for small $b,\eta$.

We give the recurrence explicitly so the estimates can also be used at later fixed grades. At bandwidth $N$ truncate the current actual data and residuals separately. Solve the principal system with right side minus the truncated residual, and truncate the solved controls at $M=\lceil N(\log N)^2\rceil$. Use all K2 profiles at $\delta=N^{-D_0}$ and the basis increment from the solved system. On the new graph retune the four end parameters by the actual map in F5. Let $N'=\lceil N(\log N)^4\rceil$ and let $E_*$ denote the sum of the supremum norms of the current true discrepancies. The cost in each fixed norm is at most $C N^L E_*$ with a finite exponent depending on that norm. The angular costs before radial implementation are bounded by fixed powers independent of $D_0$ by L6. The additional radial log powers of K2 enter only the costs and K3 errors, not the principal solve.

For $|l|\le N'$ the sum of errors from (K.5) is at most $C N^{-4}E_*$ by choosing $D_0$ large enough, since $N'\le N^2$. Replacement (L.1) costs at most $C N^{L'}E_*^2$ after truncating the data, as each discrepancy and its fixed derivatives have truncated norms bounded by powers of $N$ times $E_*$. All other substitutions by truncations have tails $C\exp[-c(\log N)^2]$ by L6, F6 and the proof of (W.6)–(W.7). The true nonlinear Taylor error is bounded in $C^2$ by $C N^{2L}E_*^2$ by F5 and K4, increasing $L$ if necessary. For $|l|>N'$ the new tail uses F6 on the true new fields at graph bandwidth $M$. We obtain (J.19) for this $E_*$ after enlarging $L$. The uniform constants allow the threshold choice of W3 **before** the final $b,\eta$ of M2. The same induction gives superpolynomial decay and summable costs in every fixed norm. The frame, graph and physical states converge with all the properties of W. Applying (K.1) and differentiating in the common physical normal gives the assertion on the pressure orders. This proves M.

We also record the following version of the iteration. Suppose $b,\eta$ and the finite final grade $n\ge12$ are now fixed. Assume a starting graph of angular bandwidth $M_{\rm in}$ and starting index $N_{\rm in}$ with
$$
       N_{\rm in}/\max(2,M_{\rm in})\ \ge c_0(\log N_{\rm in})^2 .
$$
Assume membership in the small low-norm neighborhood of K4, the low data in the fixed J, M1 and L3 pivot neighborhoods required through grade $n$, and bounds by a fixed power of $N_{\rm in}$ in all other finite working norms. Assume strict uniform room for the low and pivot conditions. All these assumptions may be made for a sequence $N_{\rm in}\to\infty$. If the initial $\|\mathcal F_n\|_\infty$ is smaller than every fixed power of $N_{\rm in}^{-1}$ along this sequence, the same iteration for large indices gives exact $\mathcal F_n=0$, with changes tending to zero in any prescribed finite norm.

To verify the last assertion, choose the finite working norm to contain the required extractions and the quantities controlling the pivot neighborhoods, and if desired any additional prescribed finite norm. K4 supplies polynomial bounds at the starting graph and on a working-norm ball of a fixed inverse-polynomial radius about it. For the pivot neighborhoods this follows by continuity with a polynomial derivative bound for the required finite data. The initial strip tails and the rotated high bounds have only polynomial prefactors by K4, absorbed in (W.6). L6 gives polynomial angular control costs, and the constants in (K.5) now cost fixed powers of $N_{\rm in}\le N$. Choose $D_0$ large enough for the support restriction in K4 as well as the $N^{-4}$ error. The same proof gives (J.19) with fixed larger exponents, all polynomial factors absorbed. Take the induction exponent as large as needed to fit the inverse-polynomial radius, using the assumed initial smallness. All updates remain in this ball. The resulting smooth change costs less than any prescribed fixed inverse power of $N_{\rm in}$ in the selected working norm, if the initial threshold is made correspondingly strict. This finite-grade version will be used after an intermediate angular correction to reach its initial smallness requirement.


# All seam orders for the same actual exterior and actual chamber modes

## N1. The conclusion and the need for two scales

**Theorem N.** There are finite smooth legal one-seam mirror pairs in the model problem with $JA=A$, no hidden common fluid, both individual exteriors connected, positive asymmetric volume, and all the following properties on the **same pair**.

* The chamber is connected, with $\lambda_1<1=\lambda_2=\lambda_3=\lambda_4<\lambda_5$. The even part under $J$ at one is two-dimensional.
* The exterior problem uses precisely the unit pure incident wave $e^{iz}$. Its two real pressure components have nonparallel leading directions on the circle, and its full corner expansion is log-free.
* There is a fixed real basis of that even chamber eigenspace whose two conormals agree with the two true exterior pressures **to every order along the entire circle**. In physical coordinates with $s$ distance to the seam on $\Sigma$ and $g=(\Re q,\Im q)$ in the direction from $Q$ into $E$, the difference
$$
                  \partial_{\nu_Q}(v_1^*,v_2^*)|_\Sigma-g
$$
is smooth up to the seam and vanishes there with all derivatives. In particular all equations $\mathcal F_n=0$ of K1 hold, with the same physical fields used in them.

This is a smooth seam result. It does **not** assert that the full conormal difference vanishes in the open face, or give $\Phi=0$. In particular the proof uses smooth cutoffs on both arms, and does not infer analyticity at the edge or on the entire positive arm. No assertion of far-field equality is part of the theorem.

We prove an extension step for each fixed even $m\ge14$. Start with the finite solution through $m-2$, using Theorem M first. From now on $b,\eta>0$ and the base in F5 are fixed. The angles and data in the earlier scalar tests lie strictly within their invertibility neighborhoods. At each further grade the new tests in L3 can be chosen at the current smooth data. We may choose new finite neighborhoods and constants at each fixed step. The aim is an exact solution through $m$ by a change arbitrarily small in $C^{m-7}$ of the graph and in any prescribed finite angular norms of the already needed low coefficients $c_E,c_Q,d,e_E,e_Q$ and the degree-eight field data. We require only changes of the existing low jets to be small. Higher new jet controls need not be small in higher norms.

There is a scale issue here. A high-grade pulse with moment $m-5$ has size of order $\epsilon^{m-6}$ at radius $\epsilon$, small enough for the low norms. Its high derivatives can be large powers of $\epsilon^{-1}$. Merely obtaining a small residual of order $\epsilon^{1/3}$ after such a pulse is insufficient to invoke the final paragraph of M3 on that graph. We first work with the background and the amplitudes of this pulse as **separate** variables. On a range of angular bandwidths the derivative at fixed background and pulse variables has a uniform limiting description. This produces a superpolynomially small residual at a bandwidth that is a positive power of $\epsilon^{-1}$. Only then do we use the finite physical iteration on the full altered graph.

## N2. The high pulse as a family of actual solutions

Write $B_0$ for the initial background, meaning the graph perturbation relative to F together with the chosen frame matrix. We use $\mathfrak b$ for a nearby background with these same kinds of variables. Evaluation of a background always includes the actual physical retuning by F5. Use a list $V$ of independent controls at grade $m$ only, as follows.

* For $m=0\bmod4$ take $D,Y,X$ in (L.9) and independent two jet labels at $m-1,m+1$. In this definition do not impose (L.7) or solve for compensating jets yet.
* For $m=2\bmod4$ take $D,V_{\rm a},Y,X$ in (L.12), with $V_{\rm a}$ denoting the entry called $V$ there, and independent jet labels at $m+1,m+3$.

Let $\mathcal V(V)$ denote the resulting moment and jet list with zero basis velocity. Put $P_\epsilon(V)=\mathcal P_\epsilon\mathcal V(V)$ using K2 at grade $m$. Use the following two maps into the complete finite list of rows:
$$
 \begin{split}
      \mathcal G_\epsilon(\mathfrak b,V)
             &=\mathcal F_m(\mathfrak b+P_\epsilon(V)),\\
      \mathcal G_0(\mathfrak b,V)
             &=\mathcal F_m(\mathfrak b)+\mathcal B_m(\mathfrak b)V,\qquad
       \mathcal B_m(\mathfrak b)V
                 =\mathcal A_m(\mathfrak b;\mathcal V(V)).
 \end{split}                                                       \tag{N.1}
$$
Here addition of a graph leaves the basis matrix fixed and uses the newly retuned geometry for all fields. The K3 expression in the second line uses the actual background data **before** (L.1).

We record two features of $\mathcal B_m$.

1. Its only rows that can change are those at grade $m$ and, if $m=0\bmod4$, those at grade $m-2$. To see this before (L.1), at $m-4$ there is at most a relative-first term and, in (L.9), a common leading displacement on the two sides of an antisymmetric chamber harmonic. Both give zero. Lower grades have no moment. In (L.12) at $m-2$ the common leading displacement cancels, the relative-first term vanishes, and the relative third product has equal signs on the two sides for this chamber order. Indeed the degree-five regular field is independent of $d$, just as in J4. That product cancels for $U_{m-5}$. There are no lower jet changes. In particular the exterior test at $m$ if present has unchanged inputs through $m-4$. For (L.9) the individual $y_{m-2}$ changes are retained without imposing that they agree.
2. This restricted expression depends on the background through field data of degrees at most seven and the fixed graph jets through six. Indeed only the first five relative orders of face products can be used in K3. The highest possible lower response in the inner pairing comes from $y_{m-2}$, and the only affected direct inner jet can be of order $m-1$, handled in L1. In the affected trace equations the last free coefficient enters with constant factor (K.2) and the new direct jets by (K.3). Thus differentiating $\mathcal B_m$ requires only the **individual** low responses through degree six, including the actual basis variation, since degree seven has no new free amplitude. The other inputs just listed are fixed. This dependence is by finite differential polynomials with fixed coefficients.

At $B_0$ the lower rows vanish exactly. Use L4 or L5 to choose smooth controls $V_0$ so
$$
                            \mathcal G_0(B_0,V_0)=0 .              \tag{N.2}
$$
No smallness of the size of the new row is needed. In the divisible-by-four case impose (L.7) and use the compensating direct jets, since the earlier exterior equation must be preserved. In the other case use a nonzero response from (L.14), permissible now that $b>0$ is fixed. The exact scalar equations use the full angular data, without Fourier truncation in (N.2).

## N3. Uniform estimates in the background and pulse variables

Choose any fixed finite angular output norm $C^j$, including at least two derivatives. Take a high enough finite $C^K$ background norm and angular $C^K$ pulse norm. On a fixed real ball about $(B_0,V_0)$ in those norms one has
$$
       \|\mathcal G_\epsilon-\mathcal G_0\|_{C^j}
                                      \le C\epsilon^{1/3}.         \tag{N.3}
$$
On a slightly smaller ball the first and second derivatives of the difference have bounds $C\epsilon^{1/6}$ in the induced operator norms. We prove these assertions, also justifying their use for additional fixed low-order field outputs.

The movements have size $O(\epsilon^{m-6}(1+|\log\epsilon|)^C)$ and first derivative size $O(\epsilon^{m-7}(1+|\log\epsilon|)^C)$ by K2. These estimates persist under fixed angular derivatives if controlled in the input norms. Use a complex parameter $z$ multiplying the graph motion, with
$$
             |z|\le c\epsilon^{7-m}(1+|\log\epsilon|)^{-C}
                                                                    \tag{N.4}
$$
for small $c$, increasing the fixed log exponent sufficiently. The pullback in the local sector can use the exact quadrant graph substitution for $r<c_1\epsilon$, cut off transversely inside $r<C_1\epsilon$ with graph displacement realized on the full support on each face. For example use the two separate graph displacements of the flattened coordinates, each multiplied by a cutoff of the other coordinate divided by $\epsilon$, equal to one on the required inner interval. The changes in the metric are small in the form norm on (N.4), and the scaled derivatives in the coordinates divided by $\epsilon$ are uniformly bounded to any prescribed finite orders within the chosen input bounds. Real parameters there represent the actual varied graph.

On this disk the central material field changes have energy norm $O(\epsilon^2)$ on a fixed collar, with the same bound after the fixed angular differentiations needed for extraction. To see the initial energy estimate use the actual F5 inverses. The changed local form is supported in $r<C_1'\epsilon$; each original field or original test-normalized mode has energy norm $O(\epsilon^2)$ there by its degree-two start. Applying the physical inverse to the changed form on these fields first gives an $O(\epsilon^2)$ change with the end parameters fixed. In the bordered equations this bounds the change of their finite matrix too. The uniformly invertible end correction therefore changes by $O(\epsilon^2)$ by the implicit map, and the energy estimate persists after that correction. More explicitly use the contraction in the end variables at the background, since the central form norm on (N.4) is small and the inverse and its derivatives are bounded in that norm. This argument allows constants depending on the fixed $b,\eta$ and the frame normalization. Angular difference quotients as in P2 now yield the same energy order on nested collars: angular derivatives of the coefficients stay bounded, and the differentiated forcing from the annulus on the original fields costs $O(\epsilon^2)$ as well. The moving material fields vanish on the flattened walls. Including the original fields, the total material energy on the inner tube is $O(\epsilon^2)$.

Scale this tube by $1/\epsilon$. The rescaled graphs are uniformly bounded in all the prescribed finite norms on (N.4), including at zero where the high jet changes are supported. The estimate of (P.7) applies to the total pulled-back field on the smaller tube by the supplied angular energies, rescaled wall charts and zero-trace Poincaré inequality. As in K4 only upper bounds of the scaled angular coefficients are needed. Therefore every individual free coefficient of degree $l\le m$ on (N.4) is bounded in the chosen angular norms by
$$
                         C\epsilon^{2-l}(1+|\log\epsilon|)^C .
$$
Here and below choose auxiliary angular norms as high as required by the trace polynomials in addition to the displayed output norm. Cauchy's formula in $z$ gives a bound for the part of order at least two at $z=1$ of
$$
                 C\epsilon^{2m-12-l}(1+|\log\epsilon|)^C
                         \le C\epsilon^{m-12}(1+|\log\epsilon|)^C .
$$
For $m\ge14$ this tends to zero with a strictly higher power than needed. At first order use (K.7), valid here by the restricted moment and jet indices. This proves the individual limiting affine formulas for the free coefficients with errors $O(\epsilon^{1/3})$. The jet labels are exactly the implemented ones by K2. When passing to $\mathcal F_m$ there is no product of two nonzero limiting changes. Indeed by N2 only $y_{m-2}$ and $y_m$ could have changed, and in the case $m=2\bmod4$ the former does not change. The one affected exterior row in each case uses just its last exterior amplitude changed, and the two high jets enter by (K.3) with unchanged leading coefficient. This proves (N.3). The same argument gives $O(\epsilon^{1/3})$ changes of the individual low coefficients through degree eight with any required fixed angular derivatives, since the corresponding principal changes vanish.

To pass to derivatives in both variables, on a fixed complex input ball in the chosen finite norms both maps have norm at most $C\epsilon^{-Q}$ in the angular output norm for some fixed finite $Q$. In fact the profiles at $z=1$ stay small in $C^2$, the F5 inverses are analytic there, and their requisite high norms grow by at most fixed powers of $\epsilon^{-1}$, so K4 applies. One can also use (N.4) and the inner scaling argument with complex nearby backgrounds. We give the interpolation detail to avoid differentiating a real finite-part limit. For a real unit direction in the two input spaces restrict the difference to a line on the smaller ball and Taylor expand through fixed order $L$ on that line, with complex Cauchy bound $C_L\epsilon^{-Q}$ for the remainder constant. Evaluate at $L+1$ fixed distinct multiples of $\epsilon^{1/12}$ and interpolate the polynomial. Take $L$ so large that $(L+1)/12-Q\ge1/3$. By (N.3) each coefficient of the polynomial in the rescaled line variable is $O(\epsilon^{1/3})$. Thus the first and second directional derivatives in the original variable cost at most $C\epsilon^{1/6}$. Polarization gives the full second derivative bound. This also gives uniform quadratic Taylor estimates for $\mathcal G_\epsilon$ on a fixed smaller ball. All derivative statements refer to the real variables for the physical problems.

For finite angular bandwidth $M$ in the two inputs the true output has the strip of F6 with bound $C\epsilon^{-Q'}$ for some fixed $Q'$. The graph is the sum of the background and the high pulse with the same bandwidth bound, and is uniformly small in the requisite low norm relative to the F5 reference. Its higher fixed norms are polynomial in $\epsilon^{-1}$, so the last assertion of K4 applies. The corresponding background-only data have common strip bounds independent of $\epsilon$ in the fixed finite norms used in the next solve. This follows from boundedness of the background in its high working norm.

## N4. The intermediate angular iteration

We now construct trigonometric backgrounds and pulse amplitudes with residual smaller than every fixed power at the required transition. Use the W3 scales $N,M,N'$ as in M3. Choose the starting index $N_0$ large and put
$$
                \epsilon=N_0^{-A},\qquad
                N_{\rm stop}=\epsilon^{-\sigma},
                                                                    \tag{N.5}
$$
with fixed $\sigma>0$ small and fixed $A$ large chosen in that order below. The intermediate iteration uses indices $N<N_{\rm stop}$ and the actual functional $\mathcal G_\epsilon$. The fixed high working norms of N3 are chosen large enough for all the finite formulas, strip bounds and the low pivot neighborhoods. Start by trigonometric truncation of the graph perturbation in $B_0$ and the controls $V_0$ at bandwidth $\lfloor\sqrt{N_0}\rfloor$. The whole graph perturbation is taken relative to the rotational F reference, so this preserves the six fixed graph jets. The graph and controls are smooth, hence the truncation errors in each fixed norm are less than any prescribed power of $N_0^{-1}$ for large $N_0$. By (N.2)–(N.3) the initial true error in supremum norm satisfies
$$
                   E_0\le C\epsilon^{1/3}+O_p(N_0^{-p})
                         \quad\text{for every fixed }p .          \tag{N.6}
$$

Here is the principal correction at a current background $\mathfrak b$ and pulse list $V$. Write $E_*$ for the sum of supremum norms of the actual residuals $\mathcal G_\epsilon$. Use Fourier truncation at $N$ of these residuals and of the current **background** finite data. The current pulse amplitudes themselves have bandwidth no larger than the previous $M$. Seek an increment to the background using all controls through grade $m-2$ and the corresponding basis increment, and an independent pulse-list increment $\Delta V$. Differentiate the second line of (N.1):
$$
        D\mathcal F_m(\mathfrak b)\Delta\mathfrak b
         +[D\mathcal B_m(\mathfrak b)\Delta\mathfrak b]V
         +\mathcal B_m(\mathfrak b)\Delta V .                      \tag{N.7}
$$
Use K3 in the first two terms for the background directions. In particular compute the **individual** responses through degree six to obtain the second term by the low-data dependence in N2. For these background directions use profiles at scale $\delta=N^{-D_0}$ with all K2 moment and log conditions imposed through $m$, putting any extra moment labels equal to zero. This allows K3 also at the new grade. The realization at scale $\epsilon$ is used only for the last term and the preexisting $V$ in (N.1). As in L1 use (L.1) in the coefficients of (N.7).

The following order gives a principal correction for minus the truncated residual.

1. Through grade ten solve for the background direction by the preceding finite solves. The second and third terms of (N.7) have no components here by N2, since $m\ge14$. All controls added later at grades $12,\ldots,m-2$ leave the individual variations through degree six unchanged: their minimal moment index is at least seven, their jets are higher and their basis increment is zero. Thus the low responses for the second term have been determined at this point.
2. Compute that second term for all remaining rows and subtract it from the target. Solve through grade $m-2$ by the earlier controls. The new pulse increment is to be chosen in the subspace preserving these lower responses, by L4 or L5.
3. Compute the remaining background contribution to the new grade using the full K3 prescriptions. Solve for $\Delta V$ by L4 or L5 for the remaining target. For $m=0\bmod4$ impose (L.7) and choose the two compensating jets **in this same increment**, even when the current list $V$ no longer satisfies the previous compatibility identities. This last term of (N.7) has the principal effect just proved in L4 or L5.

For the product in the middle term of (N.7) the current $V$ is bounded in the fixed high angular norm. When using (L.1) one substitutes the matched coefficients **after differentiation** of the actual expression, so no derivative of an independent discrepancy is discarded by that substitution. Thus the only replacement error is bounded by finite derivatives of $c_E-c_Q,d_Q$ for the background times the direction size and fixed coefficient bounds. The corresponding low rows of $\mathcal G_0$ are exactly those of the background. By (N.3) these low discrepancies have real supremum bounds $E_*+C\epsilon^{1/3}$, so their truncated derivatives cost at most a fixed power of $N$ times this quantity.

The corresponding solved angular amplitudes and pulse increments have norms bounded by $C N^{L_1}E_*$ on a strip of width $a_1/N$ by L6, since the extra differentiated low expression is a finite fixed calculation with the same input bounds. All this uses only bounded background data and the pulse amplitudes, so the exponent is independent of $A,\sigma,D_0$. Truncate the **solved** amplitudes at $M$. Update the background and the pulse list, and evaluate the true functional (N.1) on these new variables with the exact F5 retuning. This last operation uses the summed physical graph, not separate retunings for the two variations. The cost in the two working norms is at most $C N^L E_*$ for fixed $L$ after fixing $D_0$. This cost is independent of the negative powers of $\epsilon$ associated with high derivatives of the physical pulse because its unknown here is precisely the amplitude list.

There are fixed positive constants such that the next residual satisfies
$$
   E_{\rm new}\le C\left[
         e^{-c(\log N)^2}+N^{-4}E_*+N^{2L}E_*^2
                                      +\epsilon^{1/6}N^{L'}E_*\right].
                                                                    \tag{N.8}
$$
For verification, the weak errors on the background in (N.7) are bounded as in K3, including finite adjoint derivatives on testing the second term. Choose $D_0$ before $L,L'$ sufficiently large that their sum through $N'$ costs at most $C N^{-4}E_*$. Effects of (L.1) just estimated enter the last two terms of (N.8). Substitution of the derivative of $\mathcal G_0$ for the true derivative of $\mathcal G_\epsilon$ costs at most $C\epsilon^{1/6}N^L E_*$ in $C^2$ by N3. The quadratic Taylor bound in these same variables also follows from N3. The tail errors are as in M3 by L6, including the initial truncations of the right sides for the principal solve. The current and newly evaluated true residuals have strip tails with prefactors bounded by $C\epsilon^{-Q'}$ by N3. These factors are at most $C N^{A Q'}$ and for each fixed $A$ are absorbed in $e^{-c(\log N)^2}$ for all sufficiently large $N_0$. The exponents $L,L'$ in the other terms are independent of $A$ and $\sigma$. This proves (N.8).

Choose $\sigma$ so small that $\sigma(L'+4)<1/6$. Then throughout the iterations at $N<N_{\rm stop}$ the last term inside the brackets of (N.8) is at most $N^{-4}E_*$. As in W3 choose the induction threshold $E_*\le N^{-P}$ with a fixed $P>2L+6$. Choose $A$ so large that $A\sigma>1$ and $A/3>P$. Then (N.6) puts the initial point under the threshold for large $N_0$, and (N.8) preserves it. The background and control updates in the two working norms are summably small and stay in the fixed N3 ball. Their total tends to zero as $N_0\to\infty$.

Stop at the first resulting index $N_*\ge N_{\rm stop}$. For every fixed $p$ the residual there is at most $N_*^{-p}$ for large enough $N_0$. Indeed the number of iteration steps tends to infinity: for any fixed number of steps the current $N$ has logarithm $(1+o(1))\log N_0$, whereas the stopping index needs logarithm at least $A\sigma\log N_0$. For a fixed $p\ge P$, one step of (N.8) under $E_*\le N^{-p}$ gives $E_{\rm new}\le(N')^{-p-1}$ for sufficiently large $N_0$ depending on $p$. Apply this finitely many times and then retain any desired strict power to the stopping index. This argument uses a family with $N_0$ increasing for the **single fixed grade**, and no uniform bound in grade is assumed.

## N5. Final correction at a fixed grade and passage to all grades

Now use the full physical graph at the stopping index, leaving the representation by separate variables. Its angular bandwidth is at most the preceding $M$, hence $N_*/\max(2,M)$ is at least a fixed positive multiple of $(\log N_*)^2$. All required finite graph norms are bounded by powers of $N_*$: the pulse radius satisfies $\epsilon^{-1}\le N_*^{1/\sigma}$, and all radial profile derivatives have polynomial costs by K2. For this statement it suffices to prescribe in advance every finite norm needed in the last paragraph of M3. Include its radial order among the norms of the background in N3 and the corresponding angular order in the control norm. In doing so there is no requirement that the powers in these polynomial bounds be independent of $\sigma$. The list of derivatives in the finite formulas is independent of the radial support scales. Only the exponent used to choose the smaller support in the final iteration depends on the resulting bound. Thus the choices of finite input orders precede $L,L',\sigma$ in N4.

The graph stays in the small $C^2$ neighborhood. In fact its difference from $B_0$ in the graph norm $C^{m-7}$ and the frame norm tends to zero. For the background this follows from N4 and the initial truncation, and for the pulse the costs in $C^{m-7}$ are $O(\epsilon(1+|\log\epsilon|)^C)$ by K2. Low field data through degree eight remain arbitrarily close in any prescribed finite angular norms by N3, taking the input norm sufficiently high at the start. The seventh and ninth graph coefficients are unchanged by the high pulse itself and the background changes have arbitrarily small cost in their required finite norms. Thus all low-data pivot conditions of J, M1 and L3 hold with uniform strict room. The new pivot conditions of L3 can be enforced by this same closeness of $c$, since they were selected at the smooth input $B_0$. The actual residual through grade $m$ on this graph is precisely the one estimated in N4, smaller than every fixed inverse power of $N_*$. The last paragraph of M3 therefore applies. It gives an exact smooth solution through grade $m$ with the additional change as small as desired in each required finite graph norm. The same holds for the low field data by the polynomial derivative estimates of K4, choosing the correction smaller than the requisite fixed inverse powers of $N_*$. This proves the extension step.

Start with M and repeat that step for even $m=14,16,\ldots$. At each step choose the changes summably small in $C^{m-7}$ and in frame norm, and summably small in the fixed low angular norms needed for J and M1. Retain the finitely many existing L3 tests in their open invertibility neighborhoods at each step, for example by geometric allocations of the remaining tolerance at the time each is first selected. The extension step allows any such finite list of tolerances. The graph changes involving new direct jets are always on the single signed variable of the $A$-wall and the first six jets are fixed. The resulting graph converges in $C^\infty$, with a small total low-norm displacement. The frame matrices remain invertible and converge, and the actual end parameters converge by continuity in F5. The physical connectivity, strict volume and smoothness properties of W persist by the same low-norm bounds on the prescribed supports. The full spectrum at one and its two even directions are preserved by the actual retuning. The background wave and the normalization $T_b$ used to compare the actual solutions have been fixed throughout.

For each fixed grade the physical field coefficients converge on this smooth sequence by F5 and E and each equation is zero from some stage onward. Hence all equations hold in the same limit. Applying K1 at each degree gives (K.1) to all orders. The full E estimates with differentiated remainders, and their separate-quadrant version in F1, now give ordinary smooth jets of the actual fields and equality of the two conormal jets as stated in N1. The leading real directions remain nonparallel by W and the small total change in $c$. No simultaneous limit in the scale $b$ or the tube radius is used. This proves Theorem N.

## N6. Remaining physical issue

The estimates solve each finite truncation and give an actual smooth limit with all Taylor coefficients matched. They give no uniform growth bound in the radial truncation order for the remainders that would force a smooth function flat at the seam to vanish on an open face patch. In particular the graph constructions use compactly supported profiles, and assigning high jets by progressively thinner motions may have large high-derivative costs. The literal equality
$$
                        \partial_{\nu_Q}(v_1^*,v_2^*)=g
                           \quad\text{on the open face }\Sigma
$$
does not follow. The construction neither proves a zero of the Robin loss nor removes the need to test the whole open face. A separate obstruction on any part of that face is compatible with every conclusion of this theorem.


### Accompanying order-fourteen exact code

```python
"""Static trace derivative at order fourteen with respect to central order six.
Rational arithmetic. J1 notation, t,x in scaled units, y=u/sqrt(2).
Use input exp(i*n*theta), so the angular coefficient is lambda=1/4-n^2.
We use polynomial coefficients in lambda and subtract trace by the even harmonic.
"""
from fractions import Fraction as F
from math import comb

N = 14
H = {3:F(1,2),4:F(-1,48),7:F(119,2880),9:F(127,69120)}
def monomial(m,j,l):
    # [y^l] (y+H)^(m-j) (y-H)^j, since t=y+H, x=y-H
    W={0:F(1)}
    for i in range(m):
        Z={}
        for r,v in W.items():
            Z[r+1]=Z.get(r+1,0)+v
            for k,a in H.items():
                if r+k<=l:Z[r+k]=Z.get(r+k,0)+v*a*(-1 if i<j else 1)
        W=Z
    return W.get(l,0)

def trace(base,end):
    # coeff[m,j,p] = [t^(m-j) x^j lambda^p] W
    coeff={}
    def val(m,j,p): return coeff.get((m,j,p),0)
    for m in range(base,end+1):
        for p in range(N+1):
            for j in range(2,m+1,2):
                s=(m-j+2)*(m-j+1)*val(m,j-2,p)
                for q in range(m-j+1):
                    s+=(-1)**q*(q+1)*val(m-2-q,j-2,p-1)
                if s: coeff[m,j,p]=F(-s,j*(j-1))
        T=[F(0)]*(N+1)
        for (a,j,p),v in coeff.items(): T[p]+=v*monomial(a,j,m)
        if m==end:return T
        w=sum(comb(m,j)*(-1)**(j//2) for j in range(0,m+1,2))
        if not w: assert not any(T), (base,m,T)
        for p in range(N+1):
            c=-T[p]/w if w else F(int((m,p)==(base,0)))
            if c:
                for j in range(0,m+1,2):
                    coeff[m,j,p]=val(m,j,p)+c*comb(m,j)*(-1)**(j//2)

def symbolic(base,end):
    # convert lambda -> X + 1/4, X=partial_theta^2
    p=trace(base,end)
    return [sum(p[j]*comb(j,k)*F(1,4)**(j-k)
                   for j in range(k,N+1)) for k in range(N+1)]

if __name__=="__main__":
    a=symbolic(2,10)
    b=symbolic(6,14)
    assert a == [F(0),F(1,405),F(1,405)]+[F(0)]*(N-2)
    assert b == [F(64,9009),F(244,45045),F(-4,1287)]+[F(0)]*(N-2)
    print("32*T10, center 2:", *a[:3])
    print("128*T14, center 6:", *b[:3])

```


### Supplementary analytic chart and pulse estimates

## S2. Analytic reference wall and global deformation chart

Start with the positive open arm of the examples in O or its non-$J$ variant. Work with the full $A$-wall, whose two arms lie in $x>0$ and $x<0$ and meet $x=0$ just on the circle. The sixth coefficient can be a nonconstant trigonometric polynomial as after the $\cos\theta$ adjustment to the central rotational collar in O6. One can always arrange this by arbitrarily small preliminary smooth changes in any required finite norm and with the required parity, since the pressure inequalities and the spectral correction neighborhood are open. To break $J$ one can impose a strict asymmetry on a patch, also an open condition. The exposed positive arm is connected, as for the one-seam examples of O. Indeed deleting one separating circle from a connected closed surface gives two connected sides.

We first approximate by a real analytic reference surface $\mathcal S$ having the same edge jets through degree six. In a tube at the circle write $\rho=R(x,\theta)$. The coefficients in $x$ of $R^2$ through order five are constant and its coefficient of order six is a trigonometric polynomial. This follows by the invertible change from $u$ to $x=(u-H)/\sqrt2$ and $\rho=b+(u+H)/\sqrt2$. Write $Y=(y,z)$ and $n(\theta)=(\sin\theta,\cos\theta)$. Let $P_5^*(x)$ be the polynomial through degree five of $R^2$ and take a real polynomial $P_6^*(Y)$ whose values at $Y=b n(\theta)$ give the sixth coefficient. Near the wall consider
$$
 F_0=\rho^2-P_5^*(x)-x^6P_6^*(Y),\qquad F=F_0-x^7 B(X).
$$
One can choose $F$ to be a smooth defining function with correct sign, increasing toward the fluid. Indeed near the circle put
$$
 B(X)=\big(R^2-P_5^*(x)-x^6 P_6^*(R n(\theta))\big)/x^7 .
$$
The quotient is smooth and $\partial_\rho F>0$ there. Away from the circle extend $F$ smoothly as a defining function using a partition of unity with consistently oriented defining functions. The corresponding quotient $B$ is smooth since the rest of the wall stays off $x=0$ outside a smaller collar. Use a compactly supported smooth extension of $B$ from a smaller tubular neighborhood. In the $J$-even case perform this construction on the positive wall and a short negative collar with an even extension of its germ if needed. One may first use a smooth $J$-symmetric full reference wall before the independently chosen buried adjustments of O8. Alternatively retain the positive data and reflect-average the defining function where only the reference for the negative collar is needed. A fixed buried shape may be joined back by ordinary smooth interpolation at small displacement inside a negative collar. No symmetry of the final buried wall is needed here.

Approximate $B$ by normalized real Gaussian convolution
$$
 B_\eta(X)=(\pi\eta^2)^{-3/2}
       \int_{\mathbb R^3}\exp\big(-\textstyle\sum_i(X_i-Y_i')^2/\eta^2\big)
                       B(Y')\,dY' .
$$
This is entire and converges in every fixed finite real norm. The zeros of $F_0-x^7 B_\eta$ in a smaller tube give the desired reference surface by the implicit function theorem in normal coordinates. Only this embedded nearby copy is used. The terms through order six on it are unchanged. For an open reference arm this procedure is applied on a slightly larger surface with negative collar, and the normal comparison with the original wall gives the smooth joining just described. The seams coincide, since the defining equations on the plane near the circle are identical. Geometry, the strict pressure tests and any open spectral correction conditions persist by taking a sufficiently close approximation in a fixed finite norm, using E for the pressure tests. Subsequent global analytic motions will be made on this fixed reference arm.

A preselected cap where the initial wall admits a defining function analytic in a neighborhood disjoint from $x=0$ may be retained to high accuracy in a fixed smaller complex neighborhood. Take $F$ equal to that defining function there. Then $B$ is analytic there too. For complex $X$ close to a smaller compact cap, localize the real Gaussian integral to a box centered at $\Re X$ within that analytic neighborhood. Shift the box to imaginary part $\Im X$, one coordinate at a time. Each connecting side integral is exponentially small since the squared real side distance exceeds $|\Im X|^2$ by a fixed margin. The omitted real tail has the same bound. On the shifted box the kernel is the real Gaussian and the integral converges uniformly to $B(X)$ by continuity. A finite cover and the complex implicit function theorem give convergence of the cap graphs in fixed smaller complex charts. For a cap away from the axis of a translated spherical or slightly ellipsoidal end with center $(R_*,0,0)$, $R_*$ large, these neighborhoods may be chosen of fixed small size independently of $R_*$. Use the ordinary quadratic defining function on the cap in translated coordinates. The size of $\eta$ for a desired tolerance can depend on the whole fixed example.

### Coordinates on the reference arm

For each point with $x>0$ put
$$
 E_x=\exp(-1/\sqrt x),\qquad
 \rho_*=(y^2+z^2+E_x^2)^{1/2},\qquad
 v_*=(\rho_*-b+x)/\sqrt2,\qquad
 U_*=\tfrac12\big(v_*+\sqrt{v_*^2+E_x^2}\big).                \tag{S2}
$$
All roots are positive on real points. In particular $U_*>0$ even where the original meridian coordinate is negative, and the formulas are analytic at $Y=0$. Displace the reference point by the real scalar $P$ times the fixed vector
$$
                  \frac1{\sqrt2}(-1,Y/\rho_*).
$$
In the seam chart of $\mathcal S$, with parameter $u$ and graph $H_0(u,\theta)$, the new coordinates are exactly
$$
 u_{\rm new}=u+\ell(u,\theta)P,\qquad
 a_{\rm new}=H_0(u,\theta)+(1+\ell(u,\theta))P,\qquad
 \ell=\tfrac12(\rho/\rho_*-1).                               \tag{S3}
$$
The azimuth is unchanged in the collar. These formulas add all controls in the *same reference chart*. They do not successively reparametrize the wall.

There are fixed complex sectors as in (S1) with slightly larger margins on which $U_*=u+\text{flat}$, $\ell=\text{flat}$. More precisely both errors are bounded by $C\exp(-c_0/\sqrt{|u|})$, also after any fixed finite mixed derivatives upon decreasing $c_0$. Indeed $x=(u-H_0)/\sqrt2$ and $\rho=b+(u+H_0)/\sqrt2$ are analytic and $H_0=O(u^3)$ here. Use the branches close to the positive real values, expanding each square root around its nonzero leading term after factoring $u$ in the last one. Polynomial losses in $1/|u|$ are absorbed by the exponential bound. These estimates also hold on a fixed initial strip in $\theta$ for just the reference functions. Thus the **whole jet** of the actual wall as a graph in its physical coordinate is exactly that of $H_0+P$. The difference in graph parameters has zero jet. On the negative side of the seam use ordinary smooth extensions with these jets.

### Dependence of the physical coefficients

For the exterior pullback set $J_1=\ell P$, $J_2=H_0+(1+\ell)P$ in the collar and use
$$
               u=U+J_1(U,\theta)+J_2(A,\theta),\qquad
               a=A+J_1(A,\theta)+J_2(U,\theta) .              \tag{S4}
$$
This is the exact chart for the displaced faces, with identity derivative at the corner. On the rest of the fixed arm use smooth extensions of the vector displacements to a neighborhood and cutoffs in fixed coordinates. They can be joined to (S4) by a partition of unity on the domain since the specified boundary displacements agree on overlaps. The pullback is an analytic function of the reference displacement in the small Lipschitz neighborhood needed to invert the exterior equation. Specifically one can use fixed tubular extensions away from the seam, with undisturbed enclosing sphere, and the matrices and Jacobians in the weak equation depend analytically on the first derivatives. The unperturbed truncated exterior operator is invertible by the outgoing argument of O2. Small enough changes preserve this by its Neumann series.

The estimates for the physical $c_j$, $j\le m$, for $m\ge6$, in the proof of E hold with input $C_u^m C_\theta^{s+2m+6}$ in the collar and the additional ordinary $C^1$ bound on the rest of the arm, for output in $C^s$ on the circle. To check the slight chart change, $J_1$ has zero jets, and (S4) is identity plus $O(R^2)$ with all the derivative bounds used in (E9)–(E11). In the trace lift in the expansion proof one evaluates on $(u,a)=(U+J_1(U),J_2(U))$. Only jets through $m-1$ can contribute in orders through $m$ since the field begins in degree two. The unchanged Taylor calculation therefore applies, with the same order of the remainder and its first two scaled derivatives, also on complex parameter balls. The analytic extraction argument of E is unchanged. This avoids differentiating an inverse reparametrization of a varying merely smooth graph in a fixed finite norm.

## S3. Analytic extensions of a single prescribed jet

For positive real $s$ put
$$
        \zeta_*(s)=\exp\big(-\sqrt s\,\exp(-1/\sqrt s)\big).
$$
It continues to $|\arg s|<\pi/2+3\epsilon$ for a small fixed $\epsilon>0$ with principal roots. On closed smaller sectors
$$
 |\zeta_*(s)|\le C e^{-c_1\sqrt{|s|}},\qquad
 |\zeta_*(s)-1|\le C e^{-c_1/\sqrt{|s|}}\quad (|s|\le1).
$$
Indeed $\Re\sqrt s$ and $\Re(1/\sqrt s)$ have uniform positive lower bounds relative to their moduli there, and at infinity $\sqrt s\exp(-1/\sqrt s)=\sqrt s-1+O(|s|^{-1/2})$. The bounds persist under fixed scaled derivatives on still smaller sectors.

For an integer frequency $l$ set
$$
 T_l(X)=\big((z+i\,\operatorname{sgn}(l)y)/\rho_*\big)^{|l|},
 \quad T_0=1,\qquad
 \eta_l=\tau/(1+|l|)^B,\quad B\ge4 .
$$
Use an integer $B$ at least as large as needed in each step of C4. For a real function $v=\sum_l v_l e^{il\theta}$ define the positive-arm scalar field
$$
 \mathcal U_r^\tau v
     = U_*^r\sum_{l\in\mathbb Z}v_l T_l(X)
                            \zeta_*(U_*/\eta_l) .             \tag{S5}
$$
Take the cosine subclass when $J$-symmetry is imposed. At any fixed frequency this has exactly the seam Taylor term $u^r e^{il\theta}$, all remaining terms flat, by (S2)–(S3). On the negative collar use the ordinary smooth compact extension (C.9) with the same frequency scales and jets. There is no change to the smooth joining at the seam in the physical graph by (S3).

Here are the estimates, including the ones needed at finite angular regularity. On a sector as in (S1) the absolute value of one positive summand without $v_l$ is bounded by
$$
           C_r |u|^r \exp(-c_2\sqrt{|u|/\eta_l}) .            \tag{S6}
$$
In fact $T_l=e^{il\theta}(\rho/\rho_*)^{|l|}$ in this chart. The possible growth is at most
$\exp(|l|(c\sqrt{|u|}+C\exp(-c_0/\sqrt{|u|})))$,
absorbed by the damping factor upon decreasing the fixed sector radius and $c$. This can be done uniformly for $B\ge4$ and $0<\tau\le1$. For fixed $r$ we absorb $|U_*/u|^r$ into $C_r$. On any compact part of the open positive arm away from the seam, there are fixed complex charts with $U_*$ bounded away from zero in a small sector about the positive axis and $|T_l|\le C_0^{|l|}$. The damping there is at least $\exp(-c_3(1+|l|)^{B/2}/\sqrt\tau)$ up to the constants in the estimate. It controls this growth, also on the preselected translated cap in S2. There the fixed neighborhoods can be taken in translated coordinates since $x$ is large, $\rho$ bounded away from zero and $U_*$ large positive on the real cap. These estimates imply holomorphy and convergence on fixed smaller complex neighborhoods for each summand series. Supremum norms away from the seam tend to zero faster than any power of $\tau$ for amplitude bounded in $C^0$, with the integer $r$ and the geometry fixed.

On the real collar the $(i,q)$ mixed derivative of the summand without $v_l$ is bounded by
$$
                     C_{i,q,r}(1+|l|)^q\,\eta_l^{\,r-i}.       \tag{S7}
$$
For $u\ge\eta_l$ use Cauchy estimates with circle sizes $c'u$ in $u$ and $c'/(1+|l|)$ in $\theta$. On the latter disks, even where wider than (S1), the reference flat estimates remain valid by the fixed reference strip, and the pure Fourier factor is bounded. The damping controls the other factors as above. For $u<\eta_l$ first subtract $u^r e^{il\theta}$. The remainder on these disks is bounded by
$C_r u^r\exp(-c_4\sqrt{\eta_l/u})$.
Indeed the errors from $U_*/u$ and the power of $\rho/\rho_*$ are exponentially flat in $1/\sqrt u$ even after a polynomial factor of $1+|l|$, since here $1+|l|\le u^{-1/B}$. The remaining error uses $\zeta_*-1$. Cauchy estimates yield (S7), with the subtracted polynomial satisfying the same bound directly. Thus smooth inputs give smooth real graphs up to the seam by termwise differentiation. In the norms of C4 this proves exactly
$$
 \|\mathcal U_r^\tau v\|_{C_u^k C_\theta^{s+L}}
  \le C\tau^{r-k}\|v\|_{C^s},\qquad
         k<r,\quad B(r-k)>L+1,                               \tag{S8}
$$
with the extra $C^1$ away from the collar included for $k\ge1$. Conversely, for a previously fixed $\tau,B$ there is a finite loss independent of $s$ for every fixed $k,L$, namely input $C^{s+L+B\max(k-r,0)+2}$ suffices. These are the two extension bounds used in C4. For the complex seam norm, (S6) gives
$$
         \sup_{(S1)} |u|^{-2}|\mathcal U_r^\tau v|
                   \le C_r\tau^{r-2}\|v\|_{C^2}\qquad (r>2).
                                                                    \tag{S9}
$$
On previously fixed extensions this is continuous in $C^2$. The estimates are on the positive reference chart, before taking its physical graph parameter.

## S4. A rapidly decaying pulse in place of the compact annulus

Let $m=6,10,\ldots$. Use a real profile on $s>0$
$$
             \chi(s)=(a_0+a_2s^2)e^{-\sqrt s-1/\sqrt s}
$$
with the two moments of (P.1), integrated on $(0,\infty)$. They determine $a_0,a_2$ because the moment matrix is the positive definite Gram matrix of $1,s^2$ for the weight $s^{-m}e^{-\sqrt s-1/\sqrt s}$. The profile is holomorphic in the same sectors as $\zeta_*$ with rapid decay at both ends, including after fixed scaled differentiations.

For a real trigonometric polynomial $D(\theta)=\sum d_l e^{il\theta}$ take the positive reference scalar
$$
            P_\delta=\delta^{m-3}\chi(U_*/\delta)
                                           \sum_l d_l T_l .    \tag{S10}
$$
Use zero on the negative side. The pulse is flat at the seam. Its $C_u^k C_\theta^j$ norm is $O_j(\delta^{m-3-k})$ for fixed $k,j$. On (S1) the supremum of $|u|^{-2}|P_\delta|$ is $O(\delta^{m-5})$, and its complex bounds on the compact remainder decay faster than any power of $\delta$. Finitely many such columns with parameters on a bounded set are allowed.

**Pulse assertion.** With (S10) in the reference chart, the conclusion of Lemma P including (P.3) and (P.4) is unchanged. In (P.11) use the present $\chi$ on the half-line. This also holds for the varying baselines required for C4 and its nonsymmetric version.

We give the estimates for transferring P. For the current baseline use physical meridian variables and its flattened coordinates $(U,A)$ as in E. On its positive arm, the displacement per pulse amplitude has $u$ component flat and $a$ component equal to
$\delta^{m-3}\chi(u/\delta)D(\theta)$
up to a flat remainder. More precisely for every fixed integer $N$, on dyadic shells of radius $r$ near zero the error in either component, including the entire $u$ component, is at most
$$
 C_N\delta^{m-3} r^N
                     \min\{(r/\delta)^N,(\delta/r)^N\}          \tag{S11}
$$
in any required finite number of scaled meridian and unscaled angular derivatives. Indeed $U_*$, the original $u$ on the reference and the current physical $u$ differ by flat terms from (S2)–(S3), and $T_l-e^{il\theta}$ is flat for each of the finitely many modes. All arguments compared are positive and comparable. Use the mean-value formula in their logarithms together with rapid decay of the profile and its scaled derivatives. This proof uses only finitely many baseline bounds and persists under the indicated two parameter derivatives when the earlier chart varies. For the whole displacement rather than its error the bound is (S11) without the factor $r^N$.

In the flattened collar extend the positive-face displacement by multiplication by $\beta(A/U)$, where $\beta$ is smooth, one near zero and supported in $[0,1/2)$, using the face values at $u=U$. Add the reflected term. Outside a smaller collar join to a fixed smooth extension of the rapidly small displacements. This is the exact linear displacement of the faces at the baseline, including its tangential component. It is smooth and flat at the seam. Write
$$
     M_N(s)=\min(s^N,s^{-N}).
$$
The displacement $V$ is bounded on the shells by $C_N\delta^{m-3} M_N(r/\delta)$ and its first derivatives by $C_N\delta^{m-4}M_N(r/\delta)$, with all the fixed scaled derivative versions by increasing the initial $N$ as needed. All subsequent estimates can use any fixed $N$ in this decay factor. In particular each finite upper bound is uniform as $\delta\to0$ on the specified families.

### Energy and coefficient bounds

Use a complex amplitude $z_0$ in $|z_0|\le\epsilon_0\delta^{4-m}$ in the exterior pullback, as in P2. The principal changes remain small for the fixed outgoing inverse at small $\epsilon_0$. On a shell $r$ the changed form minus the baseline has coefficients, including their angular derivatives, bounded by $C_N M_N(r/\delta)$ in the collar, and the baseline field has $H^1$ size $O(r^2)$ there with the required angular derivatives by E. The sum of $r^2 M_N(r/\delta)$ over dyadic shells is $O(\delta^2)$ for $N>2$. Outside the collar the change is rapidly small. Thus the pulled-back field difference has global energy norm $O(\delta^2)$, also with fixed angular derivatives on a smaller collar by (E10) as in P2. The shell estimates are valid for every dyadic radius in this collar. In particular the difference is $O(\delta^2)$ on each such shell in fixed scaled $C^k$ norms. Indeed its zero-trace transverse $L^2$ bound on a scaled shell follows from the energy by angular-section Poincaré. The source in the scaled equation has size $O(r^2 M_N(r/\delta))$ in every needed scaled norm. The uniformly elliptic transverse estimates (E11) and their higher versions apply since all scaled coefficient derivatives are bounded and angular derivatives were estimated in energy. By Cauchy estimates, the material coefficient of order $j\ge1$ has energy and scaled shell bounds
$$
                       C(C'\delta^{m-4})^j\delta^2 .            \tag{S12}
$$
For the first two Eulerian coefficients these bounds persist by the explicit pullback correction of P2. For instance $V\cdot\nabla W$ is controlled on shell $r$ by $C_N\delta^{m-3}r M_N(r/\delta)$ in scaled norms, and the similar terms $V\cdot\nabla Y_1$ and $\nabla^2 W[V,V]$ have size bounded by $C\delta^{2m-6}$ with rapid decay in $r/\delta$ or its reciprocal. The scaled bounds sum for energy since the correction terms have that rapid decay.

There is one change to the proof of (P.7). The motion need not vanish anywhere on $0<r<c\delta$. Instead consider the **entire analytic pullback family** at transverse scale $\delta$ there. The scaled flattening differs from the scaled baseline flattening by $z_0 V/\delta$ with all scaled derivatives uniformly bounded, and this additional term is flat at zero. These statements follow from (S11) for the error and its bound without $r^N$ for the whole term. The scaled transverse Jacobian stays uniformly close to the identity for $\epsilon_0$ small. The tangential energies on the amplitude disk in this inner tube are $O(\delta^2)$ for the full pulled-back field, by the preceding bound and the same bound for the baseline. The proof of E applies in this scaled chart to the full family. In detail the scaled operator of (E1) has lower operator $\delta^2 L(\delta T)$ in physical scaled coordinates. The energy input with angular derivatives has already been obtained, and (E11) onward uses only transverse ellipticity and upper coefficient bounds. The extra smooth flattening term changes no physical wall or coordinate jet, and its uniform scaled bounds control all the remainders in (E14). The two face traces of the pulled-back total are exactly zero. Hence the extracted scaled coefficients are analytic on the disk with bounds $C\delta^2$. This argument also applies to the complex pullbacks since they have the same elliptic estimates after taking real parts.

Undo the radial scaling and $\log r=\log\delta+\log(r/\delta)$ and take the Cauchy coefficient at order $j$. For each free degree $l\le m$ we get the bound
$$
         C\delta^{2-l}(C'\delta^{m-4})^j (1+|\log\delta|)^{N_0}
                                                               \tag{S13}
$$
in each required finite angular norm. This gives all the small lower terms and all the Taylor tail estimates in P2. For the first two Eulerian coefficients, flatness of the displacement at the seam means that their edge series equal the differentiated physical ones for each fixed $\delta$. To see this, in the material expansion differentiate using the analytic parameter estimates of E. Every coordinate correction contains a factor of $V$ or its derivatives and is flat to arbitrary finite order by the bounds on the field derivatives on small annuli. There is therefore no extra term at any fixed order. At $l=m$ the terms of order at least two for $m>6$ are $O(\delta^{m-6}(1+|\log\delta|)^{N_0})$ on bounded parameter sets. The terms of order at least three for every $m$ are $O(\delta^{2m-10}(1+|\log\delta|)^{N_0})$ there.

### Linear and quadratic terms

The Green identity of P3 uses the Eulerian solutions, which still solve the baseline equation in the open collar. Their traces are obtained by differentiating the zero value at the displaced points of the fixed reference wall, namely
$$
 Y_1=-V\cdot\nabla W,\qquad
 Y_2=-V\cdot\nabla Y_1-\tfrac12\nabla^2 W[V,V].
$$
All gradients in this display are in the meridian variables. By (S11) these have the leading expressions of (P.6) with $F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta)$, up to terms negligible to every algebraic order of $\delta$ after integration against the finite singular test. In fact each error factor from (S11) affords an arbitrary power of $u$ times rapid decay in $u/\delta$ and its reciprocal. Differentiated fields have at worst fixed inverse powers of $u$ in any of the needed norms by (S12) and E. This proves the assertion by the change of variables $u=\delta s$. The singular test construction and the inner-cylinder constant term of P3 use just the unchanged edge jets and the expansions above. Lower and bulk errors tend to zero by (S12)–(S13). Hence (P.9) holds. Substituting (P.10) and using the two exact half-line moments gives the same linear term as in (P.3), since truncation at the outer collar radius costs $O(\delta^N)$ for every fixed $N$. The wall expansion errors are $O(\delta(1+|\log\delta|)^{N_1})$ by integrability against $|\chi(s)|$ with arbitrary fixed powers and log powers of $s$. Angular derivatives are handled by the same integrations by parts in the test as in P3.

At $m=6$ the scaled first coefficient $\delta^{-4}Y_1$ converges on every compact annular range to $c(\theta)D(\theta)\mathcal U(s,v)$ exactly as in P4. The uniform estimates needed there are (S12). The limiting real harmonic profile has finite energy and trace $-2s\chi(s)$ on one face and its reflection on the other. It exists and is unique by the strip argument of P4, since the trace and its logarithmic derivative decay rapidly at both ends, so the constant-in-angle lift has finite strip $H^1$ norm. For passage under the singular integral, (S12) gives
$$
            |(Y_1)_a|\le C\delta^4/u
$$
on the wall in the whole smaller collar, also in any fixed number of angular derivatives. The resulting term after $u=\delta s$ is dominated by $C s^{-8}|\chi(s)|$, integrable at both ends. The $W_{aa}$ term is $O(\delta^2)$ in that integral by (P.10). Thus the same real $\kappa$ formula (P.11) holds with this profile and the new $\chi$. In particular the quadratic term is a real multiple of $cD^2$ and has zero imaginary projection against $\bar c$.

The varying-baseline argument uses separate baseline and pulse parameters. For finite lists of previously fixed controls converging in the required smooth norms with two parameter derivatives, the shell estimates (S11)–(S13) hold also with those derivatives. In fact (S3) is linear in the controls and the inverse change to the baseline meridian parameter is uniformly smooth with the finitely many additional derivatives needed in (S11). Differentiation of the inverse change introduces only flat factors at the seam because the parameter change in $u$ is flat. Thus the differentiated form differences still have the shell weight. Differentiating the inverse equation as in P4 preserves the $O(\delta^2)$ energy bounds, and the parameter-differentiated chart estimates of E yield the same bounds after extraction. One may also use bounded complex variations of the scaled chart coefficients for the local estimates after taking these finite real derivatives. The Green formulas are used on real baselines, where the lower, bulk and rapidly small terms just estimated retain their bounds. Compactness on each scaled annulus with two parameter derivatives gives convergence with one derivative by uniqueness of the limit profile. The integrable bound $C s^{-8}|\chi(s)|$ persists for those derivatives. This proves (P.3)–(P.4) for (S10), including one derivative in the actual parameter. A fixed finite vector of amplitudes obeys the same proof on a complex polydisk after decreasing $\epsilon_0$, with quadratic term at $m=6$ obtained by using the combined trigonometric polynomial.

# Analytic positive arm in the two-sided all-order construction

## V1. Scope and reference charts

**Proposition V.** Theorem N can be achieved with the entire open positive arm real analytic and with no rotational open patch there. Its graph in the physical seam coordinate extends to a sector of the form (S1) of the analytic exterior chapter, with $|H|\le C|u|^2$ and hence satisfying the wall extension requirement of (NC1). Both conormal jets still agree to all orders on the same geometry. The strict end and neck regime of N is retained, so this change of regularity alone cannot overcome a remote obstruction on that geometry.

We detail the transfer, since two different wave problems, the chamber retuning and their angular tails must be preserved. Use S2–S4 of [edge-sector.md](../cr-edge-20261221/edge-sector.md) for the regularized analytic charts and the elementary flat and sector estimates there. We work **after** obtaining the smooth Theorem M at fixed positive $b,\eta$, using the small neighborhood and the final paragraph of M3. Constants may depend on this fixed pair. Use the scaled variables of F, with cylindrical radius $R_c$ and scaled axial coordinate $X$; thus the formulas of S use seam radius one. Rescaling back to physical units only changes constants.

The reference here is a rotational analytic approximation $\mathcal S$ of the original rotational F–M base wall, before its nonrotational perturbations. Approximate in every prescribed finite norm by the Gaussian construction of S2 preserving the first six jets. The defining function in the collar has fixed coefficients through six in the axial variable and a smooth remainder divided by $X^7$. All extensions can be rotational by averaging, and the Gaussian approximation commutes with rotations. The surface to use is the embedded copy in the original tube. We use small meridional displacements over this fixed surface, keeping $J$ and the seam. The four end patterns from F2 and their amplitudes will be treated separately.

On the positive arm use $E_X=\exp(-L/\sqrt X)$, $L\ge1$, in (S2), and its $R_*,U_*$ in place of $\rho_*,U_*$. Use the vector $\mathcal D=(-1,Y/R_*)/\sqrt2$ of (S3) in these coordinates, $Y=(y,z)/b$. Increasing the fixed $L$ gives arbitrarily good approximation to the ideal graph vector near the original compact central support, where the radius is bounded below. In the seam chart the displacement by a scalar $P$ changes $(u,a)$ by $(\ell P,(1+\ell)P)$ where $\ell=(R_c/R_*-1)/2$ is flat. On the negative side use the ordinary scalar displacement in the $a$ coordinate, supported inside the usual larger central collar, with all its Taylor coefficients in the signed $u$ coordinate identical to those of $P$. The positive and negative changes thus join smoothly. In the base approximation below one may also extend the vector smoothly to the negative side by using $E_{|X|}$ near the seam and a cutoff away from it. Only the jets must coincide.

The original end patterns can be chosen meridional, of the finite angular orders in F2, with compact support away from the poles in the positive arm of $A$. Choose analytic approximations of these vector patterns on that open arm, of the same angular orders, flat at the seam, and zero on the negative arm. They can be taken as a combination of the axial vector and the vector $(0,Y)$, with analytic scalar coefficients. To construct the coefficients start with the original smooth coefficients, vanishing near the poles and the seam. Divide by $E_X$ off zero and extend by zero. Approximate their smooth extensions by Gaussians and project to the required circular modes by rotation, then multiply back. All these operations preserve real analyticity on the open arm. The projection is the integral over a compact circle of entire functions evaluated at rotated points. Thus convergence is available in every prescribed fixed real norm. A further factor $(X-X_*)^2$ can be put in each final coefficient by first dividing by it on the support. Here $X_*$ is a fixed level in the straight tube away from the original end patches. The end controls then have zero value and first jet there. This will be used in V4.

For fixed parameters the bordered inverses, the four-control derivative and the local field bounds persist under these small changes. Indeed the displacements have smooth tubular extensions away from the seam, supported off the fixed interior moment tests and the enclosing sphere. Use exact quadrant pullbacks near the seam as in (S4), with separate parameterizations of the two rays in the chamber. To be explicit, in a quadrant for which the first varied wall is $(s+\xi_1(s),f_1(s))$ and the second $(f_2(s),s+\xi_2(s))$, the chart is
$$
    p=U+\xi_1(U)+f_2(V),\qquad q=V+\xi_2(V)+f_1(U) .
$$
Here $\xi_1,\xi_2$ are flat and angular parameters are understood. The maps preserve the azimuth and can be joined to the other displacement extensions in fixed charts as in S2. Their wall values coincide on overlaps. Pulling back the forms thus uses only first derivatives and obeys the F5 analytic inverse proof. In particular the retuned parameters now solve the exact same matrix equation at the new reference; small low-norm changes of data merely change its small root. The neighborhood is chosen around the old solution with room for all these perturbations. All uses of the E coefficient extraction apply to these parameterized walls by the last part of S2: the flat coordinate terms have zero jets, and in the differentiated expansion the finite polynomial substitutions are in the exact moving chart. On the chamber there are two separate trace lifts as in F1. This avoids any assumption of analytic dependence of inverse reparametrization of arbitrary smooth graphs in a finite norm. For real motions the graph jets of the physical wall in its own coordinate are precisely those of the reference plus the scalar jets. The end patterns have no jet there.

Rotation of the entire graph in F6 now means rotation of the scalar functions and the meridional end patterns over $\mathcal S$. All reference charts are equivariant. For real angular shifts this is exact covariance with the incident pair, interior tests and moment values rotated as in F6. On a complex strip of width $c/M$ for input angular bandwidth $M$, the input norms under rotation are bounded by $e^c$ times the real norms for rotation-invariant norms, up to fixed chart factors. One can take the suprema in the real norms also over all real rotations. Then apply the trigonometric maximum bound to the translated input in each chart derivative, including smooth charts at the poles. The continuation is a trigonometric polynomial in the shift. In the form inverse proof one requires small changes from each *real* rotated configuration in Lipschitz norm. These are $O(c)$ times the fixed low bound by the same polynomial estimate and Cauchy's estimate for the shift derivative. The rotated end amplitudes and patterns have bounded finite angular orders. No retuning on a complex-rotated $J$-even subspace is asserted. The pulled-back inverse with the prescribed rotations supplies the bounded continuation of the real field evaluations. Thus F6 and K4 still give their true Fourier tails, with polynomial costs in the high norms. In the quantitative K4 proof one can shrink the radius by a fixed inverse power of the high bounds in these charts as before.

## V2. Analytic realization of moment and jet tables

On $t>0$ use the weight $w(t)=\exp(-\sqrt t-1/\sqrt t)$ and the jet cutoff $\zeta_*(t)=\exp(-\sqrt t\exp(-1/\sqrt t))$ of S3. Replace each compact dual in K2 by a linear combination of
$$
                          w(t)t^{-j}(\log t)^k
$$
with $j,k$ from the same full finite list. The moment matrix is the positive definite weighted Gram matrix on $(0,\infty)$ by the same independence proof. Replace $\zeta$ by $\zeta_*$ for the positive jet profiles. They have the exact same Taylor jet and rapid decay at infinity. The finite-part computations in K2 extend to the half-line since the radial weight at infinity is exponentially decreasing and the cutoff at zero differs from one by a flat term. The dual corrections therefore have the same scaling and fixed log powers. On the positive side calculate the desired moments and labels of the signed $\dot h(s)=-P+U$ in K2 and impose these conditions by the half-line profiles, including the zero finite parts of the jet controls. On the negative side use the compact radial construction of K2 for the signed $\dot h(-s)=P+U$. The two moment prescriptions are independent once the signed jets are fixed.

Promote a positive profile $F(s)e^{il\theta}$ to the scalar over the entire positive reference arm
$$
                   F(U_*)T_l,\qquad
       T_l=\big((z+i\,\operatorname{sgn}(l)y)/(bR_*)\big)^{|l|},
                       \qquad T_0=1 .                             \tag{V.1}
$$
Use conjugate pairs to impose real even inputs. This is analytic even at the axis, and has the required seam jets. A jet profile of degree $j$ has real size $O(\delta^j(1+|\log\delta|)^C)$, and a profile for moment $j$ has size $O(\delta^{j-1}(1+|\log\delta|)^C)$. In the following estimates denote these powers before the log factor by $\delta^a$. Each fixed radial derivative costs $\delta^{-1}$ and angular or spatial differentiation of $T_l$ costs a fixed power of $1+|l|$ per derivative. These estimates hold with real graph norms on the positive collar and the rest of the reference surface, by the S3 estimates or directly by differentiation of the scaled profiles. Away from a fixed smaller seam collar there is an extra factor $C e^{-c/\sqrt\delta}$ after decreasing $c$, since $U_*$ has a positive minimum there. In particular real estimates in each fixed finite norm for a general smooth angular amplitude cost finitely many of its angular derivatives, by summing the Fourier coefficients with polynomial weights.

We give details on the physical graph speeds for K3. On the real collar the current coordinate of a reference point at $u$ is $s=u+\text{flat}$, using the current displacement and the end patterns. The derivative of its graph height at fixed $s$ equals $\dot a-h_s\dot u$ at the corresponding reference parameter. Thus the contribution of (V.1) is $F(s)e^{il\theta}$ plus a flat error, in the physical signed graph variable. For any fixed $J_0$ and finite derivatives in $s\partial_s,\partial_\theta$, the error on this collar is bounded by
$$
 C_{J_0}(1+|l|)^C\delta^a(1+|\log\delta|)^C
                          s^{J_0}(1+s/\delta)^{-J_0}.             \tag{V.2}
$$
Indeed $U_*,u,s$ have pairwise flat differences and are comparable, and the coefficient in the graph velocity is one plus a flat term. All differences have exponential flat bounds times finite background norms by the explicit chart and the end coefficients. On the real collar
$T_l=e^{il\theta}(R_c/R_*)^{|l|}$, and $|1-(R_c/R_*)^{|l|}|\le |l||1-R_c/R_*|$. The same polynomial losses suffice after the fixed differentiations. Use the mean-value formula on the logarithms of the comparable real arguments of the profiles and their rapid decay for $s>\delta$. This proves (V.2), including the polynomial jet part for $s<\delta$. The constants require only bounded finitely many derivatives of the current background. For large bounds $D$ the costs are polynomial in $D$ by the graph chain rules, since the coordinate derivative is bounded away from zero in the low neighborhood. On the negative arm the new direction may use the exact physical chart; flat reparametrization errors, if present, satisfy the same bound.

Consequently in K3 the additional error integrated against any fixed finite list of Laurent and log powers can be made $O(\delta^r)$ for every prescribed $r$ with a finite angular loss, by increasing $J_0$. Indeed split at $\delta$ and use (V.2) with $J_0$ larger than $r+n+3$ on both pieces. The extension of the model moments to the half-line adds only rapidly small tails at the outer cutoff. The absolute integrals of the discarded positive-order products stay $O(\delta^{1/2}(1+|\log\delta|)^C)$ times a finite angular norm by direct scaling of the profiles. The end change has size $O(\delta^2(1+|\log\delta|)^C)$ times that norm, by the Hadamard estimate (G.6) on this fixed geometry with the first derivative of the wall fields $O(s)$. The formula on these supports follows by the cutoff argument of K3, and the tails outside the collar cost arbitrary powers. The nonzero end pattern in the collar is itself flat, with every fixed angular derivative, so all its singular moment pairings are bounded times this same small end change. The $L^2$ face norm of the central differentiated trace costs $O(\delta^{1/2}(1+|\log\delta|)^C)$ as in G2 by the factor $s$ and profile scaling. Apply G2 in the collar, with the remaining smooth away-from-seam part controlled by the physical inverse. Thus (K.5) holds with a fixed finite angular loss on the controls. This costs only fixed powers of the angular bandwidth or strip-width inverse **before** selecting the radial exponent in M3. In K4 the same proof uses the shrinking test radius, with the error past it bounded by powers of $\delta/r_0$ and fixed polynomial factors; take the support scale sufficiently small as stipulated there. No growing log factor enters the principal equations.

## V3. The high pulse and complex convergence

The strong estimate (K.7) for the restricted high pulse follows from the same argument, differentiating (V.2) in angular charts as needed. In the high pulse of N3 the factors $\delta^a$ are now $\epsilon^a$ with $a\ge m-6$. The form derivative bound used for (K.7) needs only first spatial derivatives with a fixed angular loss. The jet terms continue to be genuine analytic labels of the graph.

Here are the changes needed on the complex disk (N.4). The estimates on radial profiles hold for angular amplitudes in the fixed high real-coordinate norms, also complexified, by absolute summation with polynomial losses in $1+|l|$. They do not require complex angular arguments. In a collar extend a face displacement in flattened coordinates with a cutoff in the other coordinate divided by $\epsilon$, identically one near zero, and symmetrically or separately on the other face. This gives the exact quadrant substitution on a smaller tube of radius $c\epsilon$ including the jet displacements. For $r\lesssim\epsilon$ the scaled derivative estimates in N3 are unchanged. On a dyadic shell $r\asymp 2^j\epsilon$ with $2^j$ large the displacement derivative bounds have an additional factor $C_N 2^{-Nj}$ for every fixed $N$ by the decay in the face parameter and the cutoff in the other coordinate. These bounds allow the scaled shell derivatives needed for the form estimates and tangential differentiation. Away from the collar use the fixed smooth extensions of exponentially small data. The energy norm of the original fields on such shells is $O((2^j\epsilon)^2)$ by the degree-two start, so summing with $N>3$ retains the $O(\epsilon^2)$ forcing estimate of N3. The changed end parameters in (N.4) are $O(\epsilon^2)$ by the same bordered inverse argument. Their small nonzero tails are flat at the seam, hence obey the uniform inner scaled bounds. All choices of physical extension for these energy estimates can be made in the same reference domain by keeping the given chart in the inner tube and using cutoffs elsewhere. The local extraction uses that exact inner chart. Thus the Cauchy and interpolation estimates in N3 hold including for real background variations in these fixed reference coordinates, with only fixed extra angular derivative requirements. This proves the real estimates of both iterations on the analytic profile family.

For convergence on the open positive arm choose sector and strip as in (S1) in the reference seam variable, slightly inside the margins of S2–S3. On the compact remainder choose finitely many small complex neighborhoods as in S3. The geometric parameters of these neighborhoods are fixed after the initial analytic approximation. On each update impose
$$
                             M\sqrt\delta\ll 1                     \tag{V.3}
$$
for the bandwidth $M$ of that update and its radial scale $\delta$. In M3 and the final correction of N5 choose $D_0>6$ in addition to all previous lower bounds. For the intermediate high pulse use $\delta=\epsilon$, choosing $\sigma<1/4$ in N4 in addition to the previous restriction. Then the largest bandwidth of the pulse list, even at the last update, is at most $\epsilon^{-\sigma}$ times a fixed power of $|\log\epsilon|$, so (V.3) holds.

For a mode in (V.1) on the seam sector the angular growth and the regularizing factor are bounded by
$$
                 \exp\left(C |l|\sqrt{|u|}\right)
$$
as in (S6). This is absorbed by the large-argument damping $\exp(-c\sqrt{|u|/\delta})$ of the scaled profile under (V.3). On the compact remainder the growth $C^{|l|}$ is likewise absorbed by $\exp(-c'/\sqrt\delta)$. In the sector with the norm $\sup|u|^{-2}|\,\cdot\,|$, the resulting bound per profile is
$$
                    C\delta^{a-2}(1+|\log\delta|)^C .              \tag{V.4}
$$
Indeed at small argument the weighted moment profiles decay faster than powers and the jet profiles have degree at least seven; powers of the log in the dual weights do not affect these properties. On the remainder the bound is exponentially small in $1/\sqrt\delta$ up to fixed powers. Use the sum of these complex bounds over the angular components, multiplying each by the corresponding absolute angular amplitude. Thus truncation by deleting angular modes is continuous for the resulting absolutely summable series. Smooth rotational charts also give real $C^K$ convergence of the angular truncations by integration by parts in the rotation variable, including at the poles.

The finite-grade iteration of M3 and the background increments of N4 have summable costs in this complex sum norm. For (V.4) the worst power is $\delta^{-3}$ and the number of modes grows polynomially in the current $N$. Include this fixed extra loss in choosing the induction exponent. At N4 the *total* high pulse is used only once in passing to N5. Its complex cost is $O(\epsilon^{m-8}(1+|\log\epsilon|)^C)$ since the pulse amplitudes have bounded $C^2$ norm and hence bounded sums of Fourier coefficients. This tends to zero. At each fixed new grade the initial background angular truncation in N4 converges in the same complex sum norm, since the preceding graph already has this absolute convergence. Its complex error need only tend to zero; the arbitrary inverse powers in (N.6) are required only on the real graphs. Thus each successive grade can be arranged to have arbitrarily small total complex change, with the tail of the infinite sequence summable there. The fixed end patterns with convergent parameters also have convergent complex changes on these charts.

The sum defines an analytic open positive arm in the stated reference coordinates. For the actual seam coordinate, the difference $s-u$ is a sum of the flat $\ell P$ and the end-pattern coordinate changes. It is exponentially flat in $1/\sqrt{|u|}$ on the sector by the explicit factors, with the first $u$ derivative so bounded on a smaller sector by Cauchy estimates. For $s$ inside a slightly narrower sector and angular strip, solve for $u$ on a disk of radius a small fixed fraction of $|s|$ by contraction, shrinking the seam radius. The angular strip can be reduced by a fixed factor so the disk remains in the original region. This gives a holomorphic inverse. The resulting graph has the required quadratic bound. In real parameters all graph jets remain the signed jets used in the physical solve.

## V4. Obtaining the initial finite-grade graph and excluding rotational patches

We detail the approximation order in using M3. Start from the exact smooth output of M including the two perturbed central graph arms and its four corrected end values. In this construction the central scalar displacements are confined to a small central chart and vanish to degree six. The end changes originally have disjoint support. Fix $L$ in V1 large enough once. In particular **do not** send the scale of the regularizing $E_X$ to zero with the accuracy of the Gaussian approximation. To represent the desired smooth positive central graph $h_{\rm tar}$ over the smooth rotational reference graph $h_0$, solve for the smooth scalar $P$ by
$$
            h_0(u)+(1+\ell(u))P(u,\theta)
                                =h_{\rm tar}(u+\ell(u)P(u,\theta),\theta).
$$
This has a unique small solution since the derivative of the left minus right in $P$ is close to one for small $\ell$, with bounded derivatives on the fixed patch. It is zero outside the support and flat relative to $h_{\rm tar}-h_0$ at zero. On the negative side use $h_{\rm tar}-h_0$ with the ordinary graph vector. These scalars join smoothly in the signed chart and vanish to order at least seven. This solves the small tangential discrepancy exactly before approximation, so finite accuracy needs no change of $L$.

Take a large starting index $N_{\rm in}$ in the last paragraph of M3. The analytic rotational reference and end patterns of V1 can approximate the originals to any inverse power accuracy in prescribed fixed finite real norms. For the scalar on the positive arm divide the just prescribed function by $X^7$ near the wall and extend the quotient smoothly across the seam and into ambient charts. Approximate by entire Gaussians, multiply back by $X^7$, and truncate in the rotation variable at bandwidth $\lfloor\sqrt{N_{\rm in}}\rfloor$. All real errors can be made smaller than any prescribed fixed inverse power of $N_{\rm in}$ in any prescribed fixed finite norm. Indeed use the smooth extensions from the original fixed surface and take the Gaussian width arbitrarily small, then restrict to the nearby rotational reference. The angular projections have uniformly bounded costs from a norm two angular derivatives higher by summing Fourier coefficients, while the tails of the original fixed smooth extensions beat all powers. This gives finite angular bandwidth in the real reference parameters without requiring a complex uniform approximation at the seam. Extend the approximating scalar into a small negative collar using the same ambient formula there, joining back to the target negative scalar by a fixed cutoff where both approximate the original signed scalar. For this take the ambient extension above to represent that signed scalar on both sides of the fixed collar. Truncate the negative scalar in the same manner. The physical graph jets match because the positive extra coordinate changes are flat. All low norms and the requisite fixed higher real norms of the surfaces and displacement charts stay bounded independently of $N_{\rm in}$. The analytic reference and end factors may be chosen with uniformly bounded fixed real norms **before** multiplying by the explicit flat factors, since the originals divided by these factors vanish near the seam for the end patterns. The seed scalar approximants have just the finite angular modes and are analytic on each compact positive chart.

At the tube level $X=X_*$ impose additionally a small nonzero witness for angular dependence. Add on the positive arm the real analytic scalar
$$
                      t E_X\, z/b,\qquad t=N_{\rm in}^{-P},
$$
zero on the negative arm, with $P$ an arbitrarily large fixed integer. This is even under $J$ and flat at the seam. At $\theta=\pi/2$ its value is zero and its angular derivative is $-t E_X R_c$. The reference is rotational and arbitrarily close in $C^2$ to a straight cylinder near this level. The vector $\mathcal D$ has strictly positive radial component there, so at fixed physical axial coordinate the resulting radial graph has an angular derivative bounded below in magnitude by $c t$ at that point. In detail the radial change at fixed axial coordinate is given by the radial component minus the local radius slope times the axial component of the displacement vector. The original slope is zero and on the approximants arbitrarily small. Both the seed approximation errors on the tube and their first derivatives are chosen $o(t)$ since the old central control was zero there. The end patterns have zero first jets at this reference latitude. Their values and derivatives cost $o(t)$ also after the small point shift, by the factor in V1 and their bounded second derivatives.

With the seed graph retuned and the actual fields recomputed, all starting residuals through twelve have size $O(t)$ by the fixed-neighborhood energy and extraction estimates and continuity of the exact end correction. All constants for the real iterations and rotation strips are uniform here: the reference families, scalar and end patterns have bounded required real norms, the fixed regularizing parameter $L$ gives uniform bounds for the elementary factors on the real surface away from the seam, and the inverses and low pivots are strictly inside their neighborhoods by the smooth M solution. In particular $\min U_*>0$ off a fixed collar uniformly for the real approximating family. This minimum is needed only on the compact part of the positive arm. For complex convergence one may fix the complex neighborhoods **after** choosing the sufficiently accurate analytic seed. Any finite number of initial modes and updates is analytic on sufficiently small neighborhoods, and the summability estimates of V3 apply to all later modes.

Now use the quantitative proof of M3 at grade twelve, taking $P$ above the fixed threshold for its iteration and all seed approximations more accurate than $t$. The proof requires only the chosen fixed inverse-power bound to run the iteration, as seen directly from (J.19). The additional finite angular losses of V2 are included when choosing the radial exponent. On the tube witness the sum of the direct positive profile changes in $C^1$ is $o(t)$ by their exponential real damping there, even allowing the polynomial control costs. The retuned end parameters remain bounded and the corresponding end patterns keep their zero first jets. Hence the witness persists. Keep this particular seed and analytic positive representation fixed for the extension steps. The complex sums now converge by V3 and the perturbations at subsequent grades can be taken summably small also in $C^1$ relative to the strict witness.

The smooth limit from N5 has a connected analytic open positive arm. If a rotation field were tangent on an open patch, analytic continuation would give tangency on that entire arm. As in S, writing a Euclidean infinitesimal motion as $(\alpha+w\cdot Y,\beta-Xw+K Y)$ with $K$ skew, tangency and its axial derivative at the seam use $R_c=1+X+O(X^3)$ and vanishing angular variation there. They give $\alpha=0,\ \beta=w$ and $-w\cdot n=w\cdot n$ for every unit $n$ in the transverse plane. Only rotation about the axis remains, excluded by the witness. The same property holds on the reflected arm. The physical and all-order conclusions of N5 therefore hold with the analytic and nonrotational properties stated in V1.


### Supplement for the collar transfer

## N1. Fixed problems, signs and the pressure residual

All volume norms in the exterior are taken in a fixed large truncation when needed. The following details also apply when there are finitely many separate smooth closed Dirichlet components in the room, as a temporary intermediate step.

We recall the boundary estimates used here and give their proofs below in G2. With $T$ the exterior outgoing Dirichlet to Neumann operator on the whole $\partial E$ in the direction into $E$, an outgoing field $W$ with trace $\tilde f$ (zero extension of $f$ to the other face) has
$$
 \|W\|_{L^2(E\cap B_R)}\le K_R\|f\|_2,\qquad
 \Re\langle\tilde f,T\tilde f\rangle
      \le -\|\nabla W\|_{L^2(E\cap B_R)}^2+K_R^2\|f\|_2^2.           \tag{N4}
$$
Initially $\tilde f\in H^{1/2}(\partial E)$. For the first estimate solve the zero-trace exterior outgoing problem with arbitrary $L^2$ volume source supported in the truncation. Green's bilinear identity and symmetry on the sphere give the estimate by the $L^2$ normal derivative bound from G2. The real part estimate is integration of the energy identity, since the real part of the outer sphere map is nonpositive. Local $H^2$ up to the right edge gives $q\in L^2$. The far-field map is bounded from the $L^2$ boundary norm to the uniform norm by (N4), interior estimates on a surrounding sphere and outgoing Green representation. The map for both faces together is injective in the $L^2$ extension. Indeed approximating solutions converge in local $L^2$ up to the boundary by the first estimate, and smoothly on compact interior sets. Green representation outside a sphere passes to the limit. Zero far field gives zero solution by Rellich and continuation. Pairing the approximants with compactly supported smooth tests vanishing on the boundary, whose normal derivative on either open face is an arbitrary compactly supported smooth function there, gives zero limiting data by Green's identity. This proves injectivity, including for merely $L^2$ data.

In the room use the Hermitian form
$$
   b(w,u)=\int(\nabla\bar w\cdot\nabla u-\bar w u).
$$
It acts on tests zero on the buried wall. The bounded Robin trace perturbation of this form is Fredholm of index zero by compact trace into $L^2$ and the coercive shift by twice the mass. Homogeneous solutions have zero trace on $\Sigma$ by the imaginary part and then zero normal derivative there, hence vanish by Cauchy uniqueness. This proves solvability. The same imaginary part gives $\Phi=\sum_j\langle t_j,Ht_j\rangle$. Every Dirichlet mode at one has a nontrivial normal trace on the open face unless it is zero, by the same Cauchy argument. If both $g_j$ are in the real trace space, combine the two real modes with those normal derivatives as real and imaginary parts, and join to $Z$ on $\Sigma$. Values and same-direction normal derivatives agree. This is an $H^1_{\rm loc}$ solution on the entire exterior of $A$ with zero wall trace and the original outgoing scattered field. The seam is on the physical boundary and no interior source is introduced. By uniqueness and reflection through $M$ the far fields agree. Conversely equality implies, by Rellich, equality of the two physical totals on $E$, where the common total has zero trace on both faces and is $Z$. Restriction to the room gives two real modes with the indicated pressures. This proves the assertion about $d$, independent of weight. It also proves the zero interpretation of $\Phi$ by uniqueness of the two auxiliary problems.



## G2. Boundary estimates used in the proof

Here are details of the analytic inputs, including the edge. All volume estimates in an unbounded domain are local up to its boundary on a prescribed large ball. One can use a larger concentric truncation enclosing all forcing and all cutoffs.

**Exterior solution operators.** The homogeneous Dirichlet outgoing problem on \(E\) or \(G_A\) has a bounded \(H^1\) solution operator for compactly supported \(L^2\) forcing and prescribed \(H^{1/2}\) boundary trace. To see this, truncate on a sphere of radius \(D\) strictly outside these sets of data. The outgoing Dirichlet to Neumann map on the sphere has multipliers \(h_\ell^{(1)\prime}(D)/h_\ell^{(1)}(D)\) in spherical harmonics. Their imaginary parts are strictly positive by the Bessel Wronskian, their real parts are nonpositive, and their moduli are bounded by \(1+(\ell+1)/D\). Indeed
\[
 |h_\ell^{(1)}(r)|^2=r^{-2}\sum_{j=0}^\ell
 \frac{(\ell+j)!(2j)!}{(\ell-j)!(j!)^2(2r)^{2j}} .
\]
For instance insert the finite radial polynomial expression for \(r h_\ell^{(1)}\) into \(u''+(1-\ell(\ell+1)/r^2)u=0\). Its squared modulus is a polynomial in \(1/r\) with constant term 1 and zero odd powers, since up to a constant phase and \(e^{ir}\) the polynomial is in \(i/r\) with real coefficients. It satisfies \(m'''+4(1-\ell(\ell+1)/r^2)m'+4\ell(\ell+1)m/r^3=0\), giving the displayed coefficients by recursion. Differentiate the log modulus and use the Wronskian to obtain the bounds.

Thus the truncated form with the sphere map subtracted is bounded on \(H^1\) and coercive after adding \(2\|u\|_2^2\). Lift boundary data, use compactness into \(L^2\), and use the imaginary part in the homogeneous problem to kill every sphere coefficient. The outgoing spherical continuation then vanishes and interior uniqueness gives zero. This proves invertibility and the stated estimate. The continuation used here is the standard outgoing expansion with radial factors \(h_\ell^{(1)}(r)/h_\ell^{(1)}(D)\). Convergence in \(H^1\) on bounded exterior annuli follows for \(H^{1/2}\) data by the integrated energy identity mode by mode, using the sign of the outer radial real part, the above derivative bound at \(D\) and the modulus bound \(D/r\). The outgoing condition and far field follow by Green representation on the sphere, first for finite sums and then by continuity of the layer integrals against the two sphere traces. In particular the kernel remains trivial when only the far field vanishes for an outgoing homogeneous solution outside a ball, by testing each outgoing mode at infinity. The incoming problem is obtained by conjugation. Total fields with the specified plane wave are obtained by solving for the scattered part. All uses of uniqueness from an open set below are for the constant coefficient Helmholtz equation on a connected open set, by analyticity in its interior.

**Right dihedron regularity.** On \(Q\) and \(E\), an \(H^1\) weak solution with \(L^2\) right side and zero Dirichlet trace is \(H^2\) locally up to the boundary, with norm bounded by a constant times the \(L^2\) right side plus the \(H^1\) norm on a larger neighborhood. Near the edge take normal distance coordinates to a smooth extension of the first face. The principal matrix in divergence form is block diagonal between normal and tangential variables, with a smooth positive density. The other face is a graph in one tangential variable over the normal distance and edge parameter. Its derivative in the normal distance vanishes at zero by orthogonality. Reflect evenly the two matrix blocks and density and oddly the solution and forcing through the Dirichlet face. The reflected graph is \(C^{1,1}\), and the coefficients become Lipschitz and uniformly elliptic. The equation holds weakly by testing the original equation against the reflected difference. A homogeneous Neumann condition on the second face would also reflect into a homogeneous Neumann condition by this same weak argument.

For clarity, the resulting local estimate on a flattened half patch follows by testing against \(-D_{-h}(\eta^2 D_h u)\) in either tangential direction, with \(D_h\) the difference quotient and \(\eta\) an interior patch cutoff allowed to reach the flat face. This test preserves zero Dirichlet trace and is admissible also for the homogeneous natural condition. The principal term bounds \(\|\eta\nabla D_h u\|_2^2\) from below up to an ellipticity factor. Terms from differentiating coefficients and the cutoff are bounded by \(K\|u\|_{H^1}(\|\eta\nabla D_hu\|_2+\|u\|_{H^1})\) by the Lipschitz bounds. The forcing term is bounded by the same expression with the first factor \(\|u\|_{H^1}\) replaced by its \(L^2\) forcing norm, since the difference quotient of the product is controlled by its first derivative. Absorb and pass to weak limits. Uniform ellipticity then recovers the second normal derivative in \(L^2\) from the equation. This works after \(C^{1,1}\) flattening, since that leaves coefficients Lipschitz. Smooth faces away from the edge require no reflection. In particular \(Z\) is \(H^2\) up to these faces on bounded sets, and \(q\in L^2(\Sigma)\).


## Z1. Auxiliary ingredients for varying clusters in the internal ball setting

We record details of the argument used repeatedly below. On a fixed circle isolating the two levels the Dirichlet resolvent from the dual energy space to $H^1_0$ has a uniform bound from the spectral ratio $(1+\lambda)/|\lambda-z|$. Under the control diffeomorphisms, pulled-back mass and energy forms have uniform bounds for two derivatives, by their first-spatial-derivative formulas on fixed supports. Thus a common small parameter ball suffices by Neumann series. Contour projection with the mass operator transports the frames, with uniform derivatives through order two after mass orthonormalization by inverse square root. In the differential of the two-by-two restricted energy matrix minus identity, the frame terms are paired with energy minus mass on a cluster tending to one, hence tend to zero. The form derivatives converge by strong energy convergence, giving the invertible limiting Hadamard matrix of O8. Iterating subtraction of the residual multiplied by the inverse initial derivative is a contraction with norm below $1/2$ on a sufficiently small ball of fixed radius with center drift tending to zero. Thus there are zeros tending to the origin. 

The selected three directions persist by local smooth convergence. Make the wall flat on small disks near these points if necessary. Removing the tangent-plane error of a smooth graph on disks of radius $\delta$ by a cutoff costs $O(\delta^2)$ in height and $O(\delta)$ in first derivatives with bounded second derivatives. Retune by the same three controls away from those disks. The normal derivatives still converge uniformly there. Indeed the transported eigenfunctions have bounded local $H^2$ norms by uniform $C^{1,1}$ charts, hence bounded $C^{0,1/2}$ norms. In flattened divergence form the coefficients are uniformly Lipschitz. Boundary $C^{1,\gamma}$ estimates for any fixed $0<\gamma<1/2$ on smaller charts give precompact first derivatives, and the energy limit identifies them. Equivalently one may apply local Dirichlet $W^{2,4}$ estimates in these charts with bounded first order coefficients, using $H^2$ first to put gradients in $L^4$. Such estimates follow on small patches by freezing the continuous principal coefficients, using the constant half-space Dirichlet estimate and absorbing the small second-order perturbation. We can ensure flat disks around three centers $y_l$ with the stated strict cone property, spectral controls clear of all the disks, and the complete doublet restored. Freeze this smooth domain $\Omega$, its orthonormal real basis $u_1,u_2$ and the controls. Write
$$
       \beta=(\partial_\nu u_1,\partial_\nu u_2),\qquad
                         p_l=-\beta(y_l),\quad l=1,2,3.
$$
In particular $\Omega$ is a topological ball with connected smooth boundary.

## Z2. A fixed collar and boundary controllability

Inside $Q^0$ take a thin **fixed** layer $S$ covering the entire exposed face, extending to and retaining the original right-angle seam. The layer is separated from $\bar\Omega$. Use a smooth inward collar of $\bar\Sigma$, with transverse parameter $v\ge0$ and boundary starting at $v=0$. It can be chosen so that the fibers from the seam run along the original buried face. In the smooth quadrant chart take the exact coordinate fibers there and extend the transverse vector field by the inward normal away from the edge. The flow gives this collar by compactness, transversality and the local model.

Take $0<v<h$ and round the corner of the inner end with the old buried arm away from $v=0$, on scale $h$, retaining the whole layer through $h/2$. In the collar coordinates the bend can be chosen monotone as a section joining the vertical side and inner end with constant tangents near the ends. Thus fibers run through intervals. Choose $h$ small enough that the first Dirichlet level exceeds $3$, by integrating along fibers from the zero face. Make a small interior patch of the inner end flat by a local change away from all other boundaries, retaining the gap, product topology and coverage to depth $h/3$. Denote a smaller open flat patch by $U$. All this is at fixed positive distance from $\bar\Omega$ and the layer will not change in a neighborhood of the exposed face. The buried boundary of $S$ is a disk.

The region between $S$ and $\Omega$ inside $D$ is connected. For the layer alone this follows by detouring over its connected inner boundary inside $D$, since its ends reach $\partial D$ only along the rim of that inner disk. The same detour works around the separated interior ball. More explicitly, an interior path can be chosen transverse to the smooth inner boundary pieces it meets, away from the seam, and each excursion replaced by a path close to a compact arc on the connected face, on the desired side. Each of these detours can avoid the other body. The same argument lets us reserve a small patch and neighborhood at the spectral controls.

Define $T_S f$ to be the outward normal derivative on $\Sigma$ of the solution of $(\Delta+1)w=0$ in $S$ with Dirichlet values $f$ supported on $U$ and zero elsewhere. For **every nonempty open subdisk** $U'\Subset U$,
$$
       \overline{T_S(C^\infty_c(U';\mathbb R))}^{\,L^2(\Sigma)}
                                = L^2(\Sigma;\mathbb R).            \tag{Z3}
$$
The proof does not require continuation of the target through this layer. Approximate an orthogonal test $v\in L^2(\Sigma)$ by smooth compactly supported data on the open face. Solve the homogeneous Dirichlet extension problem from these approximants, with zero trace elsewhere.

The solutions converge in $L^2(S)$ by transposition against the Dirichlet volume inverse. This inverse maps $L^2$ to $H^2$ by the gap and the right-angle estimate G2, hence its normal trace is bounded in $L^2$. The convergence of the extensions is smooth up to compact subsets of $U$ by local homogeneous estimates (also by odd reflection there). By Green's identity the normal derivative of the limit is zero on $U'$, with zero Dirichlet values there. Cauchy uniqueness forces a zero limit on $S$. Green's identity with zero-value tests realizing arbitrary smooth compactly supported normal derivatives on the open face $\Sigma$ gives $v=0$. This proves (Z3).

This argument gives a real kernel $K_S(\cdot,z)$ of $T_S$ that is smooth in $z$ on $U$ with values in $L^2(\Sigma)$. Indeed the transposed map takes $L^2(\Sigma)$ to functions bounded with every derivative on compact subsets of $U$. Use Riesz representation of evaluation, with derivative estimates and Taylor remainders to verify norm smoothness. Throughout the argument the estimate at a right edge can be obtained by flattening a face by normal coordinates and reflecting its zero Dirichlet solution oddly across that face. Normal-tangential principal coefficients vanish there and the reflected coefficients are Lipschitz. Orthogonality makes the other face $C^{1,1}$ after reflection. The local Dirichlet $H^2$ estimate on this smoothness class follows by testing tangential difference quotients in flattened charts and solving for the remaining second derivative. Thus none of the remote-kernel arguments requires smoothness at the edge beyond the hypotheses.

## Z3. A one-patch version of the positive port construction

This and the next two sections rederive the needed small-window mechanism of R848 (R2476, Appendix IV) for the crossing geometry. In place of a preassigned continued collar trace use (Z3). At stage $j$ take a subdisk $U_j\Subset U$ of radius tending to zero. Choose a real pair $f$ supported smoothly in it with $\|T_S f-g\|_2<1/j$, acting componentwise. All magnitudes and derivatives of $f$ may depend on $j$. There are smooth positive weights $w_l$ on a compact disk in $U_j$ containing its support with $\sum_l p_l w_l=f$ there.

Use a fixed real right inverse of the two-by-three matrix of the $p_l$, adding a sufficiently large positive multiple of a strictly positive kernel vector. By quadrature and norm continuity, choose finitely many distinct pairs of sites $(Y_i,Z_i)$ on the three flat reservoir disks and on the receiving subdisk respectively, with all sites distinct on each side, and weights $b_i>0$ such that
$$
 \left\|g-\sum_i b_i[-\beta(Y_i)] K_S(\cdot,Z_i)\right\|_2<2/j .     \tag{Z4}
$$
Indeed at each quadrature node use three sites arbitrarily near that node with weights equal to its positive area weight times $w_l$. Place their partner sites arbitrarily near the corresponding $y_l$. For this finite step the large total mass is fixed before the displacements are chosen.

We specify a routing that will permit the entire family to have genus zero. There is a smooth embedded product of a closed two-disk with a closed interval, between a disk patch of $\partial\Omega$ containing the entry sites and a disk patch within the flat part of the inner wall of $S$ containing the receiving sites. Its interior is in the intervening region, away from the controls, plane and seam. To construct it, enclose the three small entry patches in a larger disk in the reservoir boundary disjoint from the control patch. Such a disk is obtained by joining the three patches by a simple tree on the sphere, avoiding the control disk, and taking a narrow smooth neighborhood. Push off the disk along a short normal collar, then shrink the parameter disk smoothly to a small one in this collar. More precisely in collar levels use embeddings of the parameter disk in the original disk that start at identity, then become contraction in a fixed disk parametrization. At the other end do the same. Join the two small ends along a smooth simple interior arc normal near both ends. This arc exists by connectedness and polygonal perturbation off the collar parts, which can be chosen short after the arc has been selected. A sufficiently thin normal tube along the arc and a smooth choice of disk frames join the ends. One can pass from the contracted charts to round disks by interpolation on still shorter collars, since rescaled very small disks are close in $C^1$ to their invertible linear charts and those can be joined to round ones with consistent orientation. This constructs the product, with normal straight end coordinates near the flat patches.

Arrange small parameter disks centered on a common diameter, in any chosen order, so that their ends at time zero and one are centered at the specified $Y_i,Z_i$. This is obtained by changing the product parametrization through a path of disk diffeomorphisms constant near both ends. To see this, move a finite configuration by interior bump flows, one point at a time on arcs missing all stationary points, via auxiliary locations if necessary. At each site a flow linear near the site can prescribe any positive-determinant correction of the frame by following a matrix path from identity. After that the required local change to make the end parametrization an exact isometry in the flat site chart is identity to first order there. A cutoff interpolation on sufficiently small disks gives a diffeomorphism isotopic to identity. The end patch outside the flat sites only needs a normal collar. Use one common small parameter radius $\eta$ and straight round ends in physical space. The resulting separate smooth tubes have fixed product charts prior to shrinking their sections.

Let $B_\eta$ denote $S$ with those tubes attached through the receiving disks, still closed at the reservoir ends. Corners away from the seam in this intermediate step need only be Lipschitz. Its first Dirichlet eigenvalue is greater than two for small $\eta$, by compactness. Indeed normalized zero extensions bounded in $H^1$ converge subsequentially strongly in $L^2$ in a fixed ball. Vanishing added volume implies a limit supported on $\bar S$, hence in $H^1_0(S)$ by the Lipschitz boundary. Use the Rayleigh bound. Let $K_{B,i}$ denote the conormal on $\Sigma$ for Dirichlet input a unit point at the flat sealed center $Y_i$. It is the value there of a kernel smooth in the input variable with values in $L^2(\Sigma)$. This follows for this Lipschitz body by the same transposition argument as in Z2 using **local** edge and smooth estimates near the closed face and the inlet. In detail the inverse of the volume problem is bounded into energy, and the local $H^2$ estimates applied with cutoffs bound its conormal near these observation sets. Data mollified at the inlet give smooth convergence off the input on smooth patches and convergence in energy away from it by a local cutoff and the weak equation. For the point distribution itself, subtract the singularity with a cutoff of the flat half-space Poisson kernel of $-\Delta+1$. In the interior where the cutoff equals one its residual for $-\Delta-1$ is twice this kernel up to sign. The kernel is $O(r^{-2})$, hence locally in $L^{6/5}$, and its mollifications in the boundary variables converge in that space. The remaining residual from cutoff derivatives converges smoothly. The Dirichlet volume inverse is bounded from $H^{-1}$ to energy, proving the asserted convergence away from the point. The nontrivial limit is nonnegative by the ground-state bound applied to negative parts for nonnegative approximants. The local singularity cannot be canceled by an energy correction since the Poisson singularity is not in $L^2$. Interior strong positivity follows.

Write $d_l$ for its nonnegative traces on the receiving mouths, $m_i=\sum_l\int d_l>0$. We have, at this fixed layout,
$$
                    K_{B,i}/m_i \to K_S(\cdot,Z_i)
                               \quad\text{in }L^2(\Sigma).          \tag{Z5}
$$
Here $m_i$ can be as small as the geometry requires. At a passive mouth $l\ne i$ balance the conormals of $S$ and the tube, testing against $d_l$. The passive tube form is nonnegative by transverse Poincaré with side trace zero, since the product is smoothly embedded with fixed metric bounds. On $S$ the diagonal form with input $d_l$ controls the whole $H^1$ norm squared of its extension by the same fiber bound from the zero face used in Z2 (take the layer that thin). Its lower bound is $c\eta^{-1}\|d_l\|_2^2$ by the $H^1$ trace into $L^4$ on the fixed layer and the disk area. Traces extended by zero off a mouth are legitimate, by localization of the trace on $S$. The other mouths give a cross term bounded in modulus by $C m_i\|d_l\|_1$ by smoothness of the off-diagonal kernels on separated flat patches, which follows by the local estimates just used. Hence $\int d_l\le C\eta^3 m_i$. The restriction to $S$ has exactly the mouth inputs. Norm continuity of its kernel and concentration of normalized mass now prove (Z5). Choose $\eta$ small enough for error below $1/j$ on replacing all $K_S$ in (Z4) by these normalized kernels, with the indicated weights. Also require added volume below $1/j$ and the further small section bound in Z5 below. Freeze $\eta$ and the resulting positive masses.

## Z4. Small windows with the cluster removed

At each entry open a round disk of radius $a_i=\epsilon r_i$ between reservoir and tube. For now the remainder of the common cut is a closed zero-thickness Dirichlet screen. The multipliers $r_i>0$ will be fixed at this layout before $\epsilon$ is sent to zero. Call the connected intermediate room $W$. Its Dirichlet spaces converge to the separated sum on $\Omega,B_\eta$. In fact bounded zero extensions have weak limits with zero trace on each screen away from its center, thus zero trace almost everywhere on the cut on either side. Elsewhere the zero-boundary condition passes by the unchanged local Lipschitz charts. Conversely smooth compactly supported functions in either summand supply recovery. This proves spectral and frame convergence by min-max and compactness as in Z1. For the non-Lipschitz screen itself use the closure definition of $H^1_0(W)$. Near a smooth rim curve the trace description is justified by deleting its neighborhood with logarithmic radial cutoffs with Dirichlet energy tending to zero, initially truncating the function to be bounded. Away from these curves it is just the two flat trace conditions on the cut, or ordinary Sobolev matching on the open disk. In particular traces of members on the windows belong to the spaces of $H^{1/2}$ functions zero extended from these disks, and arbitrary such traces may be tested by simultaneous lifts on both sides. Equivalently approximate the zero-extended disk functions by inward dilation and mollification.

The control argument of Z1 again restores the full doublet at one, with parameters tending to zero. Write $\Omega_t$ for this retuned reservoir. For a normalized eigenfunction $\phi$ from the converging frame let $a$ be the projection of $\phi|_{\Omega_t}$ on the **two-dimensional cluster of the isolated reservoir** $\Omega_t$ near one. With $\gamma$ the common window trace extended by zero, the exact interface equation is
$$
 (\Lambda_{\Omega_t}^{\perp}+\Lambda_{B_\eta})\gamma
                        =-\partial_\nu a\quad\text{on the windows}.  \tag{Z6}
$$
Both normals are outward from their own parts. The first operator returns the conormal of the extension orthogonal to the reservoir cluster with interior residual in that cluster. Such an extension is unique by the complementary Dirichlet gap. It is precisely $\phi-a$ on that side. The other operator is the usual nonresonant one. This derives (Z6) also when the isolated room is resonant.

On the flat entry patches this sum compressed to the windows is the direct sum of the compressed plane multipliers $2|D|$ plus a jointly $L^2$-bounded remainder uniform in $\epsilon,t$ for the fixed layout. To verify it, start with the negative-energy Poisson extension. In a half-space its Fourier solution is $e^{-v\sqrt{1+|\xi|^2}}\widehat\gamma$, with $v$ inward distance. It maps $L^2$ to $L^2$ on the volume and has boundary multiplier differing from $|D|$ by a bounded one. Cut off in protected flat charts, using smaller concentric patches for the data. Errors of localization are bounded into $L^2$ of the volume by off-diagonal smoothness, directly from the decaying Fourier formula by integration by parts, and the volume correction has $L^2$ conormals on all the window patches by the fixed local $H^2$ estimates. From this extension subtract the selected spectral projection on the reservoir side, then add the complementary volume inverse of $-\Delta-1$ applied to twice the projected-off extension. On the other side use the full inverse. These operations change the conormals by bounded $L^2$ operators by the gaps and the same local estimates. The change of $t$ is supported away from all entries.

The compression of $2|D|$ on the unit plane disk with zero extension has bounded inverse on $L^2$, by the fractional difference form integrated against points outside twice the disk. Put $c_*=\langle 1,(2|D|_{\rm disk})^{-1}1\rangle>0$. Scaling its inverse to radius $a_i$ costs $O(a_i)$ in $L^2$. Thus the bounded remainder in (Z6) is absorbed, and $\|\gamma\|_2=O(\epsilon^2)$ since the right hand side has norm $O(\epsilon)$. Rescale $\gamma(Y_i+a_i v)=a_i G_i(v)$. The remainder in the equation for $G_i$ is $O(\epsilon)$ in unit-disk $L^2$ because all $r_i$ are fixed and positive. The conormal of $a$ converges smoothly on the patches by the cluster convergence and local boundary estimates. Therefore for frame component $k$,
$$
 \epsilon^{-3}\int_{i}\gamma\to-c_*r_i^3\beta_k(Y_i),
                \qquad \|\gamma\|_1=O(\epsilon^3).
$$
The remote $L^2(\Sigma)$ kernel is smooth in the entry variable. Applying it on $B_\eta$ gives convergence of the pair of modal conormals divided by $\epsilon^3$ to $\sum_i c_*r_i^3[-\beta(Y_i)]K_{B,i}$. Set
$$
                    r_i^3=b_i/(c_*m_i).
$$
Now choose $\epsilon=\epsilon_j$ sufficiently small for an additional error below $1/j$, for strictly embedded windows well inside the entry disks, and for control parameters and energy frame errors relative to the original reservoir below $1/j$. We may require $\epsilon_j<1/j$. Put $\alpha_j=\epsilon_j^3$.

## Z5. Removing the screens and all the handles

We detail this step because keeping a growing number of handles would not yield the claimed fixed topology. All limits in this paragraph are taken with the finite layout, tubes and windows fixed. Use product coordinate $\tau$ from 0 at the reservoir to 1 at the layer, exactly physical distance near the entry disks. First decrease each entry radius to $a_i-\delta$ and keep that section on $0\le\tau\le\delta$, stepping out to the full tube radius $\eta$ thereafter. Take interiors at step edges, with the ordinary smaller open disk continuing through the interface. The result has positive material in place of every residual screen, with piecewise smooth Lipschitz walls. It is a subdomain of the screened room and contains every compact subset eventually. Dirichlet convergence follows by the closure definition and compact tests. Restore the two-by-two system at each stage by Z1. More precisely before retuning one uses these convergence arguments with the previous controls frozen, then applies small additional changes on the same remote patch. The differential stays uniformly invertible, since in the initial window limit it tends to the reservoir differential and all subsequent changes can be as small as desired in their effect on that matrix.

Next add a thin **fluid** strip in every section covering the line segment from the first center to the last. Use in the small section width $\kappa$, in the large section width $2\kappa$, much smaller than every disk radius. Thus in each region the joint section is one disk topologically, the closure of the smaller inside the larger. Indeed the sections along the diameter have positive transverse interval lengths between the two extremities and piecewise smooth upper and lower boundaries with only transverse corners. Round these two-dimensional corners outwards by arbitrarily little preserving compact inclusion. This changes the geometry only within the product. The new room is still Lipschitz. At a step or terminal there is a plane and a transverse side, with corners of the section already rounded. It consists topologically of two balls joined by **one** product handle along one disk at each end. The step merely joins two solid cylinders along one disk, with a surrounding annular shoulder. The union is a ball. This follows also by taking each gluing disk on the boundary sphere to a hemisphere by a boundary homeomorphism, extended radially into the ball. Its remaining buried boundary is a disk.

As $\kappa\downarrow0$, with vanishing rounding, the added volume tends to zero. A bounded weak limit of the zero extensions vanishes outside the previous Lipschitz room almost everywhere by strong $L^2$ compactness and vanishing extra volume. It therefore belongs to the old zero-trace space. Recovery uses compact interior tests. Thus the spectrum and frames converge again and the same controls retune. Finally smooth the remaining buried edges away from the fixed collar and the control patch. Here are details ensuring that this last operation is allowed. On each compact collection of such corners there is a smooth vector field strictly transverse into the domain throughout a neighborhood of the nonsmooth set. Use inward directions of graph charts, restricted to smaller neighborhoods where each has uniformly negative product with every limiting exterior normal. Patch by a partition of unity, preserving the strict inequalities. Short flow lines make the boundary a Lipschitz graph locally. Use finitely many local positive-inside Lipschitz defining graphs and their partition sum, whose cutoff derivative errors vanish at the wall. The field derivative is bounded below on a smaller tube. Convolution preserves a positive lower bound by uniform continuity of the field and bounded gradients. Blend into the smooth defining functions away from the corners by a fixed cutoff, with arbitrarily small derivative error there. The zero sets move along the short flow lines by uniformly vanishing distances, giving homeomorphic rooms. Compact interior tests and weak support give Dirichlet convergence as before. Retune once more.

During each of these convergence arguments the domains coincide near the closed exposed face. For converging frames the conormals there converge in $L^2$ by the local $H^2$ estimate of Z2 on differences, since both modes and their equations converge in energy and $L^2$ respectively. Thus take the errors in these conormals over all replacements below $\alpha_j/j$, the additional volume and energy frame errors below $1/j$ and the control changes small enough for convergence to the original reservoir geometry on its fixed patches. This proves (Z1) and the asserted uniform adjacent gaps. The resulting rooms contain every compact subset of $S$ and $\Omega$ eventually, have extra volume outside those two parts tending to zero, and agree with $Q^0$ in a common neighborhood of $\bar\Sigma$ relative to the envelope.

For clarity the material $A_j$ is the open part of $O$ left after removing the closed room. The interior of the room lies in $x<0$, and its closure touches the mirror plane only at the seam. The remaining wall is its buried disk joined to $M\Sigma$, smooth including the seam by the fixed collar. These disks make a connected embedded sphere. The material is its bounded side. Its only boundary is this sphere, the open remainder is nonempty, bounded and locally on the correct side, so separation gives the assertion. Its exterior consists of the room, the exterior of the envelope and the shared open interface, hence is connected. The reflected body is legal, fills the entire room and has the corresponding disjoint room on the other side. There is no hidden common fluid. The two room volumes have a fixed positive lower bound. This verifies the physical geometry and both genus assertions.

There is a cross section in the middle of the product through which any interior path from a fixed ball of $\Omega$ to a fixed ball of $S$ must pass. Before the final smoothing it has a neighborhood with straight product coordinates, and the corners of the sections can be rounded there in exactly the same way for a whole interval of times. Leave that part unchanged in the last smoothing. Every point on the section is within $C_j\eta$ of the boundary, by the transverse widths and the Lipschitz constant of the product map fixed before $\eta$. This conclusion holds also at the added web. At the choice of $\eta$ impose $C_j\eta<\exp(-3M_j-j)$.

Let a flow from a fixed bounded connected Lipschitz reference room have length $L$ in the specified norm. Its endpoint and inverse are $e^L$-Lipschitz by the differential inequality for distances. The preimages of the two ball centers have distance at least $c e^{-L}$ from the reference boundary. They can be joined in the reference room with clearance at least $c' e^{-L}$. In finitely many smaller boundary graph charts move inward along the graph vertical to a fixed positive depth, with clearance bounded below by a fixed multiple of the starting clearance up to that depth. Cover the remaining compact core by finitely many interior balls and connect their centers by finitely many fixed interior paths. The transported path has clearance at least $c'e^{-2L}$. Comparison with the section proves the claimed lower bound eventually for every such fixed reference, including any fixed earlier member.

## Z6. Physical fields, including the actual interior blowup

Let $d_j$ be the unweighted distance to the trace pair space, comparable to $\sqrt{\Psi_j}$. By (Z1), $d_j\to0$ and the two-by-two matrix pairing the conormals with the data, divided by $\alpha_j$, tends to the positive definite Gram matrix of the two data. Independence follows also by Cauchy uniqueness on an open patch for any real projection of $Z$ vanishing there with derivative, since a nonzero real projection of $e^{iz}$ cannot decay at infinity. Exact zero of either loss is excluded by N1 and the housing test.

In each case take $u$ to be one of the two Robin solutions or the restriction of the actual total $U_{A_j}$. Write $t=u|_\Sigma$ and let $w$ be $u$ with its $L^2(Q_j)$ projection onto the entire doublet removed. Then $t$ is orthogonal to both real conormals by testing the equation with the two modes, and $w$ has the same trace and still solves the interior equation. Write $G$ for $g_1,g_2$ or $q$ respectively. The outward derivative of $u$ is
$$
 G+L t,\qquad L t=-Ct\quad\text{or}\quad L t=T\tilde t|_\Sigma .
$$
The latter follows by subtracting the actual envelope total and using the outgoing exterior solution, not an approximation to the exterior condition. In particular for the physical choice the zero-extended trace is in $H^{1/2}(\partial E)$ and its norm is bounded uniformly by $C\|w\|_{H^1(Q_j)}$. Indeed use the fixed collar and the zero trace on the buried arm. In quadrant coordinates straighten the two arms of $\partial Q_j$ into the two halves of a plane by a bi-Lipschitz change, use the ordinary full trace, and identify the zero half with the other exterior face in the corresponding straightened coordinates. Away from the edge only the usual trace estimate is needed.

Orthogonality of $t$ kills the omitted conormal terms, giving
$$
  b(w,w)=\langle t,G+Lt\rangle,\qquad
  \|\nabla w\|_2^2\le\|w\|_2^2+d_j\|t\|_2+C\|t\|_2^2.              \tag{Z7}
$$
Here N1 supplies the outgoing sign. The imaginary part gives $\langle t,Ht\rangle\le d_j\|t\|_2$ for the Robin choice. For the physical choice it bounds the outgoing flux of $U_{A_j}-Z$ by $d_j\|t\|_2$. This flux equals the squared $L^2(S^2)$ norm of the far-field difference divided by $16\pi^2$, by the radiation law and Green's identity.

We claim $\|w\|_{H^1(Q_j)}\le C d_j$. Otherwise normalize by its energy-space norm on a violating subsequence, writing again $w,t$ for the normalized quantities. In (Z7) and the flux bounds replace $d_j$ by a number tending to zero. Extend by zero within the fixed housing, which is allowed across the buried zero wall. These extensions are bounded in $H^1(D)$ with strong subsequential convergence in $L^2(D)$ and strong convergence of the traces in $L^2(\Sigma)$ by the fixed layer. The housing has Lipschitz charts, including the sector cut at the rim. In either case the limiting trace is zero by coercivity or by N1 injectivity for the fixed exterior. The weak limit is supported on $\bar S\cup\bar\Omega$ by vanishing extra volume. It has zero trace on the housing boundary (also on the plane since each extension does). Thus the limit restricts to $H^1_0$ on each of these two separated Lipschitz domains. Interior testing there gives the Helmholtz equation since compact subsets eventually lie in the rooms. Orthogonality to the reservoir doublet passes by strong convergence of the frames. Hence the limit is zero on both components by their complete spectra. Equation (Z7) now contradicts the normalization. This proves the claim.

It gives the Robin bound for $\Phi_j$, the asserted physical trace estimate and by N1 and mirror symmetry of $Z$ both far-field estimates. Finally let $a_k$ denote the coefficients of the removed physical projection. For any fixed smooth real test on the open exposed face, use a fixed smooth lift supported in the common collar. The conormal of $w$ paired with this test is $O(d_j)$ by its equation and the energy estimate. The exterior correction paired with it is also $O(d_j)$ by the full zero-extended trace estimate and bounded exterior map. Consequently
$$
       \sum_{k=1}^2\alpha_j a_k
            \big\langle f,\alpha_j^{-1}\partial_\nu e_{k,j}\big\rangle
                         =\langle f,q\rangle+O_f(d_j).
$$
Choose two such tests giving an invertible limiting matrix by independence. This proves $\alpha_j(a_1,a_2)\to(1,i)$. The real projections of this limiting pair all have length one as phase varies. Orthogonality to the real basis gives the lower bound in (Z2). Positivity and convergence of both losses permit successive simultaneous halvings by subselection. This completes the proof.



# Application with the new reservoir and new template. U3 supplies the initial exact reservoir in place of the earlier Z1 choice. Use the port mechanics and convergence proof of Z on these new domains. No separate existence assertion about an old reference geometry of Z is needed.

# An internal doublet, all seam grades and full pressure approximation

## U1. Statement

**Theorem U.** There is a sequence of finite legal one-seam mirror pairs $A_j,MA_j$ in model units, using the same unit pure incident wave $e^{iz}$, with the following simultaneous properties. We use $\Sigma_j$ for the exposed open face of the connected chamber $Q_j$ inside the negative half of the envelope $O_j$, $Z_j$ for the actual Dirichlet exterior field of $O_j$ and $g_j$ for the pair of real pressures of $Z_j$ into the exterior. The notation $j$ is now a sequence index, not the quadrature index.

1. The materials and chambers are topological balls, $JA_j=A_j$, there is no hidden common fluid and $|A_j\triangle MA_j|$ is bounded below by a positive constant. All the geometry lies in one bounded set. The envelopes converge smoothly on their parameterized faces to a fixed one-seam envelope, keeping the same circular seam and the first six graph coefficients. Each open exposed face is real analytic without a rotational open patch. The positive graph has the bounded holomorphic extension in (NC1) with parameters allowed to depend on $j$.
2. The complete Dirichlet levels on $Q_j$ satisfy
$$
                    \lambda_1<1=\lambda_2=\lambda_3<\lambda_4 ,
$$
with uniform adjacent gaps. Both eigenfunctions at one are even under $J$. There is a real basis $v_{1j},v_{2j}$ of this **actual** doublet such that, with the common direction of differentiation from $Q_j$ into the exterior, the discrepancy
$$
           f_j=\partial_{\nu_{Q_j}}(v_{1j},v_{2j})|_{\Sigma_j}-g_j   \tag{U.1}
$$
extends smoothly to the closed face and vanishes with **every derivative** at every point of the circle. The exterior has no logarithms at any degree there, and the two independent real leading directions of the actual $g_j$ have a uniform nonzero margin on two fixed arcs.
3. For every fixed $s\ge0$ integer,
$$
                           \|f_j\|_{C^s(\bar\Sigma_j)}\longrightarrow0 .
                                                                    \tag{U.2}
$$
The norms may use the smoothly converging face charts. The construction retains a collar of positive depth at the exposed face in smooth collar charts, including the quadrant chart at the seam. The two-dimensional resonant region is wholly internal to the negative half of the housing. The limit of the chambers in the volume and Dirichlet compactness sense below is a fixed layer and a separated smooth internal room. No shrinking radius of the circular seam or shrinking thickness of the exposed layer is required.
4. In particular the actual full Robin loss tends to zero for any family of impedances in the question with a common strictly positive coercivity constant on the imaginary parts. The full far fields of the two physical materials tend to one another. Their actual interior fields have unbounded energy in the sense detailed at the end of the proof.

The assertions in (U.1) and (U.2) apply to the same basis on the same chamber and to its own physical $Z_j$. The radiating exterior solutions are never chosen from auxiliary incident data. The cost of the construction includes degeneration of the interior passages and unbounded modal normalization. No exact zero of the remaining smooth open-face discrepancy is asserted.

Use the rim chapters F through N and V, the analytic extension estimates of S and the fixed-collar transfer proof Z2–Z6 of [ports-body.md](../cr-20261221/ports-body.md). We give the changes, including the true simultaneous approximation needed to keep the seam equations solvable. The housing and the spectral placement here are different from those in Z1 and F2.

## U2. A reference outer envelope and a local solution at the seam

Start with the rotational central geometry of F, including the balanced cell of B in its scaled meridian and the rotational controls of J and M2. Change the two large spherical ends to spheres of radius $R_b=12$ in physical units with centers $(\pm R,0,0)$, taking $R$ fixed sufficiently large. This notation for the radius is independent of the small seam radius $b$. Keep the axial attachments by thin straight round tubes as in F2. At this preliminary stage the room between the two reflected walls is just a geometric template. There is no spectral condition on that room. Call the template $Q^0$. Its negative remote end contains the entire open radius-twelve ball, with attachment at the pole facing the origin. Fix the small physical tube radius after choosing $b$. The positivity, ordering and one-seam topology arguments of B4 and F2 use only separation and the smooth tube attachments and hold with this change of radius. In particular $Q^0$ is a ball with the two disk faces as in Z1.

We need the exterior normalization and a **local** second field pair. For the exterior the background with the two remote balls alone has $\Im(\bar C D_z)\ne0$ at zero for large $R$. Indeed the isolated fixed-radius ball has bounded outgoing response and bounded derivatives of that response near the origin of size $O(1/R)$ for incoming data on the ball bounded in smooth norms, by the boundary representation. Translation along the axis leaves the incoming $e^{iz}$ unchanged. Between the two balls the same estimates in the fixed size charts are $O(1/R)$, so the returned incident series is convergent by the bounded fixed-ball Dirichlet inverse. Hence $C=1+O(1/R)$, $D_z=i+O(1/R)$. The F3 proof of the local $T_b$-normalized exterior bounds and (J.4) thus holds, also for the higher coefficients of M2. Neither uses a Dirichlet spectral condition inside a remote ball. The tube-removal limit for the exterior is the same O4 argument at fixed $b$.

For the second pair use a small neighborhood $G$ in the **unopened** cell of B3, containing the seam and the initial pieces of its two walls. More precisely use the full rotational unopened cell, a meridian domain away from the axis times the circle, with Dirichlet data supported on the outer arc of the cell near the pole of B3. This is a local model with the very same graph as the template near the vertex. In meridian variables for the weighted equation (F.1) take the two data to be a fixed smooth nonnegative arc bump of integral one and this same bump times $\cos\theta$, respectively. These are data for this local comparison only. They are not incident waves. For the two angular sectors the solution is a positive weighted average before normalization of the kernels of B3, with weights given by the bump and arc measure. Divide each sector by its own leading coefficient, which is strictly positive by B3. Then the coefficient ratios are weighted averages as in B4. In scaled units the Dirichlet inverse on this cell is coercive uniformly for small $b$ by its small diameter in the meridian variables, the bounded potential and the nonnegative angular energy. Small real or complex perturbations supported at the seam preserve this inverse. The data on the arc are unaffected by these perturbations.

Use the product selection of M2, now replacing the final true chamber sectors in that **preliminary** selection by these local positive solutions. We detail why the same choices are available. The static comparison ratios, shifted fourth rows, radial response matrices (M.8), the two direct jets for fourteen, and all strict self-map margins are exactly as in M2. The taper into the artificial passage of the geometric template affects the isolated exterior comparison terms as before. Choose its width $\ell>0$ small, then take the fixed arc bump supported on a sufficiently short subarc about the pole, contained in that opening. The kernel continuity of B3 on the compact parameter family makes the local ratios approximate the centered ones as closely as needed, uniformly also as small $b$ varies. This replaces the weighted-average step for the actual sectors in M2. Then choose $b$ small and the tube radius sufficiently small depending on it. Brouwer gives the same initial error $O(b)$ in every prescribed finite angular norm for $\mathcal F_{12}$ of the **actual exterior paired with this local model**. The exterior is normalized by the same $T_b$ as in F3 and that matrix is frozen after selection.

The finite and infinite iterations M3 and N2–N5 apply to this pair of fields. Here are the precise substitutions.

* For the second field keep its normalized arc inputs fixed and permit the same invertible real basis matrix $B$ as in F5. The inverse just described, with local chart pullbacks and zero changes of the arc inputs, provides the uniform local energy, derivative and analytic bounds of F5. Compactness of the selected preliminary shapes and the fixed smooth arc bump put the two normalizations in bounded sets. The support of the subsequent graph changes is in a smaller vertex chart, with both the template and the local model using the **same** signed graph there. There is no end restoration in either problem. The exterior inverse is that of F3. Rotation in F6 takes the local arc data to their rotations, which use only the constant and first angular orders.
* For the derivative tests the arc lies outside the collar, and the Eulerian variation is zero there. The bulk estimate of G2 uses the ordinary zero-Dirichlet adjoint on this bounded cell, with the same local $H^2$ estimate by the right angle. There is no bordered multiplier or end term. The finite graph-jet derivative formulas and all transport tests therefore apply without change. For the high-pulse estimate in N3 the form changes act only on the local fields on $r<C\epsilon$; the ordinary coercive inverse gives the required $O(\epsilon^2)$ energy change directly. All scaled estimates are in the same fixed coordinates as in those proofs.
* The initial constants through M3 are uniform before the final choices of $b$ and of the tube radius by the preceding inverse, the compact-family argument of M2 and F3. The $O(b)$ starting error is thus small enough for M3. For N5 they can depend on this fixed pair. Take all changes small enough to keep the template geometry, the pressure directions and the scalar tests through grade twelve strictly in their neighborhoods.

We obtain a fixed smooth envelope $O$, with true exterior $Z$, and a fixed local physical pair $w$ on the chamber side of the seam. Here $w$ is obtained from the solved local weighted pair by dividing by $\sqrt{R_c}$ and applying $-T_b^{-1}$. It is a real pair solving $(\Delta+1)w=0$, vanishing on the two sides in a neighborhood of the circle, smooth to both sides and the corner. Its actual conormal on the exposed side and the true pressure $g$ of $Z$ agree to every order around the whole circle by K1. The envelope still has the fixed rotational remote ends, since for this preliminary solution all updates are confined to the seam. **No global room solution** has yet been asserted for $w$. In particular no continuation across the artificial outer boundary of the cell will be used.

For later use keep the smooth signed wall control giving this template relative to the initial rotational reference. It is supported in the central chart and vanishes through degree six. All the low data through degree eight used in the J and M1 pivots can be kept arbitrarily near their finite-grade solution values by the smallness choices of N5. For each further fixed finite grade choose the L3 tests at this reference $c$. The same choices work on a neighborhood in the corresponding finite angular norms.

## U3. Reservoir with an isolated even doublet

In the negative large ball put a concentric interior ball of radius $r_*$ of F2, sufficiently far from its outer boundary. Its first excited triplet at one has an orthonormal basis proportional on angular directions to $n_x,n_z,n_y$, with equal radial factors. Its Hadamard differential for $J$-symmetric deformations is onto the four coordinates of a real symmetric even block and an odd scalar. In fact the four products $n_x^2,n_z^2,n_xn_z,n_y^2$ are linearly independent on every open patch: a homogeneous quadratic polynomial zero there would vanish on an open cone. Choose four smooth speeds on a patch and its mirror with independent matrices. Use a small patch near the direction $-e_x$, leaving room for the entries below. The projection and inverse argument of Z1 or the bordered system of F5 permits a small prescribed diagonal change of the odd eigenvalue to $1+\kappa$ while keeping the full even block equal to the identity, for some fixed sufficiently small $\kappa>0$. Indeed project to the isolated cluster and use a mass-orthonormal frame by the positive inverse square root of its mass matrix; at the equal cluster the differentiated form is the Hadamard form. The finite inverse function theorem now applies. Thus the isolated doublet at one is the complete eigenspace, with one lower level and a positive adjacent gap. Three independent even-block controls in the same patch are retained, with derivative still invertible for the doublet.

Use three direction points on the upper hemisphere $n_y>0$ with $(n_x,n_z)$ of equal nonzero length and successive azimuths separated by $2\pi/3$, avoiding the chosen control patch. For example use azimuths $0,\pm2\pi/3$ and the same $0<n_y<1/4$. Their negatives of the conormal pairs of the two even modes positively span $\mathbb R^2$ on the original sphere and do so after the small control by local elliptic regularity. Flatten three very small disks there and their $J$-reflections, restoring the even doublet with the three remote symmetric controls. The small-graph and local derivative convergence proof of Z1 applies verbatim to these finitely many disjoint disks. In particular a tangent-plane cutoff has bounded second derivatives uniformly, and the energy-converging modes have uniform local $W^{2,4}$ bounds on those $C^{1,1}$ charts, giving convergence of the conormals. Choose the disks small enough. Denote the resulting smooth fixed reservoir by $\Omega$, the two even orthonormal modes by $u_1,u_2$, and their conormal pair by $\beta$. The required cone points at the reflected sites are identical by parity.

All these controls can be fixed with compact supports on a patch away from the disk connecting the mouths in U5. The deformed domain stays in a small $C^1$ neighborhood of the sphere, wholly inside the negative large ball. The region $D=O\cap\{x<0\}$ has much more room than $\Omega$. For example it contains three disjoint $J$-symmetric balls of radius $\pi+1/4$ inside the radius-twelve end with centers in $y=0$. Their distinct positive ground modes extended by zero give $\lambda_3^+(D)<1$ by min-max. This strict inequality persists under the later small changes. In particular the small maximal-housing obstruction of the earlier three-lobe construction has been removed.

## U4. Simultaneous local-field and remote-pressure approximation

Take a fixed $J$-symmetric layer $S$ along the entire exposed face in $Q^0$ as in Z2, with the unchanged two signed arms in a smaller neighborhood of the seam. Use smooth collars with the exact quadrant product near the seam, inward normal fibers away from it, sufficiently thin that the first Dirichlet level exceeds three and the reservoir is at positive distance. The layer keeps the whole collar up to a fixed positive depth. In its inner face use two small flat receiving disks exchanged by $J$, over a spherical sector away from the tube attachment. We can flatten those patches by arbitrarily small $C^1$ changes. The sector may be taken centered on a radial direction in $y=0$ at a nonzero azimuth close to zero but off the attachment, with the two disks at nearby positive and negative $y$ values. Denote a smaller upper receiving disk by $U$. On some fixed full seam neighborhood $S$ agrees with the local model in U2.

Choose a radius $a>0$ as small as needed inside this last neighborhood, and use the local chart radius $r$ there. Put $V_a=\{r<a\}\cap S$ and let $K_a$ be the compact part of the open exposed face with $r\ge a/2$, including everything outside the chart. Use a full transverse polar radius in the flattened quadrant, which is smoothly equivalent to the previous one on each annulus. The open remainder $S\setminus\bar V_a$ is connected for small $a$. For instance any excursion of an interior path into the deleted sector can be detoured just outside it on the connected cylinder of angular sections, inside the fixed product neighborhood. The two receiving disks lie on the boundary of that remainder.

For a smooth real input $p$ compactly supported on the upper or lower receiving disk let $W_p$ solve the homogeneous Helmholtz equation on $S$ at one, with boundary values $p$ there and zero elsewhere. For integer $s\ge0$ consider its image in
$$
            L^2(V_a)\times C^s(K_a),\qquad
                  (W_p|_{V_a},\partial_\nu W_p|_{K_a}) .           \tag{U.3}
$$
Here $C^s$ includes all derivatives on the face through order $s$ in fixed charts. We claim that for **any** smooth $h$ on the exposed face agreeing with $\partial_\nu w$ in a neighborhood of $\bar V_a\cap\bar\Sigma$, the pair $(w|_{V_a},h|_{K_a})$ belongs to the closure of (U.3), componentwise. This requires no extension of $w$ beyond its local seam neighborhood. Moreover an even target can be approximated by even inputs, by averaging after the following proof.

Let $R_S$ be the zero-Dirichlet inverse of $L=-\Delta-1$ on $S$. If a bounded real functional $(b_0,\ell)\in L^2(V_a)\times C^s(K_a)^*$ kills (U.3) for every input on even a single nonempty open subdisk of $U$, define an interior distribution $v$ by
$$
           v(F)=\int_{V_a} b_0 R_S F+
                            \ell(\partial_\nu R_S F|_{K_a}) .       \tag{U.4}
$$
This formula is continuous in a sufficiently high finite $H^q(S)$ norm of $F$, by the global energy bound and local regularity at the smooth compact part $K_a$. In the interior $Lv=b_0{\bf1}_{V_a}$ by applying (U.4) to $F=L\varphi$ with compactly supported smooth $\varphi$. Near the receiving disk $v$ is a smooth homogeneous solution up to the wall with zero trace. Here is a direct justification suitable for a distributional second component. Approximate $\ell$ on smooth functions by smooth densities supported on a slightly larger compact portion of the open face. Such approximants are obtained by a partition of unity in face charts, representing each functional on the finite list of continuous derivatives by measures via Hahn–Banach and the continuous-function representation theorem, and mollifying the measures with derivatives transferred onto the smooth densities. They are uniformly bounded on $C^s$ on that larger portion and converge on smooth data. The corresponding $v$'s are $R_S(b_0{\bf1}_{V_a})$ plus homogeneous Dirichlet extensions of the **negatives** of the densities by Green's identity. They are uniformly bounded in $L^2$ on a fixed neighborhood of the receiving disk because (U.4) on $L^2$ tests supported there is bounded by the local derivative estimates of the volume inverse on the distant compact portion. Interior and boundary estimates now give smooth convergence on a smaller disk neighborhood by compactness and distributional uniqueness. The outward derivative there pairs against the input $p$ as the negative of the original annihilating functional by Green's identity. It is therefore zero on the chosen subdisk. Boundary and interior uniqueness give $v=0$ on $S\setminus\bar V_a$.

To conclude, build a smooth test $\Psi$ on the closed layer with zero values on its boundary, equal to the relevant component of $w$ on a neighborhood of $\bar V_a$ and with normal derivative $h$ on $K_a$. Require $F=L\Psi$ to vanish to a prescribed order larger than $q+2$ on the boundary. Indeed start with the local field times a cutoff equal to one on a neighborhood of $\bar V_a$ and supported in the local patch. Away from a smaller such neighborhood extend the required correction of the first normal derivative on the smooth face and adjust successive higher normal Taylor coefficients in a boundary tube, using the nonzero pure second normal coefficient of $L$. This cancels the successive jets of $F$. All corrections vanish where the initial cutoff is one and the first derivative already agrees. The other face can be treated separately with zero prescribed correction of its first derivative. The changes are away from the rim, and near the rim $\Psi=w$ already has the required properties. These operations require only a finite Taylor polynomial with a normal cutoff.

Now $F$ is zero on a neighborhood of $\bar V_a$ and can be approximated in $H^q$ by smooth compact interior functions supported outside $\bar V_a$. Indeed delete a progressively thinner boundary strip, using the high-order boundary vanishing and the fact that the corner is avoided. Since $v=0$ on the open remainder, (U.4) annihilates this $F$. But $R_S F=\Psi$, so the same functional annihilates $(w|_{V_a},h|_{K_a})$. This proves the closure claim by Hahn–Banach. For the real pair use it separately on each component.

Finally take a cutoff on the exposed face between $\partial_\nu w$ at $r<2a$ and the actual $g$ at $r>3a$, using the fixed scaled profile in $r/a$. This defines a smooth even $h$ as above. For each fixed $s$ it differs from $g$ in $C^s$ by a quantity tending to zero as $a\downarrow0$, since their difference was flat at the seam and differentiating the cutoff costs only fixed powers of $a^{-1}$. We will use the closure claim at a **fixed** such $a$ for each desired accuracy, then make the approximation arbitrarily accurate. In particular convergence in $L^2(V_a)$ gives energy convergence on a smaller full corner collar by a cutoff energy estimate applied to the homogeneous difference with zero wall traces. This controls the whole local field, not just its pressure on an arc.



# Passing the simultaneous approximation through the actual internal room

## U5. A symmetric connected passage

Use the fixed layer $S$, reservoir $\Omega$ and local/remote target of U4. The following application of Z3–Z5 uses the observation space
$$
                    \mathcal Y=L^2(V_a)\times C^s(K_a)
$$
in place of the single $L^2$ conormal norm. All geometry changes in this part are at positive distance from the closed exposed face. The openings of the close approximations can be extremely small and their number need not be bounded.

The map (U.3) has a continuous point kernel on a compact receiving subdisk with values in $\mathcal Y$, smooth in the source point. For the first component this follows from the kernel construction in Z3 or the Dirichlet volume inverse tested on $L^2(V_a)$ and the distant conormal evaluated on the source disk. For the second component use the same local estimates at the source and observation, or the half-space subtraction of Z3. More explicitly a flat-patch unit point datum is realized by subtracting the cutoff Poisson kernel of $-\Delta+1$ on a half-space and solving the equation for the remaining residual. Its volume singularity $O(r^{-2})$ belongs locally to $L^{6/5}$, so this uses the $H^{-1}$ to energy inverse. Approximations to the point datum converge in this construction in energy on the remote patch. Higher regularity on $K_a$ follows by the smooth local homogeneous boundary estimates there. Smoothness in the source variable in the indicated norm also follows by applying the local inverse estimates to (U.4) on arbitrary unit dual tests, then Taylor's formula for the conormal near the source. We use only norm continuity and integration against smooth inputs, for which the subtraction already suffices.

Represent an approximating pair of even boundary data by a positive combination of the three vectors $-\beta(y_l)$ of U3 on the upper disk and the reflected combination on the lower one. As in Z3 a fixed linear right inverse and a sufficiently large positive multiple of a strictly positive null vector give positive smooth weights on a compact disk containing the data. The three directions need only span the plane as a positive cone, which holds on the fixed reservoir. By finite quadrature choose sites $Y_i$ on its flattened disks, sites $Z_i$ on the receiving disk, and weights $b_i>0$, all mirrored by $J$, so that
$$
                     \sum_i b_i[-\beta(Y_i)]K_S(Z_i)              \tag{U.5}
$$
approximates the chosen target in $\mathcal Y^2$ with any prescribed small error. Each $K_S(Z_i)$ denotes the whole observation of the scalar point datum there. Distinct locations on both sides are possible by arbitrarily small movements after choosing the finite quadrature, since its total positive weight is finite. The reflected entries have the same coefficients because the two reservoir modes are even.

We verify that the tube routing and the single-handle web of Z3 and Z5 can be taken $J$-symmetric. On the reservoir take a $J$-invariant closed disk containing all potential entry sites away from the control region near $-e_x$. One can use a rounded rectangle in coordinates $(\varphi,n_y)$ with $\varphi$ the azimuth of $(n_x,n_z)$, $|\varphi|<\pi$ covering all three indicated azimuths and with $n_y$ in a symmetric interval strictly inside $(-1,1)$. Use the transported chart on the small smooth perturbation of that sphere. On the receiving side choose a $J$-invariant disk containing both receiving disks, with its center in the symmetry plane. Both larger disks have a diameter in the fixed plane and two exchanged halves. The reservoir disk may be centered at the same slightly displaced radial direction as the receiving one, by changing its parameterization along the diameter. The original surface near that direction in the plane is still spherical, away from the protected patches and the flattened disks.

Join the disks by a product as in Z3. In this case the middle arc can be the unobstructed radial interval from the reservoir to the inner collar, in $y=0$ away from the axial attachment. Begin with disjoint normal collars of the two disks. Shrink within the collars by reflection-invariant contractions in disk coordinates, centered on the selected direction. Join the very small ends by a thin tube around the radial interval with one frame vector in the $y$ direction. The terminal parameterizations in the shrinking collars can be made linear on the joining scale by the $C^1$ small interpolation to the differential in rescaled coordinates. The frame signs in the charts can be chosen consistently at the outset. These changes commute with the reflection. This gives an embedded product entirely inside the available interspace except at its ends, which are exactly normal near the flat site patches. The reflection on the parameter disk is reflection in a diameter.

Place the parameter sites on the **perpendicular** diameter in symmetric pairs. On the upper half disk apply the site-moving construction of Z3 in its interior, and on the lower half perform the mirror motions. The finite set can be moved by interior flows avoiding the other sites, with supports clear of the diameter fixed by $J$. The two disk maps at the ends can be interpolated through these isotopies, constant near the ends. The local disk coordinate changes to prescribe isometries on sufficiently small site patches can likewise be mirrored. Thus all the tubes of small common parameter radius $\eta_p$ have straight round ends in physical charts. The joining web in Z5 runs along the site diameter and can pass across its center. Reflection reverses this diameter and preserves the web. Section corner roundings can be chosen in mirrored pairs; the edge smoothing by transverse fields and convolution can use a $J$-invariant partition and symmetric kernel. The three remote tuning directions are disjoint from this product and all shape operations respect $J$.

## U6. Spectral and observation passage to actual smooth rooms

We spell out the dependencies of the transfer. Use $B_{\eta_p}$ equal to $S$ and the attached thin tubes closed at the reservoir ends as in Z3. With this layout fixed, for sufficiently small $\eta_p$ the Dirichlet level there is above two by the compactness and vanishing-volume proof of Z3. Its point-datum kernel $K_{B,i}$ at the entry center $Y_i$ has the two observation components of $\mathcal Y$. The normalization masses $m_i>0$ of (Z5) still satisfy
$$
                    K_{B,i}/m_i\ \longrightarrow\ K_S(Z_i)
                                       \quad\text{in }\mathcal Y .  \tag{U.6}
$$
Indeed that proof uses the normalized nonnegative traces at the receiving mouths. The source mouth has all but $O(\eta_p^3)$ of the normalized mass, with constants allowed to depend on this finite layout. Its restriction to $S$ is given by the point kernels integrated against these traces. Norm continuity into $\mathcal Y$ proves (U.6). The passive-mouth estimate uses only the fixed layer gap with the fiber bound, the positive small-tube form, the trace inequality on the fixed layer and separated-patch conormal estimates, so it is unaffected by the additional observation. In particular this argument does not assume a lower transmission rate. The masses of a mirrored pair agree.

Choose the window multipliers $r_i^3=b_i/(c_*m_i)$ as in Z4. After fixing the tube radius make the openings of radius $\epsilon r_i$ and retune the complete cluster by the three symmetric reservoir controls. The controls act on a genuinely isolated **even** doublet, with the odd gap already fixed in U3. The form, contour and derivative proof of Z1 works on that two-dimensional block, and convergence of the complete neighboring spectrum by the screened-domain argument of Z4 rules out any odd arrival. The full limiting one-eigenvalue space of the separated problem is the reservoir doublet since the other component starts above two. Thus at each step sufficiently small windows and the exact retuning give the full doublet with the indicated parities and adjacent gaps.

For clarity, the treatment of resonances here needs the exact complementary operator in (Z6). It splits off the projection of each room mode onto the **isolated reservoir cluster** near one, uses the extension orthogonal to that cluster on the reservoir, and uses the ordinary nonresonant extension on $B_{\eta_p}$. The flat entry multiplier for the sum is the compressed $2|D|$ plus the uniformly bounded $L^2$ remainder at fixed layout, so the limit of the mass on each window divided by $\epsilon^3$ is $-c_*r_i^3\beta(Y_i)$ as in Z4. The $L^1$ size of the common traces is $O(\epsilon^3)$. These statements concern the openings and the isolated cluster only; no target norm enters their proof. Integrating the remote kernel, now continuous in $\mathcal Y$, gives the corresponding observations divided by $\epsilon^3$ converging to the sum with these weights and $K_{B,i}$. Equations (U.5)–(U.6) therefore apply with normalization $\alpha=\epsilon^3$ for this stage. The orthonormal frame is the projection and mass normalization of the reference pair on the reservoir. If instead one uses the interior moment rule of F5 with the limiting reference moments, the two frames differ by a matrix tending to the identity. We will keep the initial orthonormal pair and use **their own** moments in the subsequent chart.

Remove the screens, add the thin web, and smooth the remaining edges as in Z5 with the symmetry of U5. Each modification can be made arbitrarily small in volume and in its effect on the complete spectral data and the observations at fixed previous parameters. Specifically the compact-interior and weak-support recovery arguments of Z5 give strong energy convergence of the frames after extension and restoration of the exact spectral constraints. In an unchanged collar of the exposed face the difference solves the homogeneous equation, so local estimates give convergence in $C^s(K_a)$ of the conormals, and also convergence in $L^2(V_a)$ of the fields. Take these errors as small as desired compared with the fixed chosen $\alpha$ before moving to the next stage. The short positive-thickness steps replacing the screens and the symmetric web yield the same topology as Z5: the whole product section is a disk after filling in a thin band on the diameter, joining the two balls along a single product of disks with an interval. The chamber is a ball with its remaining buried face a disk. All other boundaries are smooth, the collar is fixed, and $Q$ meets the plane only at the original seam. Removing the closed chamber from the open envelope leaves a connected material with the single smooth sphere wall made of the buried disk and the opposite exposed disk. The exterior joins the connected chamber to the exterior through the shared open interface as in Z5. This proves the physical topology including absence of a hidden common fluid.

The resulting conclusion for **fixed** $s,a,h$ and arbitrarily small tolerance is as follows. There are actual smooth rooms $Q$, with a complete orthonormal even pair $e=(e_1,e_2)$ at one and a number $\alpha>0$, for which
$$
                 \|(e/\alpha-w)|_{V_a}\|_{L^2}+
                       \|\partial_\nu(e/\alpha)-h\|_{C^s(K_a)}
                                       \quad\text{is arbitrarily small}. \tag{U.7}
$$
We may require $\alpha$ arbitrarily small and all spectral and geometric convergence properties above to any fixed accuracy. In particular the three-control derivative stays uniformly invertible, since the normalized frames converge to the fixed pair on the reservoir controls and the latter have independent derivatives. The unnormalized eigenfunctions have energy of order $O(\alpha)$ in a smaller full collar about the seam, by (U.7) and the cutoff energy estimate there, with constant independent of the particular thin geometry at this fixed $a$. We have **not** asserted that their normalized global energies are bounded.



# Exact seam correction while retaining the global pressure approximation

## U7. Uniform local variation bounds independent of the passages

Fix $s,a,h$ as in U4, and consider a family in (U.7) with errors tending to zero and $\alpha\downarrow0$. At this step uniformity means uniformity in the whole sequence of internal passages and weights at these fixed local and remote observation sets. We work on smaller fixed collars of the seam inside $V_a$, with the graph supports well within $r<a/4$. Use the common scaled coordinates of F1. For simplicity increasing $s$ or a fixed chart regularity index always means a new finite accuracy requirement before selecting a member.

On each initial exact chamber use the unnormalized orthonormal modes $e_i$, and fix two smooth interior tests supported well inside $\Omega$ giving a uniformly invertible pairing with that pair, by the energy convergence to $u_i$. The tests can be even, and are disjoint from all controls. The bordered problem of (F.7) now uses two tests and has a uniformly bounded inverse in energy units by the same complete-gap proof, since all rooms lie in a single bounded housing and the two neighboring gaps are uniform. For the physical frame use the fixed moments of $e_i$ on the corresponding initial chamber. The test-normalized solutions $P_i$ are related to it initially by uniformly bounded invertible matrices. In the chart at a varied graph the constant test moments are held fixed. We compare in the normalized units
$$
       W_E=\sqrt{R_c}\, T_b(\Re Z,\Im Z)^{\mathsf T},\qquad
       W_Q=\sqrt{R_c}\,B(-T_b)\,(e_1,e_2)^{\mathsf T}/\alpha ,
                                                                    \tag{U.8}
$$
where $B$ starts at identity and $e$ from now on denotes its continued frame before division. Thus the physical pair to be used at the end is $T_b^{-1} B T_b e/\alpha$. This leaves the physical exterior unchanged. All fixed $b$ factors, including both norms of the matrix, are harmless in the following estimates.

Use the three symmetric controls of U3 to preserve the complete doublet. They change only the buried surface in the negative half of the housing, with a reflected change for the other material. None affects the true exterior of the union. The symmetric two-by-two matrix of (F.8) has uniformly invertible derivative in those three variables by U6. A central chart perturbation $H$ in the indicated fixed supports satisfies, for the retuning parameter increment $\tau$,
$$
               |\tau(H)|\le C\alpha^2\|H\|_{C^1}.                  \tag{U.9}
$$
The estimate holds on a small fixed complexified chart ball too. Indeed the variation of the form is supported near the seam where the local energy of both unnormalized $P_i$ is $O(\alpha)$ by (U.7) and Caccioppoli. With the control variables frozen, the bordered inverse first gives an $O(\alpha\|H\|_{C^1})$ global energy change in those modes. Integrating (F.8) then gives an $O(\alpha^2\|H\|_{C^1})$ matrix change. Since the inverse, shape derivatives in the fixed charts and control derivative inverse are uniformly bounded, the contraction proof of F5 gives (U.9). The perturbed spectrum remains the complete isolated pair by the same form bounds. Parity is preserved.

For $\widetilde e=e/\alpha$ with fixed interior moments after this scaling, the change of the pulled-back frame in the global energy norm satisfies
$$
               \|\widetilde e(H)-\widetilde e(0)\|_{H^1}
                                     \le C\|H\|_{C^1}.             \tag{U.10}
$$
Indeed its central form forcing uses only the bounded local energy. Its remote forcing uses the global $O(1/\alpha)$ bound multiplied by (U.9). Inverting the bordered problem proves the estimate. This does not bound the global energy of $\widetilde e(0)$ independently of $\alpha$. The separate basis matrix is applied after the solve. The pressure change from a small basis increment is bounded in the remote observation norm by (U.7) and (U.10), since the initial normalized pressure is bounded there. For changes of the fixed-moment pair, (U.10) gives the same remote pressure control by local homogeneous estimates on the fixed unchanged collar of $K_a$. The chart extension of the near-seam motions may be supported away from $K_a$, and the remote controls are in the buried reservoir. For the exterior use the ordinary local estimates of F3 at fixed $b$, without any of these internal changes. Thus the true remote pressure discrepancies stay arbitrarily close to the original ones for sufficiently small changes of the central graph and basis.

All coefficient, conormal derivative and weak estimates of K used on this central collar are uniform in the room family of U6. These bounds permit arbitrarily narrow internal passages. For the unnormalized derivatives at an annular scale, the Hadamard pairing at the seam uses the two bounds $O(\alpha s')$ on the two unnormalized test conormals at distance $s'$ from it, by E and the local energy bounds. Hence the control derivative estimate in G2 gains $\alpha^2$ in place of its exponential factor, beating the $1/\alpha$ normalization, including the logarithmic factors of K2. The remaining G2 proof uses the local adjoint and $H^2$ bounds on the fixed scaled collar. The local inverse bounds follow from the bordered inverse just proved, and the exterior inverse is independent of the internal changes. For K4 the analytic estimates of the normalized pair come from (U.10) and the bounded baseline local energy on a slightly larger collar. All finite extraction and singular-test arguments are local there. This supplies the uniform constants at any fixed finite working order.

## U8. Angular tails without rotating any of the interior passages

A global rotation argument on the complicated room geometry would not give a uniform complex strip. Instead take the **actual** graph to be trigonometric of bandwidth at most $M$ just on a smaller signed collar. This is implemented in U9. Use the flattened coordinates $(U,V,\theta)$ of the corresponding local quadrant. For real $\zeta$ apply the change
$$
               (U,V,\theta)\longmapsto
                    (U,V,\theta+\zeta\chi(U,V)),
                                                                    \tag{U.11}
$$
with a fixed cutoff one near the edge and zero before the end of the trigonometric chart. It is the identity on the support of the interior tests, on the outer radiation sphere and near every port. It preserves the sides of the flattened quadrant. In the pullback variational system this is an actual reparametrization of the same problem. In the core the field and the graph in the local coefficient extraction are translated by $\zeta$ in $\theta$.

On $|\zeta|<c/M$ the transformed forms depend analytically on $\zeta$. Indeed the Jacobians of (U.11) are explicit, while the angular dependence in the original local charts enters through the trigonometric graphs and their derivatives, the smooth angular frame and rational functions of the chart Jacobians. Analytically continue the real formulas, including any bilinear metric factors. In the low norm the difference from the initial coefficients is $O(c)$ by the trigonometric maximum estimate followed by Cauchy's estimate in the shift variable. The Jacobians therefore stay nonsingular, and the bordered and radiation inverses are uniformly bounded. No complex reparametrization outside the indicated chart is needed. Since the form difference is local, on the normalized frame it uses only the bounded local energy in (U.10). This proves a uniform energy bound in the core for the pulled-back solutions on the complex disk. Field extraction there uses E on the shifted graph. All fixed higher graph norms remain bounded with fixed factors on the core by the same trigonometric estimate, and K4 gives polynomial coefficient bounds if the higher norms were polynomial. The transition annulus of (U.11) needs only the low forms estimate for this argument.

For each real angle evaluate the extracted coefficients at it in the transformed problem. On real $\zeta$ these are precisely the original coefficients at the shifted angle, by covariance on the core. The holomorphic disks agree on overlaps by this equality on real intervals. This proves the full strip and Fourier-tail assertions of F6 in this localized setting, with constants independent of the internal controls. In particular no symmetry of the holes under rotations about the axis has been used.

## U9. Correcting the actual fields

We show that at any fixed desired face order $s$ and tolerance $\delta>0$ one may attain the entire seam conclusion of U1 while $\|f_j\|_{C^s}<\delta$. Graph closeness to the smooth reference envelope in U2 and convergence in the elementary geometric and spectral assertions of U6 may be required to any finite tolerance. We use the following continuity observation. If on a fixed quadrant tube the real fields with homogeneous wall data converge in local energy after pullback, the graphs converge in sufficiently many fixed derivatives, and the actual expansions are ordinary polynomials through a fixed degree $n>s+2$, then the conormals converge in $C^s$ on a smaller closed tube up to the edge. Indeed E gives convergence of the coefficients and uniform remainder bounds with the required differentiated estimates, using the finite graph order required there. Near $r=0$ a derivative of total order $s+1$ costs at most $C r^{-s-1}$ in the annular estimates, so the remainder can be made uniformly small by cutting to a smaller radius. On the complementary compact smooth patches use the ordinary local estimates. This argument gives continuity also for a fixed finite family of paired local fields with a chosen signed graph and the two different quadrant orientations. It does not require the intermediate nonmatching fields of an iteration to have log-free high derivatives.

Choose $a$ sufficiently small in U4 so the reference pressure difference $\partial_\nu w-g$ in $r<3a$ and the cutoff change $h-g$ both have $C^s$ norm less than a sufficiently small fraction of $\delta$. The limits at this stage are on a **fixed** layer of positive thickness. Take a large finite even grade $n\ge12$, with $n>s+2$ and so large that $n-5$ exceeds the finite working graph orders needed for the preceding continuity observation, the requested finite closeness and the already selected low pivots. The reason for $n-5$ is that the next new grade $m=n+2$ in N5 has arbitrarily small cost in $C^{m-7}$. All high scalar pivots through this finite grade are selected at the fixed reference as in U2.

Choose increasingly accurate rooms from U6. In a smaller seam collar the normalized field in (U.8) at $B=\operatorname{Id}$ converges in local energy to the weighted pair of U2, by Caccioppoli on $V_a$. Since the graph is fixed there, all required extracted coefficients tend to the corresponding ones of that local solution by E. In particular the true initial $\mathcal F_n$ discrepancies tend to zero in every required fixed finite angular norm. The reference discrepancies of U2 are exactly zero, not errors in a formal local power series. Estimates U7 give uniformity in the chart variations around this sequence.

Take a large starting angular index $N_{\rm in}$. On a small fixed central collar replace the original signed graph by its angular truncation at $\lfloor\sqrt{N_{\rm in}}\rfloor$, using a fixed radial cutoff to join it to the original before $r=a/4$ in ambient charts. The real graph change has size smaller than every inverse power of $N_{\rm in}$ in each fixed finite norm, since it is the truncation of the fixed smooth reference graph in U2. It preserves the six fixed jets. Use the actual three-control retuning on this change. By U7 and the corresponding uniform coefficient bounds, it costs arbitrarily high inverse powers also in the current $\mathcal F_n$ residual. Choose the approximation (U.7) sufficiently accurate for each given $N_{\rm in}$ so that the combined initial error is within the prescribed finite power threshold of M3. Equivalently use a sequence with (U.7) decreasing faster than all inverse powers of the chosen starting indices.

Apply the finite-grade iteration in the last paragraph of M3 on the trigonometric subcollar, restricting all later controls to a yet smaller one. Estimates U7 replace F5 and U8 replaces F6. The trigonometric subcollar is common throughout the iteration, since the new moment and jet updates have finite angular bandwidth and compact radial supports. All required constants and subcollar choices were available independently of the narrow interconnections. The correction has arbitrarily small cost in the prescribed finite working norm and the frame. We obtain an actual smooth chamber and actual exterior with
$$
                              \mathcal F_n=0                       \tag{U.12}
$$
on the entire circle, without changing the illumination. In the limit of the increasing starting indices the resulting normalized pair still converges in local energy on $r<7a/8$ to the reference pair by (U.7), Caccioppoli and (U.10). The actual exterior fields converge to the reference exterior by continuity of its inverse. Their graphs converge in the required fixed derivatives. At the endpoint of each finite-grade solve the expansions are ordinary through $n+1$ by K1, so the continuity observation applies on $r\le3a/4$. The remote pressures on $K_a$ remain close to the prescribed $h$ and the initial true $g$ by U7. As $K_a$ overlaps the smaller local collar, the comparison is on the **entire face**. Thus by the choices in the first paragraph and sufficiently accurate approximation and correction, the endpoint error in $C^s$ is strictly less than $\delta$ with room to spare.

At this point fix one finite member and its positive clearance, chamber and spectrum. The simultaneous approximate conclusion is strict and can be kept by sufficiently small changes in fixed finite orders provided (U.12) is maintained at the next endpoints. We pass to the positive analytic and all-order version in U10. No uniform bound in the geometry of this next approximation is needed across different choices of $s,\delta$.

## U10. Positive analytic arm and all remaining orders

Use the transfer proof V1–V4 with the following changes.

* The reference needs to be rotational only on the positive arm and a short central continuation across the seam. In fact the positive geometry so far is the smooth rotational outer template of U2 with central graph changes supported in the seam chart, including the local correction of U9. Use the analytic approximation of its rotational starting surface as in V1. On the negative side join the approximation back to the given signed wall inside a short fixed collar. The old smooth scalar target represented as in V4 includes all preliminary graph changes there. The approximation of the negative scalar must agree to all orders at the seam; it can be cut off and joined to the original displacement inside this short collar since only their common jets are prescribed. The true internal reservoir and passage charts away from the collar require no approximation.
* The exact retuning uses **only** the three buried controls on $\Omega$. Their derivative is still invertible. They do not affect the exterior wall. At this fixed finite member, any new small global positive-arm movement and corresponding short negative collar movement can be pulled back by ordinary extensions in its tubular charts with fixed supports off the interior tests. The implicit inverse argument of F5 now has finite constants which may depend on this member, including its fixed positive $\alpha$. The resulting analytic estimates for the high pulse in N3 are still valid: V3 uses the core energy bound on the initial fields and the rapid real tail decay away from that core. The end correction now concerns only these buried supports. Weak derivative estimates for the true graph are unchanged by the exponentially small parts outside the collar as in V2.
* Use U8 instead of global rotations. In the fixed analytic reference parameterization the input scalar and the end-free meridional shifts on the central chart have the finite angular band of V. The coefficients of the actual flattened pullback for real angles are analytic substitutions of them and the rotational reference functions. Thus their complex shifts and derivatives in the **core** have the same estimates as in U8. The cutoff can lie entirely in the trigonometric part on both sides, avoiding the fixed negative-side interpolation to arbitrary smooth geometry. In N4 the smooth background truncation on the negative side can also be made with this fixed cutoff, always equal to one on a common smaller tube. To specify this unambiguously, represent changes over a fixed negative reference agreeing with the rotational one on that tube. Truncate the current smooth scalar there and join it back outside by the fixed cutoff each time. The errors are superpolynomially small in all required real norms. Keep the signed jets equal by using precisely the same angular truncation on the positive scalar. A fixed still smaller tube contains the supports of the negative profiles. On the whole positive arm use the absolutely convergent component series of V3. The spectral retuning on the remote buried support can remain unrotated.

Start V4 now at the finite grade $n$ of U9 instead of grade twelve, with bounded fixed norms as high as needed. The witness at the straight tube level in V4 uses only the positive wall and survives since no spectral control acts there. The initial analytic approximations approach the fixed smooth output of U9 to the necessary inverse-power accuracy, and the finite correction at this grade is small in all the selected finite norms by the last paragraph of M3. At its endpoints (U.12) holds, so pressure closeness persists by U9. Fix that representation and use N2–N5 for every further even grade, with the analytic profile estimates of V and the substitutions just given. The costs in the fixed norms for pressure and shape closeness can be made arbitrarily small, because the initial grade $n$ was chosen with $m-7$ sufficiently large from the next step on. The passage to the limit preserves all rows, the analytic open face and (NC1), the nonrotation witness, the doublet and the prescribed strict $C^s$ comparison. The true fields have been recomputed for the actual summed geometry after each change.

Taking $s=j$ and $\delta=1/j$ for successive $j$, require in addition convergence to the original smooth template of U2 in the face charts through order $j$. Require the further perturbations of the internal spectrum, frames and room volumes relative to U6 to tend to zero. This is possible first by the uniform estimates and small corrections of U9, then by the fixed-member smallness choices in this step. For the continued unnormalized frames the variation can be made small in energy by the same argument as (U.10) or by ordinary continuity after fixing the member. Geometric support and the end controls of U6 remain at positive distance from the fixed exposed layer near its outer boundary. The low-norm perturbations preserve a collar of common positive depth in appropriate nearby charts. The doublet conormals and the actual exterior pressures satisfy (U.1)–(U.2) by N5. We may and do arrange $\alpha_j\to0$ with
$$
    \alpha_j(v_{1j},v_{2j})\longrightarrow (u_1,u_2)
                      \quad\text{strongly in }H^1
                      \text{ after zero extension}.              \tag{U.13}
$$
Indeed the initial unnormalized orthonormal frames have this property in U6 and the chosen frame changes can tend to identity by the small correction bounds. For small spatial diffeomorphisms use strong continuity of changes of variables on a fixed limiting $H^1$ function by smooth approximation and the uniform operator bound of bi-Lipschitz maps. The sequence has the support convergence of Z5 to $\bar S\cup\bar\Omega$, with every compact subset of their interiors eventually included, after the small geometric corrections described above. One can impose this latter property directly by keeping each modification sufficiently small on a finite compact exhaustion at its step.

## U11. Robin, physical exterior and normalization

We supply the estimates for the varying envelopes in addition to the pressure comparison. Write $d_j=\|f_j\|_{L^2(\Sigma_j)}$. For each Robin solution subtract the corresponding resonant mode in (U.1). Its boundary input error is the corresponding component of $-f_j$ and the removed mode has zero value. The imaginary part of the energy identity in (1) thus gives
$$
                  \Phi_j\le c_0^{-1} d_j^2                         \tag{U.14}
$$
when the imaginary part of the impedance dominates $c_0\operatorname{Id}$. This also follows from the positivity formula for $V$ with the error as data.

For the actual physical field $U_{A_j}$ set $t=U_{A_j}|_{\Sigma_j}$ and subtract from its restriction to $Q_j$ its $L^2(Q_j)$ projection onto the full complexified doublet. Denote the remainder by $z_j$. Its trace is $t$, zero on the buried side. Green's identity gives orthogonality of $t$ to both real conormals in (U.1), including their full values before subtracting $g_j$. The exterior difference $U_{A_j}-Z_j$ is the outgoing solution with trace $\widetilde t$ equal to $t$ on $\Sigma_j$ and zero on the opposite face. The zero extension has $H^{1/2}$ norm bounded by $C\|z_j\|_{H^1(Q_j)}$ uniformly by the fixed collar and quadrant argument of Z6. Write $T_j$ for the outgoing Dirichlet to normal derivative map into the exterior, and $q_j$ for the complex pressure. Using the common direction of differentiation, the energy identity of Z6 gives
$$
 \begin{split}
 \|\nabla z_j\|_2^2&\le
       \|z_j\|_2^2+d_j\|t\|_2+C\|t\|_2^2,\\
       0\le\Im\langle\widetilde t,T_j\widetilde t\rangle
              &=\frac{\|F_{A_j}-F_{O_j}\|_{L^2(S^2)}^2}{16\pi^2}
                                                \le d_j\|t\|_2 .
 \end{split}                                                       \tag{U.15}
$$
The bracket is conjugate-linear in its first entry. The part with $q_j$ is bounded by $d_j\|t\|_2$ by orthogonality. For the real upper bound of the exterior map one can use the following uniform form proof. Pull back the truncated exterior problems to the fixed limit charts. The two corner faces are identified by the exact small quadrant changes extended to ambient maps and the other faces by tubular charts, with small Lipschitz norm of the displacement and no change near the truncation sphere. The bounded trace lifts and outgoing inverse thus stay uniform by the form perturbation argument. The exterior operators converge in $H^{1/2}\to H^{-1/2}$ norm in the pairing using the transported measure by the weak form. The map from bounded incoming boundary traces to truncated fields in $L^2$ is compact for the limit and the operators into this space converge by the same argument. In particular its norm on a trace $f$ is at most $\varepsilon\|f\|_{H^{1/2}}+C_\varepsilon\|f\|_{L^2}$ uniformly: otherwise normalize to unit $H^{1/2}$ norm and extract a weak limit with zero $L^2$ trace, contradicting compactness. Green's identity gives the real part of the exterior pairing bounded above by the mass minus gradient energy on the truncated exterior since the outer sphere operator has nonpositive real part. The trace estimate back from that energy controls the $H^{1/2}$ norm. Absorb the small term to obtain the uniform upper bound by $C\|f\|_{L^2}^2$ used in (U.15).

It follows as in Z6 that $\|z_j\|_{H^1(Q_j)}\le C d_j$. Here are the limit arguments explicitly. If the estimate failed normalize the violating subsequence to unit $H^1$ norm, replacing $d_j$ in (U.15) by a sequence tending to zero. Use zero extension in the housing $D_j=O_j\cap\{x<0\}$ across the buried zero face and identify these housings with the fixed limiting $D$. Such maps can be chosen close to identity in Lipschitz norm. Near the circular corner one can use a graph chart fixing the plane and changing the meridian radius by the small difference of the two graphs in the axial variable, with fixed cutoffs. Elsewhere use the tubular charts. These may be kept equal to the identity on compact interior subsets away from the changed boundary neighborhoods as needed, or one may use tests in the original coordinates. Compactness gives a weak energy limit with strong volume $L^2$ convergence and strong $L^2$ trace convergence. The boundary trace extended by zero to the opposite exterior face is bounded in $H^{1/2}$ in the exterior charts and has the same strong $L^2$ limit there. The latter follows also by identifying the faces by their own uniformly convergent smooth charts. The far-field maps converge in operator norm from $H^{1/2}$ traces, by the truncated inverse and the representation on an unchanged enclosing sphere. Thus the normalized flux bound implies zero limiting far field, hence zero limiting trace by Rellich and exterior uniqueness. The plane trace of the zero extension into the housing is already zero almost everywhere.

The limit is supported on $\bar S\cup\bar\Omega$ by the volume convergence. Its restrictions are in the zero-Dirichlet spaces of these separated Lipschitz sets by zero extension across the housing boundary. Compact interior testing gives the Helmholtz equation there. The layer has no eigenvalue at one, and (U.13) gives orthogonality to the **entire** reservoir doublet, hence the limit vanishes. The first inequality of (U.15) contradicts normalization. This proves the estimate. It also covers any subsequence with $d_j=0$ by the same argument or by the exact gluing result. Therefore the physical far fields tend to those of their respective envelopes, and the mirror differences tend to zero by symmetry. The convergence is in every fixed angular derivative norm by the trace bound and the fixed enclosing sphere representation.

Finally represent the removed projection of the physical field as $a_{1j}v_{1j}+a_{2j}v_{2j}$. Pair the conormal identity on two fixed smooth transported tests compactly in the open face, chosen with linearly independent pairings with the two limiting pressures. Such tests exist by the pure-wave independence in Z6. The conormal of $z_j$ on them is $O(d_j)$ by the homogeneous equation and fixed collar lifts; the exterior correction has the same estimate by the trace bound. The two columns of the resulting matrix converge to the two observations of the true pressure pair by (U.2), hence are invertible. Thus $(a_{1j},a_{2j})\to(1,i)$. Equation (U.13) and the estimate for $z_j$ give, uniformly over real phases,
$$
              \alpha_j\|\Re(e^{i\phi}U_{A_j})\|_{L^2(Q_j)}
                                     \longrightarrow1 .            \tag{U.16}
$$
This proves Theorem U. The divergence in (U.16) is compatible with (U.2) and (U.15); taking a limit of these chambers does not give an exact physical pair.

## U12. Scope of the improvement

The same actual pair at each step has log-free true exterior, exact complete pressure jets at the seam, analytic open arm, a complete even doublet at one and small open-face pressure error in an increasing number of actual derivatives. In particular no fixed open cap retains a pressure or far-field gap of the type at the isolated end of F2. The bounded positive collar and spectral gaps identify the remaining loss of compactness with a different part of the geometry. The separated reservoir and the layer in the limit communicate through passages of vanishing clearance. One must still obtain exact vanishing in (U.1) on a **single** legal member or prove that this is impossible. Neither the superimposed edge and pressure conditions nor the convergence of the physical far fields supplies that last step.


# Angular norm for the fixed-grade construction

For integer $s\ge0$ write $A_d^s$ for the space of holomorphic periodic functions on $\Theta_d$ with derivatives through order $s$ continuous and bounded on its closure, real on the real circle when real functions are requested. Use the sum of the uniform norms. This is a Banach algebra. The complex conjugate on the real circle is extended by $f^\#(\theta)=\overline{f(\bar\theta)}$. Take the real Banach space version for real variables. 

## AS2. Constant angular translations of the two problems

Work at the passage from U9 to U10, after fixing one real finite member and the desired starting grade. Constants in the argument may depend on that member, including its physical inverses and frame normalization. Use a smaller signed collar with a buffer inside the one in U8, U10. The supports of the compact negative pulses are well inside it, and the arbitrary smooth joining of the negative wall to the rest of the geometry is outside the support of the translations. There is no translation of the ports or the chamber form constraints.

Write $A_\kappa^j$ for the closed-strip norm of B2, taking derivatives through order $j$. Use it also for the angular variable in the finite mixed graph norms, with the original radial variables real. Outside the translated charts keep the real graph norms. For each fixed $j$ the norm estimates below use a fixed finite number of input derivatives. All statements concern complexification of real pairs and real bilinear formulas. A conjugate appearing on the real circle is continued by $P^\#(\theta)=\overline{P(\bar\theta)}$.

Use the constant translation $\theta\mapsto\theta+\lambda$ in the core, with the radial cutoff of U8 on the fixed flattened charts. For real $\lambda$ this simply reparameterizes the true solutions. For $|\Im\lambda|\le\kappa$ and small real part the pulled-back forms and the solutions have their analytic continuations as in B2 and U8. Choose $\kappa>0$ sufficiently small for those energy inverses. Indeed the displacement changes under this translation are controlled in the form norm by $C|\lambda|$ times fixed low chart norms with one extra derivative. The cutoff terms have the same bound with a fixed collar constant. The inverse is open in this norm. The actual end retuning is computed in the original unshifted real charts. It stays unchanged in the translated systems under real reparameterization, hence under continuation. The same holds for the fixed moment values and the exterior forcing.

Consequently the coefficient estimates E, F1 and K4 hold with $A_\kappa^j$ in the core. In detail, apply the separate zero-side expansion in the exact quadrant chart with translated coefficients. Its transverse leading operator at zero is unchanged, since the translation is constant there. The complex forms are small perturbations in the energy norm, the angular difference quotient estimates are unchanged, and the finite recurrences are complex linear at the step of inversion. The expansion and differentiated remainder estimates hold uniformly on the closed translation rectangle. One can first work on strictly smaller strips with the same estimates, using continuity up to the boundary. For real $\lambda$ the results are the translates of the actual coefficient functions. Holomorphic uniqueness on overlapping angle disks therefore gives precisely their continuation with the claimed bounds. This is the argument of B2 with separate quadrant walls as in U8. The scaled proof of K4 gives the same polynomial dependence on high graph bounds $D$, since the scaled chart remains controlled on the full translation rectangle. A small complex ball of chart variations in these norms gives the quadratic Taylor estimates by the same Cauchy argument as in K4. The angular cutoff need not be analytic as a function of the radial coordinates. No radius of analyticity for a global motion of the reservoir is used.

## AS3. The singular tests on the strip

For the directions of K2, V2 on the fixed U geometry we have, in place of (K.5),
$$
 e^{\kappa|l|}|\widehat{\mathcal E}(l)|
       \le C(1+|l|)^k\delta^{1/3}
                         \|\mathcal V\|_{A_\kappa^{k'}}.            \tag{AS.1}
$$
Here $\mathcal V$ is the list of angular amplitudes and real scalar, $k,k'$ are fixed at the given grade, and $C$ may include polynomial costs in $D$ as in K4. For (K.7) we likewise have
$$
      \|\mathcal E\|_{A_\kappa^j}
                 \le C\delta^{1/3}\|\mathcal V\|_{A_\kappa^{K_j}}.
                                                                  \tag{AS.2}
$$
The principal expression is exactly the same differential expression as K3.

We detail why (AS.1) applies to the actual error, including the bulk term. Amplitude norms through sufficiently many derivatives give
$$
  \sum_m (1+|m|)^q e^{\kappa|m|}|v_m|
                       \le C_q\|v\|_{A_\kappa^{q+2}}
$$
by shifting to the two boundary lines. Thus V2 on the core has the same costs after translation. The real normal speed formula, expressed at the reference parameter $u$, is the variation in the second graph coordinate minus the ratio of the two current coordinate derivatives times the variation in the first. The denominator remains nonzero. In V1 the first coordinate differs from $u$ by flat terms, also for the translated coefficients, and the derivative is one plus flat terms. The model profile can always be kept at the **real reference** parameter $u$, pulling the Laurent and log factors and the Jacobian back to this parameter. Indeed on the physical side of the graph pairing one changes variables to $u$ before applying the moment identities. For a fixed power and log, replacing $s(u)$ by $u$, and $s'(u)$ by one, has a flat error times the corresponding powers and a fixed log bound. This follows from $s(u)/u-1$ being flat and from the power series for the logarithm about one. It is valid on the translated charts with the same finite derivative losses. For $U_*$ in the profile one uses only the unshifted rotational reference. This gives the error integrals of (V.2) and the same finite parts, since the change of lower integration cutoff by a flat amount has no constant term. On the negative side we use the ordinary graph coordinate. No compactly supported smooth dual is being evaluated at a complex radial argument.

The derivative at fixed physical coordinates, expressed on the translated chart, can be defined as the material derivative minus the chart velocity contracted with the physical gradient written in that chart. It obeys the pulled homogeneous equation, with the differentiated boundary data and moment conditions used in G2. For real translations these are ordinary coordinate identities. For complex translations all terms continue holomorphically in each fixed positive-scale problem. Equivalently one can first use smooth motions off the edge and then the cutoff limit of K3. The shifted traces have the $L^2$ bound
$$
        C\delta^{1/2}(1+|\log\delta|)^C\|\mathcal V\|_{A_\kappa^{k'}}
$$
by the pressure factor $O(s)$ with $s$ comparable to the real parameter, and by the scaled profiles. The small end change is the physical one, with the bound of V2 and U7, and the remaining tails away from the core have the same rapid bounds. The derivative therefore has the same $L^2$ bulk estimate on the test collar. For clarity, the transposed bordered and radiation inverses in G2 stay bounded on the translation rectangle. The adjoint $H^2$ bound there follows by the same angular energy argument on nested collars. In the remaining two variables the highest transverse matrix differs from the identity by an arbitrarily small amount on a sufficiently small fixed core, uniformly after translation. For zero face traces one uses the quadrant Laplace estimate by odd reflection and absorbs this difference in the second derivative norm. One can justify the absorption first by solving the localized transverse equation with the small second derivative perturbation by a Neumann series in $H^2$ with a mass term. The lower derivatives and the mixed derivatives with the angle are already $L^2$ data by the energy estimates. On an arbitrarily small fixed core the mass can be taken large enough that the nondivergence perturbation, written in divergence form plus first derivatives, has weak uniqueness there after coefficient extension. For example cut off the perturbation outside the larger core, retaining its small supremum and bounded first derivatives, and use the full quadrant with that mass. This identifies the $H^2$ solution with the localized weak one. Derivative costs can be polynomial as in K4. The conormal trace estimate and duality now give the bulk estimate just as for real translations. Complexification does not change the trace or interior-test supports needed here.

To apply the singular Green computation, put the smooth outer cutoff of the test in the fixed flattened chart, one on a slightly smaller chart. The test can be constructed there by pulling the finite homogeneous expressions back and lifting the final trace errors by interpolation in the fixed quadrant. All the required polar factors in the homogeneous expressions extend after translation. The transverse coordinate pair differs from the flattened one by $O(r^2)$ or less with the scaled derivative estimates of E, so the radius, angle and log are given by their local analytic branches near each real direction, including the endpoints. Cutoff and interpolating factors in the fixed chart need no extension. This gives the same $L^2$ residual bound for the test. More explicitly, for real translations extract the constant of the inner cylinder integral in the original physical radius exactly as in K3. It is a finite differential expression in the translated jets and responses. The arm integrals after removal of their finite Laurent and log parts consist of the higher-order products against the velocities, the flat substitution errors above and the outer tail errors. The higher-order products have the same extra power as in K3 by the uniform E remainders. The cutoff, bulk and remaining integrals can all be expressed over the fixed reference chart, with the just proved uniform bounds. The resulting identity of constants and remainders extends by holomorphic uniqueness in the translation, since those remaining integrals are locally uniformly convergent or bounded $L^2$ pairings. This avoids an interpretation of a physical moving cylinder for nonreal angles. The changes in the lift of the test do not affect the constants, since the trace errors are removed beyond the retained degree.

It follows inductively as in K3 that for the error at a translated argument the pairing with a test $\psi(\theta)$ is bounded by $C\delta^{1/3}$ times the amplitude norm and a fixed finite derivative norm of $\psi$. Lower response errors enter after integration by parts against the finite translated coefficients. For the character $e^{-il\theta}$ on the two boundary lines this gives (AS.1). For the restricted high motions of (K.7), the strong bulk argument uses instead the small first derivative of the movement and its angular derivatives. All are bounded with the same powers on the translated chart. The strong argument of K3 therefore gives (AS.2).



# Analytic signed changes for the true pressure equations

## ST1. Result and issue with radial scale

Use the notation of E, the outer chapters F through N and U, and the constant-strip estimates of AS2–AS3. We keep the complete isolated doublet and the actual same-plane exterior of U. The new problem here is to permit **only a single jointly real analytic signed graph through the edge**, in a neighborhood of the full circle. The two signed arms cannot be independently patched or assigned different flat functions there. This is the regularity forced in a hypothetical match by B, M and N of the edge chapters under their hypotheses.

**Theorem SN.** At every sufficiently high fixed even grade $m$ the actual finite-grade solutions (U.12) of U9, with their strict low pivot conditions, can be approximated by solutions of the **same entire angular equations** $\mathcal F_m=0$ with a real analytic signed wall near the circle and a real analytic connected open positive arm. The fixed first six coefficients, the spectral and framing assertions and the strict real costs in U9 can be retained. The approximation can be as close as prescribed in any fixed finite smooth norms of the graph and frame, with convergence of the true pressures in any requested order $s$ for which U9 uses this grade. One may keep the nonrotation witness on the open positive arm. In particular one can take a sequence with $m\to\infty$ and errors as in (U.2), with analytic signed graphs on each member. This assertion concerns exact angular equations at **finite** radial grade on each member.

The proof gives a local linear response construction which is also applicable apart from this sequence. At a fixed grade the loss in angular frequency of the real graph norms is polynomial. On a small signed complex disk in a fixed chart the loss can be kept below the exponential supplied by a fixed angular strip. In contrast, using analytic versions of profiles of width $|n|^{-D}$ at angular frequency $n$ and continuing those particular profiles to a fixed complex disk could cost vastly more. We match their **responses**, not the profiles. This distinction is needed even with no requirement on the radius as the grade increases.

This chapter supplies the signed chart and the principal table estimate. SK constructs decaying singular tests. SR shows how to replace angular modes of the table by actual analytic shapes. The last chapter SN implements the nonlinear corrections. The statements are local on the real physical geometry, with all ports, retunings and normalization factors of a fixed real member allowed in the constants.

## ST2. The chart

Use F1 scaled coordinates $X,R_c,u,a$, so in particular $\xi=\sqrt2 X=u-a$. The full graph is parameterized near the edge over a fixed rotational reference by
$$
       R_c=R_0(\xi)(1+P(\xi,\theta)),\qquad
       a=A(\xi,\theta),\qquad u=\xi+A(\xi,\theta).
                                                                  \tag{ST.1}
$$
The reference has the fixed first six jets. The scalar $P$ has zero jets through six. We take $\xi$ signed, so $A=O(\xi^3)$ and $1+A_\xi$ stays away from zero in the collar. The first variation of the physical signed graph $h$ at fixed $u$ is
$$
               \dot h(\xi+A,\theta)=
                  \frac{R_0(\xi)}{\sqrt2(1+A_\xi)}
                                       \dot P(\xi,\theta).         \tag{ST.2}
$$
Only real graph representations are needed for the identity. The chart of the moved wall is analytic as a function of the scalar displacement even on a smooth background. On the whole positive reference use the vector $(0,Y)$, $Y=(y,z)/b$ in scaled units, for this scalar. Near and beyond any axial pole we use the regularized angular factors of SR. This vector need not be everywhere normal or transverse on the global surface. Real deformations are small ambient deformations of the reference and the chart is transverse where (ST.2) is used. On the negative side use (ST.1) and join the motions by a non-angular cutoff before the end of a fixed collar, away from the seam and the retuning region.

In the two quadrants take real coordinates $(S,T)\ge0$ and the additive chart of V1, with the two ray parameters given by the positive size of $\xi$. In the exterior for example
$$
      (p,q)=(u,a)=(S+A(S)+A(T),\ T+A(T)+A(S)).
$$
The angle is unchanged and the common angle argument is suppressed. In the chamber
$$
      (p,q)=(-u,a)=(S-A(-S)-A(T),\ T+A(T)+A(-S)).
$$
On the arm $T=0$ this gives the buried wall and on $S=0$ the reflected exposed arm. The charts have identity first jet. Their pullbacks, including angular shifts with a cutoff as in AS2, use fixed coordinates. They are uniformly invertible near the edge. The conjugated differential expression in these charts has constant leading part
$$
                 \partial_S^2+\partial_T^2+\partial_\theta^2
                                                                  \tag{ST.3}
$$
at zero. In fact $R_c=1$ there and F1 gives the lower scalar term and the variable angular coefficient. Use throughout the real two-phase pair and the full F1 operator, with the signs in K3.

At a fixed grade use the spaces $A_\kappa^j$ of AS2 in the core, and real norms elsewhere. Use fixed collars with buffers, with the constant translation near the edge cut off inside the region with these angular norms. We assume sufficiently many fixed derivative bounds as stipulated in the proof, independent of the running Newton index. All constants below can be chosen uniform for $0<\kappa\le\kappa_*$ if the same bounds, the low physical inverse neighborhoods and the scalar pivot margins hold. The E estimates in this chart apply by composing the finite expansions with the smooth additive substitution. One can also pull back the equation directly, with the same leading transverse operator on every shifted chart. At each order the new terms from the substitution involve only previous orders. The inverse formal substitution recovers the original free coefficients, whose finite expressions use (ST.1) and derivatives at zero. We use the original normalization of K1. This also proves the AS2 extraction and finite-norm analytic estimates for the new chart. Neither angular translation nor differentiation in the shape parameters requires taking a smooth compactly supported function at a complex value of $\xi$.

## ST3. Compact auxiliary table on the fixed parameter

In K2 take the independent finite signed moments, log moments and direct jets through the required orders, expressed as a vector $\mathcal V$ of angular functions. Equivalently these are the $P,U$ moment labels of K2 and the signed jet labels of that chapter, with the fixed vanishing prescriptions for the additional log powers. The basis velocity will be treated exactly and can be omitted here. We first change the prescription to that of a finite list of **scalar** profiles in $\xi$. Denote the new labels by $B(\theta)\mathcal V(\theta)$.

To define $B$, prescribe the ordinary signed jets of $\dot P$ through $m+3$ by (ST.2) and Taylor inversion at zero. This is a triangular transformation with nonzero diagonal and keeps the jets through six zero. For either arm let $x=|\xi|$ and $s=|u|=x+O(x^3)$. Then
$$
        \dot h\,ds=\frac{R_0(\xi)}{\sqrt2}\dot P\,dx .
$$
Expand $s^{-j}(\log s)^k R_0(\xi)/\sqrt2$ in powers and log powers of $x$ through order zero. The constant term convention for the integral with lower cutoff $s=\epsilon$ includes the change from $x=\epsilon$ to the exact inverse endpoint. This change is determined by the jets already prescribed: use $x(\epsilon)=\epsilon+O(\epsilon^3)$ in the elementary antiderivatives of the Laurent and log terms. The remaining integral of higher powers at this short interval has no constant. Thus the desired table of physical moments is a triangular linear combination of the corresponding scalar moments in $x$, plus known finite linear functions of the jets, up to the discarded positive powers. The diagonal is $R_0(0)/\sqrt2\ne0$ for every $(j,k)$. There are no higher log powers since $\log s=\log x+\log(s/x)$. Use all moment indices $0,\ldots,m$ and all the finitely many log powers of K2. Solve this triangular system for the scalar labels. This defines $B$ by finite jet operations on the current background, hence with closed-strip estimates through every specified fixed number of derivatives from finitely many graph derivatives. For the two arm values the fixed invertible change between signed moments and $P,U$ labels does not affect this reasoning.

For a single scalar label let $\psi_\delta(\xi)$ be the compact profile of K2 at scale $\delta$, formed in $\xi$ by the very same real dual construction. There are finitely many such templates at the given grade. They are supported in $|\xi|\le 2\delta$, smooth, polynomial of fixed degree near zero (on $|\xi|<c\delta$), and
$$
  |\psi_\delta|\le C\delta^{-1}(1+|\log\delta|)^C,\qquad
  |\partial_\xi^j\psi_\delta|
                  \le C_j\delta^{-1-j}(1+|\log\delta|)^C.         \tag{ST.4}
$$
The polynomial at zero is either zero or a single signed monomial with fixed coefficient. All constants in this use of K2 are fixed by the finite table. Each label can have its own scale. Indeed the finite part and prescribed moment operations are linear and independent of the support scale.

Let $\mathcal A$ denote the principal expression of K3 before the substitutions (L.1). In the new labels use the principal response of the scalar table, denoted $\mathcal A_\xi$. This can be computed directly by the forward moment and jet transformation, so
$$
                          \mathcal A_\xi B=\mathcal A.             \tag{ST.5}
$$
For one scalar label with amplitude $e^{in\theta}$ let $\mathcal E_{n,\delta}$ be the true linear response minus $\mathcal A_\xi$ on that input. The true response includes the retuning. For every prescribed integer $a\ge0$,
$$
 \left|\widehat{\mathcal E_{n,\delta}}(k)\right| e^{\kappa |k|}
     \le C_a\,e^{\kappa |n|}\,
          \delta^{1/3}(1+|k|)^{b_*}(1+|k-n|)^{-a},                   \tag{ST.6}
$$
where $b_*$ is fixed independently of $a$. Here $k,n$ are signed angular integers, unrelated to the physical wave number. In modal estimates we use the complex-linear continuation of the real derivative. For noneven input one may keep the differentiated bordered systems with independent matrix defect variables. Equivalently, at an even background project the input to its even part for retuning: the derivative of each entry of the even block on the odd part is zero by parity, since both modes are even. The three real controls solve the full block derivative to first order. Therefore the homogeneous differentiated equations used below do hold linearly for a single frequency. The final movements are real even throughout.

Here is the proof of (ST.6). For $a=0$ use (AS.1) and its proof directly with the scalar profiles. No angular derivative loss on the input is needed in this compact constant-parameter version. The physical arm term is a product of the undifferentiated velocity, current pressure and the conormal of the test. The error from discarding positive powers in the moment conversion is bounded by
$C\int_0^{2\delta}x(1+|\log x|)^C|\psi_\delta(\pm x)|\,dx$,
which is $O(\delta^{1/3})$. The finite cylinder terms are included as in K3, and lower errors are paired after transferring their fixed differential operators to the test. Thus all angular derivatives in the weak bound fall on the test or on background coefficients. The bulk term uses the $L^2$ bound of G2, AS3 from the boundary data of size $C\sqrt\delta(1+|\log\delta|)^C$ in $L^2$. This holds after the angular translation with the factor $e^{\kappa|n|}$. The physical derivative of the retuning parameters costs $C\delta^2(1+|\log\delta|)^C$ by the two individual pressure factors $O(x)$ in the Hadamard formula.

To get the separation factor take a translation $\lambda$ on the core with the same cutoff as AS2. Multiply each translated shape variation by $e^{-in\lambda}$. Its prescribed scalar trace there is now $e^{in\theta}\psi_\delta(\xi)$ independent of $\lambda$. In all differentiated equations this factor also multiplies the retuning derivative. The latter is computed by the real integral of the scalar trace times a smooth density $O(x^2)$, with the same bound after any fixed number of angular derivatives. Integration by parts on the real circle gives the preceding retuning bound with any fixed factor $(1+|n|)^{-a}$ needed for differentiating the phase. The phase-adjusted derivatives therefore have the same weak bounds after any $a$ derivatives with respect to the real part of $\lambda$, with an extra factor at most $\max(1,|e^{-in\lambda}|)$ on the shifted lines.

To verify this for the bulk term, use the shifted adjoint test for an arbitrary fixed $L^2$ forcing. Differentiation of the inverse identity gives bounded energy norms of the adjoint derivatives. The local $H^2$ induction in G2 and Y14 applies on successively nested slightly larger collars. The differentiated coefficients on the earlier $H^2$ solutions give $L^2$ right sides, the cutoff commutators use only first derivatives of the solution and the conormal traces stay bounded. In the explicit tests and discarded terms the additional derivatives act only on background factors. They add no derivatives on the character of the test and no radial scale loss. The same induction applies to lower response errors after transferring their fixed angular operators to the test. These arguments use sufficiently many fixed background derivatives for each $a$.

On a real translation the $k$th coefficient of the phase-adjusted error is $e^{i(k-n)\lambda}\widehat{\mathcal E_{n,\delta}}(k)$. The identity continues to the closed rectangle. Differentiation gives the separation powers. Choose $\Im\lambda=-\kappa\,\mathrm{sgn}(k)$. Converting back to $e^{\kappa|k|}|\widehat{\mathcal E_{n,\delta}}(k)|$ now costs at most $\max(1,|e^{in\lambda}|)\le e^{\kappa|n|}$. This proves (ST.6).

The same reasoning for the full response of a compact profile $e^{in\theta}H(\xi)$ gives
$$
  |\widehat{D\mathcal F_m[H e^{in\theta}]}(k)| e^{\kappa |k|}
    \le C_a e^{\kappa |n|}(1+|k-n|)^{-a}
                  (1+|n|)^{b_1}\|H\|_{C^{b_1}},                 \tag{ST.7}
$$
with fixed $b_1$ independent of $a$. Here the profile has zero jets through six and is supported entirely inside the translated core. Use the finite-order material extraction of AS2 instead of the weak pairing. The shape term with the phase removed is fixed. Every translation derivative on the forms hits the background coefficients or the end term just treated. For detail, the equations for the vector of translation derivatives through $a$ have the original operator on the diagonal, with differentiated coefficients on earlier components. On the inner collar the diagonal transverse part (ST.3) is unchanged and its translation derivatives vanish. The same strip recurrence of E applies component by component using the differentiated coefficients on the previous expansions and remainders at the same finite transverse and angular orders. Equivalently, the extraction with profile fixed is analytic in the translated chart inputs and outer form data in the finite norms of K4. Derivatives in those inputs have bounds by the inverse and Cauchy estimates, without increasing the order of the norm **on the profile**. The chain rule then needs additional derivatives only of the background. This proves (ST.7).


# Scaled singular tests for one true angular coefficient

## SK1. A decaying local parametrix

Use ST. Fix an even free degree $\mu\le m$ and a large nonzero output frequency $k$. Put $K=|k|$, $\sigma=\mathrm{sgn}(k)$, $Z=(KS,KT)$ and $r=|Z|$. Let $\phi$ be the angle in this quadrant. Use the conjugated differential expression $\mathcal L$ of F1 in the exact additive chart of ST2. It is symmetric for the bilinear Green formula with its pulled-back density. The same formal identities hold on the shifted charts of ST2 by continuation. Conjugate by $e^{-ik\theta}$ and divide by $K^2$. Taylor expansion in $1/K$ gives
$$
     \mathcal L_0+\sum_{j=1}^J K^{-j}\mathcal L_j
                        +\mathcal R_{J,K},
                \qquad \mathcal L_0=\Delta_Z-1 .                \tag{SK.1}
$$
Each $\mathcal L_j$ is a finite sum of monomials in $Z$ times derivatives in $Z,\theta$ of total order at most two, with angular coefficients from a finite number of graph jets. On a homogeneous term of degree $v$ in $Z$ every such monomial produces degree at least $v+j-2$. Indeed a derivative in $S,T$ contributes a factor $K$, an angular derivative of the exponential contributes $K$ and an angular derivative on the amplitude contributes none. For a polynomial coefficient of degree $a$ paired with $b$ derivatives in $Z$ and $c$ powers from the exponential we have $j=a+2-b-c$. Its degree change is $a-b=j-2+c$. The same degree bounds for Taylor remainders hold with one further power, with uniform constants in the fixed finite chart norms. This proves (SK.1), including the use of (ST.3).

For any fixed $J\ge\mu+3$ there is a test of the form
$$
  \Psi=e^{-ik\theta}K^\mu\,\chi(S,T)
                  \sum_{j=0}^{J} K^{-j} V_j(Z,\theta),            \tag{SK.2}
$$
zero on the sides, with $\chi$ a fixed cutoff in the core equal to one nearer zero. Its singular part starts with
$$
           e^{-ik\theta}|(S,T)|^{-\mu}\sin(\mu\phi)
$$
and all remaining terms have strictly higher integral degrees with possible log powers. Its residual on the whole core has
$$
                  \|\mathcal L\Psi\|_{L^2}\le C_J K^{\mu-J}.
                                                                  \tag{SK.3}
$$
For each $j$, $V_j$ is a sum of a finite list of universal functions of $Z$ times smooth angular coefficients. The list depends only on the fixed orders, the sign and the quadrant calculation. At infinity all its functions and derivatives through any specified fixed order decay exponentially. At zero they have power and log expansions to any required fixed order with scaled differentiated remainders, with no powers below $-\mu$. In particular the normal derivatives on the scaled straight sides are bounded by
$C r^{-\mu-1}(1+|\log r|)^C$ near zero, also after any specified number of $r\partial_r$ derivatives. These estimates and (SK.3) are uniform on the translation rectangle under the corresponding fixed background bounds.

To construct the list, solve successively
$$
     (\Delta_Z-1)V_j=-\sum_{i=1}^j\mathcal L_i V_{j-i}.           \tag{SK.4}
$$
At $j=0$ start with the specified leading harmonic and at $j>0$ add no initial singular harmonic. At each step the forcing separates into finitely many radial-angular functions of $Z$ and coefficients depending only on $\theta$. Here are details of the scalar solve on the infinite quadrant. Remove the singular terms of the forcing near zero by the ordinary power-log recurrence for $\Delta_Z$. At degree $v$ the angular operator is $\partial_\phi^2+v^2$ on the zero-side interval. On the sine kernel, when present, use the primitive for $2v\partial_{\log r}+\partial_{\log r}^2$ with zero constant. There is no kernel at $v=0$. On its complement invert the angular operator down the finite log polynomial, as in E. The mass term $-1$ feeds only later orders. For $j=0$ do this on the residual of the leading term. For $j>0$ (SK.1) shows the required degrees are strictly greater than $-\mu$. Continue until the remaining forcing is $L^2$ near zero, and cut off the subtracted terms there. Solve for the regular part in $H^1_0$ on the infinite quadrant by the coercive form for $-\Delta_Z+1$. Forcings at infinity are exponentially decaying by induction. The regular solution has an exponentially weighted energy estimate: test with its conjugate times $e^{2\alpha\min(r,R)}$ for small fixed positive $\alpha$, absorb the derivative of the weight by the energy and let $R$ increase. Ordinary interior and flat-side estimates on unit boxes give exponential bounds for the fixed derivatives, with the rate reduced if necessary. The use of a cutoff in the initial subtraction and the coercive inverse specifies linear choices throughout.

For the expansion of this regular part one can continue the same formal subtraction to any needed order, taking more terms in the preceding forcings. All terms further subtracted can be taken of positive degree. To see the remainder estimate, after cutting off near zero write the equation in the log radius with leading part $\partial_{\log r}^2+\partial_\phi^2$ and a factor $r^2$ for the mass and forcing. The energy solution starts on the unweighted strip by the angular Poincaré inequality. The Dirichlet sine expansion and the half-integer weight shifts of E extract the positive free degrees, adding the just computed particular powers and logs at each step. In detail a single sine component of frequency $2h$ is inverted by the exponential kernel of $(\partial_{\log r}^2-4h^2)$, with the crossed pole yielding the homogeneous power. Away from the integral exponents the weighted strip estimates are uniform over the frequencies, as in E, and local estimates on enlarged annuli supply scaled derivative bounds up to the faces. The forcing here has exactly these finite expansions with differentiated remainders by the induction in (SK.4). This proves the claims at zero. The construction uses only a finite list at fixed orders, since the coefficient multiplications and differentiations in (SK.4) are finite and the quadrant inverse at each step is independent of the angular coefficients.

In (SK.1) applied to (SK.2) all terms through $K^{-J}$ cancel where the cutoff is one. For $i+j\ge J+1$ the forcing $\mathcal L_i V_j$ is square integrable at zero. Indeed the singular powers of $V_j$ start no earlier than $\min(j-\mu,2)$ by the same induction and the first positive free frequency two. Thus the worst resulting degree is at least $\min(i+j-\mu-2,i)$ for $i\ge1$, and the discarded Taylor remainders have the corresponding bound. At infinity the fixed polynomial factors times exponential decay are harmless. The physical prefactor $K^{\mu+2}$, the first omitted power $K^{-J-1}$ and the $L^2$ rescaling $K^{-1}$ give (SK.3). Differentiations of $\chi$ cost less than every fixed inverse power by exponential decay.

## SK2. Pairing against a difference of two shapes

The comparison in SR is made for two scalar directions whose difference $H$ has all signed jets through a large fixed order zero. Take that order at least $m+4$. Both are multiplied by $e^{in\theta}$ and are compact in the translated core for the present computation. Use the difference of their actual Eulerian responses $Y_*$, for one component at a time. The physical retuning is included. The interior equation is homogeneous and its two boundary values are products of $H(\pm x)e^{in\theta}$ with the actual pressure and the smooth scalar velocity factor. In this paragraph $x$ denotes $|\xi|$ and the choice of sign accounts for the buried or the exposed ray. It is not the physical axial coordinate. Use the real angular variation before complex continuation, as in ST3.

Pair $\Psi$ of (SK.2) against this field by the bilinear Green identity on the sector outside a small circle in the fixed chart. The two ray integrals converge absolutely at zero. Besides the bulk term of size at most
$$
                      C_J K^{\mu-J}\|Y_*\|_{L^2},                 \tag{SK.5}
$$
the resulting identity has a nonzero fixed multiple of $\widehat{\dot y_\mu}(k)$ and terms involving only the lower degree responses. Indeed the difference graph jets vanish to the required order and the fixed-coordinate expansion of $Y_*$ is obtained by varying the free data only through degree $\mu$. This uses the moving-chart derivative argument of K3. In the $(S,T)$ coordinates the change of normalization is triangular with the identity on its top harmonic, since the chart has identity first jet. On the inner cylinder, the constant from the leading test and the free degree-$\mu$ term is $-(\mu\pi/2)\int e^{-ik\theta}\dot y_\mu\,d\theta$ for the pairing convention of K3. The density and leading transverse matrix equal their ordinary quadrant values at zero. Other terms of total degree zero use only lower free derivatives after variation. Potential negative powers or log divergences cannot change this identity of constant terms, since the exact bulk and arm integrals have limits. The lower terms are angular integrals against $e^{-ik\theta}$ of finite differential expressions in the lower responses multiplied by background coefficients. Their orders and powers of $K$ are bounded by a constant depending on $m$ **independently of $J$**, with $J\ge m+3$. Indeed only test degrees $\le-2$ can enter this calculation for the degree-two start. By SK1 those are already fixed by the first $m$ recursions. The factors $\log K$ from the substitution $\log r=\log K+\log |(S,T)|$ cost fixed powers as well. On a translated chart the same conclusion holds for the coefficients there, with uniform bounds on the multiplying functions.

We record the form of the two ray integrals. A tangential derivative of the zero test vanishes on the ray, so only the scaled normal derivative of $V_j$ is needed. The remaining coefficient, including pressure, density and the scalar velocity factor, has a finite expansion in $x$ starting at degree one by E and the wall charts. Thus, up to an error controlled below, each contribution is a finite sum of angular coefficients paired against $e^{i(n-k)\theta}$ times
$$
 K^{\mu+1-j}
       \int_0^\infty H(\pm x)\,
              x^v(\log x)^p\,D_j(Kx)\,dx,
                  \qquad v\ge1,\quad p\ge0.                      \tag{SK.6}
$$
Here $D_j$ is one of the scaled side derivatives of the universal functions in SK1, for the sign of $k$ in use. Constants, signs and angular coefficients in front of these expressions can be different for the two rays and the two problems. We will match every radial integral individually. The cutoff at a fixed positive radius in (SK.2) makes only rapidly small errors for a profile bounded by a polynomial in $|n|$ in the range $K\asymp |n|$. If the expansion is kept up to a remainder $O(x^L)$ with $L>\mu$, that error has bound
$$
               C_{L,J} K^{\mu-L} \|H\|_\infty
                                                                  \tag{SK.7}
$$
by integration in $Kx$, with all angular factors bounded. The E estimates yield this bound by keeping sufficiently many terms. At a translated argument the known oscillatory amplitude also costs the factor $|e^{in\lambda}|$. Equations (SK.5)–(SK.7) concern the true domains. The exponential decay of the test takes place in the two-dimensional scaled transverse variables, with angular frequency included through (SK.1), not in a postulated decay of the physical field.


# Entire radial profiles realizing the two-sided table to high precision

## SR1. A finite linear problem on the real axis

Use ST–SK. Write $N=|n|$ for an input frequency, initially large, and fix a positive constant $A_*$, however small. The profiles below are entire functions of the **scaled signed** argument $t=N\xi$, of exponential type at most $A_*$. We prove that their response can replace that of the compact table to any fixed inverse power of $N$, in the actual two quadrants together. Fix the radial exponent $D>1$ in $\delta=N^{-D}$ for the compact table. All powers below can depend on $D,m$.

Use the real vector space of functions
$$
           H(t)=\int_{-A_*}^{A_*} e^{i\lambda t}v(\lambda)\,d\lambda,
        \qquad v\in C^\infty_c((-A_*,A_*)),\
                         v(-\lambda)=\overline{v(\lambda)} .      \tag{SR.1}
$$
They are rapidly decreasing on the real axis with all derivatives, by integration by parts. Consider a finite list of functionals consisting of jets at zero through an integer $L_0\ge m+4$ and integrals
$$
  \int_0^\infty
     [H(\pm t)-\mathcal J_{L_0}H(\pm t)]\,
        t^v(\log t)^p\, (t\partial_t)^a D_j(t)\,dt ,             \tag{SR.2}
$$
where $\mathcal J_{L_0}$ denotes the Taylor polynomial at zero, $v\ge1$ and $p,a\ge0$ are integers, and the $D_j$ are from (SK.6), for either side, both quadrants, all required degrees and both signs. Take real and imaginary parts where needed. Each integral converges by SK1. The image on (SR.1) is the **whole** image of the list on real compactly supported smooth functions. Indeed an annihilating real combination gives a distribution whose value on $e^{i\lambda t}$ is holomorphic on some strip about the real axis. Use the subtractions at zero and exponential decay at infinity to see this directly under the integral. Vanishing on (SR.1) implies that this holomorphic function is zero on $(-A_*,A_*)$ by complexification and arbitrary compactly supported test inputs there. It is then zero on the entire real axis. Fourier inversion on a smooth compactly supported input proves the claim: the exchanges are justified by the Taylor remainder estimate at zero, which costs at most a fixed power of $1+|\lambda|$ for real frequencies, and the exponential bounds at infinity. Conversely cutting off at increasing radii shows the image on (SR.1) belongs to that same finite-dimensional image. Fix a right inverse on the image using a finite basis of (SR.1). No lower bound for $A_*$ enters this surjectivity argument. Its constants can depend on $A_*$ and the list.

For the scaled profile $\psi_\delta(t/N)$ of any one compact label in ST3 choose $H_N$ in this fixed finite span with exactly the same list values. Its expansion coefficients in that span are bounded by
$$
                     C N^{B},                                    \tag{SR.3}
$$
where the exponent $B$ can be chosen depending on $D,m$ alone, **before** specifying how many tests, how many Taylor corrections in the arguments or how high an accuracy to use. To verify this, near zero, up to $t=cN\delta$, the compact template equals its fixed polynomial with the variable divided by $N$. The jets at zero are bounded and the difference inside (SR.2) vanishes there. On $cN\delta\le t\le1$ use (ST.4) and the worst allowed singular power $t^{-m-1}$, with any finite log powers, for all the derivatives $(t\partial_t)^a D_j$. The log powers cost at most an additional $C N$, with the constant allowed to depend on the final list. On $t\ge1$ use the exponential bounds. Thus $B=D+(D-1)(m+2)+4$ suffices after enlarging constants. This explains the order of choices. The very large constants of the finite right inverse need not be uniform over different grades.

## SR2. Comparison at a high input frequency

Let $\chi_c$ be a compact radial cutoff equal to one on a smaller common collar and supported entirely in the core. For any fixed integers $r_*,p_*>0$ we can arrange
$$
 \sum_k (1+|k|)^{r_*} e^{\kappa|k|}
  \left|\widehat{D\mathcal F_m
       [e^{in\theta}(\chi_c H_N(N\,\cdot)-\psi_\delta)]}(k)\right|
                \le C N^{-p_*}e^{\kappa|n|}.                    \tag{SR.4}
$$
The derivative here uses the chart (ST.1), the retuning and zero basis velocity. The list determining $H_N$ will be fixed independent of $N$ and of the current background in the stated neighborhoods.

First consider the individual free variations $\dot y_\mu$ for the difference of these two compactly supported changes. The coarse estimate (ST.7) applies separately to each such extraction by its proof. The profile norm there has at most a fixed polynomial cost $N^{B'}$ from (ST.4) and (SR.3), with exponent independent of the final accuracy. For
$$
                             |k-n|>\sqrt N
$$
we can therefore sum with any prescribed fixed number of polynomial weights and obtain any prescribed fixed inverse power by choosing the separation exponent of (ST.7) large enough. For detail, $1+|k|\le (1+N)(1+|k-n|)$, and summing $(1+|k-n|)^{-a+r}$ outside this range has cost $C_{a,r} N^{(1-a+r)/2}$ for $a>r+1$.

In the remaining band $K=|k|\asymp N$, use the test of SK. On the translation line $\Im\lambda=-\kappa\,\mathrm{sgn}(k)$ the field variation in (SK.5) costs at most $C N^{B''}e^{\kappa|n|}$ in local $L^2$, with $B''$ independent of the desired accuracy. Indeed the pulled-back energy derivative needs only the first derivative of the motion and the Eulerian correction uses the gradient of the baseline. Real retuning is bounded by the same polynomial. This also follows directly from the shifted bordered system. Thus by taking $J$ large the bulk term is smaller than any prescribed inverse power, times this angular factor. Choose the order $L$ in (SK.7) likewise. In the remaining integrals of (SK.6) one may omit the cutoff on $H_N$ with a rapidly small error by the exponential decay of the kernel, since $K\asymp N$. The change $t=Nx$ reduces them to linear combinations of the integrals of the difference
$$
                         H_N(\pm t)-\psi_\delta(\pm t/N)
$$
against $t^v(\log t)^p D_j(\alpha t)$ with $\alpha=K/N$. The outer powers of $K,N$ cost at most $C N^{m+1}$ allowing for all fixed powers of $\log N$. The signs cover the two rays independently. The difference has zero Taylor coefficients through $L_0$. Expand $D_j(\alpha t)$ in $\log\alpha$ at zero. Its coefficients are precisely the scaled derivatives in (SR.2). Match the corresponding finite list, including all logarithms from $\log x=\log t-\log N$. Every retained integral of the difference is then **zero**.

If the first omitted order is $P$, the remainder integral costs at most
$$
                         C_P N^{-P/2} N^B .                       \tag{SR.5}
$$
Indeed $|\log\alpha|\le C N^{-1/2}$. The scaled kernel derivatives for $1/2\le\alpha\le2$ obey the same bounds at zero and infinity. Subtract the common Taylor polynomial on each input separately. For the compact input the proof of (SR.3) applies with these bounds. For $H_N$ use its fixed finite basis with coefficients (SR.3), including the ordinary Taylor remainder near zero. This proves (SR.5) and allows $P$ to be chosen after the needed accuracy. The shifted angular coefficients in front are bounded with the input factor at most $e^{\kappa |n|}$.

Finally use the lower responses in SK2 inductively, starting at degree two. More explicitly, prescribe a large target inverse exponent for the individual coefficients at the largest degree. Prescribe a still larger exponent at every preceding even degree, increasing it by more than the total fixed differential order, powers of $K$, polynomial weights and a mode-count allowance in SK2. All these losses are fixed by $m$. Use $J,L,P$ sufficient for the largest of these finitely many requirements, and the union of the corresponding lists in SR1. At each degree the already obtained lower bound on the *rate of decay* in the weighted Fourier sum bounds every lower response on the shifted lines, including the required derivatives. Inserting these bounds into the inner cylinder identity and summing the $O(\sqrt N+1)$ near frequencies gives the stated rate at the new degree. The comparison jets through $m+3$ were matched identically by the list. The derivatives of the other rows of $\mathcal F_m$ are finite differential expressions in these free variations and jets, with multiplication by fixed smooth strip functions. A product is bounded in the weighted Fourier sum by convolution, using $e^{\kappa|i+j|}\le e^{\kappa|i|}e^{\kappa|j|}$, and the multiplier sum uses two additional fixed derivatives. Including these fixed losses gives (SR.4).

## SR3. Genuine analytic scalar velocities

The high-mode velocity actually used in place of $\chi_c H_N(N\xi)e^{in\theta}$ on the collar and on the entire positive arm is
$$
  H_N(N\xi)
    \left(\frac{z+i\,\mathrm{sgn}(n)y}
                {b\sqrt{R_c^2+\xi^{2L_1}}}\right)^{|n|}.          \tag{SR.6}
$$
The coordinates on the right are those of the **reference**. $L_1$ is a sufficiently large fixed positive integer. The denominator is positive on the real positive surface, including the poles, since these lie at $\xi>0$. On the signed collar $R_c=R_0(\xi)$ and the angular factor is $e^{in\theta-N\sigma_1(\xi)}$, where
$$
           \sigma_1(\xi)=\tfrac12\log(1+\xi^{2L_1}/R_0(\xi)^2).
$$
Use the fixed join cutoff on the negative side outside the smaller collar. The profile is real after combining conjugate modes; take the same $H_N$ for the two signs by matching both lists. Real even data are thereby respected.

The change from the compact $H_N$ costs arbitrarily high fixed inverse powers in (SR.4) by choosing $L_1$ large. To see this, at any fixed finite derivative order $j$ the scalar difference on the collar uses derivatives of $e^{-N\sigma_1}-1$ through $j$. Each is bounded by $C_j(1+N)^{j+1}|\xi|^{2L_1-j}$ for $j<2L_1$, by the real exponential bound and the product rule. For derivatives in $\xi$ of $H_N(N\xi)$ one has
$$
                 C_{j,M} N^{B+j}(1+N|\xi|)^{-M}
$$
with any $M$ by (SR.1)–(SR.3). Thus the difference costs $C_j N^{B+3j+1-2L_1}$ or less, apart from angular factors and the fixed cutoff terms away from zero. The angular factor costs at most $(1+N)^j e^{\kappa|n|}$ in the strip norm. Increase $L_1$ after fixing the number of derivatives needed for the bounded finite extraction into (SR.4), with two surplus angular derivatives. On compact parts off the collar $|\xi|$ has a positive lower bound. The angular base in (SR.6) has modulus at most one, its real derivatives on the reference cost fixed polynomial powers of $N$ even at the axis, and the radial factor and all its fixed derivatives beat those powers. This includes the negative join and the region where the earlier cutoff is removed. The translated fields use only low real form bounds away from the translated collar. We have therefore retained (SR.4) with this genuine velocity. The jets through six stay exactly zero.

Each high-mode scalar is analytic in a complex signed disk about zero. On a sufficiently small disk $|\xi|<r_a$ in an analytic reference chart, its modulus, including the angular factor on $|\Im\theta|\le \kappa'$ there, is at most
$$
                     C N^B\exp\big[
           N(\kappa'+A_*r_a+C r_a^{2L_1})\big].                 \tag{SR.7}
$$
This is the elementary bound from (SR.1) and the analytic formula for $\sigma_1$. Thus the extra exponent may be taken strictly below any fixed positive amount, by choosing the disk small. This is a single disk for all frequencies. On every compact positive reference patch the scalar likewise has an analytic continuation with bound $C N^B e^{\eta N}$ for any prescribed $\eta>0$ after choosing a sufficiently small complex neighborhood. Use the strict real positivity of the denominator and continuity of the base, whose real modulus is at most one, and the small imaginary part of $\xi$ in (SR.1). Fixed angular or real chart derivatives of these velocities cost at most polynomial powers of $N$ times their elementary strip weights. Polynomial radial costs on the real parameter are independent of any analyticity of the current **varied** physical wall.

## SR4. Small smoothing error for the entire table

Write $\mathcal W_\kappa$ for the space with norm $\sum_n e^{\kappa|n|}|v_n|$, on each of the finitely many scalar labels. Given any fixed integer $r_*>0$ and tolerance $\eta_*>0$, the high modes and finitely many low modes can be implemented so that for their linear map $\mathcal P$ into actual scalar changes,
$$
     D\mathcal F_m\,\mathcal P=\mathcal A_\xi+\mathcal E,\qquad
     \|\mathcal E\|_{\mathcal W_\kappa\to A_\kappa^{r_*}}
                                 \le\eta_* .                     \tag{SR.8}
$$
This is first an identity on finite angular lists. The bounds and linear extension on narrower strips suffice for infinite lists.

In fact choose $D$ in $\delta=N^{-D}$ large enough for (ST.6) summed with weights $(1+|k|)^{r_*}$ to give $C N^{-2}e^{\kappa|n|}$ for a single mode, using a sufficiently high separation power. The exponent $b_*$ of (ST.6) is independent of that power. Choose (SR.4) and (SR.6) with $p_*\ge2$. Then every mode with $|n|\ge N_0$ meets the required bound on increasing the fixed threshold $N_0$. Constants may depend on the profile list, but that list was fixed before the threshold. For $|n|<N_0$ choose a sufficiently small fixed compact scale for (ST.6) at those finitely many inputs. Replace each such scalar by an analytic approximation with the same factor as (SR.6) and a polynomial in $\xi$ vanishing through order six. This approximation is available in every prescribed finite real norm. Indeed divide the compact target in the collar by $\xi^7$ and by $e^{-|n|\sigma_1(\xi)}$, extend by zero outside its support and approximate on a real interval covering the whole positive arm and the signed collar by polynomials with the requisite derivatives. Polynomial approximation with derivatives follows by approximating the highest derivative and integrating with the fixed initial values. Multiply back by $\xi^7$ and the angular factor, taking the factor one for $n=0$. The small support can be chosen so that sufficiently small positive $\xi$ on the reference occurs only in the seam chart. Use the same joins on the negative collar. The resulting approximation has the required scalar norm at the shifted angles too, with fixed finite constants. AS2 then gives the small response error, including retuning. These real approximations and constants can be chosen uniformly near a fixed smooth rotational reference in the necessary finite real norms, by first using the limiting reference and then continuity. This proves (SR.8).

The order of the constants is useful. At fixed $m,r_*$ the integer derivative orders in these arguments are finite. The power $D$, the required high comparison orders and the exponent $B$ can be chosen before the large fixed background bounds used in the estimates. Thereafter (SR.8) holds uniformly for backgrounds with those bounds on the relevant closed strips and with the common low inverse neighborhoods. The constants and low-mode thresholds can be chosen independently of small $\kappa$ under these hypotheses. In particular the amplitudes of a real angular direction are never estimated by dividing by a shrinking analytic radius in the meridian variable.


# Nonlinear implementation while retaining an analytic signed graph

## SN1. The corrected derivative

We prove Theorem SN of ST1. Use the current true graph, frame and retuned system, with the low pivot assumptions of U9 and the fixed finite bounds in ST–SR. Denote the full finite residual by $\mathcal F_m$. Its inputs in this chapter are the scalar chart and the current real frame, with the internal end controls solved as in U7. Regard the real scalar basis velocity $i\mu_0 B_{\rm fr}$ of W2 as part of the direction list and include it exactly in the physical implementation and principal maps. Thus (ST.5) and (SR.8) have the evident extensions with this scalar, the error on its direction alone being zero. The matrix of labels $B$ in (ST.5) is distinct from the frame matrix $B_{\rm fr}$.

Use $\mathcal A^*$ for the principal map of K3 with the substitutions (L.1) after differentiation. The finite triangular solution of W2, H, J and L through grade $m$ gives at some fixed $r_*$ a real linear right inverse
$$
                 \mathcal R:A_\kappa^{r_*}\longrightarrow
                                 \mathcal W_\kappa,\qquad
                           \mathcal A^*\mathcal R=1.               \tag{SN.1}
$$
Here $A_\kappa^{r_*}$ uses all rows, with the specified real even symmetry, and $\mathcal W_\kappa$ includes the basis scalar. To verify these norms without relying on trigonometric truncation, use the explicit endpoint primitive formulas of W2 and L3 on the **closed** strip, with $\omega/\sin\theta$ and $|c|^2$ continued nonvanishing there. For a finite-part primitive subtract its finite Taylor polynomial with its required derivative margin as in L3, and use the integral of the remainder on the straight segment from an endpoint. The real compatibilities remove the singular terms exactly, including the two real endpoint tests at a positive even integer. Differentiating these finite formulas through a fixed number of orders uses finitely many derivatives of the inputs. For example after extracting $x^\gamma$ the regular remainder integrand of the reduced equation $xv'-\gamma v=f$ uses $[f(tx)-\mathcal J_j f(tx)]t^{-\gamma-1}$, $j>\gamma$. Derivatives through order $j$ cost the corresponding Taylor remainders times the powers of $t$ supplied by differentiation, and higher requested orders can be covered by increasing $j$. On the part away from the endpoint disks the primitive and ordinary differential equation give bounds with finitely many derivatives along bounded paths. The endpoint intervals thickened by the strip and the connecting part can be chosen as in W2 with uniform estimates for small $\kappa$. All scalar pivots concern real data in their strict neighborhoods. There are only finitely many steps and differential operations. Taking two additional derivatives for the final Fourier sums as in AS3 proves (SN.1), with constants uniform under the indicated input bounds. The identity uses exactly the right inverse choices on the principal expressions in L6.

The label transformation $B$ costs a bounded factor on $\mathcal W_\kappa$ by the Fourier product inequality and finite derivative bounds from ST3. Choose $r_*$ first, then the finite derivative orders in SR for this $r_*$. Choose the low neighborhoods and upper bounds in those norms, including all bounds in (SN.1). Finally require the tolerance of (SR.8) small enough that
$$
                    \|\mathcal E B\mathcal R\|_{A_\kappa^{r_*}\to A_\kappa^{r_*}}
                                     \le 1/2 .                  \tag{SN.2}
$$
The actual graph and frame correction to use is
$$
  \mathcal V=-\mathcal R(1+\mathcal E B\mathcal R)^{-1}
                                                \mathcal F_m,
      \qquad
  \Delta_{\rm phys}=\mathcal P B\mathcal V.                       \tag{SN.3}
$$
In this formula the inverse is the convergent operator Neumann series on the full closed-strip error space. No range statement about an unrestricted pressure operator has been used. Equations (ST.5), (SR.8) give
$$
         \mathcal F_m+D\mathcal F_m\,\Delta_{\rm phys}
                         =(\mathcal A-\mathcal A^*)\mathcal V .     \tag{SN.4}
$$
This identity is valid on every strictly smaller strip. For instance use finite Fourier input sums tending to the list in $\mathcal W_\kappa$ and the polynomial shape costs of SR, so the actual implementation converges in the required norms on every such strip.

## SN2. Costs and convergence

Set $e=\|\mathcal F_m\|_{A_\kappa^{r_*}}$. The amplitudes in (SN.3) have norm $\le C e$ including the scalar. For $0<\kappa'<\kappa$ sufficiently small the resulting actual additive scalar and frame increments have cost at most
$$
                        C(\kappa-\kappa')^{-L} e                 \tag{SN.5}
$$
in all the prescribed finite graph norms through order $L_0'$ with the new width and in the frame. Indeed each single mode costs a polynomial in $1+|n|$ times $e^{\kappa'|n|}$ by SR3–SR4. Use $\sup_{t\ge0}(1+t)^L e^{-(\kappa-\kappa')t}\le C_L(\kappa-\kappa')^{-L}$. The derivative order $L_0'$ here is chosen large enough for all the preceding bounded-neighborhood assertions. Its value is fixed before estimating the polynomial costs in (SN.5). Higher fixed real norms have the same kind of estimate with their own powers. The value of $L$ can be enlarged below.

If the increment is sufficiently small in the working norms, recompute the physical retuning and field pair on the varied real geometry. Then
$$
                       e_{\rm new}
                  \le C(\kappa-\kappa')^{-L}e^2.                 \tag{SN.6}
$$
For the first-order remainder (SN.4) every difference made by (L.1) contains a factor from $c_E-c_Q,d_Q$ or their finitely many derivatives, since substitution was made only after forming the actual differentiated principal formulas. The coefficients multiplying it use the other current data in bounded strip norms, and a finite differential expression linear in $\mathcal V$. All needed additional derivatives of that discrepancy or of $\mathcal V$ cost only powers of $(\kappa-\kappa')^{-1}$ on shrinking to the new width by Cauchy estimates or the same Fourier bound. This gives the claimed quadratic cost for (SN.4). For the nonlinear remainder use the true finite-order analytic estimates of AS2 and K4 on the strip $\kappa'$ and (SN.5). One may include the coherent change of the shape charts in the same bounded neighborhood at every step. In particular the true second derivative estimate only uses fixed-order real and strip graph norms, and the energy inverses near the fixed member. It does not require the shape correction to be bounded on a complex meridian box at this step.

Start at $\kappa_0$ and take $\kappa_j=\kappa_0(1+2^{-j})/2$. Increase $L$ and $C$ so that (SN.5) and (SN.6) have factors bounded by $A D^j$, $A=C\kappa_0^{-L}\ge1$, $D\ge2$ independent of $\kappa_0$. Then $w_j=A D^{j+1} e_j$ satisfies $w_{j+1}\le w_j^2$. With $w_0$ sufficiently small this gives summable increments retaining the required margins and exact limiting equations by continuity of the true coefficient extraction. Any finite extra real graph orders can be protected by the analogous bounds and a sufficiently small initial error. For each further fixed order the polynomial frequency cost gives convergence of the series of increments since the decay is doubly exponential in $j$. All graph jets through six are unchanged and even parity is preserved.

There is also convergence in a joint analytic neighborhood of the signed edge. In (SR.7) choose the signed disk and a fixed positive angular width such that the entire exponent in brackets is below $\kappa_0/2$. The disk is chosen within the analytic reference chart of the individual approximation. If needed decrease the two widths to give strict room for the polynomial prefactor. The closed-strip amplitude norms in (SN.3) then give summable bounds on the scalar increments **on this one complex disk at every step**. The analytic approximations of the low modes are finite in number and the same polynomials can be used throughout, so they too have finite costs there. On the open positive arm the compact complex patch argument after (SR.7) gives analytic convergence in an atlas of smaller complex neighborhoods, including at poles. The limit has a jointly analytic signed chart at the edge. The positive derivative in $u=\xi+A$ at zero gives a genuine analytic graph in the physical coordinate by the implicit function theorem. This conclusion is not obtained by inference from real smooth convergence.

## SN3. A start at the actual pure-plane geometry

Take a fixed solution of U9 at the desired grade with its prescribed strict tolerances and low pivot conditions. This is a smooth real starting wall with the underlying rotational template of U2, the central changes in a short signed chart and the fixed internal geometry. We approximate it before the iteration. Use the rotational analytic reference construction of V1 and S2 preserving the jets through six, with the usual smooth join on the negative side away from the collar. In the central chart use (ST.1) instead of the flat-coordinate regularization of V. Relative to the original rotational template the desired smooth scalar is the ratio of the target radius to the template radius at fixed $\xi$, minus one. It is zero off the central support on the positive arm and has zero jets through six. On the negative side use the same scalar formula in the signed chart. Its continuation can be cut off and joined to the true prior negative geometry outside the smaller collar.

For a large integer $M$ approximate the scalar divided by $\xi^7$ by entire Gaussian convolutions of smooth extensions in the ambient charts, truncate in angle at $M$ and multiply back by $\xi^7$. The extension can be smooth through the signed chart and vanish outside the desired slightly larger support before the approximation. Use the same signed analytic continuation on the negative collar and the stated join beyond it. The original target is smooth, so in every chosen finite list of real norms the errors can be made smaller than any prescribed fixed inverse power of $M$. For clarity, first use fixed smooth ambient extensions from the unperturbed template. The angular tail of each is superpolynomial by integration by parts in rotations. The finite angular projection costs at most the sum over $2M+1$ real rotations in the estimate of the convolution error, and evaluating on the analytic rotational approximant is harmless by choosing its approximation error sufficiently small. All those real approximation choices can be made after selecting $M$. None requires a lower bound on the complex meridian radius of the Gaussian approximation. All requisite **real** norms of reference and scalar are uniformly bounded. If a nonrotation witness is wanted, add to the smooth target before approximation a scalar
$$
                    M^{-D_1} b_0(X)\cos(M\theta)
$$
on a short piece of the straight positive tube, with $b_0$ a nonzero fixed smooth bump there. It is supported away from the poles and central chart and is zero elsewhere. This is a single angular mode pair and can be approximated to the same prescribed accuracy, using a smooth ambient extension of that mode away from the axis before convolution. At a fixed interior level of its support with $b_0\ne0$ the change of radial derivative **in angle** at $\theta=\pi/(2M)$ has absolute value a positive constant times $M^{1-D_1}$. The unperturbed wall there is rotational.

For this optional term its first derivative response at the U9 wall is smaller than every power of $M^{-1}$ in any needed fixed real output norm. Indeed the retuning derivative is a pairing of the oscillatory scalar against smooth products of conormals on a fixed compact patch, by the Hadamard identity applied there. On the exterior and chamber, test the Eulerian derivative against a unit $L^2$ source on a slightly enlarged central collar. The transposed physical inverse has bounded energy and on the remote support solves a homogeneous smooth boundary problem, with all its fixed local derivative norms bounded by that energy. The same holds with the finite bordered terms since the interior tests are away. Its conormal paired with the smooth physical pressure factor times the oscillatory direction gives the rapid bound by angular integration by parts. The retuning terms are already rapidly small. Thus the local $L^2$ response has this bound. Caccioppoli with homogeneous side traces and then the finite extraction on a smaller collar give the claimed estimates. The genuine nonlinear remainder costs at most $C M^{C_0-2D_1}$ in the requisite real norms for fixed $C_0$ by the finite-order physical Taylor estimates. The oscillatory scalar does not enter the central jets.

We specify the error and width choices. Retune the actual three controls after the approximation. Without the optional term the real $\mathcal F_m$ residual is smaller than any prescribed fixed inverse power of $M$ by the smooth physical estimates. With it use the preceding remainder bound in addition, taking the Gaussian errors still smaller. On the translated charts of width $c/M$ all required finite norms and field bounds are uniform by U8 since the core scalar over the rotational reference has angular bandwidth $M$. Here $D_1$ is taken larger than all required fixed low and high input orders. Set $\kappa_0=M^{-2}$. On this narrower strip the same estimates hold at the cost of a fixed polynomial in $M$. Indeed below frequency $M^{3/2}$ the angular weight is bounded and the count and derivative costs are polynomial. Above it, shifting to width $c/(2M)$ beats all powers. Low translated scalar norms stay in the real neighborhoods with the desired margins by the polynomial maximum estimate and the small width. The high real and strip bounds entering ST–SR can all be fixed before making the initial errors small. The needed polynomial exponents in (SN.5)–(SN.6) are independent of $D_1$. Hence with the optional term choose $D_1$ so large that the initial error after all these losses suffices for SN2 and that the total of subsequent changes in the real first derivative norm is $o(M^{-D_1})$. This retains the witness. Without that term take the approximation order arbitrarily high for SN2.

The limit from SN2 has a genuine analytic positive arm. With the witness, the open-arm nonrotation argument of V4 applies: any tangent infinitesimal rotation on an open patch must be tangent everywhere there by analyticity, and evaluation at the seam and its first derivative permit only rotation about the $x$ axis, excluded at the chosen level. All strict geometric and spectral properties of the real finite member persist by the small real changes, with the complete zero block restored by the actual internal controls throughout. This includes the original signs and connectedness, since the changes are small on the fixed smooth charts with the specified seam. The exterior always uses the sole original unit illumination. The pressure comparison follows by the U9 continuity observation, using the true matched coefficients through the chosen finite grade. Taking arbitrarily large finite grades and successively small requested errors on the U9 examples proves the sequence assertion. The same arbitrarily small finite changes preserve U9's volume and gap tolerances. This proves Theorem SN.

## SN4. What this solves and what would be needed at the next grade

There is an actual channel of analytic signed deformations on both sides of the seam. Its linear implementation (SR.8) permits arbitrary weighted accuracy modulo the same finite principal table. Its constants in the actual iteration can depend on the grade. The approach avoids identifying the germ by unrelated flat changes on its two real sides. In particular the profiles in (SR.1) can be taken band limited because the finitely many scaled *dual* functions decay exponentially. No band limit is imposed on the original pressure equations.

A remaining estimate can be expressed at a fixed lower-grade solution. If one attempts to pass from grade $m$ to $m+2$ directly by (SN.3), the new row need not be small in the strip norm. Let $e_{\rm start}$ be the resulting error through $m+2$ at a trial signed analytic start on a width $\kappa$. In the proof above it suffices locally that
$$
           A D\, e_{\rm start}<c_0,\qquad A=C\kappa^{-L}
$$
with the new constants of (SN.6) and a sufficiently small margin $c_0$. For a summable analytic construction one also needs costs on a **common** signed complex neighborhood. For example with bounds $C'$, $L'$ for the actual implementation at that grade on a fixed box, one could require the resulting series of $C'\kappa^{-L'}e_{\rm start}$ to be summable with the low real safety margins and the total width loss controlled. The construction at fixed grade achieves the initial smallness by first using the smooth actual solution U9 of that grade and then making a new analytic approximation. It has not controlled the initial new row at an already fixed analytic lower-grade geometry, the constants of the finite inverses in SR1 as the grade increases, or the complex costs of the low modes uniformly in that process. Consequently it does not prove the existence of a single all-order analytic signed match.


# The unused logarithmic moment on the buried arm alone

## LM1. A fixed-envelope derivative

Use the notation of F1 and K1–K4 for the actual U room. In the chamber $p=-u,\ q=a$ in the scaled coordinates, with polar variables $r,\varphi$ from the $p$ axis towards the $q$ axis. The equation is
$$
   \Delta_{p,q}W+[b^2+(1+(q-p)/\sqrt2)^{-2}
                     (\partial_\theta^2+1/4)]W=0 .
$$
The two walls near the vertex are $q=h(-p,\theta)$ (buried) and $p=-h(q,\theta)$ (exposed), with the fixed first six coefficients of F. In particular their common cubic and quintic coefficients are $-1/4,-b^2/120$. The chamber uses the true normalized real mode pair and $y_m=y_m^Q$ is its free coefficient as in K1, in the notation identifying pairs with one complex coordinate. The superscript $E$ designates the actual fixed exterior calculation. Use a log-free exterior at all orders, as in U. It suffices to hold the exterior geometry fixed. The pressure rows to impose are now simply
$$
                   y_m-y_m^E=0,\qquad m=2,4,6,\ldots              \tag{LM.1}
$$
since the exterior obstruction equations are already solved. In particular $y_m^E=0$ at multiples of four. All corrections in these chapters are on the **buried** side including the retuning. The inequalities on $c=y_2^E$, $\omega=\Im(\bar c c')$ used below are those of W2 and L3, namely $|c|$ and $|\omega/\sin\theta|$ bounded below. Graphs and pairs are $J$-even. A derivative or step uses the same real frequency and the entire even doublet of U, with the odd gap untouched.

Let $F(s,\theta)=\dot h(-s,\theta)$, $s>0$, supported on $\delta<s<2\delta$, with **zero** positive variation. Thus $P=U=F/2$ in (K.6); $F$ here is a graph speed. Use the ordinary real moments $V_i=\int s^{-i}F\,ds$ and the additional real ones
$$
                             D_i=\int s^{-i}\log s\,F\,ds .
$$
The remaining log powers through the required finite order will be zero. Use any needed moment table of K2 with the indicated nonzero entries. The same construction works with nonzero $D_i$: after scaling, prescribe the moments for the powers of $\log t$ by the triangular inverse of the binomial change $\log s=\log\delta+\log t$. At index $i$ the profile costs $O(\delta^{i-1}(1+|\log\delta|)^C)$ times the amplitude. There are no changes of graph jets at zero.

**Theorem LM.** For every even $m\ge8$ the principal variation of the $m$th row of (LM.1), using (L.1) as in K–L, is onto the full pair of smooth even functions **while fixing all preceding rows**. Only the indices $D_{m-6},V_{m-2},V_{m-3},V_m$ are needed. The inverse is real linear with a finite angular derivative cost at each fixed grade, including on small closed complex strips with the stated nonvanishing margins. This is a principal variation with the *actual* errors of (K.5), not a zero-error assertion for the nonlinear variation. A second fact needed below is that the principal responses of these directions below $m$ vanish even **before** (L.1) provided $V_{m-2}$ is chosen as specified below.

## LM2. The singular coefficient at relative order four

Take the singular test of K3 starting with $r^{-m}\sin(m\varphi)\psi(\theta)$. For $m\ge8$ its first possible logarithm is at relative order four. Its log coefficient there is
$$
          L_m r^{4-m}\sin((m-4)\varphi)\psi,\qquad
       L_m=\frac{4}{\pi}\frac{b^2 m(m+2)(m-6)}
                                {120(m-1)(m-3)} .                 \tag{LM.2}
$$
Also $L_6=0$. We give the sign calculation, since the corresponding *regular* exterior coefficient alone does not justify this formula.

Temporarily use degree $\lambda=-m$ with initial angular function $\sin(\lambda\varphi)$, hence the negative of the desired test. Put $k_3=-1/4,k_5=-b^2/120$, $Y=\partial_\theta^2+1/4$ and $L_0=b^2+Y$. The relative first term is absent. At relative two the angular expression is
$$
      -\frac{\sin(\lambda\varphi)}{4(\lambda+1)}L_0\psi
         -\lambda k_3\cos((\lambda+2)\varphi)\psi .
$$
It cancels both traces and uses no free sine. The relative third problem is nonresonant. It has no effect at relative order four. At this order the residual in the first trace after particular inversion equals
$$
 \lambda\left[
      k_5\psi-\frac{k_3 L_0\psi}{2(\lambda+1)(\lambda+3)}
             -\frac{Y\psi}{8(\lambda+1)(\lambda+3)}
         \right]
    =-\frac{b^2\lambda(\lambda-2)(\lambda+6)}
                  {120(\lambda+1)(\lambda+3)}\psi .              \tag{LM.3}
$$
In detail, use the transverse ray variable $p$. The first two degrees give $\lambda k_5\psi-\lambda k_3 L_0\psi/[4(\lambda+1)]$. The cosine from inverting the lower operator on the relative second term gives $\lambda k_3 L_0\psi/[4(\lambda+3)]$. The quadratic part of the lower operator is $3(1-\sin2\varphi)Y/2$ times $r^2$. Its contribution on the ray is
$$
         \frac34\left[\frac1{12(\lambda+1)}-
                        \frac1{4(\lambda+3)}\right]Y\psi
$$
from cosines at $\lambda-2,\lambda+2$. The other terms have zero trace. All the indicated divisors are nonzero also for $\lambda=-6$. If $d$ denotes (LM.3), the opposite residual is $-d\cos((\lambda+4)\pi/2)$ by the relative even parity. Add the harmonic correction with suppressed radial factor $r^{\lambda+4}$,
$$
    -d\cos((\lambda+4)\varphi)
      +\frac{4d}{\pi}\{\log r\sin((\lambda+4)\varphi)
                              +\varphi\cos((\lambda+4)\varphi)\}.
$$
Its traces cancel the two residuals. A free sine can restore the parity convention. Negating the whole expression for the desired leading sign gives (LM.2). In particular the logarithm starts in a definite real scalar multiple of a lower singular test.

The test corrections can be chosen to have exchange parity $\tau_m(-1)^j$ at relative order $j\le6$, $\tau_m=(-1)^{m/2+1}$. Indeed $p\leftrightarrow q$ changes the sign of $q-p$. The two arm coefficients of degree $i$ differ by $(-1)^{i+1}$, and Taylor substitution of each has relative degree $i-1$. Thus the right sides and endpoint traces in each angular problem have the claimed parity, and we may project onto it. At relative five there is no log term since relative one vanishes in the equation and graph corrections. At relative six the log terms are exactly $L_m$ times the relative-two correction of the singular test of order $m-4$, in this parity convention. The log forcing and log traces are obtained by passing the relative-four log through the relative-two equation and graph displacement. The null sine at order $m-6$ has the **opposite** parity, and the forced problem has no kernel in the indicated parity. In particular no squared logarithm is needed at that order. These claims use only negative degrees through $6-m\le-2$.

## LM3. Two transport exponents on one face

Denote the operators of (L.3) at index $m$ by $M_j^m$. The increasing derivatives on the buried ray give the signed terms $-(-1)^j M_j^m(V_{m-j})$ in $(m\pi/2)\dot y_m$ after (L.1), as in (L.2). We need their log analogues at relative four and six. At relative four only the singular test logarithm contributes, by ordinary regular polynomials through six. The result at index $m$ is
$$
                     -L_m\, 2(m-4)y_2 D_{m-4} .                  \tag{LM.4}
$$
This holds before (L.1). At relative six, after (L.1), the regular solution has no log through degree eight. Indeed $d_Q=0$ makes the chamber recurrence through that order the negated reflection of the exterior recurrence, permitting its own sixth free harmonic: that harmonic with cubic graph corrections is compatible at degree eight by the relative-two calculation for a regular degree six. A free eighth harmonic does not affect compatibility. By LM2 the retained log term at relative six gives
$$
                       - L_m M_2^{m-4}(D_{m-6}).                 \tag{LM.5}
$$
The order-two expression also holds for $m-4=4$ by the singular correction of LM2 and regular degree-four term with $d_Q=0$, which give (L.3) directly. Differentiating a log factor itself gives no log, as does the correction in replacing $\log r$ by $\log s$. The log coefficient uses exactly the derivative product of the log coefficients of the test with the regular field, including the metric factors. A regular degree-eight log for $d_Q\ne0$ must be kept before (L.1), but its contribution at the top grade is proportional to this low discrepancy.

Set $D=D_{m-6}$ and
$$
                 V_{m-2}=-\frac{m-6}{m-2} L_{m-2}D .            \tag{LM.6}
$$
In degree $m-2$ this cancels (LM.4) with the parallel leading ordinary moment. $V_{m-3}$ does not enter that row by the missing relative one. All lower rows are untouched: the first log of a test is at least four relative powers down and that of a regular field at least six. For the small tests, the singularity $-2$ has no relative-two resonance at zero because the angular Dirichlet operator there is invertible, and the relative-two calculation for $-4$ is compatible. Thus no lower cylinder term changes in the principal map. These cancellations do not require (L.1).

In the top equation the principal terms after (L.1) are
$$
   -M_0^m(V_m)+ M_3^m(V_{m-3})-M_2^m(V_{m-2})
                                   - L_m M_2^{m-4}(D).          \tag{LM.7}
$$
Project by $\Im(\bar c\,\cdot)$. The parallel term disappears and $M_3^{m,\perp}=-\sqrt2 M_2^{m,\perp}$. By (L.3) and (LM.6), changing variables by an invertible scalar triangular matrix on $(V_{m-3},D)$ gives
$$
      \mathcal L_{\gamma_m} Z_1+\mathcal L_{\gamma_{m-4}} Z_2,\qquad
      \mathcal L_\gamma Z=\omega Z'-\gamma\omega'Z,
              \quad\gamma_k=(k-4)/6 .
$$
Here $L_m\ne0$ for every $m\ge8$. The difference of exponents is $2/3$, so a further constant invertible change gives
$$
                            \omega X'+\omega' Y .                \tag{LM.8}
$$
Given an even right side $f$, interpolate $Y=a+b_1\cos\theta$ so $\omega'Y=f$ at $0,\pi$. Both simple zeros have nonzero derivative. Then $(f-\omega'Y)/\omega$ is smooth odd periodic and has an even periodic primitive $X$. The same formula on a sufficiently small closed complex strip gives bounded estimates through any fixed derivative count using finitely many additional derivatives, by simple division and integration on bounded paths. The prescription is linear, and the remaining parallel component is solved by $V_m$ since $|c|>0$. Thus no high-grade scalar compatibility remains to be supplied by the exposed arm.

## LM4. A single pulsed high row

For $m\ge16$ even let $\mathcal P_\epsilon$ realize the four labels of LM, supported in $\epsilon<s<2\epsilon$, with (LM.6) imposed. Write $\mathfrak b$ for a smooth background, including the frame, $V$ for the three independent amplitudes. Let $\mathcal F_m^I$ denote (LM.1) through degree $m$ on the **retuned actual** doublet. On a sufficiently regular bounded neighborhood as in N3,
$$
  \mathcal F_m^I(\mathfrak b+\mathcal P_\epsilon V)
       =\mathcal F_m^I(\mathfrak b)+(0,\dots,0,\mathcal B_m(\mathfrak b)V)
                                         +O(\epsilon^{1/3}).      \tag{LM.9}
$$
Here $\mathcal B_m$ is the actual top K3 principal expression **before** (L.1), including the factor $2/(m\pi)$, with log moments as above. The estimate is in any fixed output order on choosing sufficiently high finite input orders. It applies as well in translated angular norms as in AS2–3, for strip widths with the stated margins. For small complex perturbations of the two real components use complexification, with $c,\omega$ in the inverse taken from the fixed exterior.

Indeed the smallest radial index is now $m-6$. The energy bound in the strong version (K.7) uses $\epsilon^{m-8}$ times fixed logs instead of $\epsilon^{m-7}$. The nonzero log moments only change the explicit finite part in the arm integral. The remainder and bulk bounds of K3 still give $O(\epsilon^{1/3})$ at first order. For nonlinear terms repeat N3 with the complex scalar disk
$$
             |z|\le c_1\epsilon^{8-m}(1+|\log\epsilon|)^{-C}.
$$
The annular displacement and scaled derivatives are small there as in N3. Its unscaled first derivative is bounded by a small constant. The background local energy in norm on the enlarged annulus is $O(\epsilon^2)$ and the same bound for the increment follows from the form, bordered inverse and retuning estimates. Angular derivatives satisfy the same bounds on nested charts. Extraction therefore gives $C\epsilon^{2-l}(1+|\log\epsilon|)^C$ for the actual coefficient of degree $l\le m$ on this disk. Cauchy bounds at parameter one charge the nonlinear part by
$$
                 C\epsilon^{2m-14-l}(1+|\log\epsilon|)^C
                  \le C\epsilon^{m-14}(1+|\log\epsilon|)^C .
$$
The coefficient extraction and energy estimates use only ellipticity and upper coefficient bounds as in K4, also for the translated problems where the annular shape and its fixed angular derivatives obey the same smallness estimates. In (LM.1) no nonlinear exterior test is formed from the upper rows. The lower principal changes vanish by LM3. This proves (LM.9).

The estimate makes no assertion of good dependence on $m$. In particular (LM.9) alone does not pay for controlling the residual in the open face.


# Restoring all radial grades while fixing the entire outer envelope

## BL1. The problem near the rim

Use LM, the translated angular estimates AS2–3 and the actual two-mode bordered systems of U7. We spell out the hypotheses for using the following local argument. The application verifies them on real materials. Keep the signed graph and coordinates of LM. The positive wall is fixed, giving the same true exterior $Z$, no exterior logarithms, and the real pressure rows $y_l^E$. Use the fixed initial six coefficients on the buried side too, requiring a smooth signed join. The actual complete doublet is retuned by three remote controls. Use two fixed test moments to specify the frame as in U7. The chamber field in coefficient calculations always includes its actual constant normalization as in F1.

On a fixed neighborhood of the rim use a graph and fields with angular continuation to a small closed strip $|\Im\theta|\le\kappa_0$, in all finite orders, in the sense of AS2. Use real symmetry under $J$ and the simple-zero margins on $c,\omega$ in LM1. For directions off that rim neighborhood we also allow four fixed real parameters $v\in\mathbb R^4$, a linear chart for supported buried controls with the retuning included. Write $D_v y$ for their true row derivatives. Additional external parameters $\xi$ in the proof denote choices of the **buried** configuration, never another incident field or a movement of the envelope. One can work on a fixed bounded complex parameter neighborhood of a real compact parameter set. All formulas using two real components are complexified separately in parameters and angular arguments. Use bounds on the chart and the inverse systems there, allowing a decrease of neighborhoods. We require cost bounds only locally about chosen regular doublets. The smallness of angular translations is imposed on the core change used in AS2, not on an unrelated rotation of a large part of the room.

A principal row always includes all smaller responses by the K3 rules. Use (L.1) only for the annular motion part of its derivative. It means replacing the leading two current entries by $y_2=c$, $y_4=0$ in the coefficients, not replacing the measured output. No substitution is made in the four derivative columns $D_v y$.

## BL2. The four scalar tests

For the first three even rows $2,4,6$ use ordinary moment pairs
$$
       (V_2,V_0),\quad (V_4,V_1),\quad (V_6,V_3)
$$
in increasing order. Each pair affects its own and subsequent rows only, since relative one vanishes. Its first entry controls the parallel component through $-2m c V_m$ before division by $m\pi/2$. Its second controls the transverse component by a nonzero constant times
$$
          \mathcal L_\gamma,\qquad
             \gamma=-1/3,\ 0,\ 1/3
$$
respectively. For degree two the term uses $-M_2^2$, directly from (G.8)–(G.9) on one side with the extra fourth harmonic removed by (L.1). For four and six use $M_3^m$ in (L.3). To verify the use at four, relative three of the leading singular test has degree $-1$, with no angular resonance. The three terms $B_+,B_-,B_3$ and their coefficients in L2 apply verbatim: the two divisors at $m=4$ are $1-25,1-9$; adding the $B_3$ term cancels both ray traces. Their derivative at zero has the same ratio $-2$ to the relative-two coefficient of the angular second derivative, before scaling, as in L2. With the regular term of L2 this gives $M_3^{4,\perp}=-\sqrt2 M_2^{4,\perp}$. Real scalar multiples of $cV$ do not enter these tests.

There is one scalar condition at each of $\gamma=-1/3,1/3$ and two at zero. On $(0,\pi)$ solve by
$$
             (|\omega|^{-\gamma}V)'=|\omega|^{-\gamma} f/\omega.
$$
At a simple endpoint write $\omega=x b_0(x)$ in oriented local distance with $b_0$ even nonzero (adjust the derivative sign at $\pi$). The equation reduces by a smooth even multiplier to $xw'-\gamma w=F$. For nonintegral $\gamma$ the regular solution is unique, obtained by dividing the Taylor coefficient of degree $j$ by $j-\gamma$ and integrating the remaining Taylor error with weight $t^{-1-\gamma}$ at $tx$ on $0<t<1$. Agreement at a fixed interior point of the two solutions continued from the ends is one condition. It is nonzero since a forcing of one sign supported strictly inside has nonzero weighted integral. At $\gamma=0$ require $f=0$ at both endpoints and integrate $f/\omega$ with value of the primitive fixed at $\pi/2$. The smooth even periodic extension exists and both endpoint functionals are independent. These operations are bounded in any requested finite order by a higher finite input norm, including on small closed strips. Indeed Taylor subtraction in the endpoint disks and integration along straight segments work with complex arguments, choosing local holomorphic branches of the nonvanishing factors. On the remaining part use bounded paths away from the endpoints. The regular solutions are even at the two ends by the same formulas. This uses only the simple zeros and the indicated strip margins.

At each step extend this solution procedure linearly to arbitrary data by removing fixed smooth even representatives for failures of the conditions. These representatives can be trigonometric polynomials by approximation and finite-dimensional inversion. At the next row first subtract the full K3 principal response to the moments already chosen, including lower-cylinder and arm terms. Record all four removed real coordinates as a linear map $\mathcal D$ on the first three rows (with complexification on the complex parameter neighborhoods). This map has rank four by its block triangular construction, since one can choose each new pair row arbitrarily in the perpendicular direction after prescribing the preceding responses. Its scalar values use only finitely many real derivatives at the given grade, and its coefficients depend continuously in those norms on the actual graph and coefficient data. If $\mathcal D=0$ on a given list of right sides, the procedure solves all three rows exactly in the principal system.

Our only additional rank hypothesis is
$$
       \mathcal D\,(D_v y_2,D_v y_4,D_v y_6)
                  \quad\text{is invertible}.                    \tag{BL.1}
$$
The columns here mean differentiation in the four parameters. First solve for these four directions to remove the four coordinates, subtract their **entire** response, then solve the low triangular system. At every higher even order use LM3 after subtracting all earlier contributions, retaining all needed log powers in the principal formula. The newly added controls have no previous response. This gives a linear right inverse of the complete principal system through any fixed even $m\ge6$. The result does not require that $\mathcal D$ list all possible obstructions for arbitrary choices of the earlier moments. The four displayed tests suffice for the specified choices of primitives.



## HL4. Real transfer estimate for a holomorphic combination bounded by an exponential in M

We justify this transfer to avoid replacing a real observation by a complex one. Normalize the right-hand coefficient norm to one. On a fixed rectangle in $\log X$ containing the real interval and the above paths with room, the function is holomorphic and bounded by $e^{C M}$. This follows from (HL.5)–(HL.6), the binomial formula and $|D|(1+|\log\delta|)$ bounded. First the supremum on a smaller real subinterval is bounded by $C e^{CM}\|\,\cdot\,\|_{L^2(I)}^{2/3}$ when the real norm is below one. Indeed a value of modulus $B$ persists with at least half that size on a real length at least $c B e^{-C M}$ by the first derivative estimate. Then apply the maximum principle for the logarithm of the modulus on a small half disk over this subinterval. On an interior disk there is a positive lower bound for the harmonic measure of its straight side, independent of $M,\delta$. This can equally be seen by comparison with the positive harmonic function on a fixed smaller rectangle above the interval, zero on its two sides and top and with bottom data $\sin(\pi x)$ in its unit-width coordinate. The resulting upper bound on the interior disk is $C e^{C M}$ times a fixed positive power of the real norm. A finite chain of overlapping disks inside the larger rectangle in $\log X$ extends this estimate, possibly with a smaller positive power, by the three-circle inequality. Choose the chain with a common fixed margin to cover all the indicated paths. This proves (HL.11) from (HL.10). The constants are uniform for $0<\delta\le\delta_0$.



# The full singular pressure response through growing grades on a fixed real analytic collar

## HS1. Scope of the estimate

We now keep **all** logarithms, the true bulk terms, the frame, the spectral correction and the actual regular fields, on the buried side with fixed outer envelope. We prove a quantitative linear theorem for a growing, finite collection of angular readings of every radial order through $M$. The readings are triangular Green pairings, not bare Fourier coordinates of the higher free coefficients. This distinction and the remaining nonlinear limitations are given precisely below.

Use the physical room convention of F1 and U, $J$ even, with the original fixed unit plane. In the scaled chamber write $p=-u,\ q=a$, $R_c=1+(q-p)/\sqrt2$. The operator after conjugation is
$$
            \mathcal L=\partial_p^2+\partial_q^2+
                 b^2+R_c^{-2}(\partial_\theta^2+1/4) .
                                                               \tag{HS.1}
$$
The angular measure in this equation is ordinary $d\theta$ after conjugation. Assume a **fixed** actual isolated doublet at eigenvalue one in this real symmetry class, with a fixed real frame, retuned by three remote buried controls with invertible symmetric spectral matrix, as in U. The frame can be specified by two dual interior moments supported away from the rim. This can always be done at the base pair by unique continuation and testing with smooth compactly supported functions. We use the conjugated scaled representation near the edge and the ordinary physical operator globally, identifying them by the same change and density in Green's formula. The real pair is denoted $W$ in scaled notation.

Use one jointly analytic signed germ at the circle, with the fixed cubic through sixth coefficients of F (and (E7) in the scaling of F). We need only the actual ordinary regular expansion through degree eight with $c=y_2$, $y_4=0$ and $|c|>0$. As in LM put $\omega=\det(c,c')$ and assume $\omega/\sin\theta$ has no zeros. Assume $c$ is analytic on the circle. This last regularity also follows locally by the angular estimates below. No agreement of the higher pressure jets or absence of higher logarithms is assumed. In particular one can use a single finite signed member of SN with these low properties, fixing that member before sending $M$ to infinity. Constants may depend on it.

The two walls near the edge are $q=h(-p,\theta)$ (buried) and $p=-h(q,\theta)$ (exposed). We use the analytic real parameter $s$ along the first wall constructed in HS2, with $p=s+O(s^4)$. Let $\Xi_{n,\psi}$ be the zero-side singular pair of HS3 with leading $r^{-n}\sin(n\phi)\psi(\theta)$ for even $n\ge2$ and real pair $\psi$. The polar coordinates here are in the straight chart of HS2. We define a scalar reading $\mathcal C_{n,\psi}$ of a physical chamber pair by the **constant term** of the inner Green cylinder pairing with $\Xi_{n,\psi}$, with sign chosen so the contribution of the free coefficient of degree $n$ is positive. The Green form uses the pulled-back operator and density, the cylinder $r=\epsilon$, and the constant means the coefficient of $\epsilon^0(\log\epsilon)^0$. As in K3, the reading is
$$
        \mathcal C_{n,\psi}(W)=
           \frac{n\pi}2\int\psi\cdot y_n\,d\theta+
                 \text{a linear functional of earlier coefficients}.
                                                               \tag{HS.2}
$$
Indeed only the leading term of the singular pair can couple to the new free harmonic. The radial derivatives give $2n$ and the integral of $\sin^2(n\phi)$ gives $\pi/4$. A chart tangent to the identity preserves that term. The regular recurrence fixes the rest from the preceding data. The statement refers to the homogeneous equation with fixed zero sides. In the variations below the chart and graph jets at zero are fixed and the retuning is remote, so the same reading and (HS.2) apply to the actual derivative. These are also tests of the full pressure difference when the corresponding true exterior has the ordinary matching reference jets. The variations never change the exterior.

**Theorem HS.** Fix $1/2<\sigma<1$. There is $\kappa>0$ such that for all sufficiently large even $M$ put
$$
               \delta=M^{-\sigma},\qquad
                 K=\lfloor\kappa\log M\rfloor .
$$
In every degree $n=2,4,\ldots,M$ take the orthonormal real even Fourier tests through $K$ on each component. Use a real buried graph variation with speed $P(s/\delta,\theta)$ in the increasing $q$ direction at fixed $p$, supported within $\delta/2<s<2\delta$. Include all three compensations and the fixed dual frame. Then the map
$$
              P\longmapsto
          \left(\frac{\delta^{n-1}}{n}
                    \dot{\mathcal C}_{n,\psi}\right)_{n,\psi}
                                                               \tag{HS.3}
$$
has a real linear right inverse with
$$
             \|P\|_{C^a(t,\theta)}
                    \le C_a M^{C_a} C^M \|\text{data}\|_2
                                    \qquad(t=s/\delta)
                                                               \tag{HS.4}
$$
for every fixed $a$, with common base $C$. The profiles are smooth and compactly supported and the compensated direction is tangent to actual retuned rooms. The norms in (HS.4) are before returning to the physical scale, which costs at most $C_a\delta^{-a}$ for fixed $a$. No finite moment truncation of an error kernel is being substituted for (HS.3).

## HS2. Straightening and the graded equation

In the meridian plane use the conformal map
$$
      p+iq=\Phi(\zeta)=\zeta+i k_3\zeta^3+
                                (k_{42}+i k_{41})\zeta^4 .
$$
Here $k_3=-1/4$ is the common cubic coefficient in the chamber and $k_{41}=h_4$, $k_{42}=-h_4$ the coefficients on the first and second rays. The two inverse images of the real walls are graphs of heights $f_1,f_2$ starting at degree five, by direct substitution of real and purely imaginary arguments. Finish with the additive chart
$$
               \zeta=S+f_2(T,\theta)+i(T+f_1(S,\theta)).
$$
Use $S+iT=r e^{i\phi}$, $s=S$ at $T=0$, and $0<\phi<\pi/2$. These operations are uniform around the circle on a fixed small disk with an angular strip. On $T=0$ the representation for $p$ has the asserted expansion. The wall velocity in HS1 is well-defined because $dp/ds>0$ there. Interchanging $S,T$ and negating both interchanges and negates the physical $p,q$. This follows from $\Phi(-i\bar\zeta)=-i\overline{\Phi(\zeta)}$ and the signed relation of the walls, using analytic continuation to the signed arguments. Consequently each coefficient of relative order $j$ has the exchange rule of LM2, namely factor $(-1)^j$ in addition to the input exchange parity.

Multiply (HS.1) by the conformal factor $|\Phi'|^2$ before the final pullback, and then by $r^2$. The expression is
$$
   \mathcal B=D_r^2+\partial_\phi^2+
            \sum_{j\ge2} r^j P_j(\phi,\theta,D_r,\partial_\phi,
                                                  \partial_\theta),
                 \qquad D_r=r\partial_r.                        \tag{HS.5}
$$
All derivatives in $P_j$ are to the right and of total order at most two. The coefficients are bounded by $C^j$ in a common complex angular strip, uniformly in real $\phi$. The first two terms are multiplication in the meridian variables followed by angular operators,
$$
        P_2=L_0=b^2+Y,\qquad
        P_3=-\sqrt2(\sin\phi-\cos\phi)Y,\qquad
                           Y=\partial_\theta^2+1/4 .
$$
Indeed $|\Phi'|^2=1+O(r^2)$ and the displacement in the final additive chart is $O(r^5)$. Thus changes to the transverse second-order part start at relative four. These claims follow by the ordinary chain rule with $\partial_S,\partial_T$ equal to $r^{-1}$ times linear combinations of $D_r,\partial_\phi$. Analyticity of the charts gives the coefficient bounds by Cauchy's inequality in radius.

The product on the first face in the physical Green identity, after removing the global sign for the speed, is
$$
              J(s,\theta)\,\partial_T W\cdot\partial_T K\,ds\,d\theta,
 \qquad
      J=\frac{(dp/ds)(1+f_p^2+R_c^{-2}f_\theta^2)}
                       {(q_T-f_p p_T)^2}=1+O(s^3),              \tag{HS.6}
$$
where $f(p,\theta)=h(-p,\theta)$ in physical scaled coordinates and $K$ denotes a test pair here only. Indeed both traces are zero, so $\partial_T=(q_T-f_p p_T)\partial_q$ on their derivatives. The factor is real analytic. There is no quadratic term in $J$ because the correction $i k_3\zeta^3$ is purely imaginary on the first ray.

## HS3. Constructing the actual singular pair

For the finite singular expansion use
$$
         \Xi_{n,\psi}
          =\chi(r/h_n)\sum_{i=0}^{n+2} r^{-n+i}
                    U_i(\phi,\theta,\log r),
             \qquad h_n=\frac{c_0}{\sqrt{n+1}} .
                                                               \tag{HS.7}
$$
The fixed smooth cutoff equals one below $1/2$ and zero above one. Take $c_0$ small in the analytic chart. Each $U_i$ is polynomial in its last argument, vanishes at both straight rays, $U_0=\sin(n\phi)\psi$, and the recurrence cancels the $\mathcal B$ residual through relative index $n+2$. At each later resonance take zero constant on the orthogonal Dirichlet sine of the relevant frequency. The choice commutes with exchange, giving parity $\epsilon_n(-1)^i$, $\epsilon_n=-(-1)^{n/2}$.

Here and below write $\Lambda\ge1$ for an upper bound on the Fourier degree of the input $\psi$, normalized in $L^2(d\theta)$. The estimates are linear in its norm otherwise. We record bounds with a fixed constant $C_1$ independent of all indices. Write a polynomial in $L=\log r$ as $\sum V_d L^d/d!$ and give it norm $\sum A^d\|V_d\|$ for sufficiently large fixed $A$. For $U_i$ use $H^2$ in $\phi$, with its derivative of order $j\le2$ weighted by $(1+|-n+i|)^{-j}$, and supremum on a fixed smaller angular strip. Then
$$
                 \|U_i\|\le C_1^{i+1} e^{C_1\Lambda}
                                      (1+n)^{i/2}.              \tag{HS.8}
$$
For $i=0$ this is immediate by the Fourier bound. The degree in $L$ is at most $i$.

Indeed at degree $v=-n+i$ solve with the pencil
$$
                     (\partial_L+v)^2+\partial_\phi^2 .
$$
Off its sine kernel at $\partial_L=0$ the inverse of $v^2+\partial_\phi^2$ maps $L^2$ to the weighted angular norm just specified with norm at most $C/(1+|v|)$. Expand in the Dirichlet frequencies $2,4,\ldots$ and use the integer separation of the frequencies and the factorization of the denominator. Since $\partial_L$ costs $1/A$, the terms $2v\partial_L+\partial_L^2$ are absorbed for large $A$. On the kernel use $(2v+\partial_L)^{-1}$ followed by taking a primitive of zero constant, which costs at most $C A/(1+|v|)$ since the kernel occurs only at $|v|\ge2$. This proves the log degree bound as well. For a prescribed last index $i$ distribute a fixed total angular strip loss equally over at most $i$ inversions. Each $P_j$ costs at most $C^{j+1}(1+n+i)^2$ by Cauchy's inequality and the weighted norm. Along any path of $l\le i/2$ such shifts, the product of inverse and derivative costs is bounded by
$$
           C^{i+1}(1+n)^l
             \prod_{\text{visited }d}
                   \frac{1+n}{1+|-n+d|}.
$$
The product is at most $C^{i+1}$. If $i\le n/2$ use a constant at each step. Otherwise bound by the product over both sides of zero through distance $n$, using $(1+n)^{n+1}/(n+1)!\le e^{n+1}$. There are at most $2^i$ paths. This proves (HS.8). The same proof with a fixed finite number of extra angular derivatives is valid after a fixed further loss.

The residual $F=\mathcal L\Xi_{n,\psi}$ on the punctured room, interpreted in the scaled coordinates and with the corresponding global density, is in $L^2$ and satisfies
$$
                  \|F\|_{L^2}\le C^{n+1}e^{C\Lambda}(1+n)^{n/2}.
                                                               \tag{HS.9}
$$
In the inner half the first possible power after division by $r^2$ is $r^1$. Use (HS.8), the geometric tail of (HS.5), and the estimate $|V(\log r)|\le r^{-1/A}\|V\|$ there. On the cutoff annulus each derivative of the cutoff in $D_r$ is bounded and $r^{-n}\le (2/h_n)^n$. Polynomial factors of $n$ and fixed powers of $h_n^{-1}$ can be absorbed into $C^{n+1}$. All these bounds also hold in the core translated by a small fixed complex angular shift, including the radial transition of the cutoff in the same chart.

Choose the dual frame functions $\xi_i$ with integrals against the chamber fields equal to the identity. By subtracting from each component of $F$ a linear combination of the $\xi_i$, solve the global zero-boundary equation for a regular correction $T$ with the regular solution normalized by the same two dual moments at zero. The frame functions can be supported off the whole shifted core. The shifted inverse estimate is the same as for the ordinary bordered inverse. In detail use the angles of the fixed chart in the core, make a small constant translation cut off radially outside the support of (HS.7) and inside the analytic collar, and hold the rest of the room fixed. For real translations this is a reparametrization. The gradient form, the density and the right side, after pullback, extend analytically in the translation. The inverse in the full chamber can be taken on the full symmetry space at the real base. For angular translations, which need not preserve $J$ symmetry, one may instead border on the complete physical kernel, assuming as in U that the odd space has no eigenvalue at one. If there were an extra odd kernel one would include its finite dual tests as well in this auxiliary inverse. Bounded invertibility at zero and the small form perturbation give a uniform inverse on a small complex disk. This proves the fixed-strip energy bound for $T$ with the right side of (HS.9). The same argument for the base fields, or FR2, gives their fixed-strip bounds.

Set $K_{n,\psi}=\Xi_{n,\psi}-T$. Its remaining source is supported away from the rim, a combination of the frame moments. In the exact Green identity with the Eulerian variation $Y_*$ of the normalized pair this source integrates to zero by the fixed dual moment conditions. The inner pairing with $T$ has zero limit in constant term since both $T$ and $Y_*$ are regular and have zero side values near the rim. More explicitly, the two-dimensional radial gradient energies and angular Poincaré on shrinking annuli imply that their surface Wronskian has integral tending to zero along a sequence of radii. Its limit exists by Green's identity and the integrable bulk sources, proving zero. For the pairing with $\Xi$ the limit exists by the same identity on punctured collars since its residual is $L^2$ and both traces are zero there. Its constant is (HS.2) with the indicated sign.

The remote retuning contributes three scalar responses times the coefficients of the remote controls. Each response is bounded by (HS.9) with a larger fixed constant by local smooth estimates off the edge. The three control coefficients are fixed linear combinations of the local integrals against products $\partial_T W_i\partial_T W_j$ with the **same** Jacobian $J$ of (HS.6). This follows directly by Green testing $Y_*$ against each real eigenfunction, using its Dirichlet trace from the moving wall and the invertibility of the three remote symmetric spectral rows. Consequently we can absorb those three integrals by adding a constant matrix times $W$ to $K_{n,\psi}$, with matrix bounded by (HS.9). Denote the resulting test by $\mathcal K_{n,\psi}$. It solves the homogeneous equation on the punctured collar near zero and has exact zero side traces. The global correction and any such additions obey (HS.9) in energy there. We have obtained the **exact** density for (HS.3), up to a common sign,
$$
     \frac{\delta^n}{n} J(\delta t,\theta)\,
                  \partial_T W(\delta t,\theta)\cdot
                         \partial_T\mathcal K_{n,\psi}(\delta t,\theta)
                                                               \tag{HS.10}
$$
integrated against $P(t,\theta)\,dt\,d\theta$. The factor $\delta$ from $ds$ is included. This calculation keeps the actual global inverse and avoids estimating the error in a purely local derivative after an exponentially expensive interpolation.

## HS4. Bounds on all coefficients by a Mellin contour

We supply the uniform expansion estimates used on (HS.10). Use the true solution $V=\mathcal K_{n,\psi}$ and also $V=W$ with index $n=0$, $\Lambda=1$. Work near radius
$$
                    h=c_2 (1+n)^{-1/2},
$$
with $c_2>0$ sufficiently small. On each real annulus $r\asymp r_0\le h$ we have the scaled $H^2$ bound in $(\log r,\phi)$,
$$
           \|V\|_{H^2}\le C^{n+1}e^{C\Lambda} r_0^{-n},
                                                               \tag{HS.11}
$$
uniform on a fixed smaller angular strip. To see it use (HS.8) on the singular terms. For $i\ge1$ the factor $r_0^{-1/A}$ is paid by the first power of $r_0$ with an extra polynomial cost in $n$, and the $i=0$ term has no log. Use the shifted energy bound for the regular correction. By angular Poincaré in $\phi$, its value and first log-radial and $\phi$ derivatives on any scaled annulus have norm at most that energy, before including the harmless $C^{n+1}e^{C\Lambda}$ factors. The factor $(1+n)^{n/2}$ is paid by $r_0^{-n}$.
 Fixed angular derivatives for this argument are available by narrowing the translation disk. For pointwise $\theta$ use one more such derivative and Sobolev embedding on the real circle, at each translated angle. To get second derivatives in $(\log r,\phi)$ use (HS.5) for the total homogeneous $V$ on a slightly larger annulus. Treat angular derivatives and first derivatives with angular derivatives as known from the preceding bounds. On the log cylinder the small second-order transverse perturbations are absorbed in the zero-side $H^2$ estimate for the constant Laplacian, which follows by Fourier transform in log radius and the sine series in $\phi$ after cutting off the log radius. Cutoff derivatives use the first-order bounds. Equivalently this estimate follows by the small perturbation inverse with the operator shifted by $-1$ and the known value placed on the right. Weak uniqueness on the strip for this shifted equation follows by energy and smallness of the coefficient perturbations including their first derivatives. This justifies (HS.11) also for the translated equations.

Let $\chi_0(r/h)$ be a cutoff equal to one below $h/3$ and zero above $2h/3$. Form the meromorphic continuation of
$$
                 \widehat V(z)=\int_0^\infty r^{-z}
                                     \chi_0(r/h)V\,\frac{dr}{r}
                                        \qquad(\Re z<-n).
$$
With $G=[\mathcal B,\chi_0]V$, equation (HS.5) gives
$$
       (\partial_\phi^2+z^2)\widehat V(z)
           =\widehat G(z)-
                 \sum_{j\ge2}P_j(\phi,\theta,z-j,
                              \partial_\phi,\partial_\theta)
                                        \widehat V(z-j).        \tag{HS.12}
$$
Here $\widehat G$ uses no second cutoff. The formula initially holds in the convergent half-plane by integrating derivatives against $r^{-z}$ and using (HS.11). It continues the transform by induction, with possible poles only at real integral points. The tail with $\Re(z-j)<-n-1$ is normally convergent because $h$ is small and the Taylor coefficients of the operator are exponentially bounded. New poles are simple for the inverse Dirichlet operator, with no pole at zero.

For $z=x+i\tau$ use the norm
$$
                \|B\|_{z}=\sum_{l=0}^2
                       (1+|z|)^{2-l}\|\partial_\phi^l B\|_{L^2_\phi}.
$$
On the lines $x=-n+d+1/2$, $d\ge0$ integral, take $L^2$ also in $\tau$, and on the circles of radius $1/4$ about $-n+d$ use the pointwise norm. Both bounds in a fixed smaller angular strip are
$$
      \|\widehat V\|\ \le\
           C^{n+d+1} e^{C\Lambda}(1+n+d)^{(d+1)/2}.            \tag{HS.13}
$$
We give details of the dependence on $d$, since losses from the log lengths cannot be absorbed into a fixed-grade estimate here.

For the initial lines $x\le-n-1/4$ use Plancherel and (HS.11) on dyadic annuli, differentiating the radial weight for the two powers of $\tau$. The norm is bounded by
$$
             C^{1+n} e^{C\Lambda}(1+|x|)^2 h^{-n-x}.
$$
For pointwise evaluation at bounded imaginary argument the same estimate follows by direct integration. If the annuli are used with upper radius $h$ the factor from variation of $r^{-x}$ for $x$ negative is bounded by using the upper annular radius first, with only the factor $2^n$ for (HS.11). For $G$ on the fixed cutoff annulus, the $L^2_{\phi,\tau}$ bound on the lines, or the pointwise $L^2_\phi$ bound on circles, is at most $C^{n+d+1}e^{C\Lambda} h^{-n-x}$. This uses the first-order commutator and the fixed angular margins in (HS.11). Both types of initial estimates hold on an angular strip that leaves a fixed margin for the recursion.

On every indicated shifted line or shifted circle away from the integers, the pencil inverse from $L^2_\phi$ to $\|\cdot\|_z$ has norm at most
$$
                        C\frac{1+|z|}{1+|\tau|}.
$$
Indeed use the two factors $z\pm2l$, $l\ge1$, with the distance to the relevant integer at least $1/4$. At very high or very low frequencies compared with $|z|$ the estimate follows immediately by the full quadratic denominator.
 For a requested terminal $d$ take $B=1+n+d$ and spend a strip loss of size $c/B$ for each application of $P_j$, with sufficiently small fixed $c$. The cost for that operator followed by the pencil inverse is at most
$$
      C^{j+1}(1+|x|)
           \left(1+\frac{B}{1+|z-j|}\right)^2
                 \ \le\ C_3^{j+1}\frac{B^2}{1+|x|}
                                                               \tag{HS.14}
$$
at all visited real parts $|x|\le B+1$. This follows from Cauchy's estimate for angular derivatives, the definition of the shifted norm, and $(1+|z|)/(1+|z-j|)\le 1+j$. The constants do not grow at large $|\tau|$.

Along a path ending at an initial line or circle, or a cutoff source, let $a$ be the total shift and $l$ the number of applications of (HS.14). Before the final shift all visited real parts are at least $-n-1/4$ and at most $-n+d+1/2$, and $2l\le a$. The product of the extra ratios $B/(1+|x|)$ is at most $C^B$ by separation of the successive real parts and $B^{\lceil B\rceil}/\lceil B\rceil!\le e^{\lceil B\rceil}$. Thus the cost along the path, before the initial bound, is at most $C^{B+a}B^l$. For $a\le d$ the remaining cutoff power is bounded by $C^{d+1}B^{(d+1-a)/2}$. A final pencil inversion on a cutoff term costs a polynomial in $B$, absorbed into $C^B$. For $a>d$ the last shift is the only one crossing the initial range, so $l\le (d+2)/2$. Use the extra factor $h^{a-d-1}$ there, with any polynomial in the overshoot absorbed into $C^{a-d}$. The number of paths of sum $a$ is at most $2^a$. The geometric tail is summable on choosing $c_2$ sufficiently small (the constants per unit **overshoot** use just the operator coefficients and the initial estimate at negative real parts, independently of that small choice). This proves (HS.13).

Move the Mellin contour from $x=-n-1/2$ to $x=-n+d+1/2$. This gives the finite expansion by residues through relative order $d$. For a direct justification integrate first against a smooth compactly supported test in log radius. The horizontal integrals vanish on sending their height to infinity, since its transform decays faster than any power there. Polynomial bounds on $\widehat V$ on this finite slab at large $|\tau|$ follow directly from (HS.12) in finitely many steps with the foregoing tail bound, starting with (HS.11). On the new vertical line Plancherel gives equality with a remainder in the weighted $L^2$ norm in log radius with $H^2$ in $\phi$. In particular one can take the side derivative $\partial_\phi$ in $L^2$ of log radius by the one-dimensional trace estimate. On $r=\delta t$, $1/2<t<2$, the norm of this remainder for $V$ and its $\partial_\phi$ trace is bounded by
$$
      C^{n+d+1}e^{C\Lambda}(1+n+d)^{(d+1)/2}
                                             \delta^{-n+d+1/2}
                                                               \tag{HS.15}
$$
when $2\delta<h/3$. The coefficients at the relative integer index $i$ are bounded, in $H^2_\phi$ and for the derivative trace, by
$$
                  C^{n+i+1} e^{C\Lambda}(1+n+i)^{i/2}
                                                               \tag{HS.16}
$$
in the polynomial norm with any fixed $A$. Indeed apply (HS.13) on the small circle about that pole. Residue coefficients in the divided log basis are contour integrals with the corresponding power of the offset from the center. The possible log degree is at most $i$ since each inversion can add at most one and all shifts are positive. A fixed polynomial factor and a fixed exponential in $i$ are harmless in (HS.16).

For the singular test at $0\le i\le n$, use the sharper (HS.8) instead of (HS.16), allowing the factor $1+|-n+i|$ for the derivative trace. To see the latter factor, one can use the ODE rather than a Sobolev trace with scaled weights. Off the sine kernel the endpoint derivative of the homogeneous Dirichlet inverse of $\partial_\phi^2+v^2$ has norm bounded uniformly from $L^2$ for integral $v$. In the sine series its squared norm is at most a constant times
$$
              \sum_{2l\ne |v|}\frac{(2l)^2}{((2l)^2-v^2)^2}
                     \le C.
$$
The log perturbation is absorbed as in HS3 on its $L^2$ source, and the primitive on the kernel costs only a fixed constant for the derivative. Thus the sharper bound is
$$
       C^{i+1} (1+|-n+i|) e^{C\Lambda}(1+n)^{i/2}
                                                               \tag{HS.17}
$$
for the trace. The use of (HS.8) here is valid because $\mathcal K_{n,\psi}-\Xi_{n,\psi}$ has finite energy. No differing coefficients through degree zero are possible. A nonzero negative leading polynomial-log term or a constant-degree term nonconstant in $\phi$ has infinite angular gradient energy in log radius, and a constant in $\phi$ cannot satisfy the two Dirichlet traces. The weighted remainder estimate also gives this comparison directly by integrating on shrinking log annuli.

## HS5. The exact product and its first terms

Normalize (HS.10) by writing it on the scaled interval in the form
$$
     t^{-n}\sum_{i=0}^{2M}(\delta t)^i
                   A_{n,i}(\log(\delta t),\theta;\psi)
                              +\mathcal E_{n,\psi}.
                                                               \tag{HS.18}
$$
With a different fixed $C$ the following bounds hold for $2\le n\le M$, on a fixed smaller angular strip in the coefficient estimate:
$$
 \begin{split}
        \|A_{n,i}\|&\le C^{i+1}e^{C\Lambda}(1+M)^{i/2},\\
        \|\mathcal E_{n,\psi}\|_{L^1(dt\,d\theta)}
                       &\le \exp[-c M\log M]
                \quad\text{if } \Lambda\le 1+\log M .
 \end{split}                                                     \tag{HS.19}
$$
Use a smaller fixed $A>1$ for the product polynomial norm. In fact a bound in the individual norms with parameter $2A$ suffices, by the binomial formula. The factor $C$ multiplying $\Lambda$ can be fixed independently of $\sigma,M$. At index $i$ the log degree is bounded by $i+2$, which suffices.

Indeed $s\,\partial_T=\partial_\phi$ at the ray. The regular term of $W$ starts at degree two. At relative order $j$ after removing that degree, (HS.16) for $n=0$ costs at most $C^{j+1}(1+j)^{j/2}$, absorbing the two extra fixed orders. In the singular derivative divided by $n$ use (HS.17) through index $n$, and (HS.16) afterwards, absorbing $C^n$ into $C^i$ when $i>n$. Multiply by $J$ of (HS.6). This gives the coefficient bound. For the actual product use (HS.15) at $d=2M+2$ for $W$ and $d=2M$ for the singular pair. Here $\delta/h\to0$. After removing the leading radial powers the remainder bounds are at most $C^M e^{C\Lambda}$ times $(C\delta\sqrt M)^{2M}$ times a fixed polynomial in $M$. The other factors in the product have $L^2$ norms at most $C^M e^{C\Lambda}$ using the finite formulas and $|V(\log(\delta t))|\le (2/\delta)^{1/A}\|V\|$. The products of two remainders are controlled by Cauchy–Schwarz. The omitted finite products of higher total degree and analytic tails of $J$ have the same bound. Since $\sigma>1/2$, this proves (HS.19).

We need additional structure only at fixed low relative orders. Set
$$
 \begin{split}
    P(\psi)&=c\cdot\psi,\qquad
       B_n(\psi)=\frac{c\cdot L_0\psi}{2(n-1)}
                           -\frac{(L_0 c)\cdot\psi}{6},\\
    \lambda_n&=\frac{n-4}{n}\frac{4b^2 n(n+2)(n-6)}
                                     {120\pi(n-1)(n-3)}
                                   \quad(n\ge4).
 \end{split}
$$
For $i\le n$ the following identities hold, writing $[L^j]$ for ordinary polynomial coefficients:
$$
 \begin{array}{ll}
    A_{n,0}=2P(\psi), \qquad A_{n,1}=0,\qquad
                       A_{n,2}=B_n(\psi),\\
    A_{n,3}=\sqrt2 B_n(\psi)+b_n P(\psi),\\
    [L] A_{n,4}=2\lambda_n P(\psi),\qquad
    [L] A_{n,6}=\lambda_n B_{n-4}(\psi)\quad(n\ge8).
 \end{array}                                                     \tag{HS.20}
$$
The real constants $b_n$ are bounded. At relative order six there is no squared log. At $n=6$ the coefficient $[L] A_{6,6}$ is zero.

Here is a check on normalization and chart dependence. Relative two uses the sine solution against the constant potential in (HS.5), with coefficient $L_0\psi/[4(n-1)]$ multiplying $\sin(n\phi)$ for the singular test and $-L_0 c/12$ multiplying $\sin(2\phi)$ for the regular one. The relative-two extra sine is forbidden by parity for the former and $y_4=0$ for the latter. This includes the singular degree zero at $n=2$. The conformal cubic change produces no new sine there or in degree four for $W$ since its coefficient is imaginary. At relative three the only source is $P_3$. Its two ray derivative ratios to the constant operator correction, with $Y$ replacing $L_0$, are $+\sqrt2$ on the first chamber ray, by L2 and the sign of $p$ (also for $n=4$ by BL2). There is no quartic boundary correction in this chart. The remaining scalar potential difference and the cubic coefficient of $J$ contribute bounded multiples of $P(\psi)$.

For the first log use LM2, including its calculation for $n=6$. It is unaffected by analytic substitution tangent to the identity since no earlier log occurs. Possible changes of earlier homogeneous choices do not alter the coefficient by the relative-two compatibility and parity. For $n=4$ the zero-degree angular operator has no kernel. In (HS.10) the derivative brings the ratio $(n-4)/n$, giving $\lambda_n$. At relative six the log term is precisely the relative-two correction for this new sine, including the regular correction of $W$. The potential $P_2$ and zero-side traces give that correction uniquely in the indicated parity as in LM2. This proves (HS.20).

For any fixed $I$ and $0\le i\le I$, $i\le n$, we have the sharper bound with constants allowed to depend on $I$
$$
  \|A_{n,i}\|\le C_I e^{C_1\Lambda}
                   (1+n)^{\lfloor i/4\rfloor}.
                                                               \tag{HS.21}
$$
At $i=4,8$ the part costing $(1+n)^{i/4}$ can be taken as a polynomial-log scalar multiplier of $P(\psi)$. More precisely,
$$
       \|A_{n,i}\|_{L^2_\theta}
            \le C_I(1+n)^{i/4}\|P(\psi)\|_2+
                    C_I e^{C_1\Lambda}(1+n)^{i/4-1}\|\psi\|_2
                           \qquad(i=4,8).                      \tag{HS.22}
$$
Use these bounds for the finite set of log coefficients as well.

For the proof it suffices to take $n>2I+2$ since the finite exceptions are absorbed into $C_I$. In the recurrence of HS3 each inverse then costs $C_I/n$ and transverse derivatives cost $C_I n$ apiece. Angular derivatives through fixed orders cost $C_I e^{C_1\Lambda}$ in total by the initial strip bound. Relative indices two and three in (HS.5) have no transverse derivatives. Thus each growth factor $n$ requires at least four units of relative order, proving (HS.21) including the endpoint derivative by (HS.17). At $i=4,8$ the maximal count requires using only shifts by four and terms with two transverse derivatives, with no angular differentiation on the test. The entire regular factor must then be its leading $c$, and the resulting contribution is scalar times $P(\psi)$. All other terms have one fewer such power of $n$. This proves (HS.22). These estimates do not ask for vanishing of a higher regular pressure logarithm.

## HS6. Separating the two phases on a complex contour

Use a real dual vector, represented at each grade by an even trigonometric pair $\psi_n$ through degree $K$, and normalize $\sum_{n=2,4,\ldots,M}\|\psi_n\|_2^2=1$. Use (HS.18) without the remainder and sum over $n$, obtaining a scalar function $B(t,\theta)$. We claim for some fixed integer $I$ and all sufficiently large $M$
$$
       \|B(e^{iv},\theta)\|_{L^2(0\le v\le 2\pi(I+4),\,d\theta)}
                                                     \ge M^{-20}.
                                                               \tag{HS.23}
$$
The contour is on the logarithmic covering. No reality or positivity on the contour is assumed.

Put $\gamma=2\sigma-1>0$. Fix $I\ge10$ so large that $\gamma I/2>50$. By (HS.19) and the log norm, omitting relative indices above $I$ costs less than $M^{-30}$ on the contour, for sufficiently small $\kappa$ and sufficiently large $M$. Indeed each $i$ costs at most a fixed power of $M$ times $(C_I M^{-\gamma/2})^i$, and the bounded number of turns costs just a constant from $e^{|\log(\delta t)|/A}$. The retained expression has the form
$$
                   \sum_{k,j} b_{k,j}(\theta)\,
                            t^{-k}(\log(\delta t))^j ,
                     \qquad 0\le j\le I+2 .
$$
If (HS.23) fails, each vector of ordinary coefficients has norm
$$
                \left(\sum_k \|b_{k,j}\|_2^2\right)^{1/2}
                                      \le M^{-19}.
                                                               \tag{HS.24}
$$
Indeed use the points $v+2\pi l$, $l=0,\ldots,I+2$, for $0\le v\le2\pi$, and interpolate the bounded-degree polynomial at the log arguments $\log\delta+iv+2\pi i l$. The inverse costs at most $C_I(1+|\log\delta|)^{I+2}$. Apply Fourier orthogonality in the remaining $v$ variable.

Use the combined $\ell^2_n L^2_\theta$ norm below, extending data by zero outside the grade list. Write $P_n=P(\psi_n)$, $B_n=B_n(\psi_n)$ when no argument is displayed. Put $E_K=e^{C_2 K}$ with $C_2$ large enough to cover the fixed angular estimates. We may take $E_K\le M^{\gamma/10}$ by the choice of $\kappa$. Constants in $O(\cdot)$ are independent of $M$. Only exponents $k\ge0$ in (HS.24) will be needed, so every term used has $i\le n$ at its own contributing grade. Thus the true regular correction to the singular test cannot affect these particular coefficients.

1. At $k=n,\ j=0$, for $n\ge2$ even, one gets
$$
                          \|P\|\le C\delta^2 E_K .
                                                               \tag{HS.25}
$$
The leading term is $2P_n$, the next $\delta^2 B_{n+2}$. The terms from $i=4,6,\ldots,I$ cost at most $C_I\delta^4 M E_K$ by (HS.21) and $\delta^2 M=M^{-\gamma}$. At $k=0$ similarly the first term is $\delta^2 B_2$. Hence $\|B_2\|\le C M^{-\gamma} E_K$.

2. For $n\ge4$ use $k=n-3,\ j=0$. Relative order one contributes zero. The order three term is $\delta^3(\sqrt2 B_n+b_n P_n)$. The higher terms start at five and are bounded in total by $C_I\delta^5 M E_K$. Thus
$$
                               \|B\|\le C M^{-\gamma} E_K .
                                                               \tag{HS.26}
$$

3. At $n\ge8$ form
$$
        \delta^{-6} b_{n-6,1}
                   -\lambda_{n-2}\delta^{-2} b_{n-2,0}.
$$
The two contributions from $P_{n-2}$ cancel. The result is
$$
      \lambda_n B_{n-4}(\psi_n)-\lambda_{n-2} B_n(\psi_n)
                                      +O(M^{-\gamma}E_K).
                                                               \tag{HS.27}
$$
For clarity, on the first line of this subtraction the next relative index is eight. After scaling its cost by (HS.22) is at most $C\delta^2(M^2\|P\|+M E_K)$. Index ten and higher even indices cost at most $C_I\delta^4 M^2 E_K$. On the second line the next relative index is four. Its cost including $\lambda_{n-2}$ is bounded by $C M\delta^2(M\|P\|+E_K)$ by (HS.22), and higher terms by $C_I\delta^4 M^2 E_K$. These are the errors stated by (HS.25). The small coefficient bound (HS.24) is more than sufficient after the two scalings.

Since $\lambda_n-\lambda_{n-2}$ stays bounded, (HS.26) and (HS.27) imply
$$
    \left\|\lambda_n \frac{2 c\cdot L_0\psi_n}
                                  {(n-5)(n-1)}\right\|
                           \le C M^{-\gamma}E_K\quad(n\ge8).
$$
Here we subtracted the same $B_n$ at the two different exponents and used the actual formula (HS.20). The ratio $\lambda_n/(n-5)$ has a positive lower bound for $n\ge8$ by $b>0$. Using (HS.26) again gives
$$
            \|(L_0 c)\cdot\psi_n\|
                           \le C M^{-\gamma}E_K\quad(n\ge8).
                                                               \tag{HS.28}
$$
Thus $\|\omega'\psi_n\|\le C M^{-\gamma} E_K$ for those indices, by $\det(c,L_0 c)=\omega'$ and the bounded entries of the cofactor matrix.

The real analytic $\omega'$ is nonzero at the simple zeros of $\omega$, so its zero set is finite of finite multiplicities. A trigonometric pair of degree $K$ has supremum norm at most $C\sqrt{1+K}$ times its $L^2$ norm by Cauchy–Schwarz. Remove intervals of total length $c/(1+K)$ about those zeros, equally divided, with $c$ small. At least half the squared mass remains, and on the remainder $|\omega'|\ge c'(1+K)^{-C'}$. It follows from (HS.28) that the total squared input mass for $n\ge8$ tends to zero.

4. At $n=2,4,6$ write
$$
                   \psi_n=c P_n/|c|^2+J_0 c\,v_n,
                          \qquad J_0(c_1,c_2)=(-c_2,c_1).
$$
The first term tends to zero in $H^2$ by (HS.25) and interpolation with the bound $C(1+K)^4$ in $H^4$. The second has
$$
       B_n(J_0 c\,v_n)
           =-\frac1{n-1}\left(\omega v_n'
                            +\frac{n+2}{6}\omega' v_n\right).
$$
For each fixed $a>1/2$ there is a bound
$$
                  \|v\|_2\le C_a\|\omega v'+a\omega'v\|_2
                                                               \tag{HS.29}
$$
for smooth periodic $v$. On $(0,\pi)$ let $f=\omega v'+a\omega'v$. Near zero integrate $(|\omega|^a v)'=|\omega|^a f/\omega$ from zero. Thus the modulus of $v(x)$ there is bounded by $C\int_0^1 t^{a-1}|f(tx)|\,dt$. Minkowski's inequality gives the norm bound by $\int_0^1 t^{a-3/2}dt<\infty$. The other endpoint uses the same estimate integrating backwards. The compact middle interval follows from the integrated formula or the ordinary bounded-coefficient equation there. The other half of the circle is identical. All three coefficients $(n+2)/6$ exceed $1/2$. Thus (HS.26) forces these remaining input norms to tend to zero.

This contradicts normalization and proves (HS.23). In particular this argument did not invert a first-order transport with a smooth endpoint condition on arbitrary data. The low rows here are dual estimates on a restricted test family. They are consistent with the real scalar compatibility tests of BL2 on the unrestricted range.

## HS7. Actual interpolation on a real annulus

On a fixed rectangle in $\log t$ containing a real interval about zero and the contour of (HS.23) with room, the finite expression $B(t,\theta)$ is bounded by $C^M$ on a fixed angular strip. This follows by summing (HS.19) with the fixed-contour bound for the log polynomial, using $\delta\sqrt M\to0$. It is real on the physical rectangle and even in the real angle. The real transfer in HL4, now with a fixed larger number of turns, gives on any fixed sufficiently small interval $I_0$ about $t=1$
$$
                  \|B\|_{L^2(I_0\times S^1)}\ge e^{-C_0 M}.
                                                               \tag{HS.30}
$$
For a scalar reduction in that argument choose a contour point where the $L^2_\theta$ norm is at least $c M^{-20}$. Pair the angular dependence with a unit complex $L^2$ vector attaining that norm at this point, fixed over the rectangle. The scalar estimate applies, and its real norm is bounded above by the stated full one. This proves (HS.30) without assuming control of analytical continuation by real data on an arbitrary infinite-dimensional unit ball.

Use a fixed nonnegative cutoff $\chi_1(t)$ supported in $|t-1|<1/4$ and equal to one on $I_0$. On this support approximate $B(t,\theta)$ by a real even Fourier polynomial of degree $L M$ in angle, with coefficients polynomials through degree $L M$ in $t-1$. On enlarging the original rectangle, the same $C^M$ estimate holds on $|t-1|\le1/2$ and a smaller angle strip. Taylor and Fourier truncation therefore have uniform combined error $C^M e^{-c L M}$ and coefficient Euclidean norm at most $C^{(1+L)M}$. Take $L$ fixed sufficiently large. Calling this polynomial $Q$, pair the dual density (HS.10) with the real speed $\chi_1 Q$. The contribution of the finite expression (HS.18) is at least
$$
                 \int\chi_1 |B|^2\,dt\,d\theta
                                     -C^M e^{-c L M}.
$$
The true omitted remainder costs at most $C^M e^{-c' M\log M}$ by (HS.19) and the supremum bound for $Q$ on the support. Thus the actual transpose on the indicated finite coefficient space has lower singular bound $e^{-C_3 M}$, including the cost of the norm of $Q$. Finite-dimensional singular value decomposition now gives the right inverse. Each fixed derivative of the cutoff basis costs at most a fixed polynomial in $M$ times a constant depending on its order, with a fixed exponential allowance independent of derivative order. This proves (HS.4). The retuning coefficients and retuned physical directions obey the same kind of bounds by the real spectral matrix formula. All operations were on the chamber while keeping the physical exterior plane experiment fixed.

## HS8. The scale and the remaining questions

For example any unscaled derivative targets supported at $M-6<n\le M$ with size at most $C_4^M M^{M/2}$ on this angular test family cost, in any fixed physical graph order,
$$
                C_a M^{C_a}(C_5 M^{1/2-\sigma})^M .
$$
These costs are summable over $M$ for the fixed background. This consequence follows from (HS.3)–(HS.4) including all real lower responses for the prescribed Green tests. The target growth is of the size permitted by FM for individual accessible regular trace coefficients on a fixed signed box, though FM alone does not supply such a bound for a sequence of nonlinear errors in these Green coordinates.

The theorem permits angular bandwidth increasing logarithmically in grade. It does **not** give an angularly unrestricted inverse, nor a path of genuine rooms whose nonlinear errors obey the indicated bounds. In particular the test in (HS.2) includes functionals of lower angular coefficients, possibly outside the measured Fourier range. Fixed spectral and analytic constants in the proof need not persist as a sequence of directions is integrated. A sequence of smooth buried motions avoiding the vertex at their respective finite steps can lose the original signed analytic radius. The estimates do not show that the analytic neighborhoods in FR survive or that all lower angular readings are restored. Thus the full pressure on the open face and a legal limiting matched room remain unresolved.


# Actual Fourier readings of the pressure, with a power of growing bandwidth

## HP1. Removing the triangular mixtures

Use HS, including all its physical assumptions and its choice of the base member before increasing the grade. The graph coordinate $s$ there is fixed in an open neighborhood of the rim for all the variations. Take the actual same-direction conormal on the **exposed** face, restricted from the chamber. Its sign is chosen so that the derivative into the chamber on the second straight ray has positive leading factor at $n=2$. This differs by at most a fixed sign from the outward convention. Multiply by the analytic conjugating factor and divide by the common physical unit factor in the scaled chart, normalized to one at the edge. Equivalently one may use the ordinary physical conormal after the same constant scale and sign normalization. The variants differ from the inward $S$ derivative of $W$ by a scalar analytic multiplier equal to one at zero. On the second ray let $s_2=T$.

Write $D_n(\theta)$ for $\epsilon_n$ times the pair of **ordinary log-free coefficients at the indicated power** $s_2^{n-1}$ in this pressure, taking the coefficient of $(\log s_2)^0$ when there are logs at that power. The entire expansion, including logs, is used in the calculation. Since $\partial_S(r^n\sin(n\phi))=\epsilon_n n s_2^{n-1}$ on that ray, $D_n$ has leading part $n y_n$. A change of pressure to the discrepancy against the given true exterior has the same derivative up to sign. The exterior is fixed. One can also take the physical scaled arm parameter $q$ instead of $s_2$, as shown at the end.

**Theorem HP.** For every $1/2<\sigma<1$ there is an $\varepsilon>0$ such that for all sufficiently large even $M$ the conclusion (HS.4) holds for the actual map
$$
     P\longmapsto
         \left(
             \frac{\delta^{n-1}}{n}\frac{\pi}{2}
                     \int\psi\cdot\dot D_n\,d\theta
         \right)_{2\le n\le M,\ n\ {\rm even},\ \psi},
             \qquad \delta=M^{-\sigma},
                                                               \tag{HP.1}
$$
where $\psi$ comprises all the orthonormal even real Fourier readings on both components through $\lfloor M^\varepsilon\rfloor$. There are no lower-grade readings outside these frequencies in the definition of (HP.1). Only a buried variation with the same three retuning controls and the dual frame is used.

This is a finite, growing set of real readings on a fixed room. The inverse is for the derivative. In particular it does not produce a uniform inverse for every angular frequency at a fixed grade.

## HP2. Analytic size of the triangular change

For any pair $V$ satisfying the homogeneous equation with the same zero sides near the rim, let $\mathcal C_{n,\psi}(V)$ use the local cylinder in HS1. For analytic $\psi$ the recursion gives
$$
    \mathcal C_{n,\psi}(V)
       =\frac{\pi}{2}\left(\int \psi\cdot D_n(V)\,d\theta
            +\sum_{\substack{2\le l<n\\ l\ {\rm even}}}
                        \int (T_{nl}\psi)\cdot D_l(V)\,d\theta\right).
                                                               \tag{HP.2}
$$
Here $T_{nl}$ acts on angular functions, not Fourier coefficients separately. The same identity applies to the derivative $Y_*$, since it solves the homogeneous equation and has zero traces in some neighborhood of zero. We give a quantitative construction of (HP.2) rather than inverting an unspecified triangular matrix.

Put $\Delta=n-l$ and fix a small $\xi>0$. Use a parameter $L\ge1$ for reciprocal strip width, independent of the log variable. The input angular norm in this step is supremum on a strip of half-width $a$, inside a fixed analytic strip of the signed graph. On a narrower strip of half-width
$$
                    a'=a-\frac{c_1\Delta}{L n^{1+\xi}}>0
$$
we have
$$
             \|T_{nl}\psi\|_{a'}
                   \le (C L n^{1/2+\xi})^\Delta\|\psi\|_a .
                                                               \tag{HP.3}
$$
The constant $c_1>0$ can be arbitrarily small and fixed, at the price of a larger $C$.

To prove this, form the regular expansion by prescribing all the even $D_l$ successively. At each even degree the new angular sine has nonzero derivative $l$ after the stated sign, so this is possible even with earlier logs. At odd degrees there is no kernel. For the contribution of the $l$th pressure take leading homogeneous angular term $\sin(l\phi)d(\theta)/l$, and all subsequent prescribed pressures zero. The singular expansion starts with $\sin(n\phi)\psi$. In extracting the constant pairing the total relative degree of the two corrections and of the analytic Green density is $\Delta$. The argument requires estimates on these two short expansions only.

Let $B=L n^{1+\xi}$ and take the regular input as a single Fourier monomial $d=e^{ik\theta}$ on a selected component, extracting the exponential throughout. After extraction replace $\partial_\theta$ by $\partial_\theta+ik$ on that expansion. The output symbol before integration by parts is polynomial in $k$, which may now be taken complex with $|k|\le B$. Each relative increase $j$ in (HS.5) has at most $j$ angular differentiations. In the scaled cylinder flux a term with an angular differentiation has a positive relative increase as well. Indeed the unscaled flux has one surface radius factor and the unscaled angular derivative has no transverse inverse radius. The meridian chart's angular derivatives even vanish to degree five. The pressure derivative at the second ray uses just the trace derivative times its analytic factor. Consequently the final degree in $k$ is at most $\Delta$.

Use the weighted pencil estimates of HS3 on each expansion, with the trace improvement used in (HS.17), and spend a fixed small multiple of $c_1/B$ per unit of relative increase in strip loss. A source shifted by $j$ costs at most $C^{j+1} B^2$ times the earlier weighted value, and the inverse at frequency $v$ costs $C/|v|$ for the value. The same bound holds for the endpoint derivative divided by $|v|$ by the sine-series estimate of HS4. All frequencies in this calculation satisfy $l\le |v|\le n$. The regular pressure normalization adds a homogeneous sine chosen so that its signed endpoint derivative cancels the previously computed value of the ordinary pressure coefficient. For the current forced term this has the same estimate by the divided derivative bound. Contributions from multiplication of older terms by the analytic pressure factor have at most $C^{j+1}$ cost at a shift of $j$, since the derivative frequency ratio is at most one there. This extra operation can have $j=1$ but does not use the factor $B^2/|v|$.

Along a path to relative degree $d\le\Delta$, at most $d/2$ shifts cost $C^{j+1} B^2/|v|$. The product of the ratios $n/|v|$ is bounded by $C^\Delta$. For a path descending from $n$ this follows as in HS3. For a path starting at $l$ and ascending one uses instead the bound $C^\Delta$: if $l\ge n/2$ all ratios are at most two, otherwise $n\le2\Delta$ and one uses the whole factorial product. Thus in both cases the bound $C^\Delta$ suffices.
 There are at most exponentially many paths in $\Delta$. The initial factor $1/l$ in the regular expansion pays for one derivative in the cylinder, up to $n/l\le1+\Delta$. If that derivative is angular it may cost $B/l$, which is also admissible since $B/l\le(1+\Delta) B/\sqrt n$ and it uses at least one degree of the cylinder coefficient. Radial logarithmic differentiation is bounded in the divided norm of HS3, and the constant term of a product of log polynomials uses only their ordinary constants. Cauchy's inequality bounds all fixed chart and flux coefficients by $C^{j+1}$ at relative order $j$. These estimates prove the symbol bound
$$
                        (C B/\sqrt n)^\Delta\|\psi\|_a
$$
on the intermediate strip of width $a-c_1\Delta/(2B)$ for $|k|\le B$. This also proves (HP.2) algebraically by taking the adjoint in the angular variable.

Explicitly, expand the symbol in $ik$. The $r$th coefficient has an additional factor $B^{-r}$ by Cauchy's estimate in $k$. Transfer the $r$ derivatives of the Fourier monomial onto that coefficient by integration by parts. The remaining strip loss $c_1\Delta/(2B)$ costs at most $r!(2B/(c_1\Delta))^r$ by Cauchy's inequality. Since $r\le\Delta$, the total additional cost is at most $C^\Delta$ including the sum over $r$. This proves (HP.3).

## HP3. Inversion in two angular norms

Normalize by $\delta^{n-1}/n$ as in (HP.1). A dual coefficient at index $n$ contributes to the lower index $l$ by
$$
                         \frac{l}{n}\,\delta^{n-l} T_{nl}.
$$
The strictly triangular part is nilpotent. In the finite inverse sum over descending paths, the total strip loss in (HP.3) is bounded by
$$
              \frac{c_1}{L}\sum_{i=2}^\infty i^{-1-\xi}
$$
since $\Delta/n^{1+\xi}\le\sum_{i=l+1}^n i^{-1-\xi}$ and these index intervals are disjoint on any path. Start from a small fixed strip for $L=1$ or its division by $L$ in general. Choose $c_1$ small so that a fixed fraction remains.

Take $K=\lfloor M^\varepsilon\rfloor$, $L=1+K$, and write $\psi^0_n$ for a real dual vector of Fourier tests as in (HP.1) with combined norm one. Let $\psi_n$ be the resulting inverse coefficients so the functional is exactly the sum of the scaled $\mathcal C_{n,\psi_n}$ on the derivative. With $\ell^2$ over indices and supremum on the remaining strip of width $c_2/L$, (HP.3) gives
$$
         \|\psi^0\|\le C\sqrt L,\qquad
         \|\psi-\psi^0\|\le C\sqrt L\,
                              (\delta L M^{1/2+\xi})^2 .       \tag{HP.4}
$$
Indeed the first estimate is a Fourier sum, and the second uses at most $2^d$ paths at total drop $d$, each costing at most $(C\delta L M^{1/2+\xi})^d$. The first drop has size two. Summing this scalar majorant over $d$ bounds the $\ell^2$ norm by the triangle inequality. We choose $\xi,\varepsilon>0$ so that $\xi+\varepsilon<\sigma-1/2$. Independently the same calculation with $L=1$ on a fixed initial strip gives $\|\psi\|\le C e^{C K}$ on a fixed smaller strip, by the initial Fourier bound. Both bounds concern the same inverse since the inversion is finite and algebraic.

## HP4. Polynomial angular losses

For use on the **real angle** in the contour argument of HS6 we give the necessary replacements for the factor $e^{C\Lambda}$ of HS. Let $L=1+K$ and let the analytic input at one grade instead have supremum $\Gamma_n$ in the strip of width $c_2/L$. The entire argument in HS3–HS5 gives
$$
       \|A_{n,i}\| \ \le\
         C^{i+1} L^{2i+C_3}(1+M)^{i/2} \Gamma_n
                                                               \tag{HP.5}
$$
on a smaller strip of width $c_3/L$, with $C_3$ fixed. The omitted remainder in (HS.18) is still bounded in $L^1$ by $\Gamma_n e^{-c M\log M}$ for sufficiently small positive $\varepsilon$.
Here are details. At each step of (HS.8) the angular cost gains at most $L^2$ by Cauchy's estimate with the narrower strip. This contributes $L^i$ over a total shift $i$ and applies as well in (HS.17). A bounded number of fixed extra derivatives costs $L^{C_4}$ with fixed $C_4$. Leave the radii $h_n,h$ unchanged. In (HS.9) and (HS.11) this gives $L^{n+C_5} \Gamma_n$ in place of $e^{C\Lambda}$ after increasing a fixed constant $C_5$, since the finite cutoff uses $i\le n+2$. This includes the fixed derivatives in the regular energy, angular translation and annulus estimates. In (HS.14) each visited pencil now costs the additional $L^2$, so that at index $i$ the total in (HS.16) is at most $L^{n+i+C_6} \Gamma_n$. Use it only for $i>n$ and use (HS.17) through $n$. This proves (HP.5) after the product with the fixed $W$. In the order $2M$ remainders the extra power is at most $L^{4M+C_7} \Gamma_n$ and in the finite products it is bounded termwise as in (HP.5). It is paid by $(\delta\sqrt M)^{2M}$ when $2\varepsilon<\sigma-1/2$. This proves the stated remainder bound. Throughout the proof a translated shift is taken only on a smaller input strip, so no extension of narrow-strip data to a fixed strip was assumed for (HP.5).

For fixed $I$, $i\le I,\ i\le n$, the sharper (HS.21) now has right side
$$
                       C_I L^{C_I}(1+n)^{\lfloor i/4\rfloor} \Gamma_n .
$$
For (HS.22) retain the same first term and replace the input factor in the second term by $L^{C_I} \Gamma_n$. Indeed the maximal terms at four and eight still have no angular derivative on the data. Only finitely many differentiations are used at the other terms. The powers in these estimates are fixed before choosing $\varepsilon$.

## HP5. The real measurement estimate

Run HS6 with $\psi$ from (HP.4). Put $\gamma=2\sigma-1$ and fix $\xi=\gamma/8$. Choose $I$ with $\gamma I/4>60$. All constants and polynomial powers through this fixed order can be fixed before taking $\varepsilon$ small. On the $I+4$ turns, in real $\theta$, (HP.5) bounds the discarded tail by $M^{-30}$ for sufficiently small $\varepsilon$, since $L^2\delta\sqrt M\le C M^{-\gamma/4}$ and $\|\Gamma\|_{\ell^2}\le C\sqrt L$ by (HP.4).

If the contour lower bound fails, (HS.24) follows unchanged. Equations (HS.25)–(HS.28) then hold with $E_K$ replaced by $C_I L^{C_I}$ after increasing the fixed exponent. The reason is that these are finite norm inequalities for linear differential expressions, using the improved estimates just proved at orders four and eight. Their derivations never applied a Fourier truncation to the products or the low-order relations. Thus for $n\ge8$ they give
$$
                 \|\omega'\psi_n\|_{\ell^2_n L^2_\theta}
                             \le C_I M^{-\gamma}L^{C_I}.
$$
Replace $\psi_n$ here by $\psi_n^0$. By (HP.4) this adds at most $C L^{5/2} M^{-\gamma+2\xi}$. The Fourier concentration estimate of HS6 for $\omega'$ costs at most an additional fixed power of $L$. Choose $\varepsilon$ small enough so that the resulting total tends to zero. For $n=2,4,6$ the $H^4$ bound needed for interpolation costs at most $C L^{5}$ from (HP.4) and Cauchy. With $\varepsilon$ sufficiently small, this again proves that the parallel term tends to zero in $H^2$. Apply (HS.29) to the other term. Finally (HP.4) gives vanishing of the low $\psi_n^0$ too. This contradicts their combined normalization with the higher tests.

For the remaining transfer and profile interpolation of HS7 use the **second**, fixed-strip, bound in HP3. Every input estimate in HS3–HS5 used only its analytic norm on the initial strip, so the finite expression there has upper bound $C^M e^{C K}$ on a fixed smaller strip and the fixed larger rectangle in $\log t$. This is at most $C_8^M$. Use the actual remainder estimate in HP4 on the real support. Thus the same transpose argument and right inverse apply to (HP.1).

If using $q$ instead of $s_2$, substitute $s_2=q f(q,\theta)$ where $f(0,\theta)=1$ and $f=1+O(q^3)$ analytically. A trace coefficient of degree $a-1$ with log degree $j$ carries the factor $f^{a-1}(\log f)^j$ in contributing to the ordinary physical coefficient. At relative index $r\ge1$ its Taylor coefficient, including the $1/j!$ convention for the logs, has size at most
$$
                         C^{r+1}(1+a)^{r/3}.
$$
To see this use the circle of radius $c(1+a)^{-1/3}$, on which $f^{a-1}$ and the log factors are uniformly bounded. The same estimate holds on a fixed smaller angular strip. In the regular prescription of HP2 these optional shifts thus cost at most $(C B/\sqrt n)^r$ and have no test derivatives. Their inclusion does not change (HP.3). This proves the physical-parameter version as well.

For a fixed $M$ the retuned chart and the selected measurements are differentiable near zero in the finite profile parameters. This follows from the bordered system and the ordinary finite expansions, or by (HS.2), (HP.2) and the local constant pairing on unchanged charts. A nonsingular minor of (HP.1) therefore gives a genuine open set of nearby readings at fixed $M$. The radius of this last nonlinear set is not asserted uniform here. In particular neither this finite rank statement nor the growing bandwidth provides the exact disappearance of a discrepancy on an open face.


# Nonlinear pressure blocks on one actual envelope

## HN1. Result

Use HP in the actual physical pressure parameter $q$. Fix a signed real analytic member of the finite construction SN with the low data in HS. Its true exterior experiment, the chamber doublet, the three buried spectral adjustments and the two interior frame tests are fixed in advance. Take $1/2<\sigma<1$, $\delta=M^{-\sigma}$, and $K=\lfloor M^\varepsilon\rfloor$ as in HP. For an even $n$, let the reading be the $K+1$ real even Fourier coefficients of each component of the actual pressure coefficient multiplying
$$
                             q^{n-1}(\log q)^0 .
$$
Use the same sign, scaling and conormal direction on the actual exterior and chamber readings. The choice includes the original physical conormal after the fixed scaling. No higher-log term is combined with the reading. The fields themselves include all powers and logs.

**Theorem HN.** A constant $A_*>0$ can be chosen so that for every sufficiently large even $M$ one can change the buried wall of this same fixed member, keeping its entire envelope and its prescribed plane unchanged, to satisfy simultaneously the following exact conditions.

* For all even $2\le n<A_* M/\log M$ the indicated chamber readings are unchanged from the fixed member.
* For all even $A_* M/\log M\le n\le M$ the indicated chamber readings agree with the readings of the **actual exterior**.
* The complete doublet, the frame tests and the neighboring spectral gaps persist. The far three real retunings and the wall changes cost at most $C_a e^{-cM}$ in every fixed smooth order $a$. Outside the retuning supports the changed wall is supported within $\delta/2<s<2\delta$ as in HS. In particular the signed analytic boxes of FR of radius $R=c_0\delta$ are unchanged, and $M R\to\infty$.

In the second item one may instead prescribe arbitrary real readings of size at most $C_0^n n^{n/2}$ at each listed grade, for a fixed $C_0$, with adjusted constants. The result is not by successive changes to the preceding member. Each new room is made directly from the one fixed seed. The unchanged readings at low grades need not agree with the exterior except at grades where this is known at the seed. The theorem does not give vanishing pressure discrepancy jets through $M$.

## HN2. Uniform normalized nonlinear estimates

Use the finite profile space in HS7 with its Euclidean coefficient norm and real cutoff. The coefficient degrees are $O(M)$. On its support every basis function has all fixed derivatives bounded by fixed powers of $M$ times constants depending on the derivative order, because $|t-1|<1/4$. The number of coefficients is polynomial in $M$. Extend each profile to a wall variation as in HS1 by a fixed local graph construction scaled at $\delta$ in the transverse variables and held off the other wall. For example in a chart of the first wall multiply the increasing-$q$ displacement by a normal-coordinate cutoff equal to one there and zero at distance $c\delta$ for sufficiently small fixed $c$. The two boundary images stay separated. All real graph costs through any fixed order are bounded by $C_a M^{C_a}$ times the coefficient norm, before retuning.

There is a complex coefficient ball of radius at least $c M^{-C}$ on which the pullback and the three compensations give holomorphic pairs with uniformly bounded energy. Here and in what follows the two real components are complexified separately. To verify this, use the bordered form with the two fixed dual frame tests in untouched interior sets. For a core perturbation small in $W^{1,\infty}$ the metric and density are analytic in the input on this ball by the Jacobian formula. On a fixed smaller ball of this norm the bordered inverse is uniformly bounded by a Neumann series about the fixed inverse. Its symmetric two by two matrix of remaining equations is analytic, and its derivative in the three remote parameters is invertible by the fixed spectral condition. The analytic implicit function theorem in this fixed form neighborhood, or a contraction using its fixed derivative, gives the compensations. The analytic functions and radii here use the real base member only. Restriction to the finite spaces costs only the polynomial change of norm just given. The real compensated fields are the actual physical pair, and for small real changes the spectral gaps and the wall conditions persist by the fixed neighborhoods of the base member and continuity of the Dirichlet forms.

On this complex ball all fields, denoted $V$, solve the unchanged **real operator** on a fixed fraction of the inner collar $r<c_3\delta$, with zero side values. Let $\mathcal N_M$ be the finite vector of normalized nonlinear readings, using exactly the factors of (HP.1), subtracting the base readings. We claim
$$
                     \sup_{\text{ball}}\|\mathcal N_M\|_2\le C^M.
                                                               \tag{HN.1}
$$
To see this, take a unit dual vector for (HP.1) and transform by HP3 to the cylinder tests, which have collective norm at most $C e^{C K}$ on a fixed strip. Evaluate each cylinder by Green's formula on the unchanged inner collar, using the raw $\Xi_{n,\psi}$ of (HS.7). On the real annulus $c_3\delta/4<r<c_3\delta/2$ its value and its first derivatives in log radius, transverse argument and angle have scaled $L^2$ norm at most
$$
                         C^{n+1}e^{C K}\delta^{-n}
$$
by (HS.8), as in (HS.11). The first derivatives of $V$ in those variables with the usual radial energy weights are bounded in the annulus by the energy norm. The value of $V$ with respect to log radius and argument is also bounded there by angular Poincaré from the zero side values. Consequently the absolute value of the surface pairing averaged over these radii in $d\log r$ is bounded by the same displayed expression times a fixed constant. The Jacobian and inverse metric in the straight chart have bounded coefficients, with the radius in the surface density paying for the transverse derivative. The bulk term up to that surface costs at most $C^{n+1}e^{C K}(1+n)^{n/2}$ by (HS.9) and the uniform energy bound. There are no face terms. The subtracted base field satisfies the same estimates. Each normalized quantity after multiplication by $\delta^{n-1}/n$ is at most $C^M$ since $\delta\sqrt M\to0$ and $K=o(M)$. Summation preserves the estimate. This calculation proves (HN.1) and holomorphy, since the averaged Green expression is a continuous linear functional of the inner field in energy, with fixed tests depending on $M$. It makes no uniform smoothness assumption on the field at a moved annulus.

## HN3. A genuine ball and the target readings

By (HN.1) and Cauchy's inequality the second derivative of the measurement map has norm bounded by $e^{C M}$ on a smaller ball. One may take two unit directions and use a bidisk with radius a fixed fraction of the original polynomial radius to get the operator estimate. The real linear right inverse $B_M$ of the derivative at zero has coefficient norm at most $e^{CM}$ by the finite-dimensional construction in HS7 and HP5. Therefore there exist fixed $a,b>0$ such that every real target vector of normalized increments of norm at most $e^{-a M}$ is realized by a real coefficient vector of norm at most $e^{-b M}$.
 In detail write $\mathcal N_M(B_M z)=z+R_M(z)$. On a real ball $|z|\le e^{-a_0 M}$ the remainder has Lipschitz constant at most $1/2$ for sufficiently large $a_0$, by the second derivative bound and $R_M'(0)=0$. This ball maps by $B_M$ into the preceding complex ball. For $|f|\le e^{-a_0 M}/2$ solve $z=f-R_M(z)$ there by contraction, increasing $a_0$ once to ensure the desired positive $b$.

On the fixed seed both the actual chamber and exterior pressures have unscaled readings of size bounded by $C^n n^{n/2}$. This follows from the ordinary coefficient estimate of (HS.16) with index zero for the actual regular field and relative degree $n$ for the ray derivative. For the exterior use its two analytic sides in the same Mellin calculation, with $k_3=+1/4$ and equal quartic coefficients. There is no singular input, and (HS.11) follows from the actual bounded local energy and angular regularity as in FR2. An analytic scalar factor and the change to $q$ preserve the estimate by the Cauchy bound at the end of HP5. The ordinary coefficients include the correct constants induced by earlier log terms. The right side also bounds each individual Fourier coefficient, irrespective of the reading index.

For $n\ge A_* M/\log M$ the required normalized increments are thus bounded by
$$
      C M^C C_4^n M^{-(\sigma-1/2)n}.
$$
There are only polynomially many entries. A sufficiently large fixed $A_*$ makes the full normalized norm at most $e^{-aM}$ for all sufficiently large $M$, since $\sigma>1/2$. Put the lower increments exactly zero and use the genuine ball just proved. The polynomial cost for every fixed real derivative is absorbed by the exponential smallness of the coefficient vector. The three compensations obey the same bounds by the fixed implicit function neighborhoods. This proves HN.

The first unpaid steps concern the low prefix and the angular tail on the **same** increasing sequence. There is no estimate here for feeding back subsequent moves from smaller radii into those readings at uniform nonlinear cost. The complete Robin loss, or an equivalent full pressure match, is not obtained.


# A coupled exterior and chamber block with analytic open faces

## HE1. Moving the actual envelope

Use HS, HP and HN. Fix an SN member with its signed analytic graph at the whole circle and analytic connected open exposed face. Use the actual plane $e^{iz_{\rm phys}}$ at unit frequency, the prescribed symmetries, the true complete isolated chamber pair with no additional modes at one, the three buried spectral controls and the interior frame tests. Use the nondegenerate leading $c,\omega$ of HS for the chamber and also for the exterior. The two leading data agree at the seed and the regular polynomials are ordinary through eight. Higher true exterior logs are allowed.

On the exposed wall $\Sigma$ use the physical dimensionless ray parameter $q=a$ of the second ray of the exterior quadrant, also the second ray of the chamber, with the unit fixed as in F1. All readings use the two actual conormal components in the **same** direction and the same physical scaling. The notation $[q^j(\log q)^k]$ means the coefficient in that variable in the full power-log expansion. Write $P_E$ for the exterior pressure and $P_Q$ for the pressure of the retuned frame. For an even grade $n$ consider
$$
 \begin{array}{ll}
   d_n=[q^{n-1}(\log q)^0](P_Q-P_E), & n=2,4,6,\ldots,\\[2pt]
   e_n=[q^{n+3}\log q]P_E, & n=6,10,14,\ldots,\\[2pt]
   e_2=[q]P_E .
 \end{array}                                                     \tag{HE.1}
$$
The first family uses every even grade and the second uses the indicated parity. The single $e_2$ is a pair. The notation $[q]$ means log degree zero.

**Theorem HE.** Fix $3/4<\sigma<1$. For some $\varepsilon>0$ and all sufficiently large even $M$ put
$$
                \delta=M^{-\sigma},\qquad K=\lfloor M^\varepsilon\rfloor.
$$
Use all even Fourier coefficients through frequency $K$ of each of the two real components in (HE.1) at grades through $M$. There is a finite-dimensional chart of actual coupled wall directions with the following properties.

1. Normalize each reading by $\delta^{n-1}/n$. The real derivative onto the whole normalized list has a right inverse with cost at most $C_a M^{C_a} C^M$ in every fixed real order $a$, with common exponential base. The normalized nonlinear image about the seed contains a ball of radius $e^{-A M}$ in the increments. The movements retain an analytic open positive wall and signed analyticity in a collar of radius $c\delta$.
2. Consequently, for a sufficiently large fixed $A_*$ all the specified readings at $A_*M/\log M\le n\le M$ can be set **exactly to zero**, keeping all specified readings at $n<A_*M/\log M$ equal to the seed values. The cost can be bounded by $C_a e^{-cM}$ in each fixed real wall order, preserving the isolation of the whole pair, its frame conditions and all physical material requirements. The signed wall jets through $M+6$ are unchanged. The positive chart can be kept uniformly analytic on compact parts of the open face and on a fixed small sector of half-width greater than $\pi/2$ at the edge with a fixed angular strip, with its uniform cubic bound there. The incident wave is never changed.

If a low exterior log was already nonzero and its reading lies in the retained prefix, this operation retains that failure. The new result permits moving the **exterior log coefficients themselves** with the chamber readings. It does not make an arbitrary fixed seed one with all low failures removed. In particular the physical meanings of $e_n$ at higher orders must not be confused with highest independent first obstructions if earlier logs are present. They are the indicated actual log coefficients even in that case. As in HN, all other angular readings, the lower prefix, and the nonlinear iteration remain separate issues.

## HE2. Singular readings in the exterior

Use the analytic chart of HS2 in the positive exterior quadrant $p=u,\ q=a$. Here $k_3=1/4$, $k_{41}=k_{42}=h_4$. It commutes with ordinary interchange. The variable $s$ denotes the first-ray parameter there. At an even degree $n=2\bmod 4$ use $\mathcal C^E_{n,\psi}$, the cylinder constant of HS1–HS3, with a symmetric test of leading sine degree $n$. Variation on the analytic positive open face of $A$ is accompanied by the reflected variation on the other face of the envelope. Their contributions add with factor two.

Here are the global details for that derivative. Pair the complex variation of the total field with the singular test of leading coefficient $\psi_1-i\psi_2$ using the bilinear Green identity, then take real part. Use the outgoing correction solving off the $L^2$ residual of (HS.7) with zero sides. The exterior inverse exists by the ordinary outgoing Dirichlet problem, with norm on a fixed truncation bounded on the fixed compactly supported sources. Equivalently use the outer sphere Dirichlet-to-Neumann form of the exterior calculation. Its inverse and its small angular translations are bounded as in AS2, by analytic perturbation on that truncation. The source and the real chart agree with the ones used in HS3 after the sign changes. There is no additional kernel or frame term. The outer-sphere Wronskian is zero since both the derivative and the correcting solution are outgoing, by taking the sphere to infinity. This procedure is essential because the separate real components of an outgoing field do not themselves satisfy the complex outgoing condition. Near the edge we can take the real and negative imaginary parts of the full corrected test for its two components. The singular terms come from the real local recurrence. The regular part obeys the same energy estimates including complex angular shifts, applied to the two components by holomorphic extension from the real angles.

For a smooth variation supported in the scaled first-ray annulus and its mirror the resulting exact density for $\delta^{n-1}\dot{\mathcal C}^E_{n,\psi}/n$ is (HS.10) with factor two, up to a global sign. The derivation in HS4–HS5 uses only the analytic chart and the stated energy bounds. It applies with the present $P_3=-\sqrt2(\sin\phi+\cos\phi)Y$. In particular (HS.18)–(HS.19), (HS.21) and their narrower-strip versions hold with the same growth orders. We use only even relative indices for the low-degree extraction. The identities needed from (HS.20) are
$$
 \begin{split}
       A_{n,0}&=2P(\psi),\qquad A_{n,2}= B_n(\psi),\\
       [L] A_{n,4}&=2\lambda^E_n P(\psi),\qquad
       [L] A_{n,6}=\lambda^E_n B_{n-4}(\psi)\quad(n\ge10),
                         \qquad \lambda^E_n=-\lambda_n .
 \end{split}                                                     \tag{HE.2}
$$
For these formulas divide out the common factor two of the two faces. The order-two term is unchanged. The log sign is reversed by (HL.4) for the exterior, or by repeating LM2 with both the cubic and the $p q$ term in the potential reversed. The extra sine at relative two is antisymmetric and cannot enter the symmetric test. At relative six this is also true for the order-two correction to the first log. The regular field has no logs through degree eight and no degree-four sine by interchange symmetry. This proves (HE.2), including the zero order-four log at $n=6$. It is immaterial that the true regular exterior may have higher logarithms.

## HE3. Using log coefficients as the readings

For a symmetric homogeneous solution in the collar, expand using pressure coefficients at even indices $l=2\bmod4$ on the second face as in HP2. At the missing even indices the sine harmonic is antisymmetric and absent. The inverse of the angular pencil on the symmetric space has the same estimates as in HS. The pressure coefficient at the second ray at grade $l$ has leading $l y_l$ since $\epsilon_l=1$. Normalize physical pressures by the fixed nonzero unit factor as in HP. The leading dependence of the pressure log $e_l$, $l\ge6$, on this ordinary pressure coefficient is multiplication by
$$
                  \nu_l=\frac{l+4}{l}\frac{4\beta_l}{\pi},
       \qquad \beta_l=\frac{b^2 l(l-2)(l+6)}{120(l+1)(l+3)}.
                                                               \tag{HE.3}
$$
Indeed if this harmonic alone begins the solution, relative two is compatible, relative three nonresonant and the first possible log at relative four has precisely the sine coefficient in (HL.4) and its resonance calculation with positive degree $l$. The latter calculation uses only the two denominators nonzero here and the same traces. Taking the second-ray derivative multiplies by $l+4$. The free sine at that later degree affects only the ordinary part there. This also shows why no $e_2$ log is used. For the normalized $e_2$ ordinary pressure take $\nu_2=1$. Thus $\nu_l$ is bounded below by a fixed positive multiple of $l$ on the whole list.

Use the Green dual transformation of HP2–HP3 in two parts. First divide the new readings by $\nu_l$ and convert to ordinary pressure readings. Then use (HP.2) to convert to cylinder readings. The former conversion is a unit triangular change, with a modified bound replacing (HP.3). In detail let $n>l$ be two list indices, $\Delta=n-l\ge4$, and use the same reciprocal width $L$ and $B=L n^{1+\xi}$ as in HP2. On a strip loss $c_1\Delta/B$ the angular operator adjoint in the first conversion has norm at most
$$
                C^{\Delta+1}
                   \frac{(L n^{1/2+\xi})^{\Delta+4}}{n}.
                                                               \tag{HE.4}
$$
To check this, the output at degree $n+4$ for the input beginning at $l$ uses total increase $d=\Delta+4\le2\Delta$. The proof of (HP.3) gives a cost at most $(C B/\sqrt n)^d$ for this increase. The extra four frequency units only change absolute constants since all frequencies are between $l$ and $n+4$. Indeed the leading regular size $1/l$ pays for the final pressure derivative, allowing the ratio $(n+4)/l\le 1+d/2$. Taking the first divided log coefficient costs a fixed factor in the norm there. Change to the physical $q$ variable just as in HP5: the coefficient of $\log q$ in $(\log q+\log f)^j/j!$ is $(\log f)^{j-1}/(j-1)!$ for $j\ge1$, with the same Cauchy bounds. A total differentiation order at most $d$ of the input Fourier function is handled by the same symbol argument with half the strip loss left for the adjoint. The constant in the derivative loss can be adjusted since $d\le2\Delta$. Finally divide by $\nu_n$, proving (HE.4).

Including the normalization, each such dual step costs at most
$$
                  (C\delta L^2 M^{3/4+2\xi})^\Delta ,
                                                               \tag{HE.5}
$$
since $\Delta\ge4$. Steps in the second conversion cost no more. The strip losses sum as in HP3. There is no new angular differentiation of $\nu_l$, which is a real constant. Take $3/4+2\xi<\sigma$, and choose $\varepsilon$ sufficiently small afterwards. For an input of collective norm one in the real trigonometric pair tests of the **divided** readings $e_n/\nu_n$, the resulting cylinder vector $\psi$ still has fixed-strip norm at most $C e^{C K}$. On the strip of width $c_2/L$, $L=1+K$, it differs from that trigonometric vector $\psi^0$ by at most
$$
             C\sqrt L (\delta L^2 M^{3/4+2\xi})^4              \tag{HE.6}
$$
in the combined $\ell^2$ index norm of suprema. This follows by summing the finite triangular paths of drops at least four, using (HE.5) and the Fourier bound of HP3. Decreasing $\varepsilon$ pays any fixed further power of $L$ in (HE.6).

## HE4. Exterior rank on the real annulus

The contour lower bound (HS.23) holds for this new family. We give the extraction explicitly. Apply the narrow-strip estimate (HP.5) and truncate to $i\le I$ as in HP5 with $\gamma=2\sigma-1$, $I$ fixed sufficiently large. If (HS.23) fails the coefficients $b_{k,j}$ obey (HS.24). At the powers $k=n$ the relative indices are $0,4,8,\ldots$. Hence from the ordinary terms
$$
             \|P_n\|_{\ell^2 L^2}
                       \le C_I L^{C_I}\delta^4 M .
$$
At $k=n-2$ they are $2,6,10,\ldots$, giving
$$
             \|B_n(\psi_n)\|_{\ell^2 L^2}
                       \le C_I L^{C_I}\delta^4 M .
$$
These bounds include $n=2$. At $n\ge10$ use $k=n-6$, log order one. The available relative indices are $2,6,10,\ldots$. The order-two term has no log. Consequently
$$
      \|\lambda^E_n B_{n-4}(\psi_n)\|_{\ell^2 L^2}
                       \le C_I L^{C_I}\delta^4 M^2 .
$$
Indeed after the indicated $\delta$ factors are divided out, the residual bounds follow from the narrow-strip version of (HS.21) for these fixed $i$. Subtracting $\lambda^E_n B_n(\psi_n)$ gives the same bound on the difference. Since $|\lambda^E_n|/(n-5)$ is bounded below, the calculation following (HS.27) gives
$$
                 \|\omega'\psi_n\|_{\ell^2 L^2}
                           \le C_I L^{C_I}\delta^4 M^2
                                             \qquad (n\ge10).
$$
For $n=2,6$ use the low-order estimate (HS.29) as in HS6. Replacing $\psi$ by $\psi^0$ and using the Fourier concentration inequality as in HP5 gives the same contradiction by taking $\varepsilon$ small enough. All angular exponents needed in this last step are fixed before that choice.

In particular on any fixed small real interval in $s/\delta$ about a fixed positive center, for a unit dual vector the finite density (HS.18) now has $L^2$ norm at least $e^{-C_I' M}$. This is the real continuation argument of HL4 and HS7. Fixed larger rectangles in the log variable are allowed in that argument, with upper bounds $C^M$ in a fixed angular strip by the fixed-strip estimate of HE3. The true remainder on any such compact interval is at most $e^{-cM\log M}$ in $L^1$ as before.

## HE5. An analytic chart on the full positive wall

One cannot simply cut off a displacement on the positive annulus. We construct real directions analytic on the whole open positive arm, already compatible with the signed graph on a small disk, and give the real transpose estimate **including the tails**.

Let $X=x/b$, $\xi=\sqrt2 X=u-a$, $t=\xi/\delta$ and use the scaled transverse vector $Y_0=(y_{\rm phys},z_{\rm phys})/b$ on $A$. Multiply this vector by a real scalar displacement, leaving $X$ fixed. The ring is at $|Y_0|=1$. Use the following scalar chart on the whole positive arm:
$$
 \begin{split}
      w(t)&=\frac{4t}{(1+t)^2},\qquad v(t)=\frac{t-1}{t+1},\\
      w(t)^{HM}
            \sum_{0\le l\le L_1 M}
                      q_l(v(t))\mathfrak c_l(X,Y_0),
       &\qquad
       \deg q_l\le L_1 M,\\
      \mathfrak c_l(X,Y_0)
           &=\frac{\Re((Y_{0,2}+iY_{0,1})^l)}
                           {(|Y_0|^2+X^2)^{l/2}} .
 \end{split}                                                     \tag{HE.7}
$$
In analytic continuation use the real polynomial version of the numerator. The integers $H,L_1$ will be fixed independently of $M$. The coefficient space has Euclidean norm in the polynomial and angular indices. The formula is real analytic including axial parts of the positive arm because the denominator is positive, with a fixed lower bound by compactness and the single intersection circle in $X=0$. It is even under $J$. On the real positive arm the factors $w(t),|v(t)|,|\mathfrak c_l|$ are at most one. Thus real $C^a$ costs on that arm are polynomial in $M,\delta^{-1}$ for fixed $a$. For example derivatives of the angular factors of fixed order can be bounded by a polynomial in $l$ by differentiating powers of the normalized complex coordinate of modulus at most one.

On the signed collar extend the same formula to $-\eta<t\le0$ with $\eta>0$ small and fixed. On the negative side only use a smooth cutoff equal to one near $[-\eta/2,0]$ and zero at and below $-\eta$. Since $|w(t)|\le C\eta$ there and $|v(t)|\le1+C\eta$, the same polynomial real costs hold on choosing $\eta$ small and $H\ge L_1$. The signed displacement vanishes to order $HM$ at the edge. The additional independent buried chart is the compact HP profile in its own annulus, with zero positive variation. The local maps are small real ambient deformations for sufficiently small coefficients by the usual extension of a smooth graph vector in a fixed tubular neighborhood. They can also be extended by using (HE.7) in a small ambient neighborhood near the edge itself, with the same sign cutoff, the other extensions and cutoffs supported off that smaller collar. All extensions can be chosen equivariant for $J$. The opposite material is always the reflection of the resulting first material.

## HE6. Interpolation by the actual positive chart

On the fixed real interval $J_1=\{t: |v(t)|\le1/4\}$, $\xi=\delta t$ is an analytic change from the first-ray parameter $s$. In the initial signed chart $\xi=s+O(s^3)$ with angular dependence allowed. We have
$$
            s/\delta=t+O(\delta^2),
$$
uniformly holomorphic on the larger disk $|v(t)|\le1/2$ with a fixed angle strip. The graph speed of a radial multiplication in (HE.7) at fixed $p$ equals that scalar times an analytic factor bounded away from zero there. In fact in (ST.2) the radial multiplier uses the actual radius in place of $R_0$, which has nonzero leading value. Include this factor and the real Jacobian of $s/\delta$ in the finite density of HE4, and call the result $B(t,\theta)$. It has upper bound $C^M$ on the larger disk with a fixed angular strip, by analytic substitution in (HS.18). It has lower bound $e^{-C_I M}$ in $L^2$ on any fixed smaller real interval $I$ about one. Indeed the image of $I$ contains a fixed shorter real interval in $s/\delta$ for every angle for large $M$, with uniformly bounded inverse Jacobian. On $J_1$ the true remainder still has norm at most $e^{-cM\log M}$ in $L^1$.

We can approximate $B$ on $J_1$ by the sum in (HE.7) without $w^{HM}$, with error at most $C^M e^{-c L_1 M}$ and coefficient norm at most $e^{C(1+L_1)M}$. Here and below constants multiplying $L_1$ in upper exponents can be chosen before $H,L_1$. There is a minor point with the radius depending on angle. In the collar
$$
       \mathfrak c_l
           =\cos(l\theta)
                    \left(1+\frac{X^2}{|Y_0|^2}\right)^{-l/2}.
$$
The correction factor need not be independent of $\theta$, so a direct division of each Fourier coefficient would not be justified.

Instead use the Fourier algebra with norm $\sum_l e^{d|l|}|\hat f(l)|$ for fixed $d>0$ below the strip width, and the supremum in $|v|\le1/2$. On this disk, for each $l\le L_1 M$ the correction factor minus one has algebra norm at most $C l\delta^2$. This follows from its holomorphic expression on a larger angular strip and $L_1 M\delta^2\to0$. Multiplying the $l$th cosine by this correction and summing therefore changes the synthesis map on that finite band by operator norm at most $C L_1 M\delta^2$ in the algebra. Project onto the same band, and invert the perturbed identity there by a Neumann series. This gives holomorphic coefficient functions of $v$ with weighted norm $\le C^M$, whose synthesized sum agrees in the band with $B$. The remaining angular tail on real angles is bounded by $C^M e^{-d L_1 M}$. Truncate each of the coefficient functions to its Taylor polynomial of degree $L_1 M$ at $v=0$. This adds at most $C^M 2^{-L_1 M}$ in the smaller disk and proves the approximation and coefficient norm asserted above.

Testing the actual transpose on this polynomial vector, after choosing its sign, gives on $J_1$ at least
$$
              \int_{J_1\times S^1}w^{HM}|B|^2\,dt\,d\theta
                           - C^M e^{-c L_1 M}- e^{-c' M\log M}.
                                                               \tag{HE.8}
$$
Here $L_1,H$ are fixed when estimating the last term.

We detail the cost outside $J_1$, where the actual shape is still moving. Off $J_1$ on $t>0$,
$$
      -\log w(t)\ge c_4(1+|\log t|),\qquad |v(t)|\le1 .
$$
In a fixed collar the singular leading sum (HS.7) at $s$ and its first derivative on the ray, after the normalization in (HS.10), are bounded by
$$
                    e^{C M(1+|\log t|)}
$$
where the cutoff is nonzero. Indeed $s/\delta$ is comparable to $t$ there and $s\le h_n$ on that support. Use (HS.8) with the fixed-strip input of HE3, the elementary polynomial-log bound from HS3 and the fixed analytic factors of the chart.
 The base regular pressure on the compact face is bounded near the edge by the ordinary low expansion and elsewhere by ordinary regularity. The regular correction to the singular test, including on the rest of the face, has $L^2$ normal derivative bounded by $C^{n+1}e^{C K}(1+n)^{n/2}$ per unit of fixed-strip input after allowing the indicated exponential factor for all inputs. Indeed the residual bound (HS.9), the local energy inverse and the right-angle $H^2$ estimate of FC2 apply with the $L^2$ source by the same odd reflection. Use ordinary fixed compact smooth charts elsewhere. Multiplication by $\delta^{n-1}/n$ gives an upper bound $C^M$. This controls all regular corrections also at axial points of the face, with ordinary physical variables away from the conjugated edge chart. There is no assumption of a radial graph on the rest of the face.

Thus outside $J_1$ the actual paired contribution in absolute value is at most
$$
                     \exp[C_5(1+L_1)M-c_5 H M],
                                                               \tag{HE.9}
$$
for all sufficiently large $H\ge C_6(1+L_1)$, with fixed constants. In the collar absorb the $|\log t|$ growth and integrate using a fixed part of the remaining exponent of $w$. On the rest use the $L^2$ bound and the real scalar chart estimate. This calculation uses the exact Green formula also where the positive variation reaches zero. The inner trace variation induced by (HE.7) vanishes to order $HM$ and gives no endpoint correction for these readings, as follows also from the fixed chart argument in HE7 below.

Choose $H=B_0 L_1$ with $B_0$ a sufficiently large fixed integer. Choose $I$ so small that $B_0\max_I(-\log w)$ is less than one half of the Taylor and angular error rate $c$ in (HE.8) and less than one half of the remaining rate per $L_1$ in (HE.9). Now choose $L_1$ sufficiently large. The lower bound $e^{-2 C_I M-H M\max_I(-\log w)}$ on the main term of (HE.8) exceeds twice the sum of all errors for large $M$. With the coefficient cost already bounded this proves a right inverse of norm $C^M$ onto the normalized exterior readings. Undoing the division by $\nu_n$ is harmless by (HE.3).

## HE7. Bounds with the real change extending to the vertex

We verify the estimates for the joint nonlinear map. Use the finite real coefficient spaces above, including both (HE.7) and the compact buried chart of HP, with the same joint retuning and frame as in HN. On a complex coefficient ball of radius $c M^{-C}$ the actual fields pulled back by the charts are holomorphic with bounded local energy. The chamber uses HN2. The outer envelope is parametrized in the exterior chart by its two changed sides. Locally the additive flattening from the two graphs over their respective real arm variables, or the two profiles extended into disjoint angle sectors around the two faces with an angular cutoff in the **transverse** angle, gives its real reparametrization. For the latter construction transport the given graph vector at the face parameter into the sector keeping that parameter fixed and cut off before the opposite sector. The cost from a derivative of that cutoff is $O(1/r)$ and is absorbed by the high vanishing order. One can use this same extension separately in $Q$. There is no input composition with a complex inverse required for these metric pullbacks. Off the rim use fixed smooth extensions away from the other faces. For real small parameters these are bi-Lipschitz deformations with the prescribed faces. For complex parameters the coefficients are holomorphic form perturbations with the same fixed bounds on that ball. The exterior total uses the outgoing problem with the original incidence and a fixed sphere beyond all changes. In particular there is no extra incident datum when the sphere solution is differentiated.

On an inner collar $r<c_7\delta$ the compact buried chart vanishes and the signed analytic chart has order $HM$. For the chosen extensions its change of the gradient matrix and density there is bounded by
$$
                  C^{M}\delta^{-1}(r/\delta)^{HM-1}.
                                                               \tag{HE.10}
$$
Take $c_7$ sufficiently small. This follows from (HE.7), comparability of $|\xi|$ with the ray parameter on either signed arm, a first derivative and the transverse cutoff. The estimate holds in Cartesian coordinates before taking scaled gradients. Terms from conjugating the field by the fixed smooth factor near the rim have the same bound. On the real chart each fixed number of derivatives has the corresponding vanishing to the order after differentiation. In particular the pullback does not change any pressure or cylinder coefficient in question, since it is tangent to the identity through much higher degree than $M+6$ and the two physical graphs have their jets unchanged to that order.
Use the local cylinder readings of the base operator for the pulled-back fields. Their triangular conversions through degree $M+4$ depend only on the fixed wall jets and thus remain valid. For ordinary pressure readings on the exterior, including even grades missing from the symmetric free list, one may use the full local cylinder transformation of HP2–HP3 without assuming symmetry of the test: that calculation is merely an upper bound here. The actual field is still symmetric. For the log readings use HE3. In all cases the cost of the dual inputs to the cylinders is bounded by $C^M$ on a fixed strip.

The normalized upper bound $C^M$ from HN2 now applies with an extra volume pairing of the form perturbation against the raw test times an outer radial cutoff supported in $r<c_7\delta$. To verify it, use Green's identity with this cutoff equal to one up to half that radius. In the interior use the weak perturbed equation on the pulled-back field. The derivatives of the outer cutoff give the averaged-annulus type terms of HN2. The residual against the field costs (HS.9) as there. For the additional form term the norm needed, using scaled derivatives and the energy bound, is controlled by
$$
         C^M\delta^{-1}
         \left\|(r/\delta)^{HM-1}
                   (\nabla\Xi_{n,\psi},\Xi_{n,\psi})\right\|_{L^2(r<c_7\delta)}
                    \le C_8^M\delta^{-1-n}.
                                                               \tag{HE.11}
$$
Indeed apply the annular bound in HN2 on each dyadic annulus down to zero, now using $r^{-n}$ at its radius. The summation is geometric since $HM-1-n\ge 1$. The trace-free test kills all side boundary terms. Contributions of the perturbed conormal on the innermost cylinder tend to zero by (HE.10) with this same margin, for example along a sequence of radii by Cauchy–Schwarz and the finite energy on shrinking annuli. This proves the formula for the real fields and the required bound after normalization. It also gives a holomorphic expression for the real readings on the complex ball via the volume integrals. The regularity needed to extract real cylinder constants is supplied by the ordinary finite expansions on the actual smooth charts. The real pullback errors disappear at the required finite orders as just checked. This argument equally justifies the linear Green identity used on the full positive variation in HE6.
## HE8. Returning to a pair of legal materials

The normalized joint nonlinear readings are bounded by $C^M$ on the complex ball. In particular the derivative of the $d_n$ rows on the positive chart is bounded by a possibly larger $C^M$ by Cauchy. First use the inverse from HE6 to set all the $e_n$ derivatives. Subtract its full effect on the $d_n$ derivatives, and use HP to prescribe the remainder by the buried chart alone. This leaves the $e_n$ exactly unchanged and gives a joint derivative inverse of cost $C^M$, since two exponential constants only multiply their bases.

Apply HN3 to this joint map. Its normalized nonlinear ball thus has radius $e^{-A M}$ as asserted. Increasing $A$ we can prescribe arbitrarily large fixed exponential rates for the decay of the resulting coefficient vector. The high-block targets in HE1 fit this ball by the same estimate on the two fixed seed fields as in HN3. Indeed (HS.16) at index zero also bounds the first log coefficient at the four-order shift, and a fixed shift and the physical parameter conversion absorb only a new exponential base. Their normalized costs are at most
$$
                  C M^C C_9^n M^{-(\sigma-1/2)n}.
$$
Thus choose $A_*$ sufficiently large. Set the required low increments zero and the high increments to the negatives of the measured values. The result concerns the actual nonlinear pressures on the new envelope and the same retuned chamber.

It remains to check analytic margins. The holomorphic factors in (HE.7) are bounded by $C^M$ in a fixed sector $|\arg\xi|<\pi/2+\eta_1$ of small radial extent with a fixed angular strip, for any fixed sufficiently small $\eta_1>0$. Use $|1+t|\ge c(1+|t|)$ there and the nonvanishing denominator on the analytic ring chart. The same exponential bound holds on $|\xi|\le c_{10}\delta$ for a sufficiently small fixed $c_{10}$, before the negative cutoff. The factors $w^{HM}$ vanish to high order, and division by $|\xi|^3$ for the bound costs at most an additional $C^M\delta^{-3}$, by the three retained powers of $t$. On each compact part of the positive open surface use a complex neighborhood with $\Re X>0$, away from the denominator zero set. The constants in the exponential bounds for the chart can be taken common over this cover by shrinking neighborhoods pointwise so the normalized complex angular factors have moduli at most two before exponentiation.
Choose the coefficient decay rate larger than all these fixed exponential rates. In particular the signed chart near zero and the positive sector still have the cubic bound. The return to the physical graph variable uses $u=\xi+a$ with $a=O(\xi^3)$ on these charts. By Cauchy's estimate on a smaller sector and signed disk its derivative perturbation is $O(\xi^2)$. The inverse exists on fixed smaller sectors still wider than $\pi/2$ and on a disk of radius a fixed fraction of $c_{10}\delta$, by solving $\xi=u-a(\xi,\theta)$ on small disks of relative radius about $u$ with contraction, and at zero by the analytic inverse function theorem. The compact buried chart is zero there. Away from the rim the movement is a small real analytic perturbation of the open positive surface on each compact subpatch with uniform margins by the preceding estimates.

The real changes in each fixed order tend to zero exponentially and the gaps persist by the spectral and geometric neighborhoods at the seed. The perturbed full wall is a smooth ambient graph change, with the same crossing and opening and no new contact because the two graphs have the unchanged transverse first jets and are uniformly separated off a fixed collar at the seed. One can also identify the two-sided configuration by a small ambient isotopy: near the circle flatten both transverse surfaces simultaneously by the two local defining functions and the unchanged angle, and use these coordinates to transport the old surfaces to the new ones. The induced vector field along the path of small shapes can be cut off and joined by a partition of unity to the separate wall velocity fields away from the circle, preserving the prescribed normal components on both walls. Its compactly supported smooth flow preserves material and fluid topology, including both own exteriors and the single room. This proves the real claims in HE1.

The theorem concerns a moving positive analytic face, a moving buried face, the real prescribed plane and an actual block of log readings on the first simultaneous construction. It is not the removal of the entire exterior-log list or the payment of the lower prefix needed to pass to matching. The next use of a new seed cannot silently reuse constants proved at this one.


# A prefix of the actual HE readings that would pay for the full pressure

## HT1. A quantitative threshold

Use the circular right-angle physical room and the readings in (HE.1), with the common actual exterior on the tested member. Allow both walls to vary between experiments. In particular the pressure $P_E$ is always recomputed for the true unit plane and the current full exposed boundary. The two $P_Q$ components come from actual real Dirichlet modes on the entire current chamber at one. Their angular parity is even as in HE.

The following estimates are uniform under these local priors. Use physical units or the fixed scaling of F, with $b>0$ fixed. Use the physical conormals on the full face. Fixed sign, unit and nonsingular collar factors in a pressure convention are undone on the collar when passing to the physical conormal. In particular a cylindrical conjugating factor in the local formulas is never used at an axial point on a remote patch.

* Both sides in the signed real graph chart have a fixed collar around the full circle and uniform bounds on the real graphs through order eight, with the two-sided quadrant charts of HT1a on a common real box. On that real collar the graphs extend to a fixed angular strip with bounded first derivatives and uniformly small change of the gradient matrices for small angular shifts. A uniform angular strip with bounded mixed derivatives through order two suffices. The angular condition concerns **real** arm parameters.
* There is a possibly shrinking radius $0<R\le R_0$ such that the signed graph is holomorphic in $|u|<R$ times a fixed angular strip, with $|H|\le C |u|^3$. Assume (E7) and the low-jet conventions of HE, in particular no exterior log through degree six. The two graded test parameters satisfy
$$
                         M R^2\le C_0,\qquad M\ge10,
                                                               \tag{HT.1}
$$
with $M$ even. A larger analytic disk can of course be restricted.
* On the positive face require that the dimensionless physical graph $H(z,\vartheta)$ be jointly holomorphic and bounded by $C|z|^3$ for
$$
       0<|z|<r_0,\quad
       \Re z>D_0 |z|^2,\qquad |\Im\vartheta|<c_0\Re z ,
$$
with fixed $r_0,D_0,c_0>0$ and periodic real angle. The actual pressures on both sides then have the uniform tangent-disk continuation proved in HT1a. For propagation to the rest of the face use analytic graphs with uniform holomorphic bounds and margins on finitely many charts covering the compact remainder outside a fixed small collar. Require two-sided boxes meeting no other walls with common real sizes there, a uniform area bound and a connected uniformly covered route from a fixed open patch in the collar. This means finitely many chains with bounded numbers of patches, uniform real graph sizes, bounded metric and inverse bounds and uniformly sized real overlaps, as used in HT1b. The collar patch can be taken in $h/2<q<h$ for the common $h$ of HT1a. We state separately what follows without this last propagation.

Write $L_*\ge1$ for one plus upper bounds on the energy norms of the fields in the physical collars and compact regions used for propagation. No higher derivatives of the modes are charged in $L_*$. Constants below are uniform for fixed margins in these assumptions. HT1c verifies these priors for the small physical chart families used below, specifying the negative cutoff convention for the angular estimates. The same proof of HT from HT2 onward also works if the positive holomorphic graph assumption is replaced by (HT.16) as a direct field hypothesis, retaining the stated real and angular bounds, signed complex disk and the compact route when needed.

**Theorem HT.** Take all the following actual tests through Fourier frequency $K$ on both real components:
$$
 \begin{array}{ll}
       d_n & (2\le n\le M,\quad n\ \mathrm{even}),\\
       e_n & (6\le n\le M-4,\quad n=2\bmod4).
 \end{array}                                                     \tag{HT.2}
$$
No $e_2$ test is needed. If the indicated Fourier coefficients are zero, put $J=\min(M,K)$. More generally assume for $S\ge1$ that each normalized Fourier coefficient of $d_n$ multiplied by $R^n$, and of $e_n$ multiplied by $R^{n+4}$, has modulus at most
$$
                      L_* R^{-p} C_1^n e^{-S}
                                                               \tag{HT.3}
$$
for fixed $p,C_1$. Here Fourier normalization is the ordinary orthonormal one, and there is no further grade weighting. In that case put $J=\min(M,K,S)$. Then, once $J R$ is sufficiently large, on the full observed face
$$
        \|P_Q-P_E\|_{L^2(\Sigma)}+\sqrt{\Phi}
                                   \le C L_* e^{-c J R}.
                                                               \tag{HT.4}
$$
Without the analytic route through the rest of the face the same bound for the pressure holds on a fixed full circular collar of positive length. The true Robin estimate uses the actual full-face result and the uniform lower dissipative bound in (1).

In particular, inside a uniformly safe family with bounded physical mode and exterior energies, a feasible **prefix** of (HE.1) through $M$ with angular bandwidth $K$ and $\min(M,K)R\to\infty$ would already give vanishing full pressure error. In a smooth converging legal family with the nontrivial separation retained this would give the counterexample by the actual gluing. No relative smallness of all the other log coefficients is added as an assumption. They are controlled by the two specified families through the equation. The high block of HE does not provide the asserted prefix or this angular threshold.

## HT1a. From a uniform positive graph to the actual pressures

We prove the field estimate here, including its uniformity on moving members. The meridian change is the cubic case of the one in PD2–PD4 (equivalently the meridian part of FC3). The proof below requires no continuation result for either field as input. The fixed real collar may be taken small depending on its chart bounds and $b$, independently of $R$. All constants in this section are independent of $M$ and $R$.

**Claim.** With the real chart and positive graph hypotheses of HT1, there are fixed $h>0$, $C$ and an integer $p_4$ such that at every real $\theta$ the two components of each actual pressure $P_Q,P_E$ extend holomorphically in $q$ to
$$
                    |q-h|<h,\qquad
                    |P(q,\theta)|\le C L_* |q|^{-p_4}.
                                                               \tag{HT.16}
$$
For this claim the signed complex disk and the fixed angular strip on the real negative arm are unnecessary. We need the angular part of the positive holomorphic graph hypothesis and the uniform real bounds on both arms. Those separate hypotheses on the signed disk and real angular regularity will be used in HT2 for the coefficient estimates.

Work with the unconjugated physical fields in the dimensionless coordinates of F1, thus $q=a$ and the observed surface is $u=H(q,\theta)$ by reflection. Here $H$ denotes the dimensionless graph of HT. The real pressure direction is from $Q$ to $E$. For the two sides put
$$
 q=X+H(\sigma Y,\theta),\qquad u=\sigma Y+H(X,\theta),
                 \qquad \sigma=+1\ (E),\quad -1\ (Q).
$$
In this calculation $X,Y$ are local quadrant coordinates. The box has $0<X,Y<r_b$ and periodic real $\theta$. The zero sides are $X=0$ and $Y=0$, with the latter observed. The adjacent sides are portions of the actual walls by the graph and reflection conditions. These are uniformly regular real chart boxes by the low jets and the common collar.

In $(q,u,\theta)$ the gradient matrix in the weak form, up to a constant common factor, is $\operatorname{diag}(R_c,R_c,R_c^{-1})$, with mass $b^2 R_c$ and $R_c=1+(q+u)/\sqrt2$. This follows by scaling the cylindrical Dirichlet integral. Write $A,m$ for their pullbacks to the quadrant box. If $J$ is the Jacobian of the displayed chart, these pullbacks use the factor $\sigma\det J$ and the gradient matrix is also multiplied by $J^{-1}$ on the left and $J^{-t}$ on the right. At the edge the coefficients are $I,b^2$.

Fix small $t>0$ and put $\delta=\kappa\sqrt t$ in this section alone. Use smooth real cutoffs $0\le\eta,\beta\le1$, with $\eta$ supported in $(1/2,2)$ and one near $1$, and $\beta$ on $[0,\infty)$ one near zero and zero from one on. Use
$$
 \begin{split}
  f(X,Y)&=\delta\,\eta(X/t)\beta(Y/(L\delta)),\\
  Z_\lambda&=X+\lambda f,\qquad
       |\Re\lambda|<c_0 t/\delta,\qquad |\Im\lambda|<1 .
 \end{split}                                                     \tag{HT.17}
$$
First fix $L$ so $|f_Y|\le1/10$. We have $|f_X|\le C\delta/t$. Fix $c_0$ sufficiently small. For real $\lambda$ this is a diffeomorphism in $X$ preserving the box and its zero sides and fixed near the other sides for sufficiently small $t$. The real field composed with this change will be the starting point for continuation.

On the support of the change, $\Re Z_\lambda\asymp t$ and $|Z_\lambda|\le C(t+\delta)$. For $\kappa$ and then $t$ sufficiently small the graph domain of HT1 contains polydisks of radii $c' t$ at $(Z_\lambda,\theta)$ for each real $\theta$, by $\delta^2=\kappa^2 t$. The first derivatives of $H(Z_\lambda,\theta)$ are bounded by $C(t+\delta)^3/t$ by Cauchy's formula. The other term $H(\sigma Y,\theta)$ is evaluated at real arguments only and has first derivatives $O_L(\delta)$ by the uniform real bounds and $Y\le L\delta$. In particular the algebraic formulas for the coefficients give
$$
   |A(Z_\lambda,Y,\theta)-I|+|m(Z_\lambda,Y,\theta)-b^2|
                  \le C\big((t+\delta)^3/t+L\delta\big).
                                                               \tag{HT.18}
$$
Their derivatives in the real coordinates through order four on this set cost at most a fixed power of $1/t$, using the larger polydisks and the real chart bounds. The constants are uniform.

The further pulled-back coefficients use
$$
   J_f=\begin{pmatrix}d&e&0\\0&1&0\\0&0&1\end{pmatrix},
        \quad d=1+\lambda f_X,\quad e=\lambda f_Y,\qquad
   A_\lambda=d J_f^{-1} A(Z_\lambda,Y,\theta)J_f^{-t},
        \quad m_\lambda=d\,m(Z_\lambda,Y,\theta).
$$
Outside the support they are unchanged. There is no complex conjugation in the coefficients. For $\lambda=a+i\tau$ write $W=\operatorname{diag}(|d|,1,1)$. With $A=I$, the real part of $W A_\lambda W$ has upper left entry
$$
        (1+(a^2-\tau^2) f_Y^2)\Re d+2a\tau f_Y^2\Im d ,
$$
other diagonal entries $\Re d$, and only the first two entries couple, with off-diagonal value $-|d|a f_Y$. Since $|\Re d-1|+|d|\,|a|\le C c_0$ for $t\le\delta$, this dominates $c I$ with $c>0$ by reducing $c_0$. Real part gives the Hermitian part here because the matrices are symmetric. The norm of $W J_f^{-1}$ is bounded. Thus the change due to (HT.18) in this weighted matrix and in the real mass term costs at most
$$
            C(1+\delta/t)\big((t+\delta)^3/t+L\delta\big).
$$
The upper limit at $t=0$ is bounded by $C(\kappa^4+L\kappa^2)$ and is sufficiently small by choosing $\kappa$ before taking $t$ small. We have proved
$$
      \Re A_\lambda\ge c\,\operatorname{diag}(|d|^{-2},1,1),
              \qquad |\Re m_\lambda|\le C .
$$
On the whole box use the ordinary real estimate off the support. Choose $r_b$ small enough for the real mass bound to be absorbed by the $Y$ derivative via one-dimensional Poincaré on zero-boundary variations. One may then restrict $t$ further for the support. This gives coercivity on the periodic $H^1$ space with zero traces on all four sides, with inverse cost polynomial in $1/t$ since $|d|\le 1+C\delta/t$.

For one of the four fields use its actual $H^1$ function on the original real box as the fixed lift of its boundary values. With that lift $V$, solve for $U_\lambda-V$ in the zero-boundary space so that
$$
    \int\big(A_\lambda\nabla U_\lambda\cdot\overline{\nabla w}
                    -m_\lambda U_\lambda\bar w\big)=0
$$
for every test $w$ in that space. The coefficients are bounded holomorphic functions of the parameter in the rectangle, with polynomial growth in $1/t$. This follows from the margins in (HT.18) and the formula for $J_f$. Coercivity gives an inverse by the coercive form theorem.
 The inverse is holomorphic by its local Neumann series, hence $U_\lambda$ is $H^1$-holomorphic with bound $C t^{-p} L_*$ for some fixed power. For real $\lambda$, weak change of variables and uniqueness show that it is exactly the actual field evaluated under the reparametrization. The remote data on the two outer sides are unaltered, and the other two sides retain zero values. In particular resonance of the entire room causes no difficulty.

For precision we give the local boundary estimate needed to evaluate derivatives. Take nested half-balls of radii fixed multiples of $t$ about $(t,0,\theta)$ separated from $X=0$ and so small that $f$ is constant there. For a tangential difference quotient in $X$ or $\theta$, the equation for the quotient has divergence forcing consisting of first coefficient quotients times translated gradients and mass terms of the same or lower order. Test with the quotient times a squared cutoff vanishing off the larger half-ball. The quotient has zero trace on $Y=0$. Its $L^2$ norm is bounded by the preceding gradient norm on the larger half-ball. In the estimate of its gradient the positive ellipticity term absorbs one half of itself by Cauchy–Schwarz with an adjustable constant, leaving the preceding bound times fixed powers of the coefficient bounds, inverse ellipticity and cutoff derivatives. This is at most a fixed power of $1/t$, uniformly as the difference step tends to zero. Passing to weak limits and repeating with nested cutoffs gives $H^1$ bounds of this type for all tangential derivatives through order three, using successively the lower differentiated equations. To recover other derivatives, expand the divergence equation and solve for $\partial_Y^2 U_\lambda$ using $\Re(A_\lambda)_{YY}\ge c$. Differentiating that formula up to order two in increasing number of normal derivatives controls the remaining derivatives through total order four since every second derivative on its right has at most one $Y$. The coefficient bounds already proved suffice. Thus the $H^4$ estimate on a smaller half-ball is $C t^{-p'} L_*$ with fixed $p'$.

Scaled Sobolev embedding gives a polynomial bound on the first derivatives up to the flat boundary and a uniform modulus of continuity there for fixed $t$. Evaluations of those derivatives are holomorphic in $\lambda$ by locally uniform approximation with averages of the first derivatives in the interior half-balls. For real $\lambda$ the boundary evaluation at $(t,0,\theta)$ satisfies
$$
    \sigma\, \partial_Y U_\lambda(t,0,\theta)
        = \partial_u U^{\rm phys}
            \big(q=t+\lambda\delta,\ u=H(t+\lambda\delta,\theta),
                   \theta\big)
$$
in the dimensionless coordinates. Indeed $f$ is locally constant, $H_u(0,\theta)=0$ for the other arm, and $\partial_Y u=\sigma$. The zero trace on the observed side gives the physical conormal from $Q$ to $E$ by multiplying this derivative by
$$
                  b^{-1}\sqrt{1+H_q^2+R_c^{-2}H_\theta^2}.
$$
The multiplier extends holomorphically and stays bounded using the first derivative estimates above, with the branch near one inside the factor $b^{-1}$. This also handles the constant scale and any fixed conjugation by $\sqrt{R_c}$ of the pressure convention, since the trace itself is zero.

For each real $\theta$ we have obtained continuations to the rectangles $|\Re q-t|<c_0t$, $|\Im q|<\kappa\sqrt t$ with bounds $C t^{-p''} L_*$. Overlapping rectangles intersect on the real line, so their continuations agree. They cover a fixed disk $|q-h|<h$ by taking $t=\Re q$, $2h<\kappa^2$ and $2h$ below the common upper cutoff for $t$. Since $t>|q|^2/(2h)$ on this disk, (HT.16) follows. The argument uses the actual chamber and exterior fields separately and never evaluates the negative graph at a complex meridian parameter.

## HT1b. Propagation on the compact part of the exposed face

Here the boxes are away from the edge. Suppose that the uniform real compact cover and holomorphic chart priors in HT1 are available. Smallness of the pressure difference of the form $C L_* e^{-T}$ on a fixed real patch in the collar propagates to the compact remainder of $\Sigma$ with bound $C' L_* e^{-c T}$, $c>0$. We give the argument for the uniformity used in HT5.

In each chart flatten the face as an analytic graph, using real tangent coordinates and signed height on the two sides. The neighborhoods can be of a fixed small size on a finite cover, the real Jacobians and their inverses bounded, and the metric coefficients bounded on complex neighborhoods of the real parameters. Work on each half-box separately with its actual field as boundary lift. For the two tangent variables $x$ use $x\mapsto x+\eta_0(x,y)\lambda$, where $\eta_0$ is a smooth cutoff constant one on a smaller half-box, zero near the other faces, $y$ is the height and $\lambda\in\mathbb C^2$. For small real $\lambda$ this preserves the real image and for a uniformly small complex polydisk its coefficients in the algebraic weak form are holomorphic, with uniformly positive Hermitian principal part by perturbation from the real one. Shrink the box in advance so the mass term is absorbed as in HT1a. The cutoff derivative costs are fixed by that choice and can be included in the small parameter radius. The lift, holomorphic inversion, derivative estimates on smaller half-balls and real identification of HT1a now yield bounded holomorphic conormal functions on common analytic chart neighborhoods with bound $C L_*$.

After division by this bound the functions have modulus at most one. On a real subrectangle with modulus at most $\varepsilon<1$, one obtains a bound $\varepsilon^{c_2}$ on a smaller complex polydisk. Indeed hold one real coordinate fixed and use the bound on the real diameter and the unit bound on the semicircle in each half of a disk in the other coordinate.
 After scaling to unit radius, on the upper half use a rectangle $|x|<1/2,\ 0<y<1/2$ and the harmonic barrier
$$
     \cos(\pi x)\frac{\sinh(\pi(1/2-y))}{\sinh(\pi/2)} .
$$
It vanishes on the other three edges, is at most one on the bottom edge and is bounded below by a fixed positive number on the inner half-disk of radius $1/4$. Apply the maximum principle to the logarithm of the modulus with this barrier times $\log\varepsilon$, and reflect the rectangle for the lower half. Repeat for the second variable with the first already complex. To propagate within a larger analytic chart use the ordinary three-circle inequality on complex lines through the current center, with radii in fixed ratios within the chart. This gives a fixed positive power estimate at each new nearby center. At a change of chart restart from a uniformly sized real overlap by the previous rectangle argument. The number of steps and the radii and overlap ratios are uniform by hypothesis. This gives the asserted estimate. We use real patches of bounded area when integrating it.

## HT1c. Which chart families have these bounds

For HE the positive face of the initial member has a real analytic open surface, with a fixed signed germ at the entire circle. On a compact part outside a smaller fixed collar it has a finite analytic cover of the stated kind. Indeed choose local graph charts and balls meeting no other walls by embeddedness, separation and the one-room geometry. Use compactness and connectedness of the open face to add finitely many chains from the patch of the collar. For varying members a sufficiently small $C^1$ perturbation bounded and close on smaller common complex patches retains the cover, slightly decreasing margins. To see this, use the initial patch parameters and the normal coordinate of a local analytic graph. For each real tangent projection the chart Jacobian remains invertible with a uniform margin on smaller patches. A further restriction gives holomorphic inverses on fixed neighborhoods by contraction, using the common bounds for derivatives there. The real overlaps and two-sided separation persist by the finite margins and the small real movement of all faces.

On the positive parts of HE the real regularity through order eight and complex compact margins follow from (HE.7)–HE8 with the stated sufficiently strong exponential decay. In detail each analytic compact patch away from the seam has $\Re X>0$ and the complexified angular denominator bounded away from zero on a smaller neighborhood, including at a real axial point. The perturbation and its derivatives there cost at most $e^{C M}$ per unit coefficient norm. On the positive near-seam sector the same estimate, after division by the cube of the arm parameter, holds by $|1+\xi/\delta|\ge c(1+|\xi|/\delta)$ for the sector in HE8. The physical graph substitution there is valid on a fixed smaller sector still wider than a right half-plane by the cubic estimate and the derivative estimate from Cauchy on disks of relative radius. These estimates leave a fixed angular strip. In particular the graph hypothesis of HT1 on the positive tangent disk holds with fixed $D_0,r_0,c_0$ in the notation of that hypothesis. On the negative side the compact cutoff, the signed extension and the retunings cost only fixed powers of $M$ in order eight before coefficient decay as in HE5–HE8. Their real smallness is all that HT1a, HT1b require on that side. This proves the actual-field continuation and compact propagation estimates for these HE movements, without dependence on how small the final signed disk is.

For the **additional** angular regularity of the real negative graph at fixed physical $u$ used in HT2, take the version of the chart with the cutoffs made at fixed physical $u$ in HQ3 and the compact profile in $p=-u$ as in HQ2. The compact polynomial and Fourier sums extend on a fixed angular strip at cost at most $e^{C M}$ for the HE parameters. Evaluate the cutoff there on its real argument. The signed extension near zero is the analytic positive formula inverted in the physical arm parameter on a disk of radius $c\delta$ as in HQ3, using that same formula with the HE exponents.
 For fixed $u$ the inverse is holomorphic in the angular variable by the contraction there. Multiplication by the smooth cutoff of $u/\delta$ and taking finitely many real derivatives add at most polynomial factors. Thus the required angular bounds follow on a fixed smaller strip. This choice of cutoff preserves the HE construction. For the buried profile replace $s/\delta$ by $p/\delta$ in the polynomial interpolation using $p=s+O(s^4)$ and the nonzero real Jacobian, as in HQ2. The analytic continuation to the larger approximation disk and the fixed inner real interval survive this change by taking the corresponding slightly smaller margins. The signed negative extension does not act on exterior readings and has the same high vanishing bound in HE7 by HQ3. Consequently the triangular correction of HE8 is unchanged in its estimates. No claim about analyticity of an arbitrary smooth cutoff after an angle-dependent change of its real argument is needed.

The same verification applies to HQ and to the successive charts of HI4. For several scales in HQ, every positive center is at least $\delta$, so the common positive sector and the negative analytic disk persist by (HQ.3). The exponents of the profile estimates are those of HQ and the coefficient decay is chosen there to pay them. For HI4 the positive multiplications are summed at fixed $X$ and the negative changes at fixed physical $u$, with the uniform strip and compact neighborhoods and summable changes specified in that section. These bounds imply the common real boxes and positive graph and compact margins just used. In each application the signed disk for the coefficient calculation is the separately available disk in that construction. Neither the passage to (HT.16) nor the compact propagation uses uniform analyticity of the whole signed graph on a fixed disk around zero.

## HT2. Scaled power-log bounds in a fixed angular strip

Use the two physical conjugations by $\sqrt{R_c}$, taking the chamber in the same physical real coordinates as the exterior, without the optional frame sign of K1. Thus matching would mean continuation without a field sign between the two real wedges. With the exterior and chamber first-ray coordinates $p=u$ and $p=-u$ respectively, and $q=a$, put $H_R(s,\theta)=H(Rs,\theta)/R$. Flatten the scaled quadrants by
$$
 \begin{array}{ll}
 E: & (p/R,q/R)=(X+H_R(Y),Y+H_R(X)),\\
 Q: & (p/R,q/R)=(X-H_R(Y),Y+H_R(-X)).
 \end{array}                                                     \tag{HT.5}
$$
Angle arguments are suppressed. Use $r e^{i\phi}=X+iY$, $0<\phi<\pi/2$. In particular $q/R=Y$ on the observed face $X=0$. The scaled operators after multiplication by $r^2$ are of the form (HS.5), with all perturbations starting at relative two and with
$$
                          \|P_j\|\le C^j R^2.
                                                               \tag{HT.6}
$$
The norm here is the coefficient bound on a fixed angle strip. Indeed the height in the scaled chart is $O(R^2 s^3)$ with the corresponding analytic estimates, and the lower order term including the angular second derivative has factor $R^2$. The operators in (HT.5) are carried one to the other by **polynomial reflection** $X\mapsto-X$, with the formal coefficients of their analytic germs. The conormal on $X=0$ multiplied by $Rr$ is a common analytic multiplier times the angular derivative $\partial_\phi$ of the two scaled fields in opposite signs, since $X$ is the entering coordinate in both charts. This follows from the zero trace and the fact that $\partial_X$ there is the scaled physical $\partial_p$. The multiplier has nonzero constant and Taylor coefficient bounds $C^{j+1}$ in a fixed strip. A fixed constant sign or change of unit in these formulas will have no effect.

For clarity the uniform angular field input to the Mellin calculation is justified on the original real collar. Use an angular translation constant on a smaller collar, cut off inside the original one, preserving the real quadrant sides. Solve with the true field as boundary lift on that box and the translation equal to identity at the outer cutoff. For the zero-boundary difference the inverse is bounded by coercivity, choosing the fixed box small so that transverse Poincaré absorbs the mass. A small complex shift retains this estimate by the stated angular chart bounds. For real translations one has the true solution composed with the translation, so holomorphy gives energy bounds in a uniform angular strip. This uses no chamber spectral gap. On the scaled annuli the unweighted energy in log radius and transverse argument, with angular derivative weighted by $R r$, is controlled as in HS4. Values are controlled by Poincaré in $\phi$. Fixed angular derivatives on smaller strips follow by Cauchy.
 Consequently the regular annulus bound (HS.11) holds in these charts with index zero, at most a factor $C L_* R^{-p_0}$ for a fixed $p_0$, and with a radius $h>0$ in scaled units independent of $R$. For the second derivatives in $(\log r,\phi)$ use the zero-side constant Laplacian and absorb the small second-order errors on the annulus as in HS4, using the fixed angular derivative bounds for the other terms.

Use log variable $L=\log(Rr)$ even in the scaled expansion. In both quadrants write
$$
                 V=\sum_{j=2}^M r^j U_j(\phi,\theta,L)+V_{\rm rem}.
                                                               \tag{HT.7}
$$
With the divided log norms of HS3, a fixed smaller angular strip, and $H^2_\phi$ with derivative weights $(1+j)^{-l}$ for $l\le2$, we have
$$
 \begin{split}
      \|U_j\|+\|\partial_\phi U_j|_{\phi=\pi/2}\|
                           &\le C^{j+1} R^{-p_1} L_*,\\
 \|\partial_\phi V_{\rm rem}|_{\phi=\pi/2}\|_{L^2(d\log r)}
       \ \text{on } a/2<r<a
                           &\le C^{M+1}R^{-p_1}L_* a^{M+1/2}
                                               \quad(0<a<h/4).
 \end{split}                                                     \tag{HT.8}
$$
Here $p_1$ is fixed. The estimate for $U_j$ uses a smaller strip **common** to the full list. No power of $M$ occurs in the exponential base.

To verify this use (HS.12)–(HS.16) for the regular field with (HT.6). At a terminal pole $j$ make the computation through that pole, taking $B=1+j$ in (HS.14). For the last remainder take $B=1+M$. A fixed strip loss is shared over at most $B$ steps. Every visited pencil shift now has the extra factor $R^2$. The product of frequency ratios in the proof of (HS.13) costs at most $C^B$, and the remaining factor $B^l$ for $l$ steps becomes $(R^2 B)^l\le C^l$ by (HT.1). Take $h$ small for the geometric negative overshoot tail. The cutoff source on this fixed annulus costs at most $C^B R^{-p_0} L_*$. The circle and vertical contour arguments of HS4 give (HT.8), allowing fixed powers of $B$ in the base. The zero side expansion starts at degree two since the regular solution has finite energy, there is no zero-degree pole and no pole at one.
 Translation from $\log r$ to $L$ on the finite polynomials costs at most $R^{-1/A}$ in the divided norm, since $\partial_L$ has norm at most $1/A$. The same analytic estimates apply at the other endpoint $\phi=0$. Products with the analytic conormal factor preserve (HT.8), taking Taylor series through the required order and estimating the higher products by a geometric tail on a smaller annulus. At each fixed divided log coefficient the factor $Rr$ on the physical pressure gives precisely the weights $R^n$ and $R^{n+4}$ in HT1.

Combining (HT.8) with (HT.2) or (HT.3), the full angular functions of those weighted measurements have bounds
$$
                          C^{j+1}\mathcal E,\qquad
         \mathcal E=R^{-p_2} L_* e^{-c_2 J}
                                                               \tag{HT.9}
$$
on a smaller fixed angular strip, where $j$ denotes the field degree and $c_2>0$ is small and fixed. For exact zeros this is the exponential Fourier tail on a smaller strip. For (HT.3) use only frequencies through $\lfloor c_3 J\rfloor$ with a fixed sufficiently small $c_3>0$, so their strip growth is paid by the error bound. The remaining frequencies are again a tail on the fixed strip. Increase $p_2$ to cover all preceding fixed powers of $1/R$.

## HT3. Controlling every exterior log and an approximate polynomial reflection

We spell out the graded induction used here. At an integer degree $j$, let
$$
               \mathcal D_j=\partial_\phi^2+(j+\partial_L)^2 .
$$
Exterior coefficients have exchange symmetry about $\phi=\pi/4$. In the symmetric space $\mathcal D_j$ with zero side traces has a free sine only for $j=2\bmod4$. For the chamber it has one at each positive even $j$. We use the inverse of HS3 on polynomial logs with the zero constant choice on a kernel. Its weighted value norm costs $C/j$ times its $L^2_\phi$ source, and the endpoint derivative costs $C$ by the sine-series argument at (HS.17). In the presence of a free sine one can therefore prescribe the ordinary constant of the endpoint derivative instead, adding its difference divided by $\pm j$ times the sine.
Here is a useful bookkeeping observation. Include the endpoint derivative divided by $j$ in the unknown norm for a degree. In a recurrence through any terminal $m\le M$, distribute a fixed available strip loss proportionally to $j/m$ across all the grades. For a shift by $l\ge2$ of (HS.5) the cost including pencil inversion at $j$ is at most
$$
                         C^l R^2(1+m)^2/j .
                                                               \tag{HT.10}
$$
This follows from (HT.6), the two derivative weights and Cauchy estimates for $\theta$ on strips spaced by a constant times $1/m$. An earlier endpoint derivative multiplied by the analytic conormal series to prescribe a new derivative costs only $C^{l+1}$ at its shift $l\ge1$, by the ratio $(j-l)/j$. Along an increasing sequence of shifts the product of (HT.10) costs at most $C^m$, since $R^2(1+m)$ is bounded and the remaining ratios $(1+m)/j$ at distinct $j$ multiply to at most $C^m$ by the factorial estimate. The number of paths is at most exponential, including choices between the two shift types. Consequently source contributions of size $C^{j+1}\mathcal E$ at each stage give the same kind of estimate for the solution with an enlarged fixed base. Fixed polynomial factors in $j$ in an independent source are absorbed. Running this argument for each terminal $m$ gives a common smaller angular strip. A fixed number of such entire recursions can successively narrow the strip by fixed margins.

Apply the observation first to $Z_j=\partial_L U^E_j$. It solves
$$
         \mathcal D_j Z_j=
            -\sum_{l\ge2}P_l(\phi,\theta,j-l+\partial_L,
                         \partial_\phi,\partial_\theta) Z_{j-l}
                                                               \tag{HT.11}
$$
with zero sides. The polynomial index starts at two, with missing terms taken zero. At a free index the ordinary endpoint derivative of $Z_j$ is exactly the first log coefficient of the endpoint derivative of $U_j^E$. Use (HT.9) for $e_{j-4}$ and the analytic multiplier of the conormal to prescribe it, subtracting the first-log terms at lower indices. For $j=2,6$ the first log vanishes by the low compatibility. This proves
$$
                            \|Z_j\|\le C^{j+1}\mathcal E .
                                                               \tag{HT.12}
$$
In particular all the **higher** powers of the exterior log are controlled. Only a first-log datum was used at a free grade. This does not hold merely by counting the powers.
For comparison build ordinary homogeneous polynomials $V_j^*$ of degree $j$ in $X,Y$ recursively. On $r=1$ solve the ordinary exterior equation at grade $j$ against the lower **polynomial** terms using initial value zero and initial $\phi$ derivative $\partial_\phi U^E_j(0,\theta,0)$ at $\phi=0$. This gives a polynomial. Indeed before multiplication by $r^2$ the terms of degree $j-2$ from the lower degrees in the analytic Cartesian chart are homogeneous polynomials of degree $j-2$. On the circle they involve frequencies at most $j-2$ of the parity of $j$. There is no frequency $j$ in the forcing. The two homogeneous solutions have that frequency, and the initial conditions select their coefficients. No condition is imposed at the opposite endpoint in this construction.

Subtract this polynomial from the ordinary coefficient $U^E_j(\phi,\theta,0)$. The difference has zero Cauchy data at the first endpoint for the angular ODE. Apart from the lower shifted differences, its source consists of the terms in (HT.11) and the pencil involving positive log coefficients of $U^E$. These are bounded by $C^{j+1}\mathcal E$ on a smaller strip by (HT.12), including the at most two $L$ differentiations and the fixed spatial derivatives. Here the phrase “terms in (HT.11)” refers to the same lower differential operators acting at $L=0$ on the nonconstant part of $U^E_{j-l}$, not to a replacement of $U^E$ by $Z$. The angular initial-value solution with forcing $F$ is
$$
                    \int_0^\phi \frac{\sin(j(\phi-v))}{j}
                                               F(v)\,dv .
$$
Its weighted norm and divided endpoint derivative cost $C/j$ times $\|F\|_2$. The same observation (HT.10) now gives
$$
                  \|U^E_j-V_j^*|_{r=1}\|\le C^{j+1}\mathcal E
                                                               \tag{HT.13}
$$
in the full divided norm, using (HT.12) for the missing nonconstant part. The bounds include both endpoint values (with a fixed polynomial cost if needed) and derivatives. In particular $V_j^*$ has exactly zero trace on $Y=0$ on either side of zero, and only a small error on $X=0$. This polynomial construction avoids any assumption of physical continuation of a log-bearing exterior through the missing sector.

## HT4. The full chamber comparison

In the chamber set
$$
             B_j(\phi,\theta,L)= U^Q_j(\phi,\theta,L)
                              - V_j^*(-X,Y,\theta)|_{r=1}.
$$
The reflected polynomials solve the chamber equation through the given degree by (HT.5). Thus $B_j$ obeys the homogeneous graded recurrence of the form (HT.11) with the chamber operator. Its first side value is zero and its other value is bounded by $C^{j+1}\mathcal E$, independent of $L$, by (HT.13). Lift the latter by a linear function of $\phi$. The resulting source cost at the same grade is bounded by the size of the data times $C(1+j)^2$ and the lifted endpoint derivative is also bounded. These are independent sources from the exterior calculation, so this costs only a change of base.

At even $j$ the ordinary endpoint derivative at $\phi=\pi/2$ can be prescribed from $d_j$. Indeed on the reflected polynomial the angular derivative there is the **negative** of the derivative on the original polynomial. The two physically signed conormal multipliers are opposite, so the physical pressure comparison to the reflected polynomial is exactly the comparison to the exterior polynomial derivative. In using this observation we are comparing the derivative of the polynomial times the analytic multiplier of the zero-trace fields. The polynomial itself can have a small nonzero trace on $X=0$ and is not being used as a genuine zero-side field. The resulting error from replacing the exterior coefficients is controlled by (HT.13). Subtract the lower terms of the multiplier acting on the earlier chamber differences and use (HT.9). Thus the same recursion estimate proves
$$
                             \|B_j\|\le C^{j+1}\mathcal E .
                                                               \tag{HT.14}
$$
Odd grades have no angular kernel and require no reading. Equations (HT.12)–(HT.14) show that **all** coefficients of the pressure difference after multiplying by $Rr$ through field degree $M$, in the divided log norms, are bounded by $C^{j+1}\mathcal E$. In particular a finite projection argument has not silently deleted the powers of the log or the products mixing the angular frequencies.

## HT5. Cost at the actual face

Fix a sufficiently small constant $a>0$. For each real meridian the estimates just proved and (HT.8) give
$$
      \|D\|_{L^2(0<q<a R,\;d\log q)}
                       \le C L_* R^{-p_3} e^{-c_4 J},
                   \qquad D=P_Q-P_E.                           \tag{HT.15}
$$
To see this, at $q=Rr$ the log evaluation costs $(Rr)^{-1/A}$, and division by $Rr$ still leaves the integrable positive power $r^{1-1/A}$ from the first terms. Sum the finite series geometrically. For the remainder sum (HT.8) on dyadic annuli up to $a$, paying another $1/(Rr)$, and take $a$ small so the result is bounded by $C L_* R^{-p_3}e^{-cM}$. The fixed powers in (HT.15) can be absorbed into a smaller exponential rate for large $J R$, since $1/R\le J$ then.

Here are details transferring from this real interval. Let $G(q)$ be either meridian component of $D$ multiplied by $q^{p_4}/(C L_*)$, with constants so that its modulus is at most one on the fixed disk $|q-h|<h$ by (HT.16), increasing $C$ for the difference of the two pressures. On a subset of $[a R/2,a R]$ of relative length at least $1/2$ its modulus is at most $e^{-c_5 J}$ by (HT.15). Take a compact subset still of relative length at least $1/3$. The map $\mu=h/q-1/2$ takes the disk to $\Re\mu>0$. The image of the compact subset has the form $R^{-1}S$ with $S$ in a fixed positive compact interval and length bounded below by a fixed positive constant. Use the positive harmonic function
$$
                  b_S(\mu)=\int_S
                            \log\left|\frac{\mu+t/R}{\mu-t/R}\right|dt
$$
off that slit. It is continuous up to the slit, bounded there uniformly by integrability of the logarithm after scaling, vanishes on the imaginary axis and tends to zero at infinity. The minimum principle for the nonnegative superharmonic function $-\log|G|$ gives
$$
                          -\log|G|\ge c_6 J b_S .
$$
Use bounded truncations and then the limit, or the same slit comparison as in A §5. On the real segment $a R\le q\le h$, the variable $\mu$ is positive and at most each $t/R$ in that integral. Thus $b_S(\mu)\ge c_7 R/q$ by $\log((1+x)/(1-x))\ge2x$ for $0\le x<1$ and the length bound. Hence
$$
               |D(q,\theta)|\le C L_* q^{-p_4}
                                            e^{-c_8 J R/q}
$$
on that whole segment. For $J R$ large this is at most $C L_* e^{-c_9 J R}$. Combined with (HT.15) this proves the collar estimate in $L^2$ and also a uniform smallness estimate on a fixed compact open part of the collar. Use HT1b with the stipulated common margins to reach the rest of the face, starting from the patch in $h/2<q<h$. Throughout, the two sides use their own real fields. For the Robin loss subtract the two true room modes from their respective auxiliary solutions in (1). The differences have the same traces as the auxiliary solutions on $\Sigma$ and their Robin right sides are the two conormal discrepancies up to sign. The imaginary part identity (2) and Cauchy–Schwarz thus give $\Phi\le C\|D\|_2(\sum_j\|\gamma v_j\|_2^2)^{1/2}$ and $\Phi\ge c\sum_j\|\gamma v_j\|_2^2$, with $v_j$ as in (1). This gives the required bound also at $\Phi=0$. This proves (HT.4).

This criterion requires simultaneous control of the low and high readings. For example with $R=c M^{-\sigma}$ and $1/2<\sigma<1$, a sufficient range in (HT.2) is $K/M^\sigma\to\infty$. The proof used no angular resolution proportional to $M$ itself. Conversely the small positive power of angular frequency in HE cannot simply be substituted for this range. The estimate is sufficient only. It does not give a necessary frequency threshold for a matched room.


# Widening the angular range beyond the reciprocal analytic radius

## HW1. Statement and scales

Use HS, HP, HN and HE with the same fixed analytic SN member, taking $\omega'$ with simple zeros in addition to the low conditions there, for each of its two leading pressure pairs. This is available with the leading pair sufficiently close in $C^3$ to the normalized $(1,\cos\theta)$ up to a fixed nonsingular real transformation. In fact then $\omega'$ is close after constant normalization in $C^1$ to $-\cos\theta$. The analytic signed finite-grade choices can retain this strict property.

**Theorem HW.** Fix $3/4<\sigma<1$ and put
$$
           \delta=M^{-\sigma},\qquad
           K=\left\lceil M^\sigma\log M\right\rceil .
$$
Use the full list of HE1 through grade $M$ with these frequencies, both real components, normalized as there. For every $\zeta>0$ the actual simultaneous derivative has a right inverse of cost at most $\exp(\zeta M\log M)$ in any fixed smooth norm for sufficiently large $M$. The normalized nonlinear increments contain a ball of radius $\exp(-\zeta M\log M)$ with a possibly different choice of the charts, with room for a sufficiently small fixed positive decay rate on the same scale in the actual analytic and smooth movements. The positive analytic margins, signed radius $c\delta$, exact doublet and physical conventions are as in HE. In particular $K(c\delta)\to\infty$. One consequence is that for any fixed $0<\alpha<1$ the high-block conclusion of HE holds with the above bandwidth and range $\alpha M\le n\le M$, preserving all the indicated lower measurements. The smaller starting grade of HE at its **smaller** bandwidth is a separate estimate.

The analytic radius here concerns the final graph, and can differ from the smallest radius used to test its linear derivative on the logarithmic covering. The theorem only solves a block. The cost does not by itself supply the low prefix of HT. All constants can depend on the fixed member, $\sigma$ and, where specified, $\zeta$.

We give the proof over three chapters HW, HJ and HQ. HW obtains the graded estimates, HJ proves the two-phase contour separation, and HQ transfers to the real family and solves the finite nonlinear system. Use an arbitrarily small fixed $\eta>0$ with
$$
                    0<\eta<\tfrac14(\sigma-1/2),\qquad
       r_0=\delta M^{-\eta},\qquad T=\eta\log M.
                                                               \tag{HW.1}
$$
The positive support centers and buried support centers will range from $\delta$ to $\delta M^\eta$, with a fixed multiplicative margin. The smaller radius $r_0$ is only for the preliminary contour bound. All constants **in the final exponential rate multiplying $T M$** can be fixed independently of $\eta$ for $\eta$ in this range, though the starting $M$ can depend on $\eta$.

## HW2. Angular order of the logs

We first justify a cancellation needed only at high angular frequencies. Use the straight conformal chart (HS.5) for either quadrant. For terms of relative index $i$, count angular differential order on the arbitrary leading test or regular pressure input. A factor of order $d$ introduced at a shift $j$ has difference $j-d\ge0$. Think of a coefficient expansion with a formal variable tagging these differences. Angular derivatives falling on coefficients can only lower the order on the input.

**Log estimate.** In the singular recursion with leading degree $-n$ all coefficients of positive log degree at relative index $i\le n$ have angular order at most $i-4$. In the regular recursion for a response to a new ordinary pressure coefficient at degree $l$ as in HP2, the corresponding bound holds at every relative index. These statements hold before summing the different angular inputs. They include analytic pressure multipliers, shifts of the real parameter tangent to the identity and the fixed powers of the log occurring in such substitutions.

Here are details, including the reason for the saving of four. The only operator terms relevant at cumulative difference at most two are the constant and angular second derivative in $P_2$, the linear angular second derivative in $P_3$ and the quadratic angular second derivative in $P_4$. They have constant angular coefficients. The meridian terms from the last additive chart start at relative four with two transverse derivatives or lower. In particular no mixed derivative of relative four is introduced, since $f_i=O(r^5)$ there. Terms of difference three can enter only via an angularly constant meridian polynomial of odd degree multiplying the angular second derivative or the order-zero part of $P_3$. This follows again from (HS.5) and the fixed rotational jets.
The scaled Cartesian potential coefficient of $\partial_\theta^2$ after the conformal change is $|\Phi'|^2 R_c^{-2}$. Write $\tau=+1$ in the exterior, $\tau=-1$ in the chamber. Its mixed quadratic term is
$$
                          (3\tau-12k_3) S T=0,
$$
since $k_3=\tau/4$. Thus the lower operator through difference two is **separable** in $S,T$. More precisely substitute a scalar frequency for $\partial_\theta$ and multiply each term of difference $d_0$ by $z^{d_0}$ for a formal parameter $z$. After dividing by the common $r^2$, the retained operator is the Cartesian Laplacian plus $V_1(S)+V_2(T)$ for polynomial potentials. The scaled constant-order part of $P_2$ may be assigned to either potential.

For any such potentials there are regular polynomial series with zero axes and every even positive leading sine. To see this solve
$$
   f''+(V_1+\lambda)f=0,\qquad g''+(V_2-\lambda)g=0,\qquad
                f(0)=g(0)=0,\quad f'(0)=g'(0)=1.
$$
The coefficient of $\lambda^a$ in $f(S)g(T)$ starts at degree $2a+2$, since the first occurrence of $\lambda^h$ in either factor has degree $2h+1$ with nonzero factorial coefficient by the recursion. The product coefficient has a nonzero monomial $S^{2a+1}T$. Its leading polynomial is harmonic and zero on the rays, so gives the required sine. These series span the regular recursions with arbitrary successive free constants by triangular substitution and uniqueness at subsequent degrees. No choice of those constants forces a log.

The singular solutions for this separated operator have no logs through degree zero. If a first log occurred at negative degree $-v$, $v>0$ even, it would be linear in the log and a pure Dirichlet sine of order $v$. Pair with the regular series starting at degree $v$ just constructed. In the conserved radial Wronskian in the zero-side quadrant the constant radial power would contain a nonzero coefficient of $\log r$ from this pair of leading sines, with factor $2v(\pi/4)$ up to sign. Earlier terms have no logs, and later ones cannot contribute to this power. This is impossible by the formal Green identity.
 For example one can truncate both formal recursions far enough that the derivative of their angularly integrated radial Wronskian is $o(1/r)$, giving the same contradiction. There is no kernel at degree zero. This proves the cancellation in the polynomial parameters. Odd relative shifts in a pencil starting with an even degree are nonresonant. A first log created by one of the missing difference-three shifts followed only by shifts of difference zero is therefore impossible, since such shifts have odd relative order and the difference-zero shift has order two. The same applies to any product of odd total difference less than four since the operator terms just listed have even angular order. Changes of the ordinary pressure normalization at a regular homogeneous sine only prescribe free constants and create no logs for the separable lower operator. At a prior log-free stage they cannot create a new logarithm. Analytic multipliers and parameter shifts only combine already present log terms at equal or lower indices.

For clarity, to apply this proof to numerical estimates one may expand each finite recursion into monomials of the angular derivatives and discard the **sum** of all contributions with total difference less than four in each log coefficient. At these differences the operator coefficients are independent of $\theta$. The scalar-frequency argument therefore gives cancellation of precisely the relevant coefficients of the differential polynomial, including their possible additions from propagating homogeneous choices. For an input derivative hitting a multiplier, the lower resulting order also counts its order drop in the total difference. Up to difference three the coordinate and pressure multipliers are rotational on the given jets. This proves the log estimate.

## HW3. Graded analytic bounds for the true pressure coordinates

In HP2 and HE3 replace the strip scale by the following one. Fix $K$ in HW1 and set
$$
             B_n=(n+K)\log M,\qquad N_n=B_n/\sqrt n .
$$
We use a small fixed constant $c_1>0$ and strip loss $c_1(n-l)/B_n$ in a dual step from $n$ down to $l$, $\Delta=n-l$. The estimates hold in supremum norms and in the norm
$$
            \|f\|_a=\sup_{|\tau|\le a}
                         \|f(\theta+i\tau)\|_{L^2(d\theta)} .
$$
All coefficient functions have bounded norms on a larger fixed strip. The latter analytic norm has the same Cauchy inequalities by integrating the translations in the Cauchy formula with the Banach-space norm. In the symbol calculation of HP2 use the $L^2$ strip norm on the singular input and suprema on all regular coefficients after extraction of the test exponential.
For both the ordinary conversion (HP.2) and the conversion of $e_n/\nu_n$ to exterior ordinary readings in HE3, each strictly lower operator has bound
$$
                               (C N_n)^\Delta .
                                                               \tag{HW.2}
$$
For (HP.2) repeat the calculation through (HP.3) with this $B_n$ in place of $L n^{1+\xi}$. Its only uses were $B_n\ge n$, a cost $C B_n$ per derivative and the indicated total strip loss before taking the symbol adjoint. The multiplication costs in the passage to the physical $q$ are $\le C^j n^{j/3}$ and fit in $(C N_n)^j$.

We give the additional estimate for the log step in order to avoid a loss at small $n$ and large $K$. The raw shift through the log coefficient is $d=\Delta+4$. Before dividing by $\nu_n$ we need a saving $n^3/B_n^4$ over the estimate $(C N_n)^d$. Work with the extracted Fourier exponential and complex symbol variable $|k|\le B_n$ as in HP2. Along a chain a shift of relative order $j$, with $a$ angular differentiations and $m$ transverse differentiations, costs at most
$$
                C^j\,\frac{n}{v}\, n^{m-1}B_n^a ,
                                                               \tag{HW.3}
$$
where $v$ is the positive output degree at this inversion, $m+a\le2$. Here derivatives of $L$ use the divided log norm and transverse derivatives cost $C n$. The product of ratios $n/v$ is at most $C^d$ as before. Relative to $N_n^j$ the remaining factor in (HW.3) is bounded by
$$
                           (n^{3/4}/B_n)^{j-a}
$$
because $4m+3a\le j+4$. For $j=2,3$ use that these terms are purely angular or scalar, and for $j\ge4$ use $m+a\le2$.
We clarify the counting of operator and normalization steps. Decompose the regular solution into the homogeneous input at its first grade, propagated with **zero free sine constants** at later grades, plus the analogous propagations from all later inserted sine constants. Their ordinary pressure normalizations cost $(C N_n)^j$ at total increase $j$ by the regular half of the argument of HP2. The shift of parameter and multiplication of the pressure are included in these estimates. In each term of the final log reading there must be a positive-log coefficient in the last such zero-free propagation. By HW2 its contributing operator shifts have total $\sum(j-a)\ge4$ after cancellation. Here one can count all angular differentiations in each operator step as costing $B_n$, regardless of where they fall. In the cancelled cases the operator coefficients of that part are angularly constant, so the vanishing applies to any inserted sine datum and no derivative of an intervening variable coefficient can invalidate it. This gives the desired factor $n^3/B_n^4$ without using the endpoint normalizations or analytic parameter multipliers for the saving. The ratio $(n+4)/l$ at the pressure derivative and fixed powers of $d$ cost at most $C^d$. Division by $|\nu_n|\ge c n$ and the symbol adjoint of HP2, including its remaining half strip loss, now give (HW.2). The number of compositions and of splits into chains is at most exponential in $d$. All divided polynomial norms used here can be taken uniform in the angular width.

Along a descending path the strip losses sum to at most
$$
        \frac{c_1}{\log M}
                        \sum_{j=2}^M \frac{1}{j+K}\le 2 c_1.
$$
More locally the loss in a path of total drop $d$ is at most $c_1 d/(K\log M)$. These two estimates permit both a fixed-strip estimate and a sharper bound near the real angle for the transformed test vector.

In either system at the normalization radius $r_0$ take initial dual trigonometric inputs $\psi_n^0$ through $K$, normalized by $\sum_n\|\psi_n^0\|_2^2=1$. For the exterior always first use the divided pressure readings $e_n/\nu_n$. In both lists include the fixed overall $\pi/2$ and the signs of (HP.1) in defining the test coordinates for the derivative argument, likewise absorbing the fixed two-face factor of HE2 when comparing the density. This fixed diagonal renormalization is undone in the conclusions. Perform HP3 or HE3 to obtain cylinder inputs $\psi_n$. On every width $0\le a\le a_0$ for a sufficiently small fixed $a_0$ we have
$$
 \begin{split}
    \|\psi\|_{\ell^2\|\cdot\|_a}&\le C e^{K a},\\
    \|\psi-\psi^0\|_{\ell^2\|\cdot\|_a}
             &\le C e^{K a}(r_0 K\log M)^2 .
 \end{split}                                                     \tag{HW.4}
$$
Indeed $N_n\le C K\log M$ since $K\ge\sqrt M$. Apply (HW.2) along paths as in HP3. Their input width costs at most $e^{K a+C d}$ by orthogonality and the local path-loss estimate. The first drop has size at least two and $r_0 K\log M\to0$. Summing paths in $\ell^2$ proves (HW.4). In particular the real combined norm tends to one and the fixed-strip supremum norms on a smaller strip are at most $C e^{C K}$ by Sobolev or Cauchy. None of these results asserts that the converted functions are Fourier polynomials.

## HW4. Estimates at all indices on the smaller contour

We need two versions of the finite expression of HS5. On a fixed angle strip with collective input bound $C e^{C K}$ use (HS.19) directly with that factor. The remainder estimate on any annulus of radius $r_1$ in $[\delta,\delta M^\eta]$, with the test normalized at $r_1$, still holds with $e^{-c M\log M}$ by its proof. In fact $K=o(M)$ and $r_1\sqrt M\le M^{-(\sigma-1/2-\eta)}$. The cutoff and expansion radii in HS4 are larger than these for large $M$.

At the real angle we have the further estimate
$$
            \|A_{n,i}\|\le M^{C_0} C^{i+1} K^i,\qquad 0\le i\le 2M,
                                                               \tag{HW.5}
$$
where the norm is the polynomial norm in (HS.19), and $C_0$ is an absolute fixed power independent of $\eta$. Here are details of the estimate for the actual bulk-corrected test. For $i\le n$ take an input strip width $c(i+1)/(K+n)$ for the singular recurrence through that index. By (HW.4) the input costs $M^C e^{C i}$ in a slightly smaller supremum norm. Each angular differentiation costs $C(K+n)$ by sharing this width over the $i$ steps. In (HS.8) the resulting gain per shift of at least two is bounded by $C (K+n)^2/(1+n)$ times the factorial ratios there. Thus the endpoint trace divided by $n$ costs at most $M^C C^i K^i$ using $(K+n)/\sqrt n\le C K$. The regular field coefficient through this calculation has the smaller bound $C^{i+1}(1+i)^{i/2}$ as in HS5.

For $i>n$ one can compute the same test with singular cutoff at $c/K$ in place of $h_n$. Changing this cutoff adds a regular compactly supported function off the rim and away from the frame tests. Its operator image is orthogonal to the chamber modes by Green's formula, and its pairing with the fixed frame tests is zero by support. Thus the regular subtraction changes by precisely that function and the remote adjustment is unchanged. In the exterior this is immediate by uniqueness. In particular the actual test is independent of this auxiliary cutoff.

Take now the input strip width $c(i+n+2)/(K+i+n+2)$. The initial angular cost is $M^C e^{C(i+n)}$. In the construction of the singular cutoff test through $n+2$ the angular derivative costs at most $C(K+n)$, with a fixed remaining fraction of the strip. As in (HS.9), at radius $c/K$ the residual has norm at most $M^C C^{i+n+1} K^n$. Indeed each relative index $j$ costs at most $C^{j+1} K^j$, paid by $r^j$ on the cutoff support, including the geometric operator tail. Fixed extra derivatives cost powers of $M$ only.

By the shifted inverse in HS3 the same bound applies to the regular correction and the remote constants. Fixed Sobolev or angular derivatives here and below cost $M^C$ by reserving a small fixed fraction of the working strip at each of the finitely many stages. On annuli $r\asymp s\le c/K$, after shrinking $c$, the proof of (HS.11) now gives $M^C C^{i+n+1}s^{-n}$. This includes the harmless factor $s^{-1/A}$ for nonconstant logs since $(K s)^j s^{-1/A}\le K^{1/A}(Ks)^{j-1/A}$ for $j\ge1$.

For the circle of radius $1/4$ about $-n+i$, repeat (HS.12) with the cutoff for the Mellin transform also at $c/K$. The angular cost shared over the recurrence is at most $C(K+i+n)$ per derivative. On all visited circles with centers $x\ge -n$ the factors per shift $j$ in the norm of HS4 are bounded by
$$
                       C^j (K+i+n)^2/(1+|x|).
$$
This follows by the same pencil inverse estimate there, with the $j$-loss moving weights from one circle to the next absorbed into $C^j$. The product of the ratios $(1+i+n)/(1+|x|)$ over the distinct visited integer centers in $[-n,-n+i]$ is at most $C^{n+i+1}$ by the factorial bound. Moreover
$$
                  (K+i+n)^2/(1+i+n)\le C K^2
$$
by $K^2\ge M$. Thus a path dropping a total of $a$ units costs at most $C^{n+i+1}K^a$ using shifts of at least two. A final unshifted application of the pencil to the commutator costs at most $M^C$. If $a\le i$, the cutoff commutator at the terminal circle costs at most $M^C C^{n+i+1} K^{i-a+1}$ by the preceding annular bound.
 For $a>i$ use the integral in the original half-plane at the last circle with bound $M^C C^{n+i+1}(1+a)^C (c/K)^{a-i-1}$, retaining the geometric tail $\sum_{a>i}(C c)^{a-i}(1+a)^C$. In this last shift the count of pencil applications is at most $\lfloor i/2\rfloor+1$, so the factors $K^2$ just estimated cost at most $K^{i+2}$ before the tail. This proves the bound $M^C C^{i+1} K^i$ on the final circle since $i>n$. Residues in the divided polynomial norm and multiplication by the regular factor and analytic Jacobian now prove (HW.5), increasing the fixed power $C_0$ as necessary.

Consequently at $r=r_0 e^{iv}$ on any fixed number $I+4$ of turns the sum over $n$ of the tails $i>I$ in (HS.18) without its remainder has $L^2(d\theta)$ norm bounded by
$$
            C_I M^{C_0+4} (C r_0 K)^{I+1}.
$$
Indeed evaluation of the divided polynomials costs at most $e^{|\log r_0+iv|/A}$ with $A$ fixed sufficiently large. Since $r_0 K=O(M^{-\eta}\log M)$ we can choose $I=I(\eta)$ so that this upper bound is at most $M^{-50}$ for large $M$. We take $I\ge12$.


# Contour separation at widened bandwidth

## HJ1. Combined estimates on the real angle

Continue the proof of HW, with all conventions of that chapter. In this chapter $B_n$ denotes the **linear expression of (HS.20)**. All estimates in $\theta$ use the real $L^2$ norm denoted $\|\cdot\|$. Write $P_n=P(\psi_n)$, $B_n=B_n(\psi_n)$ with the converted cylinder inputs (HW.4). Decompose
$$
                  \psi_n=cP_n/|c|^2+J_0 c\,v_n,
           \qquad J_0(c_1,c_2)=(-c_2,c_1),
$$
and put
$$
  \begin{split}
      \rho_n&=\sqrt n+ K^2/n,\qquad D_n=(n\rho_n)^{1/2},\\
      X_n&=\|B_n\|+\|\omega' v_n\|+n^{-1/2}\|v_n\|,\\
      Y_n&=X_n+\rho_n\|P_n\|.
  \end{split}                                                    \tag{HJ.1}
$$
All fixed angular derivatives of the displayed functions, including of $\omega v_n'$, have the real estimate
$$
         \|\partial_\theta^a f\|
                    \le C_a K^a\|f\|+e^{-\tau K}
                                                               \tag{HJ.2}
$$
for some fixed $\tau>0$. Here and below $a$ is bounded in terms of $I$ and the value of $\tau$ can be decreased finitely many times. Indeed each of the functions has analytic supremum $\le C e^{C K}$ on a fixed narrower strip by (HW.4) and nonvanishing of $c\cdot c$ there. Truncate the Fourier series at a sufficiently large fixed multiple of $K$ and sum the differentiated exponential tail. This proof also applies to the intermediate expressions below.

The first-order identity at the end of HS6 and (HJ.2) imply
$$
                    \|\omega v_n'\|\le C n Y_n+e^{-\tau K}.
                                                               \tag{HJ.3}
$$
Indeed the action of $B_n$ on the parallel component costs at most $C(1+K^2/n)\|P_n\|+e^{-\tau K}$, and the other undifferentiated term of the identity involves $\omega' v_n$ only.

In estimates up to fixed order we suppress additive errors $C_I e^{-\tau K}$, including the absorption of polynomial factors by decreasing $\tau$. Temporarily omit subscripts on $\rho,D,Y,\psi,P,v$. When the regular leading $c$ is paired against angular derivatives on the singular input,
$$
 \|c\cdot\partial^d\psi\|\le C_I
 \begin{cases}
                 Y/\rho,&d=0,\\
                 D Y/\sqrt\rho,&d=1,\\
                 D^d Y/\rho,& 2\le d\le I.
 \end{cases}                                                    \tag{HJ.4}
$$
The first two inequalities follow from $c\cdot\psi=P$, (HJ.2) and $\|v\|\le \sqrt n Y$. For the third we give details. The parallel part already obeys this inequality by (HJ.2). In the other part the term involving $\partial^d v$ vanishes. Up to numerical factors and signs the next two terms are
$$
                    \omega\, \partial^{d-1}v,\qquad
                    \omega'\,\partial^{d-2}v .
$$
The first has norm at most $C_I n D^{d-2}Y$ by differentiating $\omega v'$ and using (HJ.2)–(HJ.3). The lower terms from this differentiation have at most $d-2$ derivatives on $v$, costing $C_I \sqrt n D^{d-2}Y$. This latter estimate includes the second term and all terms left over. Since $D^2=n\rho$ this proves (HJ.4).

When a regular coefficient at relative order two or three is used instead of $c$, the needed bound is $C_I D^d Y$. In fact its endpoint derivative is a constant combination of $c$ and $L_0 c$ by (HS.5), since the grade-four sine is absent. For the second expression, $(L_0 c)\cdot \psi$ at $d=0$ costs $C_I Y$ by $\det(c,L_0 c)=\omega'$. At $d>0$, differentiate that product using (HJ.2) and pay for the lower terms by $C_I D^{d-1}\sqrt n Y$. The remaining regular coefficients from relative order four on can all use the rough bound $C_I D^d \sqrt n Y$.

## HJ2. Low relative indices

For the singular product of (HS.18), or that of HE2 with the factor two removed, we claim
$$
 \begin{split}
  \|[L^j]A_{n,i}\|&\le C_I \rho_n^{\lfloor i/2\rfloor-1}Y_n
                                                   +C_I e^{-\tau K},\\
  \|[L]A_{n,i}\|&\le C_I n \rho_n^{i/2-3}Y_n
                        +C_I e^{-\tau K}\qquad(i\ge4\text{ even}),
 \end{split}                                                     \tag{HJ.5}
$$
for $0\le i\le I$, $i\le n$, and all log powers in the first line. In particular the log estimate is important beyond the leading log of (HS.20).

A chain of singular inversions has cost at most the product over its shifts $l$ of
$$
              C_I n^{m-1} D_n^a,\qquad m+a\le2,
                                                               \tag{HJ.6}
$$
before applying the angular pairing estimates. Here $m$ counts transverse differentiations and $a$ counts angular differentiations at the shift. Each estimate with a total of $d$ angular derivatives remaining on the input uses $D_n^d$ in these factors.
 Indeed for $n>2I+2$ the Dirichlet pencil inversions each cost $C_I/n$ in the scaled norm, including log primitives, with successive transverse differentiations costing $C_I n$ as in the proof of (HS.21). The ray derivative of the final singular factor is divided by $n$. For bounded $n$ the same estimates hold by changing $C_I$, using only finitely many fixed inversions, also at degree zero. All derivatives falling on fixed coefficients cost $C_I$ each here, saving the corresponding factor $D_n$.

Every factor without $C_I$ in (HJ.6) is bounded by $\rho_n^{\lfloor l/2\rfloor}$, since $m=0$ at $l=2,3$, and $n\le\rho_n^2$ for later shifts. It is also bounded by
$$
               \rho_n^{l/2}\big(n^{1/4}/\sqrt{\rho_n}\big)^{l-a}
$$
using $4m+3a\le l+4$ as in HW3. Therefore for a log of singular origin one can take the saving $n/\rho_n^2$ in the bound with half-integer exponents, by HW2. Here we use the zero free constants of the singular recursion, and the cancellation of the sum of terms with total difference less than four *before* the pairing with the regular factor. It is legitimate to count all the derivative symbols in $a$ for this purpose, since terms in the cancelled sum have angle-independent coefficients.

For the leading regular $c$, the extra saving $1/\rho_n$ now follows from (HJ.4) except if exactly one derivative reaches $\psi_n$. In that case (HJ.4) gives $1/\sqrt{\rho_n}$. If another angular derivative has fallen on a fixed coefficient, the additional $1/D_n$ suffices. Otherwise the unique operator with $a=1$ is at $l\ge6$. Indeed angular differentiation enters only through the squared angular derivative, and its transformed first-order or mixed terms have the additional contribution from $f_\theta=O(r^5)$ or higher, times one loss of $r^{-1}$ and the leading $r^2$. The corresponding factor in (HJ.6) costs at most $D_n=\sqrt{n\rho_n}$. Compared with $\rho_n^{\lfloor l/2\rfloor}$ this already saves $1/\sqrt{\rho_n}$. For a log the same factor alone saves $(n/\rho_n^2)/\sqrt{\rho_n}$ compared with $\rho_n^{l/2}$ by $l\ge6$. This handles the exception without reducing the log saving.

For a regular factor of relative order two or three the estimate following (HJ.4) saves $1/\rho_n$ from its own relative order. At relative order $l\ge4$ it suffices that $\sqrt n\le\rho_n^{\lfloor l/2\rfloor-1}$. If the log comes from the regular factor, then $l\ge8$ since there are no regular logs through field degree eight and the next odd degree is not resonant. In this case $\sqrt n\le n\rho_n^{l/2-3}$, supplying the full saving. Fixed Jacobian coefficients have no logs and only add relative order. In the ordinary bound use $\sum\lfloor l/2\rfloor\le\lfloor i/2\rfloor$ over the shifts contributing to index $i$. These observations prove both inequalities of (HJ.5).

## HJ3. Separation

Take the density without remainder in (HS.18) with $\delta$ there replaced by $r_0$, $t=e^{iv}$, and sum over the relevant grades, calling the result $F(t,\theta)$. Take either list of converted cylinder inputs as in (HW.4). We show
$$
         \|F(e^{iv},\theta)\|_{L^2([0,2\pi(I+4)]\times S^1)}
                                \ge M^{-20}.                    \tag{HJ.7}
$$
If this fails, the tail bound at the end of HW4 and the polynomial interpolation in HS6 give
$$
       \left(\sum_{k\ge0}\|b_{k,j}\|^2\right)^{1/2}\le M^{-19},
      \quad
       b_{k,j}=\sum_{\substack{n-i=k\\0\le i\le I}}
                              r_0^i [L^j] A_{n,i}.
                                                               \tag{HJ.8}
$$
The cost of interpolation on the $I+3$ successive arguments $\log r_0+i v+2\pi i l$ is only $C_I(1+|\log r_0|)^{I+2}$. Orthogonality in $v$ on the first turn gives the bound. Use $X,Y,P,B$ for the combined $\ell^2$ norms in grade of $X_n,Y_n,\|P_n\|,\|B_n\|$ respectively. Write
$$
                      \epsilon=r_0^2(M^{3/2}+K^2)=o(1).
$$
Thus $r_0^2 n\rho_n\le\epsilon$. Positive grade indices differing by a bounded amount have comparable $n,\rho_n$ with constants depending only on $I$. Also $r_0^{-1}\le M^2$ and the powers used below have $r_0^{-6}\le M^7$ upon reducing the upper limit on $\eta$ to $1/10$.

From $k=n,j=0$ the leading term is $2P_n$, the others start at $i=2$ or later.
 By (HJ.5) their combined norm is at most $C_I r_0^2 Y+M^{-20}$. Thus
$$
    P\le C_I r_0^2 Y+M^{-18},
         \qquad \|\rho_n P_n\|_{\ell^2 L^2}
                               \le C_I\epsilon Y+M^{-15}.       \tag{HJ.9}
$$
For the chamber, the coefficient $k=0,j=0$ begins at $r_0^2 B_2$. For $n\ge4$ take $k=n-3,j=0$. The order-one contribution is zero, so these start with $r_0^3(\sqrt2 B_n+b_n P_n)$ with the bounded constants of (HS.20). The subsequent relative indices are $5,7,\ldots$. Once divided by $r_0^3$, (HJ.5) bounds them in total by $C_I\epsilon Y+M^{-20}$. The same bound holds for the relative orders $4,6,\ldots$ in the first equation after dividing by $r_0^2$. Thus
$$
                        B\le C_I \epsilon Y+M^{-14}.
                                                               \tag{HJ.10}
$$
For the exterior use $k=n-2,j=0$ including $n=2$. After the leading $r_0^2 B_n$ the relative orders start at six. Hence one gets even the estimate
$$
                          \|n B_n\|_{\ell^2 L^2}
                                  \le C_I \epsilon Y+M^{-14}
                                                               \tag{HJ.11}
$$
because $n r_0^4\rho_n^2\le\epsilon^2$ and the analogous estimates hold for the higher terms.

For the chamber at $n\ge8$ use
$$
                   r_0^{-6} b_{n-6,1}
                         -\lambda_{n-2}r_0^{-2} b_{n-2,0}.
$$
By (HS.20) the term in $P_{n-2}$ cancels.
 In the first summand the orders $i\ge8$ are even and the second estimate of (HJ.5) gives a combined bound $C_I\epsilon Y+M^{-20}$, since $r_0^{i-6}n\rho_n^{i/2-3}\le\epsilon$ there. In the second summand the first estimate of (HJ.5) gives the same bound at the orders $i\ge4$, using $|\lambda_{n-2}|\le C n$. Consequently
$$
         \|\lambda_n B_{n-4}(\psi_n)-\lambda_{n-2} B_n\|_{\ell^2 L^2}
                                     \le C_I\epsilon Y+M^{-11}.
$$
One can replace $\lambda_{n-2}$ by $\lambda_n$ by (HJ.10) since their difference is bounded. For the exterior at $n\ge10$ use $r_0^{-6} b_{n-6,1}$ alone. By (HE.2) it begins with $\lambda_n^E B_{n-4}(\psi_n)$ and the analogous bound on all subsequent terms applies. Subtract $\lambda_n^E B_n$ by (HJ.11). Reversing the sign gives the same result for both lists,
$$
            \|\lambda_n(B_{n-4}(\psi_n)-B_n)\|_{\ell^2 L^2}
                                    \le C_I \epsilon Y+M^{-10}.
$$
In this display and the next, take only the indicated higher $n$. From the definition of $B_n$, $|\lambda_n|/(n-5)\ge c>0$, and (HJ.10) or (HJ.11), it follows that
$$
              \|(L_0 c)\cdot\psi_n\|_{\ell^2 L^2}
                                \le C_I\epsilon Y+M^{-9}.
$$
Indeed the difference in parentheses in the preceding bound is $2c\cdot L_0\psi_n/((n-5)(n-1))$. By (HJ.9) the same estimate with increased constants holds for $\omega' v_n$.

For the low grades $n=2,4,6$ present in the list, use the first-order identity and (HS.29). Their $\|v_n\|$ are bounded by $C_I\epsilon Y+M^{-8}$ by (HJ.9)–(HJ.11), including the cost $C \rho_n \|P_n\|$ of the parallel term as in (HJ.3). Thus all $\|\omega' v_n\|$ obey the required small combined bound. In using (HJ.3) at the higher grades we can sharpen its right side to
$$
     C n\big(\|B_n\|+\|\omega' v_n\|+\rho_n\|P_n\|\big)+e^{-\tau K}
$$
by its proof.

It remains to control $n^{-1/2}\|v_n\|$ uniformly. At every grade,
$$
          n^{-1/2}\|v\|\le C\big(\|\omega'v\|+n^{-1}\|\omega v'\|\big).
                                                               \tag{HJ.12}
$$
Off small intervals around the finitely many simple zeros of $\omega'$ the first term alone suffices. Near a zero use local coordinate $x$ from that zero, with $|\omega'|\ge c|x|$ and $|\omega|\ge c>0$. For a smooth cutoff $\chi$ supported in that interval and one on a smaller concentric interval,
$$
                   \|\chi v\|^2
                      \le 2\|x\chi v\|\|(\chi v)'\|
$$
by integrating the derivative of $x|\chi v|^2$. The derivative of the cutoff is paid away from the zero. Dividing by $n$ and using the arithmetic and geometric mean inequality gives (HJ.12). The required assumptions on the zeros were imposed in HW1.

Combining these bounds gives $Y\le C_I\epsilon Y+M^{-7}$. This implies $\|\psi\|_{\ell^2 L^2}\le C\sqrt M\,Y=o(1)$, contradicting (HW.4). This proves (HJ.7). In particular the large angular frequencies have not been estimated by paying a power $K^{C_I}$ at each low relative step.


# Real transfer with a short logarithmic interval of radii

## HQ1. Transfer cost

We finish the proof of HW. Keep (HW.1), with $\eta$ further restricted by fixed constants in this chapter. In particular $T\to\infty$ for every fixed such $\eta>0$. We exhibit costs $e^{C M T}$ with constants independent of $\eta$. A single propagation on a rectangle of length $T$ and bounded imaginary width would not give this rate.

Take a unit real dual vector at the original normalization $\delta$ in the chamber ordinary or exterior divided list. Before applying (HW.4) rescale the entries by $(\delta/r_0)^{n-1}$ and divide by the resulting norm $A$. Then $1\le A\le e^{MT}$. The initial dual vectors in HJ are precisely these rescaled vectors of norm one. The finite density of HJ for integration against $d(s/r_0)\,d\theta$ therefore corresponds to the original functional divided by $A$. At scale $d\ge\delta$ one multiplies the density by $d/r_0$ for integration in $d(s/d)\,d\theta$.

Let $F$ be as in HJ3, and use the variable $z$ with $s=r_0 e^z$. Each term of $F(e^z,\theta)$ is entire in $z$. Fix a sufficiently large numerical constant $D$ as below and require $D\eta<(\sigma-1/2)/2$. On the right half disk
$$
                 \mu=1+z,\qquad \Re\mu\ge0,\quad |\mu|\le D T
$$
this expression is bounded by $e^{C M}$ on a fixed angular strip by (HW.4), (HS.19) and HW4. Indeed $|e^{-n z}|\le e^M$, the divided log polynomials have at most a polynomial loss and $r_0 e^{D T}\sqrt M\to0$.
 By (HJ.7) at some $z=i v_*$ the real angular $L^2$ norm is at least $c_I M^{-20}$. Here $0\le v_*\le2\pi(I+4)$ is bounded for the chosen $\eta$. Scalarize by an attaining fixed unit angular vector there.

For an explicit barrier on the indicated half disk with the segment $[1.2 T,1.8 T]$ in the $\mu$ variable removed, set
$$
     b(\mu)=\int_{1.2}^{1.8}
       \log\left|\frac{\mu+T t}{\mu-T t}\right|dt .
$$
It is harmonic off the slit, continuous and bounded above by an absolute constant on the slit including the endpoints by integrability of the logarithm. It vanishes on the imaginary axis. On $|\mu|=D T$ with $D\ge4$ it is at most $C_0\Re\mu/(D^2 T)$ by the difference $4Tt\Re\mu$ of the squared moduli. At $\mu=1+i v_*$ it is at least $c/T$ for large $M$ by that same difference since $|v_*|\le T$ eventually. Choose $D$ so large that $C_0/D^2<c/2$. Subtract $C_0\Re\mu/(D^2 T)$ and divide by a positive absolute upper bound on the slit. The resulting harmonic function is at most zero on the outer boundary, at most one on the slit and at least $c_1/T$ at the test point.

Using this barrier with the subharmonic logarithm of the modulus of the scalarized function proves
$$
                   \max_{T\le z\le 2T}\|F(e^z,\cdot)\|_2
                                               \ge e^{-C M T}.
                                                               \tag{HQ.1}
$$
 Indeed if the maximum on the slit in the scalarized function is $m$, add the barrier multiplied by $\log m-CM$ to $CM$ for the majorant. The lower value at the test point costs only $O_I(\log M)$ in this comparison, bounded by $M$ for large $M$. The maximum in (HQ.1) may be taken on $z\in[1.2T-1,1.8T-1]$.

Fix any small constant $h_0>0$. Cover $[T,2T]$ by intervals of radius $h_0/4$ about the finite mesh in this interval of spacing at most $h_0/4$, using $O_{h_0}(1+T)$ mesh points. Set $d=r_0 e^{z_j}$ at each center. Then
$$
                  \delta\le d\le\delta M^\eta .
$$
For one such $d$, (HQ.1) and the derivative upper bound $e^{CM}$ on the real segment by Cauchy give $L^2(dt\,d\theta)$ lower bound $e^{-C' MT}$ for the finite density in $t=s/d$ on $|\log t|\le h_0/2$. This follows by taking a short interval around the maximizing point of length $e^{-C'' MT}$ on which the norm stays at least half of its value. The Jacobian $d/r_0\ge1$ has no adverse effect. The constants can be taken independent of fixed $h_0$ and $\eta$ by increasing the starting $M$.

## HQ2. Interpolation with the actual supports

Use all scales $d$ of HQ1 in a direct sum of real coefficient spaces. Put $N=\lceil MT\rceil$. For the buried chart use the cutoff polynomials of HS7 with radial and angular degrees $L N$ and argument $t=p/d$ on $p>0$ in chamber coordinates. Thus these are graph speeds at fixed physical $p$. For the positive chart use (HE.7) with $d$ replacing $\delta$, $H N$ replacing $HM$ and degrees $L_1 N$. We describe the negative-side extension in HQ3. It has no action on exterior readings.

In the buried chart $p=s+O(s^4)$ analytically, and in the positive chart $\xi=s+O(s^3)$. The common change in either case on a fixed neighborhood of $1$ in $s/d$ and a fixed angular strip is a bounded analytic perturbation of the identity, tending to zero in the normalized coordinate. For the positive case include the analytic speed and Jacobian factors of HE6. For the buried case the Jacobian alone suffices. Therefore for the favorable scale $d$ in HQ1, after the change, the finite expression times its speed and Jacobian has $L^2(dt\,d\theta)$ norm at least $e^{-C MT}$ on $|\log t|\le h_0$ in the relevant chart. Use the smaller common interval of $s/d$ and its preimages for every real angle as in HE6. Its upper bound is $e^{CM}$ on the appropriate larger disk used for polynomial approximation in HS7 or HE6, with the fixed angular strip. The factor $d/r_0$ is at most $e^{2T}$ here. The actual remainder on each fixed real interval away from zero and infinity has $L^1$ norm $\le e^{-c M\log M}$ for a $c>0$ independent of small $\eta$ by HW4. Indeed the difference of the normalizations costs the same factor $d/r_0$ and the favorable ratio $(r_0/d)^n\le1$ per singular term.

For the buried list apply the approximation and pair as in HS7. The errors are bounded by $e^{CM-c L N}$ and $e^{-c' M\log M}$, where one uses the supremum of the approximant on the cutoff support. Choose $L$ large enough and then $\eta$ sufficiently small to dominate both by a fixed fraction of the square of the lower bound. This gives transpose lower bound $e^{-C N}$ after paying $e^{C(1+L)N}$ for the coefficient norm. Since the original functional is multiplied back by $A\ge1$, the same lower bound holds in the $\delta$ normalization.

For the exterior divided list use the choice of $J_1$ and polynomial test of HE6. The angular perturbation in the Fourier algebra now has norm $O(L_1 N d^2)$, tending uniformly to zero since $2(\sigma-\eta)>1$. Thus the approximation on $J_1$ costs $e^{CM-c L_1 N}$ with coefficient norm $\le e^{C(1+L_1) N}$. On the real interval $J_1$ the true remainder still costs at most $e^{-c' M\log M}$ after multiplying by the approximant and $w^{HN}$ since the approximant there is bounded by $e^{CM}$. Outside $J_1$ the absolute contribution is at most
$$
                         e^{C_5(1+L_1)N-c_5 H N}
                                                               \tag{HQ.2}
$$
for $H\ge C_6(1+L_1)$. For this last point use the exact formula with $r_0^n$ for the normalized singular contribution to the functional divided by $A$. The test bounds of HE6 apply on the singular support since $r_0/s\le C/t$ for $t=\xi/d$ and the fixed-strip growth $e^{C K}$ costs at most $e^{C M}$. Fixed polynomial factors in $M$ and $d/r_0$ are harmless. The regular correction bound holds with $r_0^{n-1}$ by $r_0\sqrt M\to0$. Thus the proof of (HE.9) yields (HQ.2).

Choose $H=B_0 L_1$ as in HE6, then $h_0$ sufficiently small for both charts and $L_1$ sufficiently large. The real main term on $J_1$ has lower bound
$$
                   e^{-2C N-H N\max_{|\log t|\le h_0}(-\log w(t))}.
$$
It dominates the first approximation error and (HQ.2) by these choices. It also dominates the actual remainder by decreasing $\eta$ further. The mesh uses this choice of $h_0$ from the start. All choices through this point are independent of $\eta$ except for the permitted starting $M$, the contour length for HJ and the mesh realization. As before this gives the lower bound $e^{-C N}$ on the original exterior transpose. Finite-dimensional singular value decomposition yields both real right inverses with costs $e^{C N}$. Undoing division by $\nu_n$ is harmless.

## HQ3. A signed extension retaining the fixed angular strip

To apply the angular priors of HT it is convenient to implement the negative cutoff directly in the physical graph parameter. In particular an angle-dependent change of variable in a merely smooth cutoff is unnecessary. The construction below also works in HE with its scales.

Let the sum of the positive chart parameters act on the exposed surface as in HE5, by radial multiplication at fixed $X$. On $|\xi|\le c_2\delta$ with $c_2$ sufficiently small, use the analytic formula itself with the original signed germ. For the real or complex coefficient ball of radius $c M^{-C}$, with $C$ sufficiently large, the resulting perturbation on this disk and a fixed angular strip is bounded by
$$
        C^N \|\mathbf t\|\,(|\xi|/\delta)^{HN},                \tag{HQ.3}
$$
where $\mathbf t$ denotes the coefficient vector, not the radial argument. This follows from (HE.7) using $d\ge\delta$ and the uniform nonvanishing of the complexified denominator near the ring. The number of parameters is polynomial in $M$, absorbed in the stated bound.
 Decrease $c_2$ so that even after fixed-order differentiations this is exponentially small in $N$. In the radial multiplication parameterization the physical coordinate $u$ equals $\xi+a(\xi,\theta)$ with $a=O(\xi^3)$ and the graph height is $a$. The resulting inverse on $|u|\le c_3\delta$ is jointly holomorphic in angle and coefficients by contraction, with $c_3$ sufficiently small and $|\xi(u,\theta)|\le2|u|$. The perturbed graph in $u$ differs from the original by at most
$$
                  C^N \|\mathbf t\|\,(|u|/\delta)^{HN}
$$
there by (HQ.3) and the contraction estimate, applied first at the original inverse. Fixed derivatives obey the corresponding bounds with losses of the order of differentiation, by Cauchy's formula on smaller disks.

For negative $u$ use this difference times a fixed smooth cutoff of $u/\delta$, one near zero and supported strictly in $|u|<c_3\delta$ on the negative side. Add the independent buried sum in $p=-u$ of HQ2. This sum vanishes near the whole cutoff. These definitions produce a smooth real wall with an analytic signed disk of radius $c_4\delta$ and the high jet agreement. The negative construction is holomorphic in coefficients with polynomial smooth costs of each fixed real order, by the smaller disk and cutoff. The fixed angular strip bounds for the buried chart and its fixed derivatives cost at most $e^{C N}$ before coefficient decay. For the positive open face the estimates of HE8 give the same analytic bound, with the same sector and compact margins. In particular at fixed real $u>0$ near the edge these bounds are valid for the graph after inverse substitution when the coefficients are sufficiently small on the scale $e^{-C N}$, by the cubic and contraction estimates there. This proves the angular priors used in HT for such small movements directly in the physical parameter. No analytic continuation of a smooth cutoff in its own variable has been invoked.

## HQ4. The nonlinear ball and solved block

We verify the analytic upper bound on the normalized readings. The coefficient ball of radius $cM^{-C}$ used above admits the same real pullback and holomorphic form perturbation bounds as HE7. On the real positive wall the cost of each fixed derivative of the chart remains polynomial by $d^{-1}\le\delta^{-1}$ and the polynomial number of parameters. Use the given real wall parameterization and the radial vector extension of HE7 here, without any inverse on the positive part needed for this estimate. On the negative wall use the physical graph displacement of HQ3 in the fixed base parameter. These reparametrizations need only be taken separately in the two sectors meeting at the edge, each zero to high order there. They need not give the same tangential extension off the edge. The buried cutoff, the sector cutoffs, the retuning and the frame use HN2 and HE7. In particular a bound of the form (HE.10) holds on $r<c_5\delta$ with $C^N$ and power $HN$ in place of $C^M$ and $HM$, choosing $c_5$ small. The normalized energy bounds are independent of $M$.

For an arbitrary unit dual vector of the readings at $\delta$, the rescaling of HQ1 to $r_0$ costs at most $e^{MT}$. The transformations (HW.4) give fixed-strip cylinder costs $e^{CK}$ there, also for the full even list of ordinary readings when applied locally to a symmetric solution. Their derivation in HP2 uses the two-side pencil and a triangular local Wronskian, and needs no global load for nonsymmetric data in this estimate. In (HE.11) the bound on the volume contribution before normalization is now at most
$$
                              C^N\delta^{-1-n}
$$
using the dyadic sum with $HN-1-n\ge1$ and strip cost $e^{C K}$. The same estimates apply to the cutoff and source terms as in HE7. Normalizing by $r_0^{n-1}/n$ is favorable since $r_0\le\delta$. Returning to the original normalization and multiplying by $\nu_n$ when needed costs at most another $e^{C N}$.
 Thus the normalized joint nonlinear map extends holomorphically to this coefficient ball with upper bound $e^{C N}$. As in HN and HE, these volume representations at complex arguments are extensions of the real readings of the true fields. No complex geometry is used as a physical solution.

Cauchy's bound gives norm $e^{C N}$ for the cross effect of the positive movements on the chamber difference rows. The buried chart leaves all exterior readings fixed. Thus first inverting the exterior block and then the chamber block including this cross effect gives a joint right inverse of cost $e^{C N}$. The real smooth costs and the retuning coefficients have the same exponential control. By the quantitative finite-dimensional inverse estimate of HN3 the image contains a ball of radius $e^{-C' N}$ with parameters as small as $e^{-C''N}$ for an arbitrarily large fixed $C''$ by increasing $C'$ in advance. Choose $C''$ to pay for all the analytic margins of HQ3 and HE8 and to leave fixed exponential decay in them. The same return to real legal materials applies, since the edge jets are unchanged and the movements are small in each fixed real order.

Finally $N=\lceil \eta M\log M\rceil$ and the constants just used are independent of small $\eta$. Choose $\eta$ sufficiently small to get the asserted $\zeta$ in HW1. For the high-block conclusion use the true seed coefficient bound of HE8,
$$
                           C M^C C_9^n M^{-(\sigma-1/2)n}.
$$
It pays the cost on every fixed range $\alpha M\le n\le M$ by choosing $\zeta<\alpha(\sigma-1/2)$, including the polynomial number of angular entries. Set the lower increments to zero and use the true negative readings as high increments. This completes the proof of HW.

The widened angular bandwidth meets the angular scale in HT. The unchanged low readings still obstruct its use on the entire pressure unless the low prefix is supplied by some additional means. The constants here apply to one fixed analytic signed member. Neither repetitions on shrinking analytic neighborhoods nor convergence to a legal matching pair is claimed.


# A growing list of nonlinear blocks on the same material

## HD1. Multi-scale conclusion

Use the geometry, frame, true plane, full doublet and analytic signed start of HE. As in HW it can and will be chosen with the two leading pairs close, after fixed real nonsingular normalizations, to $(1,\cos\theta)$ in $C^3$. Thus in particular
$$
                  (\omega')^2-\omega\omega''\ge c>0,
              \qquad (\omega')^2+\omega^2\ge c>0.
                                                               \tag{HD.1}
$$
Only an open condition is needed. To obtain it, F3 in U2 gives the initial normalized exterior direction with convergence in each fixed angular order by the azimuthal expansion there. U2 uses $O(b)$ starting error in each prescribed finite angular norm and the low norms of the M3 corrections can be made small by decreasing $b$ before the selection. Include the needed fixed $C^3$ direction norm in the protected orders in N5 and U9, using their local extraction continuity. Finally use SN at sufficiently high fixed grade with that finite tolerance. The leading pairs then agree after the fixed sign conversion. The inequalities follow since $\omega=-\sin\theta$ for the limiting pair and a constant invertible real change multiplies $\omega$ by its nonzero determinant. We give an actual sequence of nonlinear corrections for **each** large final grade $M$. In this result we do not require exact preservation of the low prefix. We make its movement exponentially small at a rate which suffices for HT.

**Theorem HD.** Fix $3/4<\sigma<1$ and use even $M$. There exists a fixed $\beta<1$, $\beta>\sigma$, for which the following holds. Put
$$
             J=2\lceil M^\beta/2\rceil,\quad
             K=\lceil M^\sigma\log M\rceil,\quad
             \delta=M^{-\sigma}.
$$
For every sufficiently large $M$ start with the same fixed member and use a finite succession of real changes to both faces and exact retunings. One can realize all of (i)–(iv).

(i) The final actual readings $d_n$ and $e_n$ of (HE.1) vanish in every cosine mode through $K$ on both components for their respective lists of indices in $[J,M]$. Already at each completed step they vanish throughout the part of this block reached by then. The number of successive enlargements can tend to infinity with $M$.

(ii) For a fixed $c_0>0$ put $R=c_0\delta$. At $2\le n<J$ the change from the original physical readings satisfies
$$
          R^n\|\Delta d_n\|_{L^2}
                  + R^{n+4}\|\Delta e_n\|_{L^2}
                                 \le C e^{-c J}
                                                               \tag{HD.2}
$$
where the absent tests are omitted. This low estimate uses the full angular functions.

(iii) The sum of all real movements along this sequence, in each fixed smooth order, is at most $C_a e^{-c J}$. One can preserve the analytic positive margins and obtain a fixed angular strip in the real collar on both sides as in HQ3. In a signed disk of radius $R$ the analytic cubic bound holds with a fixed constant on that angular strip. The jets of the wall through $J+6$ do not change. The frame and spectral requirements and all physical conditions of HE hold.

(iv) The resulting $M,K,R$ meet
$$
                MR^2\to0,\qquad KR\to\infty .
$$
The error of (HD.2) is below the tolerance of (HT.3) with $S=K$ for large $M$. Thus any use of the criterion of HT with this tolerance still requires the **initial** readings below $J$. The construction makes no such claim about this initial prefix.

The enlargement of one block to the next will require changing the radius by a large fixed factor. This limits how small $\beta$ can be, even though it is strictly below one, and the constants of the initial member cannot be varied without checking the estimates. The result does not select a signed analytic start paying the remaining prefix.

## HD2. Scales and uniform hypotheses for one step

We prove HD in this chapter and the following chapters HI and HV. The key point in the linear estimate is that including the second low-order term on the right side of (HJ.1) can remove the log equation altogether under (HD.1). This permits detecting grades above $J$ without first making the much smaller contour of HW1. We will still need the actual logs as readings in the exterior. Use the algebraic formulas of HE2–HE3 and the strip bounds in the proof of HW3.

Take a step with upper limit $2J\le N\le M$ and radius $d$, in the range
$$
            \delta\le d\le M^{-\sigma+\epsilon_0}
                                                               \tag{HD.3}
$$
where $\epsilon_0>0$ is fixed sufficiently small in terms of $\sigma$. We may assume $\beta\ge(1+\sigma)/2$. Write $h$ for the available larger radius.

Use these assumptions, with all constants uniform. They will be verified inductively.

1. Use the chart of HQ3 on both arms. On a fixed collar in the physical arm variable the real graphs have fixed analytic angular width with the first few real derivatives, and differ from the initial signed member by at most $e^{-c_1 J}$ in, say, order eight on that strip. Away from the edge use the same small real smooth priors on fixed charts. The global doublet and frame, its three remote controls and its spectral and inverse neighborhoods remain the ones of HE. The actual fields in a fixed collar have uniform energy bounds after small angular translation. After straightening by the real signed graphs they differ from the corresponding initial fields by $C e^{-c_1 J}$ in these energies on a smaller fixed angular strip. One can decrease $c_1>0$ by a fixed factor here and below. These energy assertions follow by the inverse estimates and the shifted form argument of HS3, using the graph charts in a fixed collar and small real changes elsewhere. For the angle translation take a smooth cutoff strictly inside the original fixed collar. The original and perturbed operators are compared in the same real flattening variables with coefficients differing by the stated exponentially small amount for all such small complex shifts. On the real problem the transported frames solve the same fixed-moment normalization. In the exterior use the truncation sphere beyond the changes, as in HE2. The particular conjugations and flattenings of HS2 satisfy the same estimates. All real smooth orders fixed before $M$ are bounded.
2. The signed graph is analytic on a disk of radius at least $C_*h$ with the same fixed angular strip and a uniform cubic bound, where $C_*$ can be a sufficiently large fixed constant. On this disk with the constant radius factor reduced by two its difference from the initial signed member satisfies the same cubic bound times $e^{-c_1 J}$. Its jet through $J+6$ is unchanged throughout the circle. We use
$$
     d/h\le\lambda,\qquad \delta\le h\le M^{-\sigma+2\epsilon_0}.
                                                               \tag{HD.4}
$$
Here $\lambda$ can be chosen sufficiently small **independently** of $M,J,N$. It will be fixed after deriving the estimates.

We record consequences used for constants below. A fixed $\gamma>0$ depending only on $\sigma$ may be chosen so that
$$
 \begin{split}
       h\sqrt M\log M&\le M^{-\gamma},\qquad
       h K\log M/\sqrt J\le M^{-\gamma},\\
       K&=o(J),\qquad h^{-1}\le M.
 \end{split}                                                     \tag{HD.5}
$$
Indeed choose $\epsilon_0<\min((\sigma-1/2)/8,1/16)$ and use $J\ge M^{(1+\sigma)/2}$. The estimates will only be used for $c_1$ bounded below by a positive constant, which can be fixed in advance.

## HD3. Uniform graded estimates at the larger radius

We state the estimates with their details because an application of HE to the current domain without new uniform bounds would not justify the enlargement.

Straighten as in HS2 in either quadrant. Compress the working $h$ by a fixed factor if necessary. The chart coefficients, including Green and pressure factors and the analytic coordinate changes, have ordinary Taylor bounds $C^{j+1} h^{-j}$ in relative degree $j$. For (HS.5) the same bound holds after taking out the radial powers in that equation. All these statements are Cauchy estimates on the stated analytic disk. For the differential operator use the scaled form in radius divided by $h$, just as in (HT.5)–(HT.6), now in the conformal chart. In particular the second-order perturbation and its first scaled derivatives are uniformly small on $r\le h$. Through relative order $J$ all these coefficients agree with those of the original fixed member and satisfy $C^{j+1}$ without the factor $h^{-j}$. This follows from the unchanged physical jets, allowing for up to two differentiations in the coefficients. Coefficient differences on the scaled disk have the additional factor $C e^{-c_1 J}$, by the assumptions and the analytic formulas for the inverse chart.

**Uniform expansion.** For analytic cylinder inputs bounded on a fixed strip by $e^{C K}$ and grades $2\le n\le N$ the normalized products of (HS.18) on the scale $d$ have, in a fixed smaller strip,
$$
 \begin{split}
      \|A_{n,i}\|&\le C^{i+1} h^{-i} e^{C K}
                                 \quad(0\le i\le 2N),\\
      \|\mathcal E_{n,\psi}\|_{L^1}
                    &\le C^N e^{C K}(C d/h)^{2N}
 \end{split}                                                     \tag{HD.6}
$$
on every fixed compact positive $t$ interval used in the interpolation. Here and below one can take fixed polynomial factors in $M$ into $e^{C K}$. For the regular field coefficients of relative index $i$ after the leading two the bound is $C^{i+1}h^{-i}M^C$ with the same polynomial convention for logs as in (HS.19). For the **difference** of the regular-field coefficients from the original ones the latter bound has the additional factor $e^{-c_1 J}$ after decreasing $c_1$.

For a proof use the scaled recurrence with radius $h$. In the singular construction up to $n+2$ use the same free constants and divided log norm as in HS3. Use $\log r$ as the variable throughout, not $\log(r/h)$. For a shift of order $j\le J$ the gain $h^j$ before derivatives is included when bounding the scaled coefficients. Each of the at most $j$ angular derivatives costs at most $CM$ on a fixed strip divided over all $O(M)$ steps. One can use the sharper $C(1+n)$ in this first construction by dividing only over $n+2$. Thus the inverse estimates of (HS.8), with these gains and $h\sqrt M\le1$, give scaled bounds $C^{i+1}e^{CK}$ at every such relative index $i$, as long as the factorial ratios over all steps are included. 
 For a shift $j>J$ the individual cost is bounded by $C^j M^C\le C_2^j$ even without using any gain from the pencil inversion. Indeed one shift involves only a fixed number of derivatives and the same fixed analytic bound in scaled radius. Thus products of these extra factors also cost at most exponential in the total increment. Endpoint estimates are as in (HS.17), with at most a fixed polynomial in $M$ harmless.

Take the singular cutoff at a small fixed fraction of $h$, off the frame and retuning patches. The residual, energy of the regular subtraction and remote adjustments are all bounded by
$$
                        M^C C^{n+1} e^{CK} h^{-n}.               \tag{HD.7}
$$
Use the scaled coefficients just estimated in (HS.9), with the analytic operator tail from radius $h$ and the polynomial cost $h^{-C}$. Then use the uniform shifted inverse in assumption 1. Changing this cutoff leaves the true singular solution unchanged as in HW4. The proof of (HS.11) now gives $M^C C^{n+1}e^{C K} s^{-n}$ on $r\asymp s$ for $s$ up to a fixed small fraction of $h$. The nonleading log factors at smaller radii cost only a polynomial in $h^{-1}$ after combining $r^{-1/A}$ with the factor $(r/h)^i$, $i\ge1$.

On circles and lines with target increment $i$ use (HS.12) with Mellin cutoff at a smaller fixed fraction of $h$. The estimate at (HS.13), **after scaling out $h^{-i}$**, is now $M^C C^{n+i+1}e^{CK}$. To verify it the derivative cost in the recurrence is $C(1+n+i)$ by dividing the available angular strip over this many units. At a visited center of real part $x$ the step cost is at most
$$
         C^j h^j\,\frac{(1+n+i)^2}{1+|x|}\qquad(j\le J).
$$
 This is the weighted-pencil estimate in HS4 for the shifted lines, also valid uniformly at large imaginary argument as in that proof. Use $j\ge2$, $h^2(1+n+i)\le C$ and the same factorial ratios over distinct centers as in (HS.13). For $j>J$ use $C^j M^C\le C_2^j$ instead, with the gain from the terminal unshifted integral for shifts past the initial half-plane. The geometric factor for that tail is obtained by taking the Mellin cutoff at a sufficiently small fixed fraction of $h$. Any extra half power from a line, the final unshifted pencil and the powers of $h^{-1}$ from fixed derivatives cost only a fixed polynomial in $M$. This proves the estimate, and the same line shift and residues as in HS4 give the coefficients and remainder.

For the regular field alone use $n=0$ and no $e^{C K}$ cost. For its difference, subtract the two Mellin equations and iterate the same estimates. The initial annular bounds for the difference have the extra $e^{-c_1 J}$ by the real translated energy assumption and the annular equation, using the same small coefficient difference and its derivatives for the $H^2$ estimate as in (HS.11). In each subsequent term either the input has that small factor or one of the coefficient differences does. This includes the commutator on the cutoff annulus and the geometric tail, by the scaled Cauchy estimates of HD3. A fixed polynomial cost in $M$ covers the choice of position of the difference. Thus the asserted difference bound holds.

Taking the product as in HS5 proves (HD.6). In the coefficient estimate use the first singular construction through $i\le n$, since all regular corrections have finite energy. For $i>n$ absorb $C^n$ into $C^i$. In the error estimate sum omitted products on the stated compact interval by a geometric series when $\lambda$ is sufficiently small. Use (HS.15) with the new line bound for both factors and Cauchy–Schwarz for the product of errors.

## HD4. The actual pressure tests on the current member

Consider the normalized rows $d^{n-1}/n$ times the ordinary readings in the chamber, or times the exterior divided readings $e_n/\nu_n$, for the specified grades in $J\le n\le N$. Use the fixed sign and scalar normalizations of HW3. The formula for $\nu_n$ and the unit triangular transformations still hold because the local low jets used to derive them have not changed. If $\psi^0$ is a dual vector of norm one using the cosine frequencies through $K$, extend by zero to grades below $J$. Use HP2–HP3 or HE3 with normalization radius $d$ to obtain $\psi$ on the full appropriate list through $N$. With the angular $L^2$ strip norm of HW3 one has
$$
 \begin{split}
       \|\psi\|_{\ell^2\|\cdot\|_a}&\le C e^{K a},\\
       \|\psi-\psi^0\|_{\ell^2\|\cdot\|_a}
                  &\le C e^{K a} M^{-\gamma_1}
 \end{split}                                                     \tag{HD.8}
$$
on $0\le a\le a_0$ for some fixed $a_0,\gamma_1>0$. In addition the portion of $\psi$ at $n<J/2$ is bounded by $e^{-c_2 J}$ even on a fixed smaller strip.

Indeed repeat the symbolic calculation of (HW.2) for a descending step from $n$ to $l$, $\Delta=n-l$. Use the strip loss $c\Delta/((n+K)\log M)$ with a fixed sufficiently small $c$. At $\Delta\le J/2$ every chart coefficient involved is one of the original ones, since even for the log reading only $\Delta+4$ degrees are needed. Including normalization, the step costs
$$
               (C d (n+K)\log M/\sqrt n)^\Delta .
$$

For $\Delta>J/2$ the normalized bound is
$$
                            (C d/h)^\Delta .
$$
To check it, $n\ge J/2$ and $h(n+K)\log M/\sqrt n\le C$ by (HD.5). Use the proof of (HP.3) in scaled degrees, including $h^j$ for shifts of size $j\le J$ and the bound $C^j M^C\le C_2^j$ for any individual larger shift just as in HD3. This works for the regular and singular recurrences, analytic pressure factors and the cylinder pairing. The coordinate change to the physical ray uses a factor $1+O(h^2)$ after removing its linear term on the scaled disk. Powers up to $M+4$ are bounded there since $M h^2\le1$. Its log substitutions obey the same bounds by the divided polynomial norm. Thus coefficients from a change of parameter cost at most $C^{j+1} h^{-j}$ in ordinary degree, with the convention on logs of HD3. The symbol adjoint uses the remaining strip loss as in HP2, with derivative order at most $\Delta+4$ for the first transformation of the exterior rows. The extra four units here cost at most $C M^C$ besides an absolute constant by $h^{-1}\le M$ and are absorbed in $C^\Delta$. No log saving from HW2 is required at these larger shifts.

For a complete path from initial grade $p\ge J$, short steps may have $n<J/2$ later on. Their costs, up to $C^\Delta$ factors, are bounded by
$$
               M^{-\gamma\Delta}\max(1,J/n)^{\Delta/2}
$$
by (HD.5). The product of the last factors over all such steps is at most exponential in the **total** drop $D$, since for each step one may replace $\Delta\log\max(1,J/n)$ by the integral of $\log^+(J/x)$ on $(l,n)$.
 The intervals are disjoint, and the integral over the last $D$ units below $p$ is at most $D$ by $p\ge J$. As in HW3, the strip losses fit in a fixed strip and cost no more than $e^{C D}$ on the initial Fourier input in addition to $e^{K a}$. After counting all paths and summing in $\ell^2$, the part with a large step costs $e^{-c_2 J}$ on a fixed strip by taking $\lambda$ sufficiently small and using $K=o(J)$. The same holds for every path reaching an index below $J/2$. Paths with no large step and positive total drop cost at most $C M^{-2\gamma}e^{K a}$ since the first drop is at least two. This proves (HD.8).

For later use the same proof gives a crude upper bound $e^{C N}$ on a fixed strip if an input list includes **all** grades below $J$. Indeed then the integral estimate in the last argument can be replaced by the bound $J$ for the entire integral. This uses the same analyticity of the angular inputs. None of these transformations uses the infinite list of pressure tests on a fixed angular space.


# Uniform separation on the active annulus

## HI1. Finite density and removal of its upper tail

Continue HD. Use the actual chamber or exterior cylinder list after (HD.8) and the finite expression of (HS.18) through $2N$, at the scale $d$ of (HD.3). Denote its sum over $n$ by $F(t,\theta)$. We claim a uniform separation
$$
          \|F(e^{iv},\theta)\|_{L^2([0,2\pi(I+4)]\times S^1)}
                                           \ge M^{-20}
                                                               \tag{HI.1}
$$
for some fixed $I$, independent of the choice of small $\lambda$ below a fixed threshold.

We first discard the indices $n<J/2$. They contribute $O(e^{-cJ})$ on these circles by the last assertion of (HD.8), the proof of (HD.6) linear in the strip input, and $Cd/h<1/2$. All polynomial factors are harmless since $K=o(J)$. For $n\ge J/2$ and $i\ge J/4$ relative order the estimate (HD.6) gives the same exponentially small bound on summing this part on the contour. For $i<J/4$ and $n\ge J/2$ the singular coefficient and Jacobian are exactly the ones computed with the initial graph jets using the **current** $\psi_n$, since $i\le n$. In particular the global correction to the test contributes nothing here. Replace the regular factor by the initial one at these indices. The error is again exponentially small, by the regular difference estimate of HD3 and its proof for the product, with $K=o(J)$. This replacement is useful because the current chamber field need not have zero grade-four sine.

We give the remaining tail estimate on real $\theta$. For $i<J/4$ the product just retained has bound
$$
 \|A_{n,i}\| \le M^{C_0} C^{i+1}
                \big(\sqrt M+K/\sqrt J\big)^i
                                                               \tag{HI.2}
$$
in the log polynomial norm, with the real angular $L^2$ norm.
 Here and in HI2 the notation $A$ at the retained orders refers to the initial regular field with the current test. To prove (HI.2) take the angular strip width $c(i+1)/(K+n)$ in the singular recurrence with $c$ sufficiently small. The initial bound of (HD.8) costs at most $M^C e^{C i}$ in supremum on half this strip. The derivative cost over the steps through $i$ is $C(K+n)$ apiece. The singular value and ray estimates of (HS.8), (HS.17) now use the factor $C(K+n)/\sqrt n$ per degree, as in HW4, with $n\ge J/2$. The regular factor is the original one, bounded by $C^{i+1}(1+i)^{i/2}$. This gives (HI.2) with an absolute power $C_0$ independent of $I$.

By (HD.5) the total on $I<i<J/4$ is at most $M^{-50}$ on the fixed number of turns by choosing $I$ sufficiently large. Use the divided polynomial norm as in HW4 and increase $M$ depending on this $I$. Thus up to error $O(M^{-50})$ the contour uses only $n\ge J/2,\ 0\le i\le I$. All constants in this argument apply to the two lists, with the fixed exterior factor removed.

## HI2. The two phases

For this retained part use $P_n,B_n,\rho_n,D_n,X_n,Y_n$ of HJ1 with $c$ from the initial member. In this paragraph write $D_n$ only for the frequency weight of (HJ.1). The estimate (HJ.2) holds by (HD.8). In particular (HJ.3)–(HJ.4) and the **first** estimate of (HJ.5) hold without change at the fixed orders $i\le I$, including all log coefficients used for interpolation. In invoking the latter proof no use of the extra log saving in its second estimate is necessary. 

If (HI.1) fails use (HJ.8) with $d$ replacing $r_0$, for the retained terms only. Put
$$
        \epsilon=d^2(\sqrt M+2 K^2/J)\le C M^{-2\gamma}
$$
by (HD.5). This bounds $d^2\rho_n$ on all retained grades. In the combined norm of HJ3 we have
$$
 \begin{split}
     \|P\|&\le C_I d^2 Y+M^{-18},\\
     \|\rho_n P_n\|_{\ell^2 L^2}+\|B\|
                      &\le C_I\epsilon Y+M^{-14}.
 \end{split}                                                     \tag{HI.3}
$$
Here $\|P\|,\|B\|,Y$ denote the combined norms, with all grades outside the retained list set to zero. Indeed in (HJ.8) for the ordinary term at $k=n$ the first term is $2P_n$, and those of order $i\ge2$ have combined bound $C_I d^2 Y+O_I(e^{-\tau K/2})$ by the first estimate of (HJ.5). For the chamber use $k=n-3$. The relative-one term is zero, the order three term is $d^3(\sqrt2 B_n+b_n P_n)$, and later terms start at five. Divide by $d^3$ and use the same estimate, now with bound $C_I\epsilon Y+O_I(e^{-\tau K/2})$. For the exterior use $k=n-2$ with the first term $d^2 B_n$ and the next at order six or later. These calculations use only grades at least $J/2$, so there is no issue with the low endpoint identities. The losses on the coefficient errors of (HJ.8) are bounded by $M^3$ since $d^{-1}\le M$.

The essential improvement is coercivity at every retained grade. For $a=(n+2)/6$, integration by parts on the circle gives the identity
$$
 \begin{split}
  \|\omega v'+a\omega'v\|^2
       &=\|\omega v'\|^2+(a^2-2a)\|\omega'v\|^2\\
       &\quad+a\int ((\omega')^2-\omega\omega'') |v|^2\,d\theta .
 \end{split}
$$
Since $a\to\infty$ uniformly and (HD.1) holds, this and the first-order identity of HS6 yield
$$
             X_n\le C(\|B_n\|+\rho_n\|P_n\|)+C e^{-\tau K}.
$$
The parallel contribution to $B_n$ uses only (HJ.2). By (HI.3) we conclude $Y\le C_I\epsilon Y+M^{-13}$. Thus the whole real cylinder vector tends to zero, since the retained $\ell^2 L^2$ norm is at most $C\sqrt M Y$ and the omitted portion is exponentially small. This contradicts (HD.8) and proves (HI.1).

The use of (HD.1) here avoids paying an extra factor $n$ in $n d^2\rho_n$ as in the general log subtraction. Only $d^2\rho_n$ is needed. This is why the contour can stay at the active radius despite $K d$ tending to infinity.

## HI3. Real controls and their true cost

The following constants are independent of $\lambda$ once $\lambda$ is sufficiently small. All estimates of the form $e^{C N}$ on any fixed sector, rectangle or real interval are to be understood with base fixed **before** the final small choice of $\lambda$.

Use the profile spaces of HE5 and HS7 at radius $d$ with $M$ in their definitions replaced by $N$. For the buried chart use the cutoff polynomials in the scaled physical $p/d$ as in HQ2. For the positive chart use (HE.7) with argument $\xi/d$, degrees $L_1N$ and exponent $H N$. Use the smooth extension to the negative side in physical $u$ of HQ3. With these choices the power of vanishing exceeds $N+6$. The signed graph agrees with the current jets through those orders for every real movement in this chart. In particular the linear conversion (HD.8) applies to the cylinder formula for the actual shape derivative, as in HE7. Changes on the buried chart do not act on the exterior readings.

Consider any fixed rectangle in $z=\log t$ enclosing the contour in (HI.1) and the real intervals of HS7 and HE6 with room for their analytic substitutions. By (HD.6) the finite density has upper bound $e^{C N}$ on it and a fixed smaller angular strip. Indeed $C(d/h)e^{\Re z}<1/2$ by taking $\lambda$ sufficiently small. The log norm and $t^{-n}$ have acceptable costs since $K=o(J)$, $\log M=o(J)$ and $N\ge2J$. The same two-constants argument as in HS7 therefore gives lower bound $e^{-C_I N}$ on a fixed sufficiently small real interval about one in the combined $L^2$ norm. For the real changes of parameter use the initial identities $p=s+O(s^4)$, $\xi=s+O(s^3)$ on the working disk with uniform constants, and the speed multiplier and Jacobian of HE6. These are bounded on the stated larger approximation disks, and bounded away from zero on the real ones.

The exact remainder on the real compact intervals in the interpolation has $L^1$ norm at most $e^{-C' N}$ for any fixed desired $C'$, by (HD.6) and a final sufficiently small $\lambda$. For the buried controls HS7 now gives a transpose lower bound $e^{-C N}$ by taking the two polynomial degrees $L N$ with $L$ sufficiently large. In detail the uniform approximation error is $e^{C N-c L N}$, the coefficient cost at most $e^{C(1+L)N}$, and the cutoff test integral is bounded below by the square of the real lower bound up to these errors and the remainder times $e^{C N}$.

For the positive controls the correction factor in HE6 has angular algebra error $O(L_1 N d^2)=o(1)$ by (HD.5). The near-interval approximation and coefficient bounds are the same as in (HE.8) except that the last error can now be made $e^{-C' N}$ with $C'$ sufficiently large. On the complement the analogue of (HE.9) is uniform. To verify it the singular terms on their support cost
$$
                            e^{C N(1+|\log t|)}
$$
after normalization, by the proof of (HD.7) and the scaled estimates inside that cutoff, with $s/d$ comparable to $t=\xi/d$. For the actual regular correction the normal derivative in $L^2$ of the full face costs at most (HD.7) with increased constant by the uniform $H^2$ estimate of FC2 as in HE6. After multiplying by $d^{n-1}$ this is at most $e^{C N}$. The base pressure on the full face has bounded $L^2$ norm by FC2 and the fixed real smooth charts elsewhere. This alone suffices by Cauchy–Schwarz for the product of the regular correction with that pressure. It also suffices for the singular terms, using their displayed growth with the fixed extra powers of $d^{-1},t^{-1}$ from the expression in physical surface measure absorbed there. Thus outside $J_1$ the contribution costs at most
$$
                  \exp[C_5(1+L_1)N-c_5 H N]
$$
for $H\ge C_6(1+L_1)$. Use a fixed fraction of the decay of $w^{H N}$ off $J_1$ to absorb all the $|\log t|$ growth.

Choose $H=B_0 L_1$ as in HE6, then the smaller real interval for the lower bound sufficiently short, $L_1$ sufficiently large, and finally $\lambda$ sufficiently small. These choices give a real right inverse of cost at most $e^{C N}$ by (HE.8)–(HE.9) with the error bounds just checked. This includes the coefficient cost and uses the exact full positive variation. The two-face and sign constants and $\nu_n$ can be undone with the same type of bound.

## HI4. Uniform nonlinear control

On the actual coupled graph chart just used the row vector, with the stated normalization $d^{n-1}/n$, is holomorphic on the complex coefficient ball of radius $c M^{-C}$ and bounded by $e^{C N}$. We give details of uniformity and the extra estimate that will be used for the next block.

As in HQ3 the formula on the signed negative side at fixed physical $u$ uses only a disk $|u|\le c d$ and costs $C^N\|\mathbf t\| (|u|/d)^{H N}$ there, where $\mathbf t$ is the parameter vector. It vanishes off the slightly larger cutoff in that arm. The estimate follows from the same analytic inverse by contraction since $d\ll h$ and the input signed germ is uniformly cubic on its larger disk. The deformation on the positive face is given at the actual current $X$ and transverse vector.
 The simultaneous real chart has polynomial smooth costs at every fixed order, including the cutoff terms on the negative side. The real fields of the perturbed exterior and retuned chamber extend holomorphically in these coefficients as pulled-back energy solutions, with bounded energy on the indicated ball. This is the uniform application of HE7, since the actual real maps on the positive face use a polynomial number of real bounded basis functions with polynomial costs through the needed derivatives, and the two-sector extensions there again lose only a first power of the inverse radius on terms vanishing through degree $HN-1$. Both true outgoing loads and the current frame normalization are used.

For each row test use (HD.8) for the conversion to the cylinders on the current chart. The finite conversions for the pulled-back fields are valid on the real ball since the chart is the identity to the required orders and every perturbed wall has the same jets through $N+6$. As in (HE.11) pair the weak form on an inner disk of radius $c d$ with the raw singular terms and cut off there. The effective additional norm for the perturbation term is at most
$$
                        C^N d^{-1-n}.
$$
Indeed the perturbation has bound $C^N d^{-1}(r/d)^{H N-1}$ and we use the singular annular bound in the proof of (HD.7), now also valid on $r<c d$. The dyadic sum converges geometrically with a uniform gap, and $K=o(N)$. The commutator of the outer cutoff costs at most $M^C C^N d^{-n}$, and the residual is bounded by (HD.7). The inner boundary terms vanish as in HE7 and the volume expression supplies the holomorphic extension of the real readings. Normalization gives the asserted $e^{C N}$ estimate. The same calculation applies to all ordinary exterior pressure coefficients in the $d_n$ rows before taking the difference. The possibly nonsymmetric test needed for this upper bound uses only the local pencil argument of HP2.

Thus the cross action of the positive controls on the chamber difference rows has derivative bounded by $e^{C N}$. Apply the two real inverses of HI3 successively, the exterior first and the buried one second. This gives a joint right inverse costing at most $e^{C N}$.
 By the quantitative inverse argument of HN3, for each sufficiently large fixed $L_*>0$ the image of the normalized increments contains the ball
$$
                \|b\|_{\ell^2}\le e^{-C_*'N}
                                                               \tag{HI.4}
$$
with movements of size at most $e^{-L_* N}$ in the analytic and real norms specified next. Here $C_*'$ depends on $L_*$, but neither constant requires a positive lower bound on $d/h$.

On a uniform small sector of half-angle greater than $\pi/2$ and on the signed disk $|u|<c_3d$ the graph change divided by $u^3$ has a bound $e^{-L_*N}$ in a fixed angular strip. On the whole real collar on both sides the first eight derivatives of the change obey this bound in a fixed angular strip, and on fixed compact real analytic positive patches the analytic change has the same bound. In fixed real order $a$ one has $C_a e^{-L_* N}$. There is also the corresponding estimate for the retuning and for the change of the fields in translated energy on a smaller strip. These follow by paying the exponential chart costs of HE8 and HQ3, which are now at most $e^{C N}$ times fixed polynomial factors in $M$, and by taking the coefficient decay large enough in HN3.

We specify how these neighborhoods can remain fixed without repeated losses on successive steps. Use $X$ as graph parameter on the exposed collar for the positive changes. Every multiplication leaves $X$ and the real angle unchanged. Write $\xi=\sqrt2 X$. Choose once a smaller positive sector in $\xi$ still of half-angle greater than $\pi/2$ and a fixed angular strip available on the initial signed member. At every step the current transverse radius is near one there and the complex squared denominator in (HE.7) is bounded away from zero. The estimate of HE8 uses $|1+\xi/d|\ge c(1+|\xi|/d)$ on this fixed sector. It bounds the change in height at fixed $\xi$, divided by $\xi^3$, by $e^{C N}$ times the coefficient size. Thus these changes can be summed on the initial smaller sector without reparametrizing between steps.
 Convert to $u$ using a single fixed smaller sector and strip when needed. In the signed disk this same conversion can be used afresh from the positive formula at each step. The disk used for the negative analytic extension then has radius a fixed multiple of $d$, independent of the number of steps. On the rest of the buried collar add the analytic-extension difference and the compact buried profile at fixed physical $u$. The raw differences are bounded on the initial smaller angular strip, using the implicit inverse with $\theta$ as a parameter, not changing its argument. Thus passage to fixed-order derivative bounds there or to shifted energies uses smaller strips only when estimating the sum. On positive compact subpatches away from the edge retain the initial analytic surface coordinates and control the compositions of the multiplications, using uniform nonvanishing of the denominators and $\Re X>0$ on smaller initial complex patches. These estimates require only that the sum of the stated small increments stay below fixed margins. They do not require a common disk in $u$ of radius independent of the grade.

If a subsequent step uses $h_{\rm next}=c_4 d$, choose $c_4>0$ sufficiently small that the signed disk just obtained contains $|u|\le C_* h_{\rm next}$. Take $c_4$ small enough also for (HD.4) and for all the disk constants required for the analytic charts. On this next disk and at any smaller admissible scale the hypotheses of HD2 on smallness relative to the initial member follow by summing the changes from it. The uniform spectral and physical conditions remain available by the same arguments as in HE8. This proves the uniform nonlinear assertions.


# Successive enlargement of the paid grades

## HV1. Choosing the constants and the actual sequence

This finishes the proof of HD. Enforce a fixed sufficiently large $L_*$ in HI4 so the sums of physical changes, translated energies and analytic changes obey the smallness requirements in HD2 with room, for example taking the latter rate $c_1=1$ in the first bounds of HD2. Fixed losses in that exponent in subsequent estimates are harmless. Use the resulting constants $C_*'$ of (HI.4) and $c_4$ at the end of HI4.

On a member satisfying HD2 the actual pressure readings obey
$$
     h^n\|d_n\|_{L^2}
                   + h^{n+4}\|e_n\|_{L^2}\le M^C C_5^n
                          \qquad(2\le n\le M)
                                                               \tag{HV.1}
$$
where absent tests are always omitted. This estimate applies also beyond the active upper index $N$. Indeed the regular-field part of the proof of (HD.6) uses just $i\le 2M+6$ and $h\sqrt M\le1$ together with the uniform jets and analytic bounds. No prior equality of regular readings is used. Convert the pressure derivative into the physical ray variable by the scaled analytic multiplication and substitution as in HD4. A fixed dimensional factor and extra fixed powers of $h^{-1}$ are polynomial in $M$, and extraction of an ordinary or first log coefficient is bounded in the polynomial norm. This gives (HV.1).

Choose a large positive integer $A$ so that $\lambda_0=2^{-A}/c_4$ is below all the permitted upper bounds on $\lambda$ above, and also so small that
$$
                C_5\lambda_0\le e^{-4(C_*'+1)} .
                                                               \tag{HV.2}
$$
There is no dependence of $C_*',c_4,C_5$ on a lower bound for $\lambda_0$, since the current member is estimated on its larger $h$ disk and the active small disk in HI4 is taken in units of $d$. Now choose a fixed $\beta\in((1+\sigma)/2,1)$ with $A(1-\beta)<\epsilon_0/2$.

For $J$ as in HD1 and all large $M$ put
$$
 \begin{split}
    L&=\lceil\log_2(M/(2J))\rceil,\qquad
                  N_i=\min(2^{i+1}J,M),\\
    d_i&=\delta\,2^{A(L-i)},\qquad
                  h_i=c_4\,2^A d_i,\qquad 0\le i\le L .
 \end{split}                                                     \tag{HV.3}
$$
Thus $N_0=2J$, $N_L=M$, $N_i\le 2N_{i-1}$ and $d_L=\delta$. The number of actual enlargements grows since $\beta<1$. In (HV.3), $2^L\le M/J$, so (HD.3)–(HD.4) hold, taking $M$ sufficiently large after all the fixed choices. The initial signed member satisfies the priors at $h_0$, since this radius tends to zero.

At step $i$ request zero increment on the already attained readings and the negatives of the current true readings on the added ones. At $i=0$ take all grades from $J$ through $2J$ as new. In every case the new indices satisfy $n\ge N_i/2$. Therefore by (HV.1) and $d_i/h_i=\lambda_0$ the Euclidean norm of these data, normalized by $d_i^{n-1}/n$ at the current step, is at most
$$
                 M^{C}(C_5\lambda_0)^{N_i/2}
                                  \le e^{-C_*'N_i}.
$$
The angular entries are the actual $K+1$ real cosine modes on each component. The possible additional $h_i^{-4}$ in the exterior log rows and the factor $d_i^{-1}$ cost only a fixed polynomial in $M$. The zero entries on earlier attained grades are exact by induction, including after all spectral adjustments.

Apply (HI.4) to obtain the new true simultaneous zero readings throughout $J\le n\le N_i$. The chamber remains the full retuned doublet with the same interior moments. The original incident plane is used on the moved exterior at every step.
 The movement has the real and analytic costs of HI4. In particular before step $i+1$ the new signed disk suffices for $h_{i+1}=c_4 d_i$. The original jet through order $J+6$ is unchanged since each movement has vanishing order above $N_i+6$. The remaining assumptions of HD2 follow from the choice of $L_*$ and the uniform bounds at the end of HI4. Indeed the sum of the costs at every partial stage is at most $C e^{-2L_* J}$, since all the $N_i$ are distinct integers at least $2J$. This also controls the sums in fixed real orders by inserting the constants $C_a$. The open positive face, signed graph, separation off a collar and near the transverse crossing, and all of the material and spectral conditions are controlled as in HE8 on the **same** member throughout this finite succession. In particular passing to a different seed between two enlargements is unnecessary.

## HV2. Movement of the earlier readings

After the last step use $h_f=c_4\delta$ in the regular-field estimates, which still satisfy the upper bounds of (HD.5) and $h_f^{-1}\le M$ for large $M$. The lower bound $h\ge\delta$ of HD2 was only used there to absorb fixed powers of $h^{-1}$ in polynomial costs. Subtract the expansions from the initial ones on that same scale. As in HD3 for regular differences, the analytic chart difference on the working disk and the energy difference on the translated collar give the additional factor $e^{-c_6 J}$ in (HV.1) for these differences, with some $c_6>0$. More explicitly for $2\le n<J$ the finite pressure and coordinate multipliers are unchanged because the physical wall jets through $J+6$ coincide. The differentiated field coefficients at the needed orders have the difference estimate of HD3, and the same substitution used in (HV.1) gives
$$
       h_f^n\|\Delta d_n\|_2+h_f^{n+4}\|\Delta e_n\|_2
                                      \le M^C C_7^n e^{-c_6 J}.
$$
 Choose $R=c_0\delta$ with $c_0$ sufficiently small for all the stated signed-disk bounds and $C_7 R/h_f\le1/2$. This proves (HD.2). Finally $MR^2=c_0^2 M^{1-2\sigma}\to0$, $K R\sim c_0\log M\to\infty$ and $K=o(J)$. Thus (HT.3) with $S=K$ tolerates the movement in (HD.2) with room. This finishes HD.

## HV3. The remaining prefix

The small earlier discrepancy in (HD.2) is a **change** of readings. If the fixed initial exterior has a nonzero entry $e_n$ at a fixed low index, then that entry still fails for these final members for large $M$, since $R^{-n-4}e^{-cJ}\to0$ at every fixed index. Extending to the whole prefix would require more than iterating (HV.3) without a cost check. The first radius is bounded below by a constant multiple of
$$
                     M^{-\sigma}(M/J)^A ,
$$
so taking $J$ fixed in this sequence eventually violates even the available physical collar. Also, obtaining some analytic solution of the finite equations below a large $J$ by SN and using it as a new initial member requires a lower estimate on its analytic radius and control of the other constants **as functions of $J$**. Neither follows from the individual finite-grade existence assertion. The remaining gap is precisely a simultaneous family paying that initial range at the scale of (HT.3) and retaining the needed uniform priors, or a different mechanism to avoid this requirement. The nonlinear enlargement alone does not give a vanishing Robin error.


# The first paid grade below the reciprocal signed radius

## HX1. The refinement

There is a useful improvement of HD when $\sigma$ is chosen near one. In HD the first grade $J$ is greater than the angular frequency cutoff. We now take $J$ much smaller and obtain
$$
                         JR\longrightarrow 0,\qquad
                         KR\longrightarrow\infty .
                                                               \tag{HX.1}
$$
In particular this enlarged block starts below the reciprocal signed radius of the final construction.

**Theorem HX.** On the same fixed signed analytic member as HD, there are constants $7/8<\sigma_*<1$ and $C_0>0$ with the following property. Fix $\sigma_*<\sigma<1$. For $M$ even going to infinity take any sequence $l_M\to\infty$ with $l_M=o(\log M)$. Use
$$
   \delta=M^{-\sigma},\qquad
   K=\lceil M^\sigma l_M\rceil,\qquad
   J=2\left\lceil\frac{C_0 K}{2\log M}\right\rceil .
                                                               \tag{HX.2}
$$
Conclusions (i)–(iv) of HD hold with these choices and (HX.1), with the following strengthening. The movement bound (HD.2) and the real movement estimates in (iii) hold with $e^{-3K}$ in place of $e^{-cJ}$. The same analytic margins and physical conditions hold.

There are two changes to the proof. Start at an upper grade of order $K$, paying its whole inverse with the unusually small initial high coefficients on the fixed signed member. For the next steps the preceding achieved upper grade supplies the cost again. Separate the angular estimate on the contour from the angular estimate for real interpolation. The latter needs a fixed strip, while the former can be computed on a strip of width comparable to $J/K$. This is how to avoid an $e^{C K}$ loss in estimating a contour tail beginning at grade comparable to $J$.

## HX2. Uniformity with the smaller $J$

For now allow $\sigma\ge 7/8$, $\sigma<1$, $C_0\ge1$, $M^{7/8}\le K\le M$, $2K\le N\le M$, $M^{3/4}\le J<K$, $K/J\le\log M$ and $K\le2M^\sigma\log M$. These hold eventually in (HX.2). Use (HD.3)–(HD.4) with fixed sufficiently small $\epsilon_0$, say $1/64$. Replace (HD.5) by the uniform bounds
$$
 h\sqrt M\,\log^5 M+h K\log^5 M/\sqrt J\le M^{-\gamma},
       \qquad h^{-1}\le M,\qquad K\le N/2
                                                               \tag{HX.3}
$$
with an absolute $\gamma>0$. They follow immediately from $h\le M^{-\sigma+2\epsilon_0}$, $K\le2M^\sigma\log M$ and $J\ge M^{3/4}$. As in HD2 suppose the previous movements have left the stipulated jets fixed, and now require the smallness bounds relative to the initial member there with rate $e^{-20K}$. These stronger priors will be preserved. All constants in the step estimates below can be taken independently of $\sigma,C_0,l_M$ in these ranges.

On a fixed strip all estimates (HD.6)–(HD.7) and the regular difference estimate in HD3 still hold by their proofs, using the new bounds (HX.3). Large shifts $j>J$ still absorb every fixed polynomial in $M$ in $C^j$. For regular differences we can take the additional factor $e^{-10K}$ by allowing fixed polynomial losses relative to the priors, or $e^{-L K}$ for a larger fixed $L$ on imposing the corresponding stronger priors. The proof of (HD.8) up to and including the relative error bound still holds on $0\le a\le a_0$. Indeed counting the factors $e^{K a}$ separately, the excess strip width on a path of total drop $D$ costs at most $e^{C D}$ exactly as in HD4.
 In particular for $n<J/2$ the estimate on the omitted portion there becomes
$$
              \|\{\psi_n\}_{n<J/2}\|_{\ell^2\|\cdot\|_a}
                              \le C e^{K a-c_2 J}.
                                                               \tag{HX.4}
$$
This is small at the real angle, but need not be small on a fixed strip.

## HX3. Narrow-strip calculation on the contour

Use the same cylinders, including their **global** corrections, on a strip of width
$$
                         a_s=\epsilon\,J/K
$$
with a sufficiently small fixed $\epsilon>0$. Use fixed fractions of this width in the successive subcalculations. The analogues of (HD.6)–(HD.7) for an individual input bounded by $B$ in analytic angular $L^2$ norm at that width have $M^{C} B$ in place of $e^{C K}$. Here $C$ is a fixed power. In particular
$$
        \|A_{n,i}\|\le M^C B\,C_6^{i+1} h^{-i}
                        \quad(0\le i\le 2N)
                                                               \tag{HX.5}
$$
at real angles. The inputs already include the conversion (HD.8).

To check this refinement, passing to a supremum on a smaller fraction of the strip costs $C/a_s\le C\log M$. At a target increment $i$ the angular cost per derivative in the recurrences of HD3 is now at most $C(1+n+i)\log M$. In the singular construction take $i\le n+2$, with the same bound. Thus each small step of size $j\le J$ in the scaled Mellin estimate costs at most
$$
                  C^j h^j\log^2 M\, (1+n+i)^2/(1+|x|).
$$
The corresponding step for singular coefficients uses the same estimate with $1+n$ in place of $1+n+i$. Since $j\ge2$, (HX.3) pays the extra factor $\log^2 M$ and leaves the unchanged factorial ratios.
 Larger steps again absorb a fixed polynomial. The new proof of (HD.7) uses the same bounded physical inverse with small complex angular shifts, since this auxiliary inversion does not require a positive lower bound on the shift. Leaving a smaller fraction of the narrowed width for the fixed angular derivatives in the annular estimates costs only fixed powers of $\log M$. The constants in the geometric excess tail of (HS.12) depend on coefficient bounds on the original strip. This proves (HX.5) and the indicated input dependence, by taking $M$ sufficiently large for the chosen $\epsilon$. In (HX.5) the cost $C_6^n$ of the regular correction to the test still only enters when $i>n$.

Choose $\epsilon<c_2/4$ in (HX.4), using $c_2$ for the largest initially admissible $\lambda$. Reducing $\lambda$ later retains this choice. By (HX.4)–(HX.5) the small grades discarded in HI1 now cost $O(e^{-cJ})$ on the fixed turns. For the part $i\ge J/4$ use $B\le C e^{\epsilon J}$ from (HD.8) and choose $C_6\lambda$ small so the geometric tail gives the same conclusion. At $i<J/4,\ n\ge J/2$ replace the current regular factor by the original one as before. The estimate for this replacement uses the regular difference factor $e^{-10K}$ and $B\le C e^{\epsilon J}$ on the singular side. Thus the total error is exponentially small. For (HI.2) one can now directly use (HD.8) on the width $c(i+1)/(K+n)$, available for every indicated $i,n$. Its proof gives exactly the same bound and (HX.3) supplies the decay on the tail $i>I$.

The estimates for the fixed low indices of the contour computation use (HJ.2), which holds with the same $K$ by the original **fixed-strip** version of (HD.8). In particular we do not shorten the strip when discarding the Fourier tail in that estimate. The coercive identity in HI2 and its proof of (HI.1) apply verbatim, with all retained $n\ge J/2$ going to infinity.

For real interpolation and nonlinear estimates use the **fixed** strips of (HD.6)–(HD.8). The costs $e^{CK}$ fit into $e^{C' N}$ because $2K\le N$. All constants in HI3–HI4 are therefore uniform. In particular the exact density error $C^N e^{C K}(C d/h)^{2N}$ is at most $e^{-C' N}$ at an arbitrarily large fixed $C'$ by decreasing $\lambda$. The polynomial controls and exterior angular algebra still have $N d^2=o(1)$ by (HX.3). The full exterior retesting, spectral retuning and joint nonlinear system of (HI.4) still apply, with the same support and analytic assertions.

## HX4. Paying the first block

Choose the rate $L_*$ of physical changes in HI4 large enough for the priors of HX2, say larger than $40$ after the analytic costs and the fixed derivative losses have been paid. Fix the resulting constants $C_*',c_4,C_5$ as in HV1. Choose $A$ by the same rule as (HV.2), independently of $\sigma$ and $C_0$. Finally take
$$
           7/8<\sigma_*<1,\qquad A(1-\sigma_*)<\epsilon_0/2.
$$
The initial member is independent of this choice.

Replace only the list of upper grades and the count in (HV.3) by
$$
                 L=\lceil\log_2(M/(2K))\rceil,\qquad
                 N_i=\min(2^{i+1}K,M).
$$
Thus $d_i=\delta 2^{A(L-i)}$ and $h_i=c_4 2^A d_i$. The required scale bounds follow from $2^L\le M/K$ and the choice of $\sigma_*$. As $K=o(M)$ the number of enlargements still tends to infinity.

At the first step prescribe every grade $J\le n\le N_0=2K$ on the indicated lists. The bound (HV.1) alone is insufficient here since $J=o(N_0)$. Use the fixed initial signed member instead, for which the regular coefficient estimate at the end of HE8 gives on its **unscaled** readings
$$
                   \|d_n\|_2+\|e_n\|_2
                                 \le C^n n^{n/2+C}
                                     \qquad(n\ge J).
$$
This follows from (HS.16) at index zero with the same analytic pressure and variable changes as in HE8 and the fixed four-grade offset for a log. Since $d_0\sqrt M\le M^{-1/4}$ for the scales above, the norm of the entire normalized target is bounded for sufficiently large $M$ by
$$
                       M^C M^{-J/5}.
$$
Choose the fixed $C_0$ in (HX.2) so large that this is at most $e^{-2 C_*' K}$. This is permissible because all preceding constants were uniform in the ranges of HX2. It supplies (HI.4) with $N=N_0$.

From the next step onward every newly requested index satisfies $n\ge N_i/2$. All the earlier achieved readings use exact zero increments. Thus (HV.1)–(HV.2) again give the entire right side of (HI.4) at each step. The sums of changes are at most $C e^{-2L_* K}$ in the asserted norms, enough for the inductive priors. The signed radius of the final step is a fixed multiple of $\delta$ and the comparison on the earlier grades in HV2 uses the regular difference estimate of HX2, hence (HD.2) with $e^{-3K}$. All these steps use the actual prior material and its two current fields. This proves HX.

The lower bound on $C_0$ comes from the whole inverse cost at the first enlargement. Nothing here supplies the tests at $n<J$ if they were absent on the initial geometry. For a fixed nonmatching signed member this restriction is essential.


# Simultaneous exact retention of the earlier pressure tests

## HY1. A graded angular cutoff

In HX one can retain exactly, including in the nonlinear corrections, almost the whole earlier projected list. The only discarded frequencies are at the low end of the **radial** grades and high end of the angular indices.

**Theorem HY.** Fix $0<\tau<1/16$. For $\sigma$ sufficiently close to one, depending on $\tau$ and the member, the conclusions of HX hold with the following additional condition at every completed step. Put
$$
             B=M^{\sigma-\tau},\qquad
             K_n=\min(K,\lfloor B\sqrt n\rfloor).
                                                               \tag{HY.1}
$$
At every earlier grade $2\le n<J$, all the readings of (HE.1) in angular modes through $K_n$ are **exactly equal** to their initial values. This includes $e_2$. In particular the full cutoff $K$ applies except possibly at
$$
                            n<(K/B)^2=O(M^{2\tau}l_M^2).
$$
The movement estimate of HX also applies to the unretained angular tail. The constants and the lower threshold for $M$ in HX can be increased for this conclusion.

We prove the additional rank and uniformity statements required by the earlier rows. The enlargement of the list uses no new hypothesis about the values of those rows. We still use the genuine pretuned member as in HE, with (HD.1) and with the simple zeros of $\omega$ at $0,\pi$ already used in HS6. The latter properties for the normalized pair hold by the same closeness and evenness as in HD1.

Choose the working $\epsilon_0$ smaller than $\tau/8$ throughout HX. Enforce $\sigma$ near one at the end so the choice of $A$ in HX4 still gives $A(1-\sigma)<\epsilon_0/2$. Then in addition to (HX.3) we have for some $\gamma_0>0$ independent of $\sigma$
$$
           h B\log^2 M\le M^{-\gamma_0},
              \qquad B\ge\sqrt M,\qquad K_n=K\quad(n\ge J).
                                                               \tag{HY.2}
$$

## HY2. Conversions with varying bandwidth

At every step work on the same annulus as HX, now testing all relevant grades $2\le n\le N$ with the cutoff $K_n$ for each one. Normalize the real dual vector $\psi^0$ in the combined unweighted norm after the sign and scaling conventions of HD4. Denote by $\psi_{np}$ the part of the cylinder coefficient $\psi_n$ coming from the initial grade $p\ge n$. There are constants $C,\gamma_1>0$ with the following estimates on a common fixed angular strip and all its subwidths $0\le a\le a_0$:
$$
 \begin{split}
   \psi_{nn}&=\psi_n^0,\\
   \|\psi_{np}\|_a&\le e^{a K_p}\|\psi_p^0\|_2
               \left[(C M^{-\gamma_1})^{p-n}
                 +\mathbf 1_{p-n\ge J/2}(C\lambda)^{c(p-n)}
                    \right] \quad(p>n).
 \end{split}                                                     \tag{HY.3}
$$
Here $c>0$ is fixed and $\lambda$ can be decreased in advance. In particular on the real circle $\|\psi-\psi^0\|_{\ell^2 L^2}=o(1)$, and upper bounds $C e^{K a}$ remain available.

Indeed follow all descending paths from $p$ with $K_p$ in place of $K$ in the symbol estimate of HW3 and HD4. For a small step from $v$ dropping $\Delta$ units the normalized cost, apart from $C^\Delta$, is
$$
       \left[d\log M\,(\sqrt v+K_p/\sqrt v)\right]^\Delta
       \ \le\ M^{-\gamma_1\Delta}(p/v)^{\Delta/2}
$$
by (HY.2) and $K_p\le B\sqrt p$. A step of size $\Delta>J/2$ has $v>J/2$ and uses the $C^\Delta(d/h)^\Delta$ estimate from (HX.3).
 The integral of $\log(p/x)$ on $(n,p)$ is at most $p-n$, so the extra ratios are absorbed in $C^{p-n}$. The path losses on the Fourier input cost at most $e^{C(p-n)}$ in addition to $e^{aK_p}$ by the local width estimate of HW3. A path with a large step uses $p-n>J/2$, and for sufficiently large $M$ the short factors apart from the ratios are at most $\lambda$ as well. This proves (HY.3) after summing the paths.

Two consequences of this argument will be used. For $m\ge n$ write $B_m^*=B\sqrt m$. If $a\le a_0$ and $a B\le c_0\sqrt m$ for a small fixed $c_0$, then
$$
                          \|\psi_n\|_a\le C e^{C m}.
                                                               \tag{HY.4}
$$
Indeed $aK_p\le c_0\sqrt{m p}\le c_0(m+p)$, so (HY.3) pays the sum over $p$ with room. More sharply at $a\le c_0(i+1)/(B\sqrt n+n)$ with $0\le i\le n$ one has $\|\psi_n\|_a\le C e^{C(i+1)}$ by
$$
            (i+1)\sqrt{p/n}\le i+1+2(p-n) .
$$

The other consequence is a derivative estimate. Given a fixed order $I$ and power $P_0$ as large as desired, we have for every angular function $f_n$ used in (HJ.2) at the current grade
$$
                 \|\partial^j f_n\|_2
                    \le C_{I,P_0} (B\sqrt n)^j\|f_n\|_2
                                        +M^{-P_0}
                      \quad (0\le j\le I).
                                                               \tag{HY.5}
$$
Use the original member for the coefficients, as in HI2.
 To verify (HY.5), split (HY.3) at $p=n+C_*$ with $C_*=C_*(I,P_0)$ sufficiently large. The later inputs contribute less than any required fixed $M^{-P_1}$ to all these real derivative norms. This follows by Cauchy at width $1/K$, since $e^{K_p/K}\le e$ and the two decreasing factors in (HY.3) pay the fixed polynomial cost. The same is true after the fixed differential operators and multipliers defining $f_n$. The earlier inputs have bound $\exp(C_{I,P_0}B\sqrt n)$ on a smaller fixed strip by (HY.3). Fourier truncation at a sufficiently large fixed multiple of $B\sqrt n$ now proves (HY.5) by the proof of (HJ.2). Take $P_1$ large enough to pay for the extra factor $(B\sqrt n)^j$. This argument uses the entire angular functions after conversion, not a projection of their differential images.

## HY3. The low singular tests and their regular corrections

We repeat the contour proof of HX3, this time retaining the grades $n<J/2$ as well. The part of relative index $i\ge J/4$ has the same bound $O(e^{-cJ})$ on the contour since (HX.5) and the narrow-width input estimate $C e^{\epsilon J}$ still apply. The narrow-width computation in (HX.5) involves no lower bound on $n$. For $i<J/4$ with $i\le n$ the singular expansion of the current test and the Jacobian coincide through these orders with the ones calculated for the original member with the same $\psi_n$. Replace the regular factor by the original one by the difference estimate in HX2.

For $n<i<J/4$ one must also justify replacing the actual **regular correction of the singular test** by the original one. We give the details. Use the same cutoff at a sufficiently small fixed multiple of $h$ in the two constructions and compare in pulled-back variables in the collar, using the same fixed frame tests away from it. All the singular polynomials in the cutoff through $n+2$ are identical. Denote them with the common cutoff by $\Xi$.

In the common chart the difference of the two residuals in (HD.7) is bounded by
$$
                  M^C C^{n+1} h^{-n} e^{-12K}
                                                               \tag{HY.6}
$$
on a fraction of the angular width $\epsilon J/K$. On the cutoff annulus this follows from the coefficient differences of size $C e^{-20K}$ in scaled variables and the singular bound in HX3, which costs $M^C e^{\epsilon J} C^{n+1} h^{-n}$ before fixed derivatives. Inside that annulus the operator difference in the log-cylinder equation has the additional factor $(r/h)^{J+1}$ up to a fixed constant by the coincident jets and the scaled Cauchy estimate on a larger disk. In ordinary variables the factor $r^{-2}$ from undoing the cylinder multiplication leaves an integrable power even on multiplying by the singular bound proportional to $r^{-n}$, since $n<J/4$. Summing on dyadic annuli proves the same bound there. The same estimates apply to coefficients of the change of density in the pulled-back weak forms.

Consequently the difference of the global regular subtractions has the bound (HY.6) in translated energy, allowing $e^{-11K}$ there. Indeed subtract the two linear systems of HS3 or HE2. The change in the inverse on each translated problem is $O(e^{-20K})$ by the real and translated chart bounds, and the new residual difference has just been estimated. All finite-dimensional projections, frame coefficients and the retuning matrices have the same small perturbation estimate by the fixed gaps, normalization and smooth estimates off the edge. More explicitly the responses on the remote control supports use the regular corrections restricted there against smooth compactly supported data. Their difference is bounded by the difference of the energies and that of the fixed smooth operators on the real charts, by local regularity on the fixed supports. The real control matrix is uniformly invertible and varies by $O(e^{-20K})$ there by the same argument for the regular fields. This covers the additional constant matrices times the current regular fields in HS3.

In the inner region the difference of the tests has no singular term left. Apply the annular estimates and the Mellin equations of HD3 on the narrowed strip to the difference. At $r\asymp s$ the initial bound is $M^C C^{n+1}e^{-10K}s^{-n}$ because $s\le h$. In the annular second derivative argument the additional source from the operator difference costs the same bound by (HX.5) and the preceding small coefficient estimates. The recurrence for the difference has either this smaller starting bound or an insertion of the operator difference in a path, also in the cutoff commutator. The same scaled estimates as in HX3 therefore give the bound
$$
                        M^C C^{i+n+1}h^{-i}e^{-9K}
$$
for coefficient differences at relative order $i$ of the normalized products when $n<i<J/4$. Fixed polynomial factors and narrowing the angular strip by fixed fractions are harmless here. Since $J=o(K)$, all these replacements in the contour use a total error $O(e^{-cK})$. This justifies calculating the contour through relative orders $i<J/4$ with the fixed original member and the **current converted inputs** at every grade.

## HY4. Tail estimates for the original member at the new widths

At $i\le n$ the estimate (HI.2) holds with $C(\sqrt M+K/\sqrt J)$ replaced by $C B$. For this use the second bound following (HY.4) and the derivative cost $C(B\sqrt n+n)$ in the proof of (HI.2), so that the cost per degree after the factorial ratios is at most $C(B+\sqrt n)\le C' B$. All statements in this paragraph concern the real angular coefficient bounds.

For $n<i<J/4$ take the angular width $c\sqrt i/B$, with $c$ fixed small. By (HY.4) this costs $C e^{C i}$ in angular $L^2$ norm, and $M^C e^{C i}$ in supremum on a smaller strip. Compute the singular test on the original fixed member using an auxiliary cutoff at radius $c'/B$, legitimate by the cutoff independence of HW4.
 For the singular expansion through $n+2$ the cost per angular derivative is at most $C B\sqrt i$, since $n\le i$. Therefore the analogues of (HS.8), (HS.17) cost
$$
             M^C e^{C i}
                    \big(C B\sqrt{i/n}\big)^j,\qquad j\le n+2.
$$
The extra power of $i/n$ costs at most $C^i$ by $\log(i/n)\le i/n$. Thus the residual and global regular corrections cost at most $M^C e^{C i}B^n$ as in HW4. The subsequent Mellin computation at target $i$ uses the same angular derivative cost, and its step bound before the relative radial scaling is $C^j B^2 i/(1+|x|)$. Use that $B^2\ge M\ge i$ and the factorial estimate over distinct centers. After taking out $B$ per unit of shift the full path costs at most $C^i$, since all shifts have order at least two. Use the cutoff at a sufficiently small fraction of $1/B$ for the large overshoot tail as in HW4. This proves
$$
                     \|A_{n,i}\|\le M^C (C B)^i
                                                               \tag{HY.7}
$$
for the normalized product on the original member in the required range $n<i<J/4$, again absorbing the regular factor and analytic Jacobian. The same bound with an extra fixed constant holds at $0\le i\le n$ as proved above.

Since $d B\le M^{-\gamma_0}$, a fixed $I$ sufficiently large gives the $M^{-50}$ total tail on the contour past order $I$ by (HY.7) and the already discarded tails. We have thus accounted for the full actual regular contributions at all low grades before interpolation. When using (HJ.8) we still need only $k\ge0$, so those terms with $i>n$ never enter the subsequent algebra.

## HY5. Separation and nonlinear correction

In HJ1–HJ2 now use the weights
$$
             \rho_n=\sqrt n+B^2,\qquad D_n=\sqrt{n\rho_n}.
$$
Use (HY.5) with $P_0$ sufficiently large for all the fixed derivatives of the argument. This gives (HJ.3), (HJ.4) and the first inequality of (HJ.5) with an additive error at most $M^{-40}$ after all fixed factors are paid. Indeed every factor differentiated or multiplied in those estimates has at most polynomial cost in $M$ at these fixed orders. The arbitrary power in (HY.5) can be selected after $I$ and before taking $M$ large. Alternatively keep the fixed undifferentiated coefficient bounds of HJ and use $D_n\ge B\sqrt n$ at every application of the derivative estimate. The numerical inequalities in (HJ.6) require only $\sqrt n\le\rho_n$ and $D_n^2=n\rho_n$, so the same counting applies.

We claim (HI.1) for this full graded list. If it fails, (HJ.8) holds for the retained contour terms. The estimates (HI.3) follow with
$$
                         \epsilon=d^2(\sqrt M+B^2)=o(1)
$$
by the same extraction, adding the equation $k=0$ for the chamber $n=2$ whose leading term is $d^2 B_2(\psi_2)$ using the **operator notation** of (HS.20). Its other orders start at four as in HJ3. Here $B$ without a subscript in the formula for $\epsilon$ denotes the scale in (HY.1). The orders two and three in (HS.20), (HE.2) and the first inequality of (HJ.5) give all these estimates including the low exterior grades. For $n$ large use the coercive identity of HI2, and for the bounded remaining $n$ use the first-order formula of HS6 and (HS.29), valid since $(n+2)/6>1/2$.
 Both yield
$$
                  X_n\le C(\|B_n(\psi_n)\|+\rho_n\|P_n\|)
                                                         +M^{-30}
$$
using (HY.5) on the parallel component. The same absorption as in HI2 forces $\|\psi\|_{\ell^2L^2}=o(1)$, contrary to (HY.3).

The rest of the argument uses fixed strips and is unchanged. Indeed (HY.3) gives the same fixed-strip upper bounds, and (HX.3) still holds with the chosen smaller $\epsilon_0$. The polynomial profiles of HI3 realize a physical right inverse to the entire derivative at this step with cost $e^{C N}$. The nonlinear argument of HI4 with its current chamber and exterior gives (HI.4) for the enlarged list. In the choice of the targets of HX4 the only additional entries have zero increments. Thus the bounds on the norms of the target vectors apply exactly as stated there after choosing the constants for this version. In particular all choices can still be made before fixing $\sigma$ sufficiently close to one and the lower bound on $C_0$ in (HX.2). The successive enlargements retain all the added entries at their **actual** initial values, with the same true fields and movements as in HX. This proves HY.

If the initial member has a low failure, retaining its value does not repair it. The estimate describes which already solved angular equations could be protected when moving the block. It is not a construction of the initial solution to the missing equations.


# What the enlarged block can and cannot do for the full pressure

## HZ1. Testing its lower end

Here are two checks on using HY. They concern the first step and the actual pressure, rather than the count of its derivative equations. Use the constants and scales fixed in HX–HY, including $N_0=2K$, $R=c_0 M^{-\sigma}$, $d_0=\delta 2^{A L}$ and $L=\lceil\log_2(M/(2K))\rceil$ in HX4.

First, the earlier retained readings need not be assigned zero **increments**. They can be corrected to arbitrary other values at the first step and held there, provided their desired increments obey
$$
      R^n|\Delta d_{n,k}|+R^{n+4}|\Delta e_{n,k}|
                  \le e^{-C_{10} K}
            \qquad(2\le n<J,\quad 0\le k\le K_n)
                                                               \tag{HZ.1}
$$
for a sufficiently large fixed $C_{10}$. The notation uses angular index $k$ and the two-component norm, omitting absent rows. In particular a sufficiently small **true** earlier discrepancy can be eliminated exactly on these tests. All physical assertions of HY remain valid with the specified changes and the same exponentially small movement bounds.

Indeed take $C_0$ in (HX.2) large enough for the first target of HX4 to use at most half of the available radius $e^{-2C_*'K}$ in (HI.4). There is a fixed $C$ with
$$
          n \log^+(d_0/R)\le
             J\big(A\log(M/K)+|\log c_0|\big)\le C K
                        \qquad (n\le J).
$$
The other normalization factors are at most polynomial in $M$ since $d_0^{-1},R^{-1}\le C M$. The number of earlier entries is also polynomial. Thus (HZ.1) fits in the second half of that ball on taking $C_{10}$ sufficiently large. All subsequent steps use zero changes on these entries, and the proof of HY is otherwise unchanged.

## HZ2. Why the missing input is substantial

One should **not** infer that the unproved earlier equations in an application to HT are a weak requirement merely because $JR\to0$. Consider a family of initial members satisfying the following **independent uniform hypotheses**. Use all the real and angular priors of HT1 on a fixed collar, its signed graph bound on the larger initial disks of radii at least $c\,d_0$, bounded $L_*$ and a common lower dissipative bound. Require the actual meridian pressure bound (HT.16) on a **fixed** tangent disk and the compact propagation priors of HT1b uniformly over this family. For the meridian bound it suffices to check the positive graph assumption of HT1 by the proof in HT1a. These uniform hypotheses are part of HZ2 when initial members vary. They are not consequences of a radius $c\,d_0$ by itself or of a separate finite-grade existence assertion. Assume the missing earlier readings for the **whole cutoff $K$** satisfy (HT.3) at the small $R$ and $S=K$ for all $n<J$. No control on the remaining grades, and no modifications of the initial members, are needed to deduce
$$
              \|P_Q-P_E\|_{L^2(\Sigma)}+\sqrt{\Phi}
                     \le C \exp\!\left[
                       -c'\frac{l_M}{\log M}(M/K)^\alpha
                                 \right]                       \tag{HZ.2}
$$
already on those initial members, with some fixed $\alpha>0$.

To see it choose $0<\alpha<\min(1/4,A/2,1/(8 C_0))$ and put $R'=R(M/K)^\alpha$. This is inside the larger initial disk for sufficiently large $M$ by $2^L\ge M/(2K)$. Changing $R$ to $R'$ in the measured coefficients costs at most
$$
             \exp[(J+4)\alpha\log(M/K)]\le e^{K/4}
$$
for large $M$, since $J\sim C_0 K/\log M$. Fixed polynomial factors in (HT.3) cost only $e^{o(K)}$. Hence the same earlier bound holds at $R'$ with $S=K/2$. Apply HT to the even grade $J-2$, the cutoff $K$ and this new radius. Indeed $(J-2)(R')^2\to0$ since $\sigma>7/8$, and
$$
                       (J-2)R'\asymp
                         \frac{l_M}{\log M}(M/K)^\alpha\to\infty.
$$
This proves (HZ.2).

Thus the exact cancellations in HX–HY are changes of genuine pressure coefficients on actual moving members. The sufficient test for small **full pressure** would still need information at earlier grades. At the full frequency cutoff, under the larger-disk uniformity of HZ2 that information would itself give (HZ.2). This deduction uses the entire earlier list through $K$, not merely the $K_n$ entries of (HZ.1). In particular no improvement of the actual Robin error on an arbitrary fixed nonmatching seed follows from the increasing number of exact cancellations alone.


Use AGENTS.md to verify the above proof for the statement.