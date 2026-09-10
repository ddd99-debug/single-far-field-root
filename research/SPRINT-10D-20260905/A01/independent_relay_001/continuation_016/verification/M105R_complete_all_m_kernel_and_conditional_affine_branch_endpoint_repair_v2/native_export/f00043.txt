# All-azimuthal homogeneous kernel: independent analytic reconstruction

AUTHOR CANDIDATE. This proof proves its finite computational lemmas through the complete attached code and exact integer records, and then proves the unsampled infinite conclusions. No previous verifier verdict is a premise. It proves injectivity and the precise first-variation classification; only its final branch consequence is conditional on the separately specified actual QTAIL failure. It is not an original fixed-plane inverse-obstacle theorem.

## 1. Definitions and exact finite boundary of the argument

The dimensionless wavenumber is one. Let a<b be the first two positive zeros of j1, put A_r=j1'(r) at r=a,b, rho=(1-t^2)^(1/2), chi=rho exp(i phi), and U0=j1(r)chi. The radial functions are h_l=j_l+i y_l with the real spherical Bessel normalization of the complete generic source. Write

    R_l^(m)(t)=rho^m P_l^(m)(t),  l>=m,
    q_j=h_j(b)/h_j(a), beta_j=conjugate(q_j),
    delta_j=q_j-beta_j, d_j=beta_(j+2)-beta_j,
    kappa_j^(m)=(j-m)(j-m-1)/[2(m+1)(2j+1)], j>=m,
    p_j^(m)=kappa_j^(m) delta_j/d_j,
    t_j^(m)=-(kappa_(j+2)^(m)+1)delta_(j+2)/d_j.        (1)

We use the complex norm |z|_1=|Re z|+|Im z|, and on bounded sequences its supremum. Multiplication by z has operator norm |z|_1 in this real two-component norm, and |z w|_1<=|z|_1|w|_1.

The finite lemmas needed for the efficient version of the theorem are:

F0. The coarse exact root enclosures 4<a<9/2, 77/10<b<8 and a/b<3/5, and d_j!=0 for 0<=j<=131.

F1. For m=0,1,2,3,4 the finite principal matrix H_m on n=m+2,...,129 of

    (A_m x)_n=-p_(n-2) x_(n-2)
          +(1-t_(n-2)+p_n)x_n+t_n x_(n+2),            (2)

with x_m=x_(m+1)=0, is invertible with ||H_m^(-1)||<=10^6.

F2. For the baseline m=5 and every integer 7<=n<=129,

    |p_(n-2)|_1+|t_(n-2)|_1+|p_n|_1+|t_n|_1
                               <151/250.             (3)

All quantities in F0--F2 are those defined in (1), at the actual roots. The complete new driver exact_all_m_certificate.py and the unchanged original_interval_source.py are attached, together with all five head reports, the complete m5 row report and CERTIFICATE.json. They prove F0--F2 with the stronger head inverse bound 13 by the interval reasoning in Section8. The older four-block proof by itself does not include m=4 or F2. These exact finite lemmas, their complete generating code and integer records are part of the present candidate proof and its full review scope, not unproved external hypotheses. Section8 explains their computation and the independent stored-integer readback. A finite row sum exceeding one is not a counterexample to invertibility.

## 2. Uniform radial estimates, without an uncomputed tail

For B_l=(2l-1)!! the finite outgoing polynomial formula and its consequence are

    h_l(r)=(-i)^(l+1)e^(ir)/r
             sum_(v=0)^l (l+v)!/[v!(l-v)!](i/(2r))^v,
    |h_l(r)|^2=r^(-2) sum_(v=0)^l
        (l+v)!/(l-v)! (2v)!/[v!^2(2r)^(2v)].         (4)

For completeness, if z=r h_l and K=|z|^2, the radial ODE implies
K'''+4(1-l(l+1)/r^2)K'+4l(l+1)K/r^3=0. The finite formula makes K a polynomial in r^(-2), with constant one. Substitution gives
C_(v+1)=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)]. This proves the second identity in (4), including its positive coefficients and top coefficient B_l^2. Descending from that top coefficient, the ratio of successive contributions is at most 2r^2/[(l+1)k], where k is the downward step. Summing the exponential majorant and taking square roots gives

    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1)exp(r^2/(l+1)). (5)

The convergent j_l series gives

    |j_l(r)|<=r^l/(2l+1)!! exp(r^2/[2(2l+3)]).        (6)

In particular h_l has no positive real zero, also immediate from its Wronskian j_l y_l'-j_l' y_l=1/r^2. Define

    E_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].              (7)

For j>=128, (5), F0 and 64/131+81/516<2/3 imply

    |q_(j+2)/q_j|
       <=(a/b)^2 exp(b^2/(j+3)+a^2/(j+1))
       <(9/25)exp(2/3)<18/25<3/4.                  (8)

One elementary proof of exp(2/3)<2 sums through degree three and bounds subsequent terms by their first term times a geometric series of ratio 2/15. Thus |d_j|>|q_j|/4.

For a complex number h=j+i y with real j,y, comparison with its purely imaginary part in the quotient shows, directly,

    |delta_j|/|q_j|
       <=2(|j_j(a)|/|h_j(a)|+|j_j(b)|/|h_j(b)|)
       <=4E_j.                                      (9)

Here (5)--(6), r<=8 and the exponential factor less than two give |j_j(r)|/|h_j(r)|<=E_j. Also

    E_(j+1)/E_j=64/[(2j+1)(2j+3)]<1/1000.           (10)

For every m>=0 and j>=m, kappa is nonnegative: at j=m or m+1 it is zero; otherwise both numerator factors are positive. Moreover

    0<=kappa_j^(m)<=j(j-1)/[2(2j+1)]<=j/4.           (11)

To include all endpoints, put h=j-m in {0,...,j}. The integer product h(h-1) is nonnegative, including h=0,1, and is at most j(j-1). Since m+1>=1, this proves the middle upper bound. The final difference is j/4-j(j-1)/[2(2j+1)]=3j/[4(2j+1)]. Thus the final comparison is strict for j>=1 and is equality at j=m=0. Both zero-numerator cases j=m and j=m+1 are included with their appropriate strictness. Equations (8)--(11) yield uniformly in all such m, for j>=128,

    |p_j^(m)|<=4j E_j,
    |t_j^(m)|<=4(j+6)E_(j+2).                        (12)

In the second inequality one may first obtain 3(j+6)E_(j+2), using the ratio 3/4 in (8), and then weaken it as displayed. Conversion to |.|_1 costs at most two. Consequently every row of A_m-I at n>=max(130,m+2) has coefficient row norm bounded by

    64(n+6)E_(n-2).                                 (13)

Indeed the four summands before this weakening are at most
8[(n-2)E_(n-2)+(n+4)E_n+n E_n+(n+6)E_(n+2)]. The row's diagonal correction is p_n-t_(n-2), so the four-term bound really controls all three matrix entries.

There is an entirely elementary uniform numerical margin. Since 2k-1>=k,
255!!>=128! and 257!!>=129!>=128!. Splitting the factors of 128! into the dyadic ranges 65..128,33..64,17..32,9..16,5..8,3..4 gives

    128! >=2^(6*64+5*32+4*16+3*8+2*4+1*2)=2^642,
    E128 <=2^(1+3*257-1284)=2^(-512).

Because 2^10>10^3, one has 2^350>10^105 and therefore

    10^5 E128<10^(-100).                             (14)

The sequence (n+6)E_(n-2) decreases for n>=130 by (10). Its maximum is 136 E128. Thus (13) is less than 10^5 E128 at every tail row. This covers an unbounded set of m and n without sampling it.

## 3. All-m domination and the infinite inverse

For 0<=m<=j-1, exact subtraction gives

    kappa_j^(m)-kappa_j^(m+1)
      =(j-m-1)(j+m+2)/[2(2j+1)(m+1)(m+2)]>=0.       (15)

In particular kappa_j^(j-1)=kappa_j^(j)=0. For a fixed baseline m_* and j>=m>=m_*, both nonnegative real factors kappa_j^(m) and kappa_(j+2)^(m)+1 are bounded by their m_* versions. The remaining complex quotients in (1) do not depend on m. Thus the |.|_1 norms of p and t are individually dominated by the corresponding baseline norms. This does not compare cancelled diagonal expressions; it bounds their separate terms.

Apply this with m_*=5. For m>=5 and n>=m+2 with n<=129, (3) bounds the full row norm of A_m-I by 151/250. For larger n, (13)--(14) do so with a much smaller bound. At the first row x_m=0 and p_m=0. The next parity begins with x_(m+1)=0 and p_(m+1)=0. No fictitious lower variable enters either row. Hence for EVERY m>=5,

    ||A_m-I||<=151/250<1,
    ||A_m^(-1)||<=250/99.                            (16)

The inverse is the convergent operator series sum_(v>=0)(I-A_m)^v; multiplication of its finite partial sums leaves a norm remainder tending to zero. In particular m>=128 has no finite head at all and follows already from (13).

For each 0<=m<=4, let A_(m,0) be H_m direct summed with the identity for n>=130. The omitted couplings in the last two head rows are t128,t129. Their |.|_1 norms are bounded by (12) and (10), and are less than 10^5 E128. All tail rows, including their couplings to indices 128 and 129, satisfy (13). Therefore

    ||A_m-A_(m,0)||<10^(-100),
    ||A_(m,0)^(-1)(A_m-A_(m,0))||<10^(-94).           (17)

F1 and the same Neumann-series argument prove a bounded inverse on the whole sequence space for each remaining m. This is the necessary joining of the finite interval calculation to the unsampled infinite operator. Neither an invertible finite truncation alone nor a rounded finite residual would prove it.

The attempted baseline m_*=4 four-term bound is separately retained as a failed sufficient hypothesis. It is not used in (16). A norm bound above one cannot be silently replaced by an alleged inverse bound, and failure of this particular norm test does not contradict (17).

## 4. Reduction from the genuine paired wall equations

Fix any m>=0 and let two outgoing fields in the paired sectors have rapid inner traces:

    z_(m+2)=sum_(l>=m+2)e_l h_l R_l^(m+2),
    z_(-m)=sum_(l>=m)c_l h_l R_l^(m).

Suppose z_(m+2)=conjugate(z_(-m)) at BOTH r=a and r=b. A sequence is rapid here if sum_l(1+l)^N times its absolute value is finite for every N. For fixed m this ensures convergence of every angular derivative and legitimates the following projections and sums.

The differentiated Legendre identities

    t P_l^(m+1)=(l-m)P_l^(m)
           +sum_(m<=j<=l-2, same parity)(2j+1)P_j^(m),
    (1-t^2)P_l^(m+2)-2(m+1)tP_l^(m+1)
           +[l(l+1)-m(m+1)]P_l^(m)=0

give the exact identity

    R_l^(m+2)=-(l-m)(l-m-1)R_l^(m)
       +2(m+1)sum_(m<=j<=l-2, same parity)(2j+1)R_j^(m). (18)

For the first displayed identity, start from tP_l'=lP_l+sum(2j+1)P_j, obtained by telescoping P'_(j+1)-P'_(j-1)=(2j+1)P_j, and differentiate m times; all terms with j<m vanish. The second is the m-fold differentiated Legendre ODE. This supplies the formula for every l and m, not only tested low orders.

Put x_l=e_l h_l(a), x_m=x_(m+1)=0. Project (18), subtract the inner equation times beta_j from the outer one, and eliminate conjugate(c_j). The result is the full convergent equation

    sum_(l>=j+2, same parity)(q_l-beta_j)x_l
                                  =kappa_j delta_j x_j, j>=m. (19)

The q_l are bounded: (5) gives |q_l|<=C(a/b)^(l+1), with a finite enlargement for the head. Thus (19) is absolutely convergent. Subtracting its equations at j and j+2 gives, for the genuine tail X_(j+2)=sum_(l>=j+2, parity)x_l,

    X_(j+2)=p_j x_j+t_j x_(j+2).                     (20)

Subtracting (20) at adjacent parity indices gives exactly A_m x=0, with A_m in (2). The all-m bounded inverse in Section3 forces x=0. The inner equation (18) then forces c_j h_j(a)=0 for every j, so both fields vanish. This proves homogeneous paired injectivity on rapid traces.

For this necessary direction no constant at infinity was thrown away: (20) was derived directly from the actual convergent sums. Once x=0 the original inner equation makes every c_j vanish, including j=m,m+1. The present kernel theorem makes no new surjectivity claim for arbitrary forcing. Thus no reverse reconstruction or suppressed low-mode compatibility is a hidden premise; the infinite joining that it needs is the full operator inverse in (16)--(17).

## 5. Smooth spherical traces and completeness of all pairs

Let G solve Helmholtz on r>a, be smooth up to the inner sphere and throughout its exterior, and be outgoing. Assume at r=a,b

    G=-A_r chi H_r,                                  (21)

where H_r is real and C-infinity on S2. No division by chi at a pole is required by this hypothesis.

Expand a smooth trace in the standard orthonormal spherical harmonics. Repeated integration by parts with the spherical Laplacian shows that its coefficients decay beyond every power of l: for l>=1, multiplication by [l(l+1)]^N moves the Laplacian N times onto the smooth trace, whose L2 norm is finite. This also gives convergence with arbitrary derivatives, since the finite degree eigenspaces and their derivatives have polynomial norms. For each fixed azimuthal order k, the unnormalized basis R_l^(|k|)(t)exp(ik phi) has squared norm

    4pi (l+|k|)!/[(2l+1)(l-|k|)!].                  (22)

Its norm and reciprocal have at most polynomial growth in l for that fixed k. Consequently the coefficients in this basis are rapid as well. One does not require constants uniform in |k| for the argument below.

Helmholtz separation gives each radial coefficient as a linear combination of j_l and y_l. The outgoing condition makes it a multiple of h_l. Conversely the rapid trace on r=a determines those multiples uniquely, since h_l(a)!=0; the separated expansions agree with G for r>=a by the ODE. Thus the fixed-order traces have exactly the form required in Section4.

Writing H_r=sum_k H_(r,k)(t)exp(ik phi), realness implies H_(r,-k)=conjugate(H_(r,k)). Equation (21) therefore gives, pointwise away from the poles and then by continuity,

    G_(m+2)(r,t)=conjugate(G_(-m)(r,t)),  m>=0.        (23)

Every pair in (23) is killed by Section4. The integers occur without overlap as
(-m,m+2) for m=0,1,...; their union is all azimuthal orders except 1. Completeness of the Fourier expansion leaves only order one. This is an exact termwise zero conclusion, so no limit interchanging an m-dependent inverse estimate is involved.

The remaining scalar amplitude has the form

    G=sum_(l>=1)c_l h_l R_l^(1) exp(i phi).

From (21) its scalar imaginary part is zero at both walls. Orthogonality of the real R_l^(1) implies Im(c_l h_l(a))=Im(c_l h_l(b))=0. Writing c_l=p_l+i q_l with real p_l,q_l gives the two-by-two system with rows (y_l(a),j_l(a)) and (y_l(b),j_l(b)).

For l>=2 its determinant is nonzero by the following full argument. Let z=r j1(r), which has no zero on (a,b) and vanishes at both endpoints. Its ODE gives, for compactly supported smooth f,

    integral_a^b [|f'|^2+(2/r^2-1)|f|^2]dr
            =integral_a^b z^2 |(f/z)'|^2 dr>=0.       (24)

This holds for complex f by its real and imaginary parts; the left inequality extends by density to H1_0(a,b). Adding [l(l+1)-2]/r^2 makes it strictly positive for every nonzero f in that space. A zero determinant would give a nonzero combination f=r(alpha j_l+beta y_l) with both boundary values zero; the radial equation and integration by parts would make the strictly positive form zero. The Wronskian prevents this combination from being identically zero. This contradiction proves the determinant claim.

For l=1 the j1 wall values vanish and y1(a),y1(b) are nonzero. Thus p1=0, q1=eta is arbitrary real. The COMPLETE homogeneous first-variation kernel under F0--F2 is exactly

    G_eta=i eta h1(r)chi, eta in R.                  (25)

At either wall y1=-1/(r^2 A_r), by the Wronskian. Hence G_eta/chi=-eta y1 is real, and its height difference eta y1/A_r is a constant smooth function. This verifies the converse, including the poles.

## 6. The entire scalar second-source change, with both walls retained

Let F=u+v exp(2i phi) be the selected forced 0,2 solution, with v=conjugate(u) at a,b, and W=F-U0. Add (25): F_eta=F+C(r)rho exp(i phi), C=i eta h1. The associated first height H=-F_eta/(A_r chi) is real.

Use the derivative convention U_epsilon=U0+epsilon W_eta+epsilon^2 V/2+o(epsilon^2), and radial walls r_epsilon=r+epsilon H+epsilon^2 K/2+o(epsilon^2). Differentiating the actual zero-wall identity twice gives

    V+2H(W_eta)_r+H^2(U0)_(rr)+K(U0)_r=0.            (26)

Here (U0)_r=A_r chi, (U0)_(rr)=-2A_r chi/r. Divide by chi away from poles, take the imaginary part and use that H,K,F_eta/chi are real at a,b. As (W_eta)_r=(F_eta)_r-A_r chi, all subtracted seed terms are real, yielding

    Im(V/chi)=(2/A_r) Im(F_eta(F_eta)_r/chi^2).       (27)

Every radial derivative is taken before restriction to a or b. No equality valid only at an endpoint was differentiated.

The azimuthal average of the old product is (u v_r+v u_r)/rho^2. A cross term with exactly one C has exponent +1 or -1 after division by exp(2i phi), so its average is zero. The two-C term is exactly C C'. If g_r denotes the old real scalar source in the R_l^(1) basis, the new one is

    g_(eta,r)=g_r+(2rho/A_r)Im(C C').                (28)

At the roots h1=i y1 and h1'=A_r+i y1'. Thus

    C C'=-eta^2 h1 h1'=eta^2 y1 y1'-i eta^2 A_r y1,
    g_(eta,r)=g_r-2eta^2 y1(r)rho.                   (29)

Because rho=R1, all coefficients g_(r,l) for l>=2 at BOTH radii are unchanged. The exact scalar two-wall linear systems therefore give identical r_l,s_l in every l>=2. In particular the literal condition

    for every N>=0, sum_(l>=2)(1+l)^N |s_l h_l(a)|<infinity (QTAIL)

is unchanged for every eta. The l=1 compatibility is not suppressed: multiplication of the source difference by r^2 A_r gives 2eta^2 at either endpoint, and r1=-a^2 A_a g_(a,1) changes by -2eta^2. This is finite and outside QTAIL.

## 7. Precise differentiability scope for the conditional branch consequence

One sufficient natural notion of a branch is as follows. The two walls are disjoint radial graphs a_epsilon(omega), b_epsilon(omega), each C2 in epsilon with values in C-infinity(S2), with initial constants a,b. Their first and second derivatives are real. U_epsilon is a smooth Helmholtz field in the exterior of the inner graph, smooth up to that graph, zero on BOTH graphs, with U_(epsilon=0)=U0 throughout the initial inner exterior, and has outgoing scattered part for exactly

    I_epsilon=(1-epsilon)U0+epsilon exp(irt).          (30)

There is a family of radial diffeomorphisms Phi_epsilon that is C-infinity in the spatial variables and C2 in epsilon with that spatial topology, from r>=a to the moving inner exterior, taking the spheres a,b to the corresponding graphs and equal to the identity outside a fixed large sphere. Require U_epsilon composed with Phi_epsilon to depend C2 on epsilon in C-infinity on compact subsets up to the inner boundary. These conditions are stronger than merely pointwise C2 dependence for each spatial point, which is not asserted sufficient here. Such diffeomorphisms exist for small graph changes with the stated regularity by radial interpolation and a cutoff; positivity of their radial derivative persists near the identity. No higher parameter regularity of the diffeomorphisms is inferred from C2 wall graphs.

Differentiating at fixed interior points and using the inverse diffeomorphisms defines the first and second Eulerian derivatives W,V. They are smooth up to r=a and solve homogeneous Helmholtz on r>a. At the walls the material chain rule is precisely the first boundary identity W+H(U0)_r=0 and (26); for Phi_epsilon=x+epsilon X+epsilon^2 Y/2 the second chain rule is V+2 grad(W).X+Hess(U0)[X,X]+grad(U0).Y, and X=H omega,Y=K omega on the two radial graphs. Thus the radial formula retains all terms even when H depends on omega.

Radiation of W-I'_0 and V does not follow by casually interchanging epsilon differentiation with r->infinity. It follows from separation outside a fixed large sphere R where Phi_epsilon is the identity. Each incoming radial coefficient of U_epsilon-I_epsilon vanishes for every epsilon. It is a fixed linear combination of the value and radial-derivative spherical coefficients at R, hence is C2 in epsilon and its first two derivatives also vanish. The derivative fields therefore have only outgoing radial coefficients there. Their smooth traces at R are rapid. To recover the WHOLE Sommerfeld condition, (4) implies

    r |h_l(r)|<=R |h_l(R)|, r>=R.

The positive coefficients in (4) are nondecreasing with l; hence |h_(l-1)(R)|<=|h_l(R)| for l>=1. Combining this with the radial recurrence bounds |h_(l+1)(R)|/|h_l(R)| by (2l+1)/R+1; the same bound for l=0 follows directly from |h1(R)/h0(R)|=sqrt(1+R^(-2))<=1+1/R. Using h_l'=l h_l/r-h_(l+1) now gives

    r |h_l'(r)-i h_l(r)|
                       <=(3l+1+2R)|h_l(R)|, r>=R.   (31)

For each fixed l the left side tends to zero by the finite formula in (4). Rapid spherical traces, the polynomial bounds on spherical harmonics and their multiplicities, and (31) give a summable majorant. Dominated summation proves Sommerfeld for the full derivative fields. This also proves the radiation closure required earlier in the classification.

Set F=W+U0. Its incident part is exp(irt), so its difference from the selected forced field F_* is outgoing. The first boundary identity and the selected field's real heights show that G=F-F_* satisfies (21), with the difference of the heights. Therefore F=F_*+G_eta by (25). The affine path (30) has I''_0=0, so V is purely outgoing. Its scalar azimuthal trace must consequently satisfy QTAIL: in each l>=2 the two wall equations uniquely prescribe the outgoing coefficient r_l+i s_l; r_l,s_l are real, so |r_l+i s_l|^2=r_l^2+s_l^2, and smooth inner trace forces s_l h_l(a) rapid. This necessity needs no assumption that the other second-order sectors are solvable.

If the separately specified ACTUAL QTAIL for the selected F_* fails, (29) makes it fail for this F as well, contradicting the necessary outgoing scalar condition. Under that additional source theorem and F0--F2, no branch satisfying the stated hypotheses exists. This covers all its first derivatives, rather than selecting the 0,2 derivative in advance. It does not address another incidence path, pointwise-only parameter differentiability, another seed or the global original fixed-plane inverse problem.

## 8. Meaning and checking of the exact finite computational premises

The two complete source files and CERTIFICATE.json were read in full in tool 1b4c68. The new driver uses the unchanged 8674-byte arithmetic source of SHA256 91fa5744c9d1d424e0ee4d472bf404b7c7b9ee7a4184765fec15617d393fcc82 and imports it without invoking its old main function. The driver computes all required root and radial intervals anew, then all five heads m=0,...,4 and all m5 rows n=7,...,129. It does not reuse the old finite inverse values or a prior verdict.

Each interval endpoint is an integer divided by Q=10^110. Addition and negation are exact; multiplication takes the minimum and maximum of the four endpoint products and rounds outwards by integer floor and ceiling. Real division does the same for endpoint quotients and rejects a divisor containing zero. Complex division uses conjugation and the enclosed squared modulus, requiring a strictly positive lower endpoint. Squaring a component interval that meets zero may widen the result below zero; this can only reject an otherwise valid computation, not invalidate an accepted positive lower bound. The .mag() and .norm1() methods produce point intervals representing rigorously rounded UPPER bounds, not two-sided enclosures of the true magnitudes. They are used only as nonnegative norm majorants.

Sine and cosine are expanded through index180. For |r|<=8 the omitted absolute-term ratio is less than one half, so twice the first omitted absolute term bounds the whole remainder. The j_l series uses the same rigorous ratio bound. The y_l recurrence is exact. The two narrow intervals have left endpoints printed in CERTIFICATE.json and length10^(-70); the computed endpoint signs for sin(r)-r cos(r) are opposite. The first interval lies in (pi,3pi/2), the second in (2pi,5pi/2). On each such branch tan(r)-r is strictly increasing from a negative value to infinity, and on the intervening negative-tangent branches no positive root can occur; tan(r)>r on (0,pi/2). Therefore these intervals isolate the actual designated first two positive roots. Imposing j1=0 in their radial evaluations is exactly their defining root equation, not a rounded zero. The enclosing root intervals give the coarse bounds in F0 and a/b<3/5. The driver executes a certified complex reciprocal for every d0,...,d131.

For each fixed m and parity, the finite tridiagonal LU recurrence is

    pivot_0=diagonal_0,
    multiplier_i=lower_i/pivot_(i-1),
    pivot_i=diagonal_i-multiplier_i*upper_(i-1).

Every pivot reciprocal is tested with the inclusive interval rule. By induction each exact pivot and multiplier at the actual roots lies in the computed rectangle; the nonzero pivot tests prove an exact LU decomposition and hence head invertibility. For a right-hand side of coefficient sup norm at most one, forward substitution is bounded by Y0=1, Yi=1+|multiplier_i|_1 Y_(i-1). Back substitution is bounded by Xi=|1/pivot_i|_1(Yi+|upper_i|_1 X_(i+1)). Thus the complete stored row upper numerators divided by Q bound the inverse operator norm, rather than particular inverse entries. All630 rows are below13. In particular the new m4 head bound is approximately1.075412, but the proof uses the exact integer inequality below13.

The m5 report stores the four individual nonnegative coefficient upper numerators for every n=7,...,129 and their sum. Every sum times250 is strictly below151 Q; no cancellation of diagonal entries is presumed. The largest displayed quotient is approximately0.603652 at n=7, but the proof uses only that integer comparison. The report hashes, full arrays, pivot rectangle nonzero checks and exact integer bounds are inspected without rerunning the root driver or overwriting its outputs. The separate fresh process may reproduce the complete code in an isolated directory.

The original m4 baseline test and both m5 metadata versions are retained as history. The m4 sufficient four-term norm test failed. The first m5 driver correctly used its order argument but printed an inherited m4 metadata field; that version is not the final certificate. Its repaired version is preserved, while the final complete driver generates its own explicit m fields and recomputes everything. The new proof uses the final exact F0--F2 lemmas with their computational proof and mathematical interpretation above, not either earlier diagnostic or any author acceptance label. Thus these finite lemmas are discharged inside the candidate; only the actual QTAIL failure in the final branch corollary remains an external hypothesis.
