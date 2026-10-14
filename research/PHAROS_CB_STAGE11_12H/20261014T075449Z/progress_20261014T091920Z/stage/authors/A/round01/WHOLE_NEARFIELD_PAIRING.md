# The remaining primitive as an actual two-wall near-field pairing

Stage11r2, author A, controlled round01. 2026-10-14.
Execution backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit is authorized.
This is one whole source-comparison manuscript. It proves no uniqueness
exclusion and creates no accepted fact.

## 1. Original problem, accepted entrance, and what is being compared

Fix the original arbitrary k>0 and d in S^2 and the coefficient-one plane
p(x)=exp(ik d.x). For i=1,2 let D_i be the original nonempty bounded
obstacle with path-connected material, connected complete compact
embedded one-sided smooth boundary Gamma_i, and connected own exterior
G_i=R^3 minus closure(D_i). Let U_i=p+s_i solve (Delta+k^2)U_i=0 in
G_i and U_i=0 on the whole Gamma_i, with outgoing s_i. Use FF4,
s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).
The hypothetical pair has F_1=F_2=F. Its fields are identified only on
the unbounded component E of G_1 intersect G_2.

Assume the exact exposed orthogonal closed-curve, nowhere-zero-twist,
D0 layer of accepted facts ca96da6a801f83a9 and aa913544e84338bb.
Write s modulo L for arclength, T=gamma'=nu_1 cross nu_2,
e_1=nu_2, e_2=nu_1, and

    T'=x e_1+y e_2,
    e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

Here nu_i points from material into its own fluid. The smooth real
functions are periodic, and tau never vanishes. In the original tube
Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), the complete original wall graphs are

    wall 1: (X,Y)=(t,f_1(s,t)),
    wall 2: (X,Y)=(-f_2(s,t),t),  f_i=O(t^2).

Let f_(i,j)=[t^j]f_i, including factorials; set a=f_(1,2), e=f_(2,2),
b=f_(1,3), f=f_(2,3), delta=b+f, u=delta/tau,
psi(s)=int_0^s u, w=exp(2psi), rho_j=w^j/tau, and

    h_j=sqrt(|tau(0)|/|tau(s)|) exp(-(j+1)psi(s)).

D0 includes psi(L)=0 and the two full first-period conditions specified
by ca96. That accepted fact already excludes the whole P-nonzero branch.
Only P identically zero is considered here. No polynomial root counting
or further high-coefficient cancellation is claimed as new work.

The accepted actual-phase entrance permits ONE constant unit complex
rotation exp(-i phi) of the actual fields such that their real parts
have first transverse order n and their imaginary parts have order m,
where n<m are positive even integers. Their amplitudes are respectively
alpha h_n and beta h_m, alpha>0, beta real and nonzero. Every later
coefficient and every actual free constant remains. Define

    N=n+m, sigma_j=(-1)^(j/2), lambda=-sigma_n sigma_m in {1,-1},
    q_i=partial_(nu_i)U_i,
    a_i=Re(exp(-i phi)q_i), b_i=Im(exp(-i phi)q_i).

The letter a_i is a phase of a physical density, whereas a without an
index is the quadratic coefficient of wall 1.

Section 2 checks the exact MAIN26 primitive expression, with all other
source coefficients retained. Sections 3--7 give a new ACTUAL-source
representation of that expression through the real Helmholtz kernel.
Section 8 computes the complete source-matching cost. Section 9 compares
it with the accepted full signed current. No sign is asserted for the
new source pairing.

## 2. Independent audit of the complete primitive substitution

All geometric functions in this section have the accepted definitions
of ca96da6a801f83a9, restated in Appendix A. Put

    A_j=tau partial_s+2j delta,  I_R=wJ,
    A_1 I=f_(1,5)-f_(2,5)+B, A_1 J=R,
    I_R'=rho_1 R.

These are the actual based periodic primitives; I_R(0)=I_R(L)=0.
The two P-zero scalar source equations are

    int rho_2 Q5=0, Q5=Vstar S5+4L5, S5=f_(1,5)+f_(2,5),
    int rho_2 Q7=0, Q7=S7+B6, S7=f_(1,7)+f_(2,7).

Here L5=H00-Hc R-2I*R, where I*R is the ordinary product of I and R.
The scalar H00 is defined by the complete
accepted four-row residue prescription, not an omitted error.

Define the ACTUAL periodic functions

    J5(s)=int_0^s rho_2 Q5,
    T7(s)=int_0^s rho_2 Q7.

Both vanish at 0 and L. Let R2=Res_(z=-3)E_z^(2),
K=-2 T_2 R2, where T_j g=w^(-j) int_0^s rho_j g.
The complete source formulas reconstructed in Appendix A are

    C1=(2/3) int rho_3 [Ps S5+K B-H3-2I R2],
    Ps=Ps0-(3/4)Vstar J,
    C9=C9low-(3/2)int rho_3 Vstar D7-12int rho_3 J S7,
    D7=f_(1,7)-f_(2,7),
    C0=C0low+6int rho_3[e f_(1,8)+a f_(2,8)]
                       +int rho_3[f_(1,9)-f_(2,9)].             (2.1)

The definitions of H3, Ps0, C9low, C0low and B6 are complete finite
coefficient extractions, given in Appendix A. In particular lower
source terms are never allowed to disappear under the label "low".

For an arbitrary smooth periodic real eta, integration by parts gives

    int rho_2 eta Q5=-int eta' J5.                              (2.2)

A nonconstant eta does not preserve the zero scalar equation without
this derivative cost. The corresponding formula for Q7 is
int rho_2 eta Q7=-int eta' T7.

Apply (2.2) with eta=I_R. Since rho_3 J=rho_2 I_R,

    int rho_3 Vstar J S5
       =-int rho_1 R J5-4int rho_2 I_R L5.

Therefore the FULL first two coefficients in (2.1) become

    C1=(2/3)int rho_3[Ps0 S5+K B-H3-2I R2]
                        +(1/2)int rho_1 R J5+2int rho_2 I_R L5,
    C9=C9low-(3/2)int rho_3 Vstar D7
                        +12int rho_1 R T7+12int rho_3 J B6.     (2.3)

There is no division by Vstar. Its zero set is unrestricted.

Put z_j=(j+4)^2 and

    D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1),
    J_nm=(D9/2)J5+12D1 T7,
    p_nm=int_0^L rho_1 R J_nm.                                 (2.4)

The precise full source identity is

    D9 C1+D1 C9 = R_nm+p_nm,                                   (2.5)

where

    R_nm=(2D9/3)int rho_3[Ps0 S5+K B-H3-2I R2]
            +2D9 int rho_2 I_R L5
            +D1[C9low-(3/2)int rho_3 Vstar D7
                                  +12int rho_3 J B6].          (2.6)

These are exactly the factors and signs in MAIN26(26.8). One additional
useful form, with every multiplier derivative paid, is

    p_nm=-int I_R rho_2[(D9/2)Q5+12D1 Q7]
        =(1/2)int [I_R' J_nm-I_R J_nm'].                       (2.7)

Thus p_nm is a skew primitive pairing, not a square.

The A07 assertion that the WHOLE third period is
C0+C9/((z+1)(z+7))+C1/((z+3)(z+5)) has no native acceptance.
Conditional on that full assertion, the two actual origins require

    R_nm+p_nm=0,  D9 C0-8C9=0.                                (2.8)

The second equation retains the eighth- and ninth-wall terms in (2.1).
The case C0=C1=C9=0 is retained in (2.8).
Our actual-source representation of p_nm below does not require the
unaccepted rational collapse: it applies to the defined actual
geometric primitives and to the accepted actual phase entrance.

## 3. A complete original-source test and its asserted limit

Choose chi in C_c^infinity((-1,1);R), even, nonnegative, equal to one
near zero, and not identically zero. Put

    M_j=int_R chi(t)t^j dt>0  for every positive even j.

Fix a sufficiently small tubular radius epsilon_0. For 0<epsilon<epsilon_0,
define the ambient smooth cutoff

    chi_epsilon(Phi(s,X,Y))
            =chi(sqrt(X^2+Y^2)/epsilon),

and set it to zero outside the tube. It is smooth at X=Y=0 because chi
is constant there. Let s_x denote the tube coordinate on its support.

For two real smooth periodic MATHEMATICAL test functions A,B define

    B_epsilon(A,B)=sum_(i,l=1)^2 eps_i eta_l
       int_Gamma_i int_Gamma_l chi_epsilon(x)chi_epsilon(y)
          [A(s_x)B(s_y)-B(s_x)A(s_y)]
          G_R(x-y) a_i(x)b_l(y) dS_y dS_x,                     (3.1)

where eps=(1,-1), eta=(1,-lambda) are scalar sign arrays, and

    G_R(z)=cos(k|z|)/(4pi|z|), z!=0.

The integrals in (3.1) are over BOTH complete original walls. Their
multipliers are zero on the complements. The kernels are locally
integrable on equal walls and on the two transverse walls; no finite
part is needed at any fixed positive epsilon. No wall or density is
perturbed. In particular lambda=-1 uses b_1+b_2 as its imaginary source,
and that sum source is not assumed nonradiating.

The author result proved below is the full asymptotic

    B_epsilon(A,B)
      =alpha beta n m M_n M_m epsilon^(N+2) log(epsilon_0/epsilon)
           * (sigma_n/pi) int_0^L h_n h_m tau(A B'-B A') ds
        +O(epsilon^(N+2)).                                   (3.2)

The O constant depends on the FIXED complete original fields, geometry,
A,B and chi; no uniform geometric estimate or convergence of a formal
tower is claimed.

Since h_n,h_m are positive and tau is nowhere zero, the function

    c(s)=[h_n(s)h_m(s)|tau(s)|]^(-1/2)

is smooth periodic. Choose

    A=c I_R, B=c J_nm.

The derivatives of c cancel in A B'-B A'; this cancellation is explicit,
not an instruction to leave them undifferentiated. Because I_R,J_nm
are periodic,

    int h_n h_m tau(A B'-B A')
       =sign(tau)int(I_R J_nm'-J_nm I_R')
       =-2 sign(tau)p_nm.

Consequently

    lim_(epsilon->0) B_epsilon(c I_R,c J_nm)
                    /[epsilon^(N+2)log(epsilon_0/epsilon)]
       =-2 alpha beta n m M_n M_m sigma_n sign(tau) p_nm/pi.   (3.3)

This is a concrete comparison with the SAME actual source. It does not
identify p_nm with -k^2 Fgap, and it gives no sign for p_nm.

## 4. The full first source moments on both original walls

Accepted ca96da6a801f83a9 supplies the actual one-sided normal expansions.
For a real phase of origin j and leading amplitude H h_j, they are

    q_1[j]=H j h_j t^(j-1)
                    {1+[x/2-(j+1)e]t}+O(t^(j+1)),
    q_2[j]=-H j sigma_j h_j t^(j-1)
                    {1+[y/2+(j+1)a]t}+O(t^(j+1)).            (4.1)

Here H=alpha,j=n for a_i, and H=beta,j=m for b_i. All remainders
and the finite derivatives used below are uniform on the closed curve.
Their smooth finite Taylor expansions, rather than an infinite series,
are used. The signed graph parameter is kept on both sides of each wall.

The surface measures and positions to the needed order are

    dS_1=(1-xt+O(t^2)) ds dt,
    dS_2=(1-yt+O(t^2)) ds dt,
    X_1(s,t)=gamma(s)+t e_1(s)+O(t^2),
    X_2(s,t)=gamma(s)+t e_2(s)+O(t^2).                         (4.2)

The radial cutoff on either wall has
r=|t|(1+O(t^2)). Its first correction is even in t to order t^2.
For a smooth ambient test F, multiplication of (4.1)--(4.2) gives
the leading nonzero transverse moment

    int chi_epsilon q_1[j] F(X_1) dS_1/ds
      =H j M_j epsilon^(j+1) h_j
             {[-x/2-(j+1)e]F+e_1.grad F}_{gamma(s)}
          +higher moments,

    int chi_epsilon q_2[j] F(X_2) dS_2/ds
      =-H j sigma_j M_j epsilon^(j+1) h_j
             {[-y/2+(j+1)a]F+e_2.grad F}_{gamma(s)}
          +higher moments.                                 (4.3)

The apparently lower moment is zero because t^(j-1) is odd.
The next order epsilon^(j+2) is also zero: every corresponding
integrand is an odd power of t times the even leading cutoff.
The first nonconstant odd part of the radial cutoff contributes at
order epsilon^(j+3). Thus the remainder in (4.3) is bounded by a
constant times epsilon^(j+3) times derivatives of F through order three,
with the usual integral Taylor remainder on the support.

For a sign mu in {1,-1}, the measure q_1[j]-mu q_2[j] therefore has
line moments described by the scalar and vector

    c_j^mu=-x/2-(j+1)e+mu sigma_j[-y/2+(j+1)a],
    v_j^mu=e_1+mu sigma_j e_2,                               (4.4)

and the test action
H j M_j epsilon^(j+1) h_j(c_j^mu F+v_j^mu.grad F).

These formulas retain the complete first odd forced response and
surface Jacobian. The scalars c_j^mu will contribute to the finite
O(epsilon^(N+2)) part. They do not contribute to the logarithm, for
the geometric reason shown next; they have not been set to zero.

For the two measures in (3.1), set

    v=e_1+sigma_n e_2, z=e_1-sigma_n e_2.

Then v=v_n^1, z=v_m^lambda and

    v.z=0,  v.z'=2sigma_n tau,  v'.z=-2sigma_n tau.             (4.5)

These identities hold for every pair of positive even n<m with the
specified lambda. No condition on Vstar or on u is needed.

## 5. Near-diagonal kernel and the precise logarithmic coefficient

Write K(s,t) for the line kernel after the first moments (4.3) are
inserted, with the numerical factor alpha beta n m M_n M_m omitted:

    K(s,t)=h_n(s)h_m(t)
       (c_n^1(s)+v(s).grad_x)
       (c_m^lambda(t)+z(t).grad_y)G_R(x-y)
                  |_(x=gamma(s),y=gamma(t)).                  (5.1)

All coefficients and derivatives in this formula are displayed.
For t=s+h, write rho=gamma(s)-gamma(s+h). The following expansions
are uniform in s for 0<|h|<h_0:

    rho=-hT-(h^2/2)T'+O(h^3), |rho|=|h|(1+O(h^2)),
    v(s).rho=O(h^2), z(s+h).rho=O(h^2),
    v(s).z(s+h)=2sigma_n tau(s)h+O(h^2).                    (5.2)

The singular part of G_R is 1/(4pi|rho|). Its mixed Hessian is

    grad_x grad_y [1/(4pi|rho|)]
       =Id/(4pi|rho|^3)-3 rho tensor rho/(4pi|rho|^5).         (5.3)

The difference G_R-1/(4pi|rho|) is O(|rho|); its first derivatives
are bounded and its second derivatives are O(1/|rho|).
The scalar-scalar term of (5.1) is O(1/|h|).
Each scalar-normal-derivative term is O(1/|h|), since its numerator
has the O(h^2) normal contraction in (5.2).
The second term of (5.3) is O(1/|h|) for the same reason.
By (4.5), the first term of (5.3) is the only term of order |h|^-2:

    K(s,s+h)=h_n(s)h_m(s) sigma_n tau(s)/(2pi)
                                * h/|h|^3+O(1/|h|).          (5.4)

The leading |h|^-3 coefficient is zero because v.z=0. This is also
why derivatives of h_n,h_m cannot enter the logarithmic coefficient.
No scalar wall coefficient in (4.4) has been omitted in obtaining (5.4).

Put Omega_AB=A B'-B A'. Taylor expansion yields

    A(s)B(s+h)-B(s)A(s+h)=h Omega_AB(s)+O(h^2).

Its product with (5.4) is

    h_n h_m sigma_n tau Omega_AB/(2pi|h|)+O(1).

Integrating the positive and negative h intervals from C epsilon to h_0
gives

    (sigma_n/pi) log(1/epsilon)
                          int h_n h_m tau Omega_AB+O(1).      (5.5)

Changing log(1/epsilon) to log(epsilon_0/epsilon) changes only O(1).
The embedded compact curve has positive separation away from its
diagonal, so the remaining part of the s,t integral is bounded.

Section 6 verifies that replacing the original wall sources by these
line moments changes (3.1) by O(epsilon^(N+2)), including the region
|h| comparable to epsilon. This is needed for (5.5) to prove (3.2).

## 6. Uniform remainder audit: no unaccounted cutoff or diagonal term

Use periodic s coordinates and split into |h|<=C epsilon,
C epsilon<|h|<h_0, and |h|>=h_0, with a fixed sufficiently large C.
The constants below may depend on finite smooth derivatives of the
actual geometry and fields. No analyticity is used.

### 6.1 The region |h|<=C epsilon

Set t_1=epsilon xi, t_2=epsilon eta, h=epsilon z.
The source factors have orders epsilon^(n-1), epsilon^(m-1),
the three transverse integration variables supply epsilon^3, and the
kernel has order epsilon^-1. The leading unweighted size is therefore
epsilon^N. The antisymmetric test factor has leading
epsilon z Omega_AB(s).

Freeze the frame and all leading coefficients at s and use straight
normal sheets. The leading distance is

    epsilon sqrt(z^2+|xi e_i-eta e_l|^2),

which is even in z. The cutoff and leading densities are independent
of z. Hence the complete possible epsilon^(N+1) term integrates to
zero on the symmetric z interval. This argument includes both
same-wall and crossing-wall terms.

The next test-factor term is O(epsilon^2).
Changes of the smooth coefficients and of the frame are O(epsilon).
In the same-wall case the actual coordinate map is uniformly
bilipschitz and its distance differs from the frozen distance by a
relative O(epsilon). In the crossing-wall case the orthogonal
transversality gives the same estimate in (z,xi,eta). Thus the
kernel error is bounded by O(epsilon) times the locally integrable
frozen inverse distance. The Helmholtz-minus-Newton kernel is still
smaller. The whole near-diagonal contribution is O(epsilon^(N+2)).
There is no logarithm from this bounded rescaled region.

### 6.2 Separated but small longitudinal distance

For |h|>=C epsilon, the wall points remain at distance at least c|h|.
The finite Taylor formula in each transverse variable, together with
the two parity cancellations proved after (4.3), gives

    H_epsilon(s,t)
      =alpha beta n m M_n M_m epsilon^(N+2) K(s,t)
                      +Rem_epsilon(s,t),                    (6.1)

where H_epsilon is the exact transverse double integral in (3.1).
An ordinary derivative bound for the Newton kernel gives

    |Rem_epsilon(s,t)|<=C_1 epsilon^(N+4)|h|^-5.              (6.2)

Lower kernel derivatives satisfy the same bound after increasing the
constant on 0<|h|<h_0. This is not yet enough by absolute integration.

The required extra cancellation comes from the antisymmetric test
factor. In midpoint coordinates z=(s+t)/2, freeze the source functions,
the wall graphs and their normal-plane vectors at z, and replace the
curve segment by its tangent line. For this frozen transverse problem,
the entire kernel and every transverse Taylor remainder are EVEN in h:
the displacement is hT plus a vector normal to T. The functions on
the two sheets can be different; evenness in h does not interchange
or identify those functions.

Changing from the midpoint-frozen problem to the actual one introduces
a factor O(|h|) in this remainder estimate. In detail the source
coefficients change by O(|h|); the curve displacement changes by
O(h^2); frame contributions to a source displacement change by
O(|h|epsilon); applying one further kernel derivative changes
|h|^-5 to |h|^-6. Both displacement errors are at most O(h^2) here.
The integral Taylor remainders have the same finite-derivative bounds.
Consequently

    |Rem_epsilon(s,t)-Rem_epsilon(t,s)|
                     <=C_2 epsilon^(N+4)|h|^-4.               (6.3)

Here Rem(t,s) means the same phase-labelled transverse construction,
with its two basepoints exchanged; it is not obtained by changing
the actual source phases.

Because the test factor is antisymmetric, its integral against Rem is
one half its integral against Rem(s,t)-Rem(t,s).
The test factor is O(|h|), so its total error is bounded by

    C epsilon^(N+4) int_(C epsilon)^(h_0) h^-3 dh
                                       =O(epsilon^(N+2)).     (6.4)

Thus the potentially larger absolute bound does not contaminate the
logarithmic coefficient.

### 6.3 The separated region

For |h|>=h_0, embeddedness gives a positive distance between the two
curve points. For epsilon small the original surfaces in their tubes
are separated as well. Their kernel and all needed derivatives are
bounded. Formula (4.3) gives the line approximation with error
O(epsilon^(N+4)); its contribution is below the asserted remainder.

Equations (6.1)--(6.4), the exact near-region cancellation, and (5.5)
prove (3.2). The proof uses finite smooth Taylor expansions of the
actual fields and walls. It discards no free constant: those constants
enter the bounded higher source coefficients and therefore the
controlled remainder. It does not infer any full formal convergence.

## 7. Explicit scope of the source representation

Equation (3.3) identifies the primitive in MAIN26 with a single specified
actual-source scalar. It remains valid when J5, T7 or R vanish, and in
particular it does not remove the all-zero C0=C1=C9 branch.

When m-n is 2 modulo 4, lambda=1. Both source phases in (3.1) are
the relative densities on the two original walls.
When m-n is 0 modulo 4, lambda=-1. The real phase is relative and the
imaginary phase is the SUM b_1+b_2. Omitting its extra second-wall
piece would change the dipole and invalidate (4.5)--(5.4).

This choice is a mathematical pairing of known original densities.
It neither imposes a new illumination nor assumes equality of the
response to an auxiliary illumination. The whole FF4 column for
the one prescribed p remains the only physical observation.

The test form is skew in A,B, so B_epsilon(A,A)=0 and
B_epsilon(B,A)=-B_epsilon(A,B). It is not a positive energy.
This is a statement about freely chosen mathematical test functions,
not about independently variable physical wall jets.
There is an explicit sign check within this same conditional setting:
put A=c sin(2pi s/L), B=c cos(2pi s/L), with the same positive c
as in Section 3. Then int h_n h_m tau(A B'-B A')=-2pi sign(tau).
Equation (3.2) has a nonzero leading coefficient because alpha beta,
tau and M_n M_m are nonzero. Swapping A,B reverses it. Thus the
auxiliary pairing cannot be semidefinite on all mathematical tests.
This is not a physical counterpair and it does not prescribe a
different wall jet or replace the actual weights I_R,J_nm.
For the fixed geometric tests c I_R,c J_nm a sign could only follow
from a further actual-source relation. None is asserted here.

## 8. Exact source matching and every commutator term

This section works on all of R^3 with the actual zero extensions.
Let U_i^0 equal U_i in G_i and zero in D_i, and set

    W=exp(-i phi)(U_1^0-U_2^0), w_R=Re W, w_I=Im W,
    sigma_R=a_1 delta_Gamma1-a_2 delta_Gamma2,
    sigma_I=b_1 delta_Gamma1-b_2 delta_Gamma2,
    nu_I=b_2 delta_Gamma2.

Here delta_Gamma denotes surface area as a distribution.
Accepted edce6d1507222d53, at its ONE-OBSTACLE source scope, gives

    L0 w_R=sigma_R, L0 w_I=sigma_I, L0=Delta+k^2.              (8.1)

The extensions are locally H^1. The difference W is compactly supported
because the actual fields agree outside a large sphere in E.
No physical PDE has been asserted in either material. Equation (8.1)
is a distributional equation with its two complete original sources.

Write S_R f=G_R*f. Since L0 G_R=-delta, convolution against compact
distributions gives

    S_R sigma_R=-w_R, S_R sigma_I=-w_I.                       (8.2)

This uses no layer trace inverse or nonresonance assumption.
Every original resonance and source is retained.

There is an exact local trace fact needed here. On the fluid-facing
half of Gamma_1 near the exposed curve, U_2 is the continuous common
field on the adjacent E sector and its value is zero. On the other
half, the zero extension U_2^0 is zero in D_2. Therefore W is zero
on that entire small signed Gamma_1 collar. The same reasoning on
Gamma_2 gives W=0 on its signed collar. This uses only the exposed
common quadrant and the two own zero traces. It makes no identification
on a hidden common-fluid component.

Put A_epsilon=chi_epsilon A(s), B_epsilon^test=chi_epsilon B(s).
For clarity denote these compact ambient multipliers by a,b only
within this section. They are not the wall coefficient a or the
density phases a_i,b_i. Define the FULL multiplication commutator

    C_a z=L0(az)-a L0z=2 grad a.grad z+(Delta a)z.              (8.3)

It belongs to L^2 and has compact support for z=w_R,w_I.
The pairing (3.1) can now be written exactly as

    B_epsilon(A,B)
       =<a sigma_R,S_R(b sigma_I)>
           -<b sigma_R,S_R(a sigma_I)>
           +(1-lambda) E_epsilon(a,b),                       (8.4)

where the real duality brackets mean integration or the corresponding
weak distributional pairing, and the retained sum-source term is

    E_epsilon(a,b)
       =<a sigma_R,S_R(b nu_I)>
           -<b sigma_R,S_R(a nu_I)>.                         (8.5)

Both original densities in (8.5) are fixed. This term is required
when lambda=-1.

Using (8.1)--(8.3),

    S_R(b sigma_I)=-b w_I-S_R(C_b w_I).
The first term pairs to zero with a sigma_R because w_I is zero
on both source collars. Next
a sigma_R=L0(a w_R)-C_a w_R.
Moving L0 onto S_R(C_b w_I), with compact support eliminating an
infinity boundary, gives

    <a sigma_R,S_R(b sigma_I)>
      =int a w_R C_b w_I+<C_a w_R,S_R(C_b w_I)>.

Subtract the formula with a,b exchanged, and integrate the local
Laplacian terms once. The result is the COMPLETE identity

    B_epsilon(A,B)
       =int_R3 (a grad b-b grad a).j_W
           +M_epsilon(a,b)+(1-lambda)E_epsilon(a,b),          (8.6)

    j_W=w_R grad w_I-w_I grad w_R,

    M_epsilon(a,b)
       =<C_a w_R,S_R(C_b w_I)>
           -<C_b w_R,S_R(C_a w_I)>.                         (8.7)

All quantities are real. No term is asserted to have a sign.
The weak calculation is justified directly by compact H^1
multiplication and L0 G_R=-delta; equivalently it follows by smoothing
the compact fields in the distributional identities and passing to
their L^2 commutators. The single-layer kernels in (8.4)--(8.5) are
locally integrable, so these dualities agree with the original integrals.

Here are EVERY cutoff and multiplier derivative in (8.3), in the actual
tube. Put r=sqrt(X^2+Y^2), rho=xX+yY, h=1-rho>0,
D=partial_s-tau(-Y partial_X+X partial_Y), and bgeom=D rho.
For a=chi(r/epsilon)A(s), one has

    |grad s|^2=h^-2, Delta s=bgeom/h^3,
    grad s.grad r=0, Delta r=1/r-rho/(r h),

    C_a z
      =2chi A' h^-2 D z
        +chi[A''h^-2+A'bgeom/h^3]z
        +2A chi'/epsilon partial_r z
        +A[chi''/epsilon^2
                  +(chi'/epsilon)(1/r-rho/(r h))]z.           (8.8)

Primes on chi in (8.8) are derivatives of its one-variable argument;
primes on A are s derivatives. These terms are smooth at r=0 because
chi' and chi'' vanish near zero. The formula for C_b has B in place
of A. In particular the annular terms with chi'/epsilon and
chi''/epsilon^2 are retained inside S_R in (8.7).
The radial derivatives cancel only in the DIFFERENT expression

    a grad b-b grad a=chi_epsilon^2(A B'-B A')grad s.           (8.9)

They do not cancel in the two full commutator sources.

For the ACTUAL weights in (3.3), every longitudinal derivative is
also explicit. Put t0=(N+2)/2, r0=rho_1 R and
q0=rho_2[(D9/2)Q5+12D1 Q7]. Since c'/c=t0 u,

    A'=c[r0+t0 u I_R],
    A''=c[r0'+2t0 u r0+(t0 u'+t0^2 u^2)I_R],
    B'=c[q0+t0 u J_nm],
    B''=c[q0'+2t0 u q0+(t0 u'+t0^2 u^2)J_nm].             (8.9a)

Here r0 and q0 are names for complete actual source functions, not
new free data. Inserting (8.9a) in (8.8) retains all fifth/seventh
primitive loads, their derivatives and every cutoff contribution.

On each true fluid sector near the curve, w_R=O(r^n),
w_I=O(r^m), while their longitudinal derivatives D w_R,D w_I
have the same respective orders. In the material or E sectors the
relevant zero difference is retained. Thus
grad s.j_W=O(r^N) in the whole tube, in the weak almost-everywhere
sense. Its volume has transverse order epsilon^2. Hence

    int(a grad b-b grad a).j_W=O(epsilon^(N+2)).              (8.10)

Combining (3.3) and (8.6)--(8.10) proves the exact obstruction to
dropping the source correction:

    lim [M_epsilon(cI_R,cJ_nm)+(1-lambda)E_epsilon(cI_R,cJ_nm)]
          /[epsilon^(N+2)log(epsilon_0/epsilon)]
        =-2 alpha beta n m M_n M_m sigma_n sign(tau) p_nm/pi.  (8.11)

In (8.11) the notation on the left means the compact multipliers
chi_epsilon c I_R and chi_epsilon c J_nm.
The local current alone has zero limit at this normalization.
The requested primitive is carried precisely by the full nonlocal
commutator and, when needed, the extra original-wall sum source.
Deleting them would impose p_nm=0 instead of deriving it.

For completeness the unweighted extra sum has a fully determined
outgoing source column. The Fourier sphere column of nu_I is

    -(exp(-i phi)F(theta)-exp(i phi)conjugate(F(-theta)))/(2i).

Thus the column of sigma_I+(1-lambda)nu_I equals (1-lambda) times
this expression, since sigma_I is nonradiating. The lambda=-1
column is generally nonzero. It is part of the SAME original full
complex F and its conjugate, not an extra measured incidence.
No physical incoming or outgoing component is set to zero.

## 9. Comparison with the full signed current and the complement walls

For each own exterior set v_i=(partial_d-ik)U_i. This is the actual
outgoing differentiated scattered field. Write
delta_i=d.nu_i, d_Ti=d-delta_i nu_i and

    j_di=Im(conjugate(q_i) d_Ti.grad_Gamma_i q_i),
    j_vi=Im(conjugate(v_i)grad v_i),
    S_di=d(|grad U_i|^2-k^2|U_i|^2)
                        -2Re(grad(conjugate(U_i)) partial_d U_i),
    K_i=k S_di-j_vi.                                         (9.1)

Direct differentiation using L0 U_i=L0 v_i=0 gives div K_i=0 in G_i.
At the complete wall v_i=delta_i q_i and

    partial_nu_i v_i=d_Ti.grad_Gamma_i q_i
                       -(div_Gamma_i nu_i)delta_i q_i-ik q_i.

With fluid outward normal -nu_i, the flux of K_i is exactly
delta_i j_di. Therefore for EVERY smooth compact real multiplier zeta,

    int_Gamma_i zeta delta_i j_di
                            =int_G_i grad zeta.K_i.           (9.2)

This is the full weighted current formula; a nonconstant multiplier
does not preserve the unweighted current without the volume term.
It uses each actual own field, without any hidden-fluid equality.
If the same ambient zeta is used on both exteriors, their difference is

    int_Gamma1 zeta delta_1 j_d1-int_Gamma2 zeta delta_2 j_d2
      =int_(G1 minus E) grad zeta.K_1
                         -int_(G2 minus E) grad zeta.K_2,      (9.3)

with boundaries of volume zero understood. Only the common E terms
cancel. The other true fluids are not removed.

Accepted ca96da6a801f83a9, or the one-obstacle parts of
edce6d1507222d53, gives

    int_Gamma_i delta_i j_di=-k^2 Fgap,
    Fgap=k/(16pi^2)int_S2[1-(d.omega)^2]|F(omega)|^2>0.        (9.4)

Choose an even smooth collar cutoff zeta_epsilon, equal to one near
the curve and zero outside its tube. Let C_i(epsilon) be the left
side of (9.2) with this cutoff. Define the ENTIRE complementary
own-wall current, including its transition annulus, by

    R_i(epsilon)=int_Gamma_i(1-zeta_epsilon)delta_i j_di.

Exactly, without a sign assignment on a subwall,

    R_i(epsilon)=-k^2Fgap-C_i(epsilon).                       (9.5)

The accepted actual two-phase expansion gives
C_i(epsilon)=O(epsilon^(N-1)), since its preceding signed-transverse
power is odd and integrates to zero. In particular R_i tends to
-k^2Fgap<0. All zeros of q_i are retained in (9.2)--(9.5).

There is no equality between (9.4) and (3.1). The former is a complete
one-wall tangential conormal current; the latter is a skew cross
pairing through the REAL near-field kernel, with two independently
specified mathematical weights and two actual source phases.
The exact identities (8.6)--(8.11) and (9.2)--(9.5) display the
additional terms needed by any proposed comparison. The common
fixed source alone does not license deleting them.

Nor does radiation positivity supply a sign for (3.1). For compact
source measures f,g the radiation pairing has the kernel

    k/(16pi^2) int_S2 hat f(k theta)conjugate(hat g(k theta))dtheta
       =int int [sin(k|x-y|)/(4pi|x-y|)] df(x)dconjugate(g)(y).

Its kernel is smooth at x=y. Replacing G_R in (3.1) by this smooth
kernel gives O(epsilon^(N+2)), hence zero after division by the
logarithmic normalization. The singular real-kernel coefficient in
(3.3) is invisible to that direct radiation limit. This is an explicit
kernel/order mismatch, not a claim that no deeper physical estimate
could relate the two quantities.

## 10. Result, remaining source equation, and the independent next test

The NEW author-level comparison is (3.3), together with the exact
complete source-cost identity (8.11). It uses the original complete
densities and handles every pair of distinct even origins by the
specified parity sign. Its logarithmic coefficient is the SAME
p_nm in MAIN26, with a printed nonzero normalization. It supplies
no sign; the precise surviving source term has now been located.

Combining (2.5) and (3.3), the first hypothetical compatibility becomes

    R_nm
      -pi/[2 alpha beta n m M_n M_m sigma_n sign(tau)]
         lim B_epsilon(cI_R,cJ_nm)/
                         [epsilon^(N+2)log(epsilon_0/epsilon)]
       =0.                                                   (10.1)

The second compatibility D9 C0-8C9=0 still contains ALL eighth/ninth
wall sources printed in (2.1). No part of (10.1) constrains them
independently. The C0=C1=C9=0 branch remains inside the scope, not
outside an implicit division by a coefficient.

A concrete independent next test is the following FULL exterior
adjoint comparison, rather than repeating this local logarithm.
For each original i solve the well-posed outgoing Dirichlet problem

    L0 Z_(i,epsilon)=0 in G_i,
    Z_(i,epsilon)|Gamma_i
        =-chi_epsilon c J_nm (d.nu_i)q_i,                     (10.2)

and retain its full normal trace on all of Gamma_i.
This is a mathematical test on the original physical source, not an
additional observed incidence and not an equal-data deformation.
Let v_i=(partial_d-ik)U_i as above, z=chi_epsilon c J_nm, and write

    Z_(i,epsilon)=-z v_i+Y_(i,epsilon),
    L0 Y_(i,epsilon)=C_z v_i, Y_(i,epsilon)|Gamma_i=0,          (10.3)

with Y outgoing. The commutator is exactly (8.3)/(8.8) and its
complete own-fluid forcing is retained. On E the -z v_i terms
agree, but the two Y fields are not assumed equal.

The proposed calculation is to pair the complete normal trace in
(10.2) with the ACTUAL complementary weight chi_epsilon c I_R q_i
on both original walls, insert (10.3), and compare its real
near-field part with (8.11) and its radiation part with (9.4).
It requires the whole original exterior Dirichlet response to the
specified load, so it can see information beyond the local line
moments. The precise first unpaid quantity is the sum/difference of
the two full zero-trace response pairings

    int_Gamma_i chi_epsilon c I_R conjugate(q_i)
                          partial_nu_i Y_(i,epsilon) dS,     (10.4)

including both true-fluid forcing regions and, for lambda=-1, the
explicit extra wall-2 source in (8.5). It must be evaluated or bounded
in the required signed combination. No equality or sign of (10.4)
has been proved. Setting Y=0 would remove its explicit forcing
C_z v_i; none of the hypotheses justifies that removal.

This is an explicit next test with fixed fields, traces, source and
full trace conventions. Its outgoing existence is within the general
one-obstacle scope of edce6d1507222d53; it does not invert an
interior resonant layer map. It is proposed work, not a theorem of
this manuscript. General P-zero exclusion, other X geometries, N,
CB and SC remain OPEN.

For a fully specified signed combination, put a=chi_epsilon c I_R,
b=chi_epsilon c J_nm, f_i=(d.nu_i)q_i and omega=(1,lambda).
For h=a,b let Z_i[h] be outgoing with trace -h f_i, and set
Y_i[h]=Z_i[h]+h v_i. Thus L0Y_i[h]=C_h v_i with zero full trace.
The concrete next scalar is

    A_epsilon=sum_i omega_i Im int_Gamma_i conjugate(f_i)
          [a partial_nu_i Z_i[b]-b partial_nu_i Z_i[a]].     (10.5)

The omega_i equal the two diagonal wall signs eps_i eta_i in (3.1).
This is a choice of test, not an equality with (3.1), whose cross-wall
blocks remain in (8.4)--(8.11). Substitute Z_i[h]=-h v_i+Y_i[h].
The terms -ab partial_nu_i v_i cancel, and the remaining local term
(b partial_nu_i a-a partial_nu_i b)|f_i|^2 is real. Hence

    A_epsilon=sum_i omega_i Im int_Gamma_i conjugate(f_i)
          [a partial_nu_i Y_i[b]-b partial_nu_i Y_i[a]]
      =-sum_i omega_i Im int_G_i
          [V_i[a] C_b v_i-V_i[b] C_a v_i],                 (10.6)

where V_i[h] is outgoing homogeneous with full trace h conjugate(f_i).
The last equality is the full outgoing-outgoing bilinear Green
identity; the inner fluid normal is -nu_i. Every forcing in (10.6)
is explicitly (8.8)--(8.9a).

Let Lambda_i be the complete own-exterior outgoing Dirichlet-to-Neumann
map with derivative nu_i. With <g,h>=int conjugate(g)h, put
H_i=(Lambda_i+Lambda_i^*)/2 and R_i=(Lambda_i-Lambda_i^*)/(2i),
read as sesquilinear forms on smooth full boundary data. Then

    A_epsilon=-2sum_i omega_i Im<a f_i,H_i(b f_i)>.          (10.7)

Indeed write z_H=<a f,H_i(b f)> and z_R=<a f,R_i(b f)>.
Hermitian symmetry makes <b f,Lambda_i(a f)>=conjugate(z_H)
+i conjugate(z_R). Subtracting this from z_H+i z_R gives imaginary
part 2 Im z_H, proving (10.7) with the minus sign from
Z_i[b]|Gamma_i=-b f_i. The complete flux identity gives
<g,R_i g>=k/(16pi^2)int_S2|F_g|^2>=0 for the FF4 far field F_g
of the mathematical outgoing trace solution. To check the sign,
integrate Im div(conjugate(u)grad u)=0; the inner wall flux is
-Im<g,Lambda_i g> and the outgoing outer flux is the printed norm.
This positive radiation part cancels from (10.7).

The next unpaid calculation is therefore precise: evaluate the
Hermitian response (10.7) on the fixed ORIGINAL traces and fixed
primitives, including its local terms and its comparison with all
cross-wall blocks in (8.11). Its asymptotic normalization has not
been determined, and no identification with p_nm or R_nm is assumed.
The complete forcing and an additional local scalar-multiplier check
are also written in NEXT_ADJOINT_TEST.md. These are author derivations
inside the proposed continuation, not accepted predecessors.

## 11. Failure record and verification status

The first candidate in this round was a normal Rellich stress with
boundary multiplier (rho_1 R J_nm/h_n^2)chi(t/epsilon). Its complete
bulk cutoff contribution reproduces p_nm exactly; it supplies no
independent sign. The detailed proof is preserved separately in
FIRST_STRESS_TEST.md. It was not relabeled as progress toward a
sign inequality.

The near-field candidate replaces that uninformative stress with a
specific actual two-wall source scalar. The real-kernel singularity
and twist pay its logarithmic coefficient. Its attempted source
closure still fails at the explicit commutator (8.11), and radiation
positivity misses the logarithm. No physical counterpair, freely
prescribed wall jet, extra measurement, deleted resonance, or
PDE continuation through material is used.

Only accepted facts are used as prior mathematical inputs:
ca96da6a801f83a9, aa913544e84338bb, and the stated one-obstacle
parts of edce6d1507222d53. The source coefficient audit starts
from their full prescriptions. A07's full third-period collapse is
used only in the expressly conditional comparison (2.8)/(10.1).
All NEW derivations in this manuscript remain AUTHOR_UNVERIFIED.
There is no new fact_id, helper, mathematical computation, Git
action, or verification request.

## Appendix A. Complete finite source definitions and the pole audit

This appendix gives the exact source interface needed in Section 2.
It does not repeat A07's high-coefficient tables or claim its last
all-degree cancellation as a fact.

Set l=-tau'/(2tau), Kc=x^2+y^2, V0=k^2+Kc/4,
Vstar=V0-tau^2+l'+l^2, v=(f-b)/2 and

    xi_1=x'-tau y, xi_2=y'+tau x,
    eta_1=xi_1'-tau xi_2, eta_2=xi_2'+tau xi_1,
    Jop z=z''+4l z'+(Kc-9tau^2+4l'+4l^2)z,
    Gminus=xy(l'+l^2-tau^2)+(x xi_2+y xi_1)l
          +tau(x xi_1-y xi_2)+Kc xy/4
          +(x eta_2+y eta_1)/4+5xi_1 xi_2/12,

    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
              +3tau(ay'+ex')/4+l tau(ay+ex)/4+Gminus/4.        (A.1)

Let c4=f_(1,4), g4=f_(2,4), d1=f_(1,5), d2=f_(2,5).
The complete earlier functions are

    B=2(ag4+ec4)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
      +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
      -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
      +u^2[-2ae-ax+ey+v+xy/2]
      +u[-2(ae)'-a'x+e'y+v']+v tau^2,

    V=[(ae)'+(a'x-e'y)/2-v'/2
                  +u(2ae+ax-ey-v-xy/2)]/tau
                         +3(ay+ex)/2+(x^2-y^2)/2,

    Q=d1-d2+B, I=T_1 Q, J=T_1 R, Lambda=(a^2-e^2)/2.          (A.2)

D0 says int rho_1 Q=int rho_1 R=0. The functions I,J and all their
derivatives are therefore periodic. Here T_j g=w^(-j)int_0^s rho_j g,
defined whenever the indicated full period is zero. Its exact identity is

    T_j A_j H=H-w^(-j)H(0), ker A_j=span{w^(-j)}.             (A.3)

The periodic kernels are not suppressed.

For a parameter zeta, let a normalized array V_j have pairs
(c_(j,q),s_(j,q)) at tagged frequency zeta+q, with offsets
q=2-j,4-j,...,j for j>=2; V_0=(0,1) at q=0, and V_1 has only q=1.
Put ell=l-(zeta+1)u and define

    T_q(C,S)=(C'+ell C-tau(zeta+q)S,
               S'+ell S+tau(zeta+q)C).

Multiplication M(B0,C0) by B0 X+C0 Y sends a pair (P,Q) at q to

    q+1: ((B0 P-C0 Q)/2,(C0 P+B0 Q)/2),
    q-1: ((B0 P+C0 Q)/2,(-C0 P+B0 Q)/2).

Let M_r=M(x,y), M_b=M(xi_1,xi_2), M_e=M(eta_1,eta_2).
The COMPLETE degree-raising array operators for 0<=a0<=6 are

    Qhat_a0=(a0+1)M_r^a0 T^2
       +a0(a0+1)M_r^(a0-1)M_b T
       +(a0+1)Kc M_r^a0/4
       +a0(a0+1)M_r^(a0-1)M_e/4
       +5a0(a0-1)(a0+1)M_r^(a0-2)M_b^2/24
       +k^2 1_(a0=0).                                      (A.4)

Zero-prefactor terms are omitted before negative powers are read.
Each derivative acts on the entire coefficient to its right.

For j<r and 1<=h<=r-j, set

    D_(j,q,h)(zeta)=sum_(v0=0)^h (-1)^(h-v0)
       binom(zeta+(j+q)/2,v0)binom((j-q)/2,h-v0),
    F_(i,m,h)=sum_(a1+...+ah=m; a_l>=1)
                                  product_l f_(i,a_l+1).

The binomials are finite falling-factorial polynomials. The two full
wall shifts are

    U_(1,r)=sum_(j<r,q,1<=h<=r-j) F_(1,r-j,h)D_(j,q,h)
                          [cos(hpi/2)c_(j,q)+sin(hpi/2)s_(j,q)],
    U_(2,r)=sum_(j<r,q,1<=h<=r-j) F_(2,r-j,h)D_(j,q,h)
          [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)].       (A.5)

Construct G_j=-sum_(a0=0)^(j-2)Qhat_a0 V_(j-2-a0).
The particular pair at q<j is G_(j,q)/[(j-q)(2zeta+j+q)].
Append the top cosine -U_(1,j) minus all particular cosines.
At odd j append the top sine
-sin(jpi/2)[U_(2,j)+sum_(q<j)sin(qpi/2)p_(j,q)^s].
Even top sines are the complete forced states below.

In the same periodic gauge as A07,

    Z1=-zeta^2(zeta+3)Lambda/(zeta+2)
        -zeta(zeta+3)I/(zeta+2)
        -2zeta J/[(zeta+1)(zeta+2)]-zeta V/(zeta+2),

    Z2=C4(zeta)w^-2-(zeta+5)/(zeta+4) T_2 E2,
    C4(zeta)=zeta^4 H4(0)/24
              +zeta^3[I(0)Lambda(0)+H4(0)/4-a(0)e(0)v(0)],
    H4=a^4-6a^2e^2+e^4.                                    (A.6)

The choice of C4 is a scalar gauge for computing the period, not the
actual field's constant. On D0 and P=0 the complete constant-response
laws of aa913544e84338bb make the scalar period independent of the
two old constants. Their entire forced descendants, not just their
leading harmonic, are kept in (A.4)--(A.6).

For E2 construct through j=5 using s_(2,2)=Z1,s_(4,4)=0 and set

    E2=U_(1,6)+U_(2,6)+G_(6,-4)^c/[10(zeta+1)]
               +G_(6,0)^c/[6(zeta+3)]+G_(6,4)^c/[2(zeta+5)].

For E3 reconstruct through j=7 with s_(2,2)=Z1,s_(4,4)=Z2,
s_(6,6)=0 and set

    E3=U_(1,8)-U_(2,8)+G_(8,-6)^c/[14(zeta+1)]
       +G_(8,-2)^c/[10(zeta+3)]+G_(8,2)^c/[6(zeta+5)]
                                +G_(8,6)^c/[2(zeta+7)],       (A.7)

with the full G_8=-sum_(a0=0)^6 Qhat_a0 V_(6-a0).
These are precisely the complete finite prescriptions in aa913.
The signed odd parameter poles below are rational coefficient
extractions. Their tags are not combined into physical odd-origin
wall equations.

Write G(zeta)=int rho_3 E3/zeta. The pole coefficients have definitions

    C9=6 Res_(zeta=-1)G, C1=2 Res_(zeta=-3)G.                 (A.8)

For the constant coefficient use the A07 convention
C0=int rho_3(e1-16e3), e_j=[zeta^j]_(zeta=infinity)E3.
Its equality with int rho_3 e1 uses A07's unaccepted zero third-degree
period. Either convention has the same explicit eighth/ninth source
contribution in (2.1); those terms have no e3 contribution.

Here is an independent check of the small pole interface, without
re-expanding the high-coefficient tables. At zeta=-3 set
L_s=partial_s+l+2u. The complete regular input to the first residue is

    V0 at tag0=(0,1), V1 at tag1=(3a,3e),
    V2 at tag0=(3tau u/2,[Vstar-8tau^2+4lu+4u^2+2u']/8),
    V2 at tag2=(3(2ae-v),3(J-V)).

Consequently the first particular residue at relative degree four is

    (Pc,Ps)=-(1/4)[Qhat_0 V2+Qhat_1 V1+Qhat_2 V0]_(tag2,-3). (A.9)

Its top cosine is -Pc. The full second-state residue is
K=Res_(-3)Z2=-2T_2 R2, R2=Res_(-3)E2; by accepted ca96 the
complete E2 period has no pole at -3, so K is periodic and
A_2 K=-2R2. Its homogeneous kernel is retained by (A.3) and the
accepted zero constant-response law.

To make the local Ps0 coefficient explicit, let
Wc=2ae-v and put
Dloc=[Qhat_1 V1+Qhat_2 V0]^s_(tag2,-3), the sine component
of that pair, using (A.4).
Then

    Ps0=(3/4)[(L_s^2+V0-tau^2)V
                         +2tau L_s Wc+tau'Wc]
             -3[R'+(4l+2u)R]/(4tau)-Dloc/4.                (A.10)

Indeed L_s J=R/tau+lJ, so

    (L_s^2+V0-tau^2)J
                  =Vstar J+[R'+(4l+2u)R]/tau.

Only Qhat_0 acting on the tag2 input of V2 contains J in (A.9).
This proves Ps=Ps0-(3/4)Vstar J, including every multiplier derivative.

Let R3=Res_(-3)E3 and define

    H3=R3+Ps(d1+d2)-K(d1-d2).                               (A.11)

This definition is an explicit finite extraction from (A.4)--(A.7).
The first residue section occurs at relative degree four. Its only
single fifth-wall shift into the final wall row has tag2 derivative
factor -1 and tag4 derivative factor +1 at zeta=-3. The second-wall
sine signs are -1,+1. It contributes exactly
-Ps(d1+d2)+K(d1-d2).
Fresh later divisors at this pole have tag 6-j, unreachable from a
harmonic newly introduced by a fifth or higher wall coefficient.
Thus R2,K and H3 retain all lower terms, with no additional fifth or
higher source hidden in H3. The raw pole in E3/zeta has the factor
-1/3, proving the C1 formula in (2.1).
The identity A_3(KI)=K A_1 I+I A_2 K and complete periodicity give
the printed integration-by-parts form of C1.

For L5, take the entire Rminus=Res_(-1)E2 from (A.4)--(A.7).
Extract its term H0 independent of J,J',J'',J''' before making
primitive substitutions, and put H00=H0-Vstar(d1+d2)/4. Accepted
ca96da6a801f83a9 proves exactly

    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4,
    int rho_2[Vstar(d1+d2)+4(H00-HcR-2I*R)]=0.              (A.12)

This specifies every term of L5. It is not an independently adjustable
function.

Let g1=[zeta^1]_(zeta=infinity)E2 and set B6=g1-S7.
The complete sixth/seventh dependence is

    g1=S7+4(e f_(1,6)-a f_(2,6))+g1low.                    (A.13)

The coefficient 4 comes from the difference
zeta(zeta+5)-zeta(zeta+1) in the forced degree-five harmonic and the
direct first-odd displacement. The accepted full P-zero scalar is
int rho_2 g1=0. Thus (A.13) defines Q7 and T7 with all terms present.

The complete seventh source enters E2 as zeta S7 and hence Z2 as
-zeta(zeta+5)/(zeta+4) T_2 S7. Its propagated degree-four column is
regular at -1,-3. The direct degree-two displacement in E3/zeta is

    s20 D7+(zeta+2)Z1 S7/zeta,
    s20=-[ell'+ell^2-zeta^2 tau^2+V0]/[4(zeta+1)].

At -1 its two residues are -Vstar/4 and -2J. Multiplying by 6 in
(A.8) proves the C9 formula in (2.1).
Define C9low as the coefficient of this FULL formula independent of
both seventh-wall coefficients; equivalently subtract these two
explicit contributions from the fully defined C9.
The eighth/ninth contribution to E3/zeta is
6(e f_(1,8)+a f_(2,8))+f_(1,9)-f_(2,9).
The factor 6 is the difference
zeta(zeta+7)-zeta(zeta+1), including the complete odd response.
Define C0low by subtracting exactly these displayed terms from C0.
No bulk term at this degree contains eighth/ninth coefficients.

These are coefficient extractions from the fixed original finite
source. They are not deformations or independent physical variations.
They independently justify the small-source algebra used in (2.1)--(2.7).
They do not establish the unaccepted full A07 rational collapse.

## Appendix B. Moment-series proof of the odd remainder estimate

This gives a more explicit justification of (6.3), the most sensitive
transition in the logarithmic calculation.

At a fixed basepoint s, regard the transverse source on each wall as
a signed measure in the actual normal plane N_s gamma. Its displacement
from gamma(s) is
t e_1+f_1(s,t)e_2 or -f_2(s,t)e_1+t e_2. Combine the two measures
with the signs prescribed in Section 3. Denote the order-j source
measure by mu_(j,s,epsilon), including its actual phase amplitude.
For r>=0 let M_(j,r)(s,epsilon) be its symmetric r-th displacement
moment tensor. A rank-zero tensor is the mass.

There are constants C_j, independent of r,s,epsilon, after decreasing
epsilon_0, such that

    ||M_(j,r)||+||partial_s M_(j,r)||
      <=C_j^(r+1)(r+1) epsilon^(j+r+1_(r even)).              (B.1)

This follows directly from q=O(t^(j-1)), displacement=O(t), and the
even leading cutoff. When r is even the leading integrand has odd
power j-1+r and cancels. The difference between the actual graph and
its linear normal displacement adds a factor t; the same is true of
the next source/Jacobian coefficient. Differentiating in s preserves
these orders. The radial-cutoff derivative contributes
r_wall,s/epsilon=O(t^3/epsilon), which is smaller on |t|<=epsilon.
Differentiating the r-fold tensor product contributes the printed
factor r+1. These observations prove the geometric-in-r bound (B.1).

For r=0,1 there is the stronger finite expansion (4.3):

    M_(j,0)=H j M_j epsilon^(j+1)h_j c_j^mu
                                      +O(epsilon^(j+3)),
    M_(j,1)=H j M_j epsilon^(j+1)h_j v_j^mu
                                      +O(epsilon^(j+3)),      (B.2)

also with one s derivative. The absent epsilon^(j+2) term is the
second odd-polynomial cancellation in Section 4. In particular it
cannot be replaced by an arbitrary O(epsilon^(j+2)) error.

For 0<|h|<h_0, derivatives of the kernel at the longitudinal chord
satisfy

    ||grad^r G_R(gamma(s)-gamma(t))||
                       <=C^(r+1) r! |h|^(-1-r).              (B.3)

For the Newton term this follows by differentiating 1/|z|, with an
induction on r. The power series for cos(k|z|)-1, or the same
differentiation induction on the fixed bounded interval of |z|,
gives the same upper bound for the Helmholtz correction.
For |h|>=C_0 epsilon with C_0 sufficiently large, the Taylor series
of the kernel in both normal displacements converges absolutely.
This is only a kernel series: no source or wall is assumed analytic.

The exact transverse double integral therefore has the expansion

    H_epsilon(s,t)
      =sum_(r,l>=0) 1/(r!l!)
          M_(n,r)(s,epsilon) M_(m,l)(t,epsilon)
                       :grad_x^r grad_y^l G_R(gamma(s)-gamma(t)).
                                                               (B.4)

The r,l in {0,1} terms with (B.2)'s leading moments give exactly
alpha beta n m M_n M_m epsilon^(N+2)K(s,t).
The corrections to these moments have two extra epsilon powers.
Terms with rank 2 or 3 have the same two-power gain by (B.1);
higher ranks form a convergent geometric series in epsilon/|h|
after (B.3). Term-by-term bounds in this series give (6.2).
Terms with fewer than four kernel derivatives are also bounded by
C epsilon^(N+4)|h|^-5 on the fixed small interval.

Now use midpoint s_0=(s+t)/2 and freeze the moment tensors at s_0,
transporting them into its fixed normal plane. Replace the chord
by -hT(s_0). All frozen moment tensors are normal tensors.
If r+l is odd, their contraction with
grad_x^r grad_y^l G_R(-hT) is zero: the radial kernel is an even
function of every normal coordinate jointly, so an odd total
number of normal derivatives vanishes on the tangent axis.
If r+l is even, that contraction is even in h.
Thus the ENTIRE frozen remainder in (B.4) is even in h, even when
the two phase-labelled moment families are different.

Unfreezing a moment or its normal frame changes each remainder term
by a factor O(|h|), using the s-derivative bound in (B.1).
The exact midpoint chord differs from -hT by O(h^3), which, using
one further derivative in (B.3), is an O(h^2) relative error.
The latter is smaller. The sums remain absolutely bounded by the
same geometric series. Consequently the odd part of the remainder
has the bound

    |Rem_epsilon(s,t)-Rem_epsilon(t,s)|
                           <=C epsilon^(N+4)|h|^-4,

which is (6.3). This proof explains why taking absolute values
before antisymmetrizing would lose one epsilon power and would
not justify the asserted logarithmic coefficient.
