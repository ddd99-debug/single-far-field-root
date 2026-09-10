# M104: failure of the selected actual quadratic QTAIL

AUTHOR CANDIDATE for a new complete independent audit. The original M102 verdict is preserved as wrong / 0 critical / 1 gap. The attached exact original example and new G1 proof supply additional evidence; no past verdict is changed or used as a theorem premise.

## Defined actual solution

Use the dimensionless radial coordinate r=k|x| for the same fixed physical k>0; the radial equation then has unit wavenumber. Let a<b be the first two positive zeros of spherical j1, alpha=a/b, c=alpha^2, A_r=j1'(r), and h_l=j_l+i y_l. Use

    j_l(r)=r^l sum_(v>=0)(-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0(r)=-cos(r)/r, y_1(r)=-cos(r)/r^2-sin(r)/r,
    y_(l+1)(r)=(2l+1)y_l(r)/r-y_(l-1)(r).

The chosen auxiliary seed and incidence path are U_seed=j1(r)chi and I_eps=(1-eps)U_seed+eps exp(irt), where t=cos(theta), rho=sqrt(1-t^2), chi=rho exp(i phi). Thus the first incident derivative is exp(irt)-U_seed and the second is zero. This auxiliary path is not the original physical fixed-plane-wave inverse problem.

For j>=0 define

    q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
    d_j=conj(q_(j+2))-conj(q_j), kappa_j=j(j-1)/[2(2j+1)],
    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    G_j=(-i)^j[j_j(b)-conj(q_j)j_j(a)]/2,
    f_j=(G_j-G_(j+2))/d_j.

Let x_0=x_1=0 and let x be the actual bounded solution, for l>=2, of

    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                                   =f_(l-2)-f_l.

Existence and uniqueness, every required divisor and factorial regularity of this unchanged solution are PART OF the candidate. They are to be proved from the full analytic argument and the exact current mode02 finite certificate, not from an old acceptance or from choosing a convenient finite head.

Set X_l(r)=h_l(r)x_l/h_l(a) and define scattering coefficients c_j^sc by

    conj(c_j^sc)={-j(j-1)x_j+2(2j+1)sum_(l>=j+2, parity)x_l
                     -(2j+1)(-i)^j j_j(a)}/conj(h_j(a)).

Let P_l be the Legendre polynomial with P_l(1)=1, and put

    u(r,t)=exp(irt)+sum_(j>=0)c_j^sc h_j(r)P_j(t),
    E_r(t)=sum_(l>=2)X_l(r)P_l''(t),
    v(r,t)=(1-t^2)E_r(t), F=u+v exp(2i phi).

The actual first derivative is F-U_seed. The full series and required derivatives converge normally on compact annuli; both wall equations are recovered, including low degrees. At either wall u=v*=rho^2 E_r*, where star conjugates Taylor coefficients.

## Literal scalar second-derivative condition

For real boundary heights in the eps^2/2 convention, the m=1 imaginary trace required of a common outgoing second derivative is

    g_r(t)=2 Im(u v_r+v u_r)/(A_r rho), r=a,b,
    g_r(t)/rho=sum_(l>=1)g_(r,l)P_l'(t).

Radial differentiation precedes restriction. The removable polar expressions and smoothness are part of the proof. Equivalently, with B_r=v_r-(u_r)*,

    g_r/rho=(E_r* B_r-E_r B_r*)/(i A_r).

Define for l>=2

    Q_l=y_l(b)/y_l(a),
    dgamma_l=g_(b,l)-Q_l g_(a,l),
    s_l=dgamma_l/[j_l(b)-Q_l j_l(a)].

Every displayed low divisor is nonzero as proved in the candidate. Degree l=1 is separately resonant and compatible by the flux identity; it does not alter the following tail condition:

    QTAIL: for EVERY integer N>=0,
           sum_(l>=2)(1+l)^N |s_l h_l(a)| < infinity.

These are the fixed actual coefficients. The notation s_l here is the imaginary outgoing scalar coefficient and is different from the difference Q_(l+2)-Q_l used in the native explicit-source formulas.

## Claimed complete obstruction

The candidate claims that QTAIL is FALSE for these selected actual coefficients. Consequently the projected smooth common outgoing m=1 second derivative required by this particular first variation and affine incidence path does not exist. This is not an exclusion of every first variation, every smooth branch, QTAIL4, or the original physical inverse-obstacle alternatives.

The complete auxiliary analytic conclusions proving this claim are also targets. Let S_l(w)=i^(-l)P_l(iw) and let the full spectral operator Q satisfy Q(S_l')=Q_l S_l' for all l>=1. Define the actual even entire source

    Psi_act(w)=sum_(l odd>=1)i^(l-1)dgamma_l S_l'(w).

Here g_(r,1) and dgamma_1 are defined by the preceding trace expansion and the same Q_1; the low finite polynomial is retained. The complete product definition, first-radiation Psi_1 and all fixed cutoffs are given in the unmodified original SOURCE_DEFINITION and reconstructed in the attached composition. The candidate asserts the exact identity

    Psi_act=Psi_1+M_7+H_3,
    |[w^n]H_3| <= C K^n/(n!)^3,
    n!|[w^n]M_7| <= C b^n(n+1)^D exp(K n^(1/7)) for all n.

The constants are finite and may depend on this fixed actual solution. The envelope is not a free-source assumption: its validity for the displayed actual x is part of the complete proof. All radiation-head poles and every whole-Q term are included.

With tau=b^3/4, delta=iy, y>0, lambda=sqrt(-tau/delta) in the right half-plane, and

    h=pi a^4/[b^5(1-c)^2]>0,
    kappa=2[-1/A_b+alpha^(-3)/A_a]/(1-c)<0,

the complete original B17 theorem, with the explicit E1–E7 repairs, asserts

    B Psi_1(b+iy)=h kappa/(2sqrt(pi)) delta^(-2)lambda^(7/2)
                      exp(2lambda)(1+O(sqrt(y))), y down to zero,
    B f(zeta)=sum_(n>=0)n![w^n]f(w) zeta^(-n-1), |zeta|>b.

This lower is for the WHOLE explicit source Psi_1, not its smaller model M1. The identity above and the full error bounds give B Psi_act/B Psi_1 -> 1 on this same exterior path. In particular Psi_act has exponential type exactly b and factorial-coefficient limsup b, realized along even Taylor degrees. The composition's central-source counterpart has the same type after its complete uncarried factorial-cubed overflow is accounted for.

On the other hand QTAIL would imply the complete necessary growth bound

    limsup_(R->infinity) log max_(|w|=R)|Psi_act(w)|/sqrt(R)
                                                       <=sqrt(2ab),

and hence exponential type zero. The contradiction proves the stated actual QTAIL failure, if every attached proof and computational dependency withstands the new audit. This last phrase describes the candidate's verification status, not a retained unproved mathematical hypothesis in the claimed theorem.

## Retained original assertions and operative repairs

All original K1–K17, T1–T5 and B1–B19 claims and their needed definitions remain in the new audit. The original native ADVERSE item 12 false boundedness wording is not asserted here as true; it is preserved and explicitly replaced by E6's complete fixed-pole absorption argument. The E1–E7 domain-precision revision and original wording remain visible.

The original Section 7 example claims also remain. For the EXACT original k(s)=exp(-1/s-1/(1-s)) on (0,1), mu_n=integral_0^1 exp(-ns)k(s)ds and rho_n=(-1)^n mu_n, the new G1 evidence asserts: flat C-infinity but nonanalytic k; superalgebraic mu_n; the original n^(-1/2)exp(-3sqrt(n)-2) lower for n>=16 and a separately proved literal exp(-3sqrt(n)) lower for n>=256; ordinary generating-function nonextendability at 1 for mu and at -1 for rho; and the precise positive-real Mellin/analytic-germ exclusions. The complete original example and new proof are supplied, not merely their hashes or a different sequence.

The exact new audit boundary and every source-role restriction are in FRESH_SCOPE.md. No historical verdict, decoder success, finite diagnostic, model identity claim or optional unrelated theorem is a premise. The original physical problem remains UNRESOLVED.
