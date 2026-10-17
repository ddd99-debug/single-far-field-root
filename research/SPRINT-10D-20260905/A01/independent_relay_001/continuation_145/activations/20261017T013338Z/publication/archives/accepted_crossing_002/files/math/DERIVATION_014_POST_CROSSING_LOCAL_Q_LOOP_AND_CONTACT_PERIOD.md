# The new Q crossing: actual local loop and its nonzero contact correction

AUTHOR_RESEARCH; not part of frozen review002, and no review verdict is
inherited. This calculation uses the endpoint candidate011-013. It
constructs an actual local Q loop on that branch and computes the
contact correction to a pointwise fixed-source root allocation. It
does not pretend that this allocation by itself is an actual transport.

## 1. The actual loop and its full Green system

Use the same endpoint coordinates, Q graph a=phi(b,s), and original
physical fields U_sigma as009-012. Choose rho>0 sufficiently small
that the whole disk

    Y(b)=(phi(b,0),b,0),  |b|<=2rho,

and full neighborhoods lie in the proved endpoint germ. Begin at b=rho,
which is in T_A, and follow b=rho exp(i theta), 0<=theta<=2pi. Both
actual fields are zero on Q all along this loop and return to their
original full germs. This uses a whole holomorphic disk, not an assumed
vanishing monodromy of an unconstructed branch.

Choose one small real-radius sphere about each complex center Y(b),
with its entire closed ball inside the common full germ. Give it inward
orientation, the same continued U_sigma source label and positive
radial root. These moving COMPLETE spheres represent U_sigma on full
overlapping target balls. Keep a sufficiently large outward physical
sphere S_L fixed; every q_v(Y(b)), v in S_L, has positive real part.
Its period remains -p_sigma, including both layers. Thus S_L plus the
moving inward sphere represents s_sigma=U_sigma-p_sigma throughout.
At the end the whole source system, its orientations, source labels,
root signs and both traces return exactly. This is a NEW local Q loop
made possible by the source-crossing germ; it is not005's old large loop.

## 2. Exact original-source root allocation on this loop

On the real source patch v=A-f(eta,xi)nu+eta t+xi l, f>=0, the exact
quadratic is

    q_v(Y(b))=(phi(b,0)+f+i eta)(b+f-i eta)+xi^2.       (L1)

Its b derivative at (b,v)=(0,A) is a0>0. The complex implicit theorem
with smooth real source parameters supplies its unique nearby zero
b_v and a nonzero factor H_v(b), q_v(Y(b))=(b-b_v)H_v(b). All other
real sources have a uniform zero/cut gap after shrinking the target
disk and patch. The factor H_v is close to a0 and has winding zero.
The exact root equation is

    b_v=-f+i eta-xi^2/(phi(b_v,0)+f+i eta).            (L2)

Its denominator has positive real part. Consequently Re b_v<=0,
and b_v=i eta-f-xi^2/a0+terms of higher weighted order. In particular
b_v=0 only at A locally, and b_v tends to0 with v tending to A.

Choose rho a sufficiently small regular value of |b_v| away from A,
and let E_rho={v in this patch:|b_v|<rho}. It is a relatively compact
proper open source patch containing A, with smooth boundary. Such
arbitrarily small regular values exist; equivalently apply the real
regular-value theorem to |b_v|^2 off A. Nothing is selected numerically.
The domain can be chosen inside one disk chart; no material resonance
assumption is involved. The root winding on the b loop is exactly

    wind q_v = 1 on E_rho,  0 outside closure(E_rho).  (L3)

For v on boundary(E_rho) the loop has an ACTUAL kernel incidence.
Thus there is no legitimate complete fixed-Gamma_D lift with a uniform
kernel gap. The pointwise final root allocation away from that boundary
is nevertheless unambiguous: original principal roots are negated on
E_rho and unchanged elsewhere. The boundary has source measure zero,
so its final basepoint integral is well defined. This is a comparison
allocation, not a substitute for the actual moving-sphere continuation.

Write S_sigma,E for the original layer restricted to E_rho, with its
unchanged actual q_D^sigma, and C_E=S_+,E+S_-,E. Since
Phi_sigma(-r)=-Phi_-sigma(r), the allocation's final total germ at the
original b=rho basepoint is exactly

    U_alloc^sigma=U_phys^sigma+C_E q_D^sigma.          (L4)

The actual continued germ is U_phys^sigma. Hence the FULL contact
correction required by this comparison is

    R_contact^sigma=-C_E q_D^sigma.                  (L5)

This does not set an unknown remainder to zero. It determines the
nonzero correction by comparing an actual complete source transport
with a precisely defined, incomplete fixed-source root allocation.
In particular R_contact has not been assigned to an entire J class.

## 3. The correction is represented by the SAME real shell e

Take a small positive real tubular height h over closure(E_rho), inside
the actual shell Omega=K minus closure(D). Let W_E be this FULL collar,
with top T_E and lateral side L_E, oriented as its outer boundary:

    boundary W_E=T_E+L_E-E_rho.                      (L6)

Every source on T_E and L_E lies in actual real fluid, with BOTH traces
of the same shell e=U_sigma supplied. Choose h sufficiently small so
the entire compact collar and the base target neighborhood have a
uniform principal-root gap. This is possible because the base b=rho
lies in the strict support tube and the original compact wall has a
positive gap there. No unknown contact trace is used on the side.

For a kernel F define I_S^F[f]=int_S(f partial_nu F-F partial_nu f).
Apply the complete closed Green identity on W_E to each of Phi_+ and
Phi_-, then add. The actual zero D wall gives

    I_(T_E+L_E)^C[e]=I_E^C[e]=-C_E q_D^sigma
                     =R_contact^sigma.             (L7)

Here C=Phi_++Phi_-, with both roots normalized from the base gap.
Thus the correction is an ACTUAL full two-layer top-and-side period,
not merely a name for a residual. The source field on each face is e
from the SAME physical shell. Its top and lateral sides cannot be
dropped. No new source controllability premise has entered.

For the scattered source label s=e-p_sigma the exact equation is

    R_contact^sigma=I_(T_E+L_E)^C[s]+I_E^C[p_sigma].  (L8)

The second term is the original coefficient-one PLANE CHARGE, with
both of its traces. It follows by applying the same collar identity
to p_sigma, and is generally nonzero for this open cap. Thus neither
the open side nor the plane term is erased in the comparison.

## 4. Regular test: projected chain versus root-weighted chain

Fix ANY regular entire Helmholtz test jcal_lm with the normalization
of001-003, and set

    mu_E,lm^sigma=int_E jcal_lm q_D^sigma.

The same real collar, with beta[f]=f d_nu jcal-jcal d_nu f, gives

    B_(T_E+L_E)[e]=-mu_E,lm^sigma,                    (L9)
    B_(T_E+L_E)[s]=-mu_E,lm^sigma-B_E[p_sigma].

To write(L7) with the ONE sigma kernel on its two-sheet root cover,
take T_E+L_E on the positive root with its stated orientation and a
second copy on the negative root with the OPPOSITE orientation. This
is because Phi_sigma(-r)=-Phi_-sigma(r). The projected chain cancels;
its root-weighted regular-test pairing is

    (+1)B_(T_E+L_E)[e]+(-1)(-B_(T_E+L_E)[e])
          =-2 mu_E,lm^sigma.                         (L10)

Each sheet copy has its actual boundary over boundary(E_rho); it is
not individually a closed far component. Equation(L10) retains its
root multiplicity. Regularity of jcal does not delete this Green
representation multiplicity. The real collar and its E contact face
pay the seams in(L7), rather than assuming each open component closed.

The complete moving-sphere system of section1 has unchanged regular
period -mu_lm^sigma (outer S_L gives -mu_lm, local sphere gives0).
Equation(L10) is the explicit additional contact term when comparing
that system to the partial root allocation, not a new total period.

## 5. Actual full far comparison and non-entire status

The correction(L5), already identified as a germ in T_A, has the fixed
compact real-cap representation -C_E q_D. Continue through T_A to a
real point on its supporting side and then through the real complement
of the cap. This gives its complete real far collar, both differentiated
traces and every angular mode. It uses a fixed actual source formula;
no assertion about a new Q-contained far path is made.

With the original sigma convention the unwanted h_l^(-sigma) radial
coefficients on the complete collar are

    b_bad,lm(U_alloc)= -sigma i kappa mu_E,lm^sigma,
    b_bad,lm(R_contact)=+sigma i kappa mu_E,lm^sigma,
    b_bad,lm(U_actual)=0.                             (L11)

The corresponding DtN defects are -2 mu_E,lm/(R^2 h_l^sigma),
+2 mu_E,lm/(R^2 h_l^sigma), and0. These use the already calibrated
Wronskian, not a new calibration. The physical part has its original
outgoing coefficient, and the compensating parts cancel in ALL modes.
On the WHOLE real K wall, the same identified allocation has trace
C_E q_D and the correction has trace -C_E q_D; their normal traces
are the opposite derivatives. Their sum restores the physical zero
wall and its original q_K. This is a complete comparison, not an
assumed zero trace for U_alloc alone.

The sequence mu_E,lm is not identically zero. If it were, the outgoing
single layer with density 1_E q_D would have zero full far field, hence
would be zero on the connected complement of this compact source patch.
That complement is connected: the patch lies in one real disk chart
and cannot close a separating surface; paths can pass around its edge.
The distributional equation for the single layer then forces
1_E q_D=0. But the actual q_D cannot vanish on the open patch E along
with the zero Dirichlet trace: extension by zero across that smooth
wall gives a distributional Helmholtz solution, interior analyticity
and uniqueness force U_sigma=0 in the connected fluid, contradicting
its original unit incident plane plus the prescribed radiation. This
argument includes interior resonances and does not assume a simple
shell eigenvalue.

Likewise the real physical extension of C_E q_D is not entire: its
distributional Helmholtz source is -2(1_E q_D) delta_GammaD, nonzero.
If it agreed with an entire Helmholtz function, analytic uniqueness on
the connected real source complement and local integrability would
give a zero distributional source, a contradiction. Thus C143007
cannot be applied to R_contact as an entire bounded correction.

## 6. Exact two-wall comparison and the first open arrow

The SAME shell e still gives only

    mu_E,lm^sigma+mu_(GammaD minus E),lm^sigma
        =mu_K,lm^sigma.                              (L12)

Together with(L9), this includes the top, lateral side, complementary
D wall, complete K wall and original plane term(L8). It does not imply
mu_E,lm=0. In particular the nonzero defect of the partial allocation
is canceled by a nonzero, explicitly represented extra source period.
The local Q loop supplies a new actual contact-correction calculation,
but it yields NO nonautomatic incident-period obstruction on the pair.

This is therefore the concrete failure equation for attempting to turn
the newly paid source crossing directly into a zero-error root loop:

    formal partial-root defect + actual contact period =0,
    with R_contact=-C_E q_D !=0, not R_contact=0.       (L13)

The first open arrow remains a further actual Q continuation/return
whose complete extra source periods are constrained independently by
the two zero walls or another physical input. Repeating this local
identity cannot produce that input. The whole-Q connection is not
claimed. Correctness: author derivation. Novelty: this new local
source-patch comparison for011's actual Q loop, not a global novelty
claim. State increment: explicit nonzero contact compensation, all
root multiplicities, real-shell faces, plane charge and full far
comparison. T_QN contribution: a paid failure/transport diagnostic,
not an excluded original competitor.
