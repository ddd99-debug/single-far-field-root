# R2A16 — uniform local actual Dirichlet/Gevrey input

Original author stage11r2a; integrated revision by stage11a, round44.
execution_backend: PHAROS; 2026-10-22 UTC.
Status: **AUTHOR_UNVERIFIED. Complete norm-budget revision; no native gate.**
The original complete candidate 58d4591043c22a62 was rejected in run
20261022T080054Z_4f01f5c85aea (wrong / 1 critical / 0 gaps). This revision
retains all four conclusions and the component-summed norm below. Its
internal proof replaces the false tensor-to-component conversion and
recomputes all dependent budgets. The old verdict remains unchanged;
this new object has no native correctness verdict or accepted fragment.
All new lemmas are internal to P.md. This is not an accepted repair of
R2A14 or a signed-response, self-map, control-cost, or zero-wall theorem.

## Fixed physical data and the independent ball

Fix the original k>0, d in the real unit sphere, and p(x)=exp(ik d·x)
with coefficient one. Fix one finite legal CB material D*: a nonempty
bounded path-connected open subset of R³, with a connected compact
one-sided embedded C∞ complete boundary Γ*, and connected complete
own exterior. Let U*=p+s* be its actual sound-soft field, with s*
outgoing, and let q*=∂ν U*, where ν points from material into fluid.
Assume a protected open boundary patch is real analytic and contains
an actual transverse zero of q*. No analyticity is assumed elsewhere.

This includes the actual finite body in fact 710f3a7e2925744b, Part B:
fix its ε and then one strictly positive h before making any choice
below. Its selected zero lies on an exactly unchanged spherical patch.
No estimate here is uniform when those parameters degenerate.

Fix a real analytic chart X0:V→Γ* containing that zero, compactly
nested source regions Vout compactly contained in Vmid compactly
contained in V, a positive normal-collar thickness, and positive
separations from the rest of the wall and the artificial collar edges.
The reference chart may be the actual q*-coordinate chart: P.1 and
P.7 construct its analytic bounds internally from the fixed problem.
Fix a compact support set S contained in Vout (including, if desired,
the preassigned protected annulus of R2A15). Fix s>1 and ρ>0 BEFORE
choosing any graph. Define, for a function on a real d-dimensional
coordinate set V and multi-indices α,

    |v|s,r;V = Σα r^|α|/(|α|!)^s ||∂α v||L∞(V).             (1)

Use the sum of component norms for vectors and matrices, including
every scalar matrix entry. A complex scalar counts as one component
with absolute-value norm; its real/imaginary two-vector is accounted
for explicitly in P.7. All derivative tensors use induced l1 norms
only for the auxiliary pair estimates in P.1; these do not replace (1).
Define the independent ball

    B = {f∈C∞(Γ*;R): supp f⊂X0(S), |f∘X0|s,ρ;V≤δ}.       (2)

Functions supported on a closed set are required to have smooth zero
extension. The family is not an output image. Df is the actual normal
graph material, realized by the fixed compactly supported tubular
ambient map. Put Xf(z)=X0(z)+f(X0(z))ν0(z), Γf=∂Df, and let Uf,
qf=∂νf Uf be the complete original-plane field and scalar conormal.

The fixed data also include a truncation sphere on which the map is
identity, the full outgoing operator TR, the norm K*=||B*^-1|| of the
complete fixed weak inverse, its finite perturbation and collar
constants, and one finite global H1/2 trace-lifting norm. They are
finite geometric data, not universal constants or projected inverses.

For observations, prescribe the complete compact complex collar O
used in the full observation norm. It has an open enlargement O+
with a positive coordinate-polydisk margin ηo, and satisfies the
strict source-to-entire-wall separation and square-root-branch
conditions in P.6. These are satisfied by the collar with imaginary
width less than half its real source clearance in R2A15. Also fix the
complete compact complex direction set Z in {ζ∈C³:ζ·ζ=1}, an open
enlargement Z+, and a finite analytic atlas with coordinate margin ηζ.
The dot is bilinear. No measured incident fields are added.

## Claimed local input theorem

There is a δ>0 and explicitly constructed positive output widths and
finite common bounds, depending only on the named data, with the
following properties simultaneously for every f in (2). P.md gives
the choices in their order, including the width and amplitude recipes;
no conclusion below is an assumption of that recipe.

1. **Actual conormal.** Df remains legal CB, its full weak inverse has
norm at most 2K*, and

    |qf∘Xf|s,rq;Vout ≤ Cq.                                 (3)

Cq includes the actual nonzero starting norm, bounded by a fixed local
constant times 2K*||ℓp||. rq comes from the flattened coefficient
bounds, the finite Dirichlet estimate, and the real patch gaps.

2. **Nonhomogeneous full outgoing DtN.** Fix a separate input width
ρb>0. Let b be a complete trace on Γf, with pulled trace b# in
H1/2(Γ*) and local pullback b(Xf(z)) in the class (1) on Vmid.
No global Gevrey hypothesis on b is imposed. For the complete outgoing
Dirichlet solver Ef and Λfb=∂νf Efb there are rΛ>0, CΛ<∞ such that

    |(Λfb)∘Xf|s,rΛ;Vout
      ≤ CΛ ( |b∘Xf|s,ρb;Vmid + CE ||b#||H1/2(Γ*) ),        (4)

where CE=CL(1+2K* MB), CL is the fixed trace lift norm and MB a common
full weak-form bound. The same conclusion applies after multiplication
by a prescribed Gevrey cutoff, at the minimum of its width and rΛ,
with its norm included. The exact conormal contains tangential b
derivatives, as displayed in P.5. This is a local upper estimate for
the full operator, including the response to remote rough trace data.

3. **Complete separated kernels and observation derivatives.** Let

    Gf(o,y)=Φk(y-o)-Ef[Φk(·-o)|Γf](y),
    Φk(x)=exp(ik sqrt(x·x))/(4π sqrt(x·x)),
    Pf(o,y)=∂νy Gf(o,y),
    Kf(ζ,y)=∂νy Uf[y;exp(-ik ζ·y)].                        (5)

The latter notation means the total zero-wall solution for a
mathematical test plane, used only to represent the kernel. Pf is the
actual Poisson kernel for physical surface area; Kf is its FF4 kernel:

    Efb(o)=∫Γf Pf(o,y)b(y)dSy,
    FEfb(ζ)=∫Γf Kf(ζ,y)b(y)dSy,
    Efb(rθ)=exp(ikr)FEfb(θ)/(4πr)+O(r^-2).                (6)

There are rK>0, CK<∞ such that on the ENTIRE prescribed compacts,
for every observer multi-index β,

    |∂o^β Pf(o,Xf(·))|s,rK;Vout
        ≤ CK β! ηo^-|β|,
    |∂ζ^β Kf(ζ,Xf(·))|s,rK;Vout
        ≤ CK β! ηζ^-|β|.                                 (7)

Direction derivatives mean the specified analytic coordinates of
the finite atlas. The separated Gf itself has the corresponding
estimate on a smaller real source collar, with its full three real
source coordinates and a named width rG. P.6 gives finite-load bounds
over O+ and Z+, including the actual full inverse and all modes.
The source width is real Gevrey. No holomorphic source continuation
is claimed when s>1.

4. **Actual q coordinates and transport.** Write
Qf(z)=(Re(qf(Xf(z))),Im(qf(Xf(z)))). There are nested real image disks
W compactly contained in W+, with positive image margin ηw, such
that the actual inverses Zf=(Qf)^-1 exist on W+, take values in
Vout, and satisfy a common positive singular-value bound for DQf.
These finite-order properties use fact 9c6765dbbdd8695f. In addition,
this proof supplies a real Gevrey inverse bound

    |Zf|s,rZ;W ≤ CZ,                                     (8)

where rZ explicitly depends on the bound and width in (3), the
singular-value lower bound σ, and ηw. In P(70) the corrected bound is
CZ=8AZ, with AZ bounding the real inverse in the l1 convention.
For every two-variable m-component object with auxiliary pair (Ai,Bi),
P(73) uses the actual component count and the bound 4m Ai.
Full Jacobians and their scalar entries have the additional derivative
accounting in P(15). Put

    xf(w)=Xf(Zf(w)),
    gf(z)=DXf(z)^T DXf(z),
    μf(w)=sqrt(det gf(Zf(w))) |det DZf(w)|.               (9)

The maps xf, the metric gf and its inverse, their q-coordinate
pullbacks, μf and μf^-1 all have positive common output widths and
finite common norms. P.7 gives a finite budget calculation for them
and positive upper and lower bounds for μf. If rhat is supported in
W with finite Gevrey norm, the exact density transport

    rf(xf(w))=μ0(w) rhat(w)/μf(w)                        (10)

has a bound at a positive common width, linear in the rhat norm,
and preserves ∫Γf rf dS=∫W μ0 rhat dw, including exact zero mean.
On every fixed protected annulus a≤|w|≤b contained in W, division
by qf or its conjugate in the actual chart has an explicit positive
width depending on a and the annulus margin. Division is not made
at the zero. P.7 also gives the corresponding bound in reference
coordinates when a lower bound for |qf| is supplied.

## Exact scope

This is the necessary local input requested in TASK. Its new proof is
author-level and unverified; the only native facts used at their stated
scopes are 710f3a7e2925744b, 9c6765dbbdd8695f and edce6d1507222d53.
Murthy's original Dirichlet recursion is specialized and proved with
the actual coefficients, rather than imported as a uniformity claim.

The amplitude may be large, the permissible δ may be small, and the
q-coordinate width may deteriorate with the full resonant inverse
or the q-chart margin. There is no uniform small-mouth assertion.
In particular this theorem does not pay N41's actual target-tail
control price, the signed quadratic carrier remainder, a Gevrey
self-map, an exact control inverse, a nonlinear iteration, or a
complete second zero wall. General CB uniqueness and construction
of a complete original counterpair remain unresolved.
