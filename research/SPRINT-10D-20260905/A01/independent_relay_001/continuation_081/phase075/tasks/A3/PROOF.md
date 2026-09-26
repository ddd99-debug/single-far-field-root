# A3: current-wall derivative certification and an exact finite real motion

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author calculation, not an independent verifier return. The original arbitrary-obstacle problem is unresolved. All quantities in this document are normalized to k=1,d=e3 until the final scaling paragraph.

## Frozen hypotheses and dependencies

Let D+ and D- be EXACTLY the second Bernstein endpoints in phase_074/SUBMITTED_STATEMENT_REQ2.md(C). Their centers are c+=2e3,c-=-2e3. Their radial functions are r=6+sum beta_j B_j^8((mu+1)/2), with the exact strings

beta+=[-0.03787222063511271,0.8769244502230195,-0.2,-0.2,-0.2,-0.2,-0.2,-0.2,-0.2],

beta-=[-0.2,0.6123484839476737,-0.2,-0.2,-0.2,-0.2,-0.2,1.6397690588037537,1.8].

Write U_j=p+u_j, p(x)=exp(ix3), for the actual sound-soft total fields; only u_j is outgoing. Let f_j be their complete complex far fields. Let V_j be the exact decimal-rational outgoing trial totals in row1 (zero-based) of phase_074/UPDATED_FINITE_RESPONSE.json, interpreted with parse_float=str. Its complete finite expression is

V_j(c_j+r omega)=exp(i c_j,3)[exp(ir mu)+sum_{n=0}^{72} c_{j,n} h_n(r)/h_n(6) P_n(mu)].

The only poles of its scattered part are at c_j, inside its own obstacle. V_j is not identified with U_j. Set e_j=U_j-V_j.

Carrying local dependencies, with exact assumptions:

1. phase_074/SUBMITTED_PROOF_REQ2.md, Sections1-5, complete AppendicesF0,F, and its exact input/program/output appendices: fixed smooth connected-exterior Dirichlet well-posedness, smooth trace regularity, the full outgoing expansion, and signed Green identity; the outgoing multiplier proof; exact beta2 geometry and whole-wall bounds for these V_j. The complete analytical carrying sections and complete consumed programs were read, including the previously truncated AppendixF0/F in a separate read. This is use of their proofs and exact certificates, not use of a verdict as a premise.
2. phase_074/UPDATED_WHOLE_TRACE_CERTIFICATE.json: exact integer upper bounds b_j for sup_Gamma|V_j| and bmu_j for sup_{[-1,1]}|d_mu V_j(c_j+r_j(mu)omega)|. These include the entire meridian, both poles and an explicit complex Cauchy tail. The two display pairs are approximately (1.278694e-12,1.780157e-9) and (7.429206e-11,1.184056e-7); only the integer endpoints are used.
3. phase_074/finite_all_angle_norms_certificate.py: the COMPLETE unchanged interval-arithmetic, Hankel, polynomial and Legendre definitions preceding its old experiment. The new program executes only those definitions/setup; it does not rerun the old solver or its old certificate claims.

The exact old resp2 report was read to identify scope, not to replace these proofs. REQ4's complete moving-domain repair R1-R3 was read as a check on the local differentiability issue; its spherical finite path is not an input to the new computations. No current sibling draft was read. Actual theorem-search responses are saved in ACTUAL_SEARCH_RESPONSE.json. Its 2D/phased/multiple-incidence and nonresonant boundary-measurement theorems are not imported. No new external theorem is needed below.

# Lemma 1. Full exterior feedback and an L2 boundary-to-far-field estimate

## statement

Let D be a fixed bounded smooth obstacle, with connected exterior, strictly star-shaped about a center c inside D. Put X=x-c, R>=sup_Gamma|X|, a0<=inf_Gamma X dot nu with a0>0, and A>=area(Gamma). For an outgoing Helmholtz field e at k=1 with smooth whole boundary trace g, put q=||g||_L2(Gamma), G1=||grad_Gamma g||_L2(Gamma). Define

C1=2R/a0+sqrt(R/a0), C0=2(1+R)/a0.

Then

||partial_nu e||_2 <= C1 G1+C0 q,                                      (1)

||e^infinity||_2 <= sqrt(A/(4pi))[C1 G1+(C0+1)q].                       (2)

There is also the stronger-in-regularity bound

||e^infinity||_2 <= (1+C1+C0)sqrt(A/(4pi)) ||g||_2.                     (3)

The last bound controls the far field by the L2 trace without differentiating g.

## proof

The complete outgoing multiplier proof is AppendixF0 of the carrying proof. Its ingredients are reproduced here to fix the signs and infinity boundary. For r=|X| set

Q=2Re[(X dot grad(conjugate e)+conjugate e+i r conjugate e)grad e]-X(|grad e|^2-|e|^2).

Direct differentiation gives div Q=|e_r-i e|^2+|grad_tan^r e|^2>=0. The actual outgoing expansion e=e^{ir}e^infinity/r+O_C1(r^-2) makes the integral of Q dot e_r on an outer sphere tend to zero. With nu directed from the solid into the exterior, the inner boundary has exterior-domain normal -nu; hence integral_Gamma Q dot nu<=0. Write a=X dot nu, h=partial_nu e, X_T=X-a nu. The exact wall expression is

a|h|^2-a|grad_Gamma g|^2+a|g|^2
 +2Re[(X_T dot grad_Gamma(conjugate g)+(1+ir)conjugate g)h].

With H^2=integral a|h|^2 and B=||a^-1/2[X_T dot grad_Gamma conjugate g+(1+ir)conjugate g]||_2, this gives H^2<=R G1^2+2BH and B<=[R G1+(1+R)q]/sqrt(a0). Taking the positive root and using sqrt(B^2+R G1^2)<=B+sqrt(R)G1 proves (1).

For Phi(x,y)=exp(i|x-y|)/(4pi|x-y|), the exact outgoing Green identity is

e(x)=integral_Gamma[g partial_nu_y Phi-Phi partial_nu e]dS.             (4)

Both signed layers remain. Its far-field limit and Cauchy-Schwarz give (2).

For (3), fix an observation theta and let Q_theta=exp(-i theta dot x)+s_theta be the auxiliary sound-soft total field on this SAME domain. This is used only as a test field in an identity; the construction's incident plane and data remain p. Its existence and whole smooth trace follow from the carrying fixed-domain proof. Both s_theta and e are outgoing. Their bilinear Green identity has zero infinity term, so

integral_Gamma[g partial_nu s_theta-s_theta partial_nu e]=0.

Since s_theta=-exp(-i theta dot x) on Gamma, (4) implies

e^infinity(theta)=(1/(4pi))integral_Gamma g partial_nu Q_theta dS.       (5)

No boundary source is discarded in this reduction. Apply (1) to the outgoing s_theta. The plane's L2 trace, tangential-gradient and normal-gradient norms are each at most sqrt(A). Therefore ||partial_nu Q_theta||_2 <=(1+C1+C0)sqrt(A), uniformly over every theta. Taking Cauchy-Schwarz in (5), then integrating theta over the FULL sphere, proves (3). The trace g is smooth throughout this argument, which suffices for all candidate fields here; no unproved rough-data extension is required.

# Lemma 2. Actual current shape derivative from a whole-wall residual

## statement

At either exact current wall, let V be its finite trial and U its actual total field. Suppose sup|V|<=b and sup|d_mu(V composed with the radial wall)|<=bmu, and r>=rmin. Let W be any smooth outgoing Helmholtz trial in the WHOLE current exterior. For any real smooth normal velocity h, set

H=||h||_infinity, rho=sup_Gamma|W+h partial_nu V|.

The actual Eulerian derivative w has whole trace -h partial_nu U and satisfies

||w^infinity-W^infinity||_2
 <= (1+C1+C0) A/sqrt(4pi) [rho+H(C1 bmu/rmin+C0 b)].                  (6)

For a real smooth radial velocity eta omega, H=||eta||_infinity and rho=sup|W+eta partial_r V|, the corresponding bound is

||w^infinity-W^infinity||_2
 <= (1+C1+C0) A/sqrt(4pi) [rho+H((C1+1)bmu/rmin+C0 b)].              (7)

These are full angular and whole-wall estimates. There is no finite-rank premise and no bound on derivatives of h or eta in (6)-(7).

## proof

For clarity, the actual derivative is justified on the current nonspherical wall. Extend the real wall velocity to a smooth compactly supported ambient vector field, equal to zero near a surrounding sphere. For sufficiently small real t, T_t=Id+tVamb is a diffeomorphism. Pull the actual total-field problem to the fixed current exterior truncated by that sphere. Its coefficients are J_t=det DT_t and A_t=J_t DT_t^-1 DT_t^-T; its whole inner Dirichlet trace is zero, while its exact outer outgoing DtN and incident right side are unchanged. A_t,J_t depend analytically in t in every fixed smooth norm. The fixed-domain inverse supplied by AppendixF gives the inverse near0 by a norm-convergent Neumann series. Thus the material solution is differentiable in H1. Fixed-chart tangential difference quotients and the uniformly elliptic equation give H2 convergence up to the fixed smooth inner wall; iteration gives the smooth trace differentiation used here. This is exactly a fixed-domain argument with smoothly varying coefficients, not an assumed continuation through either solid. Passing from material to Eulerian derivative gives a homogeneous outgoing w and trace -Vamb dot grad U=-h partial_nu U. Only h=Vamb dot nu matters. For radial Vamb=eta omega this is -eta partial_r U because the WHOLE actual trace U vanishes.

The radial metric gives q=||V||_2<=sqrt(A)b and G1=||grad_Gamma V||_2<=sqrt(A)bmu/rmin. Put e=U-V. It is genuinely outgoing on the entire same exterior, with trace -V; hence (1) applies. For normal motion z=w-W has trace -(W+h partial_nu V)-h partial_nu e, whose L2 norm is at most sqrt(A)rho+H(C1 G1+C0 q). Apply (3) to z to get (6).

For radial motion decompose omega=(omega dot nu)nu+omega_T. Its normal and tangential lengths are each at most1; thus ||partial_r e||_2<=||partial_nu e||_2+||grad_Gamma e||_2<=(C1+1)G1+C0q. The same trace calculation and (3) give (7). This is the missing correction if one tries to reuse a spherical normal derivative on the current nonspherical wall. No Hessian or H2 norm of the trace residual is required.

# Lemma 3. Executable current constants and a finite-step rule

## statement

The exact current walls allow the following strict upper/lower bounds:

| wall | R upper | |grad_S r| upper | a0 lower | C1 upper | C0 upper | area/pi upper |
|---|---:|---:|---:|---:|---:|---:|
| plus | 6.30 | .76 | 5.74 | 3.25 | 2.55 | 160.02 |
| minus | 7.81 | 2.29 | 5.38 | 4.12 | 3.28 | 254.30 |

Consequently (7) gives the following usable conservative pair bound, for H_j=||eta_j||_infinity and rho_j=sup|W_j+eta_j partial_r V_j|:

D:=||A_current eta-(W_+^infinity-W_-^infinity)||_2
 < 980 rho_+ +1923 rho_- +(1.281e-6)H_+ +(2.015e-4)H_-.              (8)

The current physical response errors also satisfy E_+<1.444e-7, E_-<1.933e-5. All terminating decimals in these inequalities are rational bounds, not printed approximations to exact endpoints.

For a proposed legal finite radial step t, let V_{j,t}=V_j+tW_j be a total trial on the WHOLE new exterior, with all its poles strictly inside the new solid. If a whole-wall certificate supplies its actual far-field error E_t (summed over both bodies), and E_0 is the current pair error, then

||Delta(t)-Delta(0)-t A_current eta||_2 <= E_t+E_0+|t|D.              (9)

In particular, a strict upper bound for the new trial norm plus E_t below a strict lower bound for the current norm certifies an actual finite contraction. This criterion is independent of how W was selected.

## proof and computation

current_geometry_feedback.py uses exact fractions and the actual beta strings. In t=(mu+1)/2, r_mu'=4 sum_j(beta_{j+1}-beta_j)B_j^7. Therefore |grad_S r|^2=4t(1-t)(r_mu')^2. Bernstein products are formed exactly with

B_i^m B_j^n=[binom(m,i)binom(n,j)/binom(m+n,i+j)]B_{i+j}^{m+n}.

Eight exact midpoint de Casteljau subdivisions and the convex-hull property bound r and this squared gradient on ALL of [0,1]. The displayed R,G are rational outward bounds. For rmin=29/5, a=r^2/sqrt(r^2+|grad_S r|^2)>=rmin^2/sqrt(rmin^2+G^2); the code takes a strict rational lower bound. The area is at most4pi R sqrt(R^2+G^2), and the displayed C1,C0 follow from Lemma1. All square-root choices are checked by integer square roots of fractions. CURRENT_GEOMETRY_FEEDBACK.json records the exact numerator/denominator of every bound.

Since sqrt(pi)<9/5, A/sqrt(4pi)<.9*(area/pi upper). Applying (2), (6), and (7) to the inherited exact b,bmu endpoints gives (8) and the stated response errors. The constants 980 and1923 round upward from979.3224 and1922.508. The radial feedback numbers round upward from approximately1.280645837e-6 and2.014157141e-4. The normal-control version has the same residual coefficients and smaller feedback terms, recorded separately in the JSON.

For (9), subtract the exact identity for the trial far fields V_{+,t}^infinity-V_{-,t}^infinity=Delta_trial(0)+t(W_+^infinity-W_-^infinity) from the desired expression and use the three full norm bounds. The E0 term is a real, finite-accuracy cost; (9) is not claimed to be an asymptotic O(t^2) estimate as t tends to0 with fixed trials. It is a computable a-posteriori finite-step inequality.

For implementing its whole-wall trace bound without an additional solver, the composed trial residual obeys the exact Taylor integral

V(r+t eta)+tW(r+t eta)
=V(r)+t[W(r)+eta V_r(r)]
 +integral_0^t (t-s)[eta^2 V_rr(r+s eta)+2eta W_r(r+s eta)+s eta^2 W_rr(r+s eta)]ds.

Its composed angular derivative is obtained by differentiating this equality. All fields on the right are explicit outgoing trials; no unknown physical U is continued into a solid. The inherited outward Taylor-jet/Cauchy mechanism can certify those entire traces, including all angular variables present. Actual candidate coefficients and actual errors are still required; a sampled residual is insufficient.

# Lemma 4. Exact transport of the current physical fields

## statement

Let t be real and translate the actual current bodies outward by D_+(t)=D_++t e3 and D_-(t)=D_--t e3. Then, with a(theta)=1-theta3,

f_+(t)=exp(i t a) f_+,
f_-(t)=exp(-i t a) f_-,
Delta(t)=exp(i t a)f_+-exp(-i t a)f_-.                               (10)

Thus the ACTUAL current derivative is Delta'(0)=i a(f_++f_-). It uses both current deformed obstacles and all their angular modes.

## proof

For either sign sigma=+1 or-1, define U_t(x)=exp(i sigma t)U(x-sigma t e3) on the translated exterior. Its incident part is exp(i sigma t)exp(i(x3-sigma t))=exp(ix3), with coefficient one. It solves Helmholtz, has zero trace on the ENTIRE translated wall, and its scattered part is outgoing. Uniqueness identifies it with the actual solution. The outgoing expansion under translation gives the additional phase exp(-i sigma t theta3), proving (10). This is not a spherical approximation or a free boundary loading.

The current normal controls are h_+=nu_3 and h_-=-nu_3; the inward parameter tau=-t reverses their signs. In fixed-center radial coordinates, the actual outward radial velocity is

eta_sigma(mu)=sigma[mu-(1-mu^2)r_mu'/r].                             (11)

The second term is present because the current wall is not spherical. A finite translation is not the straight radial graph r+t eta: their second accelerations differ. All nonlinear calculations below use the exact translated bodies (10).

At the field level the trial derivative is W_sigma=sigma(i V-partial_3 V). Its incoming plane cancels exactly, so W_sigma is outgoing. If g(mu) is the full trial wall residual, then

W_sigma+eta_sigma partial_r V
=sigma[i g-(1-mu^2)g_mu/r].                                        (12)

This directly exposes the whole-wall tangential-residual term that a spherical substitution would miss. More sharply, if epsilon_j bounds ||f_j-f_j,trial||, transport preserves that error, while the derivative error is at most2epsilon_j and the nonlinear translation remainder error is at most2t^2 epsilon_j. The latter follows pointwise from |exp(i z)-1-i z|<=z^2/2 for real z and |a|<=2. All angular tails are therefore controlled without truncating the actual fields.

The exact-fraction hostile check in CURRENT_GEOMETRY_FEEDBACK.json gives inward equatorial radial speeds approximately-.03547816904 and-.04331263519; both are nonzero, whereas the sphere substitutions are zero. Applying the general estimate (7) to the actual translation candidate (12) gives derivative-error upper bounds1.751e-6 and3.204e-4 for the two bodies. Thus (7) is exercised on an actual current real direction, not left as an untested formal criterion. Exact transport improves these to2.887e-7 and3.865e-5 using Lemma3's sharper current response bounds.

# Lemma 5. Legal inward interval and its exact wall-contact limit

## statement

For every 0<=tau<1/20, the inward translated pair D_+-tau e3,D_-+tau e3 belongs to the permitted family F, remains distinct, and retains every original admissibility condition. Its own protected-ball clearance is at least1/20-tau and opposite clearance at least29/20-tau. At tau=1/20 both own protected balls touch their respective walls exactly. Thus this same straight inward translation cannot continue within F through tau=1/20. Its cost through tau is exactly tau in the maximum-material-speed metric.

## proof

The shifted centers are plus/minus(2-tau)e3 and the exact radial profiles are unchanged. Smoothness, one-sidedness and individual reach>3/20 are translation invariant. With 29/5<=r<=39/5, each translated body contains B_{19/5-tau}(0), is supported in B_{49/5}(0), and their union contains B_sqrt((29/5)^2-(2-tau)^2), which contains closure B5. The sphere-centered normal-gradient bound |grad r|<=8 used in the carrying proof gives positive origin support because

r(r-(2-tau))-(2-tau)|grad r| >= (29/5)(19/5)-16 >0.

The origin is inside, and every crossing of a ray has positive outward radial normal; hence each body and its union are radial about0. Their individual and common exteriors are connected by radial escape. The fixed protected ball P+ has every point at distance at most23/4+tau from its own shifted center, giving own clearance at least29/5-(23/4+tau)=1/20-tau; the other side is the same. Its distance from the opposite center is at least37/4-tau, giving opposite clearance at least29/20-tau. The protected balls certify distinctness.

At tau=1/20, x_+=(31/4)e3 is the northmost point of P+. Its distance from c_+(tau)=(39/20)e3 is exactly29/5, and beta+_8=-1/5 gives r_+(mu=1)=29/5. Thus x_+ lies on the actual plus wall. Similarly x_-=-(31/4)e3 lies on the actual minus wall because beta-_0=-1/5. For larger tau these same points lie outside their respective radial solids. This is a direction-specific exact obstruction, not a worst-case displacement estimate. The constant translation velocities have length1, so the maximum-speed integral is tau.

# Theorem. A certified current finite correction, its nonlinear remainder, and its limitation

## statement

For the exact second Bernstein endpoints and same coefficient-one plane specified above, the full actual current norm satisfies

15.153 < ||Delta(0)||_2 < 15.154.

For the outward parameter t in (10),

76.79 < (d/dt)||Delta(t)||_2^2|_{t=0} < 76.82.

The legal inward step tau=1/40 has the COMPLETE actual norm and nonlinear remainder

15.096 < ||Delta(-1/40)||_2 < 15.097,

.00611 < ||Delta(-1/40)-Delta(0)+(1/40)Delta'(0)||_2 < .00612.

It is a strict full-data contraction by actual real controls at the current deformed endpoint, with cost1/40 and both protected-ball clearances still positive. It can be appended to the carrying two-segment Bernstein path, since its starting body is exactly beta2; the cumulative material-cost upper bound is153/40. The full squared norm decreases strictly throughout the permitted inward interval. Nevertheless

||Delta(-tau)||_2 > 15.05 for every 0<=tau<=1/20.

Together with Lemma5, this excludes a zero along the entire permitted inward segment of this exact translation direction. It does not exclude continuing after leaving F, changing direction, other shapes, or any original-class same-data pair.

## proof and exact computation

current_translation_certificate.py loads every current coefficient as its exact decimal rational and reconstructs its local far-field polynomial

F_j(mu)=sum_{n=0}^{72} c_{j,n}(-i)^{n+1}P_n(mu)/h_n(6).

The actual translated trial far fields are exp(plus/minus2i(1-mu))F_j, retaining BOTH the incident and radiation translation phases. The program reuses only the existing complete interval/Hankel/polynomial definitions, with denominator2^256, and performs new computations. No least-squares system or boundary solver is rebuilt.

For an arbitrary finite list (c_l,P_l) representing sum_l exp(i c_l(1-mu))P_l(mu), it evaluates the FULL norm-square as

2pi sum_{l,m} exp(i(c_l-c_m)) integral_-1^1 exp(-i(c_l-c_m)mu)P_l(mu)conjugate(P_m(mu))dmu.

Every polynomial coefficient and every ordered pair is retained. Exponentials are summed through degree120. For every frequency used |q|<=5, so their absolute Taylor remainder is at most3^5*5^121/121!; integrated monomial moments add at most twice that bound before multiplication by each exact polynomial coefficient. Pi uses the inherited exact Machin enclosure. Thus no quadrature or observation-direction sample establishes a claim.

The inherited whole-wall bound (2) with C1<8,C0<7,A<512pi supplies

epsilon_j=512[(40/29)bmu_j+8b_j],

whose exact integer sum is below0.000085186. These deliberately conservative old constants are used in CURRENT_TRANSLATION_CERTIFICATE.json; the improved constants of Lemma3 are not needed to obtain these successful inequalities.

The derivative norm is evaluated with terms (2,i a F_+),(-2,i a F_-). The objective derivative is evaluated as

J'_trial(0)=8pi Im[exp(4i) integral_-1^1 a exp(-4i mu)F_+ conjugate(F_-)dmu].

If E=epsilon_++epsilon_-, its actual objective-derivative error is bounded by

2[E||Delta'_trial(0)||+2E||Delta_trial(0)||+2E^2].

The resulting exact enclosure is inside(76.79,76.82), hence the inward real direction is actual descent. No sphere normal derivative is used.

For each finite t the trial norm has actual error at most E by unit-modulus transport. The nonlinear trial remainder is represented by the four complete terms

(2+t,F_+), (-2-t,-F_-), (2,-F_+-t i a F_+), (-2,F_--t i a F_-).

Its actual error is at most2t^2E by Lemma4. At t=-1/40 the exact new output gives norm between15.0961847155 and15.0963550865, and remainder between.00611603592 and.00611624889. These display numbers describe the integer enclosures; the asserted rational intervals are checked by integer comparisons. At t=+1/40, the output instead gives a norm above15.2226, a hostile sign check. At t=-1/20 it gives a norm near15.052; that endpoint is explicitly flagged as failing the protected geometry and is not promoted to a legal F endpoint.

For the uniform exclusion, the same program computes

||a f_+||_2 <13.438357, ||a f_-||_2 <13.337368,

including their errors2epsilon_j. Since |exp(plus/minus i tau a)-1|<=tau a,

||Delta(-tau)|| >= ||Delta(0)||-tau(||a f_+||+||a f_-||).

For tau<=1/20, the resulting exact lower endpoint exceeds13.81453. This first uniform bound was successful and remains in the output; the following new actual-direction calculation strengthens it.

The exact current second derivative is

J''(0)=16pi Re[exp(4i) integral_-1^1 a^2 exp(-4i mu)F_+ conjugate(F_-)dmu]

up to actual-field error at most8[2epsilon_+||a F_-||+2epsilon_-||a F_+||+4epsilon_+epsilon_-]. The code uses enclosing bounds for the two trial weighted norms, hence remains conservative. It gives605.40<J''(0)<605.45. For all real t, the exact phase formula gives

|J'''(t)| <=16 integral_S2 a^3 |f_+ f_-| <=32||a f_+||_2||a f_-||_2 <5735.434.

Taylor's integral formula for J' therefore gives, uniformly for |t|<=1/20,

J'(t)>=J'(0)-|t| |J''(0)|-(t^2/2)sup|J'''|>39.35.

The last comparison uses the full exact integer intervals, not the rounded summaries. In particular the norm is strictly increasing in outward t and strictly decreasing in inward tau throughout this interval. The translated obstacles still define valid original-class direct problems at tau=1/20, although their protected balls then touch their walls. The actual norm lower endpoint there is15.0519159755, so monotonicity gives the claimed uniform lower bound15.05. This strengthened obstruction uses the actual current phase interaction, not just a generic path-speed bound. Lemma5 supplies the physical geometry and exact contact limit. The cumulative cost is at most19/5+1/40=153/40 because the new path begins at the identical carrying endpoint.

Finally, for the user's fixed original k,d choose R in SO(3) with Re3=d and map every normalized body to k^-1 R D. The total solution becomes U(kR^T x); its incoming part remains exactly exp(ik x dot d), its outgoing far field becomes k^-1 f(R^T theta), and every norm and length above divides by k. In particular the new norm interval is (15.096/k,15.097/k), added cost is1/(40k), cumulative cost upper bound153/(40k), and the protected inward-path lower bound is15.05/k. This preserves distinctness and all original admissibility conditions but supplies no same-data pair or original-class uniqueness.

## Reproduction and exact remaining arrow

Run current_geometry_feedback.py and current_translation_certificate.py with the existing installed interpreter. They read only the named phase074 data/source inside this workspace and write beside themselves. Raw execution logs, exact JSON outputs, source hashes and dependency graph accompany this file. No unchanged phase074 certificate was rerun; no solver was rebuilt; no verifier was called.

The one first open original arrow is: obtain an actual full-real correction with enough accumulated nonlinear decrease to reach zero while preserving a distinct admissible endpoint (or prove original-class impossibility). The proved local certification mechanism and this finite translation do not establish that arrow.
