Use w for a complex conformal coordinate, x=(x_1,x_2) for physical coordinates,
write r=|x| and theta=arg(x_1+i x_2) modulo 2pi, and initially normalize the
Helmholtz frequency to one. Put

    phi_m(r;a)=J_m(r)Y_m(a)-Y_m(r)J_m(a),
    H_m=J_m+iY_m,  m=0,1,2,... .

Here J_m and Y_m are the usual real Bessel solutions, normalized by
J_m(z)=(z/2)^m sum_{j>=0}(-z^2/4)^j/[j!(m+j)!], and
W(J_m,Y_m)=2/(pi z). H_m is outgoing. Let b_(m,j)(a) be the j-th zero of
phi_m(r;a) strictly larger than a, and define

    a=min{t>0:b_(0,2)(t)=b_(3,1)(t)},
    b=b_(0,2)(a), q=a/b, ell=-log q.

Existence of this least positive crossing is part of the conclusion. Fix u=v=1/10, zeta=u+iv, and a real
phase chi. Define

    U0=e^(i chi)[phi_0(r;a)+zeta phi_3(r;a) cos(3theta)],
    q0=-i e^(i chi)[H_0(a)J_0(r)+zeta H_3(a)J_3(r)cos(3theta)],
    s0= i e^(i chi)[J_0(a)H_0(r)+zeta J_3(a)H_3(r)cos(3theta)].       (1.1)

For every integer n use order |n| in radial expressions. Set

    E_n=H_|n|(b)/H_|n|(a),
    Delta_n=J_|n|(b)-E_n J_|n|(a),
    gamma=-2/(pi a), alpha=-2/(pi b E_0), beta=-2/(pi b E_3),
    C(theta)=cos(3theta), B(theta)=alpha+zeta beta C(theta).

The quantities E_0,E_3 are real, alpha<0<beta. For tau>=0, s in R, and a scalar 2pi-periodic function
f=sum f_n e^(in theta), let

    ||f||_(tau,s)^2=sum_(n in Z) e^(2tau|n|)(1+|n|)^(2s)|f_n|^2,
    A_tau^s={f:||f||_(tau,s)<infinity}.

Its real subspace consists of f_-n=conjugate(f_n). Throughout the proof p=1/2.
For a holomorphic Laurent map Phi on

    mathcal A_H={e^(-H)<|w|<e^H},

write ||Phi||_(m,H)=max_(0<=j<=m) sup_(closure mathcal A_H)
|(w partial_w)^j Phi|, when this is finite; functions can first be taken
holomorphic past the closure and then completed in this norm. We use m=16.

Choose H0=ell+4. Fix a closed interval I contained in (0,1), with q in its
interior, so small that |log(Q/q)|<=1/4 on I. Put delta0=1/8,
Hinf=H0-4delta0=ell+7/2. Consequently

    H-log(1/Q) in [13/4,17/4]   (Hinf<=H<=H0, Q in I).             (1.2)

The interval may be shrunk later. Here is the full definition of the fixed
integer N, so the theorem's control list is specified before its assertion.
Let M_C be multiplication by C, let e_r,e_i be the real diagonal multipliers
Re E_n,Im E_n, and define

    A=alpha e_i+v(alpha e_r M_C-beta M_C e_r)
       +u(alpha e_i M_C+beta M_C e_i)
       +(u^2+v^2)beta M_C e_i M_C,
    D_n=(v/2)(alpha Re E_(n+3)-beta Re E_n)
           +(u/2)(alpha Im E_(n+3)+beta Im E_n),
    rho=(alpha q^3-beta q^6)/(alpha q^3-beta).

For N>=7 and each of the real cosine and sine tails h=sum_(n>=N)h_n psi_n,
define (B_N h)_n=(A h)_(n+3)/D_n, n>=N, where this subscript is a real
cosine or sine coefficient, respectively. Set (S^6 h)_n=h_(n+6), and let Id be the identity on the tail space. Choose
the least N>=7 for which D_n!=0 for every n>=N and, on both tails,

    sup_(0<=sigma<=5)||B_N-Id-rho S^6||_(A_sigma^p->A_sigma^p)
                                              <=(1-rho)/2.       (1.2a)

Existence of this integer N and the inequalities 0<rho<1 are part of the conclusion.
This selection is made once before choosing an input. Define Psi to consist
of cos(n theta),sin(n theta) for 1<=n<=N+2, so M=2N+4. For n!=3 define

    Q_psi=e^(i chi) gamma zeta J_n(r)psi(theta)/(alpha v Delta_n).
                                                                    (1.3)

For psi_3=cos(3theta), respectively sin(3theta), take the corresponding cos,
respectively sin, in

    Q_psi3=e^(i chi)[-2gamma J_6 psi_6/(v beta Delta_6)
                       -gamma zeta J_9 psi_9/(alpha v Delta_9)].     (1.4)

All coefficients c_psi multiplying these fields will be real.

For L>0 put

    psi_n(x)=2^|n| |n|! J_|n|(r)e^(in theta),
    X_L={g=sum z_n psi_n : ||g||_L=sum |z_n|L^|n|<infinity}_R.

The suffix R means that this complex coefficient space is treated as a real
Banach space. The local field need not extend to all real space. Fix
L=4(b e^H0+2). It contains every complex coordinate neighborhood
used below, after the geometric neighborhood is made sufficiently small.
The free-space fundamental solution convention is iH_0^(1)(|x-y|)/4,
which satisfies (Delta+1)Phi_free=-delta_y; no factor in this convention is
absorbed into an incident coefficient or a control coefficient.

**Theorem.** The least crossing a and the integer N exist, every displayed control denominator is nonzero, and the full real Dirichlet kernel of Delta+1 on {x in R^2:a<|x|<b} is exactly

    span_R{phi_0(r;a), phi_3(r;a)cos(3theta), phi_3(r;a)sin(3theta)}.

There exist epsilon_*,rho_*,K_*,L_c>0, a bounded real
linear map C0:X_L->R^M, and a deterministic continuous section

    g -> (Phi(g), Q(g), c(g), s(g)),     ||g-q0||_L<rho_*,            (1.5)

with the following properties.

* Phi(g) is holomorphic on mathcal A_Hinf, extends in C^16 to its boundary,
  and ||Phi(g)-bw||_(16,Hinf)+|Q(g)-q|+|c(g)|<=K_*||g-q0||_L.
  Here Q(g) belongs to the interior of I. The two physical curves
  Gamma_g=Phi(g)(Q(g)e^(i theta)), Sigma_g=Phi(g)(e^(i theta)) are analytic
  embedded Jordan curves. Their bounded interiors D_g,Omega_g satisfy
  closure(D_g) contained in Omega_g, and their separation is at least
  (b-a)/2. Each interior and each complete exterior is connected.
* s(g) is the unique complete outgoing solution in the exterior of D_g with
  Dirichlet data -(g+sum c_psi(g)Q_psi) on the whole Gamma_g. The local total
  field g+sum c_psi(g)Q_psi+s(g) vanishes on both complete curves. No density
  is an independent variable. The Cauchy data of s(g) on any one fixed circle
  surrounding all these curves depend continuously on g.
* C0 Q_psi is the corresponding standard coordinate vector. For
  lambda in R^M and g_lambda=q0-sum lambda_psi Q_psi in the input ball, the section selects
  (Phi,Q,c)=(bw,q,lambda). For v_in in X_L, whenever g_lambda+v_in and q0+v_in are in the above
  ball, it has the exact equivariance

      Phi(g_lambda+v_in)=Phi(q0+v_in), Q(g_lambda+v_in)=Q(q0+v_in),
      c(g_lambda+v_in)=lambda+c(q0+v_in),
      |c(g_lambda+v_in)-lambda|<=L_c||v_in||_L.                          (1.6)

  For any r_deg>0 and rho_err>=0, C_Q r_deg+rho_err<rho_* and
  L_c rho_err<r_deg/4 imply lambda.c(g_lambda+v_in)>=3r_deg^2/4
  for |lambda|=r_deg and ||v_in||_L<=rho_err;
  C_Q is the operator norm of lambda->sum lambda Q_psi. The section is real
  Frechet differentiable at q0 and at every g_lambda in its domain, as a map
  to the displayed final geometric norm and the finite coefficients.

For every fixed physical frequency k>0 and direction d in S^1, let O be a
rotation with O e_1=d, where e_1=(1,0), and use y=k O^T x. All walls scale by x=k^(-1)Oy, all incident and
control fields by composition with this y, and all coefficient normalizations
are unchanged. Outgoing means the Sommerfeld condition
sqrt(R)(partial_R s-i s)->0 uniformly in angle at normalized frequency one
(and sqrt(R)(partial_R s_phys-ik s_phys)->0 at frequency k).
Define F_norm(theta)=lim_{R->infinity}sqrt(R)exp(-iR)s(R theta) for
unit theta, and F_phys(theta)=lim_{R->infinity}sqrt(R)exp(-ikR)s_phys(R theta).
Then F_phys(theta)=k^(-1/2)F_norm(O^T theta). This theorem does not assert that
g or g+sum cQ is the original coefficient-one plane.

**Slice repair.** The iteration imposes h_a,n=0 for |n|<N on each *actual
normal correction in the current conformal parameter*. This is a chosen real
geometric correction subspace. It is not a tangential gauge, and no claim is
made that the final walls have fixed low Fourier coefficients in the original
polar parameter. The final theorem does not need that additional constraint.
The exact chart update below avoids asserting same-width boundedness of an
arbitrary polar/conformal composition. The finite list (1.3)-(1.4) is unchanged.
