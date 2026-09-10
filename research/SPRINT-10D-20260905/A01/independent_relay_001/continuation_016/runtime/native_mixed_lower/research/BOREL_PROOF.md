# Complete Borel identities and a direct positive-type attempt

Use the exact objects and constants of AUDIT.md and HEAD_SENSITIVITY_PROOF.md. The Borel convention here is
Bf(zeta)=sum_{n>=0} n! f_n/zeta^{n+1}, f(w)=sum f_n w^n.
This is the exterior Laurent transform of an entire function, not the opposite operation that divides the coefficients of a finite-radius series by n!.

# lemma borel:product-and-domain

## statement

Suppose |F_n|<=C R^n(n+1)^A/n!, with R>0 and a fixed integer A>=0, and |e_m|<=C_e K^m/(m!)^3. Then for |zeta|>R,
B(eF)(zeta)=sum_{m>=0}e_m(-partial_zeta)^m BF(zeta).             (B1)
The series converges locally normally. Moreover, on ANY open domain to which BF has a specified single-valued holomorphic continuation, the same series converges locally normally and continues B(eF). It is not an assertion that such a continuation domain exists across any singularity.

The exact elementary rules are
B(F')=zeta BF-F(0),
B(F'')=zeta^2 BF-zeta F(0)-F'(0),
B(wF)=-partial_zeta BF,
B(F(-w))(zeta)=-BF(-zeta).                                    (B2)

## proof

Termwise differentiation of zeta^{-q-1} gives
(-partial_zeta)^m(q!zeta^{-q-1})=(q+m)!zeta^{-q-m-1}.
The coefficient convolution of eF is therefore exactly (B1) if absolute summation is justified. For rho=|zeta|>R, the same geometric-series calculation as the audited product estimate bounds the absolute inner sum by
C rho^A (m+A)!/(rho-R)^{m+A+1}.
Multiplication by |e_m| makes the m sum converge: its terms are bounded by a fixed polynomial in m times [K/(rho-R)]^m/(m!)^2.
This proves the exterior identity and local normal convergence.

On a compact subset of a continuation domain, choose a common closed disk radius h>0 about every point still lying in that domain; the continued BF has a common finite bound M there. Cauchy's estimate gives |partial^m BF|<=M m!h^{-m}. The e series again converges uniformly, and the locally uniform sum is holomorphic. Its exterior germ is (B1), hence it is the prescribed continuation on a connected continuation domain. There is no uniqueness-from-integer-data claim.

Equations (B2) follow by reindexing absolutely convergent Laurent series. The minus sign in reflection is essential.

## Application to the ACTUAL four mixed products

Put U=F_{U^0}, D=F_{D^0}, V=F_V, T=F_T at one radius; these are the exact full functions, including their specified heads and every angular shell. Set
u_B=BU, d_B=BD, u_{2,B}=zeta^2 u_B-zeta U(0)-U'(0),
and R_B phi(zeta)=-phi(-zeta).
Then, exactly on |zeta|>gamma_r,
B C_r^0 =
[ V''(partial_zeta)d_B + V''(-partial_zeta)R_B d_B
 -T(-partial_zeta)R_B u_{2,B}-T(partial_zeta)u_{2,B} ]/A_r.     (B3)
Here V'' and T are entire symbols, expanded in their actual Taylor coefficients; the signs arise from (B1)-(B2). V'' and T are F_3, so all four operators satisfy the normal-convergence proof above.

This formula makes the cancellation question explicit. Even though the symbols are small-order entire functions and the comparison factors have sharp positive type, the four continued terms can annihilate one another. Formula (B3) supplies a convergent exact representation, not a surviving singularity.

# lemma borel:full-radial-equation

## statement

For an entire f of finite exponential type, define its exact spectral continuation
H(r,w)=Q_r f(w), Q_r(S_l')=[y_l(r)/y_l(a)]S_l', a<=r<=b.
All inner denominators are nonzero by AUDIT.md, and H(b,w)=Qf(w).
On a sufficiently large common exterior zeta domain put Phi(r,zeta)=BH(r,.)(zeta). Then
r^2 Phi_{rr}+2r Phi_r+(r^2-zeta^2)Phi
 -zeta^2 Phi_{zeta zeta}
 +zeta H(r,0)+H_w(r,0)=0.                                  (B4)

The operator identity underlying this equation is
B(Lf)=zeta^2[(Bf)''+Bf]-zeta f(0)-f'(0),
L=(1+w^2)partial_w^2+4w partial_w+2.                         (B5)

## proof

A factorial common bound for the Legendre-derivative coefficients of f follows by applying Rodrigues to an antiderivative, as proved in AUDIT.md. On [a,b], high y_l(r)/y_l(a) and every fixed radial derivative are bounded by a geometric factor times a polynomial in l, by the reversed finite Hankel estimate or the radial recurrence and |y_l| comparable to |h_l| in high degrees. The finitely many remaining coefficients are continuous on [a,b]. This proves smooth radial and locally uniform entire convergence. It also supplies a common exterior zeta domain for every derivative used below.

Each spectral term solves
r^2 H_{rr}+2r H_r+r^2 H-LH=0
because S_l' has L eigenvalue l(l+1) and y_l solves the spherical radial ODE. Apply (B2). In particular
B(w^2 f'')=partial_zeta^2(zeta^2 Bf)=zeta^2(Bf)''+4zeta(Bf)'+2Bf,
B(4w f')=-4partial_zeta(zeta Bf-f(0))=-4zeta(Bf)'-4Bf.
The other terms cancel exactly to give (B5). Substitution proves (B4), including its low-coefficient forcing terms.

The principal part in (B4) has two characteristic families r zeta=constant and zeta/r=constant away from zero. That observation alone does not choose a family or prove propagation of any singularity. The specified y_l spectral solution also fixes H_r(a,w), whose multiplier is y_l'(a)/y_l(a). Omitting that data would permit a different radial solution. This PDE is not a replacement of Q by dilation.

# lemma borel:near-circle-transfer

## statement

For each fixed delta>0 and 0<kappa<delta^2/8, the newly sharpened actual error gives
|B(Psi^0-Psi^[N,delta])(zeta)|
<=C_{delta,kappa}(b+1/N)^{-1}
 exp(-kappa N^{2/3}log N)
uniformly for |zeta|>=b+1/N and sufficiently large N.

The Borel transforms of Psi, Psi^central and Psi^0 differ by functions holomorphic throughout zeta!=0. A proof that the complete Borel transform of Psi^0 fails to extend as a single-valued holomorphic function to the punctured plane would therefore prove positive exponential type of the actual full mismatch and the central function.

## proof

For |zeta|>=s,
|Bf(zeta)|<=|zeta|^{-1} sum n!|f_n|/s^n<=s^{-1}||f||_s.
Apply SHARPER_PATH_ERROR.md with s=b+1/N.
For an F_3 error its Borel series is bounded on every compact punctured set by
sum C K^n/(n!)^2 |zeta|^{-n-1}, which converges normally.

For completeness the qualitative criterion needs no external indicator theorem. If limsup |n!f_n|^{1/n}=0, the exterior Laurent series converges normally everywhere off zero. Conversely, if its germ has a single-valued holomorphic continuation throughout the punctured plane, its Laurent coefficients on each circle of radius r are the same coefficients, by contour deformation through the annulus. Cauchy's integral gives
|n!f_n|<=M_r r^{n+1} for EVERY r>0. Thus the limsup is zero. For even functions only even n contribute; the argument is unchanged. As proved in HEAD_SENSITIVITY_PROOF.md, this limsup equals exponential type.

This is an equivalent direct endpoint, not a new assumed hypothesis for the actual source.

## Substantive attempt and its stopping point

The degree-two response H has an actual nonremovable Borel singularity at b with an explicit fourth-order divergence, proved in HEAD_SENSITIVITY_PROOF.md. This demonstrates a genuine singular channel in the full radial/mixed map; the operator does not annihilate all finite-head data.

For the forced x, (B3)-(B4) still do not establish whether the complete radiation tail cancels that channel. The exterior convergence and upper bounds do not continue the actual comparison Borel factors across their boundary, determine the continuation's local singular germs, or prove that their full combination is nonzero. No asserted contour deformation fills that gap.

An explicit adverse model meets the tempting analytic-size hypotheses and defeats their proposed conclusion. Fix gamma_a=beta, gamma_b=b, let
U_r(w)=exp(gamma_r w), D_r(w)=U_r''(w),
V_r(w)=sum_{m>=0} w^m/(m!)^3, T_r(w)=V_r''(w).
The U,D factors have precise exponential type gamma_r; V,T are nonzero nonpolynomial F_3 functions. Both reflected mixed products are present, and the exact actual radial operator Q can still be applied. But the four terms cancel pairwise at EACH radius:
V''(-w)U''(w)+V''(w)U''(-w)
 -U''(-w)V''(w)-U''(w)V''(-w)=0.
Consequently the full mismatch is identically zero, despite all those upper bounds and nonzero factors.
This is an analytic method counterexample, not the actual sequence: it does not satisfy the forced recurrence or the actual T formula. It refutes precisely the inference from factor types and radiation nontriviality alone.

A finite-dimensional version of the same logical issue is
F_epsilon(w)=epsilon H(w)+E(w), E in F_3.
All epsilon except zero have exact type b while epsilon=0 is exceptional. It shows why the "at most one exception" theorem cannot decide the prescribed epsilon without using the recurrence.

## Source binding and applicability

Public retrieval followed complete matching-reference reads. Native theorem search returned general convolution bounds and unrelated operators; none supplies actual-source noncancellation. Web search found W. Pauls and U. Frisch, "A Borel transform method for locating singularities of Taylor and Fourier series", arXiv:nlin/0609025v2, paper_id=PaulsFrisch2007, Section IV equations (31)-(41), https://arxiv.org/abs/nlin/0609025.

The PDF was downloaded to matching refs/retrieval and extracted with the already installed pdftotext after pypdf import failed. Raw failure and successful extraction logs are retained. Section IV's definitions and its exponential and finite-pole examples, and Section V's numerical-method qualifications, were read in extracted text. The paper explicitly does not provide the full proof of the general Pólya theorem. Accordingly that theorem is NOT an imported proof dependency here.

The useful diagnostic lesson is exact: the paper relates an already determined singular set of a Laurent germ to growth, while the present task still has to determine a nonremovable singularity for its actual mixed sum. A fitted indicator or finite Taylor table cannot do that work. The elementary rules and the qualitative criterion actually used are proved above with our normalization. No numerical method or omitted source proof is used as a theorem.

## Reproduction

new_exact_tests_v2.py checks (B1), (B2) and (B5) on 16 rational polynomial cases with integer parity signs and compares actual degree-two constants by exact interval arithmetic. All-N and continuation-domain statements follow from the proofs, not the finite tests.

The sole active first open arrow is the actual forced value x -> nonremovability of a nonzero Borel singularity of the COMPLETE Psi^0, equivalently positive exponential type of its complete signed coefficients. No alternative physical target is substituted.

