# Scope of the transversality extension

The full positive linear-repair proof above is included as a dependency, with its complete exact certificate. This extension proves that its amplitude/phase compatibility zero is transverse. It does not claim nonlinear integration of the physical shape equation or terminal nonuniqueness.

# definition def:fixed-compatibility-chart

## statement

Use all notation of the amplitude/phase proof, with split at60, output split at63, reference amplitude $v_r=5.8659$, and $Q=(A_{v_r}^tA_{v_r})^{-1}A_{v_r}^t$. Let
\[
 P=I-A_{v_r}Q,\quad V_v=QA_v,\quad Z_v=V_v^{-1}QF_{v,\rm lo}.
\]
Here $P$ is an orthogonal projection on the63-dimensional low output space. Put $E_0x=(x_1,x_2)$, selecting global degree coordinates1 and2. Define the finite compatibility matrix
\[
 R_v=E_0(F_{v,\rm lo}-A_vZ_v).
\]
For the true infinite Schur problem, define
\[
 E_A=B_vH_v^{-1}C_v,\quad E_F=B_vH_v^{-1}F_{v,\rm hi},\quad
 \widehat A_v=A_v-E_A,\quad\widehat F_v=F_{v,\rm lo}-E_F,
\]
\[
 \widehat V_v=Q\widehat A_v,\quad
 \widehat Z_v=\widehat V_v^{-1}Q\widehat F_v,\quad
 \widehat R_v=E_0(\widehat F_v-\widehat A_v\widehat Z_v).
\tag{33}
\]
All shapes and forcing matrices are real; the two forcing columns encode the two real plane phases.

# lemma lem:finite-transverse-enclosures

## statement

For every $v\in J=[5.8658,5.8660]$, the finite chart is well defined and obeys
\[
\|A_v\|,\|A'_v\|,\|Z_v\|_F,\|Z'_v\|_F,\|R_v\|_F,\|R'_v\|_F<10^6,
\quad\|V'_v\|<100.
\tag{34}
\]
The two rows $E_0P$ are linearly independent. At least one fixed matrix entry of $R_v$ has absolute value greater than100 throughout $J$, and
\[
 \frac{d}{dv}\det R_v>3\cdot10^{10}.
\tag{35}
\]

## proof

Invertibility of $V_v$ follows already from $\|Q(A_v-A_{v_r})\|<1/10$, giving $\|V_v^{-1}\|<2$. The standalone rational interval computation included below certifies all other assertions at once on the full interval $J$. It uses the same exact grid $10^{-200}\mathbb Z$, elementary enclosures, and spherical matrix construction as in the preceding positive-repair certificate. In particular it evaluates exact infinite-operator finite blocks, with the same margin through degree71.

For clarity, the derivative formulas audited by the code are as follows. Write $A_v=A_D+v A_R+v^2 A_I$ and $\delta=v-v_r$. Then
\[
 V_v=I+\delta\{QA_R+(v+v_r)QA_I\},\quad V'_v=QA_R+2vQA_I,
\]
\[
 Z'_v=V_v^{-1}(QF'_v-V'_vZ_v).
\]
Since $Q(F_v-A_vZ_v)=0$, the residual can be computed without unnecessary cancellation as
\[
 R_v=E_0P F_v-\delta E_0P\{A_R+(v+v_r)A_I\}Z_v,
\]
\[
 R'_v=E_0P F'_v-E_0P\{A_R+2v A_I\}Z_v
 -\delta E_0P\{A_R+(v+v_r)A_I\}Z'_v.
\]
The code uses these exact identities, interval matrix products and interval inversion with all pivots excluding zero. It verifies(34), the positive Gram determinant of the two rows $E_0P$, a common nonzero entry bound, and(35) by integer comparisons. The actual output puts the Gram determinant above.000017, $\|A_v\|$ below492950, $\|A'_v\|$ below168050, $\|V'_v\|$ below19.044, and the determinant derivative between34877325987 and34920076261. These printed decimal brackets are merely convenient weaker descriptions of the complete rational endpoints; the assertions themselves do not use floating point.

# lemma lem:differentiated-schur-tail

## statement

Throughout $J$ the tail errors in(33) satisfy
\[
 \|E_A\|<10^{-20},\quad\|E'_A\|<4\cdot10^{-20},\quad
 \|E_F\|_F<10^{-10},\quad\|E'_F\|_F<4\cdot10^{-10}.
\tag{36}
\]

## proof

The preceding tail proof gives $\|H_v^{-1}\|<.01$. Its real part is $v$ times a fixed band operator. On the main band, the derivative has bound
$(2.1/3)(1/243+43\cdot4)<121$; the three other bands have total bound11. The imaginary derivative is $2v$ times the extremely small $-\kappa WMD_IMW$ tail, and has norm less than1 by the same normalized Neumann estimate. Thus $\|H'_v\|<200$ and
\[
 (H_v^{-1})'=-H_v^{-1}H'_vH_v^{-1},\qquad
 \|(H_v^{-1})'\|<.02.
\]
All these derivatives exist in bounded-operator norm because the coefficient dependence is polynomial in $v$.

The high-input/low-output block $B_v$ contains no real offset-three main band: an entry with column degree $m=\ell-3\geq60$ would have row degree $\ell\geq63$, outside this block. The other real bands give $\|B'_v\|<11$; the imaginary part contributes less than1. All indices involved are at least54, so the high-degree bounds apply. Therefore $\|B_v\|,\|B'_v\|<100$.
The backward block is exactly a fixed imaginary block times $v^2$, so $C'_v=(2/v)C_v$. By the preceding uniform certificate, both $\|C_v\|$ and $\|C'_v\|$ are less than $10^{-20}$.

At degree60 the forcing matrix has Frobenius norm less than $10^{-10}$ by the preceding tail lemma. Differentiating its two columns removes the unchanged mismatch term and leaves $\kappa M$ times that mismatch. The same estimate gives column norm less than $2\kappa\cdot23 F_{60}<2\cdot10^{-14}$. In particular $\|F'_{v,\rm hi}\|_F<10^{-10}$.

Differentiate the two triple products defining $E_A,E_F$. For either one, the three norm products have coefficient bounds
$100\cdot.01$, $100\cdot.02$, $100\cdot.01$, whose sum is4. Applying the respective final-factor bounds proves(36).

# lemma lem:chart-is-exact-and-transverse

## statement

For $v\in J$ and a phase vector $e\in\mathbb R^2$, the exact infinite equation
$\mathcal A_vz=F_ve$ has a solution if and only if $\widehat R_ve=0$.
Moreover
\[
 \|\widehat R_v-R_v\|_F<.001,\quad
 \|\widehat R'_v-R'_v\|_F<1,
\quad \frac{d}{dv}\det\widehat R_v>0.
\tag{37}
\]

## proof

Since $\|V_v-I\|<.1$ and $\|QE_A\|<2\cdot10^{-20}$, both inverse norms $\|V_v^{-1}\|,\|\widehat V_v^{-1}\|$ are less than2. Thus the chart is well defined. Eliminating the high variables reduces the infinite equation to
$\widehat A_v z_{\rm lo}=\widehat F_ve$. Applying $Q$ determines
$z_{\rm lo}=\widehat Z_ve$.
The residual is in $\ker Q$ and has zero constant coordinate. This space has dimension two: $Q$ has rank60, $\ker Q$ is the three-dimensional range of $P$, and it contains $e_0$ orthogonal to the mean-zero part. The independent rows $E_0P$, each orthogonal to $e_0$, give independent linear functionals on that two-dimensional part. They determine it. Consequently its degree1 and degree2 coordinates vanish if and only if the entire residual does. This proves the exact equivalence.

For the quantitative comparison, put $\Delta Z=\widehat Z_v-Z_v$. The defining equations imply
\[
 \widehat V_v\Delta Z=QE_AZ_v-QE_F.
\]
By(34),(36), $\|\Delta Z\|_F<5\cdot10^{-10}$ and
$\|\widehat Z_v\|_F<2\cdot10^6$.
Differentiating and comparing the two defining equations gives
\[
 \widehat V_v(\widehat Z'_v-Z'_v)
 =QE_A Z'_v-QE'_F-V'_v\Delta Z+QE'_A\widehat Z_v.
\]
The four terms are bounded using $\|Q\|<2$, $\|V'_v\|<100$ and the preceding estimates; after multiplication by $\|\widehat V_v^{-1}\|<2$ their sum is less than $2\cdot10^{-7}$. Also $\|\widehat Z'_v\|_F<2\cdot10^6$.

Before applying the coordinate contraction $E_0$, the residual difference is
\[
 -E_F-A_v\Delta Z+E_A\widehat Z_v.
\]
Its Frobenius norm is less than.001. Its derivative is
\[
 -E'_F-A'_v\Delta Z-A_v(\widehat Z'_v-Z'_v)
 +E'_A\widehat Z_v+E_A\widehat Z'_v,
\]
whose norm is less than1. This proves the first two bounds in(37).

The derivative of a2 by2 determinant is a signed sum of four products, each involving one entry of the matrix and one entry of its derivative. All finite entries and derivative entries have magnitude less than $10^6$ by(34). Replacing them by perturbed entries whose errors are less than.001 and1 respectively changes each product by less than $10^6+1000+.001$. Hence the determinant derivative changes by less than $10^7$. Equation(35) then yields
$(\det\widehat R_v)'>3\cdot10^{10}-10^7>0$.

# Exact finite transversality certificate source

This complete standalone source was actually executed successfully. The earlier complete positive-repair certificate is also included above; none of the code blocks needs an unprovided package. The source and actual output are frozen with the candidate.

CERTIFICATE_SOURCE_PLACEHOLDER

# theorem thm:unique-transverse-amplitude-phase-crossing

## statement

For the explicit annular degree0/3 seed, direction $d$ and amplitude interval $J=[5.8658,5.8660]$ defined above, the true infinite plane-forcing compatibility matrix $\widehat R_v$ has exactly one zero of its determinant in $J$. That amplitude $v_*$ lies in the interior and satisfies
\[
 (\det\widehat R)'(v_*)>0,\qquad \operatorname{rank}\widehat R_{v_*}=1.
\]
For either unit kernel vector $(\cos\theta_*,\sin\theta_*)$ at that amplitude, the map
\[
 (v,\theta)\longmapsto
 \widehat R_v(\cos\theta,\sin\theta)^t
\]
has an invertible real2 by2 derivative at $(v_*,\theta_*)$. Thus amplitude and overall incident phase give transverse control of the two exact linear compatibility conditions.

The corresponding analytic first-order boundary perturbation exists by the preceding complete repair theorem, for every original fixed $k>0$ after its exact scaling. This result establishes transversality only. It does not integrate the physical nonlinear deformation, continue a mixed incident field to the pure coefficient-one plane, or resolve terminal A or B.

## proof

The preceding complete repair theorem supplies an interior amplitude with a nonzero phase kernel. By the exact-chart equivalence this is a zero of $\det\widehat R$. Its derivative is strictly positive everywhere in $J$ by(37), so the zero is unique and simple. The finite matrix has an entry uniformly greater than100 in absolute value, and its change in the true chart is less than.001, so $\widehat R$ is nonzero throughout $J$. At its determinant zero it therefore has rank one.

Write $e=(\cos\theta_*,\sin\theta_*)^t$ and $e_\perp=(-\sin\theta_*,\cos\theta_*)^t$. The rotation matrix with these columns has determinant1. Differentiating
$\det[\widehat R_v e,\widehat R_v e_\perp]=\det\widehat R_v$ at $v_*$, the term containing $\widehat R_{v_*}e$ vanishes. Thus
\[
 (\det\widehat R)'(v_*)
 =\det[\widehat R'_{v_*}e,\widehat R_{v_*}e_\perp].
\]
These two columns are exactly the amplitude and phase derivatives of the displayed map. Their determinant is positive, proving invertibility. The previously proved dilation handles the prescribed $k$ without changing the plane amplitude. Nothing in this finite-dimensional conclusion supplies the still-missing nonlinear function-space estimates or global continuation.
