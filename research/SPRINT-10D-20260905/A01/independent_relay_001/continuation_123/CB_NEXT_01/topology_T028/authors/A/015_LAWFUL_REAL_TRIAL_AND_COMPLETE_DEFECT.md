# A007: explicit real-wall trial on the SAME actual source object

AUTHOR_RESEARCH. Full current M005 and comparison001 were read. This is a bounded actual trial; no matched base, near-root, new radius, source density, incident, or inverse is selected.

## 1. Actual definitions and exact complex preimage

B is the fixed current ball R=7/k, V_B its actual original-p response, and A is the current smooth enclosing-origin material with cl(A) strictly inside B. Keep A's whole actual exterior U_A=p+s_A. Let material normals point into their own fluids and define

v=V_B|A, a=partial_nuA U_A,
F=U_A|B, b=partial_nuB V_B, tilde_b=partial_nuB U_A|B,
Lambda=Lambda_B^out, E=Tr_B P_A, G=G_B.

Here P_A is the COMPLETE outgoing exterior-A Dirichlet solution operator. V_B in G_A is its proved explicit mathematical continuation, not a physical field evaluated through unknown material. The sphere source at0 lies inside A. On G_A the difference V_B-U_A is outgoing with trace v on A, and hence

P_A v=V_B-U_A, Ev=-F,
tilde_b-b=Lambda F,
delta=f_A-f_B=G F.                                      (A15.1)

The exact A-only complex tangent preimage toward -F is a h=-v. It is generally NOT real geometry. No inverse is used below to choose a trial.

## 2. One fixed regularized real A trial, with its complete defect

Choose ONCE eta=k>0. Put

D_A=|a|^2+k^2,
alpha_A=Re(conj(a)v), beta_A=Im(conj(a)v),
h_A^0=-alpha_A/D_A.                                    (A15.2)

This is a real smooth normal velocity on the actual entire A, defined even where a=0. It is explicitly determined by the actual traces. Its COMPLETE residual against the complex preimage is

r_A=v+a h_A^0
   =[k^2 v+i a beta_A]/D_A.                            (A15.3)

No norm has yet been applied. Exactly,

Re(conj(a)r_A)=k^2 alpha_A/D_A,
Im(conj(a)r_A)=beta_A.                                 (A15.4)

The transverse phase defect is UNCHANGED by this real projection. At every normal zero a=0, h_A^0=0 and r_A=v; no zero case is discarded. Pointwise,

|r_A|^2=|v|^2-[(|a|^2+2k^2)/D_A^2]alpha_A^2.            (A15.5)

Thus it reduces this preimage modulus whenever alpha_A!=0, but it supplies no uniform contraction factor: the complete beta_A component and the regularization floor remain. Moreover E is a complex nonlocal transfer, so(A15.5) alone does not imply a smaller full outer residual.

For an A-only trial the exact derivative defects would be

dot F+F=-E r_A,
dot delta+delta=-G E r_A.                              (A15.6)

The actual source secant identity from M005, correctly normalized, gives

integral_A beta_A=k||delta||_2^2.

This old scalar relation is fully consistent with a quadratic Newton error and does not bound the STRONG full beta_A field from above. It is not used to claim nonlinear impossibility or a correction.

## 3. Couple B explicitly using its OWN actual b, not tilde_b

Define a second explicit real trial on the actual B:

D_B=|b|^2+k^2,
alpha_B=Re(conj(b)F), beta_B=Im(conj(b)F),
h_B^0=-alpha_B/D_B,
r_B=F+b h_B^0=[k^2 F+i b beta_B]/D_B.                  (A15.7)

Every normal zero b=0 is retained: h_B^0=0,r_B=F. The same pointwise real/transverse and modulus identities hold with(A,v,a) replaced by(B,F,b). This velocity uses only the current actual field data; it is not an unknown inverse output and does not require E r_A to be evaluated first.

Use the fixed half-step combination

h_A=h_A^0/2, h_B=h_B^0/2,
e=(r_B-E r_A)/2.                                       (A15.8)

There is no tuning parameter or scan. These are actual real smooth normal speeds. Their pointwise sizes satisfy

|h_A|<=|v|/(4k), |h_B|<=|F|/(4k).

For any fixed current smooth A with positive wall gap and source clearance, sufficiently small real time along these smooth normal speeds preserves embeddedness, source containment, nesting and all material/exterior topology. This is a legal infinitesimal trial, not a paid finite step of prescribed size: strong speed derivatives, reach and gap determine its allowed time. Fields for the deformed shapes are their own actual forward fields; the trial never evaluates old U_A inside its solid.

## 4. COMPLETE coupled trace and actual farfield defects

Substituting(A15.8) into the actual shape responses gives, without dropping any source term,

dot F=-E(a h_A)+tilde_b h_B
     =-F+e+h_B Lambda F,                               (A15.9)

dot delta=G[-E(a h_A)+b h_B]
         =-delta+G e.                                 (A15.10)

The distinction between b and tilde_b is essential. The moving-wall product h_B Lambda F is retained in the TRACE defect and is precisely subtracted by the actual outgoing transport when computing farfield motion. There is no assertion that dot F=-F or dot delta=-delta.

All of e is determined by the SAME source:

2e=[k^2F+i b beta_B]/D_B
   -E([k^2v+i a beta_A]/D_A).                          (A15.11)

Replacing this expression by an arbitrary desired trace or by an unbounded inverse would change the trial. The outgoing normal residual is always Lambda F; its derivative also contains the actual DtN shape variation (dot Lambda)F plus Lambda dot F. No full Cauchy estimate is inferred by considering only values.

## 5. One actual moving-B cost that this explicit trial does pay

The pointwise bound gives

|h_B Lambda F|<=|F||Lambda F|/(4k),

with no lower bound on |b| required. A strong bound can be stated with its derivative cost explicitly. Pull traces back to the unit sphere and use the full angular Sobolev norm with weights(1+l)^s over ALL l,m. The exact outgoing DtN eigenvalue is k h_l'(K)/h_l(K), K=7. The positive Hankel-modulus polynomial gives

Re[h_l'/h_l]=-(weighted mean of m+1)/K,
1<=weighted mean<=l+1,
Im[h_l'/h_l]=1/[K^2 |h_l(K)|^2]<=1.

Therefore

|k h_l'(K)/h_l(K)|<=k+(l+1)/R,
||Lambda F||_Hs<= (k+1/R)||F||_H(s+1).                 (A15.12)

This exact all-degree bound uses the printed positive modulus identity, not a hidden finite modal cutoff. Let c_B=conj(b)/(|b|^2+k^2), so h_B=-(1/2)Re(c_B F). For any fixed integer s>=3, ordinary product bounds on the compact sphere now give

||h_B Lambda F||_Hs
<= C_s(k+1/R)||c_B||_C(s+1)||F||_H(s+1)^2.             (A15.13)

The harmless factor1/2 is absorbed in C_s. The ONE derivative cost is displayed; no zero-loss Hs estimate is claimed. c_B is the known smooth ACTUAL sphere coefficient, denominator at least k^2. Its finite C(s+1) norm can be bounded without source fitting by the complete b series:

|b_l|<= (2l+1)K^(l+1)/[kR^2(2l-1)!!],

and the same factorial tail times polynomial angular-derivative weights. Thus the coefficient in(A15.13) is fixed by this B, k and s; it is not an unproved shape inverse. This pays a conditional strong quadratic bound for the mixed moving-B term FOR THIS TRIAL. It does not say ||F||_H(s+1) is small, control a finite deformation, or pay e.

## 6. First unsupported gain, after the full actual trial

The substantive unestimated term is e in(A15.11). The exact physical pairings only give integral beta_A=integral beta_B=k||delta||_2^2. They do not control the full phase-normal functions, their regularization floors at actual normal zeros, or their coherent difference after E. Equation(A15.5) is a local preimage decrease and cannot be propagated through the nonlocal complex E as a contraction.

For example even a first-order decrease of the complete farfield norm requires

Re <delta,G e> < ||delta||_2^2,

by(A15.10). No sign/bound for this SAME-field pairing has been obtained. A complete strong real-wall correction would require stronger source-coherent control of e together with(A15.13), the actual normal/DtN variation, geometry margins and nonlinear remainder. No actual near-root or uniform small-F stability is asserted.

Exactly one first open arrow remains: establish a useful source-specific STRONG gain bound for the ACTUAL coherent defect e in(A15.11), for these explicit lawful real trials (or a concretely better real trial on the same object). The original sources presently supplied do not pay it. This is missing evidence, not a theorem that no correction or matched pair exists.

## Reproducibility and evidence

Reproduce(A15.3)-(A15.5) by exact complex algebra at each actual wall point, without division by a or b; use Ev=-F to obtain(A15.9)-(A15.11); derive(A15.12) from the full positive Hankel polynomial and Wronskian; then apply the displayed Sobolev product estimate with its derivative loss. M005 provides the complete true-fluid source identities, while C121 A007/C008 provide nearest finite-update/shape scope. These standard tools are not claimed new. No numerical source evaluation, new radius, external search, inverse solve, optimizer, service request or reviewer is used.
