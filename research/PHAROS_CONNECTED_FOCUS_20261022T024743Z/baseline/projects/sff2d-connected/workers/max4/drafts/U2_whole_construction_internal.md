### 3.1 Explicit identification of the one finite construction

The following are the definitions in fact_id f5e1683a4b201c5b, specialized
to this fixed body; they are recorded to identify every retained coefficient.
Their existence, estimates, and global residual are that accepted result,
not separate author assumptions. Here I={d.nu<=0}, L_B=2pi, z=-i omega/2,
and the native normal variable y=t/epsilon^2 will be called y_o in Section 6.
The canonical normal variable in Section 4 is c_g y_o. The integer Q is
the full Poisson and shadow-transport order; L_GO is the reflected order.

Fix smooth real normal profiles zeta_*,eta_(1,*) on [0,1], equal
to one near 0 and zero near 1, with derivatives supported in
[theta,1-theta] for some fixed 0<theta<1/2. Fix a smooth profile
eta_base on [0,infinity), equal to one near zero and zero for
arguments at least 2. Let ell(s)=dist_(boundary B)(X(s),I).
Fix smooth real chi_base on [0,infinity), zero on [0,1] and one on [2,infinity),
and set
  zeta_b(t)=zeta_*(t/b_K), chi_N(s)=chi_base(N ell(s)),
  theta_K(s,t)=(1-chi_N(s))eta_base(Kt)
                                      +chi_N(s)eta_(1,*)(t/b_K).
For large K these are smooth periodic functions; every normal
factor is constant near the two normal endpoints where it is used.
For an operator P and multiplier h, [P,h]v=P(hv)-hPv.

Here are complete definitions of the finite coefficient fields.
At each g use sigma=u/epsilon, y=t/epsilon^2 and
  E_g(u)=exp(iK[d.g+u]), c_g=(2kappa_g(0))^(1/3),
  H_g=-partial_y^2+2kappa_g(0)y, E_(n,g)=a_n c_g^2.
Whenever a semigroup, inverse or projection is used, H_g is its
positive self-adjoint Dirichlet realization in L2(0,infinity),
with domain {v in H^2: v(0)=0, yv in L2}. Otherwise H_g denotes
the differential expression. Let Pi_g be its orthogonal ground
projection and Q_g=1-Pi_g; the L2 inner product is linear in its
second argument. Put A_epsilon=1+omega epsilon^2 kappa_g(epsilon sigma)y
and define L_j as the formal epsilon^j coefficient of
  L_epsilon=-omega^(-2)A_epsilon^(-1)partial_y(A_epsilon partial_y)
     -2i A_epsilon^(-2)partial_sigma
     +epsilon^(-2)(A_epsilon^(-2)-1)
     -epsilon^2 A_epsilon^(-2)partial_sigma^2
     +i omega epsilon^3 kappa_g'(epsilon sigma)y A_epsilon^(-3)
     +omega epsilon^5 kappa_g'(epsilon sigma)y
                                      A_epsilon^(-3)partial_sigma.
Thus P_K(E_g v)=E_g epsilon^(-4)L_epsilon v and
L_0=-2i(partial_sigma+zH_g). Define p_j and f_j as the formal
epsilon^j coefficients of, respectively,
  p_epsilon(sigma,y)=
   exp(i epsilon^(-3)[d.X_g(epsilon sigma)-d.g-epsilon sigma])
           exp(i omega epsilon^(-1)d.nu_g(epsilon sigma)y),
and p_epsilon(sigma,0). These formal singularities are removable
at a tangency. In particular
  p_0=exp(-i kappa_g(0)^2 sigma^3/6+i omega kappa_g(0)sigma y).

Let rho_(0,g)(y)=Ai(c_g y)/Ai(0). Define the local scattered
coefficients S_(g,j), for all finite j in succession, by
  F_(g,j)^S=(2i)^(-1)sum_(h=1)^j L_h S_(g,j-h),
  S_(g,j)(sigma)=-f_j(sigma)rho_(0,g)
       +integral_0^infinity exp(-z tau H_g)
          [F_(g,j)^S(sigma-tau)+f_j'(sigma-tau)rho_(0,g)]dtau.       (native C1)
For j=0 the sum is zero. The semigroup acts on the source in L2;
the nonzero-boundary lift is not in its Dirichlet domain. Equivalently
this is the entire-real tempered, normally decaying real-frequency
solution of
  L_0 S_(g,j)=-sum_(h=1)^j L_h S_(g,j-h), S_(g,j)(sigma,0)=-f_j(sigma).
In the normalization x=c_g^2 sigma/2, eta=c_g y its first field is
  S_(g,0)=-integral_R exp(iqx)Ai(q)
                          Ai(eta+omega^2 q)/Ai(omega^2 q)dq,
with outgoing oscillatory wall trace and Fourier convention
f(x)=integral_R exp(iqx)fhat(q)dq.

The launch data are defined from these same coefficients. Set
  G_(g,j)=p_j+S_(g,j), W_(g,0)=Ai(c_g y-a_1)/Ai'(-a_1)^2,
  T_(g,0)=exp(-z E_(1,g)sigma)W_(g,0), R_(g,0)=G_(g,0)-T_(g,0).
For j>=1, with lower T and R already defined, put
  F_(g,j)=(2i)^(-1)exp(z E_(1,g)sigma)sum_(h=1)^j L_h T_(g,j-h),
  r_(g,j)=(2i)^(-1)sum_(h=1)^j L_h R_(g,j-h),
  B_(Q,g)=z(H_g-E_(1,g))|_(range Q_g),
  Q_g W_(g,j)^part=sum_(v=0)^(deg F_(g,j))
                      (-1)^v B_(Q,g)^(-v-1)Q_g partial_sigma^v F_(g,j),
  Pi_g W_(g,j)^part=integral_0^sigma Pi_g F_(g,j)(r)dr,
  T_(g,j)^part=exp(-z E_(1,g)sigma)W_(g,j)^part,
  A_(g,j)=exp(2z E_(1,g))Pi_g(G_(g,j)-T_(g,j)^part)(2)
           +integral_2^infinity exp(z E_(1,g)r)Pi_g r_(g,j)(r)dr,
  W_(g,j)=W_(g,j)^part+A_(g,j),
  T_(g,j)=exp(-z E_(1,g)sigma)W_(g,j), R_(g,j)=G_(g,j)-T_(g,j).    (native C2)
The polynomial-zero sum is zero. Each W_(g,j) is a polynomial
in sigma with normal profiles. W_(g,j)(0) below is its polynomial
value at zero; it is not the value of the full total field at sigma=0.

The fixed-shadow transport uses u in [0,L_sh]. Suppress g in the
following displayed recursion and use that path's curvature. Set
  c(u)=(2kappa(u))^(1/3), E(u)=a_1 c(u)^2,
  H_u=-partial_y^2+2kappa(u)y,
  phi_u(y)=sqrt(c(u))Ai(c(u)y-a_1)/Ai'(-a_1),
  Pi_u v=phi_u <phi_u,v>, Q_u=1-Pi_u.
H_u has the same Dirichlet domain {v in H^2:v(0)=0,yv in L2}.
This ground profile has L2 norm one. Put D_epsilon=partial_u-zE(u)/epsilon,
A=1+omega epsilon^2 kappa(u)y and define T_r=[epsilon^r]T_epsilon by
  T_epsilon=-omega^(-2)A^(-1)partial_y(A partial_y)
      +epsilon^(-2)(A^(-2)-1)-2i epsilon A^(-2)D_epsilon
      -epsilon^4 A^(-2)D_epsilon^2+i omega epsilon^3 kappa' y A^(-3)
      +omega epsilon^6 kappa' y A^(-3)D_epsilon.                    (native C3)
In particular T_0=-omega(H_u-E(u)) and T_1=-2i partial_u.
For a chosen finite order Q, define a_(g,j)=b_j phi_u+q_j,
q_j perpendicular to phi_u, by the following triangular procedure.
Start q_0=0. For n=1,...,Q+1 solve
  b_(n-1)'=-<phi_u,partial_u q_(n-1)>
        +(1/(2i))sum_(r=2)^n <phi_u,T_r a_(g,n-r)>,
  b_(n-1)(0)=<phi_0,W_(g,n-1)(0,.)>.                            (native C4)
After this integration, if n<=Q, define
  F_n=2i partial_u a_(g,n-1)-sum_(r=2)^n T_r a_(g,n-r),
  q_n=-omega^(-1)(H_u-E(u))^(-1)Q_u F_n.                         (native C5)
The inverse is only on the orthogonal complement, with zero
Dirichlet trace. Empty sums vanish. No q_(Q+1) is retained.
In particular
  a_(g,0)(u,y)=sqrt(c(u)/c_g)Ai(c(u)y-a_1)/Ai'(-a_1)^2,
  partial_y a_(g,0)(u,0)=c(u)^(3/2)/(Ai'(-a_1)sqrt(c_g)).         (native C6)

For the illuminated field let T(u)=X'(u), mu(u)=d.nu(u)<0,
a(u)=-mu(u), v(u)=d-2mu(u)nu(u), F(u,l)=X(u)+l v(u),
J_r(u,l)=a(u)+2kappa(u)l. The analytic inverse ray charts used
below are the branches equal to (u,l)=(s,0) at X(s). On them set
  psi(F(u,l))=d.X(u)+l,
  A_0^r(u,l)=-sqrt(a(u)/J_r(u,l)),
  A_j^r(u,l)=i/(2sqrt(J_r(u,l)))
            integral_0^l sqrt(J_r(u,v))Delta_x A_(j-1)^r(u,v)dv,
                                                        1<=j<=L_GO. (native C7)
The square roots continue the positive root at l=0, Delta_x
is the Euclidean Laplacian expressed through that inverse chart,
and the integrals stay in the local analytic chart. Their values
agree on overlaps. The reflected outgoing normal sign is
partial_nu psi(s,0)=a(s)>0.

Here are the finite fields and their cutoffs. Choose finite orders
Q,L_GO, positive constants D,H and a fixed 0<delta<1/8, as provided
by the conclusion, and put
  rho_K=epsilon^(1-delta), Y_K=H(log K)^(2/3), h_K=epsilon^2Y_K.
Fix smooth real chi_n,rho_b on [0,infinity), equal to one near
zero, with chi_n=1 on [0,1], and both zero on [2,infinity).
At either tangency, on -5rho_K<u<3D epsilon log K, define
  g_(g,Q)(u)=p_c(u,0)-E_g(u)sum_(j=0)^Q epsilon^j f_j(u/epsilon),
  B_(g,Q)(u,t)=rho_b(Kt)g_(g,Q)(u),
  mathcalS_g=E_g(u)chi_n(y/Y_K)sum_(j=0)^Q epsilon^j S_(g,j)(sigma,y)
                                                         -B_(g,Q),
  mathcalG_g=p_c+mathcalS_g.                                      (native C8)
The lift B_(g,Q) has zero wall normal derivative. On the illuminated
arc at distance at least rho_K/4 from either tangency, set
  S_GO(s,t)=chi_n(t/h_K)exp(iK psi(X(s)+omega t nu(s)))
                sum_(j=0)^L_GO K^(-j)A_j^r(X(s)+omega t nu(s)).       (native C9)
This definition is needed only for t<=2h_K, inside the inverse
ray charts; set it equal to zero above that range. On each complete
directed shadow arc define
  C_g(u,t)=chi_n(y/Y_K)
       exp(iK[d.g+u]-z N integral_0^u E(v)dv)
                         sum_(j=0)^Q epsilon^j a_(g,j)(u,y).      (native C10)
Fix a smooth beta on R, equal to one for x<=3/4 and zero for
x>=7/8, and set beta_g(s)=beta(Gamma_g(s)/A_sh),
  C_sh=sum_(g=g_1,g_2) beta_g C_g.

Choose smooth cutoffs h_g on the boundary circle, supported in
the respective disjoint tangency charts, equal to one near g,
increasing from zero to one on -2rho_K<=u<=-rho_K on illumination,
and decreasing from one to zero on D epsilon log K<=u<=2D epsilon log K
on shadow. Take them constant outside these transition intervals
within their respective charts. Put h_I=1-h_(g_1)-h_(g_2) on I
and zero on shadow, and h_S=1-h_(g_1)-h_(g_2) on shadow and zero
on I. These are smooth because h_g=1 near the tangencies. Extend
each supported product by zero off its defining chart, and define
  S_M=h_I S_GO+sum_(g=g_1,g_2)h_g mathcalS_g+h_S(C_sh-p_c).       (native C11)
All uses of a path coordinate in this formula are on its specified
proper arc of the boundary circle. The plane is subtracted once
after summing the two shadow total fields.


### 3.2 Accepted coefficient bounds and a single acyclic choice

We use the complete finite-order bounds in fact_id f5e1683a4b201c5b,
proof Section 2 (LP2, LP3), Sections 3--6, and Section 9. Precisely, for
each fixed finite Q and fixed finite derivative/moment table there are
finite P,C and c_Q>0 such that every retained S_(g,j) obeys
    |partial_sigma^a partial_y^b S_(g,j)|
       <= C(1+|sigma|)^P exp(-c_Q y^(3/2)), y>=1,
with the analogous polynomial bound for 0<=y<=1. Normal L2 bounds
with all fixed polynomial moments follow as part of that accepted input.

For sigma>=2 the TOTAL coefficients, not merely the scattered ones, obey
    G_(g,j)=p_j+S_(g,j)
       =exp(-z a_1 c_g^2 sigma)W_(g,j)(sigma,y)+R_(g,j),
    ||(1+y)^v partial_y^b partial_sigma^a R_(g,j)||_2
       <=C(1+sigma)^P exp(-d_(2,g)sigma),
    d_(n,g)=(sqrt(3)/4)c_g^2 a_n,
    W_(g,0)=Ai(c_g y-a_1)/D_A^2.                         (N1)
Every W_(g,j) is polynomial in sigma with zero-Dirichlet decaying
normal profiles. The full higher-mode complement in (N1) includes
the first two normal derivatives used for a wall trace below.
The variable-curvature profiles a_(g,j), with all required fixed
u and y derivatives, have polynomial times exp(-c_Q y^(3/2))
bounds on the ENTIRE fixed directed shadow path. The reduced inverse
has the gap (a_2-a_1)min c(u)^2>0. The two local-to-shadow hierarchies
have the same complete finite Taylor polynomials, as proved in f5
Section 6.3 from their exact recursions and launch values.

The fixed parameters are chosen once in the following order.
The letter J continues to denote the fixed physical shadow arc,
not a construction order.

1. Fix eta,k,d,J, beta=pi/2, A_0=1, an admissible c_b and all smooth
   cutoff profiles and the action mollifier. Set M=Gamma_*+2 and
   fix a reserve T>M+10.
2. Put Delta_d=min_g(d_(2,g)-d_(1,g))>0. Choose D so that
   D Delta_d>T+12, and fix C_D=3lambda max(kappa^(2/3))D+1.
3. Choose the finite Q so that (Q+1)/3>T+C_D+12. Form all native
   coefficients through this order. Let P be a finite common
   exponent for their needed glancing bulk remainders, wall normal
   derivatives, first tangential wall derivatives, the complete
   normal complement in (N1), and the exact incident wall-normal
   Taylor remainder proved in Section 6.1.
4. Choose one fixed
       0<delta<min(1/8,1/[2(P+1)]),
   and use rho_K=epsilon^(1-delta). Then fix L_GO with
   delta L_GO>T+12. Any larger polynomial exponent coming from
   these reflected coefficients will be denoted separately and
   will enter only a critical logarithm or the final threshold.
   It does not feed back into P,delta,Q.
5. Choose the fixed normal height H large enough that all finitely
   many factors exp(-c_Q H^(3/2)log K) absorb the reserved powers;
   Y_K=H(log K)^(2/3), h_K=epsilon^2Y_K. The reflected normal
   cutoff has the stronger exp(-cK rho_K h_K) decay, so its
   polynomial losses impose no reverse condition on delta.
6. Finally enlarge one K_0 to satisfy all domain, chart, support,
   and absorption conditions. The hierarchy and cutoffs do not
   change thereafter. Only then choose the endpoints in Section 8
   from the complete coefficient ratio of this same w_M.

The native construction explicitly permits this enlargement of a
finite derivative table and smaller fixed delta. All logarithmic
powers are absorbed only after the finite orders are fixed.
In particular epsilon << D epsilon log K << rho_K << 1 and
2h_K+2/K<b_K/2 eventually. Its two glancing supports are disjoint.

For clarity the exhaustive native residual ledger retained in (P3) is:
the complete GO bulk, both lifted glancing bulks, both transported
shadow bulks, both illumination seams, both shadow seams, all normal
cutoffs and their full normal complements, and every terminal
branch cutoff. The exact scalar commutator is
    [P_K,h]v=-omega^(-2){2h_t v_t+(h_tt+A^(-1)A_t h_t)v}
             -2A^(-2)h_s v_s-A^(-2)h_ss v+A^(-3)A_s h_s v,
    A_t=omega kappa, A_s=omega kappa' t.                  (N2)
Thus curvature-derivative terms are retained. Where the outer normal
cutoff is differentiated, S_M=-h_S p_c exactly; S_M need not vanish
at the upper end, whereas U_c,V_M,e_K do. The exact source layer is
    s_c(s,t)=-integral_(boundary B_eta)(i/4)H_0^(1)(K R(s,Y,t))
                                      q_K(Y)ds_Y,
    R(s,Y,t)=sqrt([X(s)+omega t nu(s)-Y].[X(s)+omega t nu(s)-Y]),
with bilinear dot product and the continued branch of positive
imaginary part. Here q_K=partial_nu U_K is the actual full source.
The source in this formula and all its returns remain in (P3).
The two occurrences of [P_K,theta_K]p_c cancel only upon subtracting
the two exact equations. The native periodic inverse estimates that
entire difference, without a nonresonance condition on a lap series.


