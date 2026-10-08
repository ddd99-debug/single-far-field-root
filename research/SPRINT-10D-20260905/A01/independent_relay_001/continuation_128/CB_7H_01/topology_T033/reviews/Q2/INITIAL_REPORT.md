# Q2 INITIAL_REPORT — T033 / CB-7H-01 / review_candidate001

## 0. Independent review result and exact object

This is a cold NONAUTHOR review of the seven-file frozen packet, not an author report, service verdict, root adjudication, or proof of the original CB/SC alternative.

**Mathematical finding:** I can reconstruct all four submitted conclusions on their stated finite-array scope, using the designated classical ingredients with the hypotheses checked below. **First unsupported implication in that scoped chain: NONE.** I found no actual mathematical error requiring a carrying patch. This finding does not certify an explicit numerical cap, a usable finite controller, an infinite material, a connected-material endpoint, or broader novelty.

|Axis|Independent finding|
|---|---|
|Mathematical correctness|All four conclusions reconstruct on the frozen assumptions and complete trace spaces. The quantitative estimates, physical identification, signs, and normalization are included below.|
|Limited nearest-prior novelty|Relative to the two named, fully read core texts, the uniform-in-N coercive array inverse outside a small-interaction regime, the associated structured uniform radiation bound, and the uniform positive-radius-mode return to the original residual are substantive differences. Exact finite Green systems, full-mode physical identification, original-plane bookkeeping, and finite physical control/cost arguments are already present in those cores. Comparison with current earlier drafts and broader priority remain unresolved.|
|Actual physical state/range|For every allowed finite N and positive m, both fields are actual solutions on their own sphere-augmented exteriors, with the same fixed incident plane and all zero walls. The added ball union is the SAME for both materials: the new exposed sphere walls are shared. Each augmented material is disconnected. The limit has growing support and no legal bounded-material endpoint supplied.|
|Original CB/SC terminal contribution|A negative asymptotic test for this one commensurate array and this one radius mode. It is neither a same-data pair nor a full-class exclusion; it does not close the original target or the no-shared-wall primary route.|

The reviewed statement has SHA256

    19dee85af3b22fceedb9af7d6cdc32b9c57be58743d53d7cdb8902b4cdafc5fb

and the ENTIRE reviewed proof has SHA256

    38601d89e17c5d4d649f47cb3a0562fb6fe79557dd4acc8149cf18308d1d79c7.

Both equal the supplied hashes. All six entries of the packet checksum manifest also match. The manifest itself and both nearest-prior core texts were independently hashed. Exact sizes, ranges, hashes, and read receipts are in READ_BINDING.json and section 10.

I did not inspect the author originals listed in AUTHOR_SOURCE_BINDING.json. Their provenance hashes are unverified source metadata, not evidence that substitutes for reading or proving this packet. I did not inspect other reviewer reports, route results, root verdicts, or verifier responses. The packet's own status/provenance strings and historical labels encountered in the two authorized priors are logged in EXPOSURE.json and are not premises.

Requested role settings were gpt-6-astra / ultra, fork_context=false, no descendants. The exposed interface does not independently attest the actual serving model or effort: backend UNKNOWN, FAST_UNCONFIRMED. No model change, spawn, contact, memory/search action, service request, Git/Goal action, numerical scattering calculation, installation, or Lean action was performed.

## 1. Hypotheses, physical domains, and dependency boundary

Fix real k>0 and d in S2, and the coefficient-one complex phasor p(x)=exp(ik d.x). The controls in the radius mode are real positive numbers; p itself is not a real-valued function. D1,D2 are fixed nonempty bounded one-sided smooth materials with connected own exteriors. No nesting, symmetry, simple eigenvalue, small original obstacle, or relation between their shapes is assumed.

Let Uj=p+sj be the full exterior sound-soft solution for Dj, with sj outgoing and Uj zero on every component of its own boundary. The far-field convention is

    sj(r theta)=exp(ikr) Fj(theta;d)/(4pi r)+O(r^-2).

F means F1(.;d)-F2(.;d), in complex L2(S2). The two background solvers remain separate throughout.

Put h=pi/k, ri=R+ih, xi=-ri d. A new wall is parametrized by yi(omega)=xi-bi omega. Its physical area element is bi^2 dS_omega, and its solid-outward normal is -omega. The cap and R0 can be chosen so every closed added ball, with a surrounding collar, is outside a fixed sphere enclosing BOTH original materials, and all balls are mutually separated.

All evaluations involving both backgrounds occur in this remote common fluid. There is no requirement that the entire intersection of the two original exteriors be connected, and no continuation into an opponent's solid. On each own exterior, finitely many separated interior balls can be removed without disconnecting the fluid: reroute any path intersecting a ball through its disjoint spherical collar. This is especially direct in the remote enclosing-sphere region. Every finite augmented material is bounded and smooth, but acquires N disjoint additional components.

The proof uses the following dependency inventory. These are hypotheses actually needed, rather than acceptance labels.

|ID|Ingredient and hypotheses|Where checked/used|
|---|---|---|
|D1|Exterior Dirichlet Helmholtz problem at real positive k on a fixed bounded smooth material with connected exterior; H1/2 Dirichlet data; outgoing scattered solution.|Section 2 below; supplies both actual Pj, Uj, Gj, and separated Cauchy bounds. No interior Dirichlet nonresonance.|
|D2|Full spherical outgoing DtN; compact lower-order perturbation of the exterior Laplace DtN; trace lifting, Fredholm theory and elliptic regularity on a fixed smooth bounded truncated domain.|Section 2. The outer sphere lies strictly beyond all fixed material. No many-ball inverse is imported.|
|D3|Rellich uniqueness for outgoing homogeneous exterior Helmholtz fields with zero far field, followed by unique continuation in connected fluid; real coefficients for the incoming adjoint argument.|Section 2 and physical identification. Applied to scattered differences or mathematical outgoing layers, never to the total plane wave as an outgoing field.|
|D4|Full Laplace sphere single layer, continuity and solid-outward normal jump; Green identities and smooth-density approximation on smooth separated surfaces.|Sections 3 and 4. Physical densities and area factors are explicitly restored.|
|D5|Sobolev duality/interpolation on S2, complete harmonic expansions, finite-product Hilbert adjoints, closed range, Parseval, density of smooth functions.|Sections 3–5. All spaces and weights are fixed; no finite harmonic truncation is used.|
|D6|Bilinear Green reciprocity for a real sound-soft background, and smooth far expansions from the fixed outgoing Cauchy representation.|Section 4 and paired transfer in section 5. Each background is treated separately; auxiliary incidences are representation kernels only.|
|D7|Finite Toeplitz lower estimate and finite discrete Hilbert norm bound.|Derived from the two Abel identities in sections 3 and 4; no infinite-array inverse assumption.|
|D8|Uniform local sphere inverse, parity, real-positive moment bounds, arithmetic-grid and endpoint estimates.|Derived in section 5 from D4–D5 and the paid cap. These are what make the all-m estimate substantive.|

No result of an old source/control theorem, spectral cluster, certificate, author verifier, or other reviewer is needed for correctness. The two prior cores are used only in section 8.

## 2. Fixed-background forward and Green foundation

This reconstructs the carrying classical step in PROOF.md lines 171–196, with its actual domain and trace assumptions.

Choose an outer sphere of radius A containing each Dj well inside it. On Vj={u in H1(B_A minus Dj): trace_Dj u=0}, impose the exact outgoing sphere DtN Tk on the outer trace. On spherical degree l its multiplier is

    tl(k)=k h_l^(1)'(kA)/h_l^(1)(kA).

The Wronskian of the real spherical Bessel j_l,y_l excludes a zero of h_l^(1)=j_l+i y_l on the positive real axis. Thus this definition uses every degree at the given real frequency. The Laplace exterior multiplier is t_l(0)=-(l+1)/A. Its negative is positive, and the static form

    a0(u,u)=integral |grad u|^2 - <T0 trace u,trace u>

controls H1 on this fixed bounded domain (gradient plus the outer trace controls constants). The volume term -k^2 integral |u|^2 is compact as a form on H1. The full spherical multiplier difference Tk-T0 has lower order: for fixed kA, tl(k)+(l+1)/A=O((l+1)^-1). Equivalently the exact DtN has the stated elliptic principal part; its difference is compact from H1/2 to H^-1/2. Consequently the Helmholtz form is a compact perturbation of the static isomorphism and is Fredholm of index zero. This is the trace-scale use of the classical DtN/Fredholm ingredient, not a claim of coercivity for Helmholtz itself.

For a homogeneous kernel element, glue its outer trace to the full outgoing spherical solution. The imaginary Green identity has no contribution on the zero Dirichlet old wall. The outgoing flux is a positive multiple of the squared full far-field norm, hence is zero. Rellich gives zero outside the outer sphere; unique continuation in the connected own exterior gives zero everywhere in that exterior. Surjectivity follows from index zero; alternatively the adjoint has the incoming DtN, and conjugation reduces its zero-kernel argument to this one because k and the boundary condition are real. Trace lifting and the bounded inverse give the fixed solution map for H1/2 old-wall data. Interior elliptic estimates in a separated collar of another sphere Sigma give bounded H1/2 and H^-1/2 Cauchy traces there.

This construction is valid even at an eigenfrequency of the interior of Dj. It has not inverted the old obstacle's exterior single-layer representation, so that representation's possible interior poles cannot create a missing hypothesis.

For z beyond twice the old enclosing radius, the old-wall data -Phi(.-z), where Phi=exp(ik|.|)/(4pi|.|), and its first Cartesian z derivatives have H1/2 norms at most C/|z|. This follows from the explicit kernel and its tangential derivatives on the compact old boundary. Apply the same fixed inverse to these data. The outgoing representation outside Sigma, with its actual two Cauchy traces, then gives

    |partial_y^alpha partial_z^gamma Rj(y,z)| <= Cj,raw/(|y||z|),
    |alpha|,|gamma| <= 1,

where Gj=Phi+Rj. The y and z derivatives are paid; k is fixed. The reflected Rj is smooth also at remote y=z. Pullback to the spheres costs factors bi,bl, each capped. Thus its X-to-Y block norm is at most Cj/(ri rl). With ui=sqrt(bi)/ri, the entire transformed old-background matrix has a scalar majorant Cj ui ul, and hence

    ||Bj|| <= Cj SN,   SN=sum_i bi/ri^2 <= bbar/(hR).

The two constants and solvers need not agree. The bound for B1-B2 follows by their sum. These are fixed-background separated bounds, not a uniform theorem as the backgrounds themselves change.

## 3. Conclusion 1: complete uniform finite inverse

### Exact assertion and hypotheses

For a cap betabar>0 with abar=pi betabar<=1/4 and sufficiently large R0>=h, every finite N, every R>=R0 and every positive radius vector bi<=h betabar have

    Re[Aj v,v] >= c0 ||v||_(l2 X)^2,
    ||Aj^-1||_(l2 Y -> l2 X) <= 1/c0 <= 2,

with the precise paid lower bound in the statement. Equal fixed positive radii still give logarithmic growth of ||Aj||. Dependencies: D1–D5 and the Toeplitz part of D7; the reflected-block estimate is section 2.

### Sphere spaces, scaling, and bounded kernels

In real orthonormal spherical harmonics, X and Y have squared weights (2l+1)^-1 and (2l+1). The dual pairing is [f,v]=integral f conjugate(v), linear in f. For density Y_lm, a Laplace single layer has radial forms c r^l and c r^(-l-1). Continuity and the solid-outward derivative jump -(2l+1)c Y_lm=-Y_lm give c=1/(2l+1). Therefore S0:X->Y is the isometric Riesz map and [S0 v,v]=||v||X^2.

If a kernel and its separate first surface derivatives have essential bounds M0,M1, Schur gives L2->H1 norm at most 4pi sqrt(M0^2+M1^2). The adjoint gives H^-1->L2; interpolate to H^-1/2->H1/2. The inequalities

    sqrt(1+l(l+1)) <= 2l+1 <= 2sqrt(1+l(l+1))

cost at most a factor 2 between these Sobolev norms and X,Y. Thus

    ||TK||_(X->Y) <= 8pi sqrt(M0^2+M1^2).

This uses complete Hilbert scales and extends by density. A separate first-derivative bound is sufficient; no unproved mixed-derivative estimate is needed.

The correction is

    wj=sum_i bi integral Gj(.,yi(eta)) tau_i(eta) dS_eta.

Since dS_physical=bi^2 dS_eta, its physical density is tau_i/bi. Its trace matrix has exactly the blocks S_(kbi)+bi Rj,ii and bl Gj,il. With Wi=(-1)^i sqrt(bi), v=W tau, g_i=Wi Uj(yi) and Aj=W Kj W^-1, the cross coefficients are (-1)^(i+l) sqrt(bi bl). This transformation is invertible for each finite positive radius vector; uniform boundedness of W^-1 as m tends to zero is neither true nor required.

### Long-range real part and its error

For i!=l, n=|i-l|, s=sign(i-l), L0=nh, w=bi xi-bl eta, z=w/L0, set

    t=|s d+z|, u=s d.z,
    q=t-1-u=(|z|^2-(d.z)^2)/(t+1+u).

The cap gives |z|<1/2 with denominator at least 1. The rephasing is exact because exp(iknh)=(-1)^n=(-1)^(i+l). Consequently the leading cross kernel is

    Lil=sqrt(bi bl) exp(ik s d.w)/(4pi h |i-l|).

The discarded factor is t^-1 exp(ik L0 q)-1. This is an exact full-kernel remainder, not a monopole ansatz. To see that its constant is finite uniformly over radius ratios, put e=(bi+bl)/L0, t0=bi/(bi+bl), v0=t0 xi-(1-t0)eta, A0=k(bi+bl),

    T=|s d+e v0|,
    Q=(|v0|^2-(d.v0)^2)/(T+1+s e d.v0),
    H=exp(i A0 s d.v0) [T^-1 exp(i A0 e Q)-1]/e.

The integral Taylor extension removes e=0. On 0<=e<=1/pi, 0<=A0<=1, 0<=t0<=1, the denominator stays positive. H and both separate first surface derivatives are bounded on this compact set by MH. Therefore the exact error Eil satisfies

    ||Eil|| <= 4sqrt(2) MH betabar^2 / |i-l|^2.

With CE=4sqrt(2)MH and Csum=2 zeta(2) CE, scalar Schur bounds the complete sequence operator by Csum betabar^2(1+abar); the extra factor is harmless. This pays the derivative norm and all modes. Finiteness is sufficient for the existential cap; no numerical value of MH has been certified.

The finite Toeplitz estimate follows from

    2 sum_(n>=1) rho^n cos(nt)/n
      =-log(1-2rho cos t+rho^2) >= -2log 2.

Integrate against |sum_i zi exp(iit)|^2/(2pi) and let rho increase to 1. Only finitely many coefficients remain, so

    sum_(i!=l) conjugate(zi) zl/|i-l| >= -2log2 sum_i |zi|^2.

Let ci=cos(ai xi.d), si=sin(ai xi.d), ai=kbi. Reciprocal transposition makes the Hermitian real part of L its entrywise cosine kernel; it is not the whole complex L. Its quadratic form is the Toeplitz form on the two sequences sqrt(bi) integral ci vi and sqrt(bi) integral si vi, divided by 4pi h. Furthermore

    ||ci||Y^2+||si||Y^2
      <= ||ci||H1^2+||si||H1^2 = 4pi(1+2ai^2/3).

It follows that Re[Lv,v]>=-2 betabar log2(1+2abar^2/3)||v||^2. The two profiles describe a leading kernel only; vi is still any full X density.

On the diagonal, (cos(ar)-1)/(4pi r) has value bound a^2/(4pi) and first derivative bound 3a^2/(8pi), for r<=2. The preceding kernel estimate gives a norm at most sqrt(13)a^2<4a^2. Hence Re[S_a v,v]>=(1-4a^2)||v||X^2. Its imaginary O(a) part remains in the operator.

Combining these estimates and the actual old-wall returns gives

    c0=1-4abar^2-2betabar log2(1+2abar^2/3)
         -Csum betabar^2(1+abar)-CD(h betabar)/(hR0).

All constants can be bounded before shrinking the cap, using the fixed wider radii allowed in the Green bounds. Choose a sufficiently small positive cap and then R0 sufficiently large so c0>=1/2, while imposing the remote geometry and abar<=1/4. For R>=R0 and smaller radii the same lower bound works.

For a fixed finite N the operator is bounded; its norm need not be uniform. On l2 X put T=diag(S0)^-1 Aj. Then Re<Tv,v> >= c0||v||^2. This gives injectivity and closed range. The adjoint has the same real quadratic bound and zero kernel, so the range is also dense and is the entire space. The inverse norm is at most 1/c0. This is not a Neumann-small argument.

Finally for bi=b>0 take vi=1/sqrt(4pi N), a full-space test vector of norm 1. The exact leading form is

    Re[Lv,v]=2(b/h)(sin(kb)/(kb))^2
                  [H_(N-1)-(N-1)/N].

The diagonal, E and Bj contributions are uniformly bounded, while sin(kb)/(kb)>0 on the cap. Thus ||Aj|| has a positive logarithmic lower growth bound. A row bound supplies O(1+(b/h)log N) above. This verifies the claimed coexistence of a growing forward norm and uniform inverse norm.

**First unsupported line for conclusion 1: NONE.**

## 4. Conclusion 2: uniform radiation and full physical identification

### Exact assertion and hypotheses

On the same cap, the complete maps

    (Qj v)(theta)=sum_i (-1)^i sqrt(bi)
                    integral Uj(yi(eta);-theta) vi(eta)dS_eta

have a uniform l2 X-to-L2 bound independent of N and the allowed radius vector, and

    Im[Aj v,v]=k/(16pi^2)||Qj v||L2^2.

Solving Aj vj=gj and subtracting the corresponding layer gives the actual original-p field for Dj union the balls. Dependencies: conclusion 1, D1–D6 and the Hilbert-transform part of D7.

### Uniform imaginary operator

For h_n=rho^|n|/n on Z, n!=0, its Fourier multiplier is, up to Fourier sign,

    2i sum_(n>=1) rho^n sin(nt)/n=-2i Arg(1-rho exp(it)).

The argument has absolute value less than pi/2 because the real part of 1-rho exp(it) is positive. Parseval gives norm at most pi. Zero extension and compression preserve this bound. Letting rho increase to 1 in a fixed finite matrix gives Hil=1/(i-l), Hii=0, ||H||<=pi and H*=-H.

The Hermitian imaginary part of the leading kernel is exactly

    sqrt(bi bl)/(4pi h(i-l)) (si tensor cl-ci tensor sl).

If (Cv)i=sqrt(bi) integral ci vi and (Sv)i=sqrt(bi) integral si vi, this is

    (S^dagger H C-C^dagger H S)/(4pi h).

It is Hermitian because H is skew-adjoint. The norms are bounded by

    ||C|| <= sqrt(4pi bbar) sqrt(1+2abar^2/3),
    ||S|| <= sqrt(4pi bbar) abar.

For the second inequality, sin^2(at)<=a^2t^2 and the squared gradient is at most a^2(1-t^2); their integrals add to 4pi a^2. Therefore

    ||Im_H L|| <= 2pi betabar abar sqrt(1+2abar^2/3).

The complete diagonal imaginary kernel sin(ar)/(4pi r) has norm at most

    2a sqrt(1+4a^4/9) <= 3a.

This follows from sin(ar)/r=a integral_0^1 cos(tar)dt, including the separate derivative bound a^3/(6pi). Taking a Hermitian part of E or Bj costs no extra factor in the dual Hilbert norms. Hence, uniformly for R>=R0,

    ||Im_H Aj|| <= MI,
    MI=3abar+2pi betabar abar sqrt(1+2abar^2/3)
           +Csum betabar^2(1+abar)+CD bbar/(hR0).

The positive logarithmic real part was not estimated by this imaginary bound.

### Mixed reciprocity, signs, and 4pi

Here is an explicit reconstruction of the declared mixed-reciprocity ingredient. Normals on the old material point out of the solid. If Lambda is its outgoing DtN and f is Dirichlet data, the outgoing representation gives the far coefficient

    F_(P f)(theta)=integral [f partial_nu p_-theta - p_-theta Lambda f].

Bilinear Green's identity makes Lambda symmetric: the outer Wronskian of two outgoing fields tends to zero. There is no complex conjugation in this identity. For an actual plane incidence alpha, write q_alpha=partial_nu p_alpha-Lambda p_alpha. Interior Green's identity for the two entire planes gives

    F(theta;alpha)=-integral p_-theta q_alpha,
    F(theta;alpha)=F(-alpha;-theta).

For R(.,z)=P[-Phi(.-z)], the same formula and symmetry give

    F_R(theta,z)=-integral Phi(y-z) q_-theta(y)dS_y=s(z;-theta).

Adding the free point-source far coefficient exp(-ik theta.z) yields the full Green far coefficient U(z;-theta). This checks the plus sign, the direction -theta and the absence of an extra 4pi. The outgoing normalization of Phi already has exp(ikr)/(4pi r). All terms use one background at a time, with real k and a zero Dirichlet material. The auxiliary plane is never a physical control.

### Flux and identification on both own exteriors

For a smooth test density v, the mathematical layer w has physical sphere density

    sigma_i=(-1)^i bi^(-3/2) vi.

It is defined on the old exterior, including the interiors of the added balls, because the entire balls lie in that old fluid. This construction does not extend the new physical total field through its material. The layer is continuous, zero on every old wall, outgoing, and

    partial_nu w(outside)-partial_nu w(inside)=-sigma_i.

The sign follows from (Delta+k^2)Phi=-delta; it also agrees with the elementary constant-density Laplace sphere. Adding Green identities on the outside and all ball interiors leaves

    real volume integral
       = integral_outer partial_r w conjugate(w)
           + sum_i integral_wall sigma_i conjugate(w).

Take imaginary parts and conjugate the wall pairing:

    Im sum_i integral_wall w conjugate(sigma_i)
        = lim Im integral_outer partial_r w conjugate(w)
        = k/(16pi^2) ||Qj v||L2^2.

There is no old-wall term, since w has zero trace there, not because its normal derivative was discarded. With tau=W^-1 v and the physical area bi^2 dS, the wall pairing is exactly

    sum_i bi integral (Kj tau)_i conjugate(tau_i)
      = sum_i [(Aj v)_i,vi].

This proves the asserted identity with the stated sign and normalization. For each finite N, Qj is bounded before using this identity: its kernel is smooth on the compact theta/eta product by the separated fixed-background solution map. Smooth-density approximation then extends the identity to all l2 X. The uniform imaginary-operator estimate gives

    ||Qj|| <= 4pi sqrt(MI/k).

For the solved density vj, undo W and take Uj-wj. The exact matrix equation makes its trace zero on every new sphere, pointwise in the trace sense, not just its average. Gj is zero on every original wall. The correction is outgoing and leaves precisely the original coefficient-one plane p. Connectedness of the own augmented exterior and outgoing uniqueness identify this field with the actual physical solution. This argument applies separately to j=1,2 even if their original geometries differ or overlap.

All harmonics, old normal reactions and cross-ball responses remain in the solved equation. A mathematical arbitrary test density was used to bound the operator; it was not chosen as a physical actuator.

**First unsupported line for conclusion 2: NONE.**

## 5. Conclusion 3: entire positive-radius interval and actual paired output

### Quantifiers and dependencies

Fix ONCE R>=R0 and 0<mcap<=betabar/2. For every integer N>=max(3,R/h), every real 0<m<=mcap, and every i=1,...,N, set

    L=log N, rho=R/h, beta_i=m(i+rho)/N,
    bi=h beta_i=m ri/N, ai=pi beta_i.

Since rho<=N, beta_i<=2m<=betabar. Thus every member of this family has the already paid inverse, radiation bound and legal finite separated geometry. The claim is

    ||vj|| <= C sqrt(N/m) L^(-2/3),
    sup_(0<m<=mcap) ||FN(m)-F||L2
        <= Cstar [L^(-1/6)+sqrt(L/N)] -> 0.

C and Cstar may depend on the fixed backgrounds, k, fixed R and cap, but not on m,N. Dependencies: conclusions 1–2, the fixed-background far expansion from D1/D6, and the full local/grid analysis D8 rebuilt next.

### Full local inverse and moments

Let kappa=1-4abar^2>0. The previous real-diagonal estimate and the same closed-range argument give

    Re[S_a q,q]>=kappa||q||X^2,
    ||S_a|| <= 1+4abar^2+3abar,
    ||S_a^-1|| <= kappa^-1.

The kernel derivative S_a'=i exp(ia|xi-eta|)/(4pi) is uniformly bounded with separate first surface derivatives. Therefore the derivative exists in the X-to-Y operator norm and

    (S_a^-1)'=-S_a^-1 S_a' S_a^-1.

Write c_a=cos(a xi.d), s_a=sin(a xi.d), and the bilinear moments

    Mc(a)=integral c_a S_a^-1 c_a,
    Ms(a)=integral s_a S_a^-1 s_a.

The antipodal map commutes with S_a and its inverse, so the mixed even/odd moments vanish. For real f and q=S_a^-1 f,

    [S_a q,q]=conjugate(integral f q).

Consequently Re Mf>=kappa||q||X^2>=kappa||f||Y^2/||S_a||^2. The cosine has a uniform positive norm. For the sine, sin(at)/(at)>=sin(abar)/abar on the cap gives its L2 norm bounded below by a positive multiple of a. Duality and the inverse derivative give

    Re Mc>=cc>0, |Mc|+|Mc'|<=C,
    Re Ms>=cs a^2, |Ms|<=C a^2, |Ms'|<=C a.

These constants are uniform including at a=0 by continuous extension. Positivity concerns the real part of the bilinear moment because the profile is real; it does not wrongly identify the bilinear moment with a positive Hermitian quadratic form.

Define lambda_i=beta_i L/(2pi) and the explicit mathematical trial

    tauhat_i=exp(-ikR) [
        S_ai^-1 ci/(1+lambda_i Mc(ai))
        - i S_ai^-1 si/(1+lambda_i Ms(ai)) ],
    vhat_i=sqrt(bi) tauhat_i.

Parity verifies exactly

    [S_ai+lambda_i(ci tensor ci+si tensor si)] tauhat_i
        =exp(-ikR)(ci-i si).

The tensor evaluation is bilinear. The right side is the true plane profile: p(yi)=(-1)^i exp(-ikR) exp(-iai xi.d). Thus no change of incidence is concealed in the trial.

### Exact finite grid estimate, including N/m

The denominators have lower bounds 1+c beta_i L and 1+c beta_i^3 L. Since ||S_ai^-1 ci||X<=C and ||S_ai^-1 si||X<=C beta_i,

    ||vhat||^2 <= C sum_i [
       beta_i/(1+c beta_i L)^2
       + beta_i^3/(1+c beta_i^3 L)^2 ].

Both scalar functions are nonnegative and unimodal, with maximum O(1/L). For any translated arithmetic grid of spacing Delta=m/N in the cap, rectangle comparison on the two sides of the maximum gives

    sum_i G(beta_i) <= (N/m) integral_0^betabar G(beta)d beta
                        +2 sup G.

The translation rho m/N causes no change of spacing or loss of endpoints. Direct substitution gives

    integral beta/(1+c beta L)^2 d beta <= C L^-2 log(2+L),
    integral beta^3/(1+c beta^3 L)^2 d beta <= C L^(-4/3).

For the second integral, beta=L^-1/3 z gives the integrable profile z^3/(1+c z^3)^2. Therefore

    ||vhat||^2 <= C (N/m)[L^-2 log(2+L)+L^(-4/3)]+C/L
               <= C (N/m)L^(-4/3).

The last absorption uses boundedness of log(2+L)/L^(2/3) for L>=1 and of (m/N)L^(1/3). Define HNm=sqrt(N/m)L^-2/3. The trial estimate is ||vhat||<=C HNm. Its deterioration at m=0 is explicitly retained.

### Full long-range residual and endpoint rows

For fixed L define

    fc(beta)=beta Mc(pi beta)/(1+beta L Mc(pi beta)/(2pi)),
    fs(beta)=-i beta Ms(pi beta)/(1+beta L Ms(pi beta)/(2pi)).

For z=beta Mc(pi beta), Re z>=c beta and |z'|<=C. For z=beta Ms(pi beta), Re z>=c beta^3 and |z'|<=C beta^2. The derivative of z/(1+Lz/(2pi)) is z'/(1+Lz/(2pi))^2. Thus

    |fc|+|fs|<=C/L,  |fc'|+|fs'|<=C,
    |f(beta_l)-f(beta_i)|<=C min(m|l-i|/N,1/L).

The factor -i in fs is outside the positive-real denominator estimate. There is no assertion that -iz has positive real part.

Let K denote the real Hermitian leading cross block. Its action on vhat is exactly

    (K vhat)_i=exp(-ikR)sqrt(bi)/(4pi) [
       ci sum_(l!=i) fc(beta_l)/|l-i|
       +si sum_(l!=i) fs(beta_l)/|l-i| ].

The local rank-two term used in the exact trial replaces each sum by 2L f(beta_i). The coefficient check is bi/h=beta_i and lambda_i=beta_i L/(2pi); no missing h or 4pi occurs.

For variation of the sequence entries, split at N/L:

    sum_(n=1)^N min(n/N,1/L)/n <= C log(2+L)/L.

For its nonconstant row sum put

    ei=H_(i-1)+H_(N-i)-2log N.

Harmonic-number estimates give |ei|<=C+|log(i/N)|+|log((N+1-i)/N)|. Because integral_0^1 log^2 x dx=2,

    sum_i |ei|^2<=C N.

This includes i=1 and i=N, whose individual errors are large. With bi<=2hm and sum_i bi=m[R+h(N+1)/2]<=2hmN,

    sum_i bi |ei|^2<=C mN.

The Y norms of ci,si are uniformly bounded. Combining the sequence variation and endpoint terms gives the FULL residual estimate

    ||K vhat-local term||_(l2 Y)
         <=C sqrt(mN) log(2+L)/L <= C HNm.

The ratio in the last inequality is m log(2+L)/L^(1/3), bounded by a cap-dependent constant. It introduces no inverse power of m.

### Remaining blocks and actual solved density

The complete decomposition is

    Aj=diag S_ai+K+iJ+E+Bj.

J, E and Bj have uniform full-space norms by the earlier estimates and hence cost at most C HNm on vhat. S_ai, including its imaginary part, was already solved exactly in the local identity and is not omitted or double counted.

The exact plane source in the transformed variables is

    gplane_i=sqrt(bi) exp(-ikR) exp(-iai xi.d).

The old scattered source obeys ||gj-gplane||<=C sqrt(SN), and the difference of the two actual old sources obeys ||g1-g2||<=C sqrt(SN). These follow from the separated C1 sphere bounds on the actual outgoing sj, not a freely selected source. In this mode,

    SN=(m/N)sum_i 1/(R+ih)
       <=m/(Nh) log(1+Nh/R) <=2mL/(Nh),
    TN=sum_i bi/ri^4=(m/N)sum_i (R+ih)^-3
       <=m/(2NhR^2).

The decreasing-function integral comparisons apply because R>=h. Moreover sqrt(mL/N)/HNm=m L^(7/6)/N is bounded. The exact trial identity, full cross residual and all remaining blocks therefore give

    ||Aj vhat-gj||<=C HNm.

Apply the complete coercive inverse:

    vj=vhat+Aj^-1(gj-Aj vhat),
    ||vj||<=C sqrt(N/m)L^(-2/3).

This is an estimate on the unique actual solved density for each m. The trial is not imposed as a charge distribution. Geometry, kernels, sources and solutions all depend on the current m and are recomputed accordingly.

### Exact paired transfer and all cancellations

For the same geometry, A1-A2=B1-B2, so

    v1-v2=A1^-1[g1-g2-(B1-B2)v2].

Every term on the right is retained. The actual far fields are Fj,N=Fj-Qj vj; subtracting gives

    FN=F-Q1(v1-v2)-(Q1-Q2)v2.

For the auxiliary difference, the incident planes cancel identically. Expand the two fixed-background scattered fields at yi=-ri d-bi eta. The observation direction is -d+O(bi/ri), and

    |yi|=ri+bi eta.d+O(bi^2/ri).

The full far coefficient at (-d;-theta) equals Fj(theta;d) by the separately established plane reciprocity. Smooth dependence on theta follows by differentiating plane data on the compact old wall and using its fixed inverse. The outgoing Cauchy representation supplies the radial remainder and a first eta derivative. Thus

    U1(yi;-theta)-U2(yi;-theta)
       = exp(ikri) exp(iai eta.d) F(theta)/(4pi ri)+ei(theta,eta),
    ||ei||_(L2_theta Y_eta)<=Cret/ri^2.

The Y control follows from the H1 eta estimate. This is only the required full L2 angular output bound; it is not the stronger angular assertion excluded by the packet. Cret is a fixed two-background bound, not automatically a multiple of ||F||.

Define the actual solved scalar

    tNm=exp(ikR)/(4pi) sum_i sqrt(bi)/ri
                          integral exp(iai eta.d) v2,i(eta)dS_eta.

There is no conjugate here: this is a potential evaluation. Because (-1)^i exp(ikri)=exp(ikR), exact subtraction yields

    (Q1-Q2)v2=tNm F+ENm,
    ||ENm||<=Cret sqrt(TN)||v2||,
    FN=(1-tNm)F-Q1(v1-v2)-ENm.

The coefficient is extracted from the full solution; it is not a prescribed attenuation parameter.

Now apply the preceding bounds, keeping m visible:

    |tNm| <=C sqrt(mL/N) sqrt(N/m)L^-2/3
           <=C L^-1/6,
    ||ENm|| <=C sqrt(m/(NR^2)) sqrt(N/m)L^-2/3
             <=C R^-1 L^-2/3,
    ||v1-v2|| <=C [sqrt(mL/N)+(mL/N)sqrt(N/m)L^-2/3]
              = C [sqrt(mL/N)+sqrt(m/N)L^1/3]
              <=C sqrt(mL/N).

The last inequality uses L>=1. Both factors sqrt(m) cancel the displayed 1/sqrt(m) in the first two estimates. None is hidden in a constant. Use the UNIFORM Q1 bound to obtain

    ||FN(m)-F|| <=C [||F||L^-1/6+R^-1 L^-2/3+sqrt(mL/N)]
                 <=Cstar [L^-1/6+sqrt(L/N)].

This proves the claimed uniform convergence on 0<m<=mcap. It does not extend W^-1 or the physical density uniformly to m=0. It also needs no positive lower bound on m and no nonzero assumption on F.

**First unsupported line for conclusion 3: NONE.**

## 6. Conclusion 4: fractional gain against both baselines

Assume additionally f=||F||>0 and fix 0<delta<1. Let epsilon_N=Cstar[(log N)^-1/6+sqrt(log N/N)]. By conclusion 3, for all sufficiently large N this is smaller than delta f, uniformly in every allowed m. Reverse triangle inequality gives

    ||FN(m)|| >= f-epsilon_N > (1-delta) f.

For the separate same-N comparison, both settings are independently solved physical geometries. The uniform estimate gives

    ||FN(m)-FN(m0)||<=2epsilon_N,
    ||FN(m0)||>=f-epsilon_N.

If ||FN(m)||<=(1-delta)||FN(m0)||, reverse triangle inequality would force

    delta(f-epsilon_N) <=delta||FN(m0)||
        <=||FN(m)-FN(m0)||<=2epsilon_N.

This is impossible once epsilon_N<f and 2epsilon_N<delta(f-epsilon_N). Choose one threshold satisfying both requirements. The same threshold works for every m,m0 in the entire interval, even when either depends on N.

Dependencies are precisely conclusion 3 and the norm triangle inequalities. If F=0, this argument does not apply, and the statement properly makes no fractional-gain assertion then. It forbids a fixed positive fractional reduction at arbitrarily large N in this mode; it permits a vanishing gain or a useful isolated finite N.

**First unsupported line for conclusion 4: NONE.**

## 7. Actual errors versus scope and wording qualifications

### Actual mathematical errors

None found in the four-conclusion chain under the declared classical dependency boundary. In particular:

- The diagonal Helmholtz perturbation was not incorrectly treated as O(a^2) in its full complex norm; only its real part has that bound.
- The logarithmically large real Toeplitz form was not used to bound the imaginary operator. The signed 1/(i-l) kernel is essential and is used correctly.
- The Green-layer density is tau/bi, or (-1)^i bi^-3/2 vi, with bi^2 physical area. The flux sign and k/(16pi^2) agree with this scaling.
- The proof does not replace either background reaction by free space, discard g1-g2, or set v1=v2.
- Positivity of Mc,Ms is a real-part statement justified through real profiles and the correct sesquilinear convention.
- Endpoint rows, the shifted beta grid, and the explicit N/m loss are paid; no m-dependent constant is promoted to a uniform one.

### Material scope qualifications

1. Both augmented obstacles use the same N balls. Their new sphere walls are common exposed walls, in accessible remote common fluid. This must not be represented as a no-shared-wall construction.
2. Each finite augmented obstacle has N additional disconnected components. Connected own fluid is preserved; connected material or a ball-like material is not established by this construction.
3. The result quantifies over each finite N and then compares far fields as N grows. It constructs no infinite-array inverse or admissible limiting bounded material. The minimal radius can tend to zero and the support length grows.
4. The real scalar m parametrizes a very specific profile, bi=m(R+ih)/N. A complex forward inverse is not an inverse for real normal wall controls. Arbitrary radii, arbitrary remote layouts, other shapes, changed backgrounds, larger caps and finite-amplitude continuation remain outside this theorem.
5. Existence of finite constants and of a paid cap is established. Their numerical values and a concrete implemented geometry have not been computed. This is not a numerical certificate.
6. Only L2(S2) radiation output is uniform. No positive angular derivative norm uniform in the growing array length was reconstructed or claimed.
7. Ordinary forward/Green/functional-analysis tools are explicitly designated but not accompanied by a bibliographic primary-source list in this packet. I checked their required hypotheses and rebuilt their role in the chain; I did not perform external bibliographic verification. No unpublished author result was silently imported in their place.

These qualifications do not contradict the four scoped conclusions. They constrain the interpretation and any later promotion.

## 8. Limited nearest-prior comparison — separate from correctness

I read the ENTIRE contents of both paths named in DEPENDENCIES.md:

- inputs/c107/corpus_text/8b1e9947f8dd707ad4a63d1a32ab78560ddd79b9.txt: lines 1–170, FULL core-text reading, SHA256 db86401d8dbfbc8a50e73caadf38ef3337c654f07e60112ab28886a2cb86d258.
- inputs/c107/corpus_text/34ce50ebb626a991ad2b9a11275a435b719d0817.txt: lines 1–274, FULL core-text reading, SHA256 095778151b4418455356e4f400961960ab5e73f642f0f6e07d5dd8b83f6a0d6e.

These are FULL reads of the supplied core files, not complete re-audits of their referenced S statements, appendices, interval programs, or predecessor theorem chains. Those transitive records were not read or executed. Historical success/newness/verification language in the cores is exposure, not evidence of mathematical acceptance or priority.

|Submitted difference|Observed nearest-prior content|Independent limited comparison|
|---|---|---|
|Uniform full inverse with a growing operator norm|First core lines 17–36 already give the full scaled finite-ball system and actual identification. Its lines 150–158 give an N-independent density/output estimate conditional on a small full interaction norm. Second core lines 9–28 give all blocks, the full Neumann inverse, and actual original-plane fields for finite separated balls.|The current lower-coercivity argument on a commensurate array does not require that interaction norm to be small. The proved logarithmic growth makes the distinction precise. Full modes and exact physical identification themselves are antecedents.|
|Uniform complete radiation|Both cores already retain full Green kernels, own old-wall sources and far fields. The supplied texts do not contain the present finite discrete-Hilbert estimate for the Hermitian imaginary commensurate-array block.|Credit the structured bound and its role, not the classical flux identity or mixed reciprocity as new. No comparison beyond these texts is established.|
|Uniform actual-source suppression on 0<m<=mcap|The first core includes physical source/control cost bounds and warns that field-space length is not finite geometry. The second includes exact finite real controls and an actual response-range limitation. Neither core gives the displayed N/m trial bound or uniform return FN(m)->F for this growing radius profile.|This is a different quantitative source-mechanism result relative to these two texts. Its distinction from current earlier fixed-m drafts is NOT independently checked; those author files were outside this reading scope.|
|Terminal implication|Both priors expressly keep whole-wall/cumulative geometry endpoints open; the second's finite-control range does not supply one.|The current no-fixed-fractional-gain conclusion is a scoped negative design test, not a new solution of the original target or a general obstruction.|

The labels C069/phase063 and phase065 are taken from the supplied navigation boundary. This report verifies the exact named file contents, not a repository-wide lineage or firstness claim. It makes no whole-corpus census and no worldwide novelty assertion.

## 9. Reviewer-authored reconstruction and amendment boundary

All exposition in this report is my independent reconstruction. In particular the following expanded derivations are reviewer-authored rather than quotations:

- The explicit static truncated-domain form, compact perturbation and incoming-adjoint explanation in section 2.
- The algebra deriving the mixed Green far coefficient from the outgoing Dirichlet representation and bilinear DtN symmetry in section 4.
- The collected scaling/cancellation calculation, and the explicit same-N contradiction, in sections 5–6.

These expand ingredients already designated in the frozen proof; they introduce no new geometric hypothesis, theorem, control, or estimate needed to repair a failed carrying implication. I have NOT edited or patched the candidate, and I do not self-accept a carrying patch. If any of this reviewer-authored text is adopted into a revised carrying proof, that revised object needs a new byte binding and another nonauthor's independent audit. The current report cannot transfer acceptance to later bytes.

## 10. Exact read record and reproducibility

All paths below are relative to the supplied generation workspace. Every listed range was read in full, not inferred from a heading or a search hit. Bounded tool outputs were below their output budgets; no omitted middle range or truncation remained.

|Packet file under results/c018_topology/T033/review_candidate001/|Bytes|Read lines|SHA256|
|---|---:|---|---|
|STATEMENT.md|5160|1–42|19dee85af3b22fceedb9af7d6cdc32b9c57be58743d53d7cdb8902b4cdafc5fb|
|PROOF.md|43977|1–140; 141–280; 281–420; 421–560; 561–705|38601d89e17c5d4d649f47cb3a0562fb6fe79557dd4acc8149cf18308d1d79c7|
|DEPENDENCIES.md|3251|1–17|6f4591088e570e183b6f8b94ce05d07b842a2947bad874264693c200a62ce840|
|CLAIM_DIFFERENCE.md|1793|1–12|f1dcb4e0ca1e126dd0d9db36e31bda14c2ec01669622f6e5d3c7a522c46776ff|
|AUTHOR_SOURCE_BINDING.json|1445|1–22|a04d80dd8f05c11761c4eb2ed35bd694dfddf5e60617e9bf1030f2ace8f22c57|
|FROZEN_BINDING.json|2412|1–39|8cd2f3e1c234adf883757cfb72829cde99e54e938ae05a6c43b3ea9edb0352f7|
|CHECKSUMS.sha256|507|all 6 entries|1adaedbbf7fd8b29cf028ed35a80cd1414716641e38f7b96a0415fbfb1a05f90|

The first prior core is 20,920 bytes, read as lines 1–120 and 121–170. The second is 35,221 bytes, read as lines 1–120, 121–200 and 201–274. Their exact hashes appear in section 8 and READ_BINDING.json. File checksums were rechecked when the review package was frozen.

To reproduce the review boundary, hash these nine inputs with SHA256, compare the six packet entries and two expressly supplied theorem hashes, then read the ranges above. Rebuild the four conclusions using sections 2–6 with only D1–D8. For novelty, compare only the two named cores and distinguish their FULL-text status from unread transitive appendices. Do not infer anything from AUTHOR_SOURCE_BINDING's author labels or FROZEN_BINDING's pending/status fields.

The accompanying binding-generation script records only explicit allowlisted files. It does not traverse other reviewer directories, author workspaces, memory, or repository history. It performs hashing and manifest checks, not numerical mathematical evidence. This report contains mathematical proof exposition, not a private reasoning transcript.

## 11. Immutable closeout

This INITIAL_REPORT is frozen as the original Q2 report. Later corrections must be numbered addenda, not edits to this file. READ_BINDING.json, EXPOSURE.json, FINAL_STATUS.json and CHECKSUMS.sha256 bind the review package and its reading boundary.

No service request was made: service status for this reviewer is NOT_SUBMITTED. No author/reviewer context was opened or closed, and no request is pending from this reviewer. I return normally; only M schedules subsequent work.

Terminal verdict: **CHECKPOINT** — independent scoped review delivered, without root promotion or original CB/SC completion.

Exactly one first open terminal arrow: **construct or exclude a complete original-p two-material correction with all old/new wall and source feedback and cumulative admissible geometry costs paid.**
