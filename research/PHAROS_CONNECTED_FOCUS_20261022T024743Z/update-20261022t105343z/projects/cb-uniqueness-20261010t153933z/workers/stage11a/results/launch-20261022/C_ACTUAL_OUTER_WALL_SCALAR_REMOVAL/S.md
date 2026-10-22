# Actual observation-wall motion removes the scalar defect locally

Worker stage11a, round37 / A37. execution_backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. This is one complete author proposition,
not an accepted fact. No gate is assigned or invoked.

## Physical setting and notation

Fix arbitrary k>0 and d in S² before geometry, and keep precisely
p(x)=exp(ik d·x). A legal CB material is a nonempty bounded path-connected
open subset of R³ with complete compact connected embedded one-sided
C-infinity boundary and connected complete own exterior.

Freeze any actual finite positive-parameter material D supplied by
accepted fact 710f3a7e2925744b, part B. More generally, the proposition
holds for any legal D. Its actual total field U=p+s_D is fixed throughout;
U solves (Delta+k²)U=0 on G_D=R³\closure(D), vanishes on all of partial D,
and s_D is outgoing. The FF4 normalization is
s_D(r theta)=exp(ikr)F_D(theta)/(4pi r)+O(r^(-2)).

Let B be a legal enclosing material with real-analytic complete boundary
Sigma, closure(D) compactly contained in B, and connected full shell
Omega=B\closure(D). Let N point out of B, and put

    T=U|Sigma,       Q=partial_N U|Sigma,
    R=Lambda_B^- T,  A=Q-R,       delta=Im(conjugate(Q) R).

Here E_B^+ and E_B^- are the full outgoing and incoming exterior
Dirichlet solvers, Lambda_B^±=partial_N E_B^± are their complete DtN maps,
and E_B^-f=conjugate(E_B^+ conjugate(f)). All normal traces are taken
from the exterior of B. There is no artificial interior nonresonance
assumption. Assume T is not identically zero. Every surface integral
uses physical area. Write H=div_Sigma N and L_Sigma=Delta_Sigma+k².

For a real smooth velocity eta on Sigma let
Phi_t(x)=x+t eta(x)N(x), Sigma_t=Phi_t(Sigma), and B_t be the bounded
material with this wall and the inherited side. For small t this is
realized by an ambient diffeomorphism supported away from D. A dot
denotes the derivative of a scalar trace after pullback by Phi_t.

## Proposition

1. The entire shape derivative, including the moving incoming solver, is

       dot T=eta Q,
       dot Q=-H eta Q-eta L_Sigma T-grad_Sigma eta·grad_Sigma T,
       dot R=Lambda_B^-(eta A)-H eta R
                                  -eta L_Sigma T-grad eta·grad T,
       dot A=-Lambda_B^-(eta A)-H eta A,

   and

       D_B delta[eta]
       =Im{conjugate(Q) Lambda_B^-(eta A)
             +A[eta conjugate(L_Sigma T)+grad eta·grad conjugate(T)]}
          -2H eta delta.                                      (1)

   For a test psi transported with the wall, the derivative of the
   physical-area pairing is

       d/dt integral_(Sigma_t) psi_t delta_t |_(t=0)
       =integral_Sigma psi (D_B delta[eta]+H eta delta).         (2)

2. If delta is identically zero and Q is not identically zero, a
   real ambient polynomial eta|Sigma can be selected by the explicit
   reciprocal-kernel construction in P.md so that D_B delta[eta] is
   not identically zero. Its nonvanishing is proved; it is not a premise.
   There are a nonempty open patch W in Sigma, b>0, C<infinity and t_0>0,
   all at this fixed actual design, such that

       |D_B delta[eta](x)| >= b                    on W,
       ||delta_t o Phi_t-t D_B delta[eta]||_C0 <= C t²,
       |delta_t(Phi_t x)| >= b|t|/2                on W         (3)

   for 0<|t|<t_0, with t_0 decreased to satisfy C|t|<=b/2.
   The area Jacobian can simultaneously be kept >=1/2, so

       ||delta_t||_L2(Sigma_t) >= (b|t|/2) sqrt(|W|/2).         (4)

   The complete Sigma_t is real analytic. The gap, embedded topology,
   material/boundary/exterior connectedness, and connected entire shell
   persist. The change tends to zero in every fixed smooth seminorm.

3. The exceptional preliminary condition Q identically zero does not
   obstruct arbitrarily small analytic wall changes. Among the four
   velocities 1,x_1,x_2,x_3 restricted to Sigma, at least one has
   dot Q not identically zero. A sufficiently small such step gives
   Q_new not identically zero. If delta_new is zero, apply part 2 there;
   if it is nonzero, take a patch of its nonzero values. Thus at most
   two analytic normal steps give a wall with delta not identically zero
   in every prescribed smooth neighborhood of the original wall.
   The resulting wall has a positive local absolute-value margin, and
   that margin persists, with half its size, in a sufficiently small
   C^8 neighborhood of that fixed wall. A margin on the whole wall is
   not asserted.

4. The proposition has a nonexcluded analytic topology instantiation.
   Choose an orthonormal frame (e_1,e_2,d), and a finite b_0>0 large enough
   that closure(D) is in the ball of radius b_0/2 and, for |x|>=b_0/2,

       |s_D(x)|<=1/2,             |grad s_D(x)|<=k/2.

   Increase b_0 slightly if necessary to make the gradient inequality
   strict. Put a_0=2b_0, c=a_0 e_1, and

       C={c+a_0(cos theta e_1+sin theta e_2):theta in R/(2pi Z)},
       B^tor={x:dist(x,C)<b_0}.                              (5)

   This complete solid torus is legal and analytic, contains D with
   positive gap, and its entire shell minus D is connected. Its wall
   lies in |x|>=b_0. Hence |T|>=1/2 everywhere there; at x=b_0 d its
   outward normal is d and |Q|>=k/2. If its delta is zero, the single
   actual polynomial wall family of part 2 destroys that condition.
   If its delta is already nonzero, its local margin is retained by
   small analytic motion. The genus stays one, so this observer is
   outside the known-body sphere/prolate/oblate graph classes of
   c9b870abbc056ca4, 536348d713ad1b11 and c20a00c4648e849b. This is
   not a claim that every genus-one target can be a second zero wall.
   No handle is appended to a previously analyzed observer, and no
   DtN margin is assumed to survive a topology change.

5. At any resulting wall B_* with delta_* not identically zero, define

       P_*(T_*)=Im integral_(Sigma_*) conjugate(T_*) Lambda_*^+ T_*
              =k ||F_(E_*^+ T_*)||_L2(S²)^2/(16pi²)>0,
       sigma_0=P_*(T_*) delta_* / ||delta_*||_L2².              (6)

   This is an actual smooth real scalar-correction velocity, with

       integral_(Sigma_*) sigma_0 delta_*=P_*(T_*),
       ||sigma_0||_L2=P_*(T_*)/||delta_*||_L2.                (7)

   It is the minimum L² norm among real velocities paying this scalar.
   Its exact higher cost is
   ||sigma_0||_C^j=P_*(T_*)||delta_*||_C^j/||delta_*||_L2².
   If an analytic scalar velocity is desired, a polynomial approximation
   and rescaling pay the same scalar with L² cost at most twice (7).

   On the path in part 2, put P_0=P_B(T)>0 and
   d_1=D_B delta[eta]. After reducing t_0 so P_t<=2P_0,

       ||sigma_0(t)||_L2
       <=4P_0/[b|t| sqrt(|W|/2)],
       ||sigma_0(t)||_L2
       =P_0/(|t| ||d_1||_L2(Sigma))+O(1) as t->0.          (8)

   Thus removing the defect by an arbitrarily small motion need not
   make its scalar correction cheap; at a fixed nonzero residual and
   zero-defect starting wall the optimal scalar cost diverges along
   this family. No bound uniform as T tends to zero is supplied.

## Relation to A36 and exact limits

For lambda_*=i(Q-Lambda^-T) and
ell_*(f)=Re integral_Sigma f conjugate(lambda_*), P.md independently
derives ell_*(-T)=P_B(T) and ell_*(Q sigma)=integral sigma delta.
These identities alone explain (6)-(8). The incoming-adjoint/range
classification in A36, GM f03f187f29a94ac0, remains AUTHOR_UNVERIFIED
context and is not used as an accepted premise here. Any conclusion
about the entire range that combines A36 with this proposition retains
both author-level dependencies until authorized acceptance.

This result addresses actual scalar removal only. It supplies no
physical realization of signed phase controls, closed functional range,
bounded full-wall inverse, small residual, near-root input, summable
geometric costs, nonlinear convergence, second complete zero wall or
original equal-FF4 counterpair. The torus has a large nonzero actual
residual; it is an independent observer, not an approximate root.
