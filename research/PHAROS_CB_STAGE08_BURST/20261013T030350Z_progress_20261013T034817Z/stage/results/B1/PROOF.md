# B1 — curved closed intersection: first saved formula

Status: exploratory derivation, not submitted and not a verified fact. Saved at the first natural tool point. This file is the single principal mathematical body.

Let gamma(s) be a unit-speed intersection curve, T=gamma', and let (e1,e2) be an oriented orthonormal normal frame satisfying

    T' = kappa1 e1 + kappa2 e2,
    e1' = -kappa1 T + omega e2,
    e2' = -kappa2 T - omega e1.

For X(s,u,v)=gamma(s)+u e1(s)+v e2(s), put h=1-kappa1 u-kappa2 v and D=partial_s+omega(v partial_u-u partial_v). Direct differentiation gives the actual Fermi metric and scalar Laplacian:

    g = h^2 ds^2 + (du-omega v ds)^2 + (dv+omega u ds)^2,
    Delta f = h^(-1) D(h^(-1) D f)
              + h^(-1) partial_u(h partial_u f)
              + h^(-1) partial_v(h partial_v f).

Equivalently Delta f=Delta_perp f-(kappa1 partial_u+kappa2 partial_v)f/h+h^(-1)D(h^(-1)Df).
Here omega is normal-frame twist; it equals Frenet torsion only for the Frenet frame where that frame exists. Frame holonomy must not be identified with a physical obstruction.

The full first-resonance equation, its principal coefficient at EVERY rational angle, and its closed-loop consumer are developed below. No global uniqueness consequence is claimed.

## 1. Actual physical entrance and conventions

Fix the original k>0, d, and coefficient-one p=exp(ik d.x). Assume the actual two whole-wall Dirichlet fields have equal complete complex far fields. Let E be their unbounded common exterior. We use an entire exposed smooth closed transverse curve gamma of length L. C044/C033 supplies this curve in the X branch; it does not supply physical equality in hidden fluid.

Write its constant common-fluid sector angle as alpha=p0*pi/q, 0<p0<q, gcd(p0,q)=1. Set e2=nu1 and e1=(nu2+cos(alpha)nu1)/sin(alpha). This is a smooth PERIODIC normal frame, including where the curvature vanishes. Write tau=omega in this frame. The wall rays and their rotated normals are

    v1=(1,0), w1=(0,1),
    v2=(cos alpha,sin alpha), w2=(-sin alpha,cos alpha).

The actual fiber graphs are y=t vi+fi(s,t)wi, fi=sum_(a>=2) f_i,a(s)t^a as smooth jets; f_i,a includes its factorial denominator. Let b_i=f_i,2, rho=kappa.y, J=-Y partial_X+X partial_Y, D=partial_s-tau J, beta=D rho. Thus beta=(kappa1'-tau kappa2)X+(kappa2'+tau kappa1)Y.

Every sufficiently small common-fluid quadrant lies in E. Limits of every derivative from this quadrant give common boundary jets for U1,U2. Separate smooth extensions through the walls serve ONLY to represent jets; neither extension is asserted to solve the PDE in material. True-side differentiated PDEs and both original zero traces give all identities below. This is exactly the entrance proved in the read C075/C033 carrying argument and independently checked in R2.

For any nonzero real linear combination u of Re U and Im U, let P_j be its degree-j transverse Taylor section. Physical finite boundary order implies a least globally nonidentically-zero degree n exists. Then q divides n, n>=2, and

    P_n=A(s) H_n, H_n=Im(X+iY)^n,

with real smooth periodic A not identically zero. The same formulas hold for the complex field with complex A. No constant pointwise vanishing order and no nonvanishing of A everywhere is assumed.

## 2. Explicit finite differential equation for arbitrary q

The exact operator, with ALL coefficient derivatives included, is

    Delta=Delta_perp-(1-rho)^(-1) kappa.grad
          +(1-rho)^(-2)D^2+(1-rho)^(-3)beta D.                 (2.1)

For j>n the polynomial source F_(j-2)=Delta_perp P_j is explicitly

    sum_(l=n)^(j-1) rho^(j-l-1) kappa.grad P_l
    -sum_(l=n)^(j-2) (j-l-1)rho^(j-l-2)D^2 P_l
    -sum_(l=n)^(j-3) binom(j-l-1,2)rho^(j-l-3)beta D P_l
    -k^2 P_(j-2).                                           (2.2)

Empty sums and coefficients P below n are zero. This follows by expanding the three powers of 1-rho in (2.1); it is finite at every printed degree. In particular

    D^2(A H_n)=(A''-n^2 tau^2 A)H_n
                  -n(2tau A'+tau' A)C_n, C_n=Re(X+iY)^n.     (2.3)

For explicit wall coefficients define

    g_i(d,a)=sum_(t1+...+ta=d, each t>=1) product_(h=1)^a f_i,t_h+1.

Then the required values of P_j on the two unit rays are

    B_ij=-sum_(l=n)^(j-1) sum_(a=1)^min(l,j-l)
          g_i(j-l,a) (partial_wi^a P_l)(vi)/a!.              (2.4)

This is the exact polynomial Taylor expansion of each COMPLETE graph substitution; it retains products of lower wall coefficients as well as the newest coefficient.

For F=sum_(a=0)^(j-2) F_a X^(j-2-a)Y^a define R_j F=sum_(a=0)^j c_a X^(j-a)Y^a by c0=c1=0 and

    c_(a+2)=[F_a-(j-a)(j-a-1)c_a]/[(a+2)(a+1)].

For n<j<n+q, set

    P_j=R_j F_(j-2)+B_1j C_j
        +[B_2j-(R_j F_(j-2))(v2)-B_1j cos(j alpha)]H_j/sin(j alpha). (2.5)

Every denominator is nonzero because q does not divide these j. Equations (2.2),(2.4),(2.5), starting from AH_n, are a finite explicit formula for differential operators T_j with P_j=T_j A. They require exactly q-1 polynomial inversions, not an infinite compatibility assumption or an unspecified older load. The first correction can also be read directly:

    P_(n+1)=A[ rho H_n/2 -n b1 C_(n+1)
                     +n(b1 cos alpha-b2)H_(n+1)/sin alpha]. (2.6)

Put m=n+q and psi(theta)=sin(m theta). The FIRST resonant transport equation, with its normalization fixed for all subsequent coefficient formulas, is

    L_n A := integral_0^alpha psi(theta)F_(m-2)(s,cos theta,sin theta)dtheta
               -m[B_1m-cos(m alpha)B_2m] =0.               (2.7)

Here every lower P_j in F and B is the finite expression (2.5). This is an actual real scalar differential operator, completely determined by the displayed sums; no circular/planar specialization occurs. The integration is of finite trigonometric polynomials and is elementary. Indeed if P_m=r^m p(theta), its angular equation is p''+m^2p=F, and integration against psi gives exactly m[B_1m-cos(m alpha)B_2m]. The equation is equivalent to the C075 resonant boundary defect. At this degree a new free H_m coefficient remains subject to later resonances.

Its highest NEW wall-jet term is explicitly

    m n [f_1,q+1-(-1)^p0 f_2,q+1] A.                      (2.8)

Thus curvature, twist, their derivatives, both walls, and all intermediate states enter (2.7). The first equation is necessary, not sufficient for a full jet or an actual field.

For completeness it can be written WITHOUT recursively unknown lower sections. Let F_(j,l) be the summand operator on P_l in (2.2), and B_(i;j,l) the summand operator in (2.4). For n<j<m define the explicit polynomial-valued differential operator

    K_(j,l)P=R_j F_(j,l)P+(B_(1;j,l)P)C_j
      +[(B_(2;j,l)P)-(R_j F_(j,l)P)(v2)
                         -cos(j alpha)(B_(1;j,l)P)]H_j/sin(j alpha).

Define the scalar-valued operator

    T_(m,l)P=integral_0^alpha psi (F_(m,l)P)(cos theta,sin theta)dtheta
                   -m[B_(1;m,l)P-cos(m alpha)B_(2;m,l)P].

The ACTUAL complete differential operator is the finite noncommuting composition sum

    L_n=sum_(n=i0<i1<...<it=m)
             T_(m,i_(t-1)) K_(i_(t-1),i_(t-2)) ... K_(i1,n) (H_n .). (2.9)

For t=1 the summand is simply T_(m,n)(H_n .). There are at most 2^(q-1) paths. Operator compositions act in the displayed order, so every derivative of every lower geometric coefficient is included. Expanding D=partial_s-tau J and applying the ordinary product rule puts this exactly in the form sum c_a(s)partial_s^a used in (4.1); no unspecified forcing or independent lower amplitude remains in this first-resonance equation. This unrolling is just finite elimination, not a new physical hypothesis.

## 3. Principal coefficient at every rational angle

Write (n+1)_a=(n+1)(n+2)...(n+a), with empty product 1. The following are newly derived candidate coefficient formulas, not separately verified facts. In the normalization (2.7), the order is at most q-1.

If q=2r is EVEN, its coefficient of A^(q-1) is

    c_(q-1)=(-1)^(r-1) n(n+q) tau /
                        [4^(r-1) (n+1)_(q-1)].             (3.1)

If q=2r+1 is ODD, put epsilon=(-1)^p0 and

    G_alpha=epsilon sin(alpha)kappa1+(1-epsilon cos(alpha))kappa2
                                      +2(epsilon b2-b1).

Then its coefficient of A^(q-1) is

    c_(q-1)=(-1)^(r+1) n(n+q) G_alpha /
                           [2*4^r (n+1)_(q-1)].            (3.2)

In particular no nowhere-zero-curvature or nowhere-zero-twist assumption enters the undivided equation. Those assumptions would enter ONLY to solve for the highest derivative. Vanishing of (3.1) or (3.2) means the actual order drops there; it is not permission to divide or delete that point.

### Proof of the order reduction and even-q coefficient

Each pair of tangential derivatives costs at least two normal degrees. If q is odd this gives order at most q-1. If q=2r, the only order-q chain uses the principal partial_s^2 at r successive degree-two steps. The highest-derivative coefficient at degree n+2a is

    c_a R^(2a)H_n A^(2a),
    c_a=(-1)^a/[4^a a!(n+1)_a], R^2=X^2+Y^2.              (3.3)

It vanishes on both rays, including at the final resonant step, so its resonant defect is zero. This proves the order-q cancellation.

To obtain order q-1, all steps must again have degree two. A degree-one normal/graph step loses one derivative but has the wrong parity to total an even q with the remaining degree-two steps; a degree-three principal step has the same parity problem; any other loss is at least two. The only surviving loss of one derivative is the term 2tau J partial_s in -D^2. Derivatives of tau lower the order further. Thus its coefficient is computed by freezing tau and suppressing curvature, walls and k only FOR THIS PRINCIPAL COEFFICIENT.

Let Q_a(theta) be the coefficient of tau A^(2a-1) at degree n+2a. For a<r it has zero endpoint values and

    [partial_theta^2+(n+2a)^2]Q_a=-Q_(a-1)+2n c_(a-1)cos(n theta), Q_0=0.

Let I=integral_0^alpha psi cos(n theta)=2(n+q)/[q(2n+q)] (p0 is odd). Set d_a=(integral psi Q_a)/(2n I), and

    a_j=4j(n+j), b_j=4(j-r)(n+j+r).

Then d0=0, d_a=(-d_(a-1)+c_(a-1))/b_a for a<r. The final angular residual is 2n I(c_(r-1)-d_(r-1)). Direct finite elimination gives

    c_(r-1)-d_(r-1)
      =(-1)^(r-1) r/[4^(r-1)(n+1)_(r-1)(n+r+1)_(r-1)].

Multiplication by 2n I yields (3.1). To check the finite sum without invoking an external summation theorem, reduce it to

    sum_(a=0)^(r-1) (-1)^a binom(r-1,a)(n+r+1)_a/(n+1)_a
        =(-1)^(r-1) r!/(n+1)_(r-1).

Use (n+r+1)_a/(n+1)_a=(n+a+1)_r/(n+1)_r and take r-1 forward differences of the degree-r rising-factorial polynomial. Each difference obeys Delta(x)_r=r(x+1)_(r-1), proving the identity.

### Proof of the odd-q coefficient

Conjugate ONLY the jets by W=h^(1/2)U. A direct product-rule calculation gives

    h^(1/2)(Delta+k^2)h^(-1/2)
      =Delta_perp+D(h^(-2)D)+V,
    V=k^2+|kappa|^2/(4h^2)+(D beta)/(2h^3)+5 beta^2/(4h^4). (3.4)

Multiplication by h^(1/2) preserves zero traces and the leading amplitude. The resonant residual (2.7) is unchanged: all lower PDE and trace residuals vanish, and multiplication by a scalar with constant term 1 cannot alter the first nonzero residual. This also follows by adding the boundary defect of h^(1/2)'s contribution, whose Laplacian has exactly the corresponding endpoint integral.

The pure even-degree highest coefficients of W are (3.3). At odd degree n+2a+1, the coefficient Q_a(theta) of A^(2a) obeys

    [partial_theta^2+(n+2a+1)^2]Q_a=-Q_(a-1)-2 c_(a-1)rho(theta)sin(n theta),
    Q_a(0)=-n c_a b1, Q_a(alpha)=-n c_a cos(n alpha)b2.    (3.5)

For a=0 the right side is zero. Terms containing tau, derivatives of curvature, or V lose at least one further tangential derivative and hence do not affect this coefficient. Let t=epsilon b2-b1, C=integral psi rho sin(n theta), and I_a=integral psi Q_a. Integrating (3.5) gives

    d_a I_a=-I_(a-1)-2c_(a-1)C-mn c_a t,
    d_a=4(a-r)(n+a+r+1), I_(-1)=c_(-1)=0, a=0,...,r-1.

The final residual is -I_(r-1)-2c_(r-1)C-mn c_r t. Its two finite-sum coefficients are

    coefficient of mn t =(-1)^(r+1)/[4^r(n+1)_(2r)],
    coefficient of C =(-1)^r r(r+1)/[4^(r-1)(n+1)_(r-1)(n+r+2)_(r-1)].

Both follow from the same rising-factorial forward-difference calculation above, with orders r and r-1 respectively. Finally product-to-sum gives

    C=-2nm[epsilon sin(alpha)kappa1+(1-epsilon cos(alpha))kappa2]
                       /[(q^2-1)((2n+q)^2-1)].

Substitution proves (3.2), including both quadratic wall jets. For q=3 in a planar frame with kappa1=-K,kappa2=0, writing delta=2(b2-epsilon b1)/sin(alpha) gives G_alpha=-epsilon sin(alpha)(K-delta). This agrees, up to the fixed nonzero normalization, with the previously accepted planar unmatched-jet coefficient P=K-delta. This is a sign/scope check, not a reliance on a circular model.

## 4. Actual closed-loop transport, including both real phases

All coefficients of the real operator (2.7) are smooth and L-periodic. Let r_n be its actual order after identically zero top coefficients have been removed. On a loop where its top coefficient c_(r_n) is NOWHERE ZERO and r_n>=1, the equation is equivalent to the explicit companion transport

    Y'=B_n(s)Y, Y=(A,A',...,A^(r_n-1))^T,
    B_n has ones on the upper adjacent diagonal and last row
              -(c0,c1,...,c_(r_n-1))/c_(r_n).              (4.1)

Define Phi_n by Phi_n'=B_n Phi_n, Phi_n(0)=I, and M_n=Phi_n(L). Then the complete smooth periodic amplitude space is

    K_n=ker(M_n-I),  dim_R K_n=dim_R ker(M_n-I),
    det M_n=exp(-integral_0^L c_(r_n-1)/c_(r_n) ds).       (4.2)

The first equality identifies a solution with its initial derivative vector. Periodicity of that vector and the periodic coefficients imply periodicity of the entire solution and every derivative. The determinant follows by differentiating det Phi (or its alternating multilinear expansion), since tr B_n=-c_(r_n-1)/c_(r_n). For a regular first-order equation the necessary and sufficient amplitude condition reduces to integral c0/c1=0. For higher order det M=1 is neither necessary nor sufficient for eigenvalue 1; the actual fixed-space condition must be used.

If the top coefficient has zeros, (4.1) is only an interval equation between them. The undivided smooth identity (2.7), all smooth matching jets, and later transverse equations must be retained at every zero. An arbitrary C-infinity zero set may have accumulation or intervals; no finite set of transfer matrices is asserted. If r_n=0, use c0(s)A(s)=0 directly. If L_n is identically zero, K_n is the full space of smooth periodic functions at this first-resonance level. Thus the monodromy assertion introduces no hidden regularity assumption into the general finite-jet identity.

For an actual same-plane pair define V=span_R{Re U,Im U} as true-fluid germs and V_j={u in V: all transverse sections of degrees <j vanish identically on the closed curve}. The unit plane implies dim_R V=2: an identically zero real phase on a fluid open set would continue throughout the connected own exterior, contradicting the nonzero incident sinusoid along an unbounded sequence on the incident ray. Each nonzero u has some finite transverse degree by physical finite boundary order. Since V has dimension two, its decreasing filtration eventually becomes zero (otherwise it stabilizes at a nonzero space flat to all orders).

For each admissible n the leading-section map gives an injection

    V_n/V_(n+1) --> K_n,
    2=dim_R V <= sum_(n in q*N) dim_R K_n.                (4.3)

Here K_n means the smooth periodic kernel of the undivided operator, including the singular cases just specified. Equation (4.3) is the correct TWO-PHASE consumer. Either one degree supports two independent leading profiles, or cancellation with CONSTANT real coefficients reveals a second nonzero field with a different leading degree. Pointwise complex proportionality of two functions is insufficient for such cancellation. In particular, a one-dimensional leading kernel at one degree does not imply constant phase of the full field.

A demonstrated bound sum dim K_n<=1, for the actual geometry and every n, would exclude the actual same-data pair. This manuscript does NOT prove that bound. Formula (3.1) yields regular order q-1 wherever tau!=0 for even q; (3.2) does so wherever G_alpha!=0 for odd q. Their signs/nonvanishing alone do not bound the periodic kernels across all n.

There is a sharper explicit alternative whenever the actual operator has regular order two (in particular q=3 with G_alpha nowhere zero). If both physical phase profiles survive independently at the SAME degree n, then they form a fundamental real pair, their Wronskian is nowhere zero, and

    W'=-(c1/c2)W,
    integral_0^L c1/c2 ds=0, and M_n=I_2.                 (4.4)

The integral follows because their Wronskian is periodic, and M_n=I follows because both independent initial vectors are fixed. If the leading profiles are dependent instead, constant real cancellation produces a higher leading degree; then two different n must support nonzero periodic kernels. These alternatives preserve both phases and make clear why a determinant condition at just one degree cannot complete the physical exclusion. For general regular order r_n, the exact statement remains that M_n must have the corresponding number of linearly independent fixed vectors, not merely determinant one.

## 5. Moving-frame holonomy is not an additional physical obstruction

The wall-adapted frame in section 1 is periodic by construction; ordinary periodicity in (4.2) is consequently the correct condition. There is no extra requirement that exp(i n integral tau)=1. Such a factor arises if one changes to a parallel normal frame and forgets the frame transition.

Indeed rotate the normal frame by an angle chi(s): e1_new=cos chi e1+sin chi e2, e2_new=-sin chi e1+cos chi e2. Then tau_new=tau+chi', theta_old=theta_new+chi, and

    (partial_s-tau_new partial_theta_new)f_new
          =[(partial_s-tau partial_theta_old)f_old] after substitution.

Choosing chi'=-tau makes the new frame parallel but generally nonperiodic. The wall rays then rotate by -chi(s), and the two harmonic coefficients of degree n rotate by n chi(s). Their endpoint transition is exactly the inverse of the frame's normal holonomy. In any finite transported state, if Y_new=G(s)Y_old, its fundamental matrix transforms as

    M_new=G(L) M_old G(0)^(-1),
    required endpoint relation: Y_new(L)=G(L)G(0)^(-1)Y_new(0).

Subtracting these relations is equivalent to (M_old-I)Y_old(0)=0. Calling the coordinate phase exp(i n[chi(L)-chi(0)]) a second constraint would count the frame change twice. The coefficients in (3.1)--(3.2) are evaluated in the fixed wall-adapted frame, whose rotation relative to the walls is physical geometric data; tau is not necessarily Frenet torsion.

## 6. Link to the actual wall source and first unpaid arrow

After exposure to B2 and R2 drafts at 03:19 UTC, I checked the following precise interface. On wall 1, let q1 denote the ORIGINAL physical unit-normal source density. At leading order

    q1(s,t)=n A(s)t^(n-1)+real geometric lower corrections
                     +(n+q)B(s)t^(n+q-1)+...,

where B H_(n+q) is the new free resonant amplitude. The first contribution involving B to the fiber-tangential current one-form Im(conj(q1)dq1) is

    n q(n+q) Im(conj(A)B)t^(2n+q-3)dt.                   (6.1)

Other terms at that degree are retained; (6.1) identifies ONLY the new B-dependent part. It is unaffected by lower real metric corrections because those start at higher fiber order for this first B contribution. Later resonances constrain B, so no arbitrary B is claimed realizable.

B2's candidate proves that the current one-form of an actual unit-plane source cannot have zero FULL jet at even one original wall point. Its proof uses finite boundary order of every real phase and the real collar PDE. This is consistent with (4.3): first-resonance locking of A alone leaves (6.1) and higher new amplitudes. I do not promote the sibling candidate to an accepted predecessor.

FIRST UNPAID ARROW: derive from the complete physical source and arbitrary actual geometry a restriction that prevents two independent real phases from surviving ALL the resonant equations, either via a uniform periodic-kernel bound in (4.3) or via full-jet source-current vanishing. Equations (2.7), (3.1), (3.2), and (4.2) compute genuine necessary conditions; they do not supply that restriction. No physical pair/root/radius/donor search is made, and no global N/X/CB/SC theorem is claimed.

## 7. Scope and evidence status

The general recurrence and actual one-sided entrance are C075/C033 methods, not newly claimed. The explicit parity-dependent principal coefficients (3.1)--(3.2), their derivation, and the all-degree monodromy organization are the candidate mathematical output of this helper. Their proof is analytic, without executable mathematical computation. The finite sums and all signs are displayed for direct nonauthor checking. The result does not assume or imply convergence of a formal normal series, continuation through material, or an outgoing realization of prescribed amplitudes.

No descendants, fact_submit, fact-graph modification, external publication, or independent-verifier claim. Full general X, N, CB, and SC remain open.
