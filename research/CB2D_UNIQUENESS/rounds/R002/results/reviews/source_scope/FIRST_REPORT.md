# R002 / L2 / first independent source-scope audit

Terminal verdict: CHECKPOINT.

Audit classification: AUDIT_FINDING_ONLY. The two frozen scoped source statements are supported by the independent reconstruction below. This finding does not accept N2, X2, or the original CB2D uniqueness theorem.

## 1. Identity, scope, and separation

Role: fresh nonauthor L2/source_scope. RH_MODE=RETHLAS_ONLY. Parent RUN_ID: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. Problem id: cb2d/CB2D-R001-20261016. Requested role configuration: gpt-6-astra, reasoning effort ultra; no child agents or fallback were used. The model backend is not independently attested by a tool available in this lane; the root dispatch receipt is the configuration record.

R002 T0 is 2026-10-16T05:45:52Z and HARD_END is 2026-10-16T11:45:52Z. This is a bounded early audit, not a new research round. The report freeze time and byte hash are in FIRST_REPORT_FREEZE.json.

The authoritative original statement was read in full. Throughout, k>0 and d=(cos alpha,sin alpha) are preselected, p(x)=exp(ik d dot x) has coefficient one, each D is the bounded interior of its original smooth Jordan wall, and q is that obstacle's actual material-to-fluid derivative for that same p. Only the scattered field is outgoing. The source convention is Phi=(i/4)H_0^(1), (Delta+k^2)Phi=-delta, W=p-Sq, and F(theta)=-integral exp(-ik theta dot y)q ds. Full equality of the complex far fields is used only where stated; it initially gives field equality only on the unbounded common fluid E.

The objects audited are:

1. ACTUAL_SOURCE_HARDY_SPLIT_001.md: exact characteristic splitting of an actual source, entire interior extensions, factorial-density remainders, and the separately continued equal-data exterior difference.
2. M_INTRINSIC_HARDY_SOURCE_CLASS_011.md: invariance under physical center and compatible source-branch changes, and the finite-sum cancellation rule modulo the stated regular class.

No earlier L reports, N2b cross-checks, concurrent reviewer reports, historical acceptance labels, private logs, external workspace files, or author revisions were read. The frozen objects were not edited. No whole-problem verification service or formalization was called.

## 2. Byte checks and complete reading ranges

Both author objects were hash-checked against FROZEN_MANIFEST.json before reading. All hashes are SHA-256.

| Input | Complete range read | Bytes | Hash |
|---|---:|---:|---|
| frozen/ACTUAL_SOURCE_HARDY_SPLIT_001.md | 1-240 | 14279 | 2c1ae9bf56d93253f48d44aa23352c8823aeac695448fbdae15043008412d6f5 |
| frozen/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md | 1-89 | 7999 | a3da0a1871925ba18258d82f0f021c180235483ab5e531e75ccf94bbe90b5be4 |
| FROZEN_MANIFEST.json | 1-19 | 929 | 5e09dcbde032e93b6460dfb2365c0cc950f35a2d65ec24d85542a2c2951b5866 |
| data/cb2d/CB2D-R001-20261016.md | 1-60 | 3827 | 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876 |
| refs/R002/TASK.md | 1-108 | 11674 | e3bd77def1e167cb9a540adbe30226bb5fd7c874ba0a9c623ae2025d81333360 |
| refs/R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md | 1-96 | 6511 | 42581d79de390d9c30aa0583abb25eb2d320397f8790754397389ec161d8295a |
| refs/R001/results/math/C/EXPOSED_GEOMETRY_DRAFT.md | 1-97 | 8850 | 408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3 |

Here refs means data/cb2d/CB2D-R001-20261016.refs/. The full input inventory, including AGENTS.md and the three local skills read, is raw/L2_INPUT_HASH_AUDIT.json.

The source-convention file was read for context; its radiation Gram theorem is not a dependency. The geometry file was read in full, but only the independent disjoint-gluing argument in its section 7, lines 77-79, is needed. Its historical BO placeholder, later BO-status prose, finite exposed graph, and single-Jordan-envelope assertions are not used as evidence. The stronger full envelope claim was therefore not imported, and ACTIVE_FILLED_CELLS.md and ROOT_ERRATA_001.md were not needed.

## 3. Actual-source sign and exact integer-Hankel kernel

The exact interior identity Sq=p is supplied in the original input. Its sign also follows from the zero extension: the material-to-fluid normal gives grad(1_G)=nu delta_Gamma, hence (Delta+k^2)W=q delta_Gamma. Since (Delta+k^2)Sq=-q delta_Gamma, W-p+Sq is an entire homogeneous outgoing field and is zero. Thus Sq=p inside D and Sq=-s in G. This uses the actual q, not an arbitrary solution of a possibly resonant boundary integral equation.

For t=z-u, s=w-v and lambda=k^2/4, put

\[
a_n=\frac{(-\lambda)^n}{(n!)^2},\qquad
R(t,s)=\sum_{n\geq0}a_nt^ns^n,\qquad
T(t,s)=\sum_{n\geq0}a_nH_nt^ns^n.
\]

Then K_z=R log t-T and K_w=R log s-T. The integer-order Bessel expansion gives, for positive rho,

\[
Y_0(\rho)=\frac2\pi(\log(\rho/2)+\gamma)J_0(\rho)
-\frac2\pi\sum_{n\geq0}\frac{(-1)^nH_n(\rho^2/4)^n}{(n!)^2}.
\]

For completeness, this expansion follows by differentiating
\[
J_\nu(\rho)=(\rho/2)^\nu
 \sum_{n\geq0}\frac{(-\rho^2/4)^n}{n!\Gamma(n+\nu+1)}
\]
at nu=0 in
\[
Y_\nu=(\cos(\pi\nu)J_\nu-J_{-\nu})/\sin(\pi\nu).
\]
The limiting numerator derivative is twice the order derivative of J at zero, and psi(n+1)=H_n-gamma. Thus the harmonic constants and their signs are determined, not fitted.

On the physical diagonal, t s=|x-y|^2 and compatible logs satisfy log t+log s=2 log|x-y|. Therefore

\[
\frac i4H_0^{(1)}(k|x-y|)
=-\frac1{4\pi}(K_z+K_w)+
\left(\frac i4-\frac{\gamma+\log(k/2)}{2\pi}\right)R.
\]

This reproduces X2 lines 22-49 including the factor 1/(4pi), the sign of H_n, and the constant c_k. The characteristic differential equation also checks termwise:
\[
\partial_t\partial_s[t^ns^n(\log t-H_n)]
=n^2t^{n-1}s^{n-1}(\log t-H_{n-1}),\quad n\geq1.
\]
Since n^2a_n=-lambda a_{n-1}, this cancels lambda K_z exactly. The n=0 mixed derivative is zero. K_w is symmetric.

The Bessel identities were checked against the primary NIST definitions and series, not a paper's claimed source theorem: paper_id=NIST-DLMF; formula_id=10.2.2, 10.2.3, 10.8.2; arXiv id=not applicable. See [DLMF definitions](https://dlmf.nist.gov/10.2) and [DLMF power series](https://dlmf.nist.gov/10.8). All needed algebra is displayed above.

## 4. Compatible logs and the product identity

Fix a physical a in D and b=bar a. For every boundary source u, z-u has no zero in the simply connected D, so its holomorphic logarithm exists on D. Choose its value at a with a bounded measurable argument. A discontinuity in u at a source cut is permitted.

Uniformity in the source variable on each compact subset of D follows as follows. Cover the compact set by finitely many small disks in D and connect their centers to a by finitely many piecewise smooth paths compactly contained in D. All these paths and disks have positive distance from Gamma. Integrating 1/(z-u) along these paths and local segments bounds the change in the logarithm uniformly for u in Gamma. The starting values are uniformly bounded because dist(a,Gamma)>0 and Gamma is compact. The logarithms are measurable in u and locally uniformly bounded.

Define the reflected logarithm by ell_u^*(w)=overline(ell_u(bar w)). It is holomorphic on D^*, its source is v=bar u, and
\[
\ell_u(z)+\ell_u^*(\bar z)=2\log|z-u|.
\]
There is no conjugation of q in the B layer. The two layers use the same complex actual q and the same c_k/2. Actual smooth-wall regularity gives an integrable q; compact-uniform series bounds permit integration and differentiation. Consequently A is holomorphic on D times C and B on C times D^*.

On the physical interior diagonal their sum is Sq=p. A holomorphic function of (z,w) vanishing on that open real diagonal vanishes near it: use z=x+iy, w=x-iy, expand holomorphically in complex (x,y), and use vanishing for real x,y. The product D times D^* is connected, so A+B=p there. This is a local totally-real uniqueness argument followed by the identity theorem; no wall analyticity is used.

Compatible branch changes are
\[
\ell_u\mapsto\ell_u+2\pi i n(u),\qquad
\ell_u^*\mapsto\ell_u^*-2\pi i n(u).
\]
For the allowed bounded-argument choices, n is bounded and measurable. They preserve A+B. Arbitrary independent changes of A and B that violate this compatibility are not splits of the prescribed physical layer.

## 5. Entire extension from the infinite cross

Define F=A on D times C and F=p-B on C times D^*. The product identity makes these definitions agree. Choose a closed radius-r disk around a inside D and its reflected disk around b inside D^*. At (a,b), write
\[
F=\sum_{m,n\geq0}c_{mn}(z-a)^m(w-b)^n.
\]

For each large R, the cross contains both closed bidisks of radii (R,r) and (r,R). Taking the larger of their suprema gives
\[
|c_{mn}|\leq M_R
 \min(R^{-m}r^{-n},r^{-m}R^{-n}).
\]
For any target radius rho, choose R>rho and Rr>rho^2. When m>=n,
\[
|c_{mn}|\rho^{m+n}\leq M_R
 (\rho/R)^{m-n}(\rho^2/(Rr))^n.
\]
This is a product of two summable geometric sequences. The opposite half of the index lattice uses the other estimate. Hence the same Taylor series converges on every bidisk in C^2. Uniqueness on the connected cross identifies the entire extension with F.

The complex Helmholtz equation holds on an open subset and therefore on the entire extension. Set B_in=p-A_in. This proves X2 lines 71-91. The proof does not cross a physical source cut or identify an exterior continuation with this interior extension.

## 6. Characteristic growth, factorial estimates, and every signed phase

At z=a, the numbers a-u are bounded and bounded away from zero, and ell_u(a) is uniformly bounded. For T>=0,
\[
\sum_{n\geq0}\frac{T^n}{(n!)^2}\leq e^{2\sqrt T},
\qquad
\sum_{n\geq1}\frac{nT^n}{(n!)^2}
=T\sum_{j\geq0}\frac{T^j}{j!(j+1)!}
\leq T e^{2\sqrt T}.
\]
The first inequality follows by comparing with the even terms of exp(2 sqrt T), using binomial(2n,n)<=4^n. With H_n<=n, the actual compact-source integral therefore gives
\[
|A_{\rm in}(a,w)|\leq C(1+|w-b|)^M e^{A\sqrt{|w-b|}},
\]
and symmetrically the same type of bound for B_in(z,b). M=1 already suffices after adjusting constants. The bounds are attached to the actual source integral.

Let p_0=exp(ik d dot o) and define P_+ and P_- with the axis data in the frozen proof. Then
\[
H_q=A_{\rm in}-P_+,\quad
H_q(a,w)=A(a,w)-p_0/2,\quad
H_q(z,b)=p_0/2-B(z,b).
\]
Both axes have the preceding growth bound. If
\[
H(z,b)=\sum f_m(z-a)^m,\qquad
H(a,w)=\sum g_m(w-b)^m,
\]
Cauchy's estimate at radius m^2 gives
\[
|f_m|+|g_m|\leq C B^m m^{-2m},\quad m\geq1,
\]
because the polynomial factor m^{2M} is absorbed by a fixed exponential B^m.

Here is an explicit phase check. Put Z=z-a, W=w-b. For m>=0 the entire function
\[
\Psi_m(Z,W)=
\sum_{j\geq0}\frac{(-1)^j(k/2)^{m+2j}Z^{m+j}W^j}{j!(m+j)!}
\]
restricts physically to J_m(kr)exp(im theta). For m>=1, reversing Z,W gives Psi_{-m}=J_m(kr)exp(-im theta). Thus in the basis J_{|m|}(kr)exp(im theta),
\[
c_m=m!(2/k)^mf_m,\quad c_{-m}=m!(2/k)^mg_m,\quad c_0=f_0=g_0.
\]
There is no extra (-1)^m in the negative coefficients in this absolute-order basis.

Since (m!)^2<=m^{2m},
\[
|c_m|+|c_{-m}|\leq C B_1^m/m!.
\]
The series sum_m c_m Psi_m converges on every compact complex bidisk. Its two axis series agree with H; the recurrence
\[
(m+1)(n+1)h_{m+1,n+1}=-(k^2/4)h_{mn}
\]
then proves equality everywhere.

Expanding the two exponentials in
\[
e^{ikr\cos(\theta-\beta)}
=\exp((ikr/2)e^{i(\theta-\beta)})
 \exp((ikr/2)e^{-i(\theta-\beta)})
\]
gives coefficient i^{|m|}J_{|m|}(kr) for exp(im(theta-beta)). Therefore the correct density is
\[
g_H(\beta)=\frac1{2\pi}\sum_{m\in\mathbb Z}
 i^{-|m|}c_m e^{im\beta},
\quad
H(x)=\int_0^{2\pi}g_H(\beta)e^{ik\omega(\beta)\cdot(x-o)}\,d\beta.
\]
The factorial bound makes this a periodic entire angular function, in particular L^2. This also independently derives the needed Jacobi-Anger normalization; see formula_id=10.12.1 in [NIST DLMF](https://dlmf.nist.gov/10.12), paper_id=NIST-DLMF, arXiv id=not applicable.

Explicitly, for m>=1 the two plane halves have
\[
\begin{array}{lll}
P_+:&c_m=p_0i^me^{-im\alpha},&c_{-m}=0,\\
P_-:&c_m=0,&c_{-m}=p_0i^me^{im\alpha},
\end{array}
\qquad c_0(P_+)=c_0(P_-)=p_0/2.
\]
These formulas disambiguate the frozen phrase that the signs of m are reversed. The nonzero half tails have constant modulus. Since J_m=(H_m^{(1)}+H_m^{(2)})/2, the incoming cylindrical coefficients also have constant modulus, up to their fixed normalization and unit phases. No L^2 angular density can represent either half. The sum retains the full coefficient-one plane wave, not a finite set of modes.

## 7. Exterior continuation and winding, without the stronger envelope theorem

Write sigma=q_1 ds_Gamma1-q_2 ds_Gamma2. Full far-field equality gives
\[
\int e^{-ik\omega(\beta)\cdot y}\,d\sigma(y)=0
\quad\hbox{for every real }\beta.
\]
The exact identity
\[
J_0(k|x-y|)=\frac1{2\pi}\int_0^{2\pi}
 e^{ik\omega(\beta)\cdot(x-y)}\,d\beta
\]
follows from the constant term of the preceding exponential expansion. Consequently integral R(x-y)d sigma=0 for all real x. The function is entire in (z,w), so the totally-real argument gives
\[
\int R(z-u,w-v)\,d\sigma=0\quad\hbox{on }\mathbb C^2.
\]

The bearing topological input is only that
\[
K_0=\overline D_1\cup\overline D_2
\]
is connected. It can be obtained independently of any BO or finite-graph theorem:

* If the two closed Jordan interiors were disjoint, they have positive separation. The complement of their union is connected. To see this directly, connect two exterior points by a path made transverse to the two smooth walls; compact transversality gives finitely many crossings. Replace excursions into either closed interior by arcs in its small outer collar. The two collars can be disjoint because of positive separation.
* Thus G_1 intersect G_2=E, while G_1 union G_2=R^2. Equal-data equality on E glues U_1 and U_2 to one entire homogeneous Helmholtz field U.
* U-p is entire and outgoing. In each angular Fourier mode, regularity at the center gives a multiple of J_{|m|}(kr), whereas outgoingness gives only H_{|m|}^{(1)} at large r. The identity J=(H^(1)+H^(2))/2 and the nonzero incoming asymptotic coefficient force every multiple to vanish. Thus U=p. On either original wall the glued field has the original zero trace, contradicting |p|=1.
* The closed materials therefore meet, and their union K_0 is connected.

This is precisely the independent gluing portion of the allowed geometry dependency, with the entire-outgoing step expanded. It is not the historical BO-dependent Jordan-envelope result.

Take a piecewise smooth closed loop gamma in E. Its index
\[
n_\gamma(u)=\frac1{2\pi i}\int_\gamma\frac{d\zeta}{\zeta-u}
\]
is integer-valued and locally constant off gamma. The connected K_0 is disjoint from gamma, so n_gamma has the same value n on every original source point. Source cuts and zeros of q do not change this argument.

Start the two exterior layers on a common universal cover of E, with bounded source arguments at a physical base point; use reflected, compatible branches for B. Their local integrals are holomorphic on the cover times C by the same compact-source estimates as before. Analytic continuation around gamma changes their A difference by exactly
\[
-\frac{in}{2}\int R\,d\sigma=0.
\]
Thus A_1^out-A_2^out descends to E times C. The B difference similarly descends to C times E^*. On the physical exterior diagonal their sum is Sq_1-Sq_2=-s_1+s_2=0. Analytic continuation of this identity gives zero on E times E^*.

Applying the cross argument to A_out_difference and minus B_out_difference yields an entire Helmholtz wave H_out, with B difference=-H_out. At a physical center in E, one axis is bounded using the actual A source integral and the other using minus the B source integral. Both have the order-one-half finite-type bound. Therefore H_out has the factorial analytic density established in section 6.

This proves the exterior assertion on its actual domains. It does not identify either exterior extension with an interior extension. No hidden common-fluid field equality is used. The assertion in X2 line 199 about a single Jordan envelope is stronger than needed; this audit does not certify that separate assertion or rely on it. Connectedness supplies the stated common-winding shortcut.

The overlapping-interior assertion follows directly using a center in D_1 intersect D_2, since the same P_+ then cancels. Section 9 below removes even that shared-center requirement for the quotient-class assertion.

## 8. Abel limits, removable cotangent poles, and physical amplitude

Use the Fourier convention
\[
\widehat\rho_m=\frac1{2\pi}\langle\rho,e^{-im\beta}\rangle.
\]
Define h_+(t) by Fourier coefficients 1/(2pi) for m>0, 1/(4pi) for m=0, and zero for m<0. Equivalently,
\[
h_{+,r}(t)=\frac1{4\pi}\frac{1+r e^{it}}{1-r e^{it}},
\quad 0<r<1,
\]
tends to h_+ as a periodic distribution. Pairing against a smooth test function is legitimate because its Fourier coefficients decrease faster than any power.

The real part of this Abel kernel is half the normalized Poisson kernel. Its imaginary part tends to (1/(4pi))PV cot(t/2). Therefore
\[
h_+(t)=\tfrac12\delta_{\rm per}(t)+\frac{i}{4\pi}{\rm PV}\cot(t/2).
\]
The negative half has the opposite principal-value part, so h_++h_-=delta_per. The half-zero mode is built into this identity.

The centered density for P_+^o is p_0 h_+(beta-alpha). Expressing it against the physical kernel exp(ik omega(beta) dot x) gives
\[
g_o(\beta)=M_o(\beta)h_+(\beta-\alpha),\qquad
M_o(\beta)=e^{ik[d-\omega(\beta)]\cdot o}.
\]
In particular M_o(alpha)=1. The physical atom has its original amplitude, independently of o; there is no lost translation phase.

For a=M_o-M_o', a(alpha+2pi l)=0. Multiplying the delta term by a kills it. The ordinary remaining density is
\[
f_{o,o'}(\beta)=\frac{a(\beta)}{4\pi}
 \frac{1+e^{i(\beta-\alpha)}}{1-e^{i(\beta-\alpha)}}.
\]
The denominator vanishes only at beta=alpha+2pi l, even in the complex plane. All these poles are removable. More explicitly, near beta=alpha the ratio is 2i/(beta-alpha)+O(beta-alpha), and the removable value is i a'(alpha)/(2pi). Thus a simple zero of a suffices.

There is also a direct Abel-limit proof. Factor a=(1-e^{it})b with b entire and periodic. On the real circle,
\[
\left|\frac{1-e^{it}}{1-r e^{it}}\right|\leq r^{-1/2},
\]
because the denominator squared is (1-r)^2+2r(1-cos t). The remaining factor 1+r e^{it} is bounded. Dominated convergence gives the same ordinary function. This checks both the distribution limit and the absence of a residual atom in M lines 38-44.

For |Im beta|=Y>=1 the rational factor is uniformly bounded, while
\[
|M_o(\beta)|+|M_{o'}(\beta)|\leq C e^{C_0e^Y}.
\]
For n=|m|, shift the Fourier contour downward when m>0 and upward when m<0. One obtains
\[
|\widehat f_m|\leq C\exp(C_0e^Y-nY).
\]
Taking e^Y proportional to n for sufficiently large n gives C(B/n)^n, which is at most C B^n/n!. The finitely many remaining coefficients are absorbed in C. Hence P_+^o-P_+^{o'} lies in the exact class Hcal specified in M. P_- differences are its negative because the sum of the halves is the same p.

## 9. Origin independence of Hcal and exact cancellation

One routine detail implicit in the frozen synthesis should be made explicit. The H_q density constructed in X2 uses a centered kernel, whereas M writes a physical kernel. This causes no gap once translation closure is checked.

If |rhohat_m|<=C B^{|m|}/|m|!, then
\[
|\rho(x+iY)|\leq C' e^{B e^{|Y|}}.
\]
Multiplication by exp(plus or minus ik omega(beta) dot o) changes this only to C'' exp(B' e^{|Y|}). The same shifted-contour optimization gives factorial Fourier decay. Thus the definition of Hcal is independent of the physical origin. Finite sums preserve it by increasing C and B. This explicitly supplies the centered-to-physical passage in M lines 67-74.

The Herglotz map is injective on the periodic distributions used here. In fact it is injective on all periodic distributions. Their Fourier coefficients have at most polynomial growth, so pairing with the plane-wave kernel defines an entire physical Helmholtz wave. Its m-th angular coefficient at radius r is
\[
2\pi i^mJ_m(kr)\widehat\rho_m
=2\pi i^{|m|}J_{|m|}(kr)\widehat\rho_m.
\]
If the entire wave is zero, this is zero for every r. The leading Bessel term shows J_{|m|} is not identically zero, hence every rhohat_m=0. No division by J_m at any selected radius occurs.

To see why that qualification matters, a nonzero wave J_0(k|x|), with constant density 1/(2pi), vanishes on any circle whose radius satisfies J_0(kR)=0. Such positive roots follow from the oscillatory Bessel asymptotics. This is an exact counterexample to single-circle injectivity, not to the frozen proof. Resonant trace kernels remain intact.

For a fixed reference center o_0, the center-change formula gives
\[
\sum_j t_jP_+^{o_j}=\left(\sum_jt_j\right)P_+^{o_0}+H,\qquad H\in{\cal H}.
\]
If the sum of scalars is zero, the left side is regular. Conversely, if it were regular with a nonzero sum of scalars, translation closure and injectivity would identify a factorially decreasing centered density with a nonzero multiple of h_+. Its positive Fourier coefficients have constant nonzero modulus, which is impossible. The same argument uses the negative tail for P_-.

For an allowed source-branch change n(u),
\[
\Delta A_{\rm in}=-\frac i2\int_\Gamma n(u)q(u)
 R(z-u,w-\bar u)\,ds,\qquad \Delta B_{\rm in}=-\Delta A_{\rm in}.
\]
Using the angular average for R, its physical density is
\[
-\frac{i}{4\pi}\int_\Gamma n(u)q(u)e^{-ik\omega(\beta)\cdot y}\,ds.
\]
It is periodic entire and has growth at most C exp(C_0 exp(|Im beta|)), since n q is integrable and its source is compact. It therefore belongs to Hcal. Arbitrary unbounded nonintegrable branch assignments are outside the branch convention and do not define the claimed layer.

Combining this with A_in=P_+^o+H_q proves the intrinsic nonzero class and the finite-sum cancellation rule for the actual sources. In particular interior differences cancel this class even before equal far fields are assumed: each individual obstacle is illuminated by the same p. This observation limits the uniqueness content of the representation.

## 10. Both phases and the meaning of conjugation

All calculations above retain the complex q and every signed angular mode. No real-phase replacement is made.

For the plane halves, at the same physical center there is the exact algebraic identity
\[
\overline{P_+^{o,d}(x)}=P_-^{o,-d}(x),\qquad x\in\mathbb R^2.
\]
It follows from the explicit coefficients in section 6. At different centers the already proved regular correction applies. Conjugation also preserves Hcal after changing beta to beta+pi in the conjugate density.

M line 76 must be read at this algebraic level. Conjugating an actual outgoing scattered field makes it incoming; it does not give the actual outgoing scattering experiment for incident direction -d. The theorem and its cancellation proof do not use such an experiment. This is a downstream scope caution, not a counterstep to the stated source-class result.

The two half classes also cannot be silently identified at the fixed d: if a P_++b P_- were regular, the positive tail would force a=0 and the negative tail b=0.

## 11. Findings, bearing steps, and precise limitations

| Frozen claim | Independent finding |
|---|---|
| X2 exact kernel and compatible interior split, lines 20-69 | Reconstructed with the exact constants and source signs. |
| X2 cross extension, lines 71-91 | Two-radius coefficient proof is valid. |
| X2 axis growth and factorial-density representation, lines 93-188 | Reconstructed; both signs and the half zero mode are retained. |
| X2 exterior same-data difference, lines 190-216 | Reconstructed on the common exterior cover and product cross. Connectedness is supplied by independent disjoint gluing; a single Jordan envelope is unnecessary. |
| M physical distribution and center change, lines 17-50 | Abel limit, atom removal, removable complex poles, and factorial decay are valid. |
| M cancellation and injectivity, lines 52-63 | Valid using all radii; no nonresonance restriction is introduced. |
| M actual-source and branch invariance, lines 65-74 | Valid, with translation closure of Hcal made explicit in section 9. |
| M conjugation sentence, line 76 | Correct for the plane halves; it must not be used to turn an incoming conjugate scattered field into a new outgoing experiment. |
| Interior/exterior branch identification | Neither frozen object proves or uses it as an established implication. |

There is no unsupported bearing implication in the two scoped conclusions after the explicit elementary details supplied here. The complete single-Jordan-envelope assertion is an unused stronger dependency and is not certified by this report. The arbitrary-source version without the exact actual interior identity Sq=p is not covered. Independently selected incompatible exterior A and B logarithms are also not covered: their physical sum need not be the stated layer.

The result does not supply a global continuation law through source walls or cuts, a hidden-fluid matching theorem, a conormal-range nonmembership theorem, a complete switching-graph exclusion, or a strict-nesting exclusion. The actual source densities and all interior resonances remain in place.

## 12. Exactly one first remaining global arrow

For this source route, the first open arrow is:

> The original equal-data two-wall geometry and all original boundary conditions imply a legally justified continuation/source identity, with the actual continuation domains and hidden-fluid sheets specified, that retains a nonzero total coefficient of an individual Hardy source class while its other side lies in Hcal.

No such identity is established in the frozen objects or in this audit. The known interior difference has total coefficient zero; the known exterior difference is regular on its own separately proved continuation. They cannot be equated merely because both are entire. Whether the displayed open arrow is the right successful route is itself not asserted. N2, X2, and the original all-pairs uniqueness target remain unresolved.

## 13. Search record and reproducibility

Native theorem search was called for the cross/growth claim and the center-change/injectivity claim. The six returned items were unrelated; none was imported. The actual returns are raw/L2_search_001.json and raw/L2_search_002.json. Primary-source web returns checking Bessel definitions and generating functions are raw/L2_web_001.json and raw/L2_web_002.json. No downloaded research paper is used as a black box, and no result cited only in an author's literature discussion is a dependency here.

To reproduce the audit:

1. Check the two author bytes against FROZEN_MANIFEST.json and raw/L2_INPUT_HASH_AUDIT.json, then read the full ranges in section 2.
2. Recompute the order derivative defining Y_0 and the harmonic-number recurrence in section 3.
3. Follow the bounded-source log construction and the two-radius estimate in sections 4-5.
4. Expand the entire basis Psi_m, both axis data, and the plane-wave product in section 6. Check every negative mode and both zero-mode halves.
5. Reconstruct the independent disjoint-gluing argument and the winding index on the connected closed-material union, then check the R-source moment and exterior cover descent in section 7.
6. Take the Abel limit, cancel its atom, remove every complex cotangent pole, and perform the two Fourier contour shifts in sections 8-9.
7. Use all radii for distributional injectivity; test the single-circle variant with the exact resonant Bessel wave.
8. Check that no interior/exterior identification or hidden-fluid equality has entered.

There are no floating-point mathematical claims, geometric scans, truncated-mode inferences, or numerical certificates. Input hashes and report hashes are executable integrity checks only. The mathematical evidence is the public reconstruction in this report, also persisted to the native append-only memory under branch R002/L2. The frozen author files remain unchanged.

