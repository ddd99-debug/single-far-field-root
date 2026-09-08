# Integrated extension: moving radial ranges and the physical pure trace

This extension uses the definitions and full elementary J14v2 proof included immediately before it in the complete request. In particular the actual moving fields are auxiliary-incidence fields with real-root candidate boundaries; their imaginary traces need not vanish. The physical pure-plane assertions below concern a different field, explicitly defined as the actual sound-soft solution of an inner obstacle. No numerical observation is a premise.

# lemma lem:holomorphic-radial-fibers

## statement

Retain J14's real parameter delta, A_delta=a+delta, B_delta=b+delta, rho_delta=A_delta/B_delta, eta_delta=log(B_delta/A_delta), P_delta and L_delta. Fix real s,sigma. Let X=H^s_sigma and Y_delta=H^s_(sigma+eta_delta), with complex or real scalars as appropriate. For real delta let

    (J_delta y)_l=exp(eta_delta l)y_l.

Then J_delta:Y_delta->X is an isometry. On a sufficiently small real interval, J_delta P_delta and its inverse are uniformly bounded complex diagonal operators on X, and extend holomorphically in operator norm to a common complex delta disk. The real operator J_delta L_delta is real analytic in bounded-operator norm on the real X, with a holomorphic extension to its complexification. No inverse for this coupled operator is asserted.

For positive concentric radii r1<r2<r3 the outgoing transfers satisfy

    P_(r2,r3) P_(r1,r2)=P_(r1,r3),
    log(r3/r2)+log(r2/r1)=log(r3/r1).

These are sequence-space conclusions for arbitrary real widths. For positive input width the corresponding sequences are actual analytic spherical traces; the finite-polynomial physical interpretation of L_delta is the one proved in J14.

## proof

The isometry is the termwise norm identity. J14 proves h_l(r)=-i d_l r^(-l-1)z_l(r), with z_l converging to 1 uniformly on each compact complex radial set. Therefore

    (J_delta P_delta f)_l
      =rho_delta z_l(B_delta)/z_l(A_delta) f_l.                 (M1)

Choose a small complex delta disk so A_delta,B_delta avoid zero. On the resulting two compact radial disks, all sufficiently large z_l lie within 1/2 of 1. Each of the finitely many remaining z_l is nonzero at the positive real center; shrink the delta disk to avoid their zeros too. Both z_l(B_delta)/z_l(A_delta) and its reciprocal are then bounded uniformly in l and delta. The same holds for rho_delta and its reciprocal. Thus the multipliers in (M1), and their inverses, form uniformly bounded holomorphic scalar families on that disk.

To justify holomorphy in operator norm, take any smaller disk about any interior parameter. The scalar Cauchy estimates bound every Taylor coefficient uniformly in l by C R^(-n). The resulting diagonal operator Taylor series converges in operator norm on disks of radius less than R and equals (M1) coefficientwise. This proves the claimed operator holomorphy, including that of the inverse.

For L_delta use J14's exact finite-band formula

    L_delta/c_(a,delta)
       =-D_I-D_R Q_a+Q_b D_R-Q_b D_I Q_a.                     (M2)

Here Q_j=u_j+w_jY, multiplication by Y has bandwidth three, and D_R,D_I are the real and imaginary parts of the diagonal P_delta. To complexify, put p_l^#(z)=overline(p_l(overline z)) and replace Re p_l, Im p_l by (p_l+p_l^#)/2 and (p_l-p_l^#)/(2i). Since rho_delta is real on the real axis, both p_l and p_l^# equal rho_delta^(l+1) times uniformly bounded holomorphic factors on a common small disk. The coefficients c_j,u_j,w_j have holomorphic extensions there: use the real-analytic continuations of j_l,y_l, sine and cotangent and shrink the disk to avoid the finitely many denominators. The logarithm eta_delta has its branch real at zero.

In any term of matrix (M2), an output index m differs from its transfer index l by at most six. Multiplication by exp(eta_delta m) therefore converts the degree-dependent factor rho_delta^(l+1) to the bounded fixed-offset factor rho_delta exp(eta_delta(m-l)). The matrix retains finite bandwidth. Conjugating by the fixed X weights adds factors exp(sigma(m-n))((1+m)/(1+n))^s, uniformly bounded on each of the finitely many offsets m-n. Thus every band is a weighted shift with uniformly bounded holomorphic weights on a common disk. Apply the same Cauchy-series argument, then sum the finitely many bands. This proves real analyticity on the real space and the asserted complexification. It proves boundedness, without injectivity, surjectivity or an inverse estimate.

The composition identity follows in each degree by cancellation of h_l(r2), and the logarithmic identity is elementary. The width is moved with the output space; J_delta is not a bounded identification between two fixed equal-width physical spaces. Thus this calculation does not contradict J14. For clarity, positive-width sequences are actual analytic traces as follows. The recurrence gives the generating function sum_l P_l(z)t^l=(1-2zt+t^2)^(-1/2) near t=0. On a closed Bernstein ellipse of width theta<sigma, its zeros in t have modulus at least exp(-theta). Choose theta<theta'<sigma and use the branch equal to 1 at zero. Cauchy's coefficient estimate on |t|=exp(-theta') gives |P_l(z)|<=C exp(theta' l), uniformly on that ellipse. Cauchy-Schwarz with the input weights proves normal convergence of the angular series on each smaller ellipse; the polynomial factors from the normalization psi_l and any fixed s are absorbed by exp(-(sigma-theta')l). This justifies the stated positive-width physical trace interpretation. Only the sequence identities are used in the norm conclusions.

# lemma lem:outgoing-spherical-data-and-uniqueness

## statement

At wavenumber one, an actual smooth outgoing Helmholtz field outside a sphere r=R has radial coefficients b_lm h_l(r). A smooth Dirichlet trace f on that sphere has an actual outgoing extension with coefficients f_lm h_l(r)/h_l(R). A classical outgoing Helmholtz field in a connected smooth obstacle exterior, smooth to the boundary and with zero Dirichlet trace, is zero. Consequently the physical exterior Dirichlet solution, whenever it exists, is unique.

These statements apply to the exterior of any obstacle in the original admissible class. For fields on three strictly nested smooth admissible exterior domains, the Dirichlet trace transfer composition identity holds whenever the indicated outgoing Dirichlet solutions exist.

## proof

Choose a real orthonormal spherical harmonic basis for normalized area d omega/(4pi). Angular projection of the PDE gives the radial ODE for each degree. Its independent solutions are j_l,h_l, by their nonzero Wronskian. The scalar outgoing condition eliminates the incoming exponential in j_l and leaves a multiple of h_l. Conversely, the extension from smooth f converges on every compact exterior annulus, with all derivatives, by the Hankel formula and rapid coefficient decay. Here are also uniform bounds at infinity to justify actual radiation, instead of only modewise radiation.

In the finite Hankel formula the sum of the absolute values of its polynomial terms at r>=R is at most d_l R^(-l) exp(R). This follows by reversing its finite sum as in J14 and using 0<=alpha_(l,j)<=1. Also R|h_l(R)|=d_l R^(-l)|z_l(R)|, and inf_l |z_l(R)|>0. Hence

    r |h_l(r)/h_l(R)|<=C_R,
    r |(partial_r-i)(h_l(r)/h_l(R))|
          <=C_R(l+1)/r,               r>=R.                  (M3)

For the second inequality differentiate each term exp(ir)r^(-m-1); its remaining factor is -(m+1)/r, with m<=l. Summing against the rapidly decreasing coefficients of f and polynomially bounded spherical harmonics proves uniform O(1/r) decay and the Sommerfeld condition. Derivative convergence on compact annuli follows similarly from finite radial differentiation and the radial ODE.

For uniqueness, integrate Green's identity between the obstacle boundary and a large enclosing sphere. Zero inner trace implies that the imaginary part of the outer flux is zero. If f_lm are the outer trace coefficients, its outgoing normal derivative coefficients are h_l'(R)f_lm/h_l(R). The Wronskian proved in J14 gives

    Im(h_l'(R)/h_l(R))=1/(R^2|h_l(R)|^2)>0.

Thus the imaginary flux is a sum of nonnegative multiples of |f_lm|^2 and can vanish only when all coefficients vanish. The field vanishes outside the sphere by its outgoing expansion. We use the standard interior identity theorem for the constant-coefficient Helmholtz equation in its exact form: a distributional solution of (Delta+1)w=0 on a connected open set is real analytic there, and if it vanishes on a nonempty open subset then it vanishes throughout. The exterior is connected by admissibility, so it vanishes everywhere. This elementary elliptic identity theorem is the only unique-continuation fact needed here.

Finally, the outgoing extension from the first surface restricted beyond the second has the prescribed trace there. Uniqueness identifies it with the second extension. Restricting to the third gives the composition identity. No quantitative inverse between nonspherical analytic trace spaces follows from this identity.

# definition def:pure-physical-residual-and-conditional-derivative

## statement

Return temporarily to the original k>0 and direction d. Let p(x)=exp(ik x dot d) with coefficient one. Let D_- be an admissible obstacle and D_+ a second admissible obstacle with closure(D_-) contained in D_+ and positive separation between the boundaries. Let Gamma_+=partial D_+, and let U=U_(D_-,p) be the actual physical sound-soft solution of the inner obstacle. Define the pulled-back complex trace residual R(D_-,Gamma_+)=U|Gamma_+.

Consider a differentiable family of such configurations. At time zero assume the inner and outer boundary parametrizations have respectively the purely normal real velocities h_- nu_- and h_+ nu_+. The normals point from the respective enclosed domains into their exteriors. Assume explicitly that the physical fields are differentiable on fixed compact subsets of the inner exterior, their Eulerian derivative V is an outgoing Helmholtz field, and their material inner-boundary traces are differentiable with the chain rule and classical boundary traces for V and grad U. These are conditional differentiability hypotheses, not a conclusion of an analytic inverse theorem.

Write g_-=partial_(nu_-)U and g_+=partial_(nu_+)U|Gamma_+. Let E_- denote the outgoing Dirichlet solution operator wherever used, and P_(-,+) its trace on Gamma_+. Then

    DR[h_-,h_+]=-P_(-,+)(g_- h_-)+g_+ h_+.                   (P1)

If R=0, the two distinct admissible obstacles have exactly identical full complex far fields for the same coefficient-one p.

## proof

The incident field is fixed. Differentiating the PDE gives (Delta+k^2)V=0. Differentiating U_t(x_t)=0 on the moving inner boundary gives V+h_- g_-=0 there. By the explicit outgoing derivative hypothesis and exterior uniqueness (the preceding proof scales to k), V=E_-(-g_-h_-). The ordinary chain rule at the moving outer surface gives dot R=V|Gamma_++g_+h_+, which is (P1). In particular the outer-motion term remains present when R is nonzero.

If R=0, restriction of U to the exterior of D_+ satisfies the same PDE, zero outer boundary trace, and U-p is outgoing. Uniqueness identifies this restriction with the physical total field of D_+ for the exact same incidence. The scattered fields coincide on that exterior, so their full complex far fields coincide in the fixed common normalization. Strict inclusion makes the obstacles distinct. This is a sufficient nested construction and is not asserted to represent every possible equal-data pair. No such zero of R has been constructed in this proof.

# lemma lem:conditional-real-root-elimination-and-taylor-identity

## statement

Under the preceding differentiability hypotheses, express fields in a fixed phase coordinate tilde U=exp(-i theta)U=A+iB, where theta is a fixed real scalar. This is a coordinate convention and does not alter the physical incident wave p. Use tilde g_j=exp(-i theta)g_j. Suppose A=0 on the specified enclosing surface Gamma_+ and c_+=partial_(nu_+)A is nowhere zero. If the varying outer surface is chosen as the nearby real zero of A, its velocity and remaining imaginary-trace derivative are

    h_+=Re[P_(-,+)(tilde g_- h_-)]/c_+,
    L_ph h_-=-Im[P_(-,+)(tilde g_- h_-)]
            +(partial_(nu_+)B/c_+)Re[P_(-,+)(tilde g_- h_-)].  (P2)

The nearby real-zero surface exists locally for a sufficiently small C^1 perturbation of the real field on a compact tubular neighborhood, by the scalar implicit theorem; no such starting surface for the concrete pure ball pair is assumed here.

For any C^1 residual map F:X->Y on an open subset of real Banach spaces, at x and v=T F(x) with the entire segment x-sv inside the domain,

    F(x-v)=(I-DF(x)T)F(x)
              +integral_0^1 [DF(x-sv)-DF(x)](-v) ds.          (P3)

This formula does not identify the first term with a spectral tail.

## proof

Complex linearity of the outgoing solution operator permits multiplication by the fixed phase. Compactness of Gamma_+ and nonvanishing of c_+ give a positive lower bound for |c_+|. In tubular normal coordinates, the one-variable implicit theorem with uniform derivative bounds gives the unique small normal root on each fiber; uniqueness makes the local roots consistent. This constructs a smooth nearby graph when the perturbing field is smooth. Differentiating its real zero condition in (P1) gives the first line of (P2). Substituting into the imaginary part gives the second line. The construction is conditional on the stated starting real-zero surface and its nonzero derivative. It is not provided for the saved pure ball pair by J14's auxiliary roots.

For (P3), integrate d/ds F(x-sv)=DF(x-sv)(-v) and add and subtract DF(x)(-v). No inversion, truncation or commutation identity is used. The Banach map assumption is explicit; a varying analytic-scale implementation needs its own compatible domains and estimates.

# lemma lem:full-incoming-functional-and-cauchy-gap

## statement

Use dimensionless y=kx, so the PDE is (Delta+1)V=0 and the pure incident field is exp(ir mu). Let V be an actual smooth Helmholtz field on the entire exterior r>=R>0. In a real harmonic basis phi_lm orthonormal for normalized spherical area, let f_lm,g_lm be the Dirichlet and radial derivative coefficients at R, and define

    Lambda_(R,lm)(V)=i R^2[h_l(R)g_lm-h_l'(R)f_lm].          (P4)

These are exactly the coefficients a_lm in the radial solution a_lm j_l(r)+b_lm h_l(r). In particular, if V-exp(ir mu) is outgoing, then for every l,m

    Lambda_(R,lm)(V)=i^l phi_lm(d).                          (P5)

Choose the normalized zonal degree-one function psi_1=sqrt(3)mu and write Lambda_R for that component. Then Lambda_R(V)=i sqrt(3). For the fixed auxiliary U_0=f_0+i v f_3P_3, or any constant complex multiple thereof, Lambda_R(U_0)=0. Every such pure V therefore obeys, with E=V-U_0,

    (||E(R,.)||_2^2+||partial_r E(R,.)||_2^2)^(1/2)
      >= c_R:=sqrt(3)/(R^2 sqrt(|h_1(R)|^2+|h_1'(R)|^2))>0. (P6)

All angular modes and arbitrary distributed or infinite outgoing fields are allowed. The assumptions require an actual full exterior field, not formal Cauchy data. Every physical pure-plane obstacle field with the obstacle strictly inside r=R satisfies them.

## proof

Project the actual PDE on a harmonic. The nonzero Wronskian implies the stated unique radial decomposition. Because j_l h_l'-j_l' h_l=i/r^2, substitution into (P4) gives a_lm exactly. Every outgoing addition has zero a_lm by the preceding spherical lemma.

For completeness the plane's Legendre expansion is

    exp(ir mu)=sum_(l>=0)(2l+1)i^l j_l(r)P_l(mu).             (P9)

It follows directly by inserting Rodrigues' formula for P_l into its integral projection and integrating by parts l times; the boundary terms vanish because (mu^2-1)^l has zeros of order l. Expanding the remaining exponential in powers, the beta integrals give

    j_l(r)=r^l/(2l+1)!! sum_(m>=0)
       (-r^2)^m/[2^m m! product_(q=1)^m(2l+2q+1)].           (P10)

One can also identify this series by the radial ODE recurrence and its leading coefficient. It converges normally on compact radial sets and gives the same regular solution j_l as the elementary Hankel formula. This proves the projection identity and its convergence. Rotational invariance of the harmonic projection kernel, with its diagonal value 2l+1 for normalized area, gives the addition formula sum_m phi_lm(omega)phi_lm(d)=(2l+1)P_l(omega dot d); hence (P5). In particular, direct integration against sqrt(3)mu gives the coefficient i sqrt(3)j_1(r).

U_0 has only angular degrees zero and three, so its degree-one functional is zero. Cauchy-Schwarz in the product of the two angular L2 spaces, with ||psi_1||_2=1, bounds |Lambda_R(E)| by R^2 sqrt(|h_1|^2+|h_1'|^2) times the left side of (P6). Its value is sqrt(3), proving the positive lower bound. This uses no restriction on other angular coefficients.

# lemma lem:shrinking-cap-test

## statement

Under the preceding hypotheses, let C_n be any measurable subsets of the Cauchy sphere with normalized areas alpha_n->0. For E_n=V_n-U_0 write epsilon_n for the combined Dirichlet/Neumann L2 norm on the complement of C_n, and suppose the essential supremum of (|E_n|^2+|partial_r E_n|^2)^(1/2) on C_n is at most M_n. Then

    M_n sqrt(alpha_n)>=sqrt(max(c_R^2-epsilon_n^2,0)).        (P7)

Thus epsilon_n->0 is incompatible with a uniformly bounded M_n. A cap shape, connectedness or rotational symmetry is unnecessary.

## proof

Split the full norm squared across C_n and its complement. It is at most epsilon_n^2+alpha_n M_n^2 and at least c_R^2 by (P6). Rearrange. This excludes closing an approximation to this fixed auxiliary full collar with bounded Cauchy error on a shrinking seam. It does not exclude other target fields, nonvanishing complement errors or uncontrolled limits.

# lemma lem:actual-pure-ball-residual

## statement

At the exact radii a,b of J14 let U_a be the physical coefficient-one plane-wave solution for the ball of radius a. In the normalized zonal basis its exact expansion, inner derivative, and positive outer residual component are

    U_a(r,mu)=sum_(l>=0)i^l sqrt(2l+1)
                 [j_l(r)-j_l(a)h_l(r)/h_l(a)]psi_l(mu),
    (g_a)_l=-i i^l sqrt(2l+1)/(a^2 h_l(a)),
    |(U_a(b,.))_1|=sqrt(3)(b-a)/(b^2 sqrt(1+a^2))>0.         (P8)

Set g_b=partial_r U_a(b,.) and P=P_(a,b). The full first correction equation for real radial graph velocities is

    U_a(b,.)-P(g_a h_a)+g_b h_b=0.                           (N)

No full correction is asserted to exist.

## proof

The series (P9), the smooth spherical outgoing extension and h_l(a)!=0 give the displayed field with zero trace at a. It has precisely the pure incident plane and an outgoing remainder, so uniqueness identifies it as U_a. Differentiation and the Wronskian give the coefficient of g_a. These operations converge with all derivatives on compact exterior collars: (P10) and the factorial normalization of h_l supply faster than exponential angular coefficient decay at each fixed r>=a.

Using j_1(r)=(sin r-r cos r)/r^2 and y_1(r)=-(cos r+r sin r)/r^2, and b-a=2pi, direct subtraction gives f_1(b)=(b-a)/(a^2b^2). Since

    j_1(b)-j_1(a)h_1(b)/h_1(a)=i f_1(b)/h_1(a),
    |h_1(a)|=sqrt(1+a^2)/a^2,

the degree-one trace magnitude is (P8). Equation (N) is exactly (P1) at this ball pair with the current residual moved to the left. In particular the auxiliary seed's zero traces have not been substituted for the actual pure residual.
