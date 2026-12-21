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

