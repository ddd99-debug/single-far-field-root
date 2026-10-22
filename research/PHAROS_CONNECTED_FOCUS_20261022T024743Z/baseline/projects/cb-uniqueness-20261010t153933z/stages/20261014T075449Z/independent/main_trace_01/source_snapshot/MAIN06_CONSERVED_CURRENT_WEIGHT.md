# MAIN06 — conserved-current weight and the exact price of changing projection

2026-10-14. Main AUTHOR_UNVERIFIED derivation for possible N continuation.
This is not an accepted fact or a change of the physical q,r,U,p. It
uses auxiliary projections defined from the SAME actual nested-pair
field. The earlier a-weighted canonical source remains a DIFFERENT
object; its response cannot be substituted for the one below.
Native fact/GM searches are saved as control/MAIN06_*search.json.
No novelty claim follows from the search.

## 1. The current weight pays a derivative of conditional expectation

Keep the whole shell Omega, U=0 on both complete walls, rho=|U|,
beta=Im(dU/U), a=rho|beta|², and J=Im(conj(U)grad U)=rho² beta.
The complete amplitude/current assumptions are those of accepted a47
and the already reconstructed N source body. Set

 mu=rho a=rho²|beta|²=|J|²/rho² off U=0, and mu=0 there.

Thus mu<=|grad U|² is bounded on the closed shell, and div J=0.
The already derived current pushforward is

              theta_*(mu dx)=kappa dt,
 kappa=(2pi)^(-1) integral_Omega mu>0.                 (1)

For a smooth bounded spatial function v, define P_mu v=phi(theta)
by conditional expectation in L²(mu dx). On beta!=0 put
D_theta v=beta.grad v/|beta|², and give it value0 where mu=0.
This is a weighted operator, not a claim that its coefficient is bounded.
One has the concrete pointwise integral bound

 integral mu |D_theta v|² <= integral rho²|grad v|².  (2)

For a smooth periodic test h, current integration by parts gives

 kappa integral phi h'
   =integral mu v h'(theta)
   =integral v J.grad[h(theta)]
   =-integral J.grad v h(theta).

Consequently, as circle distributions,

            phi'=P_mu(D_theta v),
 kappa integral|phi'|² <= integral rho²|grad v|².      (3)

To justify the only singular composition in this calculation, cut off
where rho<epsilon. Since |J|<=rho|grad U|, the cutoff error with bounded
v,h is controlled by C times integral_{rho<2epsilon}|grad U|² and tends
to zero; more explicitly Cauchy--Schwarz uses integral mu and integral
rho²|grad chi_epsilon(rho)|² on the shrinking set. Both are dominated
by integrable multiples of |grad U|². Boundary traces give no current
flux because U=0 there. The proof takes place on the whole shell and
retains all interior zeros; it is not deletion of an amplitude measure.
Thus phi belongs to H¹(S¹), is bounded, and (3) is meaningful. Smooth
circle approximation extends the identities to the actual phi.

## 2. An actual weighted energy cross term vanishes

Put psi=v-phi(theta). Then P_mu psi=0. Formula(3), or its distributional
proof with smooth phase tests, implies

 integral rho² grad psi . conjugate(phi'(theta)beta)=0,
 integral mu psi conjugate(phi(theta))=0.             (4)

Indeed the first integral is integral J.grad psi conjugate(phi'),
whose circle pushforward is kappa (P_mu psi)'=0. Approximate phi in H¹;
(2)--(3) give the needed finite weighted gradient norms.
The old a-weighted projection does not have (4): its energy weight in
the previous source comparison was rho, not rho². No old C_psi is
therefore declared zero by this new calculation.

The complete ground-state form for bounded admissible v is

 Q(rho v,rho v)=integral rho²|grad v|²-integral mu|v|²,
 Q(z,z)=integral(|grad z|²-k²|z|²).                   (5)

It follows from Lrho=a and the full amplitude distribution: the nodal
and physical-wall measures multiply rho|v|²=0. One can first use smooth
v and the accepted amplitude identity, then pass to v-phi(theta) using
(3) and bounded one-dimensional H¹ approximants. In particular rho v,
rho phi(theta) and rho psi lie in H¹_0(Omega). Their form cross term
vanishes by (4); this is an actual weighted form statement, not just
orthogonality in a norm named after the phase.

## 3. Same original plane, full shell modes, and the remaining radial term

Let E be the ENTIRE shell eigenspace. Choose e_mu minimizing
||(I-P_mu)(p-e)||_{L²(mu dx)} over e in E, and set

 g_mu=p-e_mu, phi_mu=P_mu g_mu, psi_mu=g_mu-phi_mu(theta),
 delta_mu²=integral mu|psi_mu|², f_mu=mu psi_mu.        (6)

The finite-dimensional minimization exists. The same actual phase-box
argument used by N for the a weight applies on boxes where mu>0:
E intersect functions(theta) is zero, and p is not in E+functions(theta).
This implication requires the full own-fluid/unit-plane proof in N's
section2, not only a formal minimization. Conditional on that carrying
argument it gives a unique e_mu and delta_mu²>0. It is not a new
physical assumption. The normal equations give

 F_mu(E)=0, theta_*(f_mu dx)=0, F_mu(p)=delta_mu²,
 F_mu(z)=integral f_mu conjugate(z).                 (7)

Because mu and psi_mu are bounded, f_mu is L-infinity on the fixed shell.
The same outgoing Dirichlet construction gives its actual response,
but none of that response's conormals has been shown zero.

There is a particularly simple identity for homogeneous g_mu. Test
Lg_mu=0 against rho² conjugate(g_mu), which has zero full boundary
trace, and expand the product. This proves

       Q(rho g_mu,rho g_mu)
                    =integral |g_mu|²|grad rho|².     (8)

Combining (4)--(8) gives the FULL new scalar comparison

 delta_mu²=integral rho²|grad psi_mu|²
       +kappa integral_S¹(|phi_mu'|²-|phi_mu|²)
       -integral_Omega |g_mu|²|grad rho|².             (9)

The cross term is paid, but (9) is not a contradiction. Its final radial
quantity remains, and the phase form has a negative constant mode, two
zero first modes, and positive higher modes. No component or resonance
is removed. An opposite bound would have to control these SAME terms
or the complete outgoing source return by an independent mechanism.
Merely moving (9)'s terms does not supply such a bound.

## 4. Exact comparison with the old source and its unpaid transfer

Denote the earlier a-weighted minimizer and conditional phase by
e_a,phi_a,psi_a, so f_a=a psi_a and delta_a²=||psi_a||²_a.
Both constructions use the SAME p,U,q,r,E. Direct subtraction gives

 f_mu=rho f_a+rho a[(e_a-e_mu)+(phi_a-phi_mu)(theta)].  (10)

Every correction is retained. F_a(E)=0 does not imply rho f_a
annihilates E. The correction in(10) cannot be omitted or folded into
an unchanged resonant coefficient. Similarly, multiplying an outgoing
response by rho would add [L,rho] and complete boundary/nodal terms;
it is not the outgoing response to f_mu.

The only immediate distance comparison is

                   delta_mu²<=||rho||_infinity delta_a²,    (11)

obtained by testing the mu minimization with the old minimizing pair.
No reverse norm equivalence follows near rho=0, and (11) does not
identify the source defects. The benefit of mu is the paid derivative
commutation(3) and full form orthogonality(4); the actual physical
operator L(rho h(theta)) still naturally has coefficient a(h+h''),
not mu(h+h''). That changed source interface is explicit here.

This gives a concrete possible next N test: derive the complete outgoing
response/plane-return comparison for (6), or relate it to the old one
through ALL of(10), and test whether the orthogonal form (9) enables
an independent radial/source inequality. Defining another positive gap
alone is not progress. No general N/X/CB/SC claim or native submission
is made; all new regularity and form steps still need author scrutiny.

## 5. The transformed response is a separate domain question

On the set rho>0,|beta|>0 only, define the differential expression

       A_mu h=-mu^(-1) div(rho² grad h).

The elementary product identity is

                 L(rho h)=-a(A_mu-1)h.              (12)

For phase tests it gives A_mu h(theta)=-h''(theta). Equations(3)--(4)
express a reduction of the weighted FORM on its admitted functions.
They do not assert a selfadjoint realization or a transformed domain
for an arbitrary outgoing response.

If v_mu is the response to f_mu, writing v_mu=rho h formally in the
nonzero region gives (A_mu-1)h=rho psi_mu, not psi_mu. Even a legitimate
phase projection would retain P_mu(rho psi_mu), which need not vanish
when P_mu psi_mu=0. This is the explicit extra amplitude covariance.
If instead one selected f_hat=a psi_mu to remove that rho factor,
full resonant compatibility would require

  int a psi_mu conjugate(e)=int mu psi_mu conjugate(e/rho)=0

for EVERY e in E. The minimization in(6) does not provide these
conditions. It provides orthogonality to e, not to e/rho.

Furthermore neither v_mu/rho nor every e/rho has been shown to belong
to this weighted form domain. A nonzero outer response trace divided
by a linearly vanishing rho generally has infinite rho²-gradient
energy. Interior nodal zeros and wall-critical points also need their
full actual traces; they cannot be removed to obtain a convenient
operator. Thus one must not use (12) to delete the outer response or
any original shell mode. This explicitly locates the remaining physical
transfer even though the bounded-test form projection is paid.
