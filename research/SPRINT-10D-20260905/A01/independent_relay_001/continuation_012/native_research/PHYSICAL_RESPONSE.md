# Exact response to an extra component: the resonance freedom radiates nothing

RH_MODE=RETHLAS_ONLY. Author calculation; not native-verifier output.
This develops and countertests the selected physical operator method. It
does not solve the original single-plane problem.

## Statement and hypotheses

Keep the original k,d and p_d with coefficient one. Let D be an original
admissible obstacle and let E be a nonempty bounded smooth open set with
closure(E) contained in G_D. Suppose D union E is admissible; in particular
its exterior is connected. No interior spectral exclusion is imposed.
Write Gamma=boundary(E), with normal from E into its exterior.

For smooth complex mu on Gamma define v_mu in G_D as the outgoing solution
of

    (Delta+k^2)v_mu=-mu delta_Gamma,
    v_mu=0 on boundary(D).

It can be constructed as the free single-layer potential
P_mu(x)=integral_Gamma exp(ik|x-y|)mu(y)/(4pi|x-y|) dS_y, plus the
outgoing exterior Dirichlet solution with datum -P_mu on boundary(D).
This is also integral_Gamma G_D(x,y)mu(y)dS_y. Define S_D,E mu as its
continuous trace on Gamma and A_D,E mu as its far field, in the common
e^(ikr)/r normalization.

Let

    N_E={partial_nu phi: phi smooth on closure(E),
                        (Delta+k^2)phi=0 in E, phi=0 on Gamma}.

Then

    ker A_D,E = ker S_D,E = N_E,                              (1)
    Im integral_Gamma conjugate(mu) S_D,E mu
       = k ||A_D,E mu||_L2(S2)^2.                            (2)

Thus the kernel is independent of the original background D.

If U_+=U_(D union E), q_+=partial_nu U_+ on Gamma, and b=U_D|Gamma,
then the exact original coefficient-one physical fields satisfy

    S_D,E q_+=b,
    f_D-f_(D union E)=A_D,E q_+.                             (3)

These formulas hold at every interior resonance. Changing q_+ to q_++n,
n in N_E, changes neither its trace nor its radiated far field. Equality
of the original far fields is equivalent to b=0. Resonant density freedom
therefore supplies no adjustable far-field cancellation parameter.

## Dependencies and conventions

Use the exterior Dirichlet and continuation facts stated in PROOF.md.
The fundamental solution Phi=e^(ik|x-y|)/(4pi|x-y|) satisfies
(Delta+k^2)Phi=-delta_y. For smooth density on a smooth surface its
single-layer integral is continuous, smooth on each open side, and has
the distributional equation just stated. Continuity follows by locally
splitting off the weak integrable 1/|x-y| singularity; smooth side
regularity is the usual smooth-surface potential property. Equivalently,
the derivative difference is partial_nu^-v-partial_nu^+v=mu, since the
distributional Laplacian of a continuous piecewise smooth function has
surface density partial_nu^+v-partial_nu^-v.

The standard single-layer statement and sign conventions were checked in
Serranho-2007-dissertation, Theorem 2.9, pp.21-22, paper_id as named,
arXiv id not identified, https://d-nb.info/988952734/34. That statement's
source refers its full classical potential proof to textbooks; no claim
is made to have read a proof not present there. The new kernel argument
below follows directly from the distributional equation, rather than
from an unexamined all-frequency inverse formula.

## Proof

The free potential is smooth near boundary(D), by separation. Therefore
the construction using the outgoing Dirichlet correction exists at every
k and is unique: the difference of two constructions is a globally
homogeneous outgoing solution on G_D with zero boundary data, hence zero.

If A_D,E mu=0, Rellich and continuation on the connected exterior of
D union E give v_mu=0 there. Continuity gives zero trace on Gamma. The
restriction phi=v_mu|E is a smooth Dirichlet eigenfunction (or zero) in E.
In G_D, v_mu is its extension by zero. Direct Green integration gives

    (Delta+k^2)(phi 1_E)=-(partial_nu phi)delta_Gamma.          (4)

Compare (4) with the defining equation to obtain mu=partial_nu phi.
Conversely, for any such phi, its zero extension in G_D has the correct
source, zero trace on boundary(D), and is zero near infinity. Uniqueness
of the outgoing source problem identifies it with v_mu. Hence its far
field and trace both vanish. Finally, S_D,E mu=0 makes v_mu an outgoing
zero-Dirichlet solution in the exterior of D union E, hence zero there.
This also gives A_D,E mu=0, proving (1).

For (2), add Green's first identity in E and in the exterior region
between boundary(D union E) and a large sphere. The boundary(D) term
vanishes. The common Gamma trace w=S_D,E mu contributes
integral_Gamma conjugate(w)(partial_nu^-v-partial_nu^+v)
=integral_Gamma conjugate(w)mu. The volume integrals are real. Taking
imaginary parts and passing to infinity therefore gives

    0=k||A_D,E mu||^2+Im integral_Gamma conjugate(w)mu,

which is (2). There is no strict positivity claim on N_E.

To prove (3), define v in G_D by

    v=U_D-U_+ outside closure(E),    v=U_D inside E.

It is continuous at Gamma because U_+=0 there. It has zero trace on
boundary(D) and is outgoing at infinity, since the identical coefficient-one
incident fields cancel there. The jump of normal derivative is

    partial_nu^+v-partial_nu^-v
       =partial_nu(U_D-U_+)-partial_nu U_D=-q_+.

Thus Lv=-q_+ delta_Gamma, and uniqueness gives v=v_q+. Taking trace and
far field proves (3). This is a construction of a density solution at
resonance, without inverting a singular single-layer operator.

If the data difference in (3) vanishes, (1) makes its trace b vanish.
Conversely, if b=0, the original U_D already satisfies the whole
Dirichlet boundary of D union E, with the same p_d and outgoing part.
Exterior uniqueness gives the identical physical solution and data.
Equation (1) proves that adding a resonant normal-eigenfunction density
only changes the field inside E, not the exterior field or data.

## Exact opposing test and the next failed implication

At any k^2 Dirichlet eigenvalue of a smooth E, choose a nonzero eigenfunction
phi. Its normal derivative is not identically zero, by the zero-extension
equation and continuation (otherwise its zero extension would be a compactly
supported homogeneous Helmholtz solution). Yet A_D,E partial_nu phi=0 for
every separated original background D. This exactly refutes strict
radiation positivity on arbitrary nonzero candidate surface densities.
It is a source counterexample, not an obstacle counterexample for p_d.

The next construction attempt was to use the resonant eigenfunction
density as a free parameter to cancel the physical far field of adding E.
Formula (3) and kernel equality (1) show exactly why that parameter cannot
do so: it radiates identically zero before and after it is added. The
still-needed condition is the vanishing of the entire physical trace b.

This calculation treats added disjoint components only. The all-pair
distributional reduction in PROOF.md is used for the original full class;
no reduction of arbitrary pairs to added disjoint components is asserted.
All formulas here are analytic exact-solution identities, with no numerical
scattering computation or new tool dependency.
