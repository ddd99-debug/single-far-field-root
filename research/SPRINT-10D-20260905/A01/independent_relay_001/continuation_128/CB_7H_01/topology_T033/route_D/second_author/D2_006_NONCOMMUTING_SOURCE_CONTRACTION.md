# D2/006 — full source contraction in the noncommuting small-gain regime

AUTHOR_RESEARCH, continuation002. The inverse used here is the OLD full-operator Neumann-small argument. The increment being tested is its source-specific, two-background, relative full-output application. No novelty or independent acceptance is claimed. D2_001–005 and both preceding results/bindings remain unchanged.

## 1. Statement of the bounded question and the essential nonzero residual

Fix the original k>0,d,p(x)=exp(ik d·x), coefficient one, and the two current bounded smooth sound-soft backgrounds D_1,D_2 with connected own exteriors. Let their complete original-plane far-field residual be

    F=F_1-F_2 in L²(S²), f=||F||_L².

The contraction assertion below requires **f>0**. If f=0, the requested error bound with right side m_N f/2 is an exact-zero assertion that this argument does not establish. No division by a zero residual is allowed.

For N sufficiently large set

    h=pi/k, L=log N, m=m_N=L^(-2),
    r_i=R+ih, x_i=-r_i d, b_i=m r_i/N,
    y_i(xi)=x_i-b_i xi, i=1,...,N.                     (1.1)

We prove that a finite R can be chosen FIRST from the two actual background bounds and f, and then every sufficiently large finite N has

    ||F_N-(1-m_N)F||_L² <=(3/8)m_N f <(1/2)m_N f,     (1.2)

where F_N is the complete residual of the ACTUAL two disconnected sphere-augmented materials, at the SAME original plane. In particular

    ||F_N||_L² <=(1-5m_N/8)f <=(1-m_N/2)f.            (1.3)

The stronger numerical margin 3/8 merely comes from three separately paid 1/8 error allocations. All existence choices are analytic; no geometry instance, scan or numerical certificate is asserted.

## 2. Freeze uniform constants before choosing R or N

Use the full X,Y energy trace norms of D2_001, with S0 an isometry. Choose ONCE a positive cap bar_beta and bar_b=h bar_beta such that bar_a=k bar_b=pi bar_beta<=1/4. Put

    kappa=1-4 bar_a²>0,
    C_p=sqrt(4pi(1+2 bar_a²/3)).

For every 0<=a<=bar_a the COMPLETE single-sphere S_a is invertible with norm at most kappa^(-1); its full operator norm, inverse derivative and moment estimates are bounded uniformly on this interval. This uses the direct estimates in D2_001/004 and the single-sphere reasoning in D2_005 section 2 ONLY. It does NOT use any fixed-m trial, arithmetic-grid constant, or density estimate from the fixed-m theorem.

Choose a fixed R_0>=h beyond twice a fixed enclosing sphere for both old materials, with enough additional space for bar_b. All constants below are fixed for every R>=R_0, every 0<b_i<=bar_b, and the same two old backgrounds:

* C_src=max_j C_j,src, bounding the complete original-plane scattered source on a pulled-back sphere by C_src/r_i in Y.
* C_W, bounding the actual difference U_1-U_2 by C_W/r_i in the same Y norm.
* C_D=max_j C_j and C_12, for the full reflected Green blocks and their difference, so ||B_j||<=C_D S_N and ||B_1-B_2||<=C_12 S_N.
* C_ret, for the complete two-incidence-family remainder in D2_004 (6.2): its norm in L²_theta Y_eta is at most C_ret/r_i².
* C_E and C_L, the universal/cap-dependent complete cross-kernel remainder and leading-block constants.
* C_Q, the N-independent FULL L² output bound from the reconstructed radiation identity in D2_004, evaluated using bar_a,bar_beta,R_0 and C_D.

These are finite bounds of the TWO FIXED old forward problems and explicit kernels. Their uniformity as R increases follows from the fixed enclosing-sphere representation: its coefficients and forward Cauchy norms are fixed, and the far/far and radial remainders are bounded for all distances beyond the fixed R_0. Pullback eta derivatives cost at most k bar_b and bar_b/r_i. C_ret is not recomputed from an unknown N-dependent field or from a shrinking observation set. These constants may be large and need not be controlled by f. No numerical value is claimed.

The uniform radiation majorant may, for example, be taken as

    C_Q=4pi sqrt(M_bar/k),
    M_bar=3 bar_a+2pi bar_beta bar_a sqrt(1+2 bar_a²/3)
             +C_E bar_beta²(1+bar_a)+C_D bar_b/(hR_0).

It comes from the full imaginary form and retains all radiation modes. No uniform positive-angular-derivative bound is used.

## 3. Exact finite geometry sums, with constants not depending on m

Require N>=max(2,R/h). Then

    beta_max=b_max/h=m(1+R/(Nh))<=2m,
    a_max<=2pi m,
    B_N=sum_i b_i=m[R+h(N+1)/2]<=2mhN,                (3.1)
    S_N=sum_i b_i/r_i²=(m/N)sum_i 1/(R+ih)
          <=m/(Nh)log(1+Nh/R)<=2mL/(Nh),             (3.2)
    T_N=sum_i b_i/r_i^4=(m/N)sum_i 1/(R+ih)^3
          <=m/(2NhR²).                              (3.3)

The last logarithmic simplification uses R>=R_0>=h and log(1+N)<=2log N for N>=2. Integrating decreasing r^(-1) and r^(-3) over the corresponding half-line intervals proves the sum bounds. Two useful consequences are

    sqrt(S_N B_N)<=2m sqrt(L),
    sqrt(T_N B_N)<=m/R,
    S_N<=B_N/R².                                    (3.4)

No limiting material is introduced. For N with 2m<=bar_beta, every radius is positive and below the fixed cap. Since bar_beta is small, b_i+b_l<h for adjacent spheres; all balls lie in true common remote fluid and avoid both backgrounds. Every finite configuration is smooth and has connected own exterior, by the finite collar-detour argument. It is disconnected from its old material.

## 4. The OLD complete Neumann inverse, with the real scaling shown

The exact weighted/rephased equation is

    A_j v_j=g_j,
    A_j=D_N+K_j,N,
    D_N=diag S_ai,
    K_j,N=L_N+E_N^op+B_j.                             (4.1)

Here L_N is the COMPLETE complex leading cross operator, E_N^op its full summable kernel remainder, and B_j the complete reflected Green operator including diagonal returns. D_N is not a monopole diagonal.

Each leading cross kernel is a separated exponential profile of X->Y norm at most C_p² sqrt(b_i b_l)/(4pi h|i-l|). Scalar row and column Schur estimates therefore give

    ||L_N||<=C_L beta_max(1+L).

The existing all-surface-derivative estimates give

    ||E_N^op||<=C_E beta_max²(1+a_max),
    ||B_j||<=C_D S_N<=C_D beta_max/R.                 (4.2)

In particular the background cost is proportional to the radii. It is not a spurious fixed C/R perturbation. For the family (1.1), there is a fixed constant C_K, independent of m,R,N with R>=R_0, such that

    ||K_j,N||<=C_K{m(1+L)+m²+m/R_0}=:delta_N.        (4.3)

With m=L^(-2), delta_N=O(1/L)->0. Choose a fixed sufficiently large lower threshold for L such that 2m<=bar_beta and

    kappa^(-1) delta_N<=1/2.

Then the COMPLETE Neumann inverse on the weighted l² trace spaces yields

    ||A_j^(-1)||<=M_A:=2 kappa^(-1),                  (4.4)

for both actual backgrounds. This is explicitly an OLD small-interaction inverse, not a new N-uniform non-small inverse claim. Every complex block, old-wall return and surface harmonic has been retained. The cancellation of half-wavelength centre phases was used only in the exact kernel decomposition; no arbitrary complex charge was installed.

The exact physical right side splits as

    g_j=g_plane+g_j,sc,
    (g_plane)_i=sqrt(b_i)exp(-ikR)exp(-ia_i xi·d),
    ||g_plane||<=C_p sqrt(B_N),
    ||g_j,sc||<=C_src sqrt(S_N).                      (4.5)

Thus, using S_N<=B_N/R_0², we have the uniform bound

    ||v_j||<=C_V sqrt(B_N),
    C_V=M_A(C_p+C_src/R_0).                          (4.6)

C_V is fixed BEFORE selecting R. This is a direct source bound in this small-interaction regime, not the nonuniform fixed-m conclusion of D2_005.

## 5. The exact isolated FULL-sphere reference coefficient

Define the comparison vector only as a full-system trial,

    v_0=D_N^(-1)g_plane,
    (v_0)_i=sqrt(b_i)exp(-ikR) S_ai^(-1)exp(-ia_i mu).

It does not contain the old scattered source or collective return. Those are paid in section 6. Let ell_N be the exact transfer functional

    ell_N(v)=exp(ikR)/(4pi) sum_i sqrt(b_i)/r_i
                             integral exp(ia_i mu)v_i,
    ||ell_N||<=C_ell sqrt(S_N), C_ell=C_p/(4pi).       (5.1)

The actual coefficient is t_N=ell_N(v_2). For t_0=ell_N(v_0), all centre phases cancel exactly and

    t_0=(1/(4pi))sum_i (b_i/r_i) J(a_i),
    J(a)=integral exp(ia mu) S_a^(-1)exp(-ia mu).

By antipodal parity of the FULL sphere inverse,

    J(a)=M_c(a)+M_s(a)=4pi+O(a).                     (5.2)

There is no conjugation in this bilinear identity: (c+i s) applied to S_a^(-1)(c-i s) has diagonal terms M_c+M_s and the two mixed terms vanish exactly. The estimate is uniform on the fixed cap; its proof uses the operator-norm derivative of the full S_a inverse, S0^(-1)1=1 and S0^(-1)mu=3mu. It is not a finite multipole approximation.

Since b_i/r_i=m/N and a_max<=2pi m,

    |t_0-m|<=C_t0 m².                               (5.3)

One explicit choice is C_t0=(1/2)sup_(0<=a<=bar_a)|J'(a)|, finite by the full operator derivative established above. Indeed |J(a)-4pi|<=a sup|J'| and a_max<=2pi m.

In particular this reference coefficient is m(1+O(m)) with uniform small-m constants, rather than an assumed physical choice of the actual charges.

## 6. Pay the difference between the reference and ACTUAL sources

The exact resolvent identity is

    v_2-v_0=A_2^(-1){g_2,sc-K_2,N v_0}.

Using the FULL inverse, ||v_0||<=kappa^(-1)C_p sqrt(B_N), and (5.1),

    |t_N-t_0|
      <=C_ell M_A{C_src S_N
                  +delta_N kappa^(-1)C_p sqrt(S_N B_N)}. (6.1)

The first term is the genuine complete old-source correction; it is not suppressed by calling the forcing a plane. By (3.2)-(3.4), (4.3), and (5.3), constants fixed at R_0 satisfy

    |t_N-m|/m
      <=C{m+L/N+[m(1+L)+m²+m/R_0]sqrt(L)}.           (6.2)

Fixed h and the displayed fixed background constants are included in C. With m=L^(-2), the right side is

    O(L^(-1/2))+O(L/N) ->0.                          (6.3)

In particular, after R has been fixed, a finite N threshold ensures |t_N-m|<=m/8. The estimate is uniform for all larger admissible N. This directly verifies the proposed m²(log N)^(3/2) collective correction, with the old-source term retained. No fixed-m constant is being extrapolated to m->0.

## 7. The complete paired output difference is o(m)

The exact two-background density identity remains

    v_1-v_2=A_1^(-1){g_1-g_2-(B_1-B_2)v_2}.

Every field in g_1-g_2 is evaluated in true common remote fluid. The previously fixed actual bounds give

    ||v_1-v_2||<=M_A{C_W sqrt(S_N)+C_12 S_N||v_2||}.

By the reconstructed full L² radiation bound and (4.6),

    ||Q_1(v_1-v_2)||/m
       <=C_Q M_A{ C_W sqrt(2L/(mNh))
              +2sqrt(2) C_12 C_V sqrt(m)L/sqrt(hN)}.  (7.1)

For m=L^(-2) this is

    <=C{L^(3/2)/sqrt(N)+1/sqrt(N)} ->0.              (7.2)

Consequently a finite larger N threshold makes this whole angular output <=m f/8. Its constants may depend on the actual pair and need not be small relative to f. N is allowed to depend on those constants and f. The uniform radiation estimate is used only in L²(S²), never in a stronger angular norm.

## 8. The nonvanishing-in-N radial error fixes the order R then N

The exact full auxiliary-response identity from D2_004 is

    (Q_1-Q_2)v_2=t_N F+E_N,
    ||E_N||<=C_ret sqrt(T_N)||v_2||.

It retains the actual radial phase exp(ia_i eta·d), both complete old scattering families and the original F. By (3.4) and (4.6),

    ||E_N||<=C_ret C_V m/R.                          (8.1)

At fixed R, this is O(m), not o(m). Ignoring it would invalidate the claimed relative result. Define C_Eout=C_ret C_V from the fixed constants in section 2 and (4.6), then choose

    R>=max{R_0, 8 C_Eout/f}.                          (8.2)

This choice precedes N and is finite because f>0. It gives ||E_N||<=m f/8 for every N meeting the subsequent geometry and inverse conditions. There is no circular dependence of C_Eout on this R: it was fixed using the uniform bounds valid on R>=R_0 and the fixed radius cap. The price can be very large when f is small.

## 9. Explicit existential order and actual finite contraction

First freeze the old backgrounds, k,d, f>0, the fixed cap, R_0, and all constants of section 2. Set M_A and C_V as in (4.4), (4.6). Choose a finite R satisfying (8.2).

Then choose a finite integer N large enough to satisfy ALL of:

    N>=max(2,R/h), L=log N>=1, m=L^(-2)<1;
    2m<=bar_beta and kappa^(-1)delta_N<=1/2;
    the explicit right side of (6.2) is <=1/8;
    the explicit right side of (7.1) is <=f/8.

Each condition holds eventually: m->0, delta_N->0, and the two last right sides tend to zero by (6.3), (7.2). These inequalities define an existential finite threshold in actual background constants. No computed value of it is asserted, and no scan is performed.

To avoid any ambiguity about the unnamed collected C in (6.2), its threshold condition can equivalently be replaced by the following sufficient inequality entirely in named constants:

    C_t0 m+C_ell M_A{2 C_src L/(Nh)
                     +2 delta_N kappa^(-1)C_p sqrt(L)}<=1/8.

This is (5.3)+(6.1), divided by m, with (3.2)-(3.4) inserted. It also tends to zero.

For the exact augmented physical fields,

    F_N=(1-t_N)F-Q_1(v_1-v_2)-E_N.

The three error terms relative to (1-m)F are bounded respectively by m f/8, m f/8 and m f/8. This proves (1.2)-(1.3). Exterior uniqueness identifies these fields with the exact coefficient-one-plane responses on EVERY old wall and EVERY new sphere, because the complete Green single-layer equations are solved, and only the scattered part is outgoing. There is no residual prescribed on a wall and no source installed independently of those equations.

## 10. Attack findings, noncommuting limits and scope

No false arrow remains in the proposed estimate after paying the uniform constants and requiring f>0. The vulnerabilities that had to be excluded were: using a fixed C/R background term instead of the radius-scaled return; dropping the old scattered RHS; assigning t=m without the full inverse comparison; calling the radial error o(m) at fixed R; or choosing R with a remainder constant that itself changed with R. Sections 2–9 pay each of these points.

The fixed-m theorem D2_005 is not contradicted. Here m_N log N->0 and t_N/m_N->1, whereas the earlier theorem fixes m>0 before letting N grow. Also F_N->F still holds here because m_N->0. The new fact is a positive, shrinking, rigorously controlled finite gain. The inverse is OLD; this may be an old-application/source-specific mechanism rather than any new method.

The geometry cost is explicit: sum b_i=m_N[R+h(N+1)/2] grows like hN/(2log²N), support extends to R+Nh+b_max, and b_min=m_N(R+h)/N tends to zero. All spheres are disconnected from the old material and are common to both test configurations. No cumulative controlled geometry, positive-thickness whole-CB attachment, bounded-support limit, protected distinct endpoint, or uniform small-residual correction constant is supplied. M retains the whole-CB connection and cumulative-cost task. Shared exposed sphere walls cannot be used unchanged as a distinct exact whole-CB same-data endpoint.

First unpaid physical arrow: transfer this finite detached complete-source contraction to a finite lawful, distinct whole-CB correction with its true added-wall and connection error bounded below the paid gain. This file does not claim that step, any iteration, or terminal CB/SC progress.

## 11. Scoped author theorem (last)

For any fixed lawful pair with nonzero original-plane residual F, there is a finite R chosen from the actual two-background forward/remainder bounds and ||F||, and then a finite integer threshold N_*, such that for every N>=N_* the SAME positive backward-ray spheres with b_i=(R+i pi/k)/(N log²N) give exact augmented physical fields satisfying

    ||F_N-(1-(log N)^(-2))F||_L²
         <=(3/8)(log N)^(-2)||F||.

The proof is sections 2–9. It uses the complete trace-space Neumann inverse, all sphere harmonics, both actual old-wall responses, the full L² radiation bound and the original unit plane. Its hypotheses and finite disconnected scope are sections 1 and 10. It is an AUTHOR-only finite contraction statement; independent review NOT_RUN, fresh NOT_SUBMITTED, formalization NOT_FORMALIZED. No original CB/SC theorem or endpoint is asserted.
