# C001 — exact two-cut collar and its physical feed

AUTHOR_RESEARCH / CHECKPOINT. This is an auxiliary test of a construction
mechanism, not a CB pair, and not a new scalar-resonator program.

## Object and geometry

Fix the original k,d,p. A lawful prospective material is a finite positive
thickness smooth handlebody containing a straight fluid collar
Q=Omega x (0,L), where Omega is a bounded smooth connected planar domain.
The lateral wall partial Omega x (0,L) is an actual sound-soft wall. Outside
this collar the handle returns through smooth, finite bends to the unbounded
own fluid. All bend, cap and channel walls belong to the actual material and
must carry zero total field. This local description alone does NOT certify a
matched pair or determine the external geometry. No zero-thickness limit is used.

The reason for testing this mechanism is precise: two zero cuts in a channel
could in principle isolate a replaceable standing-wave cell. The test below
asks whether that can be driven by the ACTUAL original-plane exterior Cauchy
data. It does not prescribe arbitrary modal feeding or an incident coefficient.

## Complete spectral calculation

Let (lambda_n,phi_n) be the entire real Dirichlet spectral resolution of
-Delta_Omega, with multiplicities. For a Helmholtz solution W in Q with zero
lateral trace write a_n(z)=int_Omega W(y,z) phi_n(y)dy. Weak testing gives

    a_n''+(k^2-lambda_n)a_n=0.

If W(y,0)=W(y,L)=0, then with b_n=a_n'(0),

    a_n(z)=b_n sin(beta_n z)/beta_n,  lambda_n<k^2,
    a_n(z)=b_n z,                    lambda_n=k^2,
    a_n(z)=b_n sinh(alpha_n z)/alpha_n, lambda_n>k^2,

where beta_n=sqrt(k^2-lambda_n), alpha_n=sqrt(lambda_n-k^2).
Consequently b_n=0 except for lambda_n<k^2 with beta_n L in pi*N.
The threshold and EVERY evanescent mode vanish exactly. The remaining set is
finite because the cross-section Dirichlet spectrum tends to infinity.
No spectral truncation was made to derive this conclusion.

Thus a proposed two-cut cell imposes the exact endpoint condition

    partial_z W|0 in E_L,
    E_L=span{phi_n:lambda_n<k^2, sqrt(k^2-lambda_n)L in pi*N}.

It additionally fixes partial_z W|L coefficientwise by (-1)^m. Tuning a
single resonance gives only a candidate nonzero E_L; it does not put the
physical source in E_L.

## First nonautomatic matching equation

Let E be the actual outside fluid after cutting out Q. On the two ports use
the complete zero-extension trace space X. Write its affine exterior Cauchy
relation for the SAME p as

    eta_E = eta_p + Lambda_E^+ v.

This notation is permitted only when the corresponding connected exterior
Dirichlet problem is well posed; otherwise retain the relation itself.
If both proposed cuts are zero, v=0. The necessary feed is therefore

    -eta_p = (b, -C_L b),   b in E_L,

up to the explicitly opposite port normal orientations, where C_L acts by
(-1)^m on the resonant modes. In particular the complete high-mode projection
of EACH actual component of eta_p must vanish, and the low components must
obey the transfer relation. eta_p depends on every actual outer/root/bend wall.
It is not a source-control vector. Selecting b cannot change eta_p.

For any prospective second material the second affine exterior relation and
its own whole-layer identity must also hold. With Phi=e^(ik|x-y|)/(4pi|x-y|),
q_j=partial_nu_j U_j and H_j=S_j q_j, the required physical identity is

    H_j=p in all D_j,  H_j=-s_j in G_j,

with normal directed from material to fluid. Equivalently U_j=p-H_j in G_j.
The sign follows from the exterior Green representation and the normal jump.
The densities are outputs of the complete physical fields, not additional
incident controls. Equal outside layers is necessary for equal far fields.

## Failed substitution and scope

The substitution 'choose the resonant cell coefficient b, hence impose a
zero cap without changing the exterior' fails at -eta_p=(b,-C_L b). This is
an infinite family of actual compatibility conditions, including an EXACT
vanishing tail. It is not satisfied by choosing a length or a real amplitude.
No claim that such compatibility is universally impossible has been proved.
The test cannot be advertised as a construction or as full-CB exclusion.

A substantial next structure would have to replace isolated resonant feeding
by an exact nonmultiplicative interface transformation that preserves actual
original-plane forcing, both traces and all wall conditions. Route C next
tests finite Euclidean transplantation at the level of the whole field;
this is not a thin-connector inheritance step.

## Reproduction and dependencies

The calculation follows by pairing the weak equation with each phi_n and
solving the displayed scalar ODE, including beta=0. It uses the full spectral
resolution of a bounded smooth Dirichlet cross-section. No computation,
floats, optimization, service acceptance or formalization was performed.
