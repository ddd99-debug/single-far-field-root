# Statement: exact flat-correction range and parameter tests

Use frequency k=1, a<b the first two positive roots of j_1,
Psi(theta)=theta_x+i theta_y, t=theta_z, U_0=j_1(r)Psi,
kappa_R=j_1'(R), R=a,b, h_l=j_l+i y_l,
E_l=(2l+1)!! and Y_l=Psi P_l'(t), l>=1.

Let E be the globally smooth complex Helmholtz solutions on R^3,
with the C-infinity compact-open topology. Let O_a be the outgoing
Helmholtz solutions for r>a, smooth up to r=a. Let H be the
distribution-Herglotz subspace of E:
v(x)=<g(omega),exp(i x.omega)>, g in D'(S^2).
It is not restricted to finite measures. Shape functions f_a,f_b
are arbitrary real C-infinity sphere functions. Define

    L(v,s,f_a,f_b)_R=(v+s)(R theta)+kappa_R Psi f_R.

“Rapid” means faster decay than every negative power of l.
“Supergeometric” means sup_l T^l|c_l|<infinity for every T>0.

1. Coefficient criteria. In the +1 azimuthal sector, the regular
   field sum z_l j_l(r)Y_l is in E exactly when z_l/E_l is
   supergeometric; it is in H exactly when z_l is polynomially
   bounded. The outgoing field sum d_l h_l(r)Y_l is in O_a exactly
   when d_l h_l(a) is rapid. Norm factors
   ||Y_l||_2^2=4pi l(l+1)/(2l+1) change none of these classes.

2. Exact range with arbitrary real shape freedom. For any real
   rapid sequence q_l, l>=2, put
   Q_a=0 and Q_b=i sum_(l>=2)q_l Y_l. Then

       Q in L(E,O_a,real smooth shapes)
                           iff q_l is supergeometric;
       Q in L(H,O_a,real smooth shapes)
                           iff E_l b^(-l)q_l is polynomially bounded.

   These loads satisfy the full three-component degree-one trace
   resonance condition before any shape corrections.
   In particular q_l=eta^l, 0<eta<1, gives analytic
   resonance-compatible data outside the entire range.
   The choice q_l=(2b)^l/E_l gives entire-angular data in the
   entire range but outside the distribution-Herglotz range.
   Multiplying either load by exp(-1/epsilon^2), zero at epsilon=0,
   gives a smooth-flat boundary-valued family retaining the
   respective nonzero-parameter range property.

3. Failure of a continuous inverse family despite pointwise
   finite-Herglotz range. Fix 0<eta<1 and a real smooth bump rho
   supported in [-1,1] with rho(0)=1. Set t_n=2^(-n),
   delta_n=t_n/8 and L_n=n^2, n>=2. For t>0 put

       Q_a(t)=0,
       Q_b(t)=i sum_(n>=2)rho((t-t_n)/delta_n)eta^(L_n)Y_(L_n),

   and put Q(t)=0 for t<=0. This is C-infinity and flat at zero
   in C-infinity(S^2)^2, with zero degree-one projections.
   Every value has a preimage with a finite-harmonic smooth
   Herglotz density. Nevertheless there is no family of preimages
   for which v(t) is continuous at zero in E and s(t,a .) is
   continuous at zero in L^2. The real shape functions may be
   arbitrary and need not be continuous. In fact the proof
   excludes even boundedness of these two field norms along
   the specified t_n, using one fixed radius r>b/eta.

4. An exact nonlinear positive test in a restricted auxiliary
   incident sector. For real e sufficiently small let

       V_e=Psi[j_1(r)+3e t j_2(r)].

   This has a finite-harmonic smooth Herglotz density.
   There are real analytic functions g_R(e,t), R=a,b, defined
   on a neighborhood of e=0, -1<=t<=1, such that

       V_e((R+g_R(e,t))theta)=0 on the whole sphere,
       g_R(e,t)=3et-18e^2 t^2/R+O(e^3)

   in every fixed sphere derivative norm.
   The associated radial obstacles D_a(e),D_b(e) are positive,
   strictly nested, distinct bounded one-sided real analytic
   deformed balls with connected individual exteriors.
   Their physical scattered fields for the common incident V_e
   are both zero, and hence their full complex far fields agree
   exactly and are zero.

   The approximate graphs R+3et have actual boundary defects
   (18kappa_R/R)e^2 t^2 Psi+O(e^3), nonzero for small e!=0.
   Taking e=exp(-1/epsilon^2), zero at epsilon=0, the real
   graph corrections g_R(e,t)-3et are C-infinity-flat and remove
   those nonzero flat defects exactly.

Scope. Items 1–3 concern a fixed base linearization and deliberately
chosen loads. They assert no range classification for a nonlinear
moving-boundary map, and do not identify these loads with the
specific flat residual of any canonical/Borel assembly. Item 4
has a different variable auxiliary illumination; its first
epsilon derivative is zero, not p-U_0, and every V_e vanishes
on the real z axis, unlike a coefficient-one plane wave.
None of these assertions settles the original fixed-plane
obstacle uniqueness/exact-pair alternative or a continuation
of the prescribed plane tangent to that plane.

PROOF.md supplies the complete proof, including the all-degree
radial resonance argument and the outgoing/entire convergence
claims. No old verification verdict or numerical cutoff is
a mathematical premise.

