started_at_utc: 2026-10-11T08:24:53.584019+00:00
command: /home/ddd/.local/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.155.0
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12a10-9e44-78a0-99ea-7f5d5ad685a2
--------
user
Run_id: 20261011T082453Z_3999bdfa11b5. Statement: # Real boundary controls at an original nested matching pair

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
from finite fibers or derivatives.. Proof:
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

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, validate its cited sources, and write the verdict to the specified JSON file.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents .. /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
../expert_guidance/GUIDANCE.md
../delivery/inputs/materials/pharos_reference/AGENTS.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../delivery/inputs/materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../delivery/inputs/materials/research_archive/AGENTS.md
../materials/pharos_reference/AGENTS.md
../materials/research_archive/AGENTS.md
../materials/pharos_reference/agents/skills/main/math/route-plans/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/checkpoint/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/human-interaction/SKILL.md
../materials/pharos_reference/agents/skills/main/operation/allocate-workers/SKILL.md
../delivery/inputs/AGENTS.md
../delivery/inputs/expert_guidance/GUIDANCE.md
../stages/20261011T061631Z/baseline/live-before/AGENTS.md
../stages/20261011T061631Z/baseline/live-before/expert_guidance/GUIDANCE.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/AGENTS.md
../stages/20261011T061631Z/materials/sources/55379cd5eb470ddb617ee7ea6990067026218251/AGENTS.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/math/route-plans/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/checkpoint/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/human-interaction/SKILL.md
../stages/20261011T061631Z/materials/sources/aa0b72e4a7211311a3156ef7d993cd3be9f57445/agents/skills/main/operation/allocate-workers/SKILL.md
../stages/20261010T193451Z/inputs/baseline/AGENTS.md
../stages/20261010T193451Z/expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

exec
/bin/bash -lc 'cat ../fact_graph/facts/2abf707933a28273.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2abf707933a28273
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "AG2020-published", "authors": ["Annalena Albicker", "Roland Griesmaier"], "title": "Monotonicity in inverse obstacle scattering on unbounded domains", "year": 2020, "doi": "10.1088/1361-6420/ab98a3", "cited_for": "Lemma 2.1; (2.4)-(2.5) and scattering unitarity; Theorem 3.2(a,b,d,e); (3.5); separated-boundary transfer mechanism in Theorem 5.3(a). No Theorem 3.2(c) or Theorem 5.5 nonresonance substitution.", "grounding": "Task-specified exact published primary text; compared with task-specified March 2020 preprint. DOI web access failed; local original available.", "inspected_locations": "Published pp.3-7, 8, 12-15; source audit file records exact meanings and applicability.", "journal": "Inverse Problems 36, 085014", "local_pdf": "literature/papers/Albicker_Griesmaier_2020_published.pdf", "version": "Published version, 20 August 2020"}, {"key": "XXZ2017v1", "authors": ["Xiaoxu Xu", "Bo Zhang", "Haiwen Zhang"], "title": "Uniqueness in inverse scattering problems with phaseless far-field data at a fixed frequency", "arxiv": "1709.07878v1", "year": 2017, "cited_for": "Normalization and retained-kernel comparison: Lemmas 3.1,3.3(a),3.4(1,2),3.5, Theorem 3.7, Lemma 3.8(a), Theorem 3.9; reciprocity formula immediately before (4.8) for the supplementary opposite-row identity.", "grounding": "search_arxiv_theorems complete-statement query returned this paper; exact numbering checked in original. Current arXiv abstract page lists only v1.", "inspected_locations": "Section 3 printed pp.6-13 and reciprocity on p.14.", "local_pdf": "literature/papers/1709.07878v1.pdf"}, {"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorems 2.10, 2.15(s=0), 2.21 and 2.31 for exterior existence, bounded DtN and local H1 continuity; Lemmas 2.5–2.8 and proof of 2.4 for outgoing uniqueness and interior continuation; Appendix A.4 pp.279–281 trace/right inverse/duality/normal trace; compact embedding in proof of 2.27 p.126.", "grounding": "Complete-statement search_arxiv_theorems query for exterior DtN returned unrelated statements; exact published author source found through shared source audit and read directly. No arXiv identifier asserted.", "inspected_locations": "Printed pp.104–106,109–110,116–117,126–129,279–281 of the archived original, and displayed proofs/referrals; no claim to have read cited McLean/Costabel/Colton–Kress proofs.", "journal": "Acta Numerica 21, 89–305", "local_pdf": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf", "url": "https://people.bath.ac.uk/eas25/acta_numerica_final.pdf"}, {"key": "Hunter-PDE-Ch4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4: Elliptic PDEs", "cited_for": "Theorems 4.30–4.31, printed pp.114–116: zero-Dirichlet boundary H^(m+2) regularity with H^m forcing and retained L2 term; only the ancillary higher-boundary-norm assertion in proof §9. Interior and point estimates are derived in the addendum.", "grounding": "Primary mathematical theorem search for trace/regularity returned nonmatching papers; followed existing primary-source audit and read exact author original. No arXiv identifier or publication year is invented.", "inspected_locations": "Original author-hosted Chapter 4, Theorems 4.27–4.28 and proof pp.112–114, lower-order boundary proof and Theorem4.31 p.116, read through PDF reader. No local full-PDF archive or independently read deeper textbook proof is claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf"}]
---

## statement
Fix k>0 and d in the unit sphere S², before choosing the obstacles, and put
p(x)=exp(ik d·x). Let D₋ and D₊ be an original legal strictly nested CB pair:
each is a nonempty bounded open subset of R³ with smooth complete embedded
one-sided boundary Γ₋ or Γ₊; material, complete boundary, and own exterior
are connected; and closure(D₋) is compactly contained in D₊. No assumption is
made on a real-frequency interior eigenvalue or its multiplicity. Choose a
ball B_R centered at the origin with closure(D₊) compactly contained in B_R.
Translation of the center is unnecessary.

All angular integrals use ordinary surface area. All Hilbert inner products
are linear in their first slot. For each sign j, put
X_j=H^{-1/2}(Γ_j), Y_j=H^{1/2}(Γ_j), with sesquilinear dual pairing
⟨q,f⟩_j, linear in q, extending ∫Γ_j q conjugate(f).

Let Λ_j:X_j→Y_j be the real-frequency boundary single-layer operator with
kernel Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|). Its dual adjoint Λ_j^†:X_j→Y_j is
characterized by

    ⟨q,Λ_j r⟩_j = conjugate(⟨r,Λ_j^† q⟩_j).

Let Λ_{j,i} be the analogous operator with kernel exp(-|x-y|)/(4π|x-y|).
Let G_j:Y_j→L²(S²) send an exterior Dirichlet datum f to the FF4 far field
of its unique radiating solution w, namely

    w(rθ)=exp(ikr) (G_j f)(θ)/(4πr)+O(r^{-2}).

Define G_j^†:L²(S²)→X_j by

    ⟨G_j^† g,f⟩_j=(g,G_j f)_{L²(S²)}.

For θ∈S² let s_j(·;θ) be the radiating exterior Helmholtz solution
with boundary value −exp(ik x·θ) on Γ_j, and let F_j(·;θ,k) be its
FF4 far field. The far-field operator is
F_j g(ξ)=∫S² F_j(ξ;θ,k)g(θ)dθ. Define
H_j g=(∫S² exp(ik x·θ)g(θ)dθ)|Γ_j.

For f in Y₋, let w_f be its radiating exterior Dirichlet solution outside D₋,
and set P f=w_f|Γ₊. Thus P:Y₋→Y₊. Its dual adjoint P^†:X₊→X₋ is defined by
⟨P^†q,f⟩₋=⟨q,Pf⟩₊. The positive gap between the two original walls is used
in this definition and in its compactness; neither wall is replaced.

Set J=Λ_{+,i}, and give X=X₊ the Hilbert inner product

    (q,r)_J=⟨q,Jr⟩₊.

The positivity and coercivity of J make this an equivalent Hilbert norm;
J:X→Y₊ is an isomorphism. This imaginary-frequency map is the only layer
operator inverted below. Write * for ordinary Hilbert adjoints in this
normalized space and angular L², and define

    T=G₊J : X→L²(S²),                A₊=J^{-1}Λ₊^† : X→X,
    B=J^{-1}(Λ₊^†-PΛ₋^†P^†) : X→X,
    Δ=F₋-F₊,                         α=k/(8π²),
    S_j=I+iα F_j,                     C=S₊*Δ,
    B_c=B+iα A₊*T*T B,
    Q_b=(B+B*)/2,                     Q_c=(B_c+B_c*)/2.

Here S_j is the scattering operator, not a single-layer operator. Every
occurrence of T*, A₊*, B*, and B_c* uses the specified J inner product.

Fix any c with 0<c<1. For a=b,c, let E_a be the sum of all eigenspaces of
the bounded self-adjoint operator Q_a with eigenvalue strictly below c,
and let V_a=T E_a⊂L²(S²). The proof shows these spaces are finite dimensional.
Choose a J-orthonormal eigenbasis e_{a,1},...,e_{a,m_a} for E_a, with
eigenvalues λ_{a,l}<c, and put v_{a,l}=T e_{a,l}. The v_{a,l} need not be
orthonormal in angular L². In particular E_a includes the entire kernel
of Q_a, as well as its negative and sufficiently small positive eigenspaces.

Put A=Re C. Let V_ang be the angular span of all negative-eigenvalue
eigenvectors of the compact self-adjoint operator A. This is a different
construction from V_b and V_c.

Finally, define H_R:L²(S²)→H¹(B_R) and H_{R,0}:L²(S²)→L²(B_R) by
H_R g(x)=H_{R,0}g(x)=∫S² exp(ikx·θ)g(θ)dθ, with the indicated different
target norms. Here (h,z)_{H¹(B_R)}=∫_{B_R}(h conjugate(z)+∇h·∇conjugate(z))dx,
so the H¹ norm dominates the L² norm with constant one. The symbol δ_d means evaluation at d in the distributional
extension of smooth-kernel operators; it is never treated as an L² vector.
Write q_d=T*δ_d for the extension constructed in the proof, independently
of whether the two columns agree. Assertion 2 identifies it as W*p.

## Proposition

For every pair and every c specified above, the following assertions hold.

1. The actual operator differences factor as

       Δ=T B T*,              C=T B_c T*,

   and Q_b=I+K_b, Q_c=I+K_c with compact self-adjoint K_b,K_c on X.
   T is compact and injective. For A_b=Re Δ and A_c=Re C,

       (A_a g,g) ≥ c||T*g||_J²
          - Σ_{l=1}^{m_a}(c-λ_{a,l}) |(g,v_{a,l})|².                 (1)

   Thus the estimate is coercive on V_a^⊥. No real-frequency layer
   inverse or removal of a real-frequency kernel is used.

2. There is an explicitly constructed bounded operator W:X→L²(B_R),
   supported in an annulus outside closure(D₊), such that

       T=H_{R,0}* W,            T*=W* H_{R,0}.                       (2)

   Consequently V_b,V_c, and V_ang are contained in range(H_R*) and
   consist of smooth angular functions. For any finite-dimensional
   V⊂L²(S²), the exact closure criterion is

       p ∈ closure_{H¹(B_R)} H_R(V^⊥)
       ⇔ v(d)=0 for every v∈V∩range(H_R*).                           (3)

   Point evaluation in (3) refers to the smooth representative supplied
   by range(H_R*). For any of the three actual spaces above, the
   intersection in (3) is the whole space. If this condition holds,
   approximating densities can be chosen with integral exactly one.
   No bound or unit normalization of their L² norms is asserted.

3. Suppose the prescribed columns agree: Δδ_d=0. Put

       q_d=T*δ_d=W*p ∈ X.

   Then

       Λ₊^†q_d=p|Γ₊,       q_d≠0,
       Bq_d=0,             B_cq_d=B_c*q_d=Q_cq_d=0.                 (4)

   In particular q_d belongs to E_c. The angular function v_d=Tq_d
   belongs to V_c and satisfies

       v_d(d)=||q_d||_J²>0.                                        (5)

   It is a concrete obstruction to source-preserving approximation:

       inf_{g∈V_c^⊥} ||p-H_Rg||_{H¹(B_R)}
           ≥ ||q_d||_J² / ||Wq_d||_{L²(B_R)} > 0.                   (6)

   For the bare comparison, e_b=projection_{E_b}q_d is nonzero and
   v_b=T e_b has v_b(d)=||e_b||_J²>0; the analogous lower bound holds
   with e_b in place of q_d and numerator ||e_b||_J². Thus switching
   back to the bare strict-coercivity estimate does not restore the
   prescribed source.

   This failure is not an artifact of an overlarge choice T E_a: for
   any finite-dimensional V supporting a lower bound
   (A_a g,g)≥c₀||T*g||_J² on V^⊥ with c₀>0, the matching hypothesis
   implies p∉closure_{H¹}H_R(V^⊥).

4. Under the same matching hypothesis, every member of V_ang vanishes
   at d. There are therefore mass-one densities g_n∈V_ang^⊥ with
   H_Rg_n→p in H¹(B_R). They satisfy

       T*g_n→q_d≠0,          (A g_n,g_n)→0.                         (7)

   On V_ang^⊥ the form of A is nonnegative. It cannot satisfy a positive
   lower bound c₀||T*g||_J² there for any c₀>0 in the matching case.
   In particular V_c is not contained in V_ang under that hypothesis:
   (5) separates the two spaces. All kernels are still present.

5. Source restrictions supplied by (1) can be stated without a closure
   shorthand. In particular, if v_{b,l}(d)=0 for all l, then

       Re(F₋(d;d,k)-F₊(d;d,k)) ≥ c||q_d||_J²>0.                    (8)

   Hence such a pair is distinguished by the prescribed wave. The
   corresponding condition for V_c also excludes equal columns.
   These are explicitly scoped spectral-evaluation conditions on the
   actual pair. No assertion is made that general CB geometry forces
   either condition.

The proposition limits this specific finite-codimension transfer: strict
coercivity blocks the hypothetical matching source, while the weaker
nonnegative angular estimate admits it with a surviving zero mode. It
neither realizes a matching pair nor rules out a different source-sensitive
estimate. The general uniqueness target remains unresolved.

## proof
### 1. Precise exterior-scattering inputs and their applicability

The following inputs are the sound-soft specialization of Annalena Albicker
and Roland Griesmaier, *Monotonicity in inverse obstacle scattering on
unbounded domains*, Inverse Problems 36 (2020), 085014, DOI
10.1088/1361-6420/ab98a3, published version (not the March preprint).
They apply to bounded Lipschitz obstacles with connected complete exterior
in dimensions two and three. Our complete smooth obstacles satisfy these
hypotheses. No internal Dirichlet nonresonance is imposed in the parts used.

* Lemma 2.1, pp.3–4, and the exterior solution framework: each f∈H^{1/2}(Γ)
  has a unique radiating exterior Helmholtz solution. Bounded dependence
  in H¹ on bounded exterior subdomains follows from the exterior
  representation and bounded DtN map detailed below; it is not presented here as a separate verbatim clause
  of Lemma 2.1. Interior elliptic regularity gives higher norms away from
  the wall. The paper uses this solution framework and regularity in the
  proof of Theorem 5.3(a), p.13, for separated-boundary compactness.
* Equation (2.4), p.4, uses 1/(4π) in dimension three, exactly FF4.
  Equation (2.5) and the paragraph following it state unitarity of
  I+2ik|C₃|²F=I+ikF/(8π²), with no interior nonresonance restriction.
* Theorem 3.2(a),(b),(d),(e), p.5, gives
  F_j=-G_jΛ_j^†G_j^†; compactness and injectivity of G_j with dense range;
  self-adjoint positivity and coercivity of Λ_{j,i}; and compactness of
  Λ_j-Λ_{j,i}:X_j→Y_j. Theorem 3.2(c), the part concerning a real layer
  inverse, is not used.
* Equation (3.5), pp.6–7, gives H_j=Λ_j^†G_j^†. To check the constant
  directly, the far field of the single-layer potential is
  ∫Γ_j exp(-ikθ·y)q(y)dS_y in FF4. Thus H_j^†=G_jΛ_j by exterior
  uniqueness, and taking dual adjoints gives the stated identity.

The same operators occur in Xiaoxu Xu, Bo Zhang, and Haiwen Zhang,
*Uniqueness in inverse scattering problems with phaseless far-field data
at a fixed frequency*, arXiv:1709.07878v1, §§3.1–3.2. Their Lemma 3.3(a),
Lemma 3.4(1),(2), and Lemma 3.5 preserve the interior kernels. Their far
field has coefficient 1/r, so F_here=4πF_there and G_here=4πG_there;
their -4πGΛ^†G^† factorization becomes exactly the factorization above.
Their scattering coefficient ik/(2π) becomes ik/(8π²). Their Theorem 3.7,
Lemma 3.8, and Theorem 3.9 control the spectral tail, not a prescribed
angular point evaluation. They are contextual checks, not additional
black-box steps in this proof.

For clarity about the standard norm identifications: choose any original
Hilbert Riesz map J₀:X₊→Y₊ satisfying ⟨q,J₀r⟩=(q,r)_{X₊}. Then
J₀^{-1}J is bounded positive self-adjoint and bounded below. Its range is
closed; the orthogonal complement of its range is its zero kernel, so
the range is also dense. It is onto. This proves the asserted isomorphism
property of J and equivalence of the J norm, without making a claim about
Λ₊ or Λ₋ at the real wave number.

For later use of exterior continuity, Chandler-Wilde, Graham, Langdon,
and Spence, Acta Numerica 21 (2012), Theorems 2.15, 2.21 and 2.31
supply the bounded exterior DtN map N_ext:H^{1/2}→H^{-1/2}, the
representation w_f=D_k f−S_k N_ext f by volume layer potentials,
and boundedness of these potentials into local H¹. Hence
||w_f||_{H¹(K)}≤C_K||f||_{H^{1/2}} for every fixed bounded exterior
truncation K. The complete definitions, source locations, and applicability
checks, including the absence of an interior eigenvalue restriction, are
in Source Addendum A below. Differentiated kernels away from the wall
or the interior estimates in Addendum B give every fixed higher norm
on separated annuli. This supplies exterior continuity without an
unspecified radiation-condition graph.

### 2. The two-obstacle factorization is a direct identity

Because Γ₊ is a positive distance outside closure(D₋), local regularity
makes P bounded into H^s(Γ₊) for every fixed s. The embedding into
H^{1/2}(Γ₊) is compact. The solution outside D₋ and the solution outside
D₊ with datum Pf coincide outside D₊ by exterior uniqueness. Therefore

    G₋=G₊P,                 G₋^†=P^†G₊^†.

Substitution into the two exact factorizations gives

    Δ=G₊(Λ₊^†-PΛ₋^†P^†)G₊^†.                                   (9)

In particular this is not subtraction of two one-sided inequalities.
From the adjoint definitions,

    (G₊^†g,q)_J=⟨G₊^†g,Jq⟩=(g,G₊Jq)=(g,Tq),

so T*=G₊^† exactly. Equation (9) is Δ=TBT*. The operator
A₊=I+J^{-1}(Λ₊^†-J) is identity plus compact. The term
J^{-1}PΛ₋^†P^† is compact, and hence B=I+compact and Q_b=I+K_b.
T is compact and injective because J is an isomorphism and G₊ has those
properties. None of these arguments divides by Λ₊, Λ₋, or a shell operator.

### 3. Unitarity repairs the adjoint column, with an explicit correction

Both S₊ and S₋ are unitary. As a useful check on normalization, a smooth
Herglotz wave has outgoing and incoming radial coefficients
2πg(θ)/(ik) and -2πg(-θ)/(ik), respectively. Its outgoing coefficient
after scattering is (2π/(ik))(I+ikF/(8π²))g. Conservation of flux gives
the stated unitary normalization.

Since F₊=-T A₊T*,

    C=(I-iαF₊*)Δ
      =(I+iαT A₊*T*)TBT*=T(B+iαA₊*T*T B)T*=TB_cT*.               (10)

T*T is compact, so B_c=I+compact and Q_c=I+K_c. In particular the
exceptional middle operators of the bare and corrected comparisons have
been defined separately; their spectral spaces are not identified.

Set U=S₊*S₋, which is unitary. Then

    C=(U-I)/(iα),
    C*=S₋*Δ=Δ*S₊,                  C=Δ*S₋.                         (11)

Thus C is normal and has the usual optical identity C-C*=iαC*C.
All far-field kernels are smooth in both angular arguments. Identity plus
such an operator acts continuously on angular distributions. Identities
(9)–(11) extend to δ_d by distributional continuity (or by smooth cap
approximations). If Δδ_d=0, (11) gives Cδ_d=C*δ_d=0 without any claim
about another measured incidence.

More explicitly, with f=F₋δ_d=F₊δ_d, the lawful adjoint relation is

    Δ*(δ_d+iαf)=0,
    Δ*δ_d=-iαΔ*f,                (Re Δ)δ_d=-(iα/2)Δ*f.             (12)

The bare adjoint column Δ*δ_d=0 does not follow from this calculation.
Neither equality of other columns nor equality of Green kernels was used.

For completeness, actual sound-soft reciprocity adds a different adjoint
column. The identity F_j(θ;η,k)=F_j(-η;-θ,k) is stated and applied in
Xu–Zhang–Zhang, arXiv:1709.07878v1, p.14, immediately before (4.8).
It is unchanged by the common FF4 rescaling. Under Δδ_d=0 it gives

    (Δ*δ_{-d})(θ)=conjugate(Δ(-d;θ))
                 =conjugate(Δ(-θ;d))=0.                           (12a)

This is an adjoint row consequence, not Δδ_{-d}=0. It is not needed for
the proposition. In particular it does not replace either of the distinct
middle operators Q_b,Q_c by the other.

### 4. An actual finite-dimensional exception, with the correct projection

We record the small spectral argument used here. If Q=I+K with K compact
self-adjoint on a Hilbert space and 0<c<1, the eigenspaces of Q below c
have finite total dimension. Otherwise choose infinitely many orthonormal
eigenvectors; their K eigenvalues have absolute value greater than 1-c,
contradicting compactness. On the orthogonal complement of their span,
(Qx,x)≥c||x||². To see that no negative direction below c is omitted,
compress K to that complement. If its Rayleigh infimum is below c-1<0,
a minimizing unit sequence has a weak limit x and K converges strongly
along the sequence. The infimum is (Kx,x); its negativity forces ||x||=1,
since normalization of a shorter x would give a smaller quotient. Varying
x gives an eigenvector below c-1, a contradiction. This also covers a
negative eigenvalue of infinite multiplicity, which compactness excludes.

Apply this argument to Q_b and Q_c. Splitting q=T*g orthogonally into
E_a and E_a^⊥ yields

    (Q_aq,q)_J
      ≥ c||q||_J²-Σ_l(c-λ_{a,l})|(q,e_{a,l})_J|².

But (q,e_{a,l})_J=(g,T e_{a,l})=(g,v_{a,l}), which proves (1).
In particular g⊥T E_a means exactly T*g⊥E_a in the J inner product.
The correct angular exception is the image T E_a. Taking arbitrary
preimages of middle eigenvectors under G₊^† would not prove this implication.

### 5. A bounded volume-source representation of T

Choose radii r₀<r₁<R with closure(D₊)⊂B_{r₀}. Let η be a smooth radial
cutoff equal to zero on B_{r₀} and one outside B_{r₁}. For e∈X, let w_e
be the radiating exterior solution with datum Je on Γ₊. The function
ηw_e extends by zero to all of R³. Define

    W e=-(Δ_x+k²)(ηw_e)
        =-2∇η·∇w_e-(Δ_xη)w_e.                                    (13)

It is supported in r₀<|x|<r₁. Exterior continuous dependence and local
regularity show ||We||_{L²}≤C||e||_J; W is linear and bounded.
Since (Δ_x+k²)Φ_k=-δ, both ηw_e and Φ_k*(We) solve the same global
inhomogeneous equation and are outgoing. Their difference is an entire
outgoing homogeneous solution and is zero by the exterior uniqueness
and continuation underlying the cited scattering framework. Thus

    T e(θ)=G₊Je(θ)=∫_{B_R} exp(-ikθ·x)We(x)dx.

This is (2). It also proves smoothness of T e and boundedness of every
fixed angular derivative. If I:H¹(B_R)→L²(B_R) is the bounded embedding,
H_{R,0}=I H_R and T=H_R* I* W. Thus range(T)⊂range(H_R*), with the
Sobolev/Riesz identification I* explicitly accounted for. I* is determined
by (h,I*f)_{H¹}=(Ih,f)_{L²} for all h∈H¹; equivalently it is the weak
Neumann solution operator for 1-Δ_x on B_R.

The same cutoff construction for G₊ alone shows that G₊^†δ_d is defined
as an element of X, and (2) identifies this element as W*p. Passing to
the limit in H₊=Λ₊^†G₊^† gives

    Λ₊^†q_d=p|Γ₊.

Since the smooth function p has modulus one, this trace is not zero and
q_d≠0. No injectivity of Λ₊^† has been asserted or needed.

### 6. The exact source-approximation criterion and the mass normalization

For z∈H¹(B_R), the angular function H_R*z has the smooth representative

    (H_R*z)(θ)=(z,exp(ikx·θ))_{H¹(B_R)}.

Differentiating this expression in θ is legitimate because the domain is
bounded and all derivatives of the plane are bounded there. In particular

    (p,z)_{H¹}=conjugate((H_R*z)(d)).                               (14)

The orthogonal complement of closure H_R(V^⊥) consists exactly of the
z for which H_R*z∈V: this follows by writing
(H_Rg,z)=(g,H_R*z) for every g∈V^⊥. Orthogonal projection onto a closed
Hilbert subspace then proves (3) from (14). This criterion retains the
entire dual nullspace; if H_R*z=0, (14) already gives (p,z)=0.

For an arbitrary finite V satisfying (3), take any sequence h_n∈V^⊥
whose Herglotz fields converge to p in H¹. The difference of those fields
and p solves Helmholtz on B_R. The interior point estimate at the center
therefore gives ∫h_n=H_Rh_n(0)→p(0)=1. Dividing h_n by its nonzero
mass for sufficiently large n preserves V^⊥ and the H¹ limit and gives
mass exactly one. This also proves the mass assertion for a finite V
whose members themselves need not have smooth representatives.

For the constructive sufficiency used in this candidate, assume V is
finite dimensional, smooth, and each v∈V vanishes at d. Let ρ_ε be
smooth, nonnegative densities of mass one supported in shrinking spherical
caps about d. Then H_Rρ_ε→p uniformly with each fixed spatial derivative,
and hence in H¹(B_R). For an angular orthonormal basis u₁,...,u_m of V,

    (ρ_ε,u_l)→conjugate(u_l(d))=0.

It follows that h_ε=(I-projection_V)ρ_ε still has H_Rh_ε→p, and its
mass m_ε=∫h_ε tends to one. For all sufficiently small ε put
g_ε=h_ε/m_ε. These densities belong to V^⊥, have mass exactly one,
and give H_Rg_ε→p. The normalization is by mass, never by L² norm.
The cap L² norms diverge; subtraction of terms tending to zero and
division by m_ε→1 do not change that fact.

Conversely, for e∈X with v=Te∈V, (2) implies

    (H_Rg,We)_{L²}=(g,v)=0              for g∈V^⊥,
    (p,We)_{L²}=(q_d,e)_J=conjugate(v(d)).                          (15)

Thus a nonzero v(d) is an obstruction to every possible sequence in
V^⊥, not merely to the naive projection of one chosen cap sequence.

### 7. Matching forces the strict-coercivity obstruction

Suppose Δδ_d=0. Equation (9), or cap limits and (2), gives T Bq_d=0;
injectivity of T implies Bq_d=0. Equations (10)–(11) similarly give
B_cq_d=B_c*q_d=0, so Q_cq_d=0. Since c>0, q_d∈E_c. Taking e=q_d in
(15) proves (5). For g∈V_c^⊥, the Cauchy–Schwarz inequality gives

    ||p-H_Rg||_{H¹} ||Wq_d||_{L²}
       ≥ |(p-H_Rg,Wq_d)_{L²}|=||q_d||_J².

The denominator is positive: Wq_d=0 would give Tq_d=0 by (2), then
q_d=0. This proves (6).

For the bare comparison, (Q_bq_d,q_d)_J=Re(Bq_d,q_d)_J=0. If
projection_{E_b}q_d were zero, the coercive estimate on E_b^⊥ would
give 0≥c||q_d||_J², impossible. Thus e_b≠0 and
(q_d,e_b)_J=||e_b||_J². Equations (15) and Cauchy–Schwarz prove the
claimed bare obstruction and lower bound.

The finite correction terms can also be seen without a closure argument.
At the prescribed point the limit of (1) is

    Re C(d,d) ≥ c||q_d||_J²
                     -Σ_l(c-λ_{c,l})|v_{c,l}(d)|².                (16)

Under matching, q_d is entirely in the zero eigenspace of Q_c. For every
eigenbasis above, v_{c,l}(d)=0 when λ_{c,l}≠0, and

    Σ_{λ_{c,l}=0}|v_{c,l}(d)|²=||q_d||_J².

Thus the retained zero-mode correction in (16) cancels the coercive term
exactly. It cannot be dropped as a harmless finite-dimensional error.

For the assertion about any other strict-coercivity exception V, suppose
H_Rg_n→p with g_n∈V^⊥. Equation (2) gives T*g_n→q_d≠0. For a=b the
limiting quadratic form is Re(Bq_d,q_d)_J=0; for a=c it is
(Q_cq_d,q_d)_J=0. The presumed lower bound would give
0≥c₀||q_d||_J², a contradiction. This comparison does not require
identifying V with T E_a or assuming that its members are smooth.

### 8. The nonnegative angular space permits approximation but keeps the kernel

By (1), A is positive on V_c^⊥. Its negative eigenspace is therefore
finite dimensional: more than dim(V_c) mutually orthogonal negative
eigenvectors would have a nonzero linear combination in V_c^⊥, where
their strictly negative form contradicts (1). Compact self-adjointness
and the negative-Rayleigh-quotient minimization argument of Section 4
show that A is nonnegative on V_ang^⊥.

If Aψ=λψ with λ<0, then

    ψ=λ^{-1}T Q_cT*ψ ∈ range(T).

This proves V_ang⊂range(T), including its smoothness and the range
condition in (3). Under matching Aδ_d=0 by (11), and self-adjointness
gives λ conjugate(ψ(d))=(δ_d,Aψ)=(Aδ_d,ψ)=0. Hence ψ(d)=0.
Section 6 supplies mass-one g_n∈V_ang^⊥ with H_Rg_n→p.

Equation (2) gives T*g_n→W*p=q_d in X. The exact middle factorization
gives, even though ||g_n||_{L²} is unbounded,

    (A g_n,g_n)=(Q_cT*g_n,T*g_n)_J→(Q_cq_d,q_d)_J=0.

This proves (7) and rules out a positive coercive lower bound on
V_ang^⊥ in the matching case. Since every function in V_ang vanishes
at d but Tq_d does not, V_c is not contained in V_ang. No assertion
that either angular space is the full shell eigenspace has been made.

### 9. Continuity of the quantities actually used; scoped source consequence

If H_Rg_n→p in H¹(B_R), the incident trace on either original wall
converges in H^{1/2}. Since the difference of incident fields solves the
homogeneous Helmholtz equation on B_R, interior estimates improve this
to convergence in every fixed higher norm on a neighborhood of the walls.
The corresponding exterior scattered fields converge in local H¹ by
the exterior solution estimate; their far fields converge because
F_jg_n=-G_j H_jg_n. Normal traces converge in H^{-1/2} by the weak
Green formula for Helmholtz solutions, and in higher norms when the
higher incident trace regularity is used. P and all bounded layer maps
in (9) are continuous in their stated spaces.

Most importantly, T*g_n converges by the bounded map W* in (2).
Consequently both diagonal quadratic forms in (1) converge via their
middle factorizations. Convergence of Δg_n alone would not justify a
diagonal pairing with unbounded g_n, so it has not been used that way.

Apply (1) for the bare comparison to smooth caps about d and use the
middle factorization to pass to the limit. The left side tends to
Re Δ(d,d). If all v_{b,l}(d) vanish, the finite correction terms vanish,
giving (8). The corrected version uses C(d,d) in the same calculation.
These conclusions require the stated evaluations of the actual spaces;
finite dimensionality alone does not establish those evaluations.

This completes the proof of the proposition.

## Coverage and the remaining N arrow

The operators above use both complete original obstacles and only the
known zero column as data. They keep all real-frequency kernels. The
conditional obstruction is specific to these physical boundary and
scattering maps; it is not an abstract Hilbert-space example offered as
a realization of a shell. In particular (5), (6), and the exact
zero-mode payment in (16) are additional mathematical content beyond
rewriting a source as a member of a finite-dimensional range.

The remaining uniqueness issue is still to exclude Bq_d=0 for the actual
fixed unit source by further geometric or source information. In the
matching case this is exactly the original zero-column condition because
T is injective. The present construction supplies no new reason that a
general nonsymmetric CB pair cannot have that condition. Requiring the
strict-coercivity exception to vanish at d would exclude it, but that is
a new hypothesis, and the matching hypothesis instead produces the
explicit nonvanishing vector (5). Removing only negative angular modes
does not remove q_d. The probe therefore identifies a concrete limitation
of the proposed transfer and leaves general N/CB/SC open.


## Inspected scattering-source register and scope audit

## Load-bearing source register

**AG2020-published.** Annalena Albicker and Roland Griesmaier,
*Monotonicity in inverse obstacle scattering on unbounded domains*,
Inverse Problems 36 (2020), 085014 (27 pages),
DOI 10.1088/1361-6420/ab98a3.

The original inspected files are
../../literature/papers/Albicker_Griesmaier_2020_published.pdf and the
already extracted sibling .txt. Read directly the 17:08Z author round: setup §2;
Lemma 2.1 and its proof; (2.4)–(2.5) and the scattering-operator paragraph;
Theorem 3.2(a–e) and its proof reference; (3.5); Theorem 4.1 and its full
proof with Lemmas 4.2–4.3; Lemma 5.2; Theorem 5.3 and its full proof;
Theorem 5.5, Remark 5.6, and the opening proof showing the extra spectral
hypotheses. The paper header records received 11 March, revised 17 May,
accepted 2 June, and published 20 August 2020.

The complete relevant imports and applicability checks are:

1. Lemma 2.1, printed pp.3–4: on the exterior of the indicated bounded
   Lipschitz obstacle with connected complement, H^{1/2} Dirichlet data
   (and H^{-1/2} Neumann data for the paper's other component) have a
   unique radiating weak Helmholtz solution. Only the pure Dirichlet case
   is used. Our full smooth obstacles satisfy these hypotheses. Bounded
   dependence and separated-boundary regularity are derived/used as
   explained in candidate proof §§1–2, not misquoted as verbatim extra
   clauses in Lemma 2.1.
2. Equation (2.4) and the paragraph after (2.5), p.4: in dimension three
   the coefficient is 1/(4π), and I+2ik|1/(4π)|²F is unitary. Hence the
   exact coefficient in this project's angular L² normalization is
   α=k/(8π²). All angular measures here are ordinary surface measure.
   Neither unitarity nor exterior solvability imposes interior
   Dirichlet nonresonance.
3. Theorem 3.2(a),(b),(d),(e), p.5: F=-GΛ^†G^†; G is compact, injective,
   and has dense range; Λ_i is self-adjoint and coercive as a map
   H^{-1/2}→H^{1/2}; Λ-Λ_i is compact in those spaces. Candidate §1
   expands the operators and all adjoints. The proof in the original
   paper points to its reference [31], Lemmas 1.13–1.14 and Theorem 1.15.
   That reference is recorded as the paper's proof source, not falsely
   reported as a book independently read the 17:08Z author round. The real-frequency
   inverse in 3.2(c) is deliberately not an import.
4. Equation (3.5), pp.6–7: H^†=GΛ, equivalently H=Λ^†G^†, with the
   sesquilinear Sobolev duality used by the paper. The candidate also
   derives this identity directly from the single-layer far field and
   exterior uniqueness. It is not inverted at the real wave number.
5. Theorem 5.3(a) proof, p.13: the separated-boundary trace of an exterior
   solution is compact and intertwines the two boundary-to-far-field
   maps. The candidate uses this mechanism for the actual strict nesting
   and derives the nested difference directly. It does not subtract
   same-direction inequalities for two obstacles.

The source's Theorem 4.1 concerns localized sequences avoiding an arbitrary
finite angular space; it does not prescribe their Herglotz limit as p.
Theorem 5.3 concerns the form Re F+H_B*H_B for an interior test domain,
not the bare two-obstacle difference. Both were inspected for their
mechanism, and neither is silently substituted for the candidate's
two-obstacle calculation. Theorem 5.5 has explicit internal nonresonance
assumptions even in its pure Dirichlet specialization; it is not used.

The p.13 preimage description of the finite angular exception does not
by itself prove the needed orthogonality implication. Candidate §4 fixes
the issue with the actual image V=T E and the exact equality
(T*g,e)_J=(g,Te), after using J=Λ_{+,i} as the trace-space Riesz map.
This is an audit of that proof interface, not a claim that the published
shape characterization is false.

**AG2020-preprint (comparison only).** The inspected local files are
../../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.pdf and .txt.
The cover says March 2020 and the mathematical title page says
11 March 2020. Theorem 3.2 and the complete relevant Theorem 5.3(a)
argument were compared the 17:08Z author round. The finite-preimage wording is also
present there. No preprint statement replaces the published version.

**XXZ2017v1.** Xiaoxu Xu, Bo Zhang, and Haiwen Zhang,
*Uniqueness in inverse scattering problems with phaseless far-field data
at a fixed frequency*, arXiv:1709.07878v1 (22 September 2017).
Original files: ../../literature/papers/1709.07878v1.pdf and .txt.
Read directly the 17:08Z author round: §3 including Lemma 3.1, Remark 3.2, Lemmas
3.3–3.5 and proofs, Theorem 3.7 and full proof, Lemma 3.8, Theorem 3.9
and proof; also the reciprocity formula on p.14 immediately before (4.8).

Its sound-soft setting is a bounded C² obstacle with connected complete
exterior, covered by the original smooth pair. The data-to-pattern G maps
H^{1/2} boundary data to the coefficient of exp(ikr)/r. Lemma 3.3(a)
states F_old=-4πG_old Λ^†G_old^†; Lemma 3.4(1),(2) states imaginary-layer
coercivity and compact real-minus-imaginary difference; Lemma 3.5 keeps a
finite far-field kernel. Since F=4πF_old and G=4πG_old,

    4π(-4πG_oldΛ^†G_old^†)=-GΛ^†G^†.

The old scattering coefficient ik/(2π) likewise becomes ik/(8π²).
Theorem 3.7 assumes a compact normal operator with a coercive-plus-compact
middle factor and finite kernel of the exterior adjoint; it obtains only
a finite number of bad-sign eigenvalues. Lemma 3.8 and Theorem 3.9 give
the sound-soft real-part and normalized spectral-tail consequences.
None of those results controls evaluation at the fixed d, so they are
comparison/context, not black boxes for source separation.

The exact reciprocity statement used only in candidate (12a) is
F(θ;η,k)=F(-η;-θ,k) for all θ,η∈S². Multiplying both sides by 4π leaves
it unchanged. This gives Δ*δ_{-d}=0 from the one zero incidence column;
it does not give an additional zero incident column.

The arXiv theorem search was run with the complete sound-soft
factorization/coercivity statement. It returned 1709.07878 with a
theorem labelled 'Theorem 9' by the search index, about the complete
eigensystem, plus irrelevant results. That index label is not substituted
for the paper's own numbering. The exact factorization, definitions, and
proofs were taken from the inspected local text. A fresh primary-page
read at https://arxiv.org/abs/1709.07878 showed only v1 in the submission
history. The DOI web-open for AG2020 returned an access error; the local
published text was available and used. The access error says nothing
about correctness or the existence of later literature. The helper's
earlier no-corrigendum search remains advice, not a new exhaustive audit
by this author.

## Standard analytic steps and what is actually derived

The candidate states the trace spaces and the adjoint conventions before
using them. Its imaginary-layer Riesz isomorphism is justified by a
bounded-below positive operator with closed dense range. The required
finite spectral cutoff is proved with compactness and a negative
Rayleigh-quotient minimization; no unnamed full spectral theorem is
needed as an extra carrying import. The general dual closure criterion
uses the equality between the annihilator of a range and the kernel of
the adjoint, which is derived from the defining inner product, followed
by projection onto a closed Hilbert subspace. The constructive direction
for the actual smooth finite spaces is proved separately with cap
densities and an exact mass-one correction.

The cutoff identity T=H_{R,0}*W is derived in candidate §5, with
W e=-(Δ_x+k²)(ηw_e). Its sign uses (Δ_x+k²)Φ_k=-δ. The outgoing
homogeneous uniqueness step is the same standard Green/Rellich step
explicitly used in AG2020 Lemma 4.2, p.8: an entire outgoing homogeneous
solution is zero. This is distinct from interior Dirichlet uniqueness,
which can fail at the retained real-frequency resonances.

The H¹→boundary and normal-trace continuity in candidate §9 uses the
usual Sobolev trace H¹→H^{1/2} on a smooth hypersurface, and the weak
normal trace estimate H¹ plus Δu∈L²→H^{-1/2}. For a Helmholtz solution,
Δu=-k²u; the normal estimate follows directly by testing Green's formula
against a bounded H¹ lift of each H^{1/2} trace. Local smoothness of
incident-field limits near an interior wall follows from interior
elliptic estimates. These hypotheses hold on collars of the full
original walls because B_R contains closure(D₊) with a positive gap.

## Narrow logical test of the bare adjoint inference

This is a two-dimensional matrix test of an algebraic lemma, not an
obstacle, a shell, or a counterexample to the uniqueness target.
For any α>0 let

    S₊ = [[0,1],[1,0]],       S₋ = [[0,-1],[1,0]],
    F_j=(S_j-I)/(iα),         Δ=F₋-F₊.

Both S_j are unitary, and therefore each F_j is normal with the required
unitary-scattering circle normalization. Explicitly,

    Δ = [[0,2i/α],[0,0]],
    Δ e₁=0,                  Δ*e₁=(0,-2i/α)≠0,
    C=S₊*Δ=diag(0,2i/α),    C e₁=C*e₁=0.

If the two directions are exchanged by R=S₊, the reciprocal algebra
S_j^T=R S_j R also holds. The allowed opposite-row identity is
Δ*e₂=0. Thus unitarity (even with this reciprocal matrix symmetry) does
not imply the bare same-direction adjoint column vanishes. This test is
used solely to reject that inference. The candidate's finite-codimension
limitation is independently derived from the actual physical maps.



# Analytic and functional-analytic source addendum

This addendum forms part of the submitted proof. Its notation agrees with
the statement, except that the auxiliary volume domains and layer potentials
introduced here are explicitly local to this addendum. No internal project
fact is used. References to other audit reports are source-discovery records,
not mathematical dependencies.

## A. Exact additional primary source and exterior continuity

Source CWGLS2012: Simon N. Chandler-Wilde, Ivan G. Graham, Stephen Langdon,
and Euan A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. The inspected original is the full published
author/repository PDF archived as
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf, with its
existing text extraction. The author-hosted original is
https://people.bath.ac.uk/eas25/acta_numerica_final.pdf.
The archived copy includes a repository cover: printed page p is its
one-based PDF page p−87.

Here are the precise imported specializations, with their definitions and
locations. In this paragraph only, let O be a bounded Lipschitz open set
with connected exterior, Γ=∂O, and let n point out of O. Let
S_k q(x)=∫Γ Φ_k(x−y)q(y)dS_y and
D_k f(x)=∫Γ ∂_{n(y)}Φ_k(x−y)f(y)dS_y be the volume single- and
double-layer potentials. They are distinct from the scattering operators
S_j in the proposition. Their kernel is Φ_k=e^{ik|x−y|}/(4π|x−y|).

1. Theorem 2.10, printed p.106, together with the exterior problem (2.12)
   on p.105: for every k>0 and f∈H^{1/2}(Γ), there is a unique radiating
   Helmholtz solution w_f∈H¹ locally up to the full exterior boundary,
   smooth in the open exterior, with trace f. Its normal trace is defined
   by the weak Green formula described below. The existence proof refers
   forward to Corollary 2.28; that corollary and the proof of Theorem 2.27
   were inspected on pp.126–127. They use a combined-potential argument,
   with no exclusion of interior Dirichlet eigenvalues.
2. Theorem 2.31, printed p.129, gives a bounded exterior Dirichlet-to-Neumann
   map N_ext:H^{1/2}(Γ)→H^{-1/2}(Γ), N_ext f=∂_n w_f. Its definition and
   derivation are on pp.128–129, equations (2.84)–(2.85). The proof uses
   combined-potential invertibility from Theorem 2.27, not invertibility
   of the real single-layer boundary operator. The boundedness assertion
   holds for every real k>0.
3. Theorem 2.21 and equation (2.48), printed p.117, give
   w_f=D_k f−S_k N_ext f in the exterior. The surrounding proof derives
   it from Green representation on a truncated exterior and the radiation
   condition. Theorem 2.15, printed p.110, at s=0 states the bounded maps
   χS_k:H^{-1/2}(Γ)→H¹(R³) and
   χD_k:H^{1/2}(Γ)→H¹(O) and H¹(R³\closure(O)), for a smooth compact
   cutoff χ equal to one near closure(O). Consequently for every bounded
   truncation K of the exterior, with its boundary collar included,

       ||w_f||_{H¹(K)} ≤ C_K ||f||_{H^{1/2}(Γ)}.

   This last inequality is a consequence of the displayed representation
   and the two bounded potential maps, not a quotation of an unstated
   clause of AG2020 Lemma 2.1. It supplies all exterior continuous dependence
   used in proof §§1,2,5,9 and avoids needing to assert closure of a
   radiation-condition graph without specifying its topology.
4. On sets a positive distance from Γ the differentiated potential kernels
   are smooth, with uniformly bounded Sobolev norms as functions of y.
   Differentiation of the duality integrals therefore gives bounded maps
   f↦w_f into every fixed C^m norm on such sets. In particular P is
   bounded into H^s(Γ₊) for every fixed s. Compactness into H^{1/2}(Γ₊)
   follows from the Sobolev compact embedding explicitly recalled in CWGLS Theorem 2.27's proof, p.126,
   for H^t(Γ)→H^r(Γ), −1≤r<t≤1; taking t=1,r=1/2 is sufficient.
5. Lemmas 2.5–2.8, printed pp.105–106, state the radiating far-field
   expansion and Rellich's zero-flux/zero-far-field uniqueness on the
   connected exterior. An entire radiating homogeneous Helmholtz solution
   is zero: its interior Green identity on a ball makes the imaginary
   outgoing flux zero, Lemma 2.8 makes it zero outside the ball, and
   interior continuation makes it zero everywhere. Interior analyticity
   and continuation are explicitly used in the proof of Theorem 2.4,
   p.104. Only the connected-domain conclusion is used here. The far-field
   normalization in CWGLS is e^{ikr}/r; thus its far field equals our
   FF4 far field divided by 4π. Vanishing is invariant under that factor.

Every geometry used here is a full original smooth bounded obstacle with
connected exterior. The exterior estimates do not require a nontrapping,
star-shaped, simply connected, or nonresonant interior. They are estimates
at the fixed k, with constants allowed to depend on that k and the domain.
The source refers to McLean, Costabel, and Colton–Kress for some foundational
potential and trace theorems. Their uninspected book/paper proofs are not
claimed as directly read; the exact published statements actually used
above were read in CWGLS itself.

## B. Trace, duality, weak normal traces, and local regularity

CWGLS Appendix A.4, printed p.279, equation (A.24) and the paragraphs
following it: on a Lipschitz boundary Γ, H^{-s}(Γ) realizes the continuous
sesquilinear dual of H^s(Γ), |s|≤1, via the extension of
∫Γ q conjugate(f). The map γ:H¹(O)→H^{1/2}(Γ) is bounded and has a
bounded linear right inverse L:H^{1/2}(Γ)→H¹(O). These are exactly the
spaces and the linear-first pairing used in the statement. Norms from
different local charts are equivalent; equality of such auxiliary norms
is never used. The H¹(B_R) norm for the numerical lower bound (6) is
the specified usual norm, so ||h||_{L²}≤||h||_{H¹} has constant one.

CWGLS Appendix A.4, printed pp.280–281, (A.27)–(A.29): if u∈H¹(O)
and Δu∈L²(O), the weak normal trace is in H^{-1/2}(Γ) and is defined by

    ⟨∂_n u,φ⟩ = ∫_O [∇u·∇conjugate(Lφ)+(Δu)conjugate(Lφ)] dx.

The value is independent of L because two lifts differ by an H¹_0
function, which may be approximated by compactly supported smooth tests.
Cauchy–Schwarz gives

    ||∂_n u||_{H^{-1/2}} ≤ C (||u||_{H¹}+||Δu||_{L²}).

For Δu=−k²u this proves the normal-trace continuity in §9. The same
trace and lift statements apply to bounded collars of either side of
each smooth original wall. No cross-wall H² extension is inferred.

For interior regularity the needed constant-coefficient conclusion can
be derived directly. If z∈H¹(O) and (Δ+k²)z=0, choose χ∈C_c^∞(O).
As an identity on R³ after extension by zero,

    (1−Δ)(χz)=(1+k²)χz−2∇χ·∇z−(Δχ)z.

The right side is in L² and has norm at most C||z||_{H¹(O)}. The Fourier
multiplier (1+|ξ|²)^{-1} shows χz∈H². Repeating on successively smaller
cutoff supports proves ||z||_{H^m(K)}≤C_{m,K,O}||z||_{H¹(O)} for every
integer m and compactly contained smooth subdomain K. The elementary
Fourier Cauchy–Schwarz estimate

    ||∂^β h||_∞ ≤ C ||h||_{H^s(R³)},    s>|β|+3/2,

follows since ∫ |ξ|^{2|β|}(1+|ξ|²)^{-s}dξ<∞. Thus each fixed derivative
and, in particular, the value z(0) are continuously controlled on inner
subdomains. This proves the mass normalization step of §6 and incident
field convergence of §9 without assuming H¹ embeds into pointwise
continuous functions for arbitrary fields.

For the ancillary assertion about higher boundary norms in §9, the
consulted author source is John K. Hunter, *Notes on Partial Differential
Equations*, Chapter 4, §4.12, Theorems 4.30–4.31, printed pp.114–116,
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf. The required
specialization is: on a bounded C^{m+2} domain, a zero-Dirichlet weak
solution of −Δz=f∈H^m is in H^{m+2}, with norm bounded by
C(||f||_{H^m}+||z||_{L²}). All m are nonnegative integers. Localize an
exterior difference on a bounded smooth truncation, subtract its smooth
incident lift near the obstacle and a smooth lift near the artificial
sphere, and apply this estimate successively to f=k²z plus the smooth
lift/cutoff terms. Interior estimates control the artificial-sphere data.
No inverse of −Δ−k² is invoked. The source's lower-order estimate and
proof and its higher-order statement were inspected online; its deeper
textbook proof reference was not independently read. No local full-PDF
archive of this Hunter chapter is claimed. The quantitative conclusion
needed for (1)–(8) already follows from the preceding explicit interior
and weak-trace arguments.

## C. Hilbert-space foundations actually used

Here the basic Hilbert tools can be derived within the proof instead of
being unexamined spectral or duality imports. A closed subspace M of a
Hilbert space has an orthogonal projection: for a point x, a sequence
whose distances to x tend to the infimum is Cauchy by the parallelogram
identity. Its limit m∈M minimizes the distance. Varying by real and
imaginary multiples of each vector of M gives x−m⊥M. This proves the
projection and the equality (M^⊥)^⊥=M used in §6.

The same argument proves Riesz representation. For a nonzero bounded
linear functional ℓ, its kernel M is closed. If a∉M, the nonzero vector
u=a−projection_M a spans M^⊥, because
x−ℓ(x)u/ℓ(u) belongs to M. Hence
ℓ(x)=(x,conjugate(ℓ(u))u/||u||²), with inner products linear first.
The zero functional has representing vector zero. This proves existence
and uniqueness of all Hilbert adjoints used here; in combination with
the preceding Sobolev dual identification it supplies the map J₀ used
in proof §1. It also gives ||L*||=||L|| for bounded Hilbert operators.

A compact operator between Hilbert spaces is a norm limit of finite-rank
operators: cover the image of its unit ball by finitely many ε-balls,
project onto the span of their centers, and obtain approximation error
at most ε. Taking adjoints preserves that estimate, so adjoints of
compact operators are compact. This justifies, in particular, compactness
of Λ₊^†−J after the Sobolev Riesz identifications, and of every compact
adjoint occurring in the middle operators. Products with bounded maps
are compact by direct images of convergent subsequences.

The weakly convergent subsequence used in §4 requires only the following
elementary Hilbert argument. The closed span of a given bounded sequence
is separable and has a countable orthonormal basis, obtained from a
countable dense set by Gram–Schmidt. Diagonal extraction makes every
coordinate converge. Bessel's inequality bounds the squared sum of
the limits, defining a Hilbert vector, and approximation by finite basis
sums proves weak convergence. A compact operator sends that subsequence
to a strongly convergent subsequence with limit equal to its value at
the weak limit. This gives the minimizing-sequence step written in §4.
Stationarity of the minimum under real and imaginary variations gives
the eigenvector equation. Compactness rules out infinitely many mutually
orthogonal eigenvectors whose eigenvalues have magnitude bounded below.
Thus the finite cutoff and nonnegative complement arguments in §§4,8
need no separate full spectral theorem. Diagonalization of the finite
dimensional self-adjoint restriction gives the displayed finite bases.

## D. Smooth distributions and scope of the imports

The incident map θ↦e^{ikx·θ}|Γ is smooth into H^{1/2}(Γ) with every
fixed angular derivative. The exterior estimates above and the cutoff
construction show smoothness in both variables of the far-field kernels.
The formula T=H_{R,0}*W makes evaluation of Te a bounded functional of
e, uniformly together with every fixed angular derivative. Its adjoint
extension at δ_d is therefore exactly W*p. Every distributional identity
used in §3 can alternatively be obtained by the mass-one smooth cap
sequence and these bounded maps; no delta is an L² vector and no bound
on the caps' L² norm is required.

The AG2020 source register and the XXZ2017v1 normalization/reciprocity
check accompany this addendum in the submitted proof. The latter's
reciprocity identity is supplementary only. Its single-wave uniqueness
claim for other data models is not imported. The arXiv theorem search
was repeated using complete sound-soft factorization/coercivity and
exterior-DtN statements: the former returned 1709.07878 with an index
number different from the printed numbering; the latter returned unrelated
theorems. Exact theorem numbers used here come from the inspected texts.
The arXiv primary page still lists only v1 for 1709.07878. An AG2020 DOI
open failed; its archived published original remains the mathematical
source. A targeted corrigendum search returned a correction to the distinct
2018 Griesmaier–Harrach *medium* paper, not a correction identified for
the AG2020 obstacle result. This is a targeted check, not an exhaustive
claim about the literature.

No import supplies source separation at the prescribed d. In particular,
no trace theorem, spectral tail result, or auxiliary mathematical Herglotz
test changes the single measured column or discards a real-frequency zero
mode. The proposition remains conditional on a hypothetical matching pair
where it says so, and contains no realization or general uniqueness claim.

## intuition
The actual middle comparison has identity-plus-compact real part. Under a hypothetical matching unit plane the scattering-corrected middle operator retains a nonzero zero mode. Every genuinely coercive finite angular exclusion blocks that plane, whereas the angular negative eigenspace allows mass-one approximation but leaves the zero mode.

exec
/bin/bash -lc "rg -n 'CB|FF4|one.sided|complete|outgoing|C054|SC|\"N\"|\"X\"' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The statement specifies the domains, normals, real adjoints, and far-field normalization clearly. I’m checking the analytic inputs against the cited originals, including whether they cover disconnected materials and resonant frequencies.
web search: 
web search: Chandler-Wilde Graham Langdon Spence 2012 Lipschitz trace H1 H1/2 bounded right inverse kernel H01 anti-dual Appendix A.4 A.24 ...
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: 
web search: 
web search: For a bounded Lipschitz open set in R^3, compactly cut off Helmholtz single-layer potentials map H^{-1/2}(Gamma) boundedly to H^1(R^3) and double-layer potentials map H^{1/2}(Gamma) boundedly to H^1 on each side. An outgoing exterior Helmholtz solution w with trace f has representation w=D_k f-S_k partial_n w, where the normal points out of the obstacle. Chandler-Wilde Graham Langdon Spence 2012 Theorems 2.15 and 2.21. ...
web search: A C^2 harmonic function on an open subset of R^n is real analytic. A harmonic function on a connected open set that vanishes on a nonempty open subset vanishes throughout the set. Hunter Notes on Partial Differential Equations Theorem 2.10 and Corollary 2.11. ...
web search: https://people.bath.ac.uk/eas25/acta_numerica_final.pdf
web search: 
web search: 'Theorem 2.10'
exec
/bin/bash -lc "rg --files ../literature -g '*Chandler*' -g '*Kirsch*' -g '*Hunter*' -g '*hunter*' -g '*KIR*'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf
../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt
../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012_p104.png

web search: 
web search: 
codex
The cited sources cover the trace, regularity, outgoing-solution, and shape-derivative inputs used here. I’m continuing through the adjoint formulas and shell identities, checking the signs and how zeros of the normal derivatives are handled.
exec
/bin/bash -lc "rg -n 'Theorem 2\\.10|Theorem 2\\.15|Theorem 2\\.27|Corollary 2\\.28|Theorem 2\\.31|Lemma 2\\.[5678]|A\\.24|A\\.27|A\\.29|H1/2|right inverse' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
679:(A.29), nothing more or less than the requirement that
761:Lemma 2.5. If, for some R > 0, u satisﬁes (1.1) in Rd \ BR and the Som-
768:   A consequence of Lemma 2.5 is the following lemma, derived by applying
769:Green’s ﬁrst identity (A.29) to u in the domain BR ∩ Ω+ and then letting
771:Theorem 2.10, we suppose that Ω− is a bounded Lipschitz open set such
777:Lemma 2.6. If u ∈ C 2 (Ω+ ) ∩ Hloc  1 (Ω ) and u satisﬁes the Helmholtz
811:consequence of Lemma 2.8 below, which in turn follows from the following
815:Lemma 2.7. (Rellich) If u ∈ C 2 (Ω+ ) satisﬁes (1.1) in Ω+ and the ra-
819:Lemma 2.8. If u ∈ C 2 (Ω+ ) ∩ Hloc
827:Proof.   The conditions of the lemma imply, by Lemma 2.6, that
834:so that F = 0 in L2 (Sd−1 ). It follows from Lemma 2.6 that
840:  An immediate consequence of Lemma 2.8 is the following uniqueness re-
845:Theorem 2.10. The exterior Dirichlet BVP and the exterior impedance
847:Proof. Existence follows from Corollary 2.28 below, which uses results
892:Further, in the case that Ω+ is Lipschitz, it is a corollary of Theorem 2.10
929:Analogously to Theorem 2.12, an immediate corollary of Theorem 2.10 and
957:pairing ·, ·Γ deﬁned by (A.24), to the case that φ ∈ H s (Γ) for −1 ≤ s < 0.
997:  The above theorem, coupled with Lemma 2.5, implies that, for k > 0,
1020:of Theorem 2.15 is that Sk φ ∈ Hloc1 (Rd ) and that D φ ∈ H 1 (Ω ). (From
1024:Theorem 2.15.       For − 12 ≤ s ≤ 12 and k ≥ 0, the following mappings are
1037:   To establish the mapping properties of Theorem 2.15 for s = ±1/2 (which,
1040:with the standard interpolation results, imply that Theorem 2.15 is equiv-
1084:domain Ω+ . Applying Theorem 2.15 with s = 0 and Theorem 2.14, we
1224:duality pairing (A.24), as
1295:consequence of (A.29).
1429:focus on in this article: see Theorem 2.10), the natural BIE formulations of
1612:ity pairing (A.24), and |Γ| = 1, 1Γ = Γ ds. Then, for |s| ≤ 1, P is a
1675:Burton and Miller (1971). We will see in Theorem 2.27 that both Ak,η and
1742:Theorem 2.27.         For k ≥ 0, η ∈ C, |s| ≤ 12 , and η̂ ∈ L∞ (Γ), the mappings
1777:further the promised proof of the existence part of Theorem 2.10.
1780:Corollary 2.28. Suppose that k > 0 and η ∈ C with Re η = 0. Then
1809:invertibility statements about Ak,η and Bk,η   in Theorem 2.27 as a special
1810:case. Its proof is a straightforward variation on the proof of Theorem 2.27.
1848:uniqueness parts of Theorem 2.10, u = 0 in Ω+ so that γ+ u = ∂n+ u = 0 and
1857:   We noted in Theorem 2.10 that the exterior Dirichlet problem (2.12) is
1888:We can deduce a further representation for PDtN       from Corollary 2.28(i)
1900:Theorem 2.31. It holds that
1939:from Theorem 2.10 that this is a well-deﬁned mapping from H −1/2 (Γ) to
1953:Theorem 2.10, the unique solution of the exterior impedance problem (2.13)
2062:   It is clear from Theorem 2.31, (2.86), and Theorem 2.33, that A−1   k,η and
2130:∂n+ u, ∂n+ v ∈ L2 (Γ). But for u, this follows from Corollary 2.28(i), while for v
2131:this follows from the impedance boundary condition and Corollary 2.28(ii).
2219:by Theorem 2.27. Further, the interior impedance problem is the special
2464:from Theorem 2.27, and that (2.115) is uniquely solvable from Theorem 2.37.
2482:the unique solution of this equation follows from Theorem 2.27.
2535:where ·, ·Γ is deﬁned in (A.24). For the integral equation (2.113), which
2608:is compact), and is also injective for all k > 0 if Re η = 0 (see Theorem 2.27).
2620:is injective, indeed invertible, for all k > 0 (Theorem 2.27). However, for
6816:Lipschitz; see Theorem 2.27. Moreover, the bounds on A−1 k,η  presented in
9247:                       φ, ψΓ :=    φ ψ̄ ds = (φ, ψ)L2 (Γ) .           (A.24)
9271:(i.e., (A.17) holds for u ∈ H s (D)), and has a continuous right inverse for
9312:        ∇u · ∇v̄ dx = −   v̄ ∆u dx, u ∈ H 1 (D; ∆), v ∈ H01 (D).    (A.27)
9331:w − γ † γw ∈ H01 (D) so that it follows from the deﬁnition (A.28) and (A.27)
9337:                                                                       (A.29)
9339:it follows, comparing (A.26) and (A.29), that the two deﬁnitions we have
9678:i = 0, since γχ0 = 0 so that χ ∈ H01 (D), this follows from (A.29). For

exec
/bin/bash -lc "sed -n '1,195p' ../fact_graph/facts/2abf707933a28273.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 2abf707933a28273
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "AG2020-published", "authors": ["Annalena Albicker", "Roland Griesmaier"], "title": "Monotonicity in inverse obstacle scattering on unbounded domains", "year": 2020, "doi": "10.1088/1361-6420/ab98a3", "cited_for": "Lemma 2.1; (2.4)-(2.5) and scattering unitarity; Theorem 3.2(a,b,d,e); (3.5); separated-boundary transfer mechanism in Theorem 5.3(a). No Theorem 3.2(c) or Theorem 5.5 nonresonance substitution.", "grounding": "Task-specified exact published primary text; compared with task-specified March 2020 preprint. DOI web access failed; local original available.", "inspected_locations": "Published pp.3-7, 8, 12-15; source audit file records exact meanings and applicability.", "journal": "Inverse Problems 36, 085014", "local_pdf": "literature/papers/Albicker_Griesmaier_2020_published.pdf", "version": "Published version, 20 August 2020"}, {"key": "XXZ2017v1", "authors": ["Xiaoxu Xu", "Bo Zhang", "Haiwen Zhang"], "title": "Uniqueness in inverse scattering problems with phaseless far-field data at a fixed frequency", "arxiv": "1709.07878v1", "year": 2017, "cited_for": "Normalization and retained-kernel comparison: Lemmas 3.1,3.3(a),3.4(1,2),3.5, Theorem 3.7, Lemma 3.8(a), Theorem 3.9; reciprocity formula immediately before (4.8) for the supplementary opposite-row identity.", "grounding": "search_arxiv_theorems complete-statement query returned this paper; exact numbering checked in original. Current arXiv abstract page lists only v1.", "inspected_locations": "Section 3 printed pp.6-13 and reciprocity on p.14.", "local_pdf": "literature/papers/1709.07878v1.pdf"}, {"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorems 2.10, 2.15(s=0), 2.21 and 2.31 for exterior existence, bounded DtN and local H1 continuity; Lemmas 2.5–2.8 and proof of 2.4 for outgoing uniqueness and interior continuation; Appendix A.4 pp.279–281 trace/right inverse/duality/normal trace; compact embedding in proof of 2.27 p.126.", "grounding": "Complete-statement search_arxiv_theorems query for exterior DtN returned unrelated statements; exact published author source found through shared source audit and read directly. No arXiv identifier asserted.", "inspected_locations": "Printed pp.104–106,109–110,116–117,126–129,279–281 of the archived original, and displayed proofs/referrals; no claim to have read cited McLean/Costabel/Colton–Kress proofs.", "journal": "Acta Numerica 21, 89–305", "local_pdf": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf", "url": "https://people.bath.ac.uk/eas25/acta_numerica_final.pdf"}, {"key": "Hunter-PDE-Ch4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4: Elliptic PDEs", "cited_for": "Theorems 4.30–4.31, printed pp.114–116: zero-Dirichlet boundary H^(m+2) regularity with H^m forcing and retained L2 term; only the ancillary higher-boundary-norm assertion in proof §9. Interior and point estimates are derived in the addendum.", "grounding": "Primary mathematical theorem search for trace/regularity returned nonmatching papers; followed existing primary-source audit and read exact author original. No arXiv identifier or publication year is invented.", "inspected_locations": "Original author-hosted Chapter 4, Theorems 4.27–4.28 and proof pp.112–114, lower-order boundary proof and Theorem4.31 p.116, read through PDF reader. No local full-PDF archive or independently read deeper textbook proof is claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf"}]
---

## statement
Fix k>0 and d in the unit sphere S², before choosing the obstacles, and put
p(x)=exp(ik d·x). Let D₋ and D₊ be an original legal strictly nested CB pair:
each is a nonempty bounded open subset of R³ with smooth complete embedded
one-sided boundary Γ₋ or Γ₊; material, complete boundary, and own exterior
are connected; and closure(D₋) is compactly contained in D₊. No assumption is
made on a real-frequency interior eigenvalue or its multiplicity. Choose a
ball B_R centered at the origin with closure(D₊) compactly contained in B_R.
Translation of the center is unnecessary.

All angular integrals use ordinary surface area. All Hilbert inner products
are linear in their first slot. For each sign j, put
X_j=H^{-1/2}(Γ_j), Y_j=H^{1/2}(Γ_j), with sesquilinear dual pairing
⟨q,f⟩_j, linear in q, extending ∫Γ_j q conjugate(f).

Let Λ_j:X_j→Y_j be the real-frequency boundary single-layer operator with
kernel Φ_k(x-y)=exp(ik|x-y|)/(4π|x-y|). Its dual adjoint Λ_j^†:X_j→Y_j is
characterized by

    ⟨q,Λ_j r⟩_j = conjugate(⟨r,Λ_j^† q⟩_j).

Let Λ_{j,i} be the analogous operator with kernel exp(-|x-y|)/(4π|x-y|).
Let G_j:Y_j→L²(S²) send an exterior Dirichlet datum f to the FF4 far field
of its unique radiating solution w, namely

    w(rθ)=exp(ikr) (G_j f)(θ)/(4πr)+O(r^{-2}).

Define G_j^†:L²(S²)→X_j by

    ⟨G_j^† g,f⟩_j=(g,G_j f)_{L²(S²)}.

For θ∈S² let s_j(·;θ) be the radiating exterior Helmholtz solution
with boundary value −exp(ik x·θ) on Γ_j, and let F_j(·;θ,k) be its
FF4 far field. The far-field operator is
F_j g(ξ)=∫S² F_j(ξ;θ,k)g(θ)dθ. Define
H_j g=(∫S² exp(ik x·θ)g(θ)dθ)|Γ_j.

For f in Y₋, let w_f be its radiating exterior Dirichlet solution outside D₋,
and set P f=w_f|Γ₊. Thus P:Y₋→Y₊. Its dual adjoint P^†:X₊→X₋ is defined by
⟨P^†q,f⟩₋=⟨q,Pf⟩₊. The positive gap between the two original walls is used
in this definition and in its compactness; neither wall is replaced.

Set J=Λ_{+,i}, and give X=X₊ the Hilbert inner product

    (q,r)_J=⟨q,Jr⟩₊.

The positivity and coercivity of J make this an equivalent Hilbert norm;
J:X→Y₊ is an isomorphism. This imaginary-frequency map is the only layer
operator inverted below. Write * for ordinary Hilbert adjoints in this
normalized space and angular L², and define

    T=G₊J : X→L²(S²),                A₊=J^{-1}Λ₊^† : X→X,
    B=J^{-1}(Λ₊^†-PΛ₋^†P^†) : X→X,
    Δ=F₋-F₊,                         α=k/(8π²),
    S_j=I+iα F_j,                     C=S₊*Δ,
    B_c=B+iα A₊*T*T B,
    Q_b=(B+B*)/2,                     Q_c=(B_c+B_c*)/2.

Here S_j is the scattering operator, not a single-layer operator. Every
occurrence of T*, A₊*, B*, and B_c* uses the specified J inner product.

Fix any c with 0<c<1. For a=b,c, let E_a be the sum of all eigenspaces of
the bounded self-adjoint operator Q_a with eigenvalue strictly below c,
and let V_a=T E_a⊂L²(S²). The proof shows these spaces are finite dimensional.
Choose a J-orthonormal eigenbasis e_{a,1},...,e_{a,m_a} for E_a, with
eigenvalues λ_{a,l}<c, and put v_{a,l}=T e_{a,l}. The v_{a,l} need not be
orthonormal in angular L². In particular E_a includes the entire kernel
of Q_a, as well as its negative and sufficiently small positive eigenspaces.

Put A=Re C. Let V_ang be the angular span of all negative-eigenvalue
eigenvectors of the compact self-adjoint operator A. This is a different
construction from V_b and V_c.

Finally, define H_R:L²(S²)→H¹(B_R) and H_{R,0}:L²(S²)→L²(B_R) by
H_R g(x)=H_{R,0}g(x)=∫S² exp(ikx·θ)g(θ)dθ, with the indicated different
target norms. Here (h,z)_{H¹(B_R)}=∫_{B_R}(h conjugate(z)+∇h·∇conjugate(z))dx,
so the H¹ norm dominates the L² norm with constant one. The symbol δ_d means evaluation at d in the distributional
extension of smooth-kernel operators; it is never treated as an L² vector.
Write q_d=T*δ_d for the extension constructed in the proof, independently
of whether the two columns agree. Assertion 2 identifies it as W*p.

## Proposition

For every pair and every c specified above, the following assertions hold.

1. The actual operator differences factor as

       Δ=T B T*,              C=T B_c T*,

   and Q_b=I+K_b, Q_c=I+K_c with compact self-adjoint K_b,K_c on X.
   T is compact and injective. For A_b=Re Δ and A_c=Re C,

       (A_a g,g) ≥ c||T*g||_J²
          - Σ_{l=1}^{m_a}(c-λ_{a,l}) |(g,v_{a,l})|².                 (1)

   Thus the estimate is coercive on V_a^⊥. No real-frequency layer
   inverse or removal of a real-frequency kernel is used.

2. There is an explicitly constructed bounded operator W:X→L²(B_R),
   supported in an annulus outside closure(D₊), such that

       T=H_{R,0}* W,            T*=W* H_{R,0}.                       (2)

   Consequently V_b,V_c, and V_ang are contained in range(H_R*) and
   consist of smooth angular functions. For any finite-dimensional
   V⊂L²(S²), the exact closure criterion is

       p ∈ closure_{H¹(B_R)} H_R(V^⊥)
       ⇔ v(d)=0 for every v∈V∩range(H_R*).                           (3)

   Point evaluation in (3) refers to the smooth representative supplied
   by range(H_R*). For any of the three actual spaces above, the
   intersection in (3) is the whole space. If this condition holds,
   approximating densities can be chosen with integral exactly one.
   No bound or unit normalization of their L² norms is asserted.

3. Suppose the prescribed columns agree: Δδ_d=0. Put

       q_d=T*δ_d=W*p ∈ X.

   Then

       Λ₊^†q_d=p|Γ₊,       q_d≠0,
       Bq_d=0,             B_cq_d=B_c*q_d=Q_cq_d=0.                 (4)

   In particular q_d belongs to E_c. The angular function v_d=Tq_d
   belongs to V_c and satisfies

       v_d(d)=||q_d||_J²>0.                                        (5)

   It is a concrete obstruction to source-preserving approximation:

       inf_{g∈V_c^⊥} ||p-H_Rg||_{H¹(B_R)}
           ≥ ||q_d||_J² / ||Wq_d||_{L²(B_R)} > 0.                   (6)

   For the bare comparison, e_b=projection_{E_b}q_d is nonzero and
   v_b=T e_b has v_b(d)=||e_b||_J²>0; the analogous lower bound holds
   with e_b in place of q_d and numerator ||e_b||_J². Thus switching
   back to the bare strict-coercivity estimate does not restore the
   prescribed source.

   This failure is not an artifact of an overlarge choice T E_a: for
   any finite-dimensional V supporting a lower bound
   (A_a g,g)≥c₀||T*g||_J² on V^⊥ with c₀>0, the matching hypothesis
   implies p∉closure_{H¹}H_R(V^⊥).

4. Under the same matching hypothesis, every member of V_ang vanishes
   at d. There are therefore mass-one densities g_n∈V_ang^⊥ with
   H_Rg_n→p in H¹(B_R). They satisfy

       T*g_n→q_d≠0,          (A g_n,g_n)→0.                         (7)

   On V_ang^⊥ the form of A is nonnegative. It cannot satisfy a positive
   lower bound c₀||T*g||_J² there for any c₀>0 in the matching case.
   In particular V_c is not contained in V_ang under that hypothesis:
   (5) separates the two spaces. All kernels are still present.

5. Source restrictions supplied by (1) can be stated without a closure
   shorthand. In particular, if v_{b,l}(d)=0 for all l, then

       Re(F₋(d;d,k)-F₊(d;d,k)) ≥ c||q_d||_J²>0.                    (8)

   Hence such a pair is distinguished by the prescribed wave. The
   corresponding condition for V_c also excludes equal columns.
   These are explicitly scoped spectral-evaluation conditions on the
   actual pair. No assertion is made that general CB geometry forces
   either condition.

The proposition limits this specific finite-codimension transfer: strict
coercivity blocks the hypothetical matching source, while the weaker
nonnegative angular estimate admits it with a surviving zero mode. It
neither realizes a matching pair nor rules out a different source-sensitive
estimate. The general uniqueness target remains unresolved.

## proof
### 1. Precise exterior-scattering inputs and their applicability

The following inputs are the sound-soft specialization of Annalena Albicker
and Roland Griesmaier, *Monotonicity in inverse obstacle scattering on
unbounded domains*, Inverse Problems 36 (2020), 085014, DOI
10.1088/1361-6420/ab98a3, published version (not the March preprint).
They apply to bounded Lipschitz obstacles with connected complete exterior
in dimensions two and three. Our complete smooth obstacles satisfy these
hypotheses. No internal Dirichlet nonresonance is imposed in the parts used.

* Lemma 2.1, pp.3–4, and the exterior solution framework: each f∈H^{1/2}(Γ)

exec
/bin/bash -lc 'curl -fsSL https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf | pdftotext -layout -f 3 -l 5 - -' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 1625ms:
82              A Kirsch

    In section 4 we want, for the litst time, study the 'worst case error' of the linearized
inverse scattering problem. The basic question is: given a h o w error E in the far-
field pattern and some a priori information about the scatterer how large could the
error in the boundaly be? In a recent paper Jsakov [lo]proves a stability estimate far
the full nonlinear inverse problem, giving (to the author's opinion optimal but) rather
pessimistic estimates. In this paper we study the numerical aspects of this question
for a special class of boundaries, which arises as parametrizations in various inverse
scattering solvers. The numerical results are much better and reflect the observed
quality of the recavered objects.


2. The domain derivative

Let k > 0 be the (given and fixed) wavenumber, d E RN ( N = 2 or 3) with 121 = 1
the given direction of the incident plane wave, and

X c {I? E Cz: 3 2 c RN open, bounded and connected such that I? = an}

some set of admissible boundaries. For r E X and I? = an, set ne:= RN \
consider the obstacle scattering problem: Find U E Cz(ne)n C ( F ) with

                A u + kZu = 0 in R e             u=Oonr                               (2.1)
and us(+) := U(%) - exp(ikiTx) satisfies the radiation condition!


                                                         X
                r = 1x1 + C O           uniformly in -.
                                                     1x1
It is well known that a unique solution of this problem exists (cf Colton and Kress [2]).
Certainly, U depends on r. The radiation condition implies the following behaviour
at infinity:



                r+co             uniformly in 2 := -
                                                        X                              . ,
                                                                                      (2.2)
                                                   1x1'
U, is uniquely determined by us and is called the far-field pattern (or scattering
amplitude) of U'. It is an analytic function on the unit sphere 5"-' and admits the
following representation




t drz means the inner product of the M C ~ O ~ Sd, z E BN.
              Domain derivative                                                        83

.where R > 0 such that
 introduce the far-field operator F : X   -
                               c K R := { y E RN : IyI < R}. Now we are able to
                                            C ( S N - ' ) which assigns to every r E X
 the far-field pattern U , of the corresponding solution of the scattering problem in
 fie. Recall that we fix the wavenumber k and thc incident wave U:. Then F is well
 defined by the preceding remarks.
     A derivative of F at r can be defined as follows (cf Pironeau [24]): For any real
                               ) denote by ra the set
 vector field a E C Z ( r ; R Nwe

              r, := { Z + a(.) :x E r}
which is the C? boundary of a domain    provided Ila[lm := max,,,la(~)l is small
enough. Now we define the domain derivative of F at r 'in the direction' a by

                             1
              Fyr;a ) := e\u            , )~ ( r ) ]
                         lim - [ ~ ( r ,-
                             E
                                                                                     (2.4)

where the limit should exist uniformly on SN-'. Then F'(r;.) : C 2 ( T ; R N )+
C ( S N - ' ) is called domain derivative of F at r. The main theoretical result of this
paper is the following

Zkmm 2.1. Let be r E Cz, a E CZ(T;IWN)and U" E Hf,,(C2e) be the solution of
the scattering problem (2.1). Then the domain derivative F ' ( r ; a ) exists and is given
by the far-field pattern U ; of U', where U' E C2(ne)  n C ( 3 ) solves the exterior
boundary value problem




where n(x) denotes the outer unit normal vector at z E r.

Remark. Since d z l " / a n E C(r) (cf [2, theorem 3.211) this is a classical exterior
boundary value problem for the Helmholtz equation.

Proof. We prove the assertion only for the case N = 3. The plan of the proof
is as follows: First we derive a variational equation in a region nR := ICR n ne
where R > 0 is chosen such that E C ICRlT This variational formulation uses a
non-local boundary condition on the outer boundary a K R and simplifies arguments
of the paper of Kress and Zinn 1181. We do this for all the regions outside re.By a
change of variables we transform them into variational equations on a k e d reference
region and study the limit of the difference quotients for E + 0.
    By Green's theorem and the Helmholtz equation we conclude that the total field
U" satisfies
84             A Kirsch

for all v E R,j(nR):= {v E H1(RR):vir = 0).
    By L : H1/Z(aKR)  + H - l / Z ( a K Rwe
                                         ) denote the Dirichlet-to-Neumann map
               L : g Y awlan

where w solves the exterior Dirichlet problem for the Helmholtz equation in the
region {sE R3: Is1 > R} with wlaKR= g. Denoting by Y,", Iml 6 n, n E NU{O),
the spherical harmonics of order n, and by h?) the spherical Hankel functions of
the first kind and order n (cf [21]) we can solve the exterior Dirichlet problem in
{sE Iw3 :Is1 > R} explicitly and, thus, derive the following expression for L:




                                     ..
                                     m

               where g(R,$) =                   g,"Y,"(2).
                                    rr=Ulml<n

Let L, be the corresponding operator for wavenumber k = 0 which is given by
(Lug)(&*) = - $ ~ ~ = , & + + ( n          +
                                          l)gpY,"(?) for g as in (2.7). We see
directly from the orthogonality of Y," that - L, is strictly coecitive, i.e.

               - (Lng,g) > C 1 l ~ZI I w / y a ~ R ~ for a11 g E H1lz(aKR)
where (., .) denotes the dual bracket in ( H - l / z ( E I K n ) ,H1/z(aKR)).Furthermore,
from k R h ? ) ' ( k R ) / h ~ ) ( k =
                                     R )-(n+l)+O(l/n) for n i        00 (cf [21]) we conclude
that the difference operator L- L, is compact from H1/z(SKR)into H-l/z(EIKR).
    From (2.6) above we conclude that the solution U" of the scattering problem
satisfies the sesquihear equation (with U'(.)          := exp(ikJTr) being the incident
field)

S(u"; v ) :=
               /I
               0,
                    (VVTVuU- kzu"8)d s - (Lu",v) =            / (E-C            Lu') ds (28)
                                                             aKn

for all w E fI:(aR).
                  One splits S i n t o So       + S, with strictly coercitive
               S o ( u ; v ):= //(VVTVu+Vu)dr-(LUu,v)
                              RR


and

                     := -(k2
               S1(u;v)             + 1)J / Cuds +            V (Lo- L ) u d s .
                                          RR           8KR

By the theorem of Lax and Milgram there exists a unique isomorphism Tu from
&;(aR)onto itself with
               S,(u;v) = ( T , u , ~ ) ~ ,for all u,v E &(aR).

exec
/bin/bash -lc "sed -n '710,855p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
     has a non-trivial solution. For all other values of k > 0 the interior
     impedance problem with β = 0 has exactly one solution.
104     S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

  The existence statement in (i) can be obtained by a variety of arguments,
not least by BIE methods as a corollary of Theorem 2.30 below. The unique-
ness statement in (i) is a consequence of (2.7). In more detail, if u1 and
u2 are solutions of (2.5) then, deﬁning u := u1 − u2 , it follows from (2.7)
applied with v = u, since ∆u = −k 2 u, that
                                  
                                      
                 ik β |γu| ds =
                             2
                                        |∇u|2 − k 2 |u|2 dx.           (2.8)
                     Γ              D

Taking imaginary parts, we see that Γ Re β|γu|2 ds = 0, so that in case
(i) we deduce that γu vanishes on some relatively open subset of Γ. Since
∂n u = ikβγu, it follows that ∂n u vanishes on the same open subset of Γ. By
the following version of Holmgren’s uniqueness theorem it follows that u is
identically zero and so u1 = u2 .
Theorem 2.4. Suppose that D is a bounded Lipschitz open set and that
u ∈ C 2 (D) ∩ H 1 (D) satisﬁes the Helmholtz equation (1.1) in D and γu =
∂n u = 0 on Γ0 , some non-empty, relatively open subset of Γ = ∂D. Then
u = 0 (in D).
Proof. Let G = (Rd \Γ)∪Γ0 , so that G is the open set which is the union of
Γ0 and the interior and exterior of Γ. Extend the deﬁnition of u from D to G
by setting u(x) = 0 for x ∈ G \ D. Then it follows from Theorem 2.20 below
that u in G\Γ0 is the diﬀerence of two layer potentials, each with density
that vanishes on Γ0 . Hence, by Theorem 2.14, u ∈ C 2 (G) and (1.1) holds
in G. But (see, e.g., Colton and Kress 1983) solutions of the Helmholtz
equation in a domain are real analytic in that domain and, if they vanish
in some open subset, vanish identically. Thus u = 0 in the component of G
that includes D ∪ Γ0 , and in particular u = 0 in D.
  Of course, the focus of this article is on solving exterior problems in
unbounded domains, for which radiation conditions need to be imposed to
ensure uniqueness of solution, expressing mathematically the physical idea
that any acoustic ﬁeld is radiating away from the physical boundary. In
the case when the Helmholtz equation (1.1) holds outside some bounded
set, the standard radiation condition to impose is the Sommerfeld radiation
condition, that
                       ∂u
                          (x) − iku(x) = o(r−(d−1)/2 ),               (2.9)
                       ∂r
as r := |x| → ∞, uniformly in x̂ := x/r. The following lemma is an
important consequence of this radiation condition; for a proof see, e.g.,
Colton and Kress (1983). In this lemma, and the remainder of the article,
we use the notations BR := {x ∈ Rd : |x| < R}, ΓR := ∂BR = {x : |x| = R},
and Sd−1 := {x ∈ Rd : |x| = 1}.
                 High-frequency acoustic scattering                                                105

Lemma 2.5. If, for some R > 0, u satisﬁes (1.1) in Rd \ BR and the Som-
merfeld radiation condition (2.9), then there exists a function F ∈ C ∞ (Sd−1 )
(the far-ﬁeld pattern) such that
                                     eikr     
                          u(x) =                  F (x̂) + O(r−1 )                             (2.10)
                                   r(d−1)/2
as r → ∞, uniformly in x̂ := x/r.
   A consequence of Lemma 2.5 is the following lemma, derived by applying
Green’s ﬁrst identity (A.29) to u in the domain BR ∩ Ω+ and then letting
R → ∞. In this lemma and for the next paragraphs up to and including
Theorem 2.10, we suppose that Ω− is a bounded Lipschitz open set such
that Ω+ := Rd \ Ω− is a Lipschitz domain with boundary Γ = ∂Ω+ . In
this conﬁguration, as noted in Sections 1 and A.5, the normal vector n will
always be taken to point out from Ω− into Ω+ , and Hloc1 (Ω ) is as deﬁned
                                                           +
in (A.30).
Lemma 2.6. If u ∈ C 2 (Ω+ ) ∩ Hloc  1 (Ω ) and u satisﬁes the Helmholtz
                                        +
equation (1.1) in Ω+ and the Sommerfeld radiation condition (2.9), then
                                            
                    
                      |∇u| − k |u| dx = I − γ ū ∂n u ds
                          2   2   2
                                                                    (2.11)
                    Ω+                                        Γ

where
                                                                     
                          ∂u
     I := lim        ū      ds = ik lim                |u|2 ds = ik              |F (x̂)|2 dx̂,
          R→∞ ΓR          ∂r        R→∞            ΓR                      Sd−1

and the integralover Ω+ in (2.11) is understood as the improper integral
limR→∞ BR ∩Ω+ |∇u|2 − k 2 |u|2 dx.
  We will study, in the unbounded domain Ω+ , the exterior Dirichlet prob-
lem:
  Given h ∈ H 1/2 (Γ), ﬁnd u ∈ C 2 (Ω+ ) ∩ Hloc
                                            1 (Ω ) such that (1.1) holds
                                                +
  in Ω+ , γu = h on Γ, and u satisﬁes the radiation condition (2.9). (2.12)
We will also study the exterior impedance problem:
    Given h ∈ H −1/2 (Γ) and β ∈ L∞ (Γ), ﬁnd u ∈ C 2 (Ω+ )∩
      1 (Ω ) such that (1.1) holds in Ω , ∂ u + ikβu = h on Γ,
    Hloc                                                                                       (2.13)
          +                             +   n
    and u satisﬁes the radiation condition (2.9).
(The sign change in this impedance boundary condition compared to (2.1)
is because the normal n here points into the domain of propagation.)
   In contrast to the interior Dirichlet and Neumann problems, both prob-
lems (2.12) and (2.13) have at most one solution for all k > 0. This is a
consequence of Lemma 2.8 below, which in turn follows from the following
key lemma due to Rellich (for a proof see Colton and Kress 1983).
106      S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

Lemma 2.7. (Rellich) If u ∈ C 2 (Ω+ ) satisﬁes (1.1) in Ω+ and the ra-
diation condition (2.9), and limR→∞ ΓR |u|2 ds = 0, then u is identically
zero.
  Rellich’s lemma implies the following result (Colton and Kress 1983).
Lemma 2.8. If u ∈ C 2 (Ω+ ) ∩ Hloc
                               1 (Ω ) satisﬁes (1.1) in Ω , the radiation
                                     +                   +
condition (2.9), and
                             
                        Im     γ ū∂n u ds ≤ 0,
                                 Γ
then u = 0 (in Ω+ ).
Proof.   The conditions of the lemma imply, by Lemma 2.6, that
                                         
                 k      |F (x̂)| dx̂ = Im
                                2
                                            γ ū∂n u ds ≤ 0,          (2.14)
                       Sd−1               Γ

so that F = 0 in L2 (Sd−1 ). It follows from Lemma 2.6 that
                                   
                              lim      |u|2 ds = 0
                              R→∞ ΓR

and hence, by Rellich’s lemma, that u = 0.
  An immediate consequence of Lemma 2.8 is the following uniqueness re-
sult for the exterior Dirichlet and impedance problems.
Corollary 2.9. The exterior Dirichlet BVP (2.12) and the exterior im-
pedance BVP (2.13), with Re β ≥ 0, each have at most one solution.
  Corollary 2.9 is the uniqueness part of the following theorem.
Theorem 2.10. The exterior Dirichlet BVP and the exterior impedance
BVP, with Re β ≥ 0, each have exactly one solution.
Proof. Existence follows from Corollary 2.28 below, which uses results
about invertibility of boundary integral operators.
   Our prime interest in the above exterior Dirichlet and impedance prob-
lems is that they arise in the context of acoustic scattering. By acoustic
scattering we mean the problem of computing the scattered acoustic ﬁeld
uS produced when an incident ﬁeld uI interacts with an obstacle or obsta-
cles (the scatterer ) occupying some closed set Ω, such that Ω+ := Rd \ Ω is
an unbounded domain. By an incident ﬁeld we mean the following.
Definition 2.11. We call uI ∈ L1loc (Rd ) an incident ﬁeld if, for some open

exec
/bin/bash -lc "sed -n '950,1040p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
             Dk φ(x) :=                    φ(y) ds(y),   x ∈ Rd \ Γ,   (2.20)
                              Γ  ∂n(y)
                 High-frequency acoustic scattering                          109

where the normal n is directed into Ω+ . Note that, in particular, these
deﬁnitions apply for φ ∈ H s (Γ) with 0 ≤ s ≤ 1, since of course H s (Γ) ⊂
L2 (Γ) ⊂ L1 (Γ). Further, they extend in a natural way, via the duality
pairing ·, ·Γ deﬁned by (A.24), to the case that φ ∈ H s (Γ) for −1 ≤ s < 0.
In this case, for example, noting that Φk (x, ·) ∈ C ∞ (Γ) ⊂ H −s (Γ), Sk φ(x) is
understood as Sk φ(x) = Φk (x, ·), φΓ , and Dk φ(x) is understood similarly.
Equivalently, Sk φ(x) and Dk φ(x) can be understood as the limits

             Sk φ(x) = lim Sk φj (x),    Dk φ(x) = lim Dk φj (x),         (2.21)
                        j→∞                         j→∞

where (φj ) ⊂ L2 (Γ) is any sequence converging in H s (Γ) to φ ∈ H s (Γ).
  We will use the above deﬁnitions also for k = 0 with Φ0 given by (1.2) in
the 3D case (d = 3). The deﬁnition (1.2) does not make sense when d = 2
and here we deﬁne Φ0 by
                                                     
                                      1          a
                        Φ0 (x, y) :=    log            ,                (2.22)
                                     2π       |x − y|

for some constant a > 0 (the usual choice a = 1). In both 2D and 3D, Φ0
is the standard fundamental solution for the Laplace equation.
   Boundary integral equation methods for solving the BVPs of Section 2.1
are based on solutions in terms of layer potentials. This is eﬀective because
of the following simple result whose proof we sketch.

Theorem 2.14. For k ≥ 0 and φ ∈ H −1 (Γ), Sk φ, Dk φ ∈ C 2 (Rd \ Γ) and
satisfy (1.1) in Rd \ Γ. For k > 0, Sk φ and Dk φ satisfy the Sommerfeld
radiation condition (2.9).

Proof. For a proof in the case that φ ∈ C(Γ), see Colton and Kress (1983).
For Sk φ the result follows for φ ∈ H −1 (Γ) since C(Γ) is dense in H −1 (Γ),
so that there exists a sequence (φj ) ⊂ C(Γ) with φ − φj H −1 (Γ) → 0 as
j → ∞, which implies that Sk φj (x) → Sk φ(x) uniformly on compact subsets
of Rd \ Γ, from which it follows that Sk φ satisﬁes (1.1). In the case k > 0
also, for all suﬃciently large R,
                    
                max |x| |Sk φj (x) − Sk φ(x)| → 0, as j → ∞,
               |x|≥R

from which it follows that Sk φ satisﬁes the Sommerfeld radiation condition.
The same arguments work for Dk φ when φ ∈ H −1 (Γ).

  The above theorem, coupled with Lemma 2.5, implies that, for k > 0,
Sk φ and Dk φ both have the representation (2.10) at inﬁnity. In fact (see
Colton and Kress 1998, or McLean 2000, p. 294), the far-ﬁeld patterns of
110     S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

Sk φ and Dk φ are, respectively,
                                             
                FS (x̂) = cd k   (d−3)/2
                                                     exp(−ikx̂ · y)φ(y) ds(y)   (2.23)
                                                 Γ
and
                                  
      FD (x̂) = −i cd k (d−1)/2           x̂ · n(y) exp(−ikx̂ · y)φ(y) ds(y),   (2.24)
                                      Γ
where
                                             e−i(d−3)π/4
                                  cd =                   .
                                            2(2π)(d−1)/2
   To derive BIEs for scattering problems, we need to supplement the above
result with mapping properties of Sk and Dk . In the following theorem, χ ∈
C0∞ (Rd ) is any smooth compactly supported function such that χ(x) = 1
in a neighbourhood of Ω− ∪ Γ and, for example, χSk denotes the compo-
sition of the operator Sk followed by multiplication by χ. A consequence
of Theorem 2.15 is that Sk φ ∈ Hloc1 (Rd ) and that D φ ∈ H 1 (Ω ). (From
                                                     k       loc  ±
(2.23) and (2.24) it follows that Sk φ and Dk φ decay too slowly at inﬁnity
for either to be in H 1 (Ω+ ).)
Theorem 2.15.       For − 12 ≤ s ≤ 12 and k ≥ 0, the following mappings are
bounded:
 (i) χSk : H s−1/2 (Γ) → H s+1 (Rd );
(ii) χDk : H s+1/2 (Γ) → H s+1 (Ω± ).
   A proof of the above theorem for the restricted range |s| < 1/2, derived
from the key paper by Costabel (1988), is given in McLean (2000). It
depends on characterizations of the single- and double-layer potential oper-
ators in terms of the adjoints of the trace and normal derivative operators,
respectively, and, in particular, depends on (A.17), which holds only for
1/2 < s < 3/2 and not for s = 1/2 (even for smooth boundaries Γ). Thus
the proof does not extend to s = ±1/2. This is of signiﬁcance for us since,
for the most part, it will be precisely the limiting cases s = ±1/2 that are
of interest.
   To establish the mapping properties of Theorem 2.15 for s = ±1/2 (which,
as McLean notes, imply the same mapping properties for |s| < 1/2 by in-
terpolation), we can use the equivalences of Corollary A.8. These, together
with the standard interpolation results, imply that Theorem 2.15 is equiv-

exec
/bin/bash -lc "sed -n '1740,1809p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
their quasi-adjoints straightforwardly from Theorem 2.17. This is the con-
tent of the ﬁrst sentence of the following theorem.
Theorem 2.27.         For k ≥ 0, η ∈ C, |s| ≤ 12 , and η̂ ∈ L∞ (Γ), the mappings
       Ak,η : H s+1/2 (Γ) → H s+1/2 (Γ),       Ak,η : H s−1/2 (Γ) → H s−1/2 (Γ),
                                                
       Bk,η : H s+1/2 (Γ) → H s−1/2 (Γ),       Bk,η : H s+1/2 (Γ) → H s−1/2 (Γ),
                                               
      Ck,η,η̂ : H s+1/2 (Γ) → H s−1/2 (Γ),    Ck,η,η̂ : H s+1/2 (Γ) → H s−1/2 (Γ),
are bounded. Further, for k > 0 and Re η = 0 the mappings for Ak,η , Ak,η ,
Bk,η and Bk,η                                                
                are invertible; the mappings for Ck,η,η̂ and Ck,η,η̂ are also
invertible provided also that Re η̂ ≥ 0.
Proof. That these mappings are bounded follows from Theorems 2.17 and
2.18. It is enough (cf. Remark 2.24) to show the invertibility of Ak,η , Bk,η ,
and Ck,η,η̂ , with the invertibility of the other operators following by passing
to adjoints. A main step in proving the invertibility of these three operators
is to show that each is Fredholm of index zero for |s| ≤ 1/2. But this fol-
lows from Theorem 2.25 since, for |s| ≤ 12 , Ak,η is a compact perturbation
of 12 I + Dk and Bk,η and Ck,η,η̂ are compact perturbations of Hk . These
compactness results follow from the boundedness of the mappings in The-
orem 2.17 and that the operator embedding H t (Γ) into H r (Γ) is compact
for −1 ≤ r < t ≤ 1. To establish invertibility, it remains to show injectivity
and, arguing as in the proof of Theorem 2.25, it is enough to show this
injectivity for the standard case s = 0. We give the proof of injectivity for
just one of these operators, namely Ak,η , which is the focus of much of the
rest of this article, following Theorem 2.7 in Chandler-Wilde and Langdon
(2007). The proofs for the other operators are similar.
   So suppose that φ ∈ H −1/2 (Γ) and Ak,η φ = 0 and let u = Sk φ. Then,
using (2.41) and Theorems 2.14 and 2.15, we see that u satisﬁes the interior
impedance problem (2.5) with h = 0 and β = η/k, in particular ∂n− u −
iηγ− u = Ak,η φ = 0. It follows from Theorem 2.3 that, provided Re η = 0,
u = 0 in Ω− . This (together with Theorems 2.14 and 2.15) implies that
u in Ω+ satisﬁes the homogeneous exterior Dirichlet problem ((2.12) with
h = 0), in particular γ+ u = γ− u = 0. It follows from Corollary 2.9 that
u = 0 in Ω+ so that φ = ∂n− u − ∂n+ u = 0.
  The implications of this for our combined potential integral equation for-
mulations is spelled out in the following corollary. This corollary provides
further the promised proof of the existence part of Theorem 2.10.
                 High-frequency acoustic scattering                         127

Corollary 2.28. Suppose that k > 0 and η ∈ C with Re η = 0. Then
both the following statements hold.
 (i) For every h ∈ L2 (Γ) the integral equation (2.71) has exactly one solu-
     tion φ ∈ L2 (Γ), and if h ∈ H s (Γ) for 0 ≤ s ≤ 1 then also φ ∈ H s (Γ).
     If h ∈ H 1/2 (Γ) and φ ∈ H 1/2 (Γ) is the unique solution of (2.71), then
     u given by (2.70) is the unique solution of (2.12). Conversely, if u is
     the unique solution of (2.12) then ∂n+ u ∈ H −1/2 (Γ) is the unique so-
     lution of (2.68). Further, if h = γ+ u ∈ H s (Γ) for 1/2 < s ≤ 1 then
     ∂n+ u ∈ H s−1 (Γ).
(ii) For every h ∈ H −1 (Γ) the integral equation (2.73) has exactly one
     solution φ ∈ L2 (Γ), and if h ∈ H s (Γ) for −1 ≤ s ≤ 0 then also
     φ ∈ H s+1 (Γ). If h ∈ H −1/2 (Γ) and φ ∈ H 1/2 (Γ) is the unique solu-
     tion of (2.73), then u given by (2.70) is the unique solution of (2.13).
     Conversely, if u is the unique solution of (2.13) then γ+ u ∈ H 1/2 (Γ)
     is the unique solution of (2.77). Further, if h = γ+ u ∈ H s (Γ) for
     −1/2 < s ≤ 0 then γ+ u ∈ H s+1 (Γ).
  The above corollary makes clear that the exterior Dirichlet, Neumann
and impedance BVPs can be solved by combined potential integral equation
formulations. Essentially the same boundary integral operators arise when
we solve the interior impedance BVP (2.5). To see this, extending the
notations (2.72) and (2.74), for η ∈ L∞ (Γ), we deﬁne the bounded operators
                                
Ak,η : H s (Γ) → H s (Γ) and Bk,η  : H s (Γ) → H s−1 (Γ), for 0 ≤ s ≤ 1, by
                                                        
                                           φ = H φ + i 1 I − D  (ηφ), (2.79)
  Ak,η φ = 12 φ + Dk φ − iSk (ηφ) and Bk,η        k       2      k

and, with Ak,η and Bk,η deﬁned in this way, deﬁne the bounded operator
Ck,η,η̂ , for η̂ ∈ L∞ (Γ), by (2.78). Thus the following result contains the
invertibility statements about Ak,η and Bk,η   in Theorem 2.27 as a special

exec
/bin/bash -lc "sed -n '9237,9348p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
                                      
                     (φ, ψ)H s (Γ) :=   (χi φ, χi ψ)H s (Γi ) .      (A.23)
                                        i

For |s| ≤ 1 the Sobolev space H s (Γ) is deﬁned to be the completion of
C ∞ (Γ) with respect to the norm this inner product induces. For 0 ≤ s ≤ 1,
equivalently, H s (Γ) is the set of those φ ∈ L2 (Γ) = H 0 (Γ) such that χi φ ∈
H s (Γi ) for each i. Deﬁne a mapping φ → φ∗ , from C ∞ (Γ) to (H s (Γ))∗ , for
0 ≤ s ≤ 1, by φ∗ (ψ) = φ, ψΓ , ψ ∈ H s (Γ), where
                                  
                       φ, ψΓ :=    φ ψ̄ ds = (φ, ψ)L2 (Γ) .           (A.24)
                                    Γ
It is not diﬃcult to see that this mapping extends to a bounded linear map
from H −s (Γ) to (H s (Γ))∗ ; indeed this map is an isomorphism since H −s (Γ)
is a realization of (H s (Γ))∗ , for |s| ≤ 1, when Γ is a Lipschitz graph. Thus
H −s (Γ) is a realization of (H s (Γ))∗ for 0 ≤ s ≤ 1 also in the general Lipschitz
case; indeed we see this holds for |s| ≤ 1 by passing to duals. Considered as
a mapping from H −s (Γ)×H s (Γ) → C, ·, ·Γ is a sesquilinear form which we
will refer to as the duality pairing. We will sometimes make the usual slight
abuse of notation and write φ, ψΓ as the integral Γ φ ψ̄ ds in cases where,
for some −1 ≤ s < 0, φ ∈ H −s (Γ), ψ ∈ H s (Γ) ⊂ L2 (Γ) but φ ∈ L2 (Γ).
   As discussed in McLean (2000), the space H s (Γ) does not depend on
the particular choice of families in Deﬁnition A.2 or on the choice of the
partition of unity. Further, while these choices aﬀect the deﬁnition of the
inner product (A.23), the norms arising from distinct choices are equivalent.
In particular, the norms on L2 (Γ) and H 0 (Γ) are equivalent.
   For general Lipschitz Γ, at each point x ∈ Γ ∩ Wi = Γi ∩ Wi , the for-
mulae for the unit normal and the surface gradient are given in terms of
the deﬁnitions (A.10) and (A.14), for φ ∈ H 1 (Γ), in the obvious way, and
(A.16) is again an equivalent norm on H 1 (Γ) and ∇Γ : H 1 (Γ) → (L2 (Γ))d
a bounded operator. The normal derivative operator ∂n is extended to the
general Lipschitz case, as a bounded operator H 2 (D) → L2 (Γ) through
(A.18), and (A.19) holds. The trace operator γ : H s (D) → H s−1/2 (Γ) re-
mains a bounded operator in the general Lipschitz case for 1/2 < s < 3/2
(i.e., (A.17) holds for u ∈ H s (D)), and has a continuous right inverse for
1/2 < s ≤ 1: in particular there exists a bounded linear operator
                             γ † : H 1/2 (Γ) → H 1 (D)
such that γγ † φ = φ, φ ∈ H 1/2 (Γ) (McLean 2000, Theorem 3.37). It follows
from (A.7) that, for 1 ≤ p ≤ 2, Lp (Γ) ⊂ H s (Γ), for s < −θ(d − 1), where θ
280       S. Chandler-Wilde, I. Graham, S. Langdon and E. Spence

is given by (A.6), and that, for some constant C > 0 depending only on p,
s, and Γ,
                    φH s (Γ) ≤ CφLp (Γ) , φ ∈ Lp (Γ).         (A.25)
For example, this inequality holds for 2(d − 1)/d < p ≤ 2 if s = −1/2.
  An essential tool throughout is the following version of the divergence
theorem (e.g., McLean 2000, Theorem 3.34).
Theorem A.4. (Divergence theorem) If D is a Lipschitz open set and
      ∞ (D))d then
F ∈ (Ccomp
                               
                     ∇ · F dx =   n · γF ds,
                          D              Γ
where n is the unit normal outwards from D.
  An important consequence of the divergence theorem, of the density of
  ∞ (D) in H s (D), and of the continuity of the trace and normal derivative
Ccomp
operators, is Green’s ﬁrst identity:
                                  
    ∇u · ∇v̄ dx = −     v̄ ∆u dx + γv̄ ∂n u ds, u ∈ H 2 (D), v ∈ H 1 (D).
  D                   D              Γ
                                                                     (A.26)
   For every Lipschitz open set D ⊂ Rd , let H 1 (D; ∆) denote the set of
v ∈ H 2 (D) = W21 (D) such that ∆v ∈ L2 (D) exists in a weak sense, that is,
there exists w ∈ L2 (D) such that D wu dx = D v∆u dx, for all u ∈ C0∞ (D),
in which case we deﬁne ∆v := w. H 1 (D; ∆) is a Hilbert space with the inner
product
                                 
                                   
              (u, v)H 1 (D;∆) :=     ∆u ∆v̄ + ∇u · ∇v̄ + u v̄ dx.
                                D
A standard result (Theorem 3.40 in McLean 2000) is that C0∞ (D) is dense
in H01 (D) := {u ∈ H 1 (D) : γu = 0}. This, together with (A.26) and the
weak deﬁnition of ∆v, imply the following version of Green’s ﬁrst identity:
                       
        ∇u · ∇v̄ dx = −   v̄ ∆u dx, u ∈ H 1 (D; ∆), v ∈ H01 (D).    (A.27)
      D                   D
   In the case that D is Lipschitz, the above formula (A.26) provides a means
of extending the deﬁnition of ∂n to a bounded operator ∂n : H 1 (D; ∆) →
H −1/2 (Γ). Recalling that H −1/2 (Γ) is a realization of the dual space of
H 1/2 (Γ) and recalling the isomorphism φ → φ∗ which takes H −1/2 (Γ) to
(H 1/2 (Γ))∗ , one deﬁnes φ = ∂n u ∈ H −1/2 (Γ), for every u ∈ H 1 (D; ∆), and
an associated φ∗ ∈ (H 1/2 (Γ))∗ , by
                          
                  ∗
                             
     φ, ψΓ = φ (ψ) :=       ∇u · ∇v̄ + v̄ ∆u dx, ψ ∈ H 1/2 (Γ),       (A.28)
                          D

where v := γ † ψ ∈ H 1 (D) satisﬁes γv = ψ. We will use the deﬁnition (A.28)
                 High-frequency acoustic scattering                          281

of ∂n u ∈ H −1/2 (Γ) particularly with ψ = γw, for some w ∈ H 1 (D), when
v = γ † γw on the right-hand side of this equation. In general γ † γw = w, but
w − γ † γw ∈ H01 (D) so that it follows from the deﬁnition (A.28) and (A.27)
that
                  
                     
   ∂n u, γwΓ =       ∇u · ∇w̄ + w̄ ∆u dx, u ∈ H 1 (D; ∆), w ∈ H 1 (D),
                   D
                                                                       (A.29)
another version of Green’s ﬁrst identity. When u ∈ H 2 (D) ⊂ H 1 (D; ∆),
it follows, comparing (A.26) and (A.29), that the two deﬁnitions we have
made for ∂n u coincide.
   The following regularity theorem (see McLean 2000, Theorem 4.24, or
Nečas 1967) will be very useful in this article. This result is proved using
Rellich-identity-type arguments, of the sort that are central to many of our
results in Section 5.

Theorem A.5. Suppose D is a Lipschitz open set and u ∈ H 1 (D; ∆).
Then ∂n u ∈ L2 (Γ) if and only if γu ∈ H 1 (Γ). Further, if ∂n u ∈ L2 (Γ) then,
for some C > 0 depending only on Γ,

exec
/bin/bash -lc 'curl -fsSL https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf | pdftoppm -f 4 -l 4 -singlefile -png -r 110 - /tmp/pharos-kirsch-3999bdfa-p83' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 1598ms:
exec
/bin/bash -lc "sed -n '1855,1929p' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
which appear to be new, will be an important tool in our investigation of
the k-dependence of condition numbers of BIE formulations in Section 5.
   We noted in Theorem 2.10 that the exterior Dirichlet problem (2.12) is
uniquely solvable. Let PDtN+
                                denote the mapping which takes h ∈ H 1/2 (Γ)
to ∂n u, where u is the solution to (2.12). This mapping PDtN +
                                                                 : H 1/2 (Γ) →
H −1/2 (Γ) is called the exterior Dirichlet to Neumann map or exterior Poin-
caré–Steklov operator. Similarly, let PNtD+
                                               : H −1/2 (Γ) → H 1/2 (Γ) denote
the mapping which takes h ∈ H −1/2 (Γ) to γu ∈ H 1/2 (Γ), where u is the
                                                                          +
solution to the exterior Neumann problem ((2.13) with β = 0). PNtD           is
called the exterior Neumann to Dirichlet map or sometimes the exterior
Steklov–Poincaré operator (Sauter and Schwab 2011). It is immediate from
these deﬁnitions that these mappings are inverses of each other; what is less
obvious, but follows easily from Green’s second formula (Theorem 2.19), is
that the Steklov–Poincaré and Poincaré–Steklov operators are both quasi-
self-adjoint. Thus
      +    +        +    +
                                    +         +
                                                      +        +
    PDtN PNtD  = PNtD  PDtN  = I, PDtN      = PDtN , PNtD    = PNtD  . (2.84)
                 High-frequency acoustic scattering                        129

   The importance of these mappings for our purposes is their close con-
nection with boundary integral operators. Indeed, we have from Corol-
lary 2.28(i) that, if u satisﬁes the exterior Dirichlet problem (2.12), then
∂n u is the unique solution of (2.68). Thus
                                          −1
                              +
                            PDtN  = Ak,η     Bk,η .                  (2.85)
                                                 +
We can deduce a further representation for PDtN       from Corollary 2.28(i)
                                                              +
based on solving (2.71) and can deduce representations for PNtD  from Corol-
lary 2.28(ii), but these representations can equally be read oﬀ from (2.84).
For example, combining (2.84) and (2.85), we see that
                         +    −1            
                 +
                PDtN = PDtN     = Ak,η      Bk,η = Bk,η 
                                                          A−1
                                                           k,η .

Let us summarize these representations in a theorem.
Theorem 2.31. It holds that
             −1                                               −1
  +
 PDtN = Ak,η            
                 Bk,η = Bk,η A−1       +      −1 
                              k,η and PNtD = Bk,η Ak,η = Ak,η Bk,η  .
               +
The operators PDtN : H 1/2 (Γ) → H −1/2 (Γ) and PNtD
                                                 +
                                                     : H −1/2 (Γ) → H 1/2 (Γ)
                                                                       +
are bounded, and have unique extensions to bounded operators PDtN           :
 2        −1            +       −1
L (Γ) → H (Γ) and PNtD : H (Γ) → L (Γ). Further,
                                           2

 +
PDtN : H 1/2+s (Γ) → H −1/2+s (Γ)    and    +
                                           PNtD : H −1/2+s (Γ) → H 1/2+s (Γ),
for |s| ≤ 1/2, and all these mappings are bounded.
   The above representations are only one of many possible boundary inte-
gral representations for the Poincaré–Steklov maps; indeed it is most usual
in the BIE literature (e.g., Steinbach 2008, Sauter and Schwab 2011) to use
representations directly in terms of Sk , Dk , Dk and Hk , avoiding combined
potential operators. One such representation follows from Theorem 2.26
and (2.57); we see that, for values of k for which Sk is invertible,
                                       
                             +
                          PDtN   = Sk−1 − 12 I + Dk .
For further such representation see Steinbach (2008) and Sauter and Schwab

web search: 
web search: 
codex
The adjoint signs, radiation constants, and shell-mode classification are consistent. The proof also keeps the controls at zeros of q and r, and confines its rank-two conclusion to generic fluid points. I’m finishing the collar calculation and final report checks.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: 
web search: On a Lipschitz open set O, the trace gamma:H^1(O) -> H^{1/2}(boundary O) is bounded and has a bounded linear right inverse. Its kernel is H_0^1(O). H^{-1/2}(boundary O) is the continuous anti-dual of H^{1/2}(boundary O) by the extension of the integral a conjugate(b). Chandler-Wilde Graham Langdon Spence 2012 Appendix A.4. ...
exec
/bin/bash -lc "rg -n '"'^A'"\\.[1-6]\\.|A\\.4\\.' ../literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
8808:A.1. Function spaces
8989:A.2. Lipschitz domains
9030:A.3. Sobolev spaces on the boundary and trace operators
9284:Theorem A.4. (Divergence theorem) If D is a Lipschitz open set and
9381:A.4. Maximal functions
9763:A.5. Exterior and interior traces

web search: 
web search: 
codex
The collar expansion checks out. I found one minor citation-label typo: the CWGLS trace passages are in Appendix A.3, not A.4; the cited pages and equations identify the correct results. I’m recording that note and writing the completed report.
exec
/bin/bash -lc 'mkdir -p /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f9e217b1a9b7928583d99f0e1a96fc327de3f669
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–8 sequentially under the stated nested-pair hypotheses and the separate single-obstacle hypotheses. No substantive mathematical errors or gaps were found. The statement supplies its hypotheses and objects; no hard-prohibition violation or inherited unproven conditional premise was found. Fact 2abf707933a28273 is used only for provenance, not as a mathematical premise.\n\nExternal references were checked using arXiv theorem search first, followed by the primary texts. The trace, potential, exterior-solvability and radiation inputs match [CWGLS2012](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf); the compactness, regularity, analyticity and Fourier inputs match [Hunter's 2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf); the shape derivative and spherical outgoing map match [Kirsch1993, Theorem 2.1 and equation (2.7)](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). The applicable smoothness and connected-exterior hypotheses are satisfied, without an interior nonresonance assumption. Minor bibliographic correction: the CWGLS trace and weak-normal-trace passages are in Appendix A.3, not A.4. The cited pages 279–281 and equations identify the correct results, so this creates no mathematical gap.\n\nThe Green representation signs, both real adjoints, Hilbert and distributional range-closure criteria, shape-derivative equivalence, smooth divisibility condition, and transverse-zero refinement are valid. The complete-wall identities correctly yield the physical annihilators and retain translations and axial rotations. The fixed incident plane rules out constant boundary phase, establishing patch backscatter surjectivity, generic fluid rank two, and rank at least one everywhere in the fluid, including for the separately stated general obstacle. No outer-wall rank-two conclusion is inferred.\n\nThe radiation identities have the stated FF4 constants and jump signs. Both nonradiating-kernel classifications retain the full shell eigenspace and the necessary zero-density quotient. The strict bounds by m−1 follow from the conjugation-matrix argument and nonconstant phase of r. The collar expansion, its integrated conditional form, and the local countertest are correct. The proof establishes the intermediate proposition while leaving adjoint radiation vanishing and fixed-pair exclusion unresolved, as expressly stated.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f9e217b1a9b7928583d99f0e1a96fc327de3f669
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–8 sequentially under the stated nested-pair hypotheses and the separate single-obstacle hypotheses. No substantive mathematical errors or gaps were found. The statement supplies its hypotheses and objects; no hard-prohibition violation or inherited unproven conditional premise was found. Fact 2abf707933a28273 is used only for provenance, not as a mathematical premise.\n\nExternal references were checked using arXiv theorem search first, followed by the primary texts. The trace, potential, exterior-solvability and radiation inputs match [CWGLS2012](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf); the compactness, regularity, analyticity and Fourier inputs match [Hunter's 2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf); the shape derivative and spherical outgoing map match [Kirsch1993, Theorem 2.1 and equation (2.7)](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). The applicable smoothness and connected-exterior hypotheses are satisfied, without an interior nonresonance assumption. Minor bibliographic correction: the CWGLS trace and weak-normal-trace passages are in Appendix A.3, not A.4. The cited pages 279–281 and equations identify the correct results, so this creates no mathematical gap.\n\nThe Green representation signs, both real adjoints, Hilbert and distributional range-closure criteria, shape-derivative equivalence, smooth divisibility condition, and transverse-zero refinement are valid. The complete-wall identities correctly yield the physical annihilators and retain translations and axial rotations. The fixed incident plane rules out constant boundary phase, establishing patch backscatter surjectivity, generic fluid rank two, and rank at least one everywhere in the fluid, including for the separately stated general obstacle. No outer-wall rank-two conclusion is inferred.\n\nThe radiation identities have the stated FF4 constants and jump signs. Both nonradiating-kernel classifications retain the full shell eigenspace and the necessary zero-density quotient. The strict bounds by m−1 follow from the conjugation-matrix argument and nonconstant phase of r. The collar expansion, its integrated conditional form, and the local countertest are correct. The proof establishes the intermediate proposition while leaving adjoint radiation vanishing and fixed-pair exclusion unresolved, as expressly stated.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified Sections 0–8 sequentially under the stated nested-pair hypotheses and the separate single-obstacle hypotheses. No substantive mathematical errors or gaps were found. The statement supplies its hypotheses and objects; no hard-prohibition violation or inherited unproven conditional premise was found. Fact 2abf707933a28273 is used only for provenance, not as a mathematical premise.\n\nExternal references were checked using arXiv theorem search first, followed by the primary texts. The trace, potential, exterior-solvability and radiation inputs match [CWGLS2012](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf); the compactness, regularity, analyticity and Fourier inputs match [Hunter's 2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf); the shape derivative and spherical outgoing map match [Kirsch1993, Theorem 2.1 and equation (2.7)](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). The applicable smoothness and connected-exterior hypotheses are satisfied, without an interior nonresonance assumption. Minor bibliographic correction: the CWGLS trace and weak-normal-trace passages are in Appendix A.3, not A.4. The cited pages 279–281 and equations identify the correct results, so this creates no mathematical gap.\n\nThe Green representation signs, both real adjoints, Hilbert and distributional range-closure criteria, shape-derivative equivalence, smooth divisibility condition, and transverse-zero refinement are valid. The complete-wall identities correctly yield the physical annihilators and retain translations and axial rotations. The fixed incident plane rules out constant boundary phase, establishing patch backscatter surjectivity, generic fluid rank two, and rank at least one everywhere in the fluid, including for the separately stated general obstacle. No outer-wall rank-two conclusion is inferred.\n\nThe radiation identities have the stated FF4 constants and jump signs. Both nonradiating-kernel classifications retain the full shell eigenspace and the necessary zero-density quotient. The strict bounds by m−1 follow from the conjugation-matrix argument and nonconstant phase of r. The collar expansion, its integrated conditional form, and the local countertest are correct. The proof establishes the intermediate proposition while leaving adjoint radiation vanishing and fixed-pair exclusion unresolved, as expressly stated.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f9e217b1a9b7928583d99f0e1a96fc327de3f669
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–8 sequentially under the stated nested-pair hypotheses and the separate single-obstacle hypotheses. No substantive mathematical errors or gaps were found. The statement supplies its hypotheses and objects; no hard-prohibition violation or inherited unproven conditional premise was found. Fact 2abf707933a28273 is used only for provenance, not as a mathematical premise.\n\nExternal references were checked using arXiv theorem search first, followed by the primary texts. The trace, potential, exterior-solvability and radiation inputs match [CWGLS2012](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf); the compactness, regularity, analyticity and Fourier inputs match [Hunter's 2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf); the shape derivative and spherical outgoing map match [Kirsch1993, Theorem 2.1 and equation (2.7)](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). The applicable smoothness and connected-exterior hypotheses are satisfied, without an interior nonresonance assumption. Minor bibliographic correction: the CWGLS trace and weak-normal-trace passages are in Appendix A.3, not A.4. The cited pages 279–281 and equations identify the correct results, so this creates no mathematical gap.\n\nThe Green representation signs, both real adjoints, Hilbert and distributional range-closure criteria, shape-derivative equivalence, smooth divisibility condition, and transverse-zero refinement are valid. The complete-wall identities correctly yield the physical annihilators and retain translations and axial rotations. The fixed incident plane rules out constant boundary phase, establishing patch backscatter surjectivity, generic fluid rank two, and rank at least one everywhere in the fluid, including for the separately stated general obstacle. No outer-wall rank-two conclusion is inferred.\n\nThe radiation identities have the stated FF4 constants and jump signs. Both nonradiating-kernel classifications retain the full shell eigenspace and the necessary zero-density quotient. The strict bounds by m−1 follow from the conjugation-matrix argument and nonconstant phase of r. The collar expansion, its integrated conditional form, and the local countertest are correct. The proof establishes the intermediate proposition while leaving adjoint radiation vanishing and fixed-pair exclusion unresolved, as expressly stated.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified Sections 0–8 sequentially under the stated nested-pair hypotheses and the separate single-obstacle hypotheses. No substantive mathematical errors or gaps were found. The statement supplies its hypotheses and objects; no hard-prohibition violation or inherited unproven conditional premise was found. Fact 2abf707933a28273 is used only for provenance, not as a mathematical premise.\n\nExternal references were checked using arXiv theorem search first, followed by the primary texts. The trace, potential, exterior-solvability and radiation inputs match [CWGLS2012](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf); the compactness, regularity, analyticity and Fourier inputs match [Hunter's 2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf); the shape derivative and spherical outgoing map match [Kirsch1993, Theorem 2.1 and equation (2.7)](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). The applicable smoothness and connected-exterior hypotheses are satisfied, without an interior nonresonance assumption. Minor bibliographic correction: the CWGLS trace and weak-normal-trace passages are in Appendix A.3, not A.4. The cited pages 279–281 and equations identify the correct results, so this creates no mathematical gap.\n\nThe Green representation signs, both real adjoints, Hilbert and distributional range-closure criteria, shape-derivative equivalence, smooth divisibility condition, and transverse-zero refinement are valid. The complete-wall identities correctly yield the physical annihilators and retain translations and axial rotations. The fixed incident plane rules out constant boundary phase, establishing patch backscatter surjectivity, generic fluid rank two, and rank at least one everywhere in the fluid, including for the separately stated general obstacle. No outer-wall rank-two conclusion is inferred.\n\nThe radiation identities have the stated FF4 constants and jump signs. Both nonradiating-kernel classifications retain the full shell eigenspace and the necessary zero-density quotient. The strict bounds by m−1 follow from the conjugation-matrix argument and nonconstant phase of r. The collar expansion, its integrated conditional form, and the local countertest are correct. The proof establishes the intermediate proposition while leaving adjoint radiation vanishing and fixed-pair exclusion unresolved, as expressly stated.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..f9e217b1a9b7928583d99f0e1a96fc327de3f669
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T082453Z_3999bdfa11b5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 0–8 sequentially under the stated nested-pair hypotheses and the separate single-obstacle hypotheses. No substantive mathematical errors or gaps were found. The statement supplies its hypotheses and objects; no hard-prohibition violation or inherited unproven conditional premise was found. Fact 2abf707933a28273 is used only for provenance, not as a mathematical premise.\n\nExternal references were checked using arXiv theorem search first, followed by the primary texts. The trace, potential, exterior-solvability and radiation inputs match [CWGLS2012](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf); the compactness, regularity, analyticity and Fourier inputs match [Hunter's 2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf); the shape derivative and spherical outgoing map match [Kirsch1993, Theorem 2.1 and equation (2.7)](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). The applicable smoothness and connected-exterior hypotheses are satisfied, without an interior nonresonance assumption. Minor bibliographic correction: the CWGLS trace and weak-normal-trace passages are in Appendix A.3, not A.4. The cited pages 279–281 and equations identify the correct results, so this creates no mathematical gap.\n\nThe Green representation signs, both real adjoints, Hilbert and distributional range-closure criteria, shape-derivative equivalence, smooth divisibility condition, and transverse-zero refinement are valid. The complete-wall identities correctly yield the physical annihilators and retain translations and axial rotations. The fixed incident plane rules out constant boundary phase, establishing patch backscatter surjectivity, generic fluid rank two, and rank at least one everywhere in the fluid, including for the separately stated general obstacle. No outer-wall rank-two conclusion is inferred.\n\nThe radiation identities have the stated FF4 constants and jump signs. Both nonradiating-kernel classifications retain the full shell eigenspace and the necessary zero-density quotient. The strict bounds by m−1 follow from the conjugation-matrix argument and nonconstant phase of r. The collar expansion, its integrated conditional form, and the local countertest are correct. The proof establishes the intermediate proposition while leaving adjoint radiation vanishing and fixed-pair exclusion unresolved, as expressly stated.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
167,053
{
  "verification_report": {
    "summary": "Verified Sections 0–8 sequentially under the stated nested-pair hypotheses and the separate single-obstacle hypotheses. No substantive mathematical errors or gaps were found. The statement supplies its hypotheses and objects; no hard-prohibition violation or inherited unproven conditional premise was found. Fact 2abf707933a28273 is used only for provenance, not as a mathematical premise.\n\nExternal references were checked using arXiv theorem search first, followed by the primary texts. The trace, potential, exterior-solvability and radiation inputs match [CWGLS2012](https://people.bath.ac.uk/eas25/acta_numerica_final.pdf); the compactness, regularity, analyticity and Fourier inputs match [Hunter's 2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf); the shape derivative and spherical outgoing map match [Kirsch1993, Theorem 2.1 and equation (2.7)](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). The applicable smoothness and connected-exterior hypotheses are satisfied, without an interior nonresonance assumption. Minor bibliographic correction: the CWGLS trace and weak-normal-trace passages are in Appendix A.3, not A.4. The cited pages 279–281 and equations identify the correct results, so this creates no mathematical gap.\n\nThe Green representation signs, both real adjoints, Hilbert and distributional range-closure criteria, shape-derivative equivalence, smooth divisibility condition, and transverse-zero refinement are valid. The complete-wall identities correctly yield the physical annihilators and retain translations and axial rotations. The fixed incident plane rules out constant boundary phase, establishing patch backscatter surjectivity, generic fluid rank two, and rank at least one everywhere in the fluid, including for the separately stated general obstacle. No outer-wall rank-two conclusion is inferred.\n\nThe radiation identities have the stated FF4 constants and jump signs. Both nonradiating-kernel classifications retain the full shell eigenspace and the necessary zero-density quotient. The strict bounds by m−1 follow from the conjugation-matrix argument and nonconstant phase of r. The collar expansion, its integrated conditional form, and the local countertest are correct. The proof establishes the intermediate proposition while leaving adjoint radiation vanishing and fixed-pair exclusion unresolved, as expressly stated.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
