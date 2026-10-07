# Actual finite pair and complete original-plane fields

The material family and its exact topology are in STATEMENT.md and PROOF.md Lemma C5. For the explicit instance, k,d remain the prescribed values, e perpendicular d, a=1/k,R=4/k,c=1/2,N=12,epsilon=1/10. All wall speeds and parameters are real.

## Full source equations, with no fabricated load

For each sigma separately, define G_sigma=R^3\closure(D_sigma), and solve

(Delta+k^2)U_sigma=0 in G_sigma,
U_sigma=0 on EVERY component of partial D_sigma,
U_sigma=p+s_sigma, p=exp(ik d.x),
s_sigma outgoing.

These are the actual unique physical responses; no mode coefficient or boundary density is free. The two problems are solved on their own domains. A reflected geometry does not mean a reflected radial solution.

An exact bounded-domain realization, useful for reproduction without changing incidence, is as follows. Choose L>B and X_sigma=B_L\closure(D_sigma). On S_L define the full outgoing DtN

Lambda_out Y_(n,m)=k [h_n^(1)'(kL)/h_n^(1)(kL)]Y_(n,m), all n>=0,-n<=m<=n.

Every denominator is nonzero for kL>0: the real spherical Bessel pair has Wronskian 1/(kL)^2 and cannot vanish simultaneously. The exterior condition on the total field is exactly

(partial_r-Lambda_out)U_sigma=(partial_r-Lambda_out)p.

For every H^1 test v with zero trace on all inner material walls,

integral_(X_sigma)(grad U_sigma.grad conjugate(v)-k^2 U_sigma conjugate(v))
 - <Lambda_out gamma U_sigma,gamma v>
 = <partial_r p-Lambda_out p,gamma v>.

The entire DtN is retained, including every resonance relation in the bounded region. Uniqueness follows from the imaginary outgoing flux, zero outgoing trace, and interior continuation; the fixed-obstacle construction and its full argument were read in appended F of staged phase059/SUBMITTED_PROOF.md. No radius or angular mode is selected as a surrogate obstacle. The sphere is only an exact artificial radiation interface.

## Common-fluid and wall bookkeeping

With s(omega)=1+epsilon b_N(omega), define

E={r>s(omega)[R+a sqrt(c+|t|)]},
H={r<s(omega)[R-a sqrt(c+|t|)]}.

The origin is in H. These are exactly the common unbounded exterior and bounded hidden common fluid. Both U_+ and U_- exist in E and H. Equal data would identify them only in E.

For a comparison using U_+, set Omega=int(R^3\E) and V=Omega\closure(D_+). V is actual fluid for the D_+ experiment and includes H and the passage through D_+'s missing cap. The proof uses only U_+ in V.

| Location | Legitimate information |
|---|---|
| All physical partial D_+ | U_+=0 |
| All physical partial D_- | U_-=0 |
| Exposed envelope patch of partial D_- in G_+ | Under equal data, U_+=U_-=0 by limits from E |
| Hidden-facing partial D_- patch inside G_+ | No zero condition for U_+ is inferred |
| H | Two actual fields; equality is not assumed |
| A point in D_-\closure(D_+) | Fluid in experiment +; only U_+ is used, never U_- |
| A point in D_+\closure(D_-) | Fluid in experiment -; only U_- can be used |
| Common solid | Neither physical field is evaluated |

Thus there is no evaluation of a response through its own material and no use of the other experiment's field inside that experiment's solid. No global shared field is manufactured on H.

The zero extension of a comparison function in Lemma C3 is only an H^1 function used for Fourier and energy estimates. Its boundary source distribution is not discarded and it is never identified with a physical Helmholtz continuation.

## Exact projected source

At finite symmetry N=12,

P_6 U=(1/12)sum_(j=0)^11 (-1)^j U(Q^j x),
P_6 p=(1/12)sum_(j=0)^11 (-1)^j exp(ik d.Q^j x).

This is a deterministic projection of the one actual experiment, not an auxiliary incident control. The selected infinite class is m=6+12j for every integer j. The proof does not replace the actual field by a finite harmonic sum.

No outer-trial normal derivative is relabeled as the outer obstacle's actual density. The present proof never requires that distinction or PRE-N2 as a premise.

