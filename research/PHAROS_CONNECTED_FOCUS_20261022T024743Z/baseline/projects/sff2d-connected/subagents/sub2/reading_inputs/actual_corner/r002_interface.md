# Lane I: independent reconstruction of the three R002 interfaces

RH_MODE=RETHLAS_ONLY. Role I is an author/interface checker, not the final independent nonauthor auditor. This file reconstructs claims from the R002 packet and does not inherit their status. It does not prove CB2D, N2, or X2.

## Scope and dependencies

Use the original k>0, d in S1, exactly p(x)=exp(ik d·x), original smooth Jordan materials, actual U=p+s, and only s outgoing. Strict nesting means cl(D_-) is contained in D_+; A=D_+\cl(D_-) is a connected bounded smooth annulus. The inner normal nu_- points into A, whereas the annular outward normal is -nu_- there. On Gamma_+ the annular outward normal is nu_+.

Elementary analytic ingredients: smooth-boundary elliptic regularity, the trace characterization of H1_0 on a smooth bounded domain, distributional integration by parts, interior analyticity/unique continuation of constant-coefficient Helmholtz solutions, the analytic implicit-function theorem, and Bessel identities explicitly derived below. Interior analyticity can be obtained by applying harmonic analyticity to exp(kt)u(x), since (Delta_x+partial_t^2)(exp(kt)u)=0.

No claim of inner-wall analyticity is made.

## I. A smooth zero curve in the true interior is analytic

### Statement

Let U be a nonzero complex solution of (Delta+k²)U=0 on a connected open set G. Let Gamma be a smooth embedded regular curve contained in G and satisfying U|Gamma=0. Then Gamma is locally an analytic embedded curve, including points where grad U=0.

### Proof

Fix x0 on Gamma. At least one real projection h=Re(exp(-i beta)U) has a nonzero analytic germ at x0; otherwise the whole U germ is zero and interior continuation contradicts U nonzero. Since h(x0)=0, write its convergent Taylor series as sum from j=m to infinity of P_j, with P_m nonzero and m>=1. Comparing the lowest degree in Delta h+k²h=0 gives Delta P_m=0. Thus in two dimensions

    P_m(r cos theta,r sin theta)=r^m(A cos(m theta)+B sin(m theta)),

where A,B are real and not both zero. Every angular zero of P_m on the unit circle is simple.

The signed-radius step requires both halves of the smooth curve. Choose a smooth regular parametrization gamma(s), gamma(0)=x0. The function v(s)=(gamma(s)-x0)/s extends smoothly by v(0)=gamma'(0). Put a(s)=|v(s)|>0 and t=s a(s). This is a smooth local change of parameter with t'(0)=|gamma'(0)|>0. Then

    gamma(s(t))=x0+t omega(t),   |omega(t)|=1,

and omega(t) is smooth on both signs of t, with the SAME limit omega(0)=gamma'(0)/|gamma'(0)|. Choose a smooth local angle theta(t) of omega(t). This is why the unsigned distance |gamma(s)-x0| must not be used.

The function

    Q(t,theta)=sum_{j=m}^\infty t^(j-m)P_j(cos theta,sin theta)

is real analytic near (0,theta0). It agrees with t^(-m)h(x0+t(cos theta,sin theta)) for t!=0. The vanishing of h along gamma gives Q(0,theta0)=0, and the simple angular zero gives partial_theta Q(0,theta0)!=0. The analytic implicit-function theorem gives a unique analytic Theta(t) close to theta0 with Q(t,Theta(t))=0. Smooth theta(t) lies in that uniqueness neighborhood, so theta(t)=Theta(t). Hence t -> x0+t(cos Theta(t),sin Theta(t)) is an analytic parametrization of Gamma with nonzero derivative at t=0.

For an actual scattering field, U is nonzero because p has modulus one and s decays at infinity. Apply the argument to a hypothetical complete Gamma_+ contained in G_-. It does not apply to Gamma_-: no full analytic neighborhood across that original wall has been proved.

### First unsupported downstream implication

“Gamma_+ analytic” does not imply “Gamma_- analytic,” a globally univalent Schwarz function, or a radial deck loop accessible from the zero curve.

## II. The full annular-kernel source equivalence

### Weak regularity and traces

Let E_k(A) consist of every complex phi in H1_0(A) satisfying

    integral_A grad phi·grad conjugate(eta) = k² integral_A phi conjugate(eta)

for all eta in H1_0(A). No spectral eigenspace is removed.

For completeness, the regularity mechanism is as follows. Flatten a smooth boundary patch by a smooth diffeomorphism. The equation becomes a uniformly elliptic divergence-form equation with smooth coefficients and zero flat-boundary trace. Testing its tangential difference quotients against the corresponding cut-off difference quotients bounds tangential second derivatives in L2; the PDE, whose pure normal coefficient is bounded away from zero, supplies the remaining second normal derivative. The resulting local estimate has the form

    ||phi||_{H2(V)} <= C(||k²phi||_{L2(W)}+||phi||_{H1(W)}),

for nested boundary patches V compactly contained in W. Differentiating tangentially, repeating the same estimate, and solving the PDE for each highest pure normal derivative gives the induction H^r -> H^(r+1), with smooth coefficients contributing only lower-order terms. Interior estimates supply the complementary patches. A finite smooth cover and Sobolev embedding give phi in C∞(cl A). This argument is regularity of a given weak solution and never inverts Delta+k² at a resonant k.

Before regularity, the weak annular conormal derivative is defined in H^(-1/2) by

    <partial_nA phi, f> =
      integral_A (grad phi·grad conjugate(v)-k²phi conjugate(v)),

where v has boundary trace f; independence of the extension follows from the weak equation. After regularity this is the classical normal derivative. Therefore T_-phi=partial_nu- phi is well defined and smooth, with T_-=-partial_nA on Gamma_-.

### Smooth-wall Cauchy uniqueness without analytic-wall assumptions

If w solves Helmholtz on the A side of a smooth patch, with both zero Dirichlet and zero conormal trace there, extend w by zero across that patch. The zero Dirichlet trace makes the extension H1 locally. Integration by parts against compactly supported tests has no wall term because the conormal trace is zero, so the extension solves Helmholtz distributionally across the patch. Interior regularity and harmonic-lift analyticity make it analytic. It vanishes on the open other side, hence near the patch; connected interior continuation then gives w=0 on all of A.

This proof requires no analytic Gamma_- and applies to the weak formulation as well.

### Equivalence and injectivity

With q_-=partial_nu- U_- the actual source,

    U_-|Gamma_+=0   iff   q_- belongs to T_-(E_k(A)).

Forward: the actual smooth U_- restricted to A has zero trace on both components, hence belongs to H1_0(A), solves Helmholtz, and its T_- trace is q_-.

Reverse: choose any phi in the FULL E_k(A) with T_-phi=q_-. The difference w=U_-|A-phi has zero Dirichlet and nu_- derivative on Gamma_-. The preceding Cauchy argument gives w=0 in connected A, and therefore U_-|Gamma_+=0. Restricting U_- to G_+ preserves the original p and outgoing s, so exterior uniqueness identifies it with U_+ and gives the original far field equality.

If T_-phi=0, the same proof gives phi=0; thus T_- is injective on the entire kernel. This injectivity does not imply q_- is outside its image.

### First unsupported downstream implication

The source equivalence provides no exclusion of the actual q_- from the full resonant trace image.

## III. Every-index physical-circle source sequence

### Conventions and identities

Take x=o+r(cos theta,sin theta), d=(cos alpha,sin alpha), and Fourier coefficients f_m=(2pi)^(-1)integral_0^(2pi)f(theta)exp(-im theta)dtheta for every m in Z. Put A_o=exp(ik d·o). The generating series for J gives

    p_m(r)=A_o i^m exp(-im alpha)J_m(kr).

For all n>=0, J_-n=(-1)^n J_n, Y_-n=(-1)^nY_n, and H_-n^(1)=(-1)^nH_n^(1). These follow from the Bessel series/order limits; they ensure the expansion and outgoing multiplier also apply to negative modes. For x>0, J_m,Y_m are real and

    J_m Y_m'-J_m'Y_m=2/(pi x).

One can derive the x^(-1) dependence from the Bessel ODE by Abel's identity. For m>=1 its constant follows from J_m~x^m/(2^m m!) and Y_m~-2^m(m-1)!/(pi x^m); for m=0 use J_0~1 and Y_0~(2/pi)log x. The negative-order identities preserve the Wronskian because (-1)^(2n)=1. Therefore

    J_m H_m'-J_m'H_m=2i/(pi x),             all m in Z.

The same nonzero Wronskian excludes a common zero of J_m and Y_m; hence H_m^(1)(x) is nonzero on x>0. The full outgoing DtN multiplier is k H_m'(kR)/H_m(kR), including m=0 and all negative m.

### Calculation

Writing a_m=A_o i^m exp(-im alpha), directly obtain

    b_m=[(partial_r-Lambda_out)p]_m
       =a_m k(J_m'(kR)-H_m'(kR)J_m(kR)/H_m(kR))
       =-2i A_o i^m exp(-im alpha)/(pi R H_m^(1)(kR)).

No average mode is dropped. Multiplying through by H_m gives

    H_(m+1)b_(m+1)=i exp(-i alpha) H_m b_m,  all m in Z.

In particular the step m=-1 to m=0 is included.

### What the recurrence fixes

For fixed alpha,k,R, let c_m=H_m b_m and lambda=i exp(-i alpha). The two-sided recurrence c_(m+1)=lambda c_m has precisely the solutions c_m=C lambda^m for arbitrary C in C, including C=0. Thus the recurrence fixes the entire relative mode sequence, but neither its absolute amplitude nor its global complex phase. The original unit plane wave requires the additional scalar condition

    c_0=H_0 b_0=-2i exp(ik d·o)/(pi R).

The scalar modulus 2/(pi R) alone leaves a global phase undetermined; declaring a real positive unit amplitude at the physical origin fixes that phase, with the known center translation A_o. Deleting b_0 removes the clean scalar normalization anchor. On fields in the exterior of the circle, b only fixes the incident equivalence class modulo an arbitrary outgoing homogeneous field; with the stated p and outgoing decomposition this ambiguity is already accounted for.

### Primary source check, not a theorem import

DLMF 10.4.E1-E2 supplies the negative-integer identities; 10.5.E2-E3 supplies the Wronskians; 10.12.E1 supplies the generating series. Their relevant formulae and derivations have been checked above. Sources: https://dlmf.nist.gov/10.4 ; https://dlmf.nist.gov/10.5 ; https://dlmf.nist.gov/10.12 . Search returns are preserved in logs/web_0001.json and web_0002.json. Native theorem search did not return an applicable stronger source theorem.

## Reproducibility and limitations

Repeat the signed-radius construction, weak zero extension, and Wronskian computation above. No numerical computation, new incident direction, direction derivative, hidden-fluid identification, finite mode truncation, or spectral simplification is involved. These three interfaces pass this author-side reconstruction; final nonauthor acceptance remains separate. The original uniqueness target remains open.

