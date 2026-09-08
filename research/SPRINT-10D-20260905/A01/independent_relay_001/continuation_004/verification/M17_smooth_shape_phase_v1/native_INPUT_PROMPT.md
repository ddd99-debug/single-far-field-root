Run_id: 20260908T153052Z_982f252355af. Statement: On the unit sphere let T be a real rotation-invariant multiplier with coefficients a_l. Suppose they are nonzero for all sufficiently large l and, for some 0<rho<1,

    a_(l-1)/a_l -> rho^-1,       a_(l+1)/a_l -> rho.         (1.1)

In particular T is smoothing on distributions: for some rho<rho_1<1 its successive coefficient ratios eventually have modulus at most rho_1, giving exponential decay. The finitely many small-degree coefficients may vanish.

Let Y(theta)=u(theta)+i v(theta), where

    u(theta)=a dot theta,       v(theta)=b dot theta,

and a,b in R^3 are linearly independent. Let

    mu=sum_(j=1)^N c_j delta_(q_j)

be a nonzero complex point distribution whose distinct points q_j are pairwise nonantipodal. Then there is NO smooth complex function z on S^2 satisfying

    Im(conjugate(Y) T(mu-z))=0 everywhere on S^2.            (1.2)

Consequently there is no smooth real outer displacement h satisfying (1.2) with z=hY. This is stronger than excluding that particular product form.

The theorem is about an exact linear phase equation. It does not state that every moving-wall physical family admits the corresponding first-order expansion.

Also verify its application to the explicitly reduced second-to-first j1 transfer and the complete first-order shape compatibility system in sections 5-7. The latter is a theorem about that specified linearized system; existence of the moving-wall expansion with remainders is explicitly NOT asserted. No original physical pair is constructed or excluded in full.. Proof:
# Point-aperture phase data cannot be canceled by a smooth first-order outer correction

RH_MODE: AUDIT_RH. This is a separate exact harmonic theorem and a precisely scoped shape-compatibility derivation. No fresh native verification or moving-wall asymptotic theorem is claimed.

## 1. Exact harmonic obstruction

On the unit sphere let T be a real rotation-invariant multiplier with coefficients a_l. Suppose they are nonzero for all sufficiently large l and, for some 0<rho<1,

    a_(l-1)/a_l -> rho^-1,       a_(l+1)/a_l -> rho.         (1.1)

In particular T is smoothing on distributions: for some rho<rho_1<1 its successive coefficient ratios eventually have modulus at most rho_1, giving exponential decay. The finitely many small-degree coefficients may vanish.

Let Y(theta)=u(theta)+i v(theta), where

    u(theta)=a dot theta,       v(theta)=b dot theta,

and a,b in R^3 are linearly independent. Let

    mu=sum_(j=1)^N c_j delta_(q_j)

be a nonzero complex point distribution whose distinct points q_j are pairwise nonantipodal. Then there is NO smooth complex function z on S^2 satisfying

    Im(conjugate(Y) T(mu-z))=0 everywhere on S^2.            (1.2)

Consequently there is no smooth real outer displacement h satisfying (1.2) with z=hY. This is stronger than excluding that particular product form.

The theorem is about an exact linear phase equation. It does not state that every moving-wall physical family admits the corresponding first-order expansion.

## 2. Normalize the high angular degrees

Let P_l denote orthogonal projection onto degree-l spherical harmonics in L^2(S^2). Multiplication by a linear function sends degree l only into degrees l-1 and l+1.

For a smooth z, both Re z and Im z have rapidly decaying harmonic blocks. From the bounded adjacent ratios in (1.1),

    ||P_l Im(conjugate(Y)Tz)||_2 / |a_l| = O(l^-M)

for every M. Indeed only the degree l-1 and l+1 blocks of z can contribute, multiplication by u or v is bounded on L^2, and their multipliers divided by a_l are bounded.

We will show that the same normalized blocks of the point-source side have norm bounded below by a positive constant times sqrt(l). This proves impossibility.

## 3. An exact degree-l point-source formula

Write

    w_j=(Im c_j)a-(Re c_j)b,
    ell_j(theta)=w_j dot theta.

Then, since T is real,

    R_mu:=Im(conjugate(Y)Tmu)
           =sum_j ell_j T delta_(q_j).                    (3.1)

At least one w_j is nonzero, because a,b are independent and mu is nonzero.

Let psi_l be a real degree-l spherical harmonic and H_l its homogeneous harmonic polynomial extension. The exact harmonic decomposition is

    P_(l-1)(ell psi_l)
        =(w dot grad H_l)/(2l+1),
    P_(l+1)(ell psi_l)
        =ell psi_l-(w dot grad H_l)/(2l+1).                (3.2)

For verification, Delta((w dot x)H_l)=2 w dot grad H_l and

    Delta(|x|^2 w dot grad H_l)
           =(4l+2) w dot grad H_l.

Subtracting the indicated multiple gives the degree l+1 harmonic component; the other part has degree l-1.

At q on the unit sphere,

    w dot grad H_l(q)
       =l ell(q) psi_l(q)+w_T dot grad_S psi_l(q),
    w_T=w-(w dot q)q.

Using (3.2) in the pairing with the point distribution gives

    <P_l R_mu,psi_l>
      =sum_j [A_l ell_j(q_j) psi_l(q_j)
                   +B_l w_(j,T) dot grad_S psi_l(q_j)],    (3.3)

where

    A_l=[l a_(l-1)+(l+1)a_(l+1)]/(2l+1),
    B_l=[a_(l-1)-a_(l+1)]/(2l+1).

All pairings in this calculation are real bilinear pairings. Complex harmonic bases give the same norm conclusions. From (1.1),

    A_l/a_l -> c=(rho^-1+rho)/2>0,
    l B_l/a_l -> d=(rho^-1-rho)/2>0.                       (3.4)

## 4. The diagonal terms dominate all interactions between different points

The reproducing kernel of degree l is

    K_l(theta,q)=(2l+1)/(4pi) P_l(theta dot q).

Put C_l=(2l+1)/(4pi). The evaluation and derivative representers satisfy

    ||K_l(.,q)||_2^2=C_l,
    <K_l(.,q),partial_w K_l(.,q)>=0,
    ||partial_w K_l(.,q)||_2^2
            =C_l l(l+1)|w|^2/2                           (4.1)

for tangent w. These follow by differentiating the reproducing kernel on its diagonal and using P_l'(1)=l(l+1)/2.

For distinct nonantipodal q_i,q_j, its value and derivatives of total order r<=2 obey

    |D^r K_l(q_i,q_j)|=O(l^(r+1/2)).                      (4.2)

An elementary proof avoids importing a Legendre asymptotic expansion. For a fixed angle theta in (0,pi), the exact Laplace integral is

    P_l(cos theta)=1/pi integral_0^pi
                 (cos theta+i sin theta cos phi)^l d phi.

It follows, for example, by summing the geometric series under the integral and obtaining the Legendre generating function (1-2tz+z^2)^(-1/2). The squared modulus of the integrand's base is

    1-sin(theta)^2 sin(phi)^2.

On any compact theta interval inside (0,pi), its l-th power is bounded by exp(-c l sin(phi)^2). Integrating near the two endpoints gives O(l^-1/2). Differentiating up to r times in theta introduces at most a constant times l^r and lowers the exponent by at most r. The same Gaussian estimate gives O(l^(r-1/2)). Local angular coordinate changes are bounded at the fixed separated pair of points. Multiplying by C_l proves (4.2).

Apply (4.1)--(4.2) to the representers in (3.3), divided by a_l. The cross terms between distinct points are O(sqrt(l)): the derivative factors B_l/a_l are O(1/l), which compensate the extra l in each derivative in (4.2). The diagonal terms give

    ||P_l R_mu/a_l||_2^2 / C_l
       -> sum_j [c^2 ell_j(q_j)^2
                         +(d^2/2)|w_(j,T)|^2].             (4.3)

The right side is strictly positive. For a nonzero w_j, its normal component ell_j(q_j) and tangent component cannot both vanish, and c,d are positive.

Thus the point-source blocks grow at least like sqrt(l) after normalization, whereas section 2 gives rapid decay for every smooth z. Equation (1.2) is impossible. This proves the exact theorem.

## 5. The legitimate resonant transfer multiplier

For the second outer and first inner j_1 zeros in the companion pole theorem, set

    a_1=0,
    a_l=j_l(alpha)/j_l(beta) for l!=1.                      (5.1)

This is the reduced interior Poisson transfer from S_(R_*) to S_(r_*). The value a_1=0 is the specified reduced operator on the resonant subspace, not a value assigned to an undefined quotient. Fredholm compatibility handles that subspace separately.

The companion proof shows that every denominator with l!=1 is nonzero. The fixed-argument Bessel series give

    a_l=(alpha/beta)^l[1+O(1/l)].

Its adjacent ratios satisfy (1.1) with rho=alpha/beta. Therefore the theorem applies exactly to this resonant reduced transfer.

The finite coefficient a_1 has no effect on the high-degree contradiction.

## 6. What a smooth moving-wall calculation would have to satisfy

The following system is a derivation of the FIRST-ORDER compatibility problem. Its no-solution conclusion is exact for that system. Deriving this expansion with remainders for every singular moving-screen family is an additional task, explicitly not presumed here.

Use the degree-one eigenfunctions normalized by their outer normal derivatives:

    Phi_j(r theta)=j_1(kr)e_j^(R_*)(theta)/(k j_1'(beta)).

Then Phi_j=0 on S_(R_*) and partial_r Phi_j=e_j^(R_*) there. Let

    U_0=sum_j t_j Phi_j,
    Y=E_(R_*) t.

Suppose the outer wall has a real smooth first-order displacement

    epsilon^3 [s+h(theta)]

relative to S_(R_*), with h fixed and smooth. A regular first-order interior correction w must have the outer trace, in distributional notation,

    w|_(S_R*) = mu_phys-(s+h)Y.                            (6.1)

Here the leading aperture trace measure is

    mu_phys=kappa sum_(i=1)^2 f_i delta_(R_*omega_i),
    f_i=g_i-Y(omega_i).

The delta notation includes the physical surface measure convention. Equivalently on the unit sphere its coefficients are kappa f_i/R_*^2.

Here w is required to be regular on compact interior sets and may have a distributional boundary trace; a point source is not being asserted to belong to H^(1/2). In this trace class the compatibility condition follows directly by spherical harmonics: a regular degree-one solution is a multiple of j_1(kr) and has zero trace at beta. Conversely, all non-degree-one distributional trace coefficients have the unique reduced Poisson extension, convergent with all derivatives on compact interior sets. Thus the degree-one trace coefficients must vanish, equivalently the trace must pair to zero with every e_j. This gives

    (s I+B_h)t=kappa V f,
    (B_h)_(ij)=integral_(S_R*) h e_i e_j dS.                (6.2)

Since f=g-V^T t, this is the real symmetric finite-dimensional equation

    (s I+B_h+kappa V V^T)t=kappa Vg.                       (6.3)

The sign is fixed by a constant displacement: h=c gives B_h=c I and replaces s by s+c, as a radial detuning must.

On the inner sphere r=r_*, the resonant degree-one part vanishes. Any free degree-one correction therefore also vanishes there. The reduced trace of w is

    w_inner=T(mu-hY),                                     (6.4)

where mu=(kappa/R_*^2)sum_i f_i delta_(omega_i) on the unit sphere. The constant sY is purely degree one and is removed by the reduced T.

If the inner nodal sphere also has a real smooth first-order normal displacement zeta(theta), its zero-boundary equation is

    T(mu-hY)+[j_1'(alpha)/j_1'(beta)] zeta Y=0.             (6.5)

The ratio in brackets is real and nonzero. Taking the imaginary part after multiplication by conjugate(Y) eliminates the unknown real inner displacement:

    Im(conjugate(Y)T(mu-hY))=0.                            (6.6)

When Re Y and Im Y are independent and mu is nonzero, section 1 proves that (6.6) has no smooth solution h. In fact it cannot be repaired by ANY smooth complex outer trace correction. Conditions at the zeros of Y would impose further requirements, but failure of (6.6) already rules out the system.

This is a stronger obstruction than checking an azimuthal-mean compatibility condition of the earlier commutator formula. Even when that mean condition happens to hold, the normalized high harmonic blocks of the point forcing prevent a smooth correction.

## 7. Cases that the first-order obstruction does not cover

If the effective aperture measure mu vanishes, the theorem does not apply. In the unshaped spherical reduction this occurs at leading bright order when s=0: the planar amplitude satisfies V^T t=g and the center loads f_i vanish. The first nonzero correction then involves higher window moments; it cannot be replaced by the nonzero point measure used above.

For a shaped wall, mu=0 in (6.2) requires (s I+B_h)t=0. If Re t and Im t are independent, the real symmetric matrix s I+B_h must have a kernel of dimension at least two. Thus a deliberately tuned meridional/eigenvalue multiplicity can remove the leading point forcing and moves the problem to the next order. This is a necessary condition, not a construction.

If Re Y and Im Y are dependent, the positive singularity argument in section 4 can degenerate. Such a leading field has constant phase; physical realization and later corrections still require their own analysis.

Finally, a family of real smooth outer displacements h_epsilon with unbounded derivatives or no smooth limiting profile is not a fixed smooth correction h in (6.1). The theorem does not exclude those families merely because each individual wall is C-infinity. Nor does it prove the missing joint shape/aperture remainder theorem.

The exact outcome is: the generic bright-scale point-aperture phase mismatch cannot be compensated by a smooth first-order outer-wall correction. The first open moving-wall step is either a rigorous singular expansion in a more degenerate regime, or a different controlled class of shape profiles for which the displayed first-order model is no longer the correct limit.


# Complete denominator-isolation dependency

Here alpha and beta are respectively the first and second positive j1 zeros; r_*=alpha/k and R_*=beta/k.


The positive j_1 zeros solve tan z=z and are simple. At either root z,

    j_0(z)=cos z!=0,       j_1'(z)=j_0(z).

At beta, recurrence gives

    j_2(beta)=-cos beta,
    j_3(beta)=-5 cos beta/beta,
    j_4(beta)=cos beta(1-35/beta^2)>0.                           (2.1)

Here cos beta>0 and beta>2pi>6.

For angular degree l, the squared radial Dirichlet zeros are the eigenvalues on (0,1) of

    -w''+l(l+1)w/r^2,

with the regular Dirichlet condition at zero and Dirichlet condition at one. The forms have common H^1_0 domain by Hardy's inequality. Min-max and the strictly larger centrifugal potential show that each fixed-index zero increases strictly with l.

In particular the second zero of j_4 is larger than beta. Since j_4 is positive near zero and at beta, and its zeros are simple, its first zero cannot be below beta: that would require two sign changes before beta. Hence its first zero is above beta. Every degree l>=4 has its first zero still larger. Together with (2.1) and j_0(beta)!=0, only degree one is resonant at beta.

Choose a small closed interval I about R_* on which j_1'(kR)!=0, all other angular denominators stay nonzero, and the only degree-one zero is R_*. The same reasoning shows j_l(alpha)!=0 for l!=1: for l>=2 the first zero is larger than alpha, and j_0(alpha)!=0.



Use AGENTS.md to verify the above proof for the statement.