# Fixed-plane simultaneous whole-wall attempt

AUTHOR_ONLY. This is the complete derivation of the equations actually tested, not a verified existence theorem. No historical PASS is a premise. The finite tests use k=1,d=e3. No auxiliary incoming wave is present at any iteration.

## Exact field and physical endpoint

Let P_l be the real Legendre polynomial with P_l(1)=1, and h_l=j_l+i y_l the outgoing spherical Hankel function. For a fixed reference radius r0=3 the trial is

U(r,mu)=exp(i r mu)+sum_(l=0)^M c_l h_l(r)P_l(mu)/h_l(r0).

This displayed finite mathematical formula is an exact Helmholtz solution for r>0, with precisely the coefficient-one plane and an outgoing scattered part. Its floating evaluation is approximate. It is NOT asserted to be the sound-soft field of either proposed obstacle, because its trace generally does not vanish there. The point singularity is inside both trial solids. No arbitrary cavity forcing or independently chosen radiative matrix is used.

Two positive real radial graphs R_a(mu)<R_b(mu) define bounded smooth star-shaped solids with connected exteriors. If an exact outgoing field of this form, allowing a justified infinite response, vanished on both WHOLE graphs, exterior Dirichlet uniqueness would identify it as the actual same-plane field for both obstacles and give a counterpair. In this execution that antecedent is NOT obtained. Neither a finite root nor an infinite source-space correction is assumed.

Initially R_j=sum_(n=0)^N a_(j,n)P_n(mu). Conservative coefficient bounds were used to ensure positive radius, gap and bounded support. The first run hit that sufficient bound even though the sampled physical gap was much larger. The bound was therefore repaired to use a uniform grid plus the elementary derivative bound |P_n'|<=n(n+1)/2: every point lies within 1/256 of a grid point, so min R >= min_grid R - ||R'||bound/256, and similarly for the gap and upper radius. Floating evaluations of these bounds are not interval certificates.

The next parametrization was

R_a=1+7 sigma(f),  R_b=R_a+4/5+5 sigma(g),
sigma(z)=1/(1+exp(-z)),  f=sum a_n P_n, g=sum b_n P_n.

For finite real coefficients the INTENDED mathematical graphs have 1<R_a<8, gap>4/5, and R_b<69/5. They are real analytic on the real sphere. The pole-eliminated version adds 4 to both radii, giving 5<R_a<12 and R_b<89/5. These are restrictions of a candidate-construction search, not restrictions inserted into the full uniqueness target. Large coefficients can destroy every useful uniform derivative/complex-collar estimate despite the radius and gap bounds. The binary64 sigmoid implementation clips exponent arguments at magnitude700 and rounds large positive values to1; its output is not a proof of these strict mathematical inequalities. The exact formula, not a rounded radius, defines an intended candidate graph.

## Full trace derivative

For a real geometry parameter variation and complex coefficient variation, at a fixed angular point,

delta V_j = sum delta c_l h_l(R_j)P_l/h_l(r0) + U_r(R_j,mu) delta R_j.

The U_r here is the derivative of the COMPLETE plane plus outgoing field at the current geometry. It is not a base phase multiplier. On a polynomial graph delta R=P_n. On the logistic graphs put s=sigma(f),t=sigma(g), D_f=7s(1-s),D_g=5t(1-t). A variation of a_n gives delta R_a=delta R_b=D_f P_n; a variation of b_n gives delta R_a=0,delta R_b=D_g P_n. Thus the inner geometry affects both trace evaluations in these coupled coordinates. The code includes that effect.

The unweighted first objective was sum_j (1/2)integral_(-1)^1 |V_j|^2 dmu, evaluated by Gauss quadrature. All real and imaginary rows, including constant components, are retained. No flux identity deletes an unforced mean.

## Tangential residual repair

Define T_j=d_mu V_j=U_mu+U_r R_j'. The repaired objective is

sum_j w_j^2/2 integral [|V_j|^2 + eta^2(1-mu^2)|T_j|^2] dmu,

with explicit w_a,w_b,eta in each actual record. This is a fixed-reference-sphere H1 objective, not a geometry-dependent surface norm. Physical area-weighted trace diagnostics are computed separately. Off a zero wall T_j is nonzero and is not discarded.

For a free coefficient, delta T=(h_l P_l'+h_l' P_l R_j')delta c_l/h_l(r0). For a pure geometry variation,

delta T_j=(U_(r mu)+U_(rr) R_j')delta R_j+U_r delta R_j'.

Here delta R_j' is differentiated completely. For example delta(D_f P_n)' = D_f(1-2s)f' P_n+D_f P_n'. Use

U_rr=-mu^2 exp(i r mu)+sum c_l h_l'' P_l/h_l(r0),
U_(r mu)=(i-r mu)exp(i r mu)+sum c_l h_l' P_l'/h_l(r0),
h_l'=l h_l/r-h_(l+1),
h_l''=-2h_l'/r-[1-l(l+1)/r^2]h_l.

These formulas follow by differentiation and the radial Helmholtz ODE; they include the plane exactly. The code's centered finite-difference tests are floating diagnostics, not validated derivative enclosures.

The actual unit normal into the exterior of a graph is proportional to omega-R^{-1}grad_S R. Thus

partial_n U=[U_r-(1-mu^2)R' U_mu/R^2]/sqrt[1+(1-mu^2)(R'/R)^2].

Only if the WHOLE trace is zero may U_mu=-U_r R' be inserted. The numerical normal evaluation never makes that substitution. At the two poles grad_S R vanishes, so the normal is radial.

## Exact algebraic pole correction being approximated

Every whole wall must vanish at both physical axes. Rather than allow a quadrature to ignore those endpoints, the last test eliminates c_0,...,c_3 from four complex trace equations at (side,mu)=(a,-1),(a,1),(b,-1),(b,1). Let

A_(j,l)=h_l(r_j)P_l(mu_j)/h_l(r0), l=0,...,3,
b_j=-exp(i r_j mu_j)-sum_(l>=4) c_l h_l(r_j)P_l(mu_j)/h_l(r0).

Where A is invertible, c_low=A^{-1}b. This is only four point conditions, not an entire trace condition. The actual computations solve this matrix in floating complex arithmetic and retain its condition estimate and pole residuals. No uniform invertibility is presumed.

Its complete derivative is

A delta c_low = -[sum_(l>=4) delta c_l h_l(r_j)P_l(mu_j)/h_l(r0) + U_r(r_j,mu_j) delta r_j]_j.

In particular the U_r contains the eliminated low coefficients. The code computes this derivative and multiplies the full trace/tangential Jacobian by the resulting coordinate derivative. No pointwise correction independent of the exterior field is used: every adjusted low multipole changes both walls everywhere.

The second proposed seed initially lay outside the logistic gap range, so its inverse logit failed before iteration. The original source/log and exit1 are retained; the repaired seed reduced its proposed outer mean radius, was given a new case name, and was executed. This was an input-domain error, not a mathematical verifier rejection.

## Sources retained at nonzero residual

For any smooth trial wall Sigma with unit normal n into its exterior G, zero extension of this finite U has distribution

(Delta+1)(1_G U)=(partial_n U)delta_Sigma+div(U n delta_Sigma).

Indeed pairing with a compact test function phi and integrating over G yields integral_Sigma [partial_n U phi-U partial_n phi]. The second term is present whenever the whole trace is nonzero. This is the integration-by-parts identity itself, not a source-removability statement. Nothing here treats either trial as an exact physical Dirichlet field.

If one corrects the inner trace to obtain its actual Dirichlet scattering solution, the required correction is the full outgoing exterior solution v with v|Sigma_a=-V_a. The target trace then becomes V_b+v|Sigma_b. The computed optimization does not implement a certified infinite version of this correction and cannot delete its second-wall effect. Keeping a finite common response variable is not a proof that this infinite problem has been solved.

## Acceptance boundary

The iteration is a column-scaled damped least-squares method using the displayed analytic Jacobian and binary64 normal equations. Its finite limits, residuals, quadrature agreement, mass samples and pole solves are diagnostic only. Positive sampled residuals already prevent proposing these computed trials as zero-wall candidates; tiny pole residuals do not change that. A missed narrow residual or failure of source-space control cannot imply physical nonexistence. No global path, exact root, all-mode inverse or admissible limiting pair is established.
