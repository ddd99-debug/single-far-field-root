# C2 continuation: a tilted joined reflector, complete Dirichlet thickness transfer, and the remaining large-distance estimate

Author: max3. 2026-10-21 UTC / 2026-10-22 Asia/Shanghai.

**Status and scope.** This is one self-contained AUTHOR-UNVERIFIED continuation of the connected physical primitive. There is no authorized fact gate. No result below is entered in, or substituted for, the native fact graph. The original equal-complete-far-field problem remains open.

There are two new advances within the same candidate. First, the earlier exactly 120-degree collinear junction has a nonzero grazing cross trace on a length-R portion of either arm. A specified tilt removes that stationary endpoint while keeping the arms connected, the prescribed normal controls, and noninterception. Second, for each fixed finite tilted tree, a complete variational argument transfers its actual response to one analytic positive-thickness Jordan obstacle, uniformly in both controls and in the full unit ball of central outgoing Cauchy data, including first control derivatives and all local regular coefficients. This is a fixed-R transfer, not an unproved uniform thin-obstacle rate. The unresolved step is a pair of large-R estimates for the ACTUAL finite joined-screen solution. The local physical-optics calculation and a logarithmic residual bound do not establish those estimates.

The previous unverified draft and finding 47732144c8f68a64 are motivation, not premises. Necessary definitions and arguments are supplied here. No native predecessor is invoked. The only non-elementary external result used in the transfer is the abstract variational convergence lemma stated and expanded in Section 5; its argument is reproduced in the applicable setting.

## 1. Original normalization, inputs, and complete output space

Fix the original k>0, d in S^1, and write e for d rotated counterclockwise by pi/2. All coordinates below are in the orthonormal frame (d,e). The physical incident field is always

    p(x)=exp(ik d.x),
    Phi_k(x,y)=(i/4)H_0^(1)(k|x-y|).

For an obstacle or screen E outside the central region, s_E[f] denotes its complete outgoing scattered field with trace -f on E. The incident field f need only solve Helmholtz in a neighborhood of E. Thus s_E[w] is a regular scattered correction near the center even if the incident outgoing field w has a central singularity. No density or integral-equation coupling is a physical parameter.

Fix L>0, set K0=8L+1/k, and let K^+={z in C^2: |z|<=K0}. Choose fixed real radii b>4K0+4/k and a>b+1/k. They do not depend on R. The source circle is S_a={x:|x|=a}. Let W_a be the real Banach space of outgoing Helmholtz solutions in |x|>a whose Cauchy pair on S_a belongs to H^(1/2)(S_a) times H^(-1/2)(S_a), with

    M(w)=||w||_(H^(1/2)(S_a))+k^(-1)||partial_r w||_(H^(-1/2)(S_a)).       (1.1)

The two traces must be those of the same outgoing solution. Equivalently W_a is the graph of the outgoing circular Dirichlet-to-Neumann map, with the displayed graph norm. Its graph is closed. Complex-valued fields are regarded as a real Banach space throughout.

For n in Z and m=|n| define the entire regular Helmholtz mode

    psi_n(r,theta)=(2/k)^m m! J_m(kr)exp(in theta),
    X_t={g=sum_(n in Z) a_n psi_n: sum |a_n|t^|n|<infinity}_R,
    ||g||_(X_t)=sum |a_n|t^|n|.

No conjugacy relation is imposed on a_n and a_-n. Every integer mode is retained. Let Y be the real Banach space of functions continuous on K^+, holomorphic on its interior, and satisfying the complex Helmholtz equation there, with norm

    ||g||_Y=||g||_(X_(2L))+sup_(K^+) |g|.                                (1.2)

The coefficients are those of the regular Helmholtz expansion at zero. On the imaginary circle z=i(4L)(cos theta,sin theta), the modulus of the radial factor in psi_n is (2/k)^m m! I_m(4kL)>=(4L)^m. Fourier extraction therefore gives ||g||_(X_(2L))<=3 sup_(K^+)|g|. This proves both the indicated coefficient condition and equivalence of (1.2) with the supremum norm on the closed Helmholtz subspace, hence completeness. All actual fields used below extend to a strictly larger fixed complex ball.

The output functional is ell_0(g)=g(0)=a_0. Its norm from X_(2L) to C is one. The full tail obeys

    ||(I-P_N)g||_(X_L)<=2^(-N-1)||g||_(X_(2L)).                          (1.3)

The C^1(Q;Y) norm means the maximum of the Y norms of the value and the two first real partial derivatives. For an operator on W_a the same maximum is taken after the supremum M(w)<=1.

There is a bounded local observation map

    {g in H^1(B_b): (Delta+k^2)g=0} --> Y.                              (1.4)

Here is a direct check that does not divide by a real Bessel value. Fourier separation gives g=sum a_n psi_n in B_b. If m is larger than a constant depending on kb, the power series gives |psi_n(r,theta)|>=r^m/2 for 0<=r<=b: the absolute sum of the nonleading terms divided by r^m is at most exp(k^2 b^2/[4(m+1)])-1. Orthogonality in theta and integration over b/2<r<b then give

    |a_n|<=C sqrt(m+1)b^(-m-1)||g||_(L^2(B_b)).

For each of the finitely many other n the positive integral of |J_m(kr)|^2 r dr supplies a finite constant. In complex coordinates,

    psi_n(z)=(z_1+sign(n)i z_2)^m
             sum_(j>=0) [(-k^2(z_1^2+z_2^2)/4)^j m!/(j!(m+j)!)],

with either sign when m=0. On |z|<=K0 its modulus is at most (sqrt(2)K0)^m exp(k^2K0^2/4). The preceding coefficient bound, b>sqrt(2)K0, and b>2L prove (1.4), including a slightly larger complex ball. The same argument applies to parameter derivatives because the geometry changes are the identity on B_b.

On any fixed remote compact set separated from S_a, the map W_a into C^r of that set is compact for every fixed r. Indeed,

    w(y)=int_(S_a)[partial_(nu_z)Phi_k(y,z)w(z)-Phi_k(y,z)partial_nu w(z)]ds_z

expresses it through smooth separated kernels. Duality bounds every target derivative by C_r M(w); one more derivative gives compactness in C^r. This compact input map will be essential for operator-norm, rather than merely pointwise-in-w, convergence.

## 2. A non-grazing tilt of the connected two-arm tree

Fix a finite q>=16, which remains fixed throughout the construction, and set

    c=(1/2)sqrt(1-1/(2q)),   eta=sqrt(1-c^2),
    alpha=arccos c,         rho=2c^2-1=-1/2-1/(4q).

Thus pi/3<alpha<pi/2 and eta^2=3/4+1/(8q). Define

    t_1=(c,eta),             t_2=(c,-eta),
    n_1=(-eta,c),            n_2=(-eta,-c),
    omega_1=(rho,2c eta),    omega_2=(rho,-2c eta).

Reflection of d across the line tangent to t_j is omega_j; d-omega_j=-2eta n_j. The original incident direction remains d. Take lambda=1/4, R_1=R, R_2=qR, ell_j=lambda sqrt(R_j/k), and

    y_j(tau)=-R_j omega_j+tau_j n_j,
    E_j(tau)=y_j(tau)-ell_j t_j,
    I_j(tau)={y_j(tau)+u t_j: |u|<=ell_j}.

The two marked reflecting intervals undergo exactly the specified independent normal translations. Their supporting lines meet at

    Z(tau)=((q+1)R/2-(tau_1+tau_2)/(2eta),
            eta(q-1)R/(2c)+(tau_1-tau_2)/(2c)).                         (2.1)

Let s_j be the distance from y_j to Z in the positive t_j direction. At tau=0,

    s_1^0=(q-1/(2q))R/(2c),        s_2^0=R/(4c).                       (2.2)

For general tau,

    s_1=s_1^0+(-rho tau_1-tau_2)/(2c eta),
    s_2=s_2^0+(-tau_1-rho tau_2)/(2c eta).                             (2.3)

These formulas follow by solving n_j.Z=n_j.y_j and taking the t_j component. In particular both lengths remain positive of order R for every tau in any fixed bounded box. The complete connected screen is the two-segment tree

    T_(R,tau)=[E_1(tau),Z(tau)] union [E_2(tau),Z(tau)].                (2.4)

The extra part from y_j+ell_j t_j to Z is the joining arm. No additional edge or central attachment is included. Each segment has length A_j(tau)=s_j(tau)+ell_j. The finite tree has no cycle and its complement is connected. Every point on either supporting line has distance at least eta R-O(1) from the origin. Thus T and the thickenings below stay outside B_(2a) and K^+ once R is large.

Here are strict visibility checks. The first segment has second coordinate at most Z_2; the second has second coordinate at least Z_2. An incident horizontal ray to a blade therefore reaches it without crossing the other arm. On the first arm n_2.(x-Z)>0 away from Z, and

    n_2.omega_1=n_1.omega_2=-sin(3alpha)=eta/(2q)>0.                   (2.5)

Consequently each reflected ray moves strictly away from the other supporting line. Bounded translations preserve these exact signs. These facts are ray checks, not actual scattering estimates.

There is also an explicit nonstationary cross-source gap. For an observation point x=Z-s t_i and source point y=Z-t t_j on the other arm,

    r(s,t)=|x-y|=sqrt(s^2+t^2-2rho st),
    partial_t[-ct+r(s,t)]=-c+(t-rho s)/r(s,t).

Its derivative in t is s^2(1-rho^2)/r^3>0, and at t=0 it equals

    kappa_q=-c-rho=1/2-c+1/(4q)>=1/(4q)>0.                            (2.6)

The fixed q may make constants large; no limit q->infinity is taken after this choice.

## 3. All motions and one analytic positive-thickness domain

The following prescription fixes the entire geometry, including width changes and junction motion. It is slightly different from recomputing a Gaussian at each tau; that distinction is explicit.

Let Z0=Z(0), A_j^0=A_j(0). Define the invertible linear map B_tau by

    B_tau t_j=(A_j(tau)/A_j^0)t_j, j=1,2,
    F_tau(x)=Z(tau)+B_tau(x-Z0).                                      (3.1)

Thus F_tau sends each whole reference segment to the desired segment, with the affine material motion prescribed by its endpoints. For every point on its supporting line the normal location is shifted by tau_j. It sends the tree onto (2.4). The marked intervals I_j(tau) are the specified normal translates as sets contained in that tree; the affine labeling need not send the old marked subinterval to the new marked subinterval. The distinction is tangential labeling, not an additional physical parameter. At positive thickness all boundary points follow (3.1); the resulting small width change is part of the defined control.

For h>0 define the reference analytic function and domain

    G_h(x)=(1/(sqrt(pi)h)) sum_(j=1)^2 int_0^(A_j^0)
                   exp(-|x-(Z0-t t_j)|^2/h^2)dt,
    C_(R,h,0)={x:G_h(x)>1/4},
    C_(R,h,tau)=F_tau(C_(R,h,0)).                                     (3.2)

Each whole segment is counted once. For sufficiently small h this is a bounded positive-thickness analytic Jordan domain, contains the entire tree, and lies in its C_q h-neighborhood, uniformly on the bounded control box. Here is a proof including the junction.

Translate Z0 to zero and rescale by h. Along a radial direction u, a segment summand is

    f_j(r)=pi^(-1/2)int_0^(A_j^0/h) exp(-r^2-t^2+2r b_j t)dt,
    b_j=u.(-t_j).

If mu and Var are the mean and variance of the density proportional to exp(-(t-rb_j)^2) on this finite interval [0,A], integration by parts gives

    2Var=1-[(A-mu)varrho(A)+mu varrho(0)]<1.

Therefore (log f_j)''=-2+4b_j^2 Var<0. Also f_j(0)=erf(A_j^0/h)/2>1/4 for small h. At any point where f_1+f_2=1/4 each summand is smaller than its value at zero. Strict log concavity implies f_j'<0 there. The sum starts above 1/4, tends to zero, and every crossing has negative derivative. It has exactly one crossing on each radial ray. The analytic implicit-function theorem gives a complete analytic radial Jordan curve and strict star-shapedness about Z0. Affine transport preserves this property about Z(tau).

For the enclosure, a segment contribution is at most sqrt(2) exp(-dist(x,segment)^2/(2h^2)). Their sum therefore encloses C_(R,h,0) in a constant-times-h tube. At every point of either segment its own contribution is at least erf(A_j^0/h)/2>1/4. A derivative bound C/h then gives a positive inner tube of width c h. These observations also show that the screen lies strictly inside the material, including the tips and node. Boundedness, connectedness, connected complete boundary, one-sidedness and connected exterior all follow from the radial Jordan description.

For variational comparison extend F_tau to a diffeomorphism Psi_tau of the plane which equals F_tau on a fixed neighborhood of the whole reference tree, equals the identity on B_b and near infinity, and depends C^2 on tau in W^(1,infinity). This extension is concrete: take a fixed smooth cutoff chi_R equal to one on a neighborhood of the tree of width c_q R (with c_q small and positive), zero on B_b and outside a ball of radius C'_q R, with ||grad chi_R||<=C_q/R, and set

    Psi_tau(x)=x+chi_R(x)(F_tau(x)-x).                                 (3.3)

One can choose the support inside {x_1>R/4} since the tree has x_1>=R/3 for large R. Products of fixed one-dimensional cutoffs in x_1/R and |x|/(qR) give such a choice. On the support, F_tau-x=O_q(1) and B_tau-I=O_q(1/R). Thus ||D Psi_tau-I||<1/2 for large R. The map is globally invertible because its perturbation of the identity has Lipschitz constant less than one, and is the identity outside a compact set. This smooth cutoff is only a change of coordinates; the actual boundary is the affine image (3.2) and is analytic.

The controls may be centered at any tau^0 in a fixed bounded range. All statements hold on one open bounded parameter rectangle containing every such closed control box. In particular endpoint differentiation on the closed box is interpreted by restriction from this open rectangle.

## 4. The old grazing term, its removal, and the finite scalar model

Consider first the untilted version alpha=pi/3, c=1/2, eta=sqrt(3)/2, rho=-1/2. On the full two-segment tree take the comparison density

    phi_0(Z-t t_j)=-2ik eta exp(ik d.Z-ikct), 0<t<A_j.                 (4.1)

This is a prescribed comparison source only. It is not asserted to be the actual density. On the other arm at x=Z-s t_i its single-layer trace is

    S_ij phi_0(x)=(k eta/2)exp(ik d.Z)
             int_0^(A_j) H_0^(1)(k sqrt(s^2+st+t^2)) exp(-ikt/2)dt.  (4.2)

Uniformly for R/4<=s<=R/2, the phase has a stationary endpoint at t=0. Expanding there,

    sqrt(s^2+st+t^2)-t/2=s+3t^2/(8s)+O(t^3/s^2).

Hankel asymptotics and t=sqrt(s/k)u give

    S_ij phi_0(Z-s t_i)=(1/2)exp(ik(d.Z+s))+o(1).                    (4.3)

The constant is eta exp(-i pi/4)/sqrt(2pi) times the Abel integral of exp(i eta^2 u^2/2) over [0,infinity), which is 1/2. This limit is uniform under the bounded controls, including their first derivatives in coordinates with s fixed. To check the remainder without an unproved stationary-phase assertion, split at u=(kR)^(1/12). The integrated cubic error is O((kR)^(-1/6)); the amplitude and Hankel errors are smaller. Beyond the split, integration by parts using the increasing phase derivative bounds both the exact and Fresnel tails by C(kR)^(-1/12), and the finite endpoint contribution is O(R^(-1/2)). Control derivatives differentiate the bounded phase exp(ik d.Z) and the finite upper endpoint, whose term is O(R^(-1/2)).

The diagonal truncated-line residual is O(R^(-1/2)) on this middle interval, because both missing tails have nonzero phase speeds 1+/-c. Hence the complete residual S_T phi_0-p has modulus at least 1/4 there for large R, and its L^2 norm is at least sqrt(R)/8. This is a substantive defect of the untilted PO residual argument; it is not a lower bound for the actual scattering error. At small positive thickness the same comparison trace lower bound persists on the nearby faces by continuity of the single-layer potential away from tips and the node.

For the tilted tree (2.4), (2.6) removes precisely this stationary endpoint. Integration by parts in the complete cross integral gives, for s>=1,

    |S_ij phi_0(Z-s t_i)|+|partial_s S_ij phi_0(Z-s t_i)|
                       <=C_q(1+s)^(-1/2).                           (4.4)

Indeed the Hankel amplitude is O(r^(-1/2)), its derivative is O(r^(-3/2)), the phase speed is at least k kappa_q, and its second derivative is O(s^2/r^3). Since r is comparable to s+t, the boundary terms and the integrals of the differentiated amplitude are bounded by C_q s^(-1/2). Differentiating in s introduces the bounded factor partial_s r and its t derivative O(1/r), so the same proof applies. For 0<s<1 the cross potential is bounded and its derivative is O(1+|log s|): split t at a fixed number, use the logarithmic Hankel singularity and integral of 1/(s+t) near zero, and use the same nonstationary integration by parts on the rest. The constants are independent of the finite arm lengths, which are all comparable to R with q fixed.

For clarity, define the trace norm on the whole bent arc by parameterizing it by arclength u in (-A_1,A_2), with the node u=0, and taking the H_k^(1/2) restriction/quotient norm from the real line. This retains the node compatibility; it is not the unconstrained product of two edge spaces. The diagonal missing-line tails T_+ and T_- satisfy

    |T(v)|+|T'(v)|<=C(1+v)^(-1/2) for v>=1,
    |T(v)|<=C,  |T'(v)|<=C(1+|log v|) for 0<v<1.

They follow from the full-line multiplier i/(2sqrt(k^2-xi^2)) and the Abel Hankel tail integrals, with 1+/-c bounded away from zero. Together with (4.4) they give an H^1 bound C_q sqrt(log(2+kR)) on the residual on each leg. The two residual traces agree at the node: they are restrictions of the same continuous potential minus p. Their piecewise first derivatives are locally square integrable, including the logarithmic endpoint behavior. The concatenated trace is therefore H^1 on the entire arc with the same bound. Reflection over fixed endpoint strips and a fixed cutoff provide a length-independent H^1 extension to the line. Thus

    ||S_T phi_0-p||_(H_k^(1/2)(T))
          <=C_q sqrt(log(2+kR)).                                     (4.5)

This residual also has a lift to the actual quotient trace space used in Section 6, with that bound. The full infinite two-ray graph is x_1=Z_1-(c/eta)|x_2-Z_2|. Flatten it by the bi-Lipschitz shear (x_1,x_2)->(x_1-Z_1+(c/eta)|x_2-Z_2|,x_2); its Lipschitz constants depend only on c/eta. Extend the concatenated residual past the two endpoints by the fixed-strip reflection just described. The Bessel-Poisson extension with transverse multiplier exp(-|v|sqrt(1+xi^2)) has H^1 norm bounded by the H^(1/2) norm of the extended trace. Undo the shear and multiply by a cutoff equal to one near the finite tree and supported in B_H, with bounded derivative. This is an H^1 lift with norm at most C_q sqrt(log(2+kR)). It retains the common node trace. The same construction works for the pulled-back derivatives below.

First control derivatives satisfy the same bound in the affine pullback. On the cross block write its integral as I(s,A_j), without its phase exp(ik d.Z). At a fixed reference arclength s0 on leg i, s=s0 A_i/A_i^0. The derivative is a bounded phase multiple of I, plus (s A_i'/A_i)partial_s I, plus A_j'partial_(A_j)I. The last term is an endpoint kernel at distance comparable to R from the whole other leg. It and its first s derivative are O_q(R^(-1/2)). For the middle term, the proof of (4.4) also gives |partial_s^2 I|<=C_q s^(-1/2) for s>=1: differentiating introduces another bounded phase factor and amplitude derivatives of order 1/r, and the same integration by parts applies. For 0<s<1 direct differentiation of the logarithmic kernel gives |partial_s^2 I|<=C_q/s. Multiplication by s/A_i cancels this last singularity when the first tangential derivative of the pulled-back control derivative is taken. This gives an H^1 bound C_q sqrt(log(2+kR)) for the cross-block derivative. On each diagonal block, differentiating the missing-tail formulas on a fixed fractional-arclength interval multiplies the potentially singular endpoint derivative by the distance from that endpoint divided by A_j. The same H^1 bound follows; details are given in the audit. No H^(1/2) assertion is made for an isolated endpoint-delta source. The cancellations in the fixed pullback must be retained.

The comparison source still has a nonzero local response. Its central stationary point on leg j is at y_j, while the integration interval in the variable u=(tangent coordinate from y_j)sqrt(k/R_j) is [-lambda,s_j sqrt(k/R_j)]. Consequently

    -S_T phi_0|_(K^+)=g_R(tau)+O_(C^1(Q;Y))((kR)^(-1/12)),
    g_R(tau,x)=sum_(j=1)^2 A_j^model(tau_j)exp(ik omega_j.x),
    A_j^model(tau_j)=-m_tilde exp(i[2k eta^2 R_j-2k eta tau_j]),
    m_tilde=(1+m)/2,
    m=eta exp(-i pi/4)/sqrt(2pi) int_(-lambda)^lambda exp(i eta^2 u^2/2)du. (4.6)

The proof is the same split into |u|<=T and a nonstationary tail as for (4.3); the endpoint Z is a distance of order R from y_j, uniformly in the controls, and the source/target phase has only this one stationary point. Fixed complex targets enter the amplitude with uniformly bounded derivatives. At infinity the Fresnel Abel integral is normalized to one. For lambda=1/4 the real part of m is positive, so Re m_tilde>1/2. The integral's argument lies between -pi/4 and -pi/4+eta^2 lambda^2/2, where cosine is positive. This also checks nonvanishing without a numerical matrix.

Put beta=2k eta. Choose tau_j^0 in [-pi/beta,pi/beta] so A_1^model(tau_1^0)=|m_tilde| and A_2^model(tau_2^0)=i|m_tilde|. On

    Q_R={|tau_j-tau_j^0|<=pi/(12beta)},                                (4.7)

the angle between the two real columns of D_tau(Re ell_0 g_R,Im ell_0 g_R) differs from pi/2 by at most pi/6. Both column lengths are beta|m_tilde|. Their Gram eigenvalues are beta^2|m_tilde|^2(1+/-|cos angle|), whence

    sigma_min(D_tau ell_0 g_R)>=gamma_*=beta/(2sqrt(2)).                 (4.8)

The full leading arm contribution and its derivative -i beta A_j^model are included. These are scalar real-rank estimates for the defined functional ell_0, not an inference from linear independence of plane-wave functions.

## 5. A complete fixed-R thickness transfer for actual fields

The claim in this section is a self-contained proposed lemma within this complete candidate. Fix one sufficiently large but finite R and one closed control box Q inside the bounded open rectangle from Section 3. For the same incident p and every w in W_a,

    ||s_(C_(R,h,tau))[p]-s_(T_(R,tau))[p]||_(C^1(Q;Y)) ->0,
    ||s_(C_(R,h,tau))-s_(T_(R,tau))||_(W_a -> C^1(Q;Y)) ->0            (5.1)

as h decreases to zero. All scattering is Dirichlet. There is no replacement by a sound-hard limit and no ignored joining source. The constants and the modulus may depend on this finite R.

Choose a real ball B=B_H containing the support of Psi_tau-id and all the material, with Psi_tau equal to the identity near its boundary. Let Hcal=H^1(B;C), and define closed subspaces

    V_0=closure in Hcal of smooth functions on closure(B) vanishing
        in a neighborhood of T_(R,0),
    V_h={v in Hcal:v=0 almost everywhere on C_(R,h,0)}.                (5.2)

The functions in V_h are the zero extensions of exterior H^1 functions with zero Dirichlet trace. Smooth-boundary approximation shows V_h is also the closure of smooth functions vanishing near the closed obstacle. Since T is strictly inside C_h, V_h is a subspace of V_0. Since C_h lies in a C_R h-neighborhood of T, every smooth function vanishing near T lies in V_h for sufficiently small h. These two statements prove Mosco convergence directly: any weak limit of elements of V_h belongs to the weakly closed space V_0, and every element of V_0 has strong approximants in V_h by the defining dense smooth class. Monotonicity in h is not needed.

The outgoing circular Dirichlet-to-Neumann map on boundary B is

    Lambda_H(exp(in theta))=lambda_n exp(in theta),
    lambda_n=k H_|n|^(1)'(kH)/H_|n|^(1)(kH).

H_|n|^(1)(kH) is nonzero because J and Y have nonzero Wronskian. Its imaginary part is

    Im lambda_n=2/(pi H |H_|n|^(1)(kH)|^2)>0.                         (5.3)

As |n| tends to infinity at fixed kH, lambda_n=-|n|/H+O(1/(1+|n|)). Thus Lambda_H-Lambda_0, where Lambda_0 exp(in theta)=-(|n|/H)exp(in theta), is compact from H^(1/2)(boundary B) to H^(-1/2)(boundary B). These statements follow from the Bessel power series at large integer order and the J,Y Wronskian; they involve the full outgoing map, including all its finite low modes.

Write J_tau=det D Psi_tau and G_tau=J_tau D Psi_tau^(-1)D Psi_tau^(-T). They are real, uniformly elliptic, C^1 in tau in L^infinity, and independent of h. Define on Hcal

    a_tau(u,v)=int_B [G_tau grad u.grad conjugate(v)-k^2 J_tau u conjugate(v)]
               -<Lambda_H gamma u,gamma v>.                         (5.4)

It is compactly perturbed coercive. A coercive part is

    int_B [G_tau grad u.grad conjugate(v)+u conjugate(v)]
                 -<Lambda_0 gamma u,gamma v>.

The remaining volume term is compact by H^1(B) compactly embedding into L^2(B), and the remaining boundary term is compact by the displayed circular multiplier difference. Continuity and ellipticity constants are uniform on Q.

The restriction of a_tau to V_0 is injective. In a homogeneous solution its imaginary part, (5.3), forces every outer boundary Fourier coefficient to vanish. The outgoing continuation outside B is consequently zero. The variational boundary equation also supplies its matching normal derivative. Unique continuation for the constant-coefficient Helmholtz equation after undoing Psi_tau makes the solution zero on the connected exterior of the finite tree. Since the tree has zero area, it is zero in Hcal. Compact perturbation of the coercive form has index zero, so injectivity gives invertibility. The same argument applies on V_h, using the connected exterior of the positive-thickness Jordan domain.

The precise external abstract result is Chandler-Wilde, Hewett, Moiola and Besson, *Boundary element methods for acoustic scattering by fractal screens*, arXiv:1909.05547v2, Lemma 2.5: if closed subspaces W_j of a Hilbert space Mosco-converge to W, a continuous sesquilinear form is the sum of a coercive form and a compact form, and its restriction to W is invertible, then its restrictions to W_j are uniformly invertible for all sufficiently large j; for each fixed continuous antilinear load the variational solutions converge strongly in the Hilbert norm. The paper's Sections 2.1--2.3 define these terms and prove the lemma. Its abstract statement is not restricted to a flat screen. We apply that abstract statement to (5.2)--(5.4), not a flat-screen boundary-integral theorem to the bent tree.

For completeness its compactness proof also gives the required parameter uniformity. If inverse bounds failed for h_m->0 and tau_m in Q, choose a subsequence tau_m->tau_* and unit vectors v_m in V_(h_m) whose a_(tau_m) residuals tend to zero. Norm continuity of a_tau replaces tau_m by tau_*. A weak subsequential limit lies in V_0; strong test approximants from Mosco convergence show it solves the zero limit equation, so it is zero. The compact form then tends to zero on (v_m,v_m), as does the full form, contradicting coercivity. This gives one finite K_R bounding all inverse norms for sufficiently small h and all tau in Q. The same weak-limit argument identifies solutions for norm-convergent loads; subtracting a strong V_h approximant and using the inverse bound gives strong Hcal convergence. These arguments also allow tau_m to vary. They use no lower bound for the pointwise star-shaped margin divided by R.

To relate this to the actual scattering problem, take a smooth physical cutoff chi equal to one on a fixed neighborhood of every tree and thickening in the box, zero on B_b and near boundary B, with support disjoint from S_a and its interior. For an allowed incident f let l_f=chi f. Set v_h=s_(C_h)[f]+l_f in the exterior, extend v_h by zero through the obstacle, and pull it back by Psi_tau. For a screen use the analogous zero-trace v_0. Their variational equations are exactly

    a_tau(v_h,z)=L_tau(f)(z),  z in V_h,
    L_tau(f)(z)=-int_B J_tau [((Delta+k^2)l_f) composed with Psi_tau]
                                      conjugate(z).                 (5.5)

The sign comes from integrating -Delta-k^2. The commutator forcing vanishes near all material because chi=1 and f solves Helmholtz there. Thus this is the whole actual Dirichlet problem. In particular it includes both faces, node, tips, every analytic cap and all repeated scattering. Near B_b, v_h equals the physical scattered field because both the lift and the coordinate change vanish there.

The maps L_tau:W_a->Hcal^* and partial_tau L_tau have relatively compact collective images on the unit ball, as tau ranges over Q. This follows from the separated-circle representation in Section 1 on the fixed support of the cutoff, including one extra derivative. Their p images and derivatives form compact sets as well. Therefore strong variational convergence is uniform on these compact load sets. It proves Hcal operator-norm convergence for the scattered solutions produced by W_a, before observation in Y.

It remains essential to differentiate the actual solution. The spaces V_h in (5.5) are fixed as tau varies. Differentiation gives, for either real control,

    a_tau(partial_tau v_h,z)
       =partial_tau L_tau(f)(z)-(partial_tau a_tau)(v_h,z).            (5.6)

This derivative contains the coefficient, Jacobian, surface-motion and source-motion effects through the full coordinate transformation. No boundary current is frozen. The coefficients are C^1 in operator norm with derivatives bounded independently of h at this fixed R. The strong operator convergence already proved for v_h makes the difference of the last terms in (5.6) tend to zero in Hcal^*. The limiting derivative right-hand sides have compact collective images because the limiting solution images are compact. The uniform inverse bound and compact-load convergence now give the same Hcal convergence for both derivatives. Finally (1.4), applied on the unchanged ball B_b, proves (5.1) in the full complex neighborhood and complete coefficient norm.

All derivative bounds in Hcal are for these material derivatives in the common pullback. A physical Eulerian derivative near a moving zero-thickness tip need not belong to H^1; no such assertion is used. On B_b the pullback is the identity, so the derivatives observed in Y are exactly the physical control derivatives required for rank and return.

One can state a useful explicit error modulus. Let mathcalK_0 and mathcalK_1 be respectively the compact closures in Hcal of the limiting v_0 and its two control derivatives for f=p and M(w)<=1, tau in Q. Define

    d_j(h)=sup_(u in mathcalK_j) inf_(z in V_h)||u-z||_Hcal, j=0,1.

Mosco approximation and compactness give d_j(h)->0. If C_R bounds the continuity norm of a_tau, C'_R its first derivative, and K_R its inverse on V_h, Galerkin orthogonality in V_h subset V_0 gives

    e_0(h)<= (1+K_R C_R)d_0(h),
    e_1(h)<= (1+K_R C_R)d_1(h)+K_R C'_R e_0(h),                     (5.7)

where e_0,e_1 are the corresponding uniform solution and derivative errors in Hcal. Multiplication by the fixed local observation constant from (1.4) bounds (5.1). These are quantitative sufficient inequalities with a vanishing approximation modulus. No explicit power of h, and no uniform-in-R estimate for K_R or d_j, is asserted. A qualitative modulus at each fixed R is sufficient to choose one positive h after R and before every coefficient projection.

For source derivatives, take f_z(y)=Phi_k(y,z) or any prescribed finite source-coordinate or source-normal derivative, with z in a fixed compact subset of |z|<a separated from S_a. These form bounded smooth families in W_a. Differentiate the separated kernels in (5.5), then use the same compact-load argument and (5.6). Thus (5.1) also holds uniformly for these source derivatives, including mixed first-control/source derivatives. This adds no physical incident controls.

## 6. The exact remaining whole-source inequalities and original consumer

The finite joined screen is defined by the variational problem above. This avoids assigning an incorrect product node space or importing straight-screen coercivity. Define the actual quantities

    Delta_R=||s_(T_(R,tau))[p]-g_R(tau)||_(C^1(Q_R;Y)),
    epsilon_R^T=||s_(T_(R,tau))||_(W_a -> C^1(Q_R;Y)).                (6.1)

They are finite for each fixed R. The STILL UNPROVED large-distance obligations are

    Delta_R ->0,             epsilon_R^T ->0.                        (6.2)

Equivalently, for the illumination part let r_R be the complete trace p-S_T phi_0 and let D_T be the actual outgoing Dirichlet solution operator, with all traces taken in the quotient Hcal/V_0. The exact error is

    s_T[p]-(-S_T phi_0)=D_T[-r_R].                                   (6.3)

Combining (4.6) with (6.3), it suffices to prove

    ||D_T[-r_R]||_(C^1(Q_R;Y)) ->0.                                 (6.4)

The residual estimate (4.5) does not prove (6.4). The central target-kernel norm over a length-R arm is of order one, and an unweighted inverse estimate followed by that kernel bound does not yield a vanishing output. A pointwise ray test does not estimate the inverse on the residual. The full return estimate in (6.2) is independent and still needs the complete action on the unit ball of W_a. Its incident load is only O(1) in an unweighted arm Sobolev norm, so the same norm argument does not supply decay there either.

This return-load scale is attained by an admissible input: normalize w(y)=Phi_k(y,0) to M(w)=1. On any middle arm interval of length c_q R, all distances are comparable to R, and |w(y)|^2 is comparable to 1/R. Its L^2 trace norm there is bounded below independently of R. The central single-layer kernel has the same nonvanishing L^2 norm. These are lower bounds on input and kernel norms, not on their actual paired response through the inverse.

Here is the exact conditional positive-thickness consequence, with strict margins. Given any delta>0, (5.1) permits one h=h(R,delta)>0, uniform on Q_R and on M(w)<=1, such that

    ||s_C[p]-g_R||_(C^1(Q_R;Y))<=Delta_R+delta,
    ||s_C||_(W_a -> C^1(Q_R;Y))<=epsilon_R^T+delta.                    (6.5)

If Delta_R+delta<=gamma_*/(2sqrt(2)), the two-column real Jacobian error at ell_0 has operator norm at most sqrt(2)(Delta_R+delta), so the actual scalar Jacobian has smallest singular value at least gamma_*/2 on the entire box. If (6.2) is eventually established, choose delta_R tending to zero and one such positive h_R for each R; then the physical return constant is epsilon_R^T+delta_R tending to zero. For use by the later coefficient argument, freeze ONE finite R and that positive h_R, with all strict margins, before taking N to infinity. No geometry depends on N.

The endpoint cap curvature in (3.2) has scale at least c/h somewhere, because its tangent turns by a fixed angle over arclength O(h). Its tubular radius is therefore at most C h. The proposed separate reflected nodal layers have spacing pi/(k eta), independent of h. When h is small this spacing cannot be treated as a globally small normal graph on the cap. A separately constructed outer domain remains possible, but its full caps, turns and source need a new estimate. This cost is unchanged by the present tilt or transfer.

The remote material remains outside the central regular-input neighborhood. A later arm attaching it to a central obstacle crosses that neighborhood and contributes a distinct actual source/port term. Nothing in (5.1) deletes that term. Even a proof of (6.2) would give only E1/E2. The original final consumer remains

    Tr_(Gamma_outer)[p-P_(Gamma_inner) A_(Gamma_inner)^(-1)
                                      Tr_(Gamma_inner)p]=0

on the ENTIRE outer connected boundary, with the complete actual inner source. Whole-wall compatibility, a real inverse, all back faces/turns/caps and the final original equal-far-field conclusion are not established here.

## 7. Audit, source ledger, and recommended continuation

The unchanged earlier obstruction is the inadequacy of unweighted long-arm source norms. The new tilted geometry removes the explicit grazing half-amplitude term of the 120-degree redesign, but it does not provide a bent-screen inverse or a propagation theorem for the residual. The substantive new positive candidate is the full fixed-R transfer (5.1), including operator-norm return and actual derivatives; it does not merely thicken disconnected screens.

Two safeguards matter in that transfer. Strong convergence on each individual incident field would not imply convergence on the whole W_a unit ball without the compact separated-source map. Also uniform convergence of fields would not imply convergence of control derivatives: (5.6) is required. The common fixed-space pullback, chosen independently of h, is what supplies that equation without estimating a singular normal current on a shrinking cap.

The derivative assertion accompanying (4.5) needs care near moving endpoints. With t=A_j u on a fixed interval, a missing tail is a smooth phase times T(A_j(1-u)) or T(A_j u). Its A_j derivative includes (1-u)T'(A_j(1-u)) or uT'(A_j u), so the logarithmic endpoint derivative is multiplied by the vanishing distance factor divided by A_j. The singular logarithm of an isolated upper-endpoint kernel is canceled by the moving observation and the diagonal change of variables. The derivative is therefore bounded by the same fixed-strip H^1 estimate, with at most an additional bounded phase derivative. For cross blocks the kernel and its parameter derivative are smooth away from the common node; at the node both coordinates scale and move together, and the logarithmic singularity differentiates to a bounded homogeneous ratio. This is why differentiating on fixed pulled-back intervals is required, rather than separately claiming an H^(1/2) bound for a moving endpoint point source.

This round read current TASK, PROBLEM and GUIDANCE, the whole original connected-illumination note, the previous max3 draft and its continuation memory, and the C093--C095 positive-interface note. The historical material supplies the finite-configuration/strict-margin design discipline; no three-dimensional result is a two-dimensional premise here. Fresh gm_search/fact_search found no native connected-screen primitive or thickness/derivative transfer to cite.

Primary reading: arXiv:1909.05547v2, downloaded once to downloads/1909.05547v2.pdf and text extracted once beside it. Read text lines 130--520, including definitions, the exact Lemma 2.5, its complete compactness proof and Remark 2.6. Its v2 status was checked on the arXiv page. Matlas independently returned the exact Lemma 2.5. This is the new external result used, with full statement in Section 5. The exact-space single-line multiplier and tail mechanism were already read from arXiv:1407.6863v2 in the previous round; here they support only the written comparison residual derivation, not a uniform inverse for T.

Further diagnostic reading: reread downloads/1401.2817v1.txt lines 240--305. Its star-combined coercivity constant is one half the minimum radial normal component, and its high-frequency bounds allow constants depending on the fixed obstacle. It does not itself supply a uniform inverse for the degenerating thickness family. Searches about Mosco stability also returned Neumann/impedance problems; their scattering statements were not imported as Dirichlet thickening results. The abstract Hilbert-space lemma above is the applicable part.

Recommended continuation: pursue (6.4) and the complete return estimate in (6.2) for the explicitly tilted finite two-arm screen, using vertex/edge diffraction or a suitable oscillatory resolvent class. The strict cross-source gap (2.6) and residual envelope (4.5) are concrete starting data. Do not retry the untilted small-cross-residual claim or the unweighted kernel-times-inverse argument. Seek a bound for the actual complete residual-driven output and its two derivatives; retain the full outgoing input space. On acceptance of such a joined-screen result and of the transfer, one positive-thickness configuration can be selected without another growing-geometry or coefficient-projection limit.

No mathematical computation, additional actor, external publication, or fact submission was used. This candidate is not an original counterexample and does not claim one.
