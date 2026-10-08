# A007 — independent full-source and variable-wall audit

AUTHOR candidate proof of the precise whole-field interface left open in A006 section 7. This is not a nonauthor verdict. All source and field domains are specified below. Combined with A006, this is a complete author candidate for an exact finite degree0/1 matching step, subject to independent reconstruction. It is not a full farfield near-root or CB/SC terminal result.

## 1. Norm and complete source bound

For an axisymmetric Legendre series v=sum_l v_l P_l, define

    ||v||_(s,eta;a)^2
      =sum_(l>=0) |v_l|^2/(2l+1) (1+l/a)^(2s) exp(2eta l/a).

Take integer s>=0, eta>=0 and a>=pi. The measure underlying the unweighted norm is (1/2)dt; the full-sphere norm is sqrt(4pi) times this norm. The scaled angular H1 norm (including a^-1 grad_S) is bounded by a fixed multiple of ||.||_(1,0;a), since l(l+1)/a^2<=2(1+l/a)^2.

The positive squared-Hankel polynomial gives the exact full source bound

    |q_l| <=(2l+1)/a min(1,a^l/(2l-1)!!).          (1.1)

For l>=1, (2l-1)!!>=l!>=(l/e)^l. Fix the explicitly defined integer

    C_eta=ceil(2 exp(1+eta/pi)).

For l>C_eta a, the combination of (1.1) and exp(eta l/a) is bounded by (2l+1)2^-l/a. For l<=C_eta a, simply use the first term of the minimum. Consequently the following explicit finite constant bounds the ENTIRE norm, uniformly in a:

    Q_(s,eta)^2=
      (C_eta+2)^2 (C_eta+2)^(2s) exp(2eta(C_eta+1))
      +(1/pi^2) sum_(l>=1)(2l+1)(1+l/pi)^(2s)4^-l,

    ||q||_(s,eta;a)<=Q_(s,eta).                    (1.2)

The positive series in this constant is elementary and convergent; for integer s it is a finite linear combination of sum l^r/4^l, obtainable by applying (x d/dx)^r to x/(1-x) at x=1/4. Thus it is a specified source constant, not a presumed PDE inverse. Every q_l of the unit plane is retained. No truncated incident wave is used.

## 2. Multiplication in this norm

In the orthonormalized Legendre coordinates, multiplication by P_j has a symmetric nonnegative matrix with entries

    M_(Ls)=C_(js)^L sqrt((2s+1)/(2L+1)).

It has l2 operator norm <=1 because it is multiplication by a function of absolute value <=1 in the physical angular L2 space. It is supported on |L-s|<=j. For w_l=(1+l/a)^s exp(eta l/a), w_L/w_s<=exp(eta j/a)(1+j/a)^s on that support. Entrywise positivity therefore implies

    ||P_j v||_(s,eta;a)
       <=exp(eta j/a)(1+j/a)^s ||v||_(s,eta;a).     (2.1)

The same statement for f_z has the additional factor rho=|z|_1 and uses j<=J. With J<=4sqrt(a), a>=pi and eta=10, it is bounded by rho M_s where

    M_s=exp(40/sqrt(pi))(1+4/sqrt(pi))^s.           (2.2)

This argument applies to the complete infinite sequence and to signed real controls. It does not require a selected source density, a low-mode solve or a bounded infinite-dimensional output inverse.

## 3. Uniform full radial continuation of the outgoing comparison fields

For real r>0 the positive polynomial for |r h_l(r)|^2 implies

    -(l+1)/r <=Re(h_l'/h_l)<=-1/r.

The real Bessel Wronskian gives

    Im(h_l'/h_l)=1/[r^2 |h_l(r)|^2]<=1.

On |r-a|<=1, a>=pi, it follows that

    |h_l(r)/h_l(a)|<=exp(2(l+1)/a),
    |h_l'(r)/h_l(r)|<=3(1+l/a).                   (3.1)

Higher derivatives satisfy

    |h_l^(d)(r)/h_l(a)|
       <=R_d(1+l/a)^d exp(2(l+1)/a)               (3.2)

for fixed finite d. An explicit sufficient recursion is R0=1,R1=3 and

    R_(d+2)=sum_(u=0)^d binom(d,u)
             [A_u R_(d-u+1)+B_u R_(d-u)],
    A_u=2 u! (3/2)^(u+1),
    B_u=(u+1)! (3/2)^(u+2)+indicator_(u=0).

This follows by differentiating h''=-(2/r)h'-(1-l(l+1)/r^2)h. Since r>=a-1>2a/3, the coefficient derivatives have the displayed upper bounds; powers of (1+l/a) can be safely increased to the total derivative order. The recursion can be enlarged harmlessly if a preferred derivative norm is used.

Hence an outgoing sphere field with boundary coefficients b_l has its dth radial derivative bounded on this annulus in the (s,0;a) norm by e^2 R_d ||b||_(s+d,2;a). The exponential weight lost is exactly a fixed amount, not an N-dependent omission of a tail. For r>=a the magnitude ratio is <=a/r; the usual complete outgoing solution exists on the entire exterior as well.

## 4. The incident seed is paid through its actual zero value and normal, not guessed holomorphy

The complete sphere total field U0 has U0(a)=0 and U0'(a)=q. Each coefficient obeys

    u_l''+(2/r)u_l'+[1-l(l+1)/r^2]u_l=0.

Let mu_l=1+l/a and consider the vector (mu_l u_l,u_l'). Its first-order coefficient matrix on |r-a|<=1 has norm at most 6mu_l. Gronwall's elementary integral inequality gives

    |u_l(r)|+|u_l'(r)| <=2exp(6mu_l)|q_l|.

Repeated use of the same radial equation gives for fixed d

    |u_l^(d)(r)| <=S_d mu_l^d exp(6mu_l)|q_l|,     (4.1)

where S0=S1=2 and the recursion of section 3, enlarged if necessary by a factor two, suffices. Thus all required seed derivatives have uniform (s,0;a) bounds in terms of the explicit Q_(s+d,6), and are controlled by Q_(s+d,10).

This is a legitimate explicit continuation of a KNOWN spherical field. The ODE solution and the original full sphere series agree for r>a by their value and derivative at a. The weighted estimates prove convergence, with every needed derivative, through the collar r>=a-1. We are not asserting that an arbitrary unknown scattering field exists inside its opponent's solid. The resulting comparison field is independently defined by this convergent series throughout the true exterior of every graph with |f|<1, where any center singularity lies inside both materials.

At r=a, the derivatives of U0 are bounded by finite radial-ODE multipliers times q with no exponential loss. Denote such explicit multipliers by S_d^0; their initial values are S1^0=1 and S2^0=2/pi, and the same differentiated ODE bounds generate all later ones. Using the larger S_d constants is sufficient for the base estimates too.

## 5. Complete comparison recursion and an explicit constant ledger

Set W0=U0. For m=1,...,4 define W_m as the FULL outgoing field with boundary

    b_m=-sum_(u=1)^m f^u/u! partial_r^u W_(m-u)(a).

All b_m have all angular degrees. There is no finite PDE solve here. For a convenient positive bound define recursively, for the finitely many s needed,

    B_m(s)=M_s^m S_m^0 Q_(s+m,10)/m!
       +sum_(u=1)^(m-1) M_s^u R_u B_(m-u)(s+u)/u!.

Equations (1.2),(2.1),(3.2) at the base sphere imply

    ||b_m||_(s,10;a)<=B_m(s) rho^m.                (5.1)

Every B_m(s) is obtained from a finite recursion and the explicitly summable source constants. For d<=6 and s<=2, the collar derivatives of W_m are bounded by

    V_(m,d,s)=e^2 R_d B_m(s+d), m>=1,
    V_(0,d,s)=e^6 S_d Q_(s+d,10), m=0,

times rho^m for m>=1. These formulas can be enlarged by sqrt(4pi) to switch from normalized angular measure to the ordinary sphere. All later constants below allow that fixed factor. No unknown response inverse enters (5.1).

## 6. Variable radial composition: explicit estimate, no hidden uniform pointwise bound

Uniform L2 norms on each sphere alone should NOT be silently treated as an L2 bound on a varying graph. Here it follows from an extra radial derivative. For any smooth V on the annulus and any r(omega) in [a-1,a+1], the identity

    V(r(omega),omega)=V(a,omega)+integral_a^(r(omega)) partial_r V(t,omega)dt

and Cauchy--Schwarz give a uniform angular L2 bound by the values of V at a and the annular L2 norm of partial_r V. Apply the same identity to a^-1 grad_S V. The graph chain rule additionally contains

    a^-1 grad_S [V(a+t f(omega),omega)]
      =(a^-1 grad_S V)(a+t f,omega)
        +t (partial_r V)(a+t f,omega) a^-1 grad_S f.

For Legendre modes |P_j'|<=j(j+1)/2, hence

    ||a^-1 grad_S f||infinity<=10rho

when J<=4sqrt(a) and a is sufficiently large. Thus the evaluated scaled H1 norm is bounded by a fixed combination of the fixed-radius scaled H1 norms of V and partial_r V, plus the ordinary L2 norms of partial_r V and partial_r^2 V. All are supplied by section 5. This calculation avoids Sobolev embedding constants that would grow as hidden powers of a.

## 7. The full fifth-order wall residual

Let V_f=U0+W1+...+W4. Expand each W_m radially at a through order 4-m. The coefficient of every total homogeneous degree 1,...,4 vanishes by the defining b_m recursion; degree zero is U0(a)=0. The exact remainder is the sum, m=0,...,4, of

    f^(5-m)/(4-m)! integral_0^1 (1-t)^(4-m)
                    partial_r^(5-m)W_m(a+t f,omega)dt.

The fields are actually defined on this entire collar by sections 3--5. The variable-composition estimate of section 6, the finite constants V_(m,d,s), and the product rule imply

    ||V_f(a+f(.),.)||_(scaled angular H1)<=C_E rho^5.  (7.1)

Only derivatives through radial order 7 and angular order 1 are needed if all evaluation estimates are made through the radial fundamental theorem; these are included by extending the explicit R_d,S_d recursion two steps beyond d=5. The constants B_m(s) are then evaluated only at finitely many s. For example, 10^6 times the sum of the corresponding V_(m,5-m,1), V_(m,6-m,1), V_(m,6-m,0), V_(m,7-m,0), divided by (4-m)!, is a safe explicit choice for C_E. Replacing individual V's by larger ones is allowed, but no a-dependent or inverse-operator quantity is hidden in this constant.

For rho<=4/a and large a, the graph has a/2<=r<=2a and |grad_S f|/a<=1/2. The induced surface measure and inverse metric then give

    ||E_f||_(H1(Gamma_f))<=10 a C_E rho^5.          (7.2)

This H1 norm uses the actual whole surface, not just a finite projected trace. The bound is the missing interface of A006, with C_wall=10 C_E. The incidence remains exactly the original unit plane because every W_m for m>=1 is outgoing.

## 8. Actual comparison error and candidate closure

The approximate V_f is Helmholtz on the complete new own exterior, has the original incident part, is smooth up to its whole graph wall, and has only an outgoing scattered part. Its difference from the unique actual field is therefore the genuine outgoing Dirichlet solution with trace -E_f. On these star-shaped graphs the directly proved Morawetz estimate of A005/B004 bounds its complete normal trace by a constant times ||E_f||_H1. Green's full farfield representation and area O(a^2) then give G-error <=C5 a^3 rho^5. All actual higher angular outputs are present in this argument.

Substitute (7.2) into A006 sections 7--8. Its exact finite-matrix inverse, actual source Newton center, Hessian gain, cubic/quartic bounds and Brouwer map now give an AUTHOR CANDIDATE proof of an exact degree<=1 match at one sufficiently large fixed integer n. The family is K_four(a), chosen only after fixing this n, with four fixed degrees and a closed coefficient ball; it is not B003's previous family. The inequalities choosing n involve only the displayed elementary constants and the explicit Hankel remainder/matrix bound. No model verdict, near-root or unknown inverse is used as a premise.

Independent proof reconstruction is still required. The conclusion is finite projected matching only; the unretained field is not asserted small, and increasing N in this same protected family is unproved. CB and SC remain UNRESOLVED.
