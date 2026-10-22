---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.3 Hilbert inversion and range closure: proofs of the limited inputs

The following arguments supply the functional-analytic steps instead of
leaving "Fredholm alternative" or "orthogonal closure" as unexpanded
premises. They apply to real or complex Hilbert spaces.

A closed subspace M has an orthogonal projection: the parallelogram law
shows that any sequence in M minimizing distance to a given x is Cauchy;
its limit m lies in M. Varying m by real, and in the complex case
imaginary, multiples of elements of M proves x-m perpendicular to M.
This proves (M^perp)^perp=M. It also proves Riesz representation.
For a nonzero continuous linear functional ell, take u perpendicular to
ker ell with ell(u)!=0. Every x minus ell(x)u/ell(u) lies in ker ell,
so ell(x)=(x,conjugate(ell(u))u/||u||^2) with a linear-first complex
inner product. The anti-linear version follows by conjugation. Thus
the bounded Hilbert adjoints and the isomorphism associated with a
positive form that defines an equivalent Hilbert norm both exist.

Let K be compact on a Hilbert space. Cover the image of its unit ball
by finitely many epsilon-balls and project onto the span of their
centers. This gives a finite-rank F with ||K-F||<1. Consequently

    I+K = (I+K-F)[I+(I+K-F)^{-1}F].

The first factor has a bounded inverse by its norm-convergent Neumann
series. Write J=(I+K-F)^{-1}F and E=range J, a finite-dimensional
subspace invariant under I+J. If I+J is injective, its restriction to
E is invertible. For each y solve (I+J)e=J y in E and put x=y-e;
then (I+J)x=y. This formula gives a bounded inverse. Thus an injective
compact perturbation of an isomorphism between the Hilbert space and
its anti-dual is an isomorphism, after the positive-form identification.
This is exactly the Fredholm implication used below. The printed
standard statement is also visible in CWGLS2012, Appendix introduction,
p.269, but the limited result here has been proved.

For any bounded real Hilbert operator T, y perpendicular to range T
is equivalent to T*y=0 by the defining adjoint equality. The projection
argument then gives closure(range T)=(ker T*)^perp, with closure in the
specified Hilbert norm. In particular this applies to complex L2
regarded as a real Hilbert space, not its complex-linear adjoint.

### 0.4 Smooth range closure: the precise separation argument

Let X be a real locally convex space and M a closed linear subspace.
If x is not in M, choose a continuous seminorm p (the maximum of a
finite number of defining seminorms, with positive weights) for which
delta=inf_{m in M}p(x-m)>0. Such a p exists because an open neighborhood
of x is disjoint from M. On X/M the quotient seminorm
p_bar([z])=inf_{m in M}p(z-m) has p_bar([x])=delta. The functional
ell(t[x])=t delta on the one-dimensional span is dominated by p_bar.

For completeness, the dominated real-linear extension step is as
follows. If ell<=p on a subspace Y and z is not in Y, choose a real c
between

    sup_{y in Y}(ell(y)-p(y-z))
          and inf_{y in Y}(p(y+z)-ell(y)).

The first quantity is no larger than the second: for any y1,y2 use
ell(y1+y2)<=p(y1+y2)<=p(y1-z)+p(y2+z). The bounds obtained at y=0
also show the displayed interval has finite endpoints. Setting
ell(y+t z)=ell(y)+t c gives an extension dominated by p for positive
and negative t, by rescaling these same inequalities. A maximal
extension obtained by the union of a chain (Zorn's lemma) has the whole
space as domain, since this step extends any proper subspace. Applying
it to p_bar and pulling back gives a functional L on X with L(M)=0,
L(x)=delta, and |L(z)|<=p(z). It is continuous. This proves the exact
locally convex separation needed below.

For a compact smooth wall, a distribution is, by definition, a
continuous linear functional on its smooth functions with their usual
seminorms. Every real continuous functional on complex smooth functions
has the form Re<conjugate(lambda),w>: if w=u+iv, set
T(u)=L(u), S(u)=L(iu), and lambda=T+iS. This also proves uniqueness.
Taking X to be the real or complex smooth target regarded as real,
the preceding separation argument proves the distributional transpose
criterion. No closed range, finite energy for a distribution, or
divisibility by a vanishing coefficient follows from it.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. Explicitly the pulled-back total
field solves a_t(u_t,z)=integral_(S_R)(partial_R p-Tp)conjugate(z);
this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The boundary estimates in Section 0.2 apply with bounds uniform for
small t: the pulled-back coefficients are uniformly positive and
bounded in each fixed smooth norm. In the equation for the difference
quotient, coefficient differences divided by t converge in every fixed
smooth norm. Starting with its H^1 convergence, the localized
Dirichlet estimates, successively at each derivative order, give
convergence in every fixed local smooth norm for the pulled-back
difference quotient. Outside the support of V_0 the equation has fixed
coefficients. In particular the bounded far-field map in Section 0.5
sends the differentiated outer trace to the uniform derivative of the
entire complex far field.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. The explicit locally convex separation proof in Section 0.4 gives
the smooth closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

By Section 0.5, W_f is H^1 on bounded truncations, has one common
H^{1/2} trace across Gamma_+, is zero on Gamma_-, and solves
L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Its normal
jump, exterior minus shell with nu_+, is -sigma in H^{-1/2}.
Apply the weak energy identity on G_- truncated by S_R, with W_f
as the test function and the surface source retained. The inner
trace is zero, so its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current

    Im(conjugate(U)partial_t U)
           =-(t^3/3) div_Gamma j_q+O(t^4).

Its divergence cancels the leading tangential phase current
t^2 j_q in the ordinary conservation law div Im(conjugate(U)grad U)=0.
Thus that conservation law retains, rather than deletes, the weighted
divergence in (14). If division by q fails at a critical zero, even
the global rewrite (14) is unavailable; the undivided (12) remains valid.

A minimal exact local test makes the loss in the proposed C054 transfer
explicit. In flat coordinates (y_1,y_2,t), choose a,b>0 with a+b<k and
put kappa_0^2=k^2-a^2, kappa_1^2=k^2-(b-a)^2,
kappa_2^2=k^2-(a+b)^2. The local fields

    U_0=exp(i a y_1) sin(kappa_0 t)/kappa_0,
    Z_0=( exp(i(b-a)y_1) sin(kappa_1 t)/kappa_1
                 +exp(-i(b+a)y_1) sin(kappa_2 t)/kappa_2 )/2

solve Helmholtz and vanish on t=0. Their normal derivatives satisfy
q_0 s_0=cos(b y_1), which is real. Nevertheless

    Im(U_0 Z_0)=-(ab/3)t^4 sin(b y_1)+O(t^6),

which is nonzero on appropriate collar points. This is only a local
logical countertest to boundary-phase-locking implying collar-phase-
locking. These fields are not claimed to be the original outgoing
plane response, a complete closed-wall example, or a physical pair.
No global counterexample-construction direction is opened.

## 8. What transfers and what is still missing

For historical comparison only, the source-control mechanism of C054
concerns the product U(z)G(x,z) with z in an open fluid source set: a real analytic identity there continues to infinity and
the unit-plane outgoing phase contradicts a fixed real line. Boundary
control instead samples q(y)partial_(nu_y)G(x,y) with y constrained to
the wall. Equation (12) shows exactly why the leading normal trace
does not carry that fluid identity. The genuine conclusion proved in
Section 5 uses a different argument: the backwards outgoing expansion
produces q^2, whose phase is controlled by the original incident plane.

The full cross-wall map A imposes yet another question. Its physical
constant annihilator is present even before any rank calculation, and
its full matching domain contains the smooth divisibility and critical
zeros of Section 3. An open dense rank-two subset of the fluid does
not force a specified complete two-dimensional zero wall to meet that
subset; a proper analytic zero set can contain a hypersurface. We have
not proved that the exceptional set does, or does not, contain the
actual Gamma_+ in a hypothetical pair.

For a radiating adjoint candidate, the first unsolved complete physical
pairing is the weighted expression in (9). The available complete-wall
Green identities give (16), with no factor f, and the actual plane
gives the single radiation zero (10). The collar equation gives a
signed transport term, not a nonnegative quantity forcing (9) to zero.
These are precise failed transfers, not a proof that a different
source argument cannot control that pairing.

Even a proof that A has only the expected finite cokernel, or that
real controls break equality at every outer point, would still be
infinitesimal control information. It would not eliminate an isolated
equal-data original pair. No same-data path is supplied by finite
fibers, the shape derivative, or the common translations. General
N, X, CB and SC uniqueness remain open.

## intuition
A single fixed physical incident plane forces a constant adjoint mode and full patch backscatter rank, while the complete real adjoint retains smooth divisibility, all shell resonances, and a still-unresolved weighted radiation pairing. This is an intermediate boundary-control result, not a uniqueness theorem.
