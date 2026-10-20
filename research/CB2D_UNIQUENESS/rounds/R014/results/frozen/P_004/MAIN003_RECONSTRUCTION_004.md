# P004 — reconstruction of MAIN003's actual nonlinear cost

RH_MODE=RETHLAS_ONLY. Same P identity, participating nonauthor of MAIN003.
MODE=TERMINAL_DUAL_TRACK. Verdict: **CHECKPOINT**.
This checks the four scoped claims at the two actual disks. It is neither
two-fresh terminal acceptance nor review of P's earlier results.

The complete target is `input/inbox/MAIN_003/PERSONAL_CONFLUENCE_003.md`,
663 lines, SHA256
`0b3ed383c7c935bfa4e1fc70eb305f4e2a6fbeb0614dd13e684201c38c873939`.
The complete rational source has SHA256
`6ea1dd4ba856fc5ab5537cffbcc182a20ffa0ea133cd93a23cdd47546013ca06`;
its output has SHA256
`905863a8fb70e77a6b3d916fcab4c836f7619e458676bc5704b6918692588406`.
FIRST_REPORT_004 was frozen at 2026-10-20T16:59:57.5892734Z, hash
`9a25cafce21c764be0a0d48e975330a05070c21ff0656a2f4322756b3b6497fa`,
before the separately identified new contribution.

All four submitted claims survive this reconstruction. No carrying
constant, space, sign or physical-scaling gap was found within their
stated scope. The stronger pure-band full-function cancellation developed
after the first report is in `NEW_AUTHOR_WORK_004.md`; it is not part of
this nonauthor acceptance and has not received an independent check.

## 1. Exact hypotheses and dependency boundary

Fix the original k>0 and d, and choose O with Oe1=d. The normalization
y=k O^T x preserves the coefficient-one incidence. The two reference
materials are the disks of normalized radii 2 and 6; their physical radii
are 2/k and 6/k. Write H_n=H_n^(1). Fourier coefficients use
\(f_n=(2\pi)^{-1}\int f(\theta)e^{-in\theta}\,d\theta\).
The L2 norm uses dtheta, not normalized probability measure.

The controls are real smooth radial graphs, small enough for the
actual outgoing exterior Dirichlet problem. No common far field is
assumed at the seed. The restrictions to disks and a pure input band
are restrictions of this scoped claim, not of the original problem.
No normal derivative is assumed nonzero, and no annular eigenmode is
removed.

The actual differentiability dependency is C001 §9, reread in full,
whole-file SHA256
`d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09`.
It supplies a twice continuously differentiable actual field in a small
real C^{m+2} graph ball, m>=2, with unchanged exact outer DtN.
Its proof uses a bounded annulus with the *outgoing* condition at the
outer circle: a Gårding estimate, compact L2 inclusion, and injectivity
from positive imaginary DtN coefficients followed by radial ODE
uniqueness. This retains resonances of auxiliary closed annuli.
A real diffeomorphism, identity near the outer circle, perturbs the
form in operator norm; a Neumann inverse gives twice differentiability.
Local regularity in fixed collars and the bounded outgoing map give
twice differentiability of the complete far field into L2.
For smooth directions, differentiation of the boundary identity is
legitimate. This is a local finite bound, not a global inverse estimate.

The original problem, SHA256
`6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`,
and R001_FULL_SOURCE, SHA256
`42581d79de390d9c30aa0583abb25eb2d320397f8790754397389ec161d8295a`,
fix the physical normalization. Both were reread. R001_ERRATA was read
and contains no correction to this normalization.

R002 §5.1, lines 595–649, was read in full for current-graph transport,
whole-file SHA256
`2cba6ed83d6989c5393e1cbfdfac664f7ea2cc277c3456959c875927c460eafa`.
Its other sections are not imported as carrying premises here.
C002's tiny-radius inverse, P002's exclusion, R013 finiteness and
coordinator trial computations are not premises for these four claims.
Reading MAIN003's discussions of them does not newly audit those works.

## 2. Actual source, outgoing phase and physical units

Separation of the original plane \(e^{i\rho\cos\theta}\) gives
\[
 U_r=\sum_{n\in\mathbb Z}i^n
 \left[J_n(\rho)-\frac{J_n(r)}{H_n(r)}H_n(\rho)\right]e^{in\theta}.
\]
The Wronskian gives
\[
 q_{r,n}=i^n\frac{J_n'H_n-J_nH_n'}{H_n}
        =-\frac{2i\,i^n}{\pi rH_n(r)}.
 \tag{P4.1}
\]
For real positive r, J_n and Y_n cannot vanish simultaneously.
Thus every H_n(r) is nonzero; this is not an interior nonresonance
assumption. The Wronskian sign is consistent with
[DLMF 10.5.2–3](https://dlmf.nist.gov/10.5).

For each fixed integer n,
\[
 H_n(\rho)\sim \sqrt{2/(\pi\rho)}e^{i\rho-i\pi/4-i n\pi/2}.
\]
Dividing by the problem's \(e^{i\pi/4}/\sqrt{8\pi\rho}\) gives
\(-4i(-i)^n\), including the monopole phase. Thus
\[
 \lambda_n=H_n'/H_n,\quad
 (\mathcal B_rf)_n=-4i(-i)^n f_n/H_n(r),\quad
 (F_r)_n=4iJ_n(r)/H_n(r).
 \tag{P4.2}
\]
This uses the positive-real-argument leading term of
[DLMF 10.17.2, 10.17.5](https://dlmf.nist.gov/10.17).
For smooth data the outgoing solution map and density of Fourier
polynomials extend the coefficient identity to the whole far field;
one need not assume a large-radius expansion uniform in unbounded n.

Since \(H_{-n}=(-1)^nH_n\) and \(i^{-n}/(-1)^n=i^n\),
q_{r,-n}=q_{r,n}; also lambda_{-n}=lambda_n. These are even complex
coefficients, not a claim that q is real. Only the control coefficients
satisfy h_{-n}=conjugate(h_n).

In physical units q_phys=k q, Lambda_phys=k Lambda, curvature=k/r,
and velocities and accelerations are h/k and a/k. Hence
\[
 2(h/k)(k\Lambda)((h/k)(kq))
 +(k/r)(h/k)^2(kq)-(a/k)(kq)
 =2h\Lambda(hq)+h^2q/r-aq.
\]
The physical far field is the normalized one with the observation
direction rotated by O; there is no extra amplitude factor. MAIN003
explicitly declared normalized speeds and therefore does not have the
literal units defect previously found in C002.

## 3. Shape differentiation and all Fourier products

For the path rho=r+t h+t^2 a/2, twice differentiating the full zero
boundary at fixed theta gives
\[
 W=-hq,\qquad Z=-2h\,\partial_r W-h^2\partial_r^2U-aq.
\]
On the zero circle U_theta theta=U=0. The polar Helmholtz equation
therefore gives U_rr=-q/r. W is outgoing with boundary -hq,
so W_r=-Lambda(hq). Consequently
\[
 Z|_r=2h\Lambda_r(hq_r)+h^2q_r/r-aq_r.
 \tag{P4.3}
\]
The incidence is fixed in Eulerian coordinates. There is no missing
incident derivative. A radial graph at a circle has no tangential
first velocity, and the displayed acceleration is the acceleration
of that specified path, not a derivative of a changing normal chart.

For \(\mathcal R=F_2-F_6\),
\[
 D\mathcal R(h,g)=-\mathcal B_2(hq_2)+\mathcal B_6(gq_6),
\]
\[
 D^2\mathcal R[(h,g)^2]
 =\mathcal B_2(2h\Lambda_2(hq_2)+h^2q_2/2)
  -\mathcal B_6(2g\Lambda_6(gq_6)+g^2q_6/6).
 \tag{P4.4}
\]
These are the two actual field responses. In the nested trace
description the other field's original source is qplus=b-Lambda T,
not b. There is no inverse of an annular Dirichlet problem in (P4.4).

Put u=(A-iB)/2, so h_N=u and h_{-N}=bar u. The mean of h Lambda(hq)
is
\[
 \lambda_N\{2|u|^2q_0+(u^2+\bar u^2)q_{2N}\}.
\]
Here 2|u|^2=(A^2+B^2)/2 and u^2+bar u^2=(A^2-B^2)/2.
The AB terms cancel exactly using q_{-2N}=q_{2N}. It follows that
\[
 [D^2F_r(h,h)]_0
 =-\frac{4i}{H_0(r)}\left(\lambda_N+\frac1{2r}\right)
 \{(A^2+B^2)q_0+(A^2-B^2)q_{2N}\}.
 \tag{P4.5}
\]
Using \(H_N'=H_{N-1}-NH_N/r\) yields MAIN003 (4.7) exactly.
This recurrence is [DLMF 10.6.2](https://dlmf.nist.gov/10.6).
The q_{2N} term is retained; its neglect is not needed. Other q modes
remain in the other output coefficients.

The subscript 0 is the angular average. In contrast, the forward
value at d=e1 is the sum of all coefficients. No optical identity can
replace this mean calculation.

## 4. Rational phase bounds and every numerical tail margin

The full rational script was read before running a path-only adaptation.
Only its output filename changed; its wx protection remained. The
replay JSON is byte-identical to the author's JSON. All nine author
checks passed. A separate P BigInt program checked 17 consequences,
bases and preservation facts, including the numerical margins below.
The replay is not an independently written Bessel evaluator; the
mathematical series and interval rules were reconstructed separately.

For x=2,6 the J0 series and harmonic-number Y0 series have tails between
the partial sums through 28 and 29. Only the tails must decrease;
early alternating terms need not decrease. For all tail indices,
the harmonic ratio is at most \(2\cdot9/29^2<1\).
The Y0 sign in the script agrees with the complete integer series
in [DLMF 10.8.1–2](https://dlmf.nist.gov/10.8).
Machin's arctangent intervals have the proper next-term signs;
the positive logarithm remainder is bounded by a geometric majorant.
The gamma interval follows from the increasing
H_n-log(n+1) and decreasing H_n-log n sequences. Thus the script
encloses the entire series, not just its computed terms.

Writing \(M_r=J_0(r)^2+Y_0(r)^2\), the four rational rectangles give
\[
 -\Im D_2>
 \frac{16(.22)(.50)}{4(3.15)(.23^2+.52^2)^2}>\frac25,
\]
\[
 \Im D_6>
 \frac{16(.14)(.28)}{36(3.15)(.16^2+.30^2)^2}>\frac25,
\quad
 |D_r|=\frac8{\pi r^2 M_r}<3.
 \tag{P4.6}
\]
All terminating decimals here are exact rationals. The independent
finite-margin check uses BigInt cross multiplication.

Here is an expanded check of the all-order step. For 2<=r<=6, n>=127,
set \(L_n=(n-1)!(2/r)^n/\pi\). The finite negative singular part
of Y_n divided by -L_n is a positive sum with initial term 1.
The ratio of its jth to (j-1)th term, 1<=j<=n-1, is
\((r^2/4)/(j(n-j))\le1/14\). Its excess is <=1/13.

Let \(v_n=9^n/[n!(n-1)!]\) and \(\alpha=9/(n+1)\).
The absolute J_n term divided by L_n is <=pi v_n e^alpha.
For the regular/logarithmic Y_n part, use
\(|\psi(j+1)+\psi(n+j+1)|\le n+2j+2\) and
\((n+j)!\ge n!(n+1)^j\). The normalized bound is at most
\[
 v_n e^\alpha\{4+n+2+2\alpha\}.
\]
Together with J_n this is less than \(20(n+10)v_n\); in fact the
displayed constants have substantial slack. The claimed estimate
therefore includes both the real J part and all regular Y terms.

Keeping sufficiently many factors >=(n-1)/2 in the two factorials
gives \(n!(n-1)!\ge((n-1)/2)^{n-1}\). Hence
\[
 20(n+10)v_n\le180(n+10)[18/(n-1)]^{n-1}<1/1000.
 \tag{P4.7}
\]
At n=127 the base is 1/7. The ratio of consecutive bounds is less
than \(2\cdot18/n<1\), proving the uniform extension beyond the base.
Thus \(|H_n/(-iL_n)-1|\le1/13+1/1000<1/8\).
The same bound applies to both orders N and N-1 when N>=128.
It gives
\[
 |H_{N-1}/H_N|\le9r/[14(N-1)]<r/(N-1).
\]

Also |H0(r)|<1 at the two selected radii and
\[
 |H_{2N}(r)|\ge\frac7{8\pi}(2N-1)!3^{-2N}
 \ge\frac7{8\pi}(N/9)^N>N^2.
\]
The second inequality keeps the N factors N,...,2N-1. The ratio of
the last lower bound divided by N^2 at consecutive N is at least
\(N^2/[9(N+1)]>1\). Its N=128 base was checked exactly using pi<3.15.
This proves |e_{r,N}|<N^-2 uniformly.

The remaining relative error is at most
\[
 3\left\{\frac1{2N}+\frac{36}{N(N-1)}
 +\frac{1+1/(2N)+36/[N(N-1)]}{N^2}\right\}<3/100.
 \tag{P4.8}
\]
Every positive summand decreases with N. The N=128 inequality is
checked exactly. Therefore each wall has margin greater than
2/5-3/100=37/100>1/4 after applying the same functional -Im
to the inner Hessian and to minus the outer Hessian. This proves
the submitted joint N/4 estimate, including zero amplitudes without
division by their squared norm.

The residual mean calculation also checks:
\[
 \Im(F_2-F_6)_0
 <4(529/3029-196/1096)
 =-55600/3319784<-1/100.
 \tag{P4.9}
\]
It concerns the same actual seed, not a chosen target source.

## 5. Full first derivative and the precise topology of the failed estimate

The reciprocal Hankel estimate and the actual q formula give, for
all integer n,
\[
 |H_n(r)^{-1}|+|q_{r,n}|
 \le C_r (|n|+1)r^{|n|}/|n|!.
 \tag{P4.10}
\]
The same finite C_r covers the finitely many orders below 127 because
their H_n are nonzero. No numerical value for C_r is required by the
claimed existence of a finite K_*.

Write \(w_n=(|n|+1)r^{|n|}/|n|!\). For a shift N, the central sum
0<=n<=N satisfies
\[
 \sum_{n=0}^N w_n w_{n-N}
 \le (N+1)^2(2r)^N/N!.
\]
For n=N+j or n=-j, j>=1, use
(N+j)!>=N!j! and
(N+j+1)(j+1)<=(N+1)(j+1)^2. Their combined tail is at most
\[
 2(N+1)\frac{r^N}{N!}
 \sum_{j\ge1}(j+1)^2r^{2j}/(j!)^2 .
\]
The final sum converges. Thus the entire l1 Fourier norm, and hence
the L2 norm with its sqrt(2pi) factor, has MAIN003's bound
\(K_*(N+1)^2 12^N/N!\) times the Euclidean amplitude norm.
Both signs of the input and every output coefficient are included.

Suppose the proposed estimate (6.6) held on an open graph neighborhood
with one finite C_data. Fix any one band direction xi; the ray t xi
lies in this neighborhood for sufficiently small t. Twice
differentiability gives
\[
 \tfrac12\|D^2\mathcal R[\xi,\xi]\|_2
 \le C_{\rm data}\|D\mathcal R\,\xi\|_2^2.
 \tag{P4.11}
\]
By Cauchy–Schwarz, \(\|f\|_2\ge\sqrt{2\pi}|f_0|\).
For squared amplitude sum S>0, (P4.11) would imply
\[
 \frac{\sqrt{2\pi}}8 N S
 \le C_{\rm data}K_*^2(N+1)^4
            \frac{12^{2N}}{(N!)^2}S,
\]
which is impossible as N grows.

This order of limits is essential: first t->0 at fixed N, then
N->infinity. No uniform radius for all unscaled bands is asserted.
The usual C-infinity topology is a topological vector-space topology,
so its neighborhoods absorb each fixed smooth direction. Each fixed
C^{m+2} topology has the same property. The argument applies whenever
the proposed neighborhood has this property and contains these directions;
it is not a statement about an arbitrarily restricted subset of controls.
It does not refute a remainder estimate with a separate shape norm, or
one only on a specified family of already solved corrections.

## 6. Real accelerations, complete residual and current graphs

For constant speed,
\(d_r=[DF_r(1)]_0=8/(\pi rH_0(r)^2)=rD_r\).
Let A*=J2 J6+Y2 Y6 and B*=Y2 J6-J2 Y6. The rectangles imply
A*<-.1032<0 and B*>.1316>0. Since
\[
 d_2/d_6=3(H_0(6)/H_0(2))^2,
\]
the imaginary part is positive, so
\(\Delta=\Im(d_2\overline{d_6})>0\).
The real matrix with columns d2,-d6 has determinant exactly Delta.
Its solution for -Z0 is precisely MAIN003 (7.4), with both signs correct.

For a quantitative check of the displayed cost,
\[
 \Delta=
 \frac{-128A_*B_*}{12\pi^2 M_2^2 M_6^2}
 >
 \frac{128(.1032)(.1316)}
 {12(3.15)^2(.3233\, .1156)^2}>8.
\]
Together with |d2|<6 and |d6|<18 this gives the convenient coarse
consequence \((|d2|+|d6|)/\Delta<3\). The author's exact symbolic cost
was already sufficient; this arithmetic is a check, not a repair.

For any fixed smooth h,g these real accelerations produce genuine
smooth radial walls \(2+th+t^2a/2\), \(6+tg+t^2c/2\) for sufficiently
small t. Requiring each radial displacement to have supremum <1
preserves positive radii and a gap >2 in normalized units.
The second derivative is
\[
 D^2\mathcal R[(h,g)^2]+a\,DF_2(1)-c\,DF_6(1).
 \tag{P4.12}
\]
Its mean is zero. Its full function need not vanish. In particular
these accelerations do not cancel R(0) or D R(h,g).
The leading estimates a=-(N/2)(A^2+B^2)+O(S) and
c=-(N/6)(C^2+D^2)+O(S) follow by applying the fixed real inverse
to the exact pure-band mean, whose error after its N term is O(S).

For a nonconstant current graph \(x=r(\theta)e_r\), set
L=sqrt(r^2+r'^2), nu=(r e_r-r'e_theta)/L and
tau=(r'e_r+r e_theta)/L. Then e_r=(r/L)nu+(r'/L)tau.
Moving evaluation at the trial wall therefore contributes
\((r/L)\delta r\,b+(r'/L)\delta r\,T_s\).
The tangential term vanishes on an actual zero wall, but need not
vanish on a trial trace. Subtracting the two actual far-field
responses gives R002's stated extra
\(-\mathcal B(g\Lambda T+tT_s)\) in a radial trace-Newton equation.
This is a direct chain-rule reconstruction, not reliance on R's label.
The circular Hessian cannot be reused unchanged at a later graph.

Simultaneously translating a hypothetical pair changes its common
far field by \(e^{ik(d-\hat x)\cdot v t}\). Nothing here imposes a
fixed-F path, and no conclusion contradicts that covariance.

## 7. First unsupported implication and actionable consequence

There is no unsupported line identified in the four scoped submitted
claims. Their proof covers the complete field, although the curvature
test uses a finite-dimensional shape subspace.

The first unsupported *enlargement* is:
pure-band negative mean curvature => an obstruction for the actual
full real correction. Multiband and low-frequency cross terms in
MAIN003 (7.1) have not been assigned that sign. Real accelerations
already cancel the complex mean. Inferring full far-field equality
from that cancellation would be a second, different unsupported step.

An actionable input for the current 2/6 construction is to retain the
two real constant controls when evaluating its actual quadratic
response, and compute the complete remainder after their mean
compensation. Bound that remainder in the norm required by the
actual inverse, together with the shape displacement. The L2
linear-data norm alone cannot supply the quadratic bound.
The separate new P calculation gives a stronger pure-band benchmark
for this test, without supplying the actual Newton solution.

No original U/B/N or general N2/X2/X0/M result follows. R013 finite
fibers and all old restricted results retain their scopes. P001–003
remain immutable. No whole verifier or terminal gate was run.
This finite participating check does not close R014.

## 8. Reproduction and review boundary

Reconstruct (P4.1)–(P4.12), checking real Fourier conjugacy only for
the controls. Read the complete MAIN003 target and C001 §9 before
using the physical derivative. The exact script adaptation is recorded
in REPLAY_ADAPTATION_004.json; it changes only the output filename.
ARITHMETIC_CHECK_004.cjs checks the listed finite rational margins and
the replay identity. Its 17-check output is saved. Infinite-order
monotonicity and function-space arguments are the proof above,
not claims delegated to the script.

The saved scripts use wx; running them again at the same output names
would deliberately fail. For a new reproduction, use another explicit
fresh output path and record that adaptation. No protected author's
output was overwritten, and no denied tool call occurred in P004.
Three initial reads used nonexistent root-level paths; the supplied
input/ paths were then read. This was a path error, not a permissions
denial or search retry. One oversized combined display was truncated;
the entire carrying MAIN003 text was subsequently reread in complete
nontruncated chunks.

External formula identifiers are NIST-DLMF 10.5.2–3, 10.6.2,
10.8.1–2, and 10.17.2/5; arXiv identifiers do not apply.
Only their explicit Bessel formulas and outgoing convention are used.
No external uniqueness theorem or unpublished inverse is imported.
