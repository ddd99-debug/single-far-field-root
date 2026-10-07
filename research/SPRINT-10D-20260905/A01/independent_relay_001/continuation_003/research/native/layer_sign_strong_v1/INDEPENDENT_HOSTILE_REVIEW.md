# Independent hostile review of C003-LAYER-STRONG

RH_MODE=RETHLAS_ONLY. Reviewer independently reconstructed the parent's
seed before reading the complete frozen candidate. No authorship edits,
verifier calls, subagents or outside-workspace reads were performed.
Only this separate review file and mandatory append-only native memory
were written. Native verification and final outputs remain parent-owned.

## Frozen inputs and conclusion

Read statement.md and blueprint.md in full. Their reviewed hashes are:

    d7656d3dc1bf0f8fe8a43f6dd384631c969228729e6c26d4d1f1bbb915e1185b  statement.md
    e23f70d13bcb20225f078410bc3f42f5e7823928f9232fdb1cfb53317edf4a97  blueprint.md

No internal error or gap was found. The construction satisfies the
stated exterior PDE, radiation, common nonzero far field and both
full complex scalar self-energy identities, while the compact
difference has strictly positive energy. It is not a physical
equal-data obstacle pair. The candidate's full-boundary obstruction
is valid; the independent pointwise test below actually shows that
each of the two proposed full boundary conditions fails separately.

## 1. Layer sign, radial derivative jumps and energy

The sign convention is essential: Phi=exp(ik|x-y|)/(4*pi*|x-y|)
satisfies (-Delta-k^2)Phi=delta. A continuous radial piecewise
Helmholtz function therefore has density v'(R-)-v'(R+) on its
interface sphere.

For a=1/(2k), b=1/k and t_0=1/2, the candidate has v(a)=1, v(b)=0,
and the removable value v(0)=1/(2*sin(t_0)). Direct differentiation
gives the inner jump 2k*cot(t_0) and the outer jump
-k/(2*sin(t_0)). These are exactly sigma_a and sigma_b. Continuity
and the zero outer trace give a compact H^1 field; the only
distributional sources are these surface layers, not volume terms.

Thus v=S_a sigma_a+S_b sigma_b=A_0-B_0. This also follows without
any general jump theorem from the explicit constant-sphere formulas

    S_(sphere R) sigma (r)
      =sigma*R*exp(ikR)*sin(kr)/(kr),  r<R,
      =[sigma*R*sin(kR)/k]*exp(ikr)/r, r>R,

with continuous traces at R and removable value at r=0. The outgoing
global uniqueness argument used in the candidate is valid as well.

The sphere far-field formula is sigma*R^2*sin(kR)/(kR). It gives
f_0=cos(t_0)/k for both A_0 and B_0, with the latter using density
-sigma_b. Piecewise integration by parts gives

    q(v)=4*pi*a^2*sigma_a*v(a)+4*pi*b^2*sigma_b*v(b)
        =2*pi*cot(t_0)/k>0.

The sign and every factor of k are consistent. For the two disjoint
translated supports, q(v-v_c)=2q(v). After the common scalar
normalization, the energy is multiplied by |lambda|^2, as stated
in the frozen proof; it is not left at its unscaled value.

## 2. Geometry, exterior equations and common far field

The center separation |c|=4*pi/k exceeds 2b. Hence each obstacle is
a union of two disjoint balls with smooth one-sided boundaries and
connected full exterior. The different ball radii at zero show the
two obstacles are distinct. Disconnected obstacles are permitted
by the original target; no connected-D assumption has entered.

Each w_j has sources only on its own obstacle boundary, so it solves
Helmholtz on its complete exterior. Each is a sum of outgoing layers.
Translation contributes exp(-ik*theta dot c), giving

    F(theta)=f_0*(1+exp(-ik*theta dot c)).

The chosen e perpendicular to d yields F(d)=2f_0!=0. Direct spherical
integration gives

    ||F||^2=8*pi*f_0^2*(1+sin(k|c|)/(k|c|))=8*pi*f_0^2.

The compact difference is exactly v-v_c, not merely nonradiating at
leading order. The common data therefore hold as a complete complex
far-field function, with no finite-mode or numerical approximation.

## 3. Full complex self-energy and the isometry

For any smooth complex layer density, the quadratic form of each
real symmetric part of Phi is real. The identity

    Im Phi(x,y)=k/(16*pi^2)*integral_S2 exp(ik*theta dot (x-y))dS

then gives Im Q=k||F||^2 by Fubini with the candidate's 1/(4*pi)
far-field normalization. The sign is positive for the outgoing
fundamental solution used here. A source convention with -Phi would
change it; none is imported into this proof.

The map I(x)=c-x transports the two boundary surfaces and their scalar
densities exactly. It preserves surface measure and the outgoing
kernel because it preserves distances. It does not complex-conjugate
the kernel or the densities. Thus it proves Q_1=Q_2 as complex numbers,
not Q_1=conjugate(Q_2). The incident field itself is not invariant:
p(Ix)=conjugate(p(x)) because c dot d=0. The candidate does not use
incident invariance in this argument; Q depends only on the source
and layer potential, so this causes no gap.

The following additional closed formula independently checks Q.
Write u=cos(1/2), s=sin(1/2), and R=|c|=4*pi/k. The two individual
sphere self-terms are

    Q_aa=(4*pi/k)*(u^2/s)*exp(i/2),
    Q_bb=(2*pi/k)*(u/s)*exp(i).

Each cross term is 4*pi*f_0^2*exp(ikR)/R. Indeed the exterior field
of the other constant sphere is 4*pi*f_0 times the fundamental
solution centered at that sphere, and integrating it against the
first density gives this value by the same exterior sphere formula.
The two cross terms therefore sum to 2u^2/k. Consequently

    Q=(1/k)*[2*pi*cot(1/2)*(1+2*cos(1))+2u^2+i*8*pi*u^2].

In particular Im Q=8*pi*u^2/k=kN>0. This confirms nonvanishing
without any numerical estimate. The integral definition of Q in the
candidate is already exact and sufficient; this formula is an audit
check, not a required correction to frozen inputs.

## 4. Exact scalar normalization

The necessary full-boundary scalar identity has the correct
conjugation:

    Q(eta)=-integral p*conjugate(eta)
          =-4*pi*conjugate(F_eta(d)).

Since F(d) and Q are both nonzero, the candidate's
lambda=-4*pi*conjugate(F(d))/Q is nonzero. Multiplying
lambda*Q=-4*pi*conjugate(F(d)) by conjugate(lambda) gives

    |lambda|^2*Q=-4*pi*conjugate(lambda*F(d)).

The left side is precisely Q_(Sigma_j)(lambda*rho_j) for each j;
the right side uses their common normalized far field A=lambda F.
Thus both real and imaginary scalar equations hold simultaneously.
The incident wave remains p with coefficient one: only the layer
densities and outgoing fields were rescaled. Positive difference
energy survives as |lambda|^2*4*pi*cot(1/2)/k.

This is a full complex scalar identity, not the full two-input
scattering-operator optical identity and not a pointwise Dirichlet
condition. The candidate correctly retains those distinctions.

## 5. Whole-boundary failure: two independent checks

The candidate's nonresonance argument is valid. A zero-trace
Helmholtz field in a ball of radius R<=1/k extends by zero to its
bounding cube. The one-coordinate Poincare inequality gives
||h||^2<=(2R/pi)^2||grad h||^2. Green's identity gives
||grad h||^2=k^2||h||^2, and 2kR/pi<1 forces h=0. The layers are
smooth interior Helmholtz fields in their respective components:
their other sphere source is outside that component. Thus if both
whole-boundary conditions held, both total fields would vanish at
zero in the overlap. Their difference there is
lambda/(2*sin(1/2))!=0, the stated contradiction. No hidden
interior-eigenfunction assumption is used.

A simpler independent pointwise check proves more. The two points
x=+a*d and x=-a*d lie on the origin-centered component of Sigma_1.
Both A_0 values are equal by radial symmetry; both B_c values are
equal because c is perpendicular to d, so the distances to c agree.
Hence w_1(a*d)=w_1(-a*d). But

    p(a*d)-p(-a*d)=2i*sin(1/2)!=0.

Therefore p+lambda*w_1 cannot vanish at both boundary points. For
Sigma_2 use x=+b*d and x=-b*d: radial symmetry similarly gives equal
w_2 values, whereas the plane-wave difference is 2i*sin(1)!=0.
Thus the second full boundary condition also fails separately.
This strengthens the candidate's sufficient 'at least one fails'
conclusion without altering its statement.

## 6. Scope and first unresolved physical implication

The countertest genuinely retains fixed k,d, coefficient-one
incidence, admissible geometry, complete exterior Helmholtz and
radiation equations, surface-only sources, common full far field,
and the displayed full complex scalar identities. It disproves
deriving q<=0 from just these conditions. Its compact difference
is not the difference of two actual physical zero extensions,
because the required whole-boundary cancellations fail. It therefore
does not refute any sign theorem restricted to such physical
extensions, nor provide a physical equal-data obstacle pair.

No unsupported internal line was found in the scoped theorem. The
first remaining original implication is whether full pointwise
sound-soft realization at the prescribed single plane wave excludes
a distinct equal-data obstacle or allows an exact pair. Matching the
complex scalar self-energies does not settle that implication.

## Grounding and reproducibility

The exact radial and sphere formulas, compact-support energy, kernel
imaginary part and change of variables above are independently
reproducible by differentiation and surface integration. No numerical
computation is claimed. A native theorem search returned
arXiv2109.15013 Definition2.4, whose layer uses the opposite negative
Green-function convention, and arXiv1901.04330 Lemma2.4, a Maxwell
estimate. Neither was imported. The proof relies on its explicitly
stated elementary PDE facts and exact formulas; no missing search
result was treated as evidence against a claim.

The original statement and proof remain unchanged at the hashes
listed above. Native verification is not this independent review.

Terminal verdict: CHECKPOINT
