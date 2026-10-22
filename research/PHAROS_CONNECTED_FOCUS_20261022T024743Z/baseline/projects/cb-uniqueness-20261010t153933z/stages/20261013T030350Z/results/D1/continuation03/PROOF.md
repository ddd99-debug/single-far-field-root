# D1 continuation03 — complete real-frequency gluing comparison

AUTHOR / UNVERIFIED. Earlier D1 bodies are preserved.
Same Stage08 T0, original helper sub26, current account/models and quota-only
stop. No new Goal, descendants, submission, mathematical computation or Git.

## Early formulas: the completed comparison

Write a=k^2, f=1_Omega u, r=T_b c and M=c^*c. All shell eigenvectors
at a are retained in T_b. The physical trace g is constrained by BOTH

    T_b^*g=c,       Q_b [N_reg(a)-Lambda_+(a)]g=0.

The complete C=N_reg(a)-Lambda_+(a) has Hermitian real part and negative
radiative imaginary part. Its real quadratic is not a variational
minimum merely because the complete complex complementary row is zero.

Use the positive Laplace condenser energy on X=B_R minus closure(D_-),
zero at Gamma_- and S_R, as a trace Hilbert product ell. Let L_0 be its
trace Riesz map, T=L_0^{-1}T_b, G=T^*T, P=T G^{-1}T^* and Q=1-P.
These T-adjoints use ell; thus T^*g=T_b^*g exactly. The rows become

    Pg=x=T G^{-1}c,       Q mathcalC g=0,
    mathcalC=L_0^{-1}C=H-iD,       D>0,
    Sigma(a+i0)=-ell(g,mathcalC g).

Here D>0 means strict quadratic positivity, not a uniform lower bound.
H=I+compact is self-adjoint. Split QH Q into ALL its finite negative
and zero eigenspaces I, and the remaining positive space Y. On Y,

    A=H_Y-iD_YY
      =H_Y^(1/2)(I-iK)H_Y^(1/2),
    K=H_Y^(-1/2)D_YY H_Y^(-1/2)>=0.

This inverse is coercive and retains the entire positive space. It is
not inversion of a resonant single-layer trace. On W=P plus I define

    Jw=w-A^{-1}P_Y mathcalC w,
    S=P_W mathcalC J|W.

The exact finite matrix is complex symmetric, and its full radiation
matrix is

    R_W=-Im S,
    (R_W)_ab=gamma integral_S2 conjugate(B_{J e_a}) B_{J e_b},
    gamma=k/(16pi^2),       R_W>0.

In an ell-orthonormal real basis of P, the prescribed coordinates are
X=G^(-1/2)c. In I the actual coordinates are Y0=-S_II^{-1}S_IP X.
Consequently

    Sigma=-X^*S_PP X+X^*S_PI S_II^{-1}S_IP X.       (E1)

For n=dim I>0, put

    delta_I=det(R_I)/(tr R_I)^(n-1)>0,
    b_I(X)=sqrt[sum_i |(S_PI^*X)_i|^2
                     times sum_i |(S_IP X)_i|^2]/delta_I.

The finite dissipative inverse gives the explicit interval

    -Re(X^*S_PP X)-b_I(X) <= Re Sigma
                       <= -Re(X^*S_PP X)+b_I(X).    (E2)

If I is empty, the correction is zero and equality holds. The sections
below specify S by full convergent positive-space sums, verify the
condenser normalization, and test the mixed derivative with the fixed
source. This is a geometry-dependent interval, not a one-column sign or
a claim that the given F determines S.

The A2 source checks use alpha=Re(conjugate(p)r),
beta=Im(conjugate(p)r) and BOTH condenser quadratures. MAIN08's distinct
check is int_Gamma+ nu r^2=-2ikF(-d)d, keeping the unconjugated square.

## 1. Fixed original N source and the full resonant entrance

The smooth two-wall comparison in this body is N-only: closure(D_-) is
compactly contained in the ORIGINAL D_+, Omega=D_+ minus closure(D_-),
and the original coefficient-one plane responses agree in G_+. Every
component of Omega and both complete original walls are retained.
The general filled-domain entrance from accepted 4cd51a75ed22d09d is not
being enlarged into a smooth gluing theorem at intersecting walls.

Write u=U_-|Omega, a=k^2, f=1_Omega u, M=||u||^2>0. Let
psi_1,...,psi_m be a real orthonormal basis of the ENTIRE Dirichlet
eigenspace at a on Omega, including every multiplicity and component.
Then u=sum c_j psi_j, M=c^*c, t_j=partial_nu+ psi_j and

    T_b c=sum c_j t_j=r=partial_nu+ U_+.

The right side is the physical original density. No choice of c is
made to optimize an inequality. Complex coefficients are necessary.
All Hilbert products below are conjugate-linear in their first entry.

For the complete own-exterior Dirichlet Laplacian A_- set
Z(z)=(A_--z)^(-1)f and Sigma(z)=(f,Z(z)), with its outgoing continuation
near a. Set g(z)=trace_Gamma+ Z(z). Continuation02's carrying rows can
be reconstructed without its spectral-moment argument: Green with each
Dirichlet eigenfunction on the whole shell gives

    (lambda_j-z)(psi_j,Z(z))=c_j-(t_j,g(z)),

where c_j=0 off the a-eigenspace. The homogeneous shell DtN has

    N_Omega(z)=T_b T_b^*/(z-a)+N_reg(z).

The shell solution is u/(a-z)+P_Omega(z)g(z), while the full exterior
solution is P_+(z)g(z). Equality of the COMPLETE normal traces gives

    [T_b T_b^*+(z-a)C(z)]g(z)=T_b c,
    C(z)=N_reg(z)-Lambda_+(z).                       (1.1)

In particular T_b^*g_0=c, C(a)g_0 lies in ran T_b, and
T_b T_b^*g_1+C(a)g_0=0. The notation g_j denotes the j-th energy
derivative at a. Green also gives

    (r,g(z))=M+(z-a)Sigma(z),
    Sigma(a)=-(g_0,C(a)g_0).                        (1.2)

The full sheet law Q(z)=(z-a)M+(z-a)^2 Sigma(z) is retained. Its
imaginary-axis comparisons and finite-part warning are not rederived.

T_b is injective. If a full eigenfunction has zero complete outer
normal trace, its zero extension from Omega into G_+ solves Helmholtz
weakly throughout connected G_- and vanishes on the open G_+.
Own-exterior continuation makes it zero. This argument does not select
one shell component or require a simple eigenvalue.

The exterior inverse and local holomorphic parameter dependence use
the COMPLETE combined layer (1/2+D_k-i eta S_k), eta>0 fixed, not S_k
alone. The exact primary location is CWGLS2012, (2.72), Theorem 2.27
and Corollary 2.28(i), printed pp.125--127. Smooth compact walls and
connected own exterior satisfy their Lipschitz hypotheses. The full
shell complementary resolvent is regular near a since a is isolated.
Consequently every derivative of C(z) used below is a finite bounded
trace-to-conormal operator; no omitted resonant inverse is hidden in it.

## 2. A positive trace metric with the complete inner-wall response

Fix a mathematical enclosing sphere S_R, with closure(D_+) inside B_R,
and X_R=B_R minus closure(D_-). No condition is imposed on U at S_R.
For boundary trace g on Gamma_+ let h_g be the minimizer of Dirichlet
energy in H_0^1(X_R) with that trace. It is harmonic separately on the
full Omega and A_R=B_R minus closure(D_+). Define

    ell(g,h)=integral_X_R grad(conjugate(h_g)).grad h_h,
    L_0=N_Omega(0)-Lambda_(A_R,0).

Here Lambda_(A_R,0) imposes zero data at S_R and uses nu_+ at its
inner boundary. Thus ell(g,h)=(g,L_0 h). This positive complete
condenser energy is equivalent to H^(1/2)(Gamma_+): a bounded collar
trace lifting gives the upper bound, and the usual trace estimate with
Poincare on H_0^1(X_R) gives the lower bound. The construction itself
is Hilbert projection onto a closed affine trace space. All inner and
outer auxiliary responses are included.

The exact trace/lifting and weak conormal references are CWGLS2012,
Appendix A.4 following (A.24), printed p.279, and (A.27)--(A.29),
pp.280--281, read from the primary PDF. Here X_R and its two pieces
are bounded smooth open sets, so all their Lipschitz assumptions hold.
The form construction and conormal conventions are also developed in
accepted ccec61f8b1a236b2 proof Sections 0.1--0.3; no controllability
conclusion from that fact is imported.

For a surface density sigma let Y_sigma be the weak solution of
-Delta Y_sigma=sigma delta_Gamma+ in X_R, zero at its COMPLETE boundary.
Then its trace is L_0^{-1}sigma and

    Q_0(sigma,tau)=integral_X_R grad(conjugate(Y_sigma)).grad Y_tau
                 =(sigma,L_0^{-1}tau).             (2.1)

This is exactly the positive condenser form used in A2 continuation01.
All complex densities are handled by complexification of the real form.

Let mathcalH be this trace Hilbert space and set

    mathcalC(z)=L_0^{-1}C(z),
    mathcalC(a)=H-iD,
    T=L_0^{-1}T_b,       G=T^*T.                    (2.2)

Adjoints in (2.2) use ell and the ordinary Euclidean product on C^m.
Then T^*g=T_b^*g. Injectivity above gives the real positive matrix G.
Explicitly G_ij=Q_0(t_i,t_j), so it is a positive Laplace condenser
matrix of the actual full resonant normal sources, not an unknown
restricted Helmholtz norm. Set

    e=T G^(-1/2),  P=e e^*=T G^(-1)T^*,  Q=1-P,
    X=G^(-1/2)c,  x=eX.

The old L2-conormal row Q_b Cg=0 is equivalent to Cg in ran T_b.
After applying L_0^{-1} it is EXACTLY Q mathcalC g=0. A change of
trace metric has not changed the source constraint or its annihilator.
Both actual rows are now

    Pg_0=eX,       Q mathcalC g_0=0.                (2.3)

The complete exterior flux gives, for every nonzero trace h,

    ell(h,Dh)=Im(h,Lambda_+(a)h)
             =gamma ||B_h||_S2^2>0.               (2.4)

B_h is the FF4 far field of the outgoing exterior Dirichlet field with
trace h. Strictness uses zero-far-field uniqueness, then its trace.
It is not a uniform coercivity assertion for D. Bilinear reciprocity
of both DtN maps proves that mathcalC is complex symmetric in a real
ell-orthonormal basis. Thus H,D are real self-adjoint operators.

We need H=I+compact, and here the compact part is paid explicitly.
Let h_g^in be the harmonic shell lift, with zero Gamma_- trace, and
(psi_j,lambda_j) the COMPLETE positive Dirichlet spectral resolution.
Green gives (psi_j,h_g^in)=-(t_j,g)/lambda_j. The regular shell form is

    (g,N_reg(a)g)=||grad h_g^in||^2
       +a||Pi_a h_g^in||^2
       +sum_(lambda_j<a) a lambda_j/(a-lambda_j)
                                  |(psi_j,h_g^in)|^2
       -sum_(lambda_j>a) a lambda_j/(lambda_j-a)
                                  |(psi_j,h_g^in)|^2.       (2.5)

This follows from N(z)=N(0)-z H_0^*H_0-z^2 H_0^*(A_Omega-z)^(-1)H_0
and removal of the COMPLETE pole. All sums are convergent: off the
isolated a-eigenspace the scalar coefficients are bounded. In (2.3),
the retained resonant term is a||Pi_a h_g^in||^2=M/a. In particular
one cannot infer positivity of N_reg from the positive pole residue.
Both signs in (2.5), including all high modes, remain.

The map g -> h_g^in from H^(1/2) into L2(Omega) is compact by bounded
H1 lifting and the compact embedding on this bounded smooth domain.
For this embedding the exact primary statement is Hunter2014,
Theorem 3.49(1), printed p.76, with dimension 3 and Sobolev order,
integrability and target exponent 1,2,2. Its C1 boundary hypothesis
holds for the shell and for A_R. Theorem 3.45, pp.73--74, applies
separately to zero-trace extensions.
Equation (2.5), polarized, therefore makes N_reg(a)-N_Omega(0)
compact from H^(1/2) to H^(-1/2).

The exterior difference is paid on the same annulus A_R. Let v_h be
the full outgoing Helmholtz field with trace h, and v_g^0 the harmonic
annular lift with trace g and zero S_R trace. Green gives exactly

    (g,[Lambda_+(a)-Lambda_(A_R,0)]h)
       =a integral_A_R conjugate(v_g^0)v_h
          -integral_S_R v_h partial_R conjugate(v_g^0).    (2.6)

The volume factor v_g^0 is compact into L2. At S_R both trace maps
are smoothing because Gamma_+ and S_R are positively separated;
local interior estimates give arbitrary orders on that sphere.
Thus (2.6) is compact on trace spaces. It includes the entire
exterior solution v_h and its full sphere term. The auxiliary sphere
has not become an outgoing truncation or a physical boundary.

Equations (2.5)--(2.6) prove mathcalC=I+compact and H=I+compact.
For the following spectral splitting the precise standard input is
Teschl2014 Theorem 6.6, printed pp.160--161: the self-adjoint compact
part has only finite-multiplicity nonzero eigenvalues accumulating at
zero. Applied on the real trace Hilbert space and then complexified,
it proves finiteness of the nonpositive space of QH Q and a strictly
positive lower endpoint on its remaining spectrum. The eigenvalue 1
space, if infinite dimensional, is kept as well.

## 3. Lawful Schur elimination: every negative, zero and positive block

On Q mathcalH split QH Q into its negative space I_-, zero space I_0,
and positive space Y. Put I=I_- plus I_0, n=dim I, W=P plus I. The
restriction H_Y has positive lower endpoint eta>0; eta is the actual
fixed-geometry spectral gap, not a uniform assumption. Choose real
orthonormal bases in the finite spaces. On Y define

    A=H_Y-iD_YY,
    K=H_Y^(-1/2)D_YY H_Y^(-1/2),
    A^(-1)=H_Y^(-1/2)(I+iK)(I+K^2)^(-1)H_Y^(-1/2). (3.1)

K is compact, real self-adjoint and nonnegative. The middle factor has
norm at most one, since |(1-i nu)^(-1)|<=1 for nu>=0. Thus A is
invertible with bound 1/eta. In particular no eigenvalue in I_0 has
been inverted by (3.1). No exterior single-layer operator is inverted.

For w in W define

    Jw=w-A^(-1)P_Y mathcalC w,
    S=P_W mathcalC J|W.                             (3.2)

Then P_Y mathcalC Jw=0. Since Jw-w belongs to Y,

    w^*S w=ell(Jw,mathcalC Jw),
    R_W:=-Im S,
    w^*R_W w=gamma||B_{Jw}||^2>0 for w!=0.          (3.3)

Here Im of a matrix means (S-S^*)/(2i). Bilinear symmetry of mathcalC
and its Schur complement makes S complex symmetric; R_W is therefore
real symmetric. Positivity in (3.3) retains the COMPLETE radiative
response of every Jw. P_W Jw=w proves injectivity, and (2.4) supplies
strictness. A bare assertion that radiation damps only a few modes
would not suffice for (3.3).

The entries of S can be specified without another unknown inverse or
restricted norm. Let phi_l be a complete real orthonormal eigenbasis
of K, with eigenvalues nu_l>=0, including its zero eigenspace if any.
Let b_l=H_Y^(-1/2)phi_l and, for real basis vectors e_alpha of W, put

    C_alpha,beta=ell(e_alpha,mathcalC e_beta),
    z_alpha,l=ell(e_alpha,mathcalC b_l).

The full formula is

    S_alpha,beta=C_alpha,beta
                  -sum_l z_alpha,l z_beta,l/(1-i nu_l).   (3.4)

This uses a transpose product, not a Hermitian product. Each z row is
square summable by boundedness of mathcalC and H_Y^(-1/2); Cauchy--
Schwarz makes the entire displayed series absolutely convergent.
All positive modes are included. The shell coefficients inside C are
the complete sums (2.5), and the exterior entries are the complete
response (2.6), with (2.4) checking their radiation.

There is a useful explicit audit of the low blocks. If e_i is an
eigenvector of QH Q with h_i<=0, then H_IY=0. Put
d_i,l=ell(e_i,D b_l), real. The I block in (3.4) is

    (Re S_II)_ij=h_i delta_ij
                         +sum_l d_i,l d_j,l/(1+nu_l^2),
    (R_I)_ij=D_ij-sum_l nu_l d_i,l d_j,l/(1+nu_l^2). (3.5)

R_I is the principal I block of the positive R_W, hence positive
definite. Equation (3.5) keeps every negative h_i and every h_i=0,
as well as their positive-space feedback. In particular zero modes
are not declared absent; they are resolved by this strictly radiating
finite block. Re S_II need not retain the sign of h_i.

The remaining actual complementary row is

    S_IP X+S_II Y0=0.

For n>0 it has the unique solution

    Y0=-S_II^(-1)S_IP X.                            (3.6)

Indeed if S_II v=0 then its imaginary quadratic gives v^*R_I v=0,
so v=0. This is ordinary finite-dimensional invertibility justified
by the full radiation, including the modes formerly at zero.

Define the fully reduced resonant matrix and trace lift by

    mathsfS=S_PP-S_PI S_II^(-1)S_IP,
    L X=J(X,-S_II^(-1)S_IP X).                     (3.7)

When n=0 these mean mathsfS=S_PP and L=J on P. In either case

    g_0=L X,
    Q mathcalC L=0,  P L=e,
    Sigma(a)=-X^*mathsfS X,
    mathsfR=-Im mathsfS>0,
    mathsfR_ij=gamma integral conjugate(B_{L e_i})B_{L e_j}. (3.8)

In the last line e_i denotes the standard finite coordinate vector;
its lifted trace is L e_i. The matrix positivity follows by the same
argument as (3.3). The actual test far field is
B_f(k,omega)=sum_i X_i B_{L e_i}(omega). These are mathematical
Dirichlet tests at the fixed original geometry. They are not additional
incident measurements or a kernel reconstructed from one measured F.

## 4. Explicit finite interval for the ACTUAL real self-energy

For any positive s-by-s matrix R, its eigenvalues give the elementary
bound

    lambda_min(R)>=det R/(tr R)^(s-1).              (4.1)

For s=1 the right side is its single entry. This deliberately simple
determinant estimate needs no unknown optimization constant.
Set delta_I=det R_I/(tr R_I)^(n-1) when n>0. For any vector v,

    ||S_II v|| ||v|| >= |v^*S_II v|
                         >=v^*R_I v>=delta_I||v||^2.

Thus the complete inverse in (3.6) has bound 1/delta_I. With X fixed
by the original source, define the fully finite scalar

    b_I(X)=[sum_i |sum_alpha conjugate(S_alpha,i)X_alpha|^2
                  times sum_i |sum_alpha S_i,alpha X_alpha|^2]^(1/2)
                       (tr R_I)^(n-1)/det R_I.      (4.2)

Every alpha is in P and every i in I. The first vector is S_PI^*X;
the second is S_IP X. They cannot be identified when c is complex.
Applying Cauchy--Schwarz to the ACTUAL scalar Schur correction in
(3.8), rather than varying the physical source, proves

    -Re(X^*S_PP X)-b_I(X) <= Re Sigma(a+i0)
                       <=-Re(X^*S_PP X)+b_I(X).     (4.3)

This is (E2) with every denominator and infinite complement specified.
For n=0 take b_I=0. No negative or zero contribution is dropped to
give a preferred sign.

An explicit coefficient-times-mass form follows if desired. Set

    d_G=det G/(tr G)^(m-1),
    K_Re=(1/d_G){[sum_(alpha,beta in P)(Re S_alpha,beta)^2]^(1/2)
                         +(1/delta_I)sum_(alpha in P,i in I)|S_alpha,i|^2}.

The second term is zero when I is empty. Since S is symmetric and
||X||^2=c^*G^(-1)c<=M/d_G, (4.3) gives the concrete bound

                    |Re Sigma(a+i0)|<=K_Re M.       (4.4)

K_Re is a specified algebraic expression in finitely many entries
given by the convergent series (3.4)--(3.5) and the complete condenser
matrix G. It is not defined as a restricted response norm. No numerical
value is asserted for unspecified original walls, and there is no
geometry-uniform smallness. All of the inner-wall regular response and
the exterior radiative response enter these entries; replacing either
by a free-space kernel would change the bound.

The original forward residue also has a paid finite bound. The same
original source Green identity from edce Section 2 gives

    M=B_f(k,d)-2i gamma integral B_f(k,omega)conjugate(F(omega)),
    Im Sigma=X^*mathsfR X.

Consequently

    |B_f(k,d)-M|^2<=4 Im F(d) X^*mathsfR X
                  <=4 Im F(d) (tr mathsfR) M/d_G.   (4.5)

Unlike leaving Im Sigma as an unknown response norm, the last
coefficient has the full finite construction (3.4)--(3.8). It remains
a geometric bound, not a sign that excludes matching. In particular
the forward term M has not been declared zero.

## 5. Mixed derivative on the SAME source: a strict sign incompatibility

Freeze L_0,T,G,P,I,Y and their bases at a. Only the mathematical
parameter in C(z) varies. The positive block A(z) and the finite
S_II(z) remain invertible in a neighborhood of a, by their invertible
values and a local inverse series. Their Schur reductions define
holomorphic mathsfS(z), L(z) there. For the FIXED original f and c,
the whole row (1.1), projected onto P, is

    [G+(z-a)mathsfS(z)]X(z)=G^(1/2)c,
    g(z)=L(z)X(z),       X(a)=X=G^(-1/2)c.          (5.1)

The Q row has already been solved, not discarded. Differentiating
(5.1) once and twice, then using (r,g(z))=X^*G X(z), gives

    X'(a)=-G^(-1)mathsfS X,
    Sigma'(a)=X^*mathsfS G^(-1)mathsfS X
                                  -X^*mathsfS' X. (5.2)

There is no adjoint on the FIRST mathsfS in the product. The fixed
source does not move with z, and no derivative of measured F has
entered. In particular (5.2) is a mixed derivative, not a squared
Hermitian response.

The full derivative term in (5.2) is also explicit. Let b_ell(h,v) be
the complex-bilinear extension of ell on real traces. With the full
lift L in (3.7), reciprocity and Q mathcalC L=0 give

    mathsfS'_ij=b_ell(L e_i,mathcalC'(a)L e_j),
    mathcalC'(a)=L_0^(-1)[N_reg'(a)-Lambda_+'(a)].   (5.3)

The derivative of L cancels in the Schur differentiation because
its P trace is fixed and the complete Q row is zero. Equivalently,
differentiate (3.4) with fixed projections and A' retained, using
(A^(-1))'=-A^(-1)A'A^(-1), then differentiate the ordinary finite
Schur complement (3.7). Formula (5.3) is transpose/bilinear, not
ell(L e_i,mathcalC' L e_j) with an unannounced conjugate. It keeps
both the full inner regular derivative and full exterior derivative.

For an explicit evaluation of that last term, let g_i=L e_i, let
h_i be its harmonic SHELL lift with zero inner trace, and let v_i
be its FULL outgoing exterior lift on G_+. Put h_i,j=(psi_j,h_i).
Differentiating the complete scalar coefficients behind (2.5) gives

    b_Gamma(g_i,N_reg'(a)g_j)
       =-sum_(lambda_n!=a) lambda_n^2/(lambda_n-a)^2
                                            h_i,n h_j,n.  (5.3a)

Here b_Gamma(g,sigma)=integral_Gamma+ g sigma is the unweighted
bilinear boundary duality; equivalently insert L_0^(-1) and use
b_ell above. The regular resonant coefficient is exactly
the constant a, so its derivative is zero AFTER the full pole has
been retained and removed. The complementary weights are bounded,
so this full series is absolutely convergent.

The exterior derivative can be evaluated on the finite annulus A_R
without treating a noncompact derivative as an ordinary FF4 test.
Use real spherical harmonics orthonormal on the UNIT sphere, and let
b_i,lm be the coefficients of v_i(R omega). The exact outgoing sphere
DtN entries are

    d_l(z)=sqrt(z) h_l^(1)'(sqrt(z)R)/h_l^(1)(sqrt(z)R),
    d_l'(a)=[l(l+1)/R-d_l(a)-R(a+d_l(a)^2)]/(2a).   (5.3b)

The second identity is direct differentiation using the spherical
Bessel ODE. That ODE and the Wronskian are the primary formulas
DLMF 10.47.1 and 10.50.1; at kR>0 the latter rules out a zero of
h_l^(1)=j_l+i y_l. Thus no real-frequency denominator is suppressed.
The complete sphere map, its fixed-degree conventions and large-degree
control are also derived in ccec61f8b1a236b2 proof Section 1.

For this derivative set v_j(z)=P_+(z)g_j with g_j FROZEN at its value
above. Apply bilinear Green on A_R to v_i and partial_z v_j.
The derivative has zero Gamma_+ trace; at S_R differentiate the EXACT
outgoing boundary map. Its term containing the differentiated sphere
trace cancels by reciprocity of that map. The result is

    b_Gamma(g_i,Lambda_+'(a)g_j)
       =integral_A_R v_i v_j
                         +R^2 sum_(l,m) d_l'(a)b_i,lm b_j,lm. (5.3c)

The sphere traces are smooth, and the d_l' have at most polynomial
growth (also obtained from (5.3b) and the full sphere expansion), so
the series is absolutely convergent. Every angular degree is kept.
For l=0 the multiplier is i/(2k), checking the outgoing-tail sign.
Combining (5.3a)--(5.3c) evaluates every entry in (5.3) as

    mathsfS'_ij=-sum_(lambda_n!=a) lambda_n^2/(lambda_n-a)^2 h_i,n h_j,n
                -integral_A_R v_i v_j
                -R^2 sum_(l,m) d_l'(a)b_i,lm b_j,lm.       (5.3d)

These are bilinear products, with no hidden conjugates or sign assigned
to the entire exterior sum. This finite-annulus formula pays the whole
radiation derivative and complete inner regular response explicitly.

Set

    mathsfA=Re mathsfS,   mathsfR=-Im mathsfS>0,
    mathsfA'=Re mathsfS'.

These are real symmetric matrices. Taking the real part in (5.2)
therefore evaluates the mixed derivative on the actual source as

    Re Sigma'(a)+X^*mathsfA'X
       =||G^(-1/2)mathsfA X||^2
                       -||G^(-1/2)mathsfR X||^2.   (5.4)

This identity includes both real quadratures of X. Indeed a real
symmetric quadratic of X=X_R+iX_I is the sum of its X_R and X_I
quadratics; their cross term cancels. It is not legitimate to replace
the product in (5.2) by mathsfS^*G^(-1)mathsfS: for complex X this
would also add an unjustified imaginary-commutator contribution.

Here is a precise test of a chosen sign implementation. The lossless
Schur comparison would ask, after paying the COMPLETE regular
derivative term, for

    Re Sigma'(a)+X^*mathsfA'X
                         >=||G^(-1/2)mathsfA X||^2. (TEST)

TEST is strictly incompatible with these SAME physical source rows.
No alternative density or abstract scalar spectral measure is needed.
Let

    delta_R=det(mathsfR)/(tr mathsfR)^(m-1)>0.

Since M>0, X!=0, and (4.1) applies to mathsfR, the actual defect obeys

    Re Sigma'+X^*mathsfA'X-||G^(-1/2)mathsfA X||^2
       =-||G^(-1/2)mathsfR X||^2
       <=-delta_R^2 M/(tr G)^2<0.                  (5.5)

The inequalities use G^(-1)>=(tr G)^(-1)I and
||X||^2=c^*G^(-1)c>=M/(tr G). This is an explicitly bounded
radiative deficit from the complete finite reduction, rather than an
unquantified warning about a spectral finite part. Sections 6--7 check
that the two new actual-source constraints leave it strictly nonzero.

There is also a direct variational diagnostic before finite reduction.
If H_form(g)=ell(g,Hg), the actual complementary row says
QHg_0=iQDg_0. Along an affine variation h in Q mathcalH its derivative
is 2 Re ell(h,iQDg_0). Taking h=iQDg_0 gives
2||QDg_0||_ell^2. Unless that vector is zero, the actual gluing trace
is not even stationary for H_form on T^*g=c. If it is zero, any
negative direction of QH Q still prevents a minimum. No assertion
that QDg_0 is always nonzero is needed or made: the strictly negative
finite resonant radiation defect (5.5) holds in either case.

Thus the valid comparison to pursue is the signed real interval
(4.3) and the signed difference (5.4), not a minimization of H alone.
A sign for Re Sigma' itself is NOT established, because both
mathsfA^2 and the complete mathsfA' remain. TEST is the specific
rejected estimate, not an impossibility claim about all comparisons.

## 6. Reconstructing A2's BOTH-quadrature condenser source checks

Here the same X_R and L_0 are used, so their costs can be compared
without identifying different kernels. Write

    p^(-1)u=v_R+i v_I,
    alpha=Re(conjugate(p)r),  beta=Im(conjugate(p)r).

The zero extensions of v_R,v_I belong to H_0^1(X_R) and vanish on
Gamma_+. The gauge PDE, including the full outer source, is

    -Delta v_R=-2k partial_d v_I+alpha delta_Gamma+,
    -Delta v_I= 2k partial_d v_R+ beta delta_Gamma+. (6.1)

Gamma_- remains the boundary of X_R, with the complete inner normal
response of each positive potential. It is not a deleted interior
source. Testing the shell equation and its bilinear gauge equation,
using (u,partial_d u)=0 from the full variational eigenspace, gives

    ||grad v_R||^2=||grad v_I||^2=aM,
    integral grad v_R.grad v_I=0.                 (6.2)

Let P_grad project real L2(X_R;R3) onto gradients of H_0^1(X_R).
This range is closed by Poincare. With R_0=(-Delta_D,X_R)^(-1),
the volume potentials Z_R=R_0(2k partial_d v_R) and
Z_I=R_0(2k partial_d v_I) have gradients
-2kP_grad(v_R d), -2kP_grad(v_I d). Equation (6.1) is
v_R=Y_alpha-Z_I, v_I=Y_beta+Z_R. Each v quadrature is energy
orthogonal to every Y_sigma because its complete Gamma_+ trace is
zero. Consequently for EVERY real t=(t_1,t_2), with
z_t=t_2 v_R-t_1 v_I,

    Q_0(t_1 alpha+t_2 beta)
       =4a[||z_t||^2-||(1-P_grad)(z_t d)||^2]
                                                  -aM|t|^2. (6.3)

This rederives A2 continuation01 (C1.10), including its cross term.
It is not enough to check beta alone.

Let eta be the positive condenser function of trace one on ALL
Gamma_+, zero on Gamma_- and S_R, and Cap=||grad eta||^2.
Pairing eta with Y_sigma gives integral sigma. Cauchy--Schwarz and
the exact original source integral int conjugate(p)r=-F(d) give

    (t_1 Re F(d)+t_2 Im F(d))^2/Cap
                              <=Q_0(t_1 alpha+t_2 beta).  (6.4)

Put S_R^vol=||(1-P_grad)(v_R d)||^2 and
S_I^vol=||(1-P_grad)(v_I d)||^2. These are positive: if a compact
nonzero quadrature times d were a global gradient after zero extension,
commuting derivatives would make that quadrature constant on transverse
planes, hence zero by compact support. Equation (6.2) excludes zero.
Adding both diagonal cases yields

    Q_0(alpha)+Q_0(beta)=2aM-4a(S_R^vol+S_I^vol),
    |F(d)|^2/Cap+4a(S_R^vol+S_I^vol)<=2aM,
                     M>|F(d)|^2/(2a Cap)>0.         (6.5)

The full real-combination matrix (6.3), not just the last scalar
consequence, is retained as a restriction on the original c.

It is important that multiplying a surface source by p is not an
isometry of Q_0. Its entire cost can nevertheless be bounded here.
Zero extension into B_R and one-dimensional integration on lines give
||v||_2<=2R||grad v||_2 for v in H_0^1(X_R). Thus

    ||grad(p v)||_2<= (1+2kR)||grad v||_2.

The same bound holds for p^(-1); duality gives, with J_R=(1+2kR)^2,

    Q_0(sigma)/J_R<=Q_0(p sigma)<=J_R Q_0(sigma).

For the ACTUAL sigma=alpha+i beta, r=p sigma=T_b c. Since Q_0 is
real symmetric its complex squared norm is Q_0(alpha)+Q_0(beta).
Therefore the positive matrix G in the Schur construction obeys the
fully paid actual-source comparison

    |F(d)|^2/(J_R Cap)<=c^*G c
       <=J_R[2aM-4a(S_R^vol+S_I^vol)]<2a J_R M,
    ||X||^2=c^*G^(-1)c>M/(2aJ_R).                 (6.6)

The last inequality uses (c^*Gc)(c^*G^(-1)c)>=M^2.
No source-norm equivalence constant has been left unspecified.

In particular A2's positive constraints cannot remove the strict
radiative deficit in (5.5). They strengthen its source check to

    Re Sigma'+X^*mathsfA'X-||G^(-1/2)mathsfA X||^2
       <-delta_R^2 |F(d)|^2/[2a Cap (tr G)^2]<0.    (6.7)

The full inner-wall condenser and the same original measured forward
coefficient appear in this evaluated incompatibility. This use does
not import A1's separate demodulated resonant defect or claim a
contraction of the physical matching map.

## 7. MAIN08's complete bilinear force, reconstructed on r=T_b c

This is the physical, unmodulated U-forced trace; r is never replaced
by alpha, beta, or a chosen resonant vector. For a real constant e
apply unconjugated Green to U_+ and partial_e U_+ in the complete
own exterior. Its fluid normal is -nu_+ on Gamma_+. Since U_+=0,

    integral_Gamma+ (e.nu_+)r^2
       =-W_R(U_+,partial_e U_+),
    W_R(v,w)=integral_S_R(v partial_R w-w partial_R v).

For an outgoing compact-source field z, the plane term obeys
W_R(p,z)=-F_z(-d); this follows directly from the complete Green
representation with (Delta+k^2)Phi=-delta. Also
F_(partial_e s)(omega)=ik(e.omega)F(omega). The two mixed plane terms
in W_R(U_+,partial_e U_+) therefore each give ik(d.e)F(-d).
The outgoing/outgoing term tends to zero and is radius independent
outside an enclosing sphere, hence is zero. Thus the whole vector is

                 integral_Gamma+ nu_+ r^2=-2ikF(-d)d.       (7.1)

This is exactly MAIN08 (M8.2), with its material-normal sign. Its
complex square is different from the accepted complete force

    integral_Gamma+ nu_+ |r|^2
          =-2gamma k integral_S2(d-omega)|F(omega)|^2.      (7.2)

Both are imposed on the SAME physical c in our reduction. For example,
define the real symmetric matrices of full resonant traces

    (K_e)_ij=integral_Gamma+ (e.nu_+)t_i t_j.

Their source constraints are, with every resonance retained,

    c^T K_e c=-2ikF(-d)(e.d),
    c^* K_e c=-2gamma k integral e.(d-omega)|F|^2.   (7.3)

No conjugate is inserted into the first row. Let Fwd be minus the
longitudinal value in (7.2), let b0=-2ikF(-d), and write c=c_R+i c_I.
For e=d the three actual real quadratic rows are

    c_R^T K_d c_R=(-Fwd+Re b0)/2,
    c_I^T K_d c_I=(-Fwd-Re b0)/2,
    c_R^T K_d c_I=Im b0/2.                         (7.4)

Thus the two real source quadratures are explicitly kept when (5.4)
is tested. No one-phase eigenfunction replacement is compatible with
the actual exterior source in general.

For a useful nondegeneracy check, put z=(Re r,Im r)^T and

    Q_+=integral_(d.nu_+>0)(d.nu_+)zz^T,
    Q_-=integral_(d.nu_+<0)(-d.nu_+)zz^T.

Each is positive definite for the actual plane response. The maximum
and minimum of d.x on the bounded material give open wall patches
with the indicated signs. A zero real quadratic would make one real
phase of r vanish on that patch; that phase of U_+ already has zero
Dirichlet data. Zero Cauchy extension across the smooth patch, followed
by interior continuation on connected G_+, makes that phase zero
everywhere. Its coefficient-one sine/cosine plane at infinity forbids
this. Therefore c_R and c_I are linearly independent. This is only a
source audit; it does not dispose of higher shell multiplicity.

Equations (7.3)--(7.4) constrain c, but are moments of the ORIGINAL
density r. The radiative matrix mathsfR instead concerns the fully
constructed forced traces L e_i. Identifying their far fields with
F, or identifying K_d with mathsfA', would not follow from either
force law. Their only shared input asserted here is the SAME c and
the same original complete geometry. For every nonzero c satisfying
these source checks, the paid defect (5.5), strengthened by (6.7),
is still strictly negative.

## 8. Outcome, changed comparison, and exact remaining boundary

There are two concrete outputs.

First, (4.3)--(4.4) bound Re Sigma(a+i0) by explicitly specified
finite determinant expressions, with the whole positive complement
given by the convergent series (3.4). Negative and zero blocks enter
through (3.5)--(3.6); (2.5) pays every inner regular shell mode and
(2.6), (3.3) pay the entire outer radiation. Formula (4.5) is the
corresponding actual forward disk bound. These are fixed-geometry
bounds, not bounds obtainable from the one measured column alone.

Second, the specific lossless Schur sign comparison TEST is refuted
on the actual affine source rows themselves: the exact real mixed
derivative has the strictly negative radiative deficit (5.5), and
A2's BOTH-quadrature condenser constraint makes the measured-source
lower size (6.7) available. MAIN08's bilinear force has been rebuilt
as the extra physical coefficient rows (7.3), not used as a surrogate
for the forced response. No physical counterpair or new incident
data is part of this incompatibility.

The change in comparison is substantive: one must compare the full
finite signed matrix mathsfA G^(-1)mathsfA-mathsfR G^(-1)mathsfR
with the COMPLETE mathsfA', or sharpen the real interval (4.3) on
c subject to BOTH (6.3)--(6.4) and (7.3). Replacing that product by a
Hermitian square, dropping radiation, deleting I_0, or minimizing
only the real gluing form is not a lawful implementation.

No sign for Re Sigma, Re Sigma', or a contradictory bound on B_f(k,d)
has been obtained. The interval constants can be large; none is
claimed controlled by the given F alone. The first genuinely unpaid
step is a source-specific comparison between these explicitly
constructed finite regular/derivative matrices and the two actual
source constraint families, strong enough to exclude their joint
physical solution. The completed calculation does not supply that
opposite bound, nor a general impossibility theorem for other methods.

All new mathematics remains AUTHOR/UNVERIFIED. No native call was
submitted. General N/X/CB/SC remain OPEN. The old D1 proof versions,
their source ledgers and the original main Goal/account/stage records
are preserved; no new budget or stage is created by this return.
