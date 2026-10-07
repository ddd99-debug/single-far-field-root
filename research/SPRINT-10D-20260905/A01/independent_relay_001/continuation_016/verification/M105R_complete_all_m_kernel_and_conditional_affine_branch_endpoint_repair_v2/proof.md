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


# Complete accompanying file: M02_COMPLETE_PROOF.md

```text
# All-degree coupled inversion and the full quadratic wall jet

RH_MODE=RETHLAS_ONLY. Native author continuation on Device A. Allowed history:
the original problem was read and assessed in MCP memory before the selected
matching references. One bounded gpt-6-astra/ultra helper produced the geometric
reconstruction and cubic continuation in GEOMETRY.md. Effective backend identity
is not independently verified. No controller verification is represented here.

The statements below concern the actual infinite quadratic sources of the
selected first derivative. Finite Decimal tables are not premises. The only
computational premises are exact integer interval inequalities in
`certify_blocks.py`, executed separately for blocks 02, 13, 24 and 35. The global
fixed-plane inverse problem is not resolved.

# Definitions

Use an orthonormal frame (e1,e2,d), dimensionless r=k|x|,
t=x·d/|x|, rho=sqrt(1-t²), and q=rho exp(i phi). Thus p=exp(irt)
is exactly the original coefficient-one plane wave, without changing k or d.
Physical radial displacements are dimensionless displacements divided by k.
Let a<b be the first two positive zeros of j1, and A_r=j1'(r), r=a,b.
The auxiliary entire seed U0=j1(r)q vanishes on both spheres; it is not p.

Define P_l by the Legendre recurrence and P_l(1)=1. Write

    R_l^(m)(t)=rho^m (d/dt)^m P_l(t), l>=m.

The superscript here is an order, with no Condon sign. Put R_l=R_l^(1),
T_l=R_l^(3). All coefficient conjugations below are taken at real t and r.
Entire continuation of a conjugate means conjugation of its Taylor coefficients.

The radial functions are fixed by

    j_l(r)=r^l sum_{v>=0}(-r²/2)^v/[v!(2l+2v+1)!!],
    y0=-cos(r)/r, y1=-cos(r)/r²-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

These solve the spherical radial Helmholtz equation. The three-term recurrence
and the l=0,1 values give

    h_l(r)=(-i)^(l+1)e^(ir)/r
            sum_{v=0}^l (l+v)!/[v!(l-v)!] (i/(2r))^v.       (H)

The Wronskian j_l y_l'-j_l' y_l=1/r² follows from the radial equation and
the l=0 normalization, propagated by the recurrence. Therefore h_l never
vanishes for positive real r. At a root of j1,

    A_r=j0(r)=cos(r) !=0, y1(r)=-1/(r² A_r), j1''(r)=-2A_r/r.

A sequence is factorial if |v_l|<=C K^l/l! for some finite C,K>0, and rapid
if sum_l(1+l)^M |v_l|<infinity for every integer M>=0. Factorial implies rapid.

# Lemma 1: estimates for every sufficiently large degree

## statement

For l>=1 and r>0, with B_l=(2l-1)!!,

    |h_l(r)|²=r^-2 sum_{v=0}^l
       (l+v)!/(l-v)! * (2v)!/[v!²(2r)^(2v)],              (HP)
    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r²/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r²/[2(2l+3)]).            (B)

Set q_j=h_j(b)/h_j(a), b_j=conjugate(q_j), delta_j=q_j-b_j,
d_j=b_(j+2)-b_j, and

    E_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].

For j>=128,

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |delta_j|/|q_j|<=4E_j,
    E_(j+1)/E_j=64/[(2j+1)(2j+3)]<1/1000.              (Btail)

Also |q_j|^-1<=C(b/a)^(j+1), with a fixed C, for all j.

## proof

For z=rh_l, its equation is z''+(1-l(l+1)/r²)z=0. The real function
K=|z|² satisfies K'''+4(1-l(l+1)/r²)K'+4l(l+1)K/r³=0.
Formula (H) makes K a finite polynomial in r^-2 with constant term 1.
If K=sum C_v r^-2v, the last equation gives

    C_0=1, C_(v+1)=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)].

This proves (HP), including positivity and C_l=B_l². Descending from the
top power, the next-term ratio is bounded by
2r²/[(l+1)(l-v+1)]. Summation bounds K by its top term times
exp(2r²/(l+1)); taking square roots proves the two Hankel estimates.
The j series, with all new odd denominators bounded below by 2l+3,
proves its bound in (B).

The exact root isolations in Lemma 3 give 4<a<9/2, 77/10<b<8 and a/b<3/5.
Consequently for j>=128,

    |q_(j+2)/q_j|
      <=(a/b)² exp(b²/(j+3)+a²/(j+1))
      <(9/25) exp(2/3)<18/25<3/4.

Here 64/130+81/512<2/3; exp(2/3)<2 follows by summing terms through
degree three and bounding the rest by a geometric series of ratio 2/15.
The reverse triangle inequality proves the bound on d_j. Directly expanding
the quotient q_j gives

    |delta_j|/|q_j|
       <=2(|j_j(a)|/|h_j(a)|+|j_j(b)|/|h_j(b)|)<=4E_j.

The ratio formula for E_j is exact. Finally (B) gives
|h_j(a)|/|h_j(b)|<=(b/a)^(j+1)exp(a²/(j+1)); enlarge a constant for
the finitely many small degrees. No numerically sampled tail is used.

# Lemma 2: four complete coupled operators

## statement

Fix m in {0,1,2,3}. Let S_a(t),S_b(t) have factorial coefficients S_(r,j)
in the basis R_j^(m), j>=m. There exists exactly one pair of outgoing
fields

    z_(m+2)=sum_{l>=m+2}e_l h_l R_l^(m+2),
    z_(-m)=sum_{l>=m}c_l h_l R_l^(m)

with rapid inner traces, satisfying at both r=a,b

    z_(m+2)-conjugate(z_(-m))=S_r.                       (Cm)

Both inner trace sequences e_l h_l(a) and c_l h_l(a) are factorial.
There is no extra low-degree compatibility for these four operators.
The assertion concerns these paired sectors, not the separate scalar m=1
phase equation.

## proof of the angular identity and reduction

Telescoping P'_(s+1)-P'_(s-1)=(2s+1)P_s, or the differentiated Legendre
recurrence, gives

    tP_l'=lP_l+sum_{j<=l-2, l-j even}(2j+1)P_j.

Differentiate this m times and also differentiate the Legendre equation
m times. The resulting equations are

    tP_l^(m+1)=(l-m)P_l^(m)+sum(2j+1)P_j^(m),
    (1-t²)P_l^(m+2)-2(m+1)tP_l^(m+1)
                 +[l(l+1)-m(m+1)]P_l^(m)=0.

Elimination and multiplication by rho^m prove

    R_l^(m+2)=-(l-m)(l-m-1)R_l^(m)
       +2(m+1)sum_{m<=j<=l-2, l-j even}(2j+1)R_j^(m).  (Lm)

The finite rational checks in the diagnostic source test this identity for
m=0,1,2 through l=40; its proof above covers every l.

Put x_j=e_j h_j(a), x_m=x_(m+1)=0, and

    kappa_j=(j-m)(j-m-1)/[2(m+1)(2j+1)],
    G_j=[S_(b,j)-b_j S_(a,j)]/[2(m+1)(2j+1)].

Equation (Cm), projected with (Lm) and eliminating conjugate(c_j), becomes

    sum_{l>=j+2, parity}(q_l-b_j)x_l
                   =kappa_j delta_j x_j+G_j, j>=m.     (Bm)

Define

    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    f_j=(G_j-G_(j+2))/d_j.

Subtract (Bm) in adjacent same-parity degrees. For the genuine parity tail
X_j=sum_{l>=j, parity}x_l this gives

    X_(j+2)=p_j x_j+t_j x_(j+2)+f_j.                    (Sm)

Subtract again to obtain the tridiagonal equations

    -p_(n-2)x_(n-2)+(1-t_(n-2)+p_n)x_n+t_n x_(n+2)
                         =f_(n-2)-f_n, n>=m+2.         (Am)

All d_j are nonzero by Lemmas 1 and 3. Since kappa_j<=j/4 in the relevant
range, Lemma 1 implies

    |p_j|<=4jE_j, |t_j|<=4(j+6)E_(j+2), j>=128.         (PT)

The constants are deliberately common to all four values of m.

For the forcing, factorial S and the last assertion of Lemma 1 imply
|G_j|/|q_j|<=C K^j/j!, after increasing C,K. Apply |d_j|>|q_j|/4 and
|q_(j+2)/q_j|<3/4 to both terms defining f_j. Thus f_j and f_(n-2)-f_n
are factorial. Shifts and polynomial factors can always be absorbed by
increasing K. In particular they are bounded and tend to zero.

## proof of the infinite inverse and reconstruction

Use the Banach space of bounded complex sequences indexed by n>=m+2,
with norm sup_n(|Re x_n|+|Im x_n|). Let A be (Am) and A0 its principal
block m+2..129 direct summed with the identity at n>=130.
Lemma 3 proves ||A0^-1||<10^6. From (PT), each tail row of A-I has complex
coefficient l1 row sum at most 64(n+6)E_(n-2), n>=130. This accounts for
conversion from complex modulus to the coefficient l1 norm. The last two
head rows have omitted upper couplings t128,t129. Including these and the
tail-to-head couplings gives

    ||A-A0||<=10^5 E128<10^-100.

Hence ||A0^-1(A-A0)||<10^-94. The operator series
sum_{v>=0}[-A0^-1(A-A0)]^v converges: multiplying its partial sums by
I+A0^-1(A-A0) leaves a remainder tending to zero geometrically.
It supplies a bounded inverse for A on the whole infinite space.

For its bounded solution x, rearranging (Am) yields

    |x_n|<=|f_(n-2)-f_n|+C||x||_∞
                  (|p_(n-2)|+|t_(n-2)|+|p_n|+|t_n|).

The right side is factorial: the forcing was just bounded, and E_j is
bounded by C K^j/j! (indeed much smaller) using its explicit double
factorials. Thus x is factorial.

No constants at infinity may be discarded without checking. Set
Y_j=p_jx_j+t_jx_(j+2)+f_j. Equation (Am) says
Y_j-Y_(j+2)=x_(j+2), and Y_j tends to zero. Sum to infinity to prove
(Sm), including j=m,m+1. The difference of the two sides of (Bm) is then
constant in each parity and has zero limit, so (Bm) holds in every degree.
Finally define

    conjugate(c_j)=
      [-(j-m)(j-m-1)x_j+2(m+1)(2j+1)X_(j+2)-S_(a,j)]
                                         /conjugate(h_j(a)).   (Rc)

This restores both wall equations, including the two lowest ones. Parity
tails of factorial sequences are factorial (beyond j>2K use a geometric
majorant, then enlarge C for the head), so c_j h_j(a) is factorial.
Conversely rapid traces satisfying (Cm) give a bounded solution of (Am);
the infinite inverse proves uniqueness. This also proves explicitly the
absence of an omitted low-mode condition.

# Lemma 3: exact computational premises and their meaning

## statement

The d_j for 0<=j<=131 are nonzero. The finite principal matrices of (Am)
for m=0,1,2,3 are invertible, with coefficient l1 sup inverse bounds less
than 13, 4.184, 1.750, and 1.173 respectively. All four therefore satisfy the
weaker common bound 10^6. The root isolations and 10^5 E128<10^-100 are
also exact computational conclusions.

## computation and justification

`certify_blocks.py` is a lane-local adaptation of the staged exact arithmetic
source. It has no dependency on another lane at execution. Run arguments
02,13,24,35 select kappa and starting index m+2; all other proof premises
are computed anew. Raw JSON files are
`logs/relay001/continuation_016_quadratic_continue/block_XX_certificate.json`.
Each contains the source SHA256, interpreter version, all interval LU pivots
and multipliers, row inverse bounds, root intervals and signs, and rational
tail comparison. Stdout and stderr are retained alongside them.

Every real interval endpoint is an integer divided by Q=10^110. Addition
and negation are exact. Multiplication uses the minimum and maximum of all
endpoint products, rounded by integer floor and ceiling. Division does the
same for endpoint quotients and refuses a denominator containing zero.
Complex rectangles use conjugate(z)/(Re(z)²+Im(z)²), with a strictly positive
enclosed lower bound required for the denominator. Possible overestimation
in component squares is harmless because all enclosures remain inclusive.

Root left endpoints are

    4.4934094579090641753078809272803220822155838722900408028958239619269503
    7.7252518369377071641950689330629866263781593046107911866493282167296450

and each right endpoint is larger by 10^-70. Sine and cosine Taylor sums
through term 180, widened by twice the first omitted absolute term, certify
opposite strict signs of sin(r)-r cos(r) at both pairs of endpoints.
These intervals lie in (pi,3pi/2) and (2pi,5pi/2), respectively. In each
such tangent branch tan(r)-r increases strictly from a negative value to
infinity, so the roots are exactly the designated first two positive ones.
There are no positive roots in the intervening branches where tan is
negative, and tan(r)>r on (0,pi/2).

The j series uses the same rigorous omitted-term majorant for r<=8;
y uses its exact recurrence. At these isolated roots j1=0 is imposed as
its exact defining equality; all other quantities keep their root intervals.
The code evaluates every d_j and refuses any unverified complex division.
Each finite block splits by parity. Interval LU uses

    pivot_0=diagonal_0,
    multiplier_i=lower_i/pivot_(i-1),
    pivot_i=diagonal_i-multiplier_i*upper_(i-1).

Every pivot reciprocal is certified. For RHS norm at most one,
forward-elimination bounds are Y_0=1, Y_i=1+|multiplier_i|_1 Y_(i-1).
Backward bounds are
X_i=|1/pivot_i|_1(Y_i+|upper_i|_1 X_(i+1)).
These use submultiplicativity of the complex coefficient l1 norm. Maximum
stored bounds are approximately 12.90896, 4.18345, 1.74953, and 1.17201, with the
strict rational bounds in the statement checkable from the stored integers.
The tail rational is computed from E128 exactly. Thus the certificate
proves precisely these finite inequalities, while Lemmas 1 and 2 supply
the unsampled infinite argument. A process exit is not used in place of it.

# Lemma 4: reconstruction of the actual first derivative and its sources

## statement

There are factorial trace sequences c_l h_l(a), e_l h_l(a), e0=e1=0,
such that, for

    u=p+sum c_l h_l P_l, v=sum_{l>=2}e_l h_l R_l^(2),
    F=u+v exp(2i phi), W=F-U0,

one has v=conjugate(u) at both walls. These sequences are unique within
the forced 0,2 sector with rapid traces. With

    u=(1-t²)conjugate(E), v=(1-t²)E on each wall,
    h=-rho conjugate(E)/A_r,
    H=h exp(-i phi)+conjugate(h)exp(i phi),

the height H is real and smooth and W=-A_r q H at the walls. All these
fields extend smoothly across either base sphere, indeed to every compact
annulus with r>0. Their outgoing parts satisfy Sommerfeld radiation.

For U=partial_r u and V=partial_r v, differentiated before restricting
to the walls, the actual quadratic sources

    g_r=2 Im(vU+uV)/(A_r rho),
    S_r=2 conjugate(h)(conjugate(U)-V)                   (sources)

have factorial coefficients in R_l. The functions g_r/rho and S_r/rho
are entire functions of t of finite exponential type.

## proof

The plane expansion
p=sum(2l+1)i^l j_l(r)P_l follows by Rodrigues' formula and integration
by parts in its Legendre coefficients. The j series proves convergence
with all derivatives on bounded r sets. Apply Lemma 2 with m=0 and
S_(r,l)=(2l+1)(-i)^l j_l(r). This is factorial by (B). Its paired
equation for the outgoing parts is exactly v-conjugate(u-p)=conjugate(p),
so v=conjugate(u). This derives the needed first-order solution without
promoting a prior author claim. Its low coefficient diagnostics reproduce
e2 approximately 0.4734368352+0.1171464738i; that approximation is not used.

The series E=sum e_l h_l P_l'' converges smoothly. The displayed H uses
rho exp(±i phi), which are smooth Cartesian coordinate functions on S²,
and directly gives -A_r q H=u+v exp(2i phi).

On any compact annulus r0<=r<=r1, (B) bounds
|h_l(r)/h_l(a)|<=C(r0,r1)(a/r0)^(l+1). Repeated radial differentiation
adds polynomial factors in l, by h_l'=l h_l/r-h_(l+1), (B), and the ODE.
Angular derivatives of the harmonics have polynomial bounds. Factorial
traces therefore give convergence with every derivative on the annulus.
The functions are real analytic there: the finite formula (H) gives the
same locally uniform convergence in complex coordinate neighborhoods
away from the origin, or the factorial angular and radial power series
give that extension directly.

For radiation, positivity in (HP) gives r|h_l(r)|<=a|h_l(a)| for r>=a.
The recurrence similarly bounds r|h_l'-i h_l| by a polynomial in l times
|h_l(a)| uniformly on r>=a. For each fixed l the latter Sommerfeld
remainder tends to zero by (H). Dominated summation proves radiation for
the infinite field, not only termwise radiation.

The elementary Legendre recurrence implies
|P_l(z)|<=[2(1+|z|)]^l; Cauchy's estimate on a circle of radius one bounds
each fixed derivative similarly. Factorial trace bounds thus make E,u,U,
and V/(1-t²) entire of finite exponential type as functions of t on each
wall. The formulas (sources), using u=rho² conjugate(E), give the same
property for g/rho and S/rho, including all polar divisions.

For precision about coefficients, if B(t) is entire with |B(z)|<=C exp(T|z|),
an entire antiderivative (or m-fold antiderivative) has the same property
after increasing constants. Cauchy's estimate on radius l/max(T,1) gives
|B^(l)(t)|<=C K^l for t in [-1,1]. Rodrigues' formula then bounds its
Legendre coefficient by C(2l+1)K^l/(2^l l!). Differentiating the convergent
series recovers the R_l^(m) coefficients. This proves their factorial
bound, and also applies to the cubic sources used in GEOMETRY.md.

# Lemma 5: exact scalar resonance, tail criterion, and explicit entire repair

## statement

Expand the real scalar source g_r=sum_{l>=1}g_(r,l)R_l. It satisfies

    b² A_b g_(b,1)=a² A_a g_(a,1).                      (COMP)

For l>=2 put

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/D_l,
    s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/D_l.              (RS)

Every D_l is nonzero. The sequences r_l h_l(a) are factorial and
|s_l|<=C K^l. Define r1=-a² A_a g_(a,1), s1=0. The regular field

    J=i sum_{l>=2}s_l j_l(r)R_l(t)exp(i phi)             (J)

is entire on physical R³ and solves Helmholtz. Then

    Z1=J+sum_{l>=1}r_l h_l(r)R_l(t)exp(i phi)            (Z1)

satisfies Im(z1)=g at both walls and has a smooth outgoing scattered part.
For an entirely outgoing scalar second derivative, the necessary and
sufficient condition instead is

    sum_{l>=2}(1+l)^M |s_l h_l(a)|<infinity
                for every integer M>=0.               (QTAIL)

No assertion that the actual source satisfies or violates QTAIL is made.

## proof

At real radii Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l. For l=1 the two j1
values vanish; the Wronskian gives the stated compatibility and r1.
For l>=2, z=rj1 has no zero inside (a,b), vanishes at its endpoints and
solves -z''+2z/r²=z. Integration by parts for compactly supported f gives

    integral_a^b (|f'|²+(2/r²-1)|f|²)
             =integral_a^b z² |(f/z)'|²>=0.

Density extends the left inequality to H1_0(a,b). Increasing the potential
to l(l+1)/r² makes the form strictly positive for nonzero f, so no such
radial Dirichlet solution can exist at eigenvalue one. D_l=0 would produce
one by a linear combination of rj_l and ry_l, contradicting the Wronskian
and this positivity. This proves nonvanishing and hence (RS).

Compatibility (COMP) follows from a genuine shell flux identity. Since F
solves Helmholtz and F=-A_r q H on both walls,

    0=sum_{r=a,b}sigma_r r² Im integral_S² conjugate(F)F_r,
       sigma_b=1, sigma_a=-1.

The azimuthal average of Im(conjugate(q)H F_r) is -rho g_r/2, by
(sources), whereas conjugate(F)=-A_r conjugate(q)H. Orthogonality with
R1=rho and integral rho² dt=4/3 now gives (COMP), including its sign.

For large l the j series gives
j_l(r)>=(1/2)r^l/(2l+1)!! at r=a,b, and |j_l(a)/j_l(b)|<=4(a/b)^l.
Also (B) gives |y_l| comparable to |h_l|. Thus
|y_l(b)j_l(a)/(y_l(a)j_l(b))| tends geometrically to zero and
|D_l|>=(1/4)|h_l(a)j_l(b)| for all sufficiently large l.
Substituting in (RS) yields

    |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l|g_(b,l)|,
    |s_l|<=C[|g_(b,l)|+(a/b)^(l+1)|g_(a,l)|]/|j_l(b)|.

The first is factorial; for the second use
(2l+1)!!/l!<=(2l+1)2^l to obtain |s_l|<=C K^l.
The j series and the fact that r^l R_l exp(i phi) is a homogeneous
harmonic polynomial prove locally uniform convergence of J and every
derivative, including at the origin. Its remaining series is in r²,
so there is no hidden singularity at r=0. This proves the entire repair.

For the purely outgoing equation the coefficients are uniquely r_l+i s_l
in l>=2. Since r_l,s_l are real, |r_l+i s_l|²=r_l²+s_l²: there is no
complex cancellation in this coefficient norm. Polynomial harmonic norm
factors do not change rapidity. This proves the QTAIL equivalence, without
deciding QTAIL for the actual data.

# Proposition 6: the previously unclosed M13 is fully solvable

## statement

For the actual source S in Lemma 4, the equations

    -(j-1)(j-2)e_j^(2)h_j(r)
       +4(2j+1)sum_{l>=j+2, parity}e_l^(2)h_l(r)
       -conjugate(c_j^(2))conjugate(h_j(r))=S_(r,j),
       j>=1, r=a,b, e1^(2)=e2^(2)=0                   (M13)

have exactly one solution with rapid inner traces. These traces are
factorial; the corresponding fields z3 and z_minus1 are smooth outgoing
Helmholtz fields on r>0, in particular across both base spheres. There is
no independent degree-one or degree-two compatibility in M13.

## proof

Apply Lemma 2 with m=1 and the actual factorial source S of Lemma 4.
This is an all-degree conclusion for that source. Lemma 3 checks a finite
matrix of the operator, not a truncation of its forcing. The reconstruction
(Sm),(Bm),(Rc) restores j=1,2 exactly. The scalar degree-one resonance of
Lemma 5 is a different equation and was handled by flux, not by this inverse.

Combine z_minus1 exp(-i phi), (Z1), and z3 exp(3i phi) into Z. On the
explicit path

    I2(eps)=(1-eps)U0+eps p+eps²(1-eps)J/2,             (I2)

one has I2''(0)=J, I2(0)=U0, I2'(0)=p-U0, I2(1)=p. GEOMETRY.md gives
the full real K at both walls and proves the second-order boundary identity,
including the poles. Thus the full second-order real-wall jet exists for
this path. An affine-path second derivative is not inferred.

# Computational diagnostics and source scope

The self-contained standard-library script `quadratic_diagnostics.py` uses
220-digit Decimal arithmetic and exact rational Legendre polynomials. Runs
N=40,60 reconstruct the finite first derivative, form both actual quadratic
expressions, and solve finite M13 systems of sizes reaching degree 92,132.
It stores every computed M13 trace and source coefficient, selected scalar
J coefficients, and the required cubic scalar traces. The normalized finite
M13 eliminated residual is about 3.6e-217 for N60; the first-order outer
coefficient mismatch is about 1.7e-32. Both describe rounded finite equations.
The finite inner first-order mismatch excludes omitted plane degrees and
must not be reported as a norm of the full plane-wave boundary defect.

For example N60 gives e3^(2)h3(a) approximately -38.06024-21.01069i and
c3^(2)h3(a) approximately -2.45368+19.98094i. These numbers are diagnostic
only. The exact infinite-source theorem is established by the source bounds
and infinite inverse above, independently of these finite values.

All mathematical sources read before public retrieval were in the matching
reference directory. Its author arguments were reconstructed; their separate
M94 audit is not assumed accepted. The staged diagnostic scripts point to
older paths, so they were not executed. This lane's scripts do not import
those paths. NIST recurrence pages and a downloaded, extracted primary
paper were inspected for grounding; SOURCE_SCOPE.md records applicability.
No external paper theorem is a black-box dependency of Lemmas 1–6.

# Scope, limitations, and continuation

GEOMETRY.md proves two distinct next statements: on fixed I2, cubic scalar
solvability brings back exactly QTAIL; on the further explicit endpoint-
preserving path I3=I2+eps³(1-eps)J, M02 and M24 give a complete cubic jet.
This further construction retains the original plane-wave endpoint, but
does not establish any nonzero-eps exact zero-wall pair or reach eps=1.
FOURTH_ORDER.md reduces that next trace-jet equation to the exact scalar
condition QTAIL4 for its actual source, solving all four coupled blocks and
proving that its degree-one compatibility is automatic. See RESULT.md and
RESUME.md for the single active next arrow and reproducible
commands. No field with a merely small boundary residual is promoted to a
physical sound-soft scattering solution.

```


# Complete accompanying file: ADVERSE_CHECKS.md

```text
# Independent attacks and exact scope limits

AUTHOR review; no prior verdict is a mathematical premise.

1. The exact kappa difference has nonnegative sign only on its stated range 0<=m<=j-1. Every used index has j>=m, so this restriction is sufficient. Computing the coefficient formula outside that range inside a finite array does not enlarge the mathematical domination statement.

2. The m4 four-term norm test failed at n6. Its stored values are upper majorants, not enclosures of the actual norm values, so their size above one proves only failure of that sufficient certificate. The final proof uses m4 LU and baseline m5 domination. It does not reinterpret the failure as singularity or erase the failed hypothesis.

3. The first m5 diagnostic inherited an incorrect metadata m4 field. The wrong-field original, corrective diff and corrected run are retained. The final complete driver computes m0..4 and m5 again with explicit correct fields; no dirty metadata report is a final premise.

4. The first two low x variables are exactly zero. Their corresponding kappa factors are zero. At n=m+2 and n=m+3 the missing lower variables cause no boundary coupling. The genuine two low wall equations are retained when the inner equation forces c_m=c_(m+1)=0 after x=0.

5. The row domination controls |p_(n-2)|_1+|t_(n-2)|_1+|p_n|_1+|t_n|_1. Comparing only a cancelled diagonal entry could be invalid under changes in m; no such comparison is used.

6. All d_j and h_j(a) divisors are covered: finite d0..d131 by exact rectangle division, remaining d_j by the uniform ratio bound; positive-real h_j by the Wronskian or positive Hankel identity. This is not an extrapolation from a finite determinant scan.

7. An invertible head is insufficient for an infinite conclusion. Both head-to-tail upper couplings and tail-to-head lower couplings are bounded by the same analytic estimate. The explicit Neumann product bound closes the whole bounded-sequence inverse.

8. Smoothness in a fixed Fourier order does give rapid unnormalized associated-Legendre coefficients, because the normalization factors grow polynomially for that fixed order. No uniform-in-m coefficient bound is needed after each Fourier pair is proved identically zero.

9. Pairing orders about zero would be wrong here. Realness of the height acts relative to the chi factor, pairing (-m,m+2) and leaving precisely azimuthal order1. The proof derives the pairing from G=-A_r chi H without dividing at the poles.

10. The surviving scalar coefficient may be imaginary. Requiring all outgoing coefficients real would incorrectly remove i eta h1 chi. The two-by-two system is solved for both real and imaginary parts and uses the complete scalar Dirichlet determinant proof for l>=2.

11. The quadratic cross terms linear in eta have relative azimuthal exponents plus or minus1 and vanish only after projection to the scalar second-source sector. Other quadratic sectors may change. The exact assertion is high-degree scalar/QTAIL invariance, not invariance of the whole second wall jet.

12. The eta-squared scalar term is not zero. It changes exactly degree1; its two-wall compatibility and finite real coefficient are explicitly checked. Nothing infers high-tail invariance by silently deleting a low-mode obstruction.

13. Differentiating an equality only valid at r=a,b would be invalid. All radial derivatives of F_eta and h1 are taken before wall substitution. The second wall identity comes from the full parameter chain rule, with the epsilon^2/2 convention fixed.

14. Differentiation of Sommerfeld at infinity is not assumed valid a priori. Vanishing incoming coefficients are differentiated at a fixed large sphere, then the entire outgoing derivative series is controlled by rapid coefficients and the explicit uniform polynomial radial bound. This handles the whole field.

15. The branch assumption is C2 after pullback in the C-infinity topology on compact sets up to the boundary. Merely requiring each U_epsilon individually smooth and pointwise C2 in epsilon need not imply smooth parameter derivatives; that weaker assertion is not proved here.

16. No extension inside the moving inner sphere is imposed. Eulerian derivatives are derived on r>a with smooth boundary traces from the pullback family. The exterior Fourier and scalar arguments use only that domain and the outer zero sphere.

17. The actual QTAIL failure is an explicit hypothesis. No M104 outcome, B17 assertion, earlier source verdict or global uniqueness claim enters the all-m kernel theorem. The selected forced field can be constructed from the supplied generic proof's m0 argument; its broader cubic and QTAIL4 continuations are not new targets.

18. The global endpoint estimate is 0<=kappa_j^(m)<=j(j-1)/[2(2j+1)]<=j/4 for all integers j>=m>=0. The final comparison is strict for j>=1 and equality holds at j=m=0; the zero-numerator cases are retained. PROOF equation(11) and its following paragraph prove these exact ranges, as does the complete endpoint supplement. The prior universal strict sign was false at (0,0) and is preserved in the original submission and actual wrong report. All subsequent analytic tail uses have j>=128 and all finite coefficients remain the original exact formula, so neither theorem scope nor finite certificate changes.

```


# Complete accompanying file: exact_all_m_certificate.py

```python
"""Exact finite premises for the proposed all-m homogeneous inversion theorem.

The unchanged original interval code is included alongside, imported without
executing its old main. This driver recomputes heads m=0,...,4 and the uniform
m=5 four-term bound for n=7,...,129. The analytic monotonicity and infinite-tail
argument are separate proof obligations. This is not an inverse-obstacle proof.
"""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
import importlib.util,hashlib,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'original_interval_source.py'
expected='91fa5744c9d1d424e0ee4d472bf404b7c7b9ee7a4184765fec15617d393fcc82'
source=SOURCE.read_bytes();assert hashlib.sha256(source).hexdigest()==expected
spec=importlib.util.spec_from_file_location('exact_arithmetic_original',SOURCE)
ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,Z,Q=ar.I,ar.Z,ar.Q
start=datetime.now(timezone.utc).isoformat()
a,sa=ar.root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
b,sb=ar.root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
assert a.lo>4*Q and a.hi<Fraction(9,2)*Q and b.lo>Fraction(77,10)*Q and b.hi<8*Q
ja,ya,ha=ar.bessel(a,133);jb,yb,hb=ar.bessel(b,133)
q=[hb[j]/ha[j] for j in range(134)]
delta=[Z(0,I(2)*(yb[j]*ja[j]-jb[j]*ya[j])/(ja[j]*ja[j]+ya[j]*ya[j])) for j in range(134)]
ds=[q[j+2].conj()-q[j].conj() for j in range(132)]
for d in ds: _=Z(1)/d
def coefficients(m):
 k=[I(Fraction((j-m)*(j-m-1),2*(m+1)*(2*j+1))) for j in range(134)]
 return ([delta[j]*k[j]/ds[j] for j in range(132)],
         [-delta[j+2]*(k[j+2]+I(1))/ds[j] for j in range(132)])
def write(name,data):
 raw=(json.dumps(data,indent=2)+'\n').encode()
 with (ROOT/name).open('xb') as f:f.write(raw)
 return {'path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
head_bounds=[];artifacts=[]
for m in range(5):
 p,t=coefficients(m);blocks=[];maximum=0
 for parity in (0,1):
  degrees=list(range(m+2+parity,130,2));piv=[];mult=[];upper=[]
  for i,n in enumerate(degrees):
   diagonal=Z(1)-t[n-2]+p[n]
   up=t[n] if i+1<len(degrees) else Z(0)
   multiplier=(-p[n-2])/piv[-1] if i else Z(0)
   pivot=diagonal-multiplier*upper[-1] if i else diagonal
   _=Z(1)/pivot
   piv.append(pivot);mult.append(multiplier);upper.append(up)
  ybound=[]
  for i,mul in enumerate(mult):ybound.append(I(1)+(mul.norm1()*ybound[-1] if i else I(0)))
  xbound=[I(0) for _ in degrees]
  for i in range(len(degrees)-1,-1,-1):
   nxt=upper[i].norm1()*xbound[i+1] if i+1<len(degrees) else I(0)
   xbound[i]=(Z(1)/piv[i]).norm1()*(ybound[i]+nxt)
  maximum=max(maximum,max(v.hi for v in xbound))
  blocks.append({'parity_relative_to_start':parity,'degrees':degrees,
                 'pivots':[v.out() for v in piv],'multipliers':[v.out() for v in mult],
                 'inverse_row_upper_numerators':[str(v.hi) for v in xbound]})
 assert maximum<13*Q,(m,maximum)
 item={'m':m,'finite_head_degrees':[m+2,129],'arithmetic_scale':str(Q),
       'computed_inverse_upper_numerator':str(maximum),'strict_bound':13,
       'meaning':'Each inverse row upper numerator divided by arithmetic_scale bounds the complex coefficient l1 operator row norm; it is not a value of an inverse entry.',
       'blocks':blocks}
 artifacts.append(write(f'HEAD_M{m}.json',item))
 head_bounds.append({'m':m,'computed_inverse_upper_numerator':str(maximum),'strict_bound':13})
p,t=coefficients(5);rows=[]
for n in range(7,130):
 vals=[p[n-2].norm1(),t[n-2].norm1(),p[n].norm1(),t[n].norm1()]
 upper=sum(vals,I(0)).hi
 assert upper*250<151*Q,(n,upper)
 rows.append({'n':n,'component_upper_numerators':[str(v.hi) for v in vals],'sum_upper_numerator':str(upper)})
maxrow=max(rows,key=lambda r:int(r['sum_upper_numerator']))
artifacts.append(write('M5_ALL_FINITE_ROWS.json',{'m':5,'arithmetic_scale':str(Q),'degrees':[7,129],
 'strict_bound_rational':'151/250','maximum_row':maxrow,'rows':rows,
 'meaning':'Four nonnegative upper bounds for p_(n-2),t_(n-2),p_n,t_n in complex coefficient l1 norm, not an enclosure of their exact norm values.'}))
E128=Fraction(2*8**257,ar.doublefact(255)*ar.doublefact(257))
assert 10**5*E128<Fraction(1,10**100)
assert 13*10**5*E128<1
assert 2**350>10**105
assert ar.doublefact(255)>=ar.factorial(128) and ar.doublefact(257)>=ar.factorial(128)
assert ar.factorial(128)>=2**642
assert E128<=Fraction(1,2**512)
assert SOURCE.read_bytes()==source
summary={'kind':'EXACT_INTEGER_FINITE_PREMISES_FOR_ALL_M_CANDIDATE','started_utc':start,
 'finished_utc':datetime.now(timezone.utc).isoformat(),'python':sys.version,
 'driver_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'arithmetic_source_sha256':expected,'arithmetic_scale':str(Q),
 'root_intervals':[a.out(),b.out()],'root_endpoint_function_intervals':[sa,sb],
 'all_d_0_through_131_certified_nonzero':True,'head_bounds':head_bounds,
 'm5_strict_uniform_finite_bound':'151/250','m5_maximum_row':maxrow,
 'tail_exact_rational':[str(E128.numerator),str(E128.denominator)],'tail_comparison':'E128<=2^-512; 1e5 E128<1e-100',
 'artifacts':artifacts,'source_unchanged':True,
 'scope':'Exact finite inequalities only. The all-m monotonicity, infinite analytic joining, Fourier kernel classification, differentiability and QTAIL implications require their complete separate proofs and fresh verification.'}
write('CERTIFICATE.json',summary)
print(json.dumps({'head_bounds':head_bounds,'m5_maximum_row':maxrow,
 'm5_strict_bound':'151/250','finite_pivots_checked':sum(128-m for m in range(5)),
 'm5_rows_checked':len(rows),'artifacts':artifacts},indent=2))

```


# Complete accompanying file: original_interval_source.py

```python
"""Exact-integer interval certificates for M02, M13, M24, and M35.

Endpoints are integers divided by Q=10**110. Arithmetic uses integer floor/ceil;
there is no binary or Decimal floating-point arithmetic in this certificate.
The infinite tail is bounded by explicit rational inequalities also checked here.
"""
from pathlib import Path
from math import factorial
from fractions import Fraction
import json
import hashlib
import sys
sys.dont_write_bytecode = True

Q=10**110
def ceildiv(a,b): return -((-a)//b)

class I:
    def __init__(self,a=0,b=None,raw=False):
        if isinstance(a,I): self.lo,self.hi=a.lo,a.hi; return
        if raw: self.lo,self.hi=int(a),int(b); return
        f=Fraction(a); self.lo=(f.numerator*Q)//f.denominator; self.hi=ceildiv(f.numerator*Q,f.denominator)
    def __add__(self,v):
        v=I(v); return I(self.lo+v.lo,self.hi+v.hi,True)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo,True)
    def __sub__(self,v): return self+-I(v)
    def __rsub__(self,v): return I(v)+-self
    def __mul__(self,v):
        v=I(v); t=[a*b for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        return I(min(t)//Q,ceildiv(max(t),Q),True)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=I(v)
        if v.lo<=0<=v.hi: raise ArithmeticError('Interval divisor contains zero')
        if v.hi<0: return (-self)/(-v)
        lows=[(a*Q)//b for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        highs=[ceildiv(a*Q,b) for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        return I(min(lows),max(highs),True)
    def __rtruediv__(self,v): return I(v)/self
    def __pow__(self,n):
        if n<0: return I(1)/(self**(-n))
        ans=I(1); b=self
        while n:
            if n&1: ans=ans*b
            b=b*b; n//=2
        return ans
    def mag(self): return I(max(abs(self.lo),abs(self.hi)),max(abs(self.lo),abs(self.hi)),True)
    def out(self): return [str(self.lo),str(self.hi)]

class Z:
    def __init__(self,r=0,i=0):
        if isinstance(r,Z): self.r,self.i=r.r,r.i
        else: self.r,self.i=I(r),I(i)
    def __add__(self,v):
        v=Z(v); return Z(self.r+v.r,self.i+v.i)
    __radd__=__add__
    def __neg__(self): return Z(-self.r,-self.i)
    def __sub__(self,v): return self+-Z(v)
    def __rsub__(self,v): return Z(v)+-self
    def __mul__(self,v):
        v=Z(v); return Z(self.r*v.r-self.i*v.i,self.r*v.i+self.i*v.r)
    __rmul__=__mul__
    def conj(self): return Z(self.r,-self.i)
    def __truediv__(self,v):
        v=Z(v); d=v.r*v.r+v.i*v.i
        # Component squaring by interval multiplication can overestimate at zero,
        # but this is a valid enclosure. Require strictly positive lower bound.
        if d.lo<=0: raise ArithmeticError('Complex denominator not certified nonzero')
        n=self*v.conj(); return Z(n.r/d,n.i/d)
    def norm1(self): return self.r.mag()+self.i.mag()
    def out(self): return [self.r.out(),self.i.out()]

def widen(x,bound):
    return x+I(-bound.hi,bound.hi,True)

def sincos(x):
    ss=st=x; cc=ct=I(1)
    for n in range(1,181):
        st=st*(-x*x)/I((2*n)*(2*n+1))
        ct=ct*(-x*x)/I((2*n-1)*(2*n))
        ss=ss+st; cc=cc+ct
    # For |x|<=8 the unretained absolute terms have ratio <1/2.
    assert x.mag().hi<=8*Q
    sr=I(2)*st.mag()*I(64)/I(362*363)
    cr=I(2)*ct.mag()*I(64)/I(361*362)
    return widen(ss,sr),widen(cc,cr)

def root_interval(prefix):
    lo=Fraction(prefix); step=Fraction(1,10**len(prefix.split('.')[1])); hi=lo+step
    fl=[]
    for x in (lo,hi):
        s,c=sincos(I(x)); fl.append(s-I(x)*c)
    assert fl[0].hi<0<fl[1].lo or fl[1].hi<0<fl[0].lo
    return I(I(lo).lo,I(hi).hi,True),[v.out() for v in fl]

def bessel(x,nmax):
    s,c=sincos(x)
    yy=[-c/x,-c/(x*x)-s/x]
    for l in range(1,nmax): yy.append(I(2*l+1)*yy[-1]/x-yy[-2])
    jj=[]; lead=I(1)
    for l in range(nmax+1):
        if l: lead=lead*x/I(2*l+1)
        term=total=lead
        for m in range(1,181):
            term=term*(-x*x)/I(2*m*(2*l+2*m+1)); total=total+term
        rem=I(2)*term.mag()*I(64)/I(362*(2*l+363))
        jj.append(widen(total,rem))
    jj[1]=I(0)  # Exactly the defining equation of each isolated root.
    return jj,yy,[Z(j,y) for j,y in zip(jj,yy)]

def doublefact(n):
    p=1
    for j in range(n,0,-2): p*=j
    return p

def main():
    a,sa=root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
    b,sb=root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
    assert a.lo>4*Q and a.hi<Fraction(9,2)*Q and b.lo>Fraction(77,10)*Q and b.hi<8*Q
    ja,ya,ha=bessel(a,133); jb,yb,hb=bessel(b,133)
    q=[hb[j]/ha[j] for j in range(134)]
    delta=[Z(0,I(2)*(yb[j]*ja[j]-jb[j]*ya[j])/(ja[j]*ja[j]+ya[j]*ya[j])) for j in range(134)]
    mode = sys.argv[1] if len(sys.argv)>1 else '13'
    assert mode in ('02','13','24','35')
    order = int(mode[0])
    start = order+2
    kap=[I(Fraction((j-order)*(j-order-1),2*(order+1)*(2*j+1))) for j in range(134)]
    ds=[q[j+2].conj()-q[j].conj() for j in range(132)]
    p=[delta[j]*kap[j]/ds[j] for j in range(132)]
    t=[-delta[j+2]*(kap[j+2]+I(1))/ds[j] for j in range(132)]
    # Head start..129; two parity tridiagonal blocks. Verified interval LU.
    certificates=[]; inv_bound=I(0)
    for parity in (0,1):
        ns=list(range(start+parity,130,2)); piv=[]; mult=[]; upper=[]
        for i,n in enumerate(ns):
            diag=Z(1)-t[n-2]+p[n]
            u=t[n] if i+1<len(ns) else Z(0)
            m=(-p[n-2])/piv[-1] if i else Z(0)
            pv=diag-m*upper[-1] if i else diag
            # Actually execute reciprocal test for every pivot, including last.
            _=Z(1)/pv
            piv.append(pv);mult.append(m);upper.append(u)
        ybound=[]
        for i,m in enumerate(mult): ybound.append(I(1)+(m.norm1()*ybound[-1] if i else I(0)))
        xbound=[I(0) for _ in ns]
        for i in range(len(ns)-1,-1,-1):
            nxt=upper[i].norm1()*xbound[i+1] if i+1<len(ns) else I(0)
            xbound[i]=(Z(1)/piv[i]).norm1()*(ybound[i]+nxt)
        top=max(v.hi for v in xbound)
        inv_bound=I(max(inv_bound.hi,top),max(inv_bound.hi,top),True)
        certificates.append({'parity':parity,'degrees':ns,'pivots':[v.out() for v in piv],'multipliers':[v.out() for v in mult],'inverse_row_bound_numerators':[str(v.hi) for v in xbound]})
    assert inv_bound.hi<10**6*Q
    sharp_bound={'02':Fraction(13),'13':Fraction(4184,1000),
                 '24':Fraction(1750,1000),'35':Fraction(1173,1000)}[mode]
    assert inv_bound.hi<sharp_bound*Q
    # Infinite-tail proof uses E_j, not numerically sampled degrees.
    E128=Fraction(2*8**257,doublefact(255)*doublefact(257))
    tail_bound=10**5*E128  # Includes conversion from complex modulus to l1 norm.
    assert tail_bound<Fraction(1,10**100)
    # |q_(j+2)/q_j| < 3/4 for all j>=128 via analytic proof.
    assert Fraction(64,130)+Fraction(81,512)<Fraction(2,3)
    assert Fraction(18,25)<Fraction(3,4)
    # E_(j+1)/E_j decreases and is <1/1000 starting at j=128.
    assert Fraction(64,257*259)<Fraction(1,1000)
    # The two finite-to-infinite couplings are also covered analytically.
    assert 4*134*E128<Fraction(1,10**100)
    report={'certificate_kind':'EXACT_INTEGER_INTERVAL_FINITE_BLOCK_PLUS_RATIONAL_TAIL',
            'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'block':mode,
            'arithmetic_scale':str(Q),'endpoint_interpretation':'each stored endpoint integer is divided by arithmetic_scale',
            'python':sys.version,'root_intervals':[a.out(),b.out()],'root_endpoint_function_intervals':[sa,sb],
            'all_d_0_through_131_certified_nonzero':True,'finite_head_degrees':[start,129],
            'finite_inverse_norm_bound':'1000000 (complex l1 coefficient norm)',
            'sharper_inverse_bound_rational':str(sharp_bound),
            'computed_inverse_bound_numerator':str(inv_bound.hi),
            'tail_operator_bound':'1e-100','neumann_product_bound':'1e-94',
            'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
            'blocks':certificates,
            'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_endpoint_residual/block_'+mode+'_certificate.json')
    dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))

if __name__=='__main__': main()



```


# Complete accompanying file: decode_complete_sources.py

```python
"""Decode complete M105 source bytes, never execute a mathematical program.

Usage: python -X utf8 -B decode_complete_sources.py request.json SOURCE_BYTES.json out
Readable mathematics and arithmetic code are exact spans of request text.
Only full numerical-report/explicit mechanical-history bytes may be compressed.
"""
from pathlib import Path, PurePosixPath
import base64, hashlib, json, sys, zlib

def sha(b):
    return hashlib.sha256(b).hexdigest()

def scalar_leaves(value):
    if isinstance(value, dict):
        return sum(scalar_leaves(x) for x in value.values())
    if isinstance(value, list):
        return sum(scalar_leaves(x) for x in value)
    return 1

def restore_readable(text, entry):
    assert '\r' not in text
    raw = text.encode('utf8')
    assert sha(raw) == entry['normalized_utf8_sha256']
    assert len(raw) == entry['normalized_utf8_bytes']
    indices = entry['original_crlf_newline_indices']
    assert indices == sorted(set(indices))
    parts = text.split('\n')
    assert all(type(i) is int and 0 <= i < len(parts)-1 for i in indices)
    crlf = set(indices)
    restored = ''.join(part + (('\r\n' if i in crlf else '\n')
                              if i < len(parts)-1 else '')
                       for i, part in enumerate(parts)).encode('utf8')
    assert type(entry['original_utf8_bom']) is bool
    return (b'\xef\xbb\xbf' if entry['original_utf8_bom'] else b'') + restored

def decode(request, archive):
    assert archive['format'] == 'M105_COMPLETE_READABLE_SOURCES_AND_RAW_REPORT_BYTES_V1'
    assert set(request) == {'statement','proof'}
    assert all(type(request[k]) is str for k in request)
    prefix = request['proof'][:archive['proof_prefix_characters']]
    assert sha(prefix.encode('utf8')) == archive['proof_prefix_utf8_sha256']
    restored = {}
    rows = []
    for entry in archive['sources']:
        identity = entry['id']
        assert identity not in restored
        encoding = entry['encoding']
        if encoding == 'complete_readable_text_span':
            field = entry['request_field']
            assert field in ('statement','proof')
            start, end = entry['start_character'], entry['end_character_exclusive']
            assert type(start) is int and type(end) is int
            assert 0 <= start <= end <= len(request[field])
            if field == 'proof':
                assert end <= archive['proof_prefix_characters']
            data = restore_readable(request[field][start:end], entry)
        elif encoding == 'complete_raw_report_zlib_base64':
            assert entry['content_class'] in ('complete_numeric_report',
                                             'explicit_mechanical_history')
            packed = base64.b64decode(entry['payload_base64'], validate=True)
            assert len(packed) == entry['compressed_bytes']
            assert sha(packed) == entry['compressed_sha256']
            stream = zlib.decompressobj()
            data = stream.decompress(packed, entry['bytes']+1)
            assert len(data) <= entry['bytes'] and not stream.unconsumed_tail
            data += stream.flush()
            assert stream.eof and not stream.unused_data and not stream.unconsumed_tail
        elif encoding == 'exact_identical_source_bytes':
            assert entry['same_as_id'] in restored
            data = restored[entry['same_as_id']]
        else:
            raise AssertionError('Unknown source representation: '+encoding)
        assert len(data) == entry['bytes'] and sha(data) == entry['sha256']
        restored[identity] = data
        row = {'id':identity, 'bytes':len(data), 'sha256':sha(data),
               'restore_path':entry['restore_path'], 'encoding':encoding}
        if entry.get('json_complete_value'):
            value = json.loads(data)
            row['complete_json_scalar_leaves'] = scalar_leaves(value)
            row['complete_json_value_type'] = type(value).__name__
        rows.append(row)
    return restored, rows

def main():
    assert len(sys.argv) == 4
    request = json.loads(Path(sys.argv[1]).read_bytes())
    archive = json.loads(Path(sys.argv[2]).read_bytes())
    output = Path(sys.argv[3]).resolve()
    assert not output.exists(), 'Use a fresh isolated output directory'
    restored, rows = decode(request, archive)
    output.mkdir(parents=True)
    used = set()
    for entry in archive['sources']:
        relative = PurePosixPath(entry['restore_path'])
        assert not relative.is_absolute() and '..' not in relative.parts
        assert '\\' not in entry['restore_path'] and ':' not in entry['restore_path']
        target = (output / relative).resolve()
        assert target.is_relative_to(output) and target not in used
        used.add(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as handle:
            handle.write(restored[entry['id']])
        assert target.read_bytes() == restored[entry['id']]
    receipt = {'status':'COMPLETE_BYTE_RESTORATION_ONLY', 'sources':rows,
               'mathematical_program_executed':False,
               'scope':'Every byte and complete JSON restored. This is not an analytic proof, numerical check, fresh verdict, QTAIL conclusion or original-problem solution.'}
    with (output/'RESTORATION_RECEIPT.json').open('xb') as handle:
        handle.write((json.dumps(receipt,ensure_ascii=False,indent=2)+'\n').encode())
    print(json.dumps({'status':receipt['status'],'sources':len(rows),
                      'complete_json_scalar_leaves':sum(x.get('complete_json_scalar_leaves',0) for x in rows)},indent=2))

if __name__ == '__main__':
    main()

```


# Complete accompanying file: SUPPLEMENT.md

```text
# Complete endpoint repair for the unchanged all-m theorem

AUTHOR REPAIR, not a fresh verifier verdict. The original M105 submission and its actual wrong / one critical error / zero gaps result remain preserved. Its report is provenance, not a mathematical premise. This supplement proves the correction directly.

For integers j>=m>=0 define

    kappa_j^(m)=(j-m)(j-m-1)/[2(m+1)(2j+1)].          (R1)

The globally correct inequality is

    0<=kappa_j^(m)<=j(j-1)/[2(2j+1)]<=j/4.           (R2)

The final comparison is strict for every j>=1. At j=m=0 all three quantities in (R2) are zero. This covers every permitted index, without excluding an endpoint from the theorem.

Proof. Put h=j-m in {0,...,j}. For integer h the product h(h-1) is nonnegative, including h=0 and h=1. It is at most j(j-1): the function n(n-1) is nondecreasing on the nonnegative integers, with equal values at0 and1. Since m+1>=1 and 2j+1>0,

    0<=h(h-1)/[2(m+1)(2j+1)]<=j(j-1)/[2(2j+1)].

Finally the difference between the last target bound and this upper bound is exactly

    j/4-j(j-1)/[2(2j+1)]=3j/[4(2j+1)].              (R3)

It is zero for j=0 and positive for j>=1. If j=0, the allowed range forces m=0. Thus (R2) and its complete strictness/equality assertion are proved.

At the zero-numerator cases j=m and j=m+1, kappa itself equals zero. For j=m>=1 its comparison with j/4 is strict; for j=m=0 it is equality; for j=m+1 it is always strict because j>=1. Accordingly the sentence immediately following equation(11) of the original proof is replaced, not merely the printed sign. The full corrected PROOF includes (R2)--(R3)'s reasoning at the point of use.

The subsequent radial estimates apply this bound only for j>=128. Hence there the strict comparison remains available, and the original conclusions

    |p_j^(m)|<=4j E_j,
    |t_j^(m)|<=4(j+6)E_(j+2)

are unchanged. The finite heads use the exact formula (R1), so none of their coefficients or interval inequalities changes. The separate monotonicity difference in the order parameter, the equalities kappa_m=kappa_(m+1)=0, the complete Fourier kernel classification and the eta-squared source formula are not modified. This correction establishes the same full theorem at all its original indices; it neither narrows the theorem nor adds a hypothesis.

The complete STATEMENT is copied byte for byte from the submitted public author candidate. All original finite code and all seven reports are also copied byte for byte and source-bound; no arithmetic has been rerun in this repair task. ADVERSE_CHECKS retains its original17 items and appends an explicit endpoint check. The original proof, adverse text, pre-terminal endpoint note and exact differences are preserved separately.

The corrected all-m inverse/kernel and exact QTAIL-invariance claims remain candidates for a new complete fresh review. Actual selected QTAIL failure is still only the explicit hypothesis of the final branch corollary. No M104 outcome, original fixed-plane uniqueness theorem, physical counterpair, or new acceptance is inferred here.

```


# Complete accompanying file: REPAIR_SCOPE.md

```text
# M105 endpoint repair scope and immutable evidence

The full original M105 theorem scope is retained. The only mathematical edit to PROOF is its Section2 equation(11) and the following paragraph: the final global sign becomes non-strict, with strictness for j>=1, equality at j=m=0, and a complete proof. All bytes outside that exact replaced block are unchanged. ADVERSE_CHECKS keeps all17 original checks and adds item18 explaining the endpoint. STATEMENT and ALL_M_STATEMENT are unchanged complete byte copies. SUPPLEMENT supplies an independent self-contained proof of the same correction.

original/ preserves the full submitted author PROOF, both statements and adverse checks, together with the already sealed pre-terminal endpoint observation. failure_original/ preserves the actual full raw response, transport record, native verification.json and native RESULT.md. The response has SHA256046d6f58e0379a411fd1e67683e330f2578a12f4678948187682ba721940b20c. The native and raw JSON values are compared completely while their original bytes remain distinct and intact. Original wrong / one critical error / zero gaps is not relabelled.

The root's terminal handle97186 and chunk4d1793 are recorded explicitly as ROOT_REPORTED, not as a raw tool response captured by this agent. The completed TRANSPORT supplies the actual finished timestamp2026-09-10T21:53:46.939767+00:00 and exact response binding. This task read those stable terminal records in2ee6a9 and238760. It did not poll or read the other live M104 run.

The original full public M105 proof was read in the preceding interface task, tool4cdd60; its exact hash is pinned here. The exact affected lines and the complete adverse checks were inspected in the present task. The earlier complete endpoint note was reread in fdf747. The new proof is formed by one exact byte-block replacement and its complete diff is checked, so no unrelated proof rewriting is concealed.

unchanged_finite/ contains the complete same exact driver, unchanged arithmetic source and all seven root-generated reports from the submitted public candidate. Their entire bytes and every declared artifact hash are compared to the originals. This is not an arithmetic replay: no mathematical driver, new model, native verifier, Lean or POST is invoked. A future fresh review must still check the full candidate, its finite code and infinite proof, rather than use the old report as a theorem premise.

The new transport assembler must update the proof/adverse source bindings and include this complete correction while retaining the full original scope, source definitions and unchanged finite evidence. It must not silently keep a stale proof SHA or replace complete source bytes by a hash list. No new request is assembled or sent by this repair task.

All work is confined to this new private directory. Original public candidate, original verifier files, all earlier author packets, Git/Goal state and other live lanes remain unchanged.

```


# Complete accompanying file: M105_ORIGINAL_WRONG_RESPONSE.json

```text
{"verification_report":{"summary":"The scoped candidate was checked sequentially, including the used M02 construction. Canonical source restoration and fresh exact replay established F0–F2: all 630 head rows and 123 m=5 rows passed; all seven reports matched except the two permitted timestamps. One local endpoint assertion is false. No further error or gap was found in the infinite inverse, homogeneous kernel, scalar QTAIL invariance, or conditional branch argument. Actual QTAIL failure and the original inverse-obstacle problem remain undecided.","critical_errors":[{"location":"PROOF Section 2, equation (11)","issue":"The strict comparison kappa_j^(m) <= j(j-1)/(2(2j+1)) < j/4 is asserted for every j>=m>=0, but j=m=0 gives 0<=0<0. This is a local endpoint error; all subsequent uses requiring the strict bound have j>=128, so it does not refute the substantive all-m conclusions."}],"gaps":[]},"verdict":"wrong","repair_hints":"In Section 2, equation (11), replace the final '< j/4' by '<= j/4', or state that this comparison is strict only for j>=1 and handle j=m=0 by equality. Correct the following zero-case sentence accordingly. All subsequent strict-bound uses have j>=128, so this repair preserves the downstream estimates without changing the theorem's hypotheses."}
```


# Complete accompanying file: SOURCE_BYTES.json

```text
{
  "format": "M105_COMPLETE_READABLE_SOURCES_AND_RAW_REPORT_BYTES_V1",
  "proof_prefix_characters": 82181,
  "proof_prefix_utf8_sha256": "6e6f983ccd9cd1647e2aee87083cd15d1edd144a05399909913d448a62721198",
  "scope": "Complete unchanged statement/code/raw reports with full corrected proof/adverse and explicit endpoint supplement. Complete old wrong retained as history, never a proof premise. No compressed mathematics/arithmetic.",
  "sources": [
    {
      "id": "O",
      "encoding": "complete_readable_text_span",
      "request_field": "statement",
      "start_character": 0,
      "end_character_exclusive": 3562,
      "normalized_utf8_sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3",
      "normalized_utf8_bytes": 3562,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "ORIGINAL_PROBLEM.md",
      "bytes": 3562,
      "sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3",
      "content_class": "complete_readable_mathematics"
    },
    {
      "id": "S",
      "encoding": "complete_readable_text_span",
      "request_field": "statement",
      "start_character": 3596,
      "end_character_exclusive": 7897,
      "normalized_utf8_sha256": "4e6537d779bd00f96690ae98091436f711381102595f8cf22563c8c774cb588a",
      "normalized_utf8_bytes": 4301,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "ALL_M_STATEMENT.md",
      "bytes": 4301,
      "sha256": "4e6537d779bd00f96690ae98091436f711381102595f8cf22563c8c774cb588a",
      "content_class": "complete_readable_mathematics"
    },
    {
      "id": "P",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 0,
      "end_character_exclusive": 25823,
      "normalized_utf8_sha256": "e69bf7a290c91fe98c46de285146925975295311ce28e69ebfb910253ebd01c6",
      "normalized_utf8_bytes": 25823,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "PROOF.md",
      "bytes": 25823,
      "sha256": "e69bf7a290c91fe98c46de285146925975295311ce28e69ebfb910253ebd01c6",
      "content_class": "complete_readable_mathematics"
    },
    {
      "id": "M0",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 25886,
      "end_character_exclusive": 49070,
      "normalized_utf8_sha256": "4ec547ece586acdea47deccafe3b60599b8668f4eb35208b5780f0ac1f9b2232",
      "normalized_utf8_bytes": 23238,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "M02_COMPLETE_PROOF.md",
      "bytes": 23238,
      "sha256": "4ec547ece586acdea47deccafe3b60599b8668f4eb35208b5780f0ac1f9b2232",
      "content_class": "complete_readable_mathematics"
    },
    {
      "id": "A",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 49134,
      "end_character_exclusive": 54449,
      "normalized_utf8_sha256": "8b1a42e40b36f4b052336b017a6b0cabd613901cbc270dde4922d113b0c6553e",
      "normalized_utf8_bytes": 5315,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "ADVERSE_CHECKS.md",
      "bytes": 5315,
      "sha256": "8b1a42e40b36f4b052336b017a6b0cabd613901cbc270dde4922d113b0c6553e",
      "content_class": "complete_readable_mathematics"
    },
    {
      "id": "C1",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 54524,
      "end_character_exclusive": 60192,
      "normalized_utf8_sha256": "42e5e179b422f2523f176ecfd3a3b92f4111b74bcc73f1cf981c2a3fe1d0e19f",
      "normalized_utf8_bytes": 5668,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "exact_all_m_certificate.py",
      "bytes": 5668,
      "sha256": "42e5e179b422f2523f176ecfd3a3b92f4111b74bcc73f1cf981c2a3fe1d0e19f",
      "content_class": "complete_readable_arithmetic"
    },
    {
      "id": "C2",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 60268,
      "end_character_exclusive": 68940,
      "normalized_utf8_sha256": "8c603ae7182a3de4906dcdbe9f5dea1dd2d8ae133375366541bc7ba1342b3df6",
      "normalized_utf8_bytes": 8672,
      "original_crlf_newline_indices": [
        185,
        186
      ],
      "original_utf8_bom": false,
      "restore_path": "original_interval_source.py",
      "bytes": 8674,
      "sha256": "91fa5744c9d1d424e0ee4d472bf404b7c7b9ee7a4184765fec15617d393fcc82",
      "content_class": "complete_readable_arithmetic"
    },
    {
      "id": "D",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 69015,
      "end_character_exclusive": 74638,
      "normalized_utf8_sha256": "4b1b274cdd088df825960824eef1e3791dcb5c9f1a65aa78f5433473e313162b",
      "normalized_utf8_bytes": 5623,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "decode_complete_sources.py",
      "bytes": 5623,
      "sha256": "4b1b274cdd088df825960824eef1e3791dcb5c9f1a65aa78f5433473e313162b",
      "content_class": "complete_readable_decoder"
    },
    {
      "id": "ENDPOINT",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 74698,
      "end_character_exclusive": 77773,
      "normalized_utf8_sha256": "86ccf3a1732b8bc604618dd4e041f3a551b583a90a02edf8abb7e1183415a6fb",
      "normalized_utf8_bytes": 3075,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "SUPPLEMENT.md",
      "bytes": 3075,
      "sha256": "86ccf3a1732b8bc604618dd4e041f3a551b583a90a02edf8abb7e1183415a6fb",
      "content_class": "complete_readable_mathematics"
    },
    {
      "id": "REPAIR_SCOPE",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 77835,
      "end_character_exclusive": 80812,
      "normalized_utf8_sha256": "6422feb563cca5ae07a9f34769648bbe70b554322960de34dd25745518f16217",
      "normalized_utf8_bytes": 2977,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "REPAIR_SCOPE.md",
      "bytes": 2977,
      "sha256": "6422feb563cca5ae07a9f34769648bbe70b554322960de34dd25745518f16217",
      "content_class": "complete_readable_mathematics"
    },
    {
      "id": "OLD_WRONG",
      "encoding": "complete_readable_text_span",
      "request_field": "proof",
      "start_character": 80892,
      "end_character_exclusive": 82176,
      "normalized_utf8_sha256": "046d6f58e0379a411fd1e67683e330f2578a12f4678948187682ba721940b20c",
      "normalized_utf8_bytes": 1286,
      "original_crlf_newline_indices": [],
      "original_utf8_bom": false,
      "restore_path": "M105_ORIGINAL_WRONG_RESPONSE.json",
      "bytes": 1286,
      "sha256": "046d6f58e0379a411fd1e67683e330f2578a12f4678948187682ba721940b20c",
      "content_class": "complete_readable_historical_verdict_not_premise"
    },
    {
      "id": "R1",
      "encoding": "complete_raw_report_zlib_base64",
      "content_class": "complete_numeric_report",
      "payload_base64": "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",
      "compressed_bytes": 26042,
      "compressed_sha256": "695563a086d8f23ea18a3864fe204b0fd65f85ae10e98688bc150e83c90e5381",
      "restore_path": "raw_reports/HEAD_M0.json",
      "bytes": 120149,
      "sha256": "3ec67774ecbb9ab0e92a4fec7c1d5347edf069b4f76fd7cb0d9db58477b1b45d",
      "json_complete_value": true
    },
    {
      "id": "R2",
      "encoding": "complete_raw_report_zlib_base64",
      "content_class": "complete_numeric_report",
      "payload_base64": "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",
      "compressed_bytes": 25522,
      "compressed_sha256": "836dfc437c23db57425121aa49ed30c15cc54ff3e447d138612632bf42cfb382",
      "restore_path": "raw_reports/HEAD_M1.json",
      "bytes": 118762,
      "sha256": "82be6622e75454c759b68594e1e9f717010de00419c763c714d14962534e6f91",
      "json_complete_value": true
    },
    {
      "id": "R3",
      "encoding": "complete_raw_report_zlib_base64",
      "content_class": "complete_numeric_report",
      "payload_base64": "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",
      "compressed_bytes": 25110,
      "compressed_sha256": "77c76629875445980044ef01536a643d2deb5d27e4f896f676c254d439fca769",
      "restore_path": "raw_reports/HEAD_M2.json",
      "bytes": 117384,
      "sha256": "7272818ae6861bec0caa6cae27b1b942f2c81f58421f521bebca2a1a251e170c",
      "json_complete_value": true
    },
    {
      "id": "R4",
      "encoding": "complete_raw_report_zlib_base64",
      "content_class": "complete_numeric_report",
      "payload_base64": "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",
      "compressed_bytes": 24617,
      "compressed_sha256": "54e8f5102ab65b7a2988f5b2cf1c63b432adb6e4cdc38b3dc2997b4c5a19ee8f",
      "restore_path": "raw_reports/HEAD_M3.json",
      "bytes": 116054,
      "sha256": "6ebecf2d58e877faa93631d6e59d3b669a72dca9bdf4b00a6593090454f389a4",
      "json_complete_value": true
    },
    {
      "id": "R5",
      "encoding": "complete_raw_report_zlib_base64",
      "content_class": "complete_numeric_report",
      "payload_base64": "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",
      "compressed_bytes": 24175,
      "compressed_sha256": "58a0e674ca088d18cd3b2c6cde9ece5a066e6447152dfddfc77cdbf46a06b0b3",
      "restore_path": "raw_reports/HEAD_M4.json",
      "bytes": 114737,
      "sha256": "beee855e8038402f40900392b2a23efc41496cd559d0bdd9effb7408187212d1",
      "json_complete_value": true
    },
    {
      "id": "R6",
      "encoding": "complete_raw_report_zlib_base64",
      "content_class": "complete_numeric_report",
      "payload_base64": "eNrlne2OHUeSnv/PVRD6ZQPjdVZ+py/AN2EsBK6GM0tAIgWKWg8w2Hv388TheroaUE2dYrOb4kgC2SJP1anKjIzPN9742x9evfrup+/+16v2R396/eHtx3//6c3Htz98/8sPr398w198t6Vn/ee7eJA/vfnLhzdvfuH7/w//++rV+GP8tuXF7/8aH/nl44e3P3z8/t/e//ruT99/eP3x7ft3r3+MB27b/8zt041+ev3Xtz/9+tP3H97/X/7ub3GX797x46c7fvfD+59+fv/uzbuP3//6889vPnz/7tef3nC39x/+/uV86na3+LHlktNsY5ZW55h5rdTX3EZa29b5o23MxCOMlXsryx9bS7m1lfjwnHU1rm6zrbJqLqW01EeZc7TRWm9brix4aZN/ahn179+bN75usUJbHa301Udutc5Wtq2NMmblSXoevfCNnaeoiz/fcu98tHauHbXxA3de/MtXlp5T6i0tfhzcNPGcXJJaqduD152rccPUM9/ly6bFtTnlyTps/Jxz5tn5+pF4o5bGaGvjS0rlFXJmTfimsfG5utU2auUv08qJl998xp5ZipK4SZ3fxbf+66et+YV9e7Qp7m9PhXXqZa7F+9c1ecTc6+BVGq/AOpbMwpeaEo8y+Cf7naP2GQ+duGo1FouXapX1KbXx9iVPnjvxKKXP2sro28i9+Ej/GaKECP1dJv72X+vzQJbOStNOnl5Ool5Mpl5Gqv6/XH1NkvVJth7J0/w8edr6SDwQi85K8sMYPE9ijYqbh5SlnOfGsvI0iN0Yayzek7cffa66bRsvWsvs7HpBINmlnNO2Vtm4Z0FgCts2R++IQtvJE1/B8ueeWIMtsSXb4tLBt5S5sVCFDWIjuS/LxKqw3JUVRs6TT80jVp6YlUcsWeyKHGV2sbigHYnP7LgCkutYu1dmW7i+c9NeW0P6S82ekcZCJze18SKbYps5QxwlVigPjxyyp7hUNnOwXhsP1Lovz0lzG7mWXUYmRuc5ChJyWp5yyH1KrMhMSAbv11ZVcBDdmljBjSOOZPAVw7PO9yFxvC/HeuNIuJ6rTo4j7936cudYPP6eM9V59JVHHIfBp39bntbd8vRPohh2EpQaRwWdWzmcSG1DYDdksJfhTil7nBBEAmXb+VP2Q+ntbhhnAwlBrvy1j4q6bWiLuni/UWpFdaSFhE1eQRWxOzMsFIrfw8oLTJR6LTxEZZlXR6kjCJwPtgLx5xbshsu4Ou/GrwrpUNWw4sj0bNviRLMiLplaqvBUFXOS/aPTkrvUGHnyrrzoxhZWT/3AuCC3viTiUNZqiDUL3nkDlm2xXwpn5zDykpyc4a6x4jl53eKBsEYJIR4pKxC8Qk/1twV3S/dL7j+HCnrwxRyCpCZGaluP90U2NmzMxgcRWd6vzMYOcLvUkM6t8Io5r+Fh2/QzfLrYXo7tKDwNB2Bw/DLnVTPHGVBHlZ2ZwTTwqphL1rXyu4qB12CpeUcO5pb4RiR0cfLwTtiDTT2X0FpIJUuIRlEuMv/ylhimgZxykoeeDS4Mgq+OwzCdllvlsPNYxU1AuDjQwwODCLu8LA5uUW3YPWQaCUdr8JR8L0LsIfXxlQM2kwdHKMqsCaFAlHgD9AGauKN9eI9yJLfb3XL7z6F/Hp4XVQdLXfU/Jidwakw4NShxnQ+s31QkMDocKl4Yrb3hdSFDGRnhYZFpnCqWAUWPS9J4UBRPY50W545DiuBhmniI3XFhLdlmjhjH3idlvXgnPqzT7Rnn0HfMclZM/V6eh9Xn9Xwz9gDPCiFH27H6me9Ht1SXRceOHcQ88ic8y2mpRaT0tNj2qdyzxS3cRZ6fI40cFl7Rd+1FHbJiG1kAXqTor/KcunILOdXVYLPRrewR+5kwfs3dVJvw5vnA7dzy3VL7z6B7HsrsQgZV2XymssgYBW48lmai4bHwlVXJaUPvCCdF69lVGWh2t0bDgYlBBjeMZp/YU7bb1WN59OiynjhOS3skshgbnEe0TvE1Naq5+vQ8oyZq6GZhZhLHltPOww0UFsqEw4+aQ0yMV/hGZL2q9TCJ6Lyh/RnqQ3x93LTTEtt0DIghkH1uOdSQ/IdR4+jhKLApnMS6DfUQvsNkvwreF3+00Mg4FhxrrCTOHDrPjUQOkuETC8Qnw0Z3nw0X4kBgy/1q9tvXOg91O/qAD+Gr8caIGxIwXXhMC2YE29eVFuycX4va53Tw3OHlK0R8L0K7NZ8Al4ZvTXgruOI8KDZ2cAMOtHZm961F4ec1kgYEEcAYc2q6hxLRz1qsGW+hCvMJ2QROnEvi6nAhX4IS4ymmL4V9yxED8HAcb7QCVhD5Pq9fOYPJtx3GBPhbnBQllDOPV4ov6MHCbs1suMwjIJjqF0QWH5bdx6otrSCK1TONqHIOXQflCEVBPMN14e4dSGu9X1q/dX3zUFZ1iPFeOEmsLV+IL4Ga0FXjWbEk6IKhajF9UjEjhs2cvk1r4lt7oH0s473Ee3MoeNUU5gg3iLAFu4Jzt/tS7r0ivG6Ka940suonYlSsZ2VXm/43/yCyJkmIKvDUMLfDozs4EUi3/iFv5IFFqnm/YmCxuUXIOV95PmOAv2p4zOYRaJkm0vUy4N9yOGCcq+EyLXNSBLYeTzbKWAYtwgZzGFkZvTkjIC4fiLeyj9LiPtUoWpV1IKjt/qjr21Y0O5XK6edZWEVOmJmw2/FEpQ8flJ8I/TwE6hqUtvKouTCexNOevsjmafBEIbhZ14U/08BkM3XsPmu4czt4Dt4EXYOjE7m7qufEqTdeYFl4kKQV1Q57o2aAWc0NI5KaOS7hOOkVea4RoGk8jkxrClEseobnhXSET4XOQ8zNNaJWI9pA/MwZ8UL4Y2gmvK8VXhl+K39n1ojFwlDqBiAQuHmcnGEezBw3JxHTnG8BGz7wduSr9vtl9FtWMA+/MvHw5mY5Y6wmbgnixG5tBsSIOn4Yt0CGlKLIkBTvlPrsygXvirLhO7Qpnj42MmkFeOq6hQuDIZq7Q4HeN5j2MKq10Fsl0iFJb99d5lVHNhwIYRlhWKorg5JQZWBQloEMcq77x2HEP8fOabKQCcsi58VzKWAjclaGROHamxnkJTGnLKZpx2EuEuHFG0Uu0AqcLDy+0cOjmubpZ/VgW0QJG1sSa43hqpFE5MkOpHNc0KDfrF7ZJcmQq81EBXoA+dJuLAPCZtb45t0i2hiGoh7AWiSeyYOgpsbPNq5rbhJixtFAj7slODs8NhYQ+7m23WnAIrF1PBqOEKeCaM+snqJdjJb5hY3mQOC3u+At8jDI4zQvP4wNuDfHT5uAn1dcD3xHDK32ldB39fOS6VncuhumkjE1jXhuZhSzviWrh4dEZOwB0Y6OoaaKmJ8X1Sghxnp5WPxNU46UIhIG0QauOGjL1zwQzPtLS9+qOnnwfcPIdagkeL6EijdcCIcXX8TSzUzhi5hZG9k6GmEC/n84CeZi8HH5g2kIZ/6B7TLMbOHLcGd8m51/vUX1jRfkrJtYSzoavB56C0HXW8keZo+iFsH0h0q+hH1cseGm8qwoFRPTloM4qkhDV4pY9zscTlZ6czmrz4kt1gp2i5SsHeu3KawstHaz42tF/lvR5DN8qw49llO7p1hwo2reSvGMNE82ET4OalPbupAq/RaVyC67xaYrjThOOhqq2R41ZH2CaX4w3F7TvhyP7OtgPFbUo60i6vTyEnjdm+Hp5lfreZkfwALyCA+/Tl/D75kEb3rLjfOME8xiuPMmhhOCvJBl1P6MyA6Rj5CEJ9IJ56w0D1+OpNBaVi6nGYvsYT0fp+MkEdOyZ9nU0jLYTCbBUZPLcIdXNzOC4uRsG9kUTZ11wGpBWgtk7YQjwWawvy3yoWZQ3ZoQ2JR/Wxbz/eWmb1B17ByErAwh35kgnlXmFqrupumZuP89Kqn4Qxa42H40QFOIkHor2+G4NrzVVCJnwM5lHS1LX8RdrMLOcS2leJA51zUyDtzZeHFusTp6KDOOqSZG75334WUQCwTHTGLrbW6hGLLxYjGFNwVreKbPB+HDOqeKxGzmsHbke7KSbM1c+lzVpHGzsslJzzPyecXqkmV8lI9LjlqytofJa/pFywx/EuTTLRMeCOH9taNvTV/svssovGFlFAk8jrbMQEWhrJl3xo8qOqG8Jo8uIMIc3lKjmyfhLCFp02PgQbOahhZolhUS5mKXgULAiuAeZEabgr81IjOMuJmGrRbacCdGeDfsP39pwo3d5NynW7WQdWmeIr5HDy2KNVy/zktfMRwdhh8dvWGCp5uRQMm0Ww49vt+yDhrRzcXgYk02i9xcmErC1GwigEwDNs2SJUScIAt52UzLgfDdXwL6tnTEDsxUs6U3/sOiY3/0KBEhs/u8C65S0k/1Q7xGVEbXiIApW/W0+JrRA0b2xaxUMUGsCogi9T5Pz7vrKenFCAXCeU5eaSilV2XJIVUL1iiZrPzy9Ri4aaCmpeRM4dPizFTT0vooumf8Xztf09nE+GyahRmwomYEjdQs7a1nlGVskXrAwdL7nm26PBg5U0F4ZPiKLQoW2GzWwaOShISgHpZVjwO5u7+S8+1ohodfpH0xx4SQc2KtXvITMlADu2JghCghYuYuRbAEINTMJXKJJ27GrXAkNh1NEU+9RliO5Lexx5yaANFzD2nBPPH7ENdgZRUbsqLAYPjEw4opsMravLO5OTP9SzCK9s3Tpteme7Gdr3r3eau7TnE6fEdRl1UjtrTxRcuvEf1Vo/aBxii+vQeobO3mLk21mTlf3u5WS1PfsY98+MjE1guwom9DGexUqXkaznFyz9GQQ6Rxw3pgLDwZ6lXtCmd+GvcNRYLv9l3ZeJ4GE6RKDV8Ad1wUk/nzPT7JwgXmwduyj1b4zc8nFHHKFlHR9GYHTIgY43fznFZAqgBCFs9X4elDHLPRPWYObV7Oo4JMiLloOCqoNEGD+t/JvVjhoFjT0mUpBnjm/BT7gB+Y9ArMryCWTeziMOtlUMyTcTYRvgNBu7+S8i1ogIf+W9YPNj9ININn6lGIjGFgsrDvYamFxfrcWBvOr2gPPXC+v5t3Ffy0CaY2j25Vtogl2YnywCk32Yv8tcCP4kYMVbU1h35TDh6UJCTG0hinAavGuojGY9OJ4UUuIMSGlKJRMGHnIwaOt5YusXMEekmroqg1lT7LhxsWBQTrTiL6u7bVrEQWtuPrsW/6fYSCCKhZCNNVFtTmUbx6oQjyuz/0D7+EWIPYohlgm/cxnShuiB+VH/2YJn4TN5rzwsJa0U6iqQS9V3Pnmv2B58DO3HBuhiz7c9J1qpf5ozgw3o4XZ6MEyIuAtdLp4eumQkXIGt+E8FrQ2Wp0ahRtnHmMzR/Oqy4L+jaFsPSxFOI+VFpm6ZDkjZdvoSlMuC6TSlWIDTHXrVeB5xnF9D7moYguN+lcVXP9QLDur1/8vg/6w+SbxROUcOoR8kdwswwaOBfDokq/5fc0BDXb+rEF4qnwunh4imzWOESYU8TI200y9tBHj7uHz6wNjrVOqz5mtTZd1LLcTgCbYmYDD0Ja7elooai7RXV3WIyfRwghP+92ZUGebL9o+KVHxaGsQkCsIRChiTnmsWOxmklOTlHA9PBA0gjEVlSfzPoKsePQoTcwNAfydH/Z4Xd8tneBw3AFh4AY220Ex/ngWOZuRY041CDfhLXwiSZwWefCnIjyIcZ+KG9bJNT96NirQHF4uL9m/cSvt3Cho4uJrexGYLxFRcEqW7oOJlBVDB7IGTUZK87qfAIV9v18vNgMnoclSvfBylWNfjOEKpubFzhVXRUhy01rloRY9Eh+BlyQU2gjAfF+Rqqr1W+M0IEc3V8s+L0e54f35xrdUNPKJvFEcyd9UfwFW9ZEudysLYH5jHTbrW0ATczR5enNkyBGIl7tmcG27jSeDV7RmUHI2sxIL9szum9rP9u43WrdmmaWCYBq4dia3wywTjjOTVwRDzTOp7qq0HG9DfslzGJlfRLEs4mrE3rOzm3R8mT6KuI7kZImkFwRC1K4olYjtYamw/nz35afciHB/zs8wTt0Pzs+hYwIFOBaVGURgyOc32c0XlglR8JEP7SKU+Wr2P+B6PNMuVn646BH5SHtgYJJFPqy5qLAL9F/Vi04RYISQ2izvRgGyM00CJrAsuCKYq4tOEb3luzGHe42j6uzoExOLHhAdmtUh1i2GuUUnMZsI8M2ba0NbdRVRW4X8Qr/l22DFLlpWqgcWK9yoZvj93ZkH25qtv/Y4r75DnQSWrGoMo2FfRfdTv6zqK4yLKyz37H1ULF2XiVTEDMyOXUnMAF9ToL+Mrpf9499GnqtZg/tOLGVQdCUpVQXykx2yJjPYX2NtcS1G3dEZ1ukvblMqDXfW0XEVtstPKhqfw3+1ixpmyzs44ZLmNZwOM6qoZIRX31UmziRuANpuT+F/rs6pLvd1E+K3IQpfzNQLcTNZMSKPrtlI8uw+U1/UtcztJSuvYkDpD5ABhqAHQKEHa62biGMRi3Rjy09BJJs1SOs96aRwEJbNxUNNW2GSu4hPn8xddLnHahG4s1InFkHaDPKJya4kRExNysKqfahiNMheGCJBIr6OXv07fsO/IMBrPbqCApe7k93/25O5cNdXNampsUC85T2pKlvhFjYMG/NT/erm4IXnI895RhyS9vtiyDJJp6EFyp7h0hsWtPvztHi2YsovqWT4EEIPJrQ/RzlALGSFkPtnuJj9vhJl2Cnyvm+QjzHouPKMULnWisXQphtDzQPWEwFCyBBYJSJpeciDiBFJ6LJYrS8Ibynrhypj/tz07+LY7gDAYrhilwh7pHVQRM/uk2In2gju7gEzbKcxRxRY4Ftz0JO1E/qJuFojxoIApg5FXS99WU3QlKMmr+hExUKE3L2nJvNRb+LNAlQ3bhJiAHi+UDakNEec+keTFlEt6/BDy69BTTzZ0kzz2ttgn+RSc2vLcYSQ9g2pNNqNvrI/bg/ifz1H7wdyMRYnoOx2SUQnXx6/Z4XO/xEv9q9ov0S4agJF71gAS9xhXQW8g60ff4xwoqA/01NmQCJSJBLk2ITIAJEzKcXoHqcSmMziyaAI9uuRkx3vl3ey0sQt/RoiMU2JOGdCqtwnqrNNh8hJcEWrQkCMnTyNzX7aGF/XYoDQegXoHJf9VHbUdGIbzakMmKqUZMXeZ9UStaVlU8RLMEQgZeE8jEub+azTPNYgHskrWxij2y1cRv/Gs1bva28vl0odsxk8RMoNz1tcxT6OSXwpIh0vgO6RuCGa+l7Wfbz9GOK7eUbEZ3Y8uDZIPAgEOgCLrMHROiQNQFbKTYR1UeaYFxAZ3y1h2sXpeLKVPfZxLbda7ZlcJasd4owyNYOkvARXwDDah24h7uF1WLHWMr91mt3fMVuOcEu+CFUM4wzTrKKukXzirhAQcbSlehK29cuS9J51IS3EQwhdt9yiOwSUYUeugrLU21rnhWypaI0trDD04SXytTeTrtFf3vbL4C2v87TtMvkW7dn0UzZNvM31a7spJ0seq0NoRDZidZIOZLP1nDNlWyRennkUwz5sZCfsKrm7mbUR+J9bEVKRXybZVO7bqc4NYk/+ErM4h2lZCGbRbkzj4nyG+Es30p2KVfPeDA58CxFYGb0Bwc6mbDCkyb86CDFWS6Q9Xx9p2fXAYUaQJkkCQ7QFi4RgZMtAE2uAM2RoUNJN6xu3E93tYiP5pv3Fb8ZeVihtFqgafBOEGylICs1I9AiBj3NDsIkXjYS92ndAYr3GT4BLoL4xcJUtGGaVGqCTgTUCXqyA3vIutZ9A/kv/HLe5WCL6wVWm6/rtOy217+RH2eJhFXm5WvoQfoUrHWSrtg1bzigodtsFmktKMceMegIBhSrqp+Ab+QzFrGPNpRqtuQF4OXtMERyFBsTXKnc07toL6r4fX12M/URIkXmRFTFMAOQxIsrhup1K9bZdiihHqMe8bbV+xOFX9Hp2PMGoD96VCus7ktaZ/LI/Ai7xpLJkLRWVKRdSs2M5IS2/ewDBqRr1kDmbSqoJSWYvblyhnXbH8omJI9fsCjonBWdTnd0TE/b5IrJGvYziU6wHYAnl4ZMaKC9ANo9jo4tU1MtadA1THWNAxafeiGT93Wchh3Ki6NrtS0gJq0I8KjRqSPDm7E6/oqNkQEwSBY/tR/mxPeZANNaOPAB35YW0XaBEi0DQ6xHDko4wS/FJJVJj3tgDqybNDWpB3fA0Faq8aRe2GStWXUzXrX4m1GucgoYQW/BOHN0JMuVXvaXFv4d5YwUZWgINX90cVpLFWkhnnQJqO7RiESsr5vN/fDU2J5dGTrJuiZKUXhRVxhuKRyeC3UoBKLI7BgMOLZRtTu4YFyvZaOf6SV9gxaFdHvArGJ0Ud2SQNjcU2c4mlK/uG5HkOB6AaT5orK+C5ACVa73pP+nW6DRwcCooKrw6nWDKshJt/TOkJ09NEFPw31JHnZLOcseNKk7lm1P0YnCbm4Cq6dw0TswRS24eywg2snO2RLdoCzo0dlG1Hs0e+L8yeNoESDr7xy0PNd2gd3kpUR7B1QTgiwI0q5wDH8kK2y+7VZWxy1+trpib4qg0Jx20oLECfVzxYZtV8X8qI0tQbIi3Zx5efW2KNN8B77C3AAX22Im1lKk+gi8M5owVJN8S5HNN59rmdOM7KFFu5BBehFR3jUDy3Iyg8ZjGEjVAPsEXaPtCkEjmmct0exn/8fe/Nn6L9JaM4rC0Wc2/xD1e4NwYU7JtC2vdgdjm1SWg52QHLhYhVUADfl5ICxUnwFjjC4VGQnt2D5qvKkXUjvPLrkPS0bC8WvUvuxwLcrqCpoEUWWC7aa4d7xRO87SIzfVx5GMugShgpdo17H9ctyqj2bQWrFw53eE1QjQqHUYAyEr8NJkW5mzBy0skylwm5Jn0DoeqbP7cy7PKqi75mSpp83Cl2AGSabZdKCUThN0QXMjOILn2xs6w5tbsXndeCZFakZo2TYhJyJeojn/dCLcSCLW2Pb+JnmRhDtD/t3/4ocUcJf09FD8R+nuen8m5NmkcpfIwovrt9jbYrq+6YqWxtCa6k8bzrsp9p1WjErcQodUSzTVZZKm0+Zgez7mjT3xfDmKd8e2reCjScE6Y0tAlkNOPJoJuGKJZ9jTelSdbvfnJ55DBve5SHv49M3yiN5nXtY8CGHzJvm9zLnBObHTd1ug9GTvMTlnnaNJbq5/MQRu2aJzB9VstjVJXh4kQjsWPPzRO1t6sF6ZES9WV9rRal9IGnxhkdthG4tsCXY2L32LeauC14DN3PJkFj32J2mkoI0dQQabg/W+xLGyJzTpSd+Rr7GEknVQNWpJTs4cJA5jRp7NhGM2zZwOGr7albbWLydie75zq+k3J1Uweg0CzG41X2ySTGS7xTVfb2xlMFmCdwdjI8uP+MN8B8X3FtwyHLwe0qCalBjJUIn3ZU0jSBBUdrCuVwg4v4xAPdwES0xNQIstcZIUlgD829ppt0l+ZD8FH1u/lZ2ue6B1GwT8EujfQeLri3UZmmTpDZCILliRIlJIkWC9OY7Sh+3+iPfpxWefJS7iO2xsFRZfxDiZbxP6Y2p53y29Bc+wIzJEyGlmo89RrNFpWtlpU5TgiBRQGbkwjBB5UqED6Cb2/GAB749Bn1ZWHi40KkKbi/kt0dolnZiEWmOmfQbdiqzbtZm78CRK+mgEm87nz3wNqbt14+1wtKlGLKExo/1lfR34uu1CVPhkorGPKeYM0GPwsE29FJkucQL2jatGw8HYN1c40oIc7Ke+q2AfifYezLnFypYN4tITjhGdHQcQrXZ/rPY00vBwrYq7ikmU6HXgSMfpqHpT6fTnzq6VeEcWR+4yez3cc8xhj07aenQe5xUP/vNlYIeuF5AlKilKH/bFmSZqnJDZz3/wtFNo/TsQmMabSfLGW6vLPOxraRdCnacQgF0rVMxysUvYnLccbVIXjLweLdTxB8+H683kcBPSauVLegUxKsJnjuCR/f7Y5IlEYD9gySy+5SbOb7Pnwmk1TRbZnO745Gn1bnPVsPFx2koUxtGmPcmqjzRVvz+2eCI5eGgzl4ASSwRDEFS0heYRLJpzq3d88jzdt6RhpuGmWsosvz0zJpVrPQoT+oUw4alEYYeuGzLkGsAJ7TAPJLWPA8gkor/no+f9B9ODQbtcgzdRcPCIBIg1j4Mlu4Bkfyp52OXAlr0QUlsTs8XsKk4yfrAt7fumhX/00dOpLoL7JNtRujFNt+BDlQjLEteBu9Uv8MA/nUTsR16Zt79N9zK2tTdNwKdaZSvzrs+eZ+dNM0ss0B160uTJs8HE/j9r2Ufr1i6kpZ5MLHb0jMYLFvctnC0pV+35XELgWI9512dP+2AcS6mMBBcMc0u6rOErhTt5EKT3K7DhJ5SMfUXcakiJiS8WGUWdIwjxRvORi/uPP3wez2XfpEyy1a4HRw9sM46JaRyM6MHijQtsfE8oHjtiAlvPBZjYlRNUy1KLymqFHkqPZPQffvh0syXHQJ2Gj2bx1GaBJrAdJ9dW+UPJu9D2/7QSsstkbtGtG20P2R4qXargGDY4e5QqPfHp09IXwK7s3Isi6kEPM6K87nCRbeYj8bvS8P6kYrJrOr0RhsfcUMeNtBJQCLvcrQbvByWc+PT5Thsn3DQHC+aYf2MYukmOKCc1/x7I4LgQMDy1pOzzbzovwv1sSC22nDrDxdJkk3/p3k/fgSawXi/39YhhnNGkQ5Bj4dc5jUdxxLjASfrUwrKDJ7Zpt73oHBHHTpYUClZiNGUTvHXvx09nKKX62+S4WEHFNqcUnFLqODtE8pmjZbw/vnhyedmRDRLwWuKXd0CiIOenSSFk1VzKqj1o+MzHz2ffbIgnUExRSynS40n6g250uIJD2Q7itHEF1PfkIrMr3kvxWCKpZ3PPJjpTRRCtXjqQLd/9+dMimYPemRB8Mwq3iW8G/C7UuYQA9Wgt6wWKuieXm4cJKwyjM9JQnAZVUWWzXcVWyRw0Pqve/fnznDZVPK3tcfJk6V1IHSSTlAOQi8WCowN+YXLSlxCdHZtkTzEbKTmjzyk3zqAdcu3IzOU82b2FOnfB6YRoC2LAUYLypwrNiQE3MSTCQaWEqUfSeX/s8kXk5+HnN4k+JXaZDoWP4XxCJFe0fNbZ66OM/rkLzjca3opOWsnbjAMbCqUdqimYuZqZ1IMVvTCa5suI0CNWe4fQyvAlvukTSqtLplAcuRPDZy9ccVpM0ZuSyiGizmluKabgCCS1eV40sXm7g1W9UOn4MnL0MENb7CyXulP6q1qGvdpC0WxK68FUVNqVK84nYh2NgNc5nRjuyCoJwJoDcGxCIwDK8tgeLOuF4SBfSpR2UDFn17ZYlCo1NOrNerHgp2DS4K9n71cuOZ2w1aXDZ5Zq0XZqOckI3ZYTUVxl54utI80674+Lvpg87chqnCyQlJqAOjpr25lqwR/fTMtxFEu/csl5IAd+HyIhFFCe5S7blvGxhrY4TasLKD9wA+YFwqgvJ1K75DA+l70asl+NGtzZwfBiGkxH0bRT2qfWT19zWnRjcpWTV2uztSAGiTu8ZYsOR1FT1pSOZPfCoOovJ1cPL9mIuuRUKfZRCh8TbhMEQjEnyKFWuryXrjldmIjpwc5TMM/pMHvN2tA+xFwYBwmbOT5Y3wuwri8pWft2DflIA+DrHDA9oBrj6gwfZZoRfc+BuHbReViicwWT81il0rHbT6aVLl2pzMqcQmPFdpCYmvcHXl9UvB5mY8RcCYxyYFbvQkZ7d/KVk+jMndsKa7nk2kWnSx7Es+Kw7EIWN++IrbpqjKWRzsbJ8klBOVjkdqWt4ktK2C5zaI5hjZh9IinziKniwvaEQAvoc9A3N7141Xl+/E1euy6Xg0Elv9gwLGdBDMq0c2dzPvqRON8fqX1hMdshQm34w3p3eX3NKyJAS5ymBHctxg85uHbfxXfHVaeLKbL529a9gnr5NhiqxFz3GEgsJYNUAkcohTmuTL3/spL2ENCP19Gi8cmm+dljErUzYEQdjRj2EdDqRyMfz191nqrDSRoyNwo1lqxI9u9ShPfZp7Ki0GZIdRDYzXkBUvqFhW3HvmBxLguOdlaAa9X0B6U7tsN/OXIzmIjS1cvO84qbkopB4PIkt2bivobdyQSpI9KA0iwcdZHO+wO+Ly5vD/PrThaUHcsp9oIOu5AZISkSq6QsvZmJOHTp1ctORylSdEVusjq9w14nm3x0+brYUY5sccaEY1h/e73XBSqSLy9yO+zwMG+E9AgywCSJFhxiYiXTTlJgEvcWqYD75etOZ9pj8o8DKUVyjWCVrdG5VJzxV0r0XBIs9qPocN0fHT6D3D1M2JcajLc1VqflPIrUhfLpI1oS6NosgrBtW7583flO2yKjXJcRW+iX8w1zSpJdyKQtPdmSSz34cg8W/QKXx3OI3g7SLBrAt3J6trPCZNV3WJirKWJQeqd1m29x/cLTKdFZm4MeY2bfHDEJKNwVCT2dXSq7kMMehYIcLPz9seSzyN+u74BDHJTcWTJGZ+9ki6dmUGzfsgOff4n1+uzXLzxPV41s2Mjs2KBpEr2LcDcOEjWSnX3ikDpbBNaRyF8g0HgeEdzRmyQZrsPcio3JMeUjukaLI0aqzkTM0HO4wmdceZ7pt1nhta/MUoD+rvYUd8atdqaFbAfRXpwO5b5d6H14FjncYbgbZswhwzhqyNZyUoqtFMZ/wr2WPErRYpf3bbt3Xnm+LcDB79PSqz2Bgfi1NJcFgwQH+TY9CtEWcuRIrgugx+cSxT0o3AF+0svYuOdEEBnFV2SYpdSQT7SPFG5z/6xLz/caSC4m1d9wkgDeTtVfW7bVF7MZTT6xbQ0nUx1h19a40HzwTPK4A5k7z92044iOD8dxiLQttnNKE5RUY915RKxL+pxL72hgaI4wsqbr2HB9ernc5DTLjmaSVZaw1VFbTvE+2IN5paPhuURyD1tP1WGXSwLzJIO90++yUxhWjezIJg1hVhfjmnzWtee7IkaXbAePzvHLUR/ONtnzhRJ+9egU7PhJjqs/ytmsdaFN4tnkcgeDl8BZiuLp9EIZiGTxkpVECkrb72M5UjCLfua151stnFApdTrqVYZqyeDQS07CiylcjlDNzgeSovaocrSldKX54vlEc5dTXjEQ0lEMjg6uEvnLyhMcpGNK0lyrAZwkWduYn3fxeaq+yBLLfuuGBM1/4p7qpeaoePF7PTZpqajq0W5sF1o6nlFAd0h9x1s4mVIiyVY4RR4hq1fiFat9N463X2YHnC39eRefrpE0XaYSAw6dUDFi+KO0w4SfjidwUroVCGc4jMNU55YutL89r4zusP/FxokctOlVDK4zQpso+5WD9FOYPX5Mc3BYrj1/5tXnm00EsWZHKcgCNSNlnoKlJYZNTpMWHHVRZo5PmIfqqlxoP3lWQX14sW0Edrqzoo7RGY4bspXQaUUtxSABtJ4UV5rTlD736tNVF1lxcu8xIQUrvqGU7VaS+ybogG9h9ZAAIlhb59GWXGjfe25Z3c3g0cjgsxCES+McDM9OgEE3O8FRJpsYT+GAiC1qfJ939fm2GNWSs1t56CGDY5G5MzLx1Tw2iqs7RMPZ0o7FOsp14A/cf1CeW1wf5kuk5x8RkksU6JhV57XYBSEnopQaPYi0VrLFT7/mcy8/XceRV3c5Al1PvQe3RxARi9pEJziS0TA3xoxLjrQd7ku/MLzmmSV2x9rieOomNW3b5D4v4pSGQyflUnEknMOEY2buxKA+Is6/cvn5Bp4SXD968hjDHlT0FnuCsNzBkyM71bfbCVcdE10P1dgFHPDzC+1uRoj5NwGkfrRgp7pZOLMsQdAXwICKxyN01xJT33evXbr+dGVoOOOLgN0ZAdacHQblRC3xKjKuLWeliHFyLHfMtc5HmzMvMMw8u+Q+TL13LeeM4duOQS4x7qS3W+1dxKTOkBq/4h4t60/9s68/32yUkvV+1Fg2hyjVk8OxnLJZDM7quCHRum0JyKTMiUe7c2VExwsI78PreT0pd+UrkJIwSbXmIqAqUpJHPiKgYobersVGjJQ//wanj4/F6mBdqrLRSRUq06ZcYM6mGkHI7obl5ZwR56UeofG37cKc35eQ4Ic5fDkkdBriI87iKp8GaVt6wN+WOLYF6bCoX1no9zOUrt3gfFFqpSpZH27ocDZqdOrZ5D9kbch2oIQOceJQDJ0d+dAx2C7QXr6MEO8S/VMGJSe4Oa5bM2Zb4HKe3gxGNFHNEh+M2yg8DmR9ijucrl5VJ4/ewgEHs9lA65xzNJta2wJi02twDEaz081k5pGu2+7PCbyQJO9INbvUrEEBLAOnpksSZRRKET8a5BTOlhj4g25FkTH3Ce5wvolLtvtlECrDvRivoLmvQuFTTE1IJsolgZ7N0fURFR3t0wXI9ksJ86OhYiiWYem+Wx/Th3UwnqMQuag5R0uKdXTqwsMKUOrjYVXXbnG6CIAtjcRgzF2RgEhEQcDpi1N5UnRfSWZvO6MT/mweOkrqbFd4Pl9Ionc0/iXWoQf6Y9lW7GAhS+MWbYNXFAeRv0LF2D41RKf1p7jF+cJZDYATOxHDvRNb4VGrROtzFpylbAyY7TdvMqxsztg5Yj5Av1yhDn4pod7zmW9FZe86SrxeLcqlyEOalOCQcnNsOUrGITdINKLxCJ1x9R6nD1eMiMU778GVbPVWaCB7yHFbn+A8NlLIpqFfiJYZOR9arPszDi8o2TtuWdMrzt01OJnOZckyjEVhCJmeceWUotkC/bAH6XEZ9fI9zjfHpVviq8p6Iel41N3xpAx5u33JTt2R2FlOKKfJlWF34tGOXQC0v6Rw78ivSnFaoplLC2Cr2C7aZfabxDJygyTkVue4xg1jcm7b8tPc5Dzp2ojJWuy6c+Cn9At4vpHCt91RyvLNmbUGKUITZ4yfG4cO/P05iheV8Ie5W9ncUaNNBIUMfs50st8Xp1/UPeKgrTT6XKI583ZjoJ5Pc5PTtT17XHSw5hZe1RZtC6IueR/ckM3ZsTomBFxiY50wp69yqB0vdFS/rIzvKiGOKY8pmJseZrYxScJdawkjRoskSVKdQiw1nj5MDE/sT3SX8yPRlMtukEUMyZeZlJbAsorTtwHolqRpE3dLbFIRpyRl+8HW5fuTGi8s6DuiseZImNEdVCu9ena0jaCsmBxn2teagvAy4eomHHtMze1PdJfTtUIM8ygxnk+jvSLVMWJQpkgfp5pEhC3NjgaPQM1964c+Sb7QEP7Ssr5rBBNCl+SeHE7wUdVI+B62JDgHbHeMkTrZCoRd8vHN68luc76qOJXPzflvUXeLWMChYtmK6Yg5DNkoQKCyibqtm06c/chDyfkCDd8LC/yOXS0LDq7O43Z2+5RKRDbkle1wCi8bDyhGGVshW3izuuR1r34/5zbnqf4kbsYgyEAsT6ysjtVWzxHzBpIEF/bbWJMUgY2OtSc/H/oq+cqckheX+R2xm+O8pbB2/IkIXAsyjpNxnHikxITRENdbhUY9dzszh/v0VLe5g2gQHyR1U1Y2pFUTrRiIiXEflvG5/VwxNCLI6J0auIkiq4dQsVwvUBC+uNjvKeUkwRIKtLnPZcTgdNWVQ5wEQQkXsBkuJgs6sti5v3l7wvucpzn0FWMEelJWtXqOPbLSPIO3H7O3bNbz6wn2EOPUzL4cZpNzu0CA+OKSv+Oya04NMaFEvJsdhCEVuSMoRg2es2yrbnbKmTfGD5LlzsJjfrL73EGyGOitGh2uzgqbwmkIkhxavMlszbamYCAOjpDWFJXhqJ1Dbdqv0C++vPDvWPSczih3koKQbGqPOc6OTlNbs/1JCKgDsGJ4sQPpHMyYHs3Q/LwbnT6OUhqoZmKkoQyK1YLIWkb0TeiXtqXEsFF5XUeRv1+gWD/ifmSJLpA/fgUn4GGxyCjZykJ2fPEmQY9pKEnGsDE1VFdMZJfxBJ99mAN3EqTMmE93o/MEkyWoWFEzy5YVAceBRihOPOb/mxkL+1jwx5FpgZh2t2Ynyh0eynmBevKrOAQ74sBiqCyoIZk7XPLsVIdzmb6/zf9r9qVuTrGczledkh4uuy/qE97pPL2lY5CCPE7uqnqbvuDYUxPbMQC2WJ7kJ+J7ScozOln784/cnQsTgb6Ok/DwRp5Y4Q56gVajbeAL3JfAT3HRJkm6XgbqTIdiC76cGDb9lHc6X5e1IaOn6DA0R5NStJ5XGVbNwukzmNyJJj/sSlqIlZ1/U/qcT/v5h0/f9N1Pb16/e/vuL975f7//9cOrd+/fvXvzl9cf3/7Hm1fx7a/+7f2v7/70y6s/v//w6ufv/9u7/5H/+x8/fvr95+/f8fO7V2/fvVICfnzzV35/8+c/v/3hLbLw6seN23346Y/8+vHV63ev3rz74cf3v/z64c2r939+9fHf37z98OrNX1//8DE+9eo/Xv/465tf/uW7P/znH/4fNBm2Dw==",
      "compressed_bytes": 12286,
      "compressed_sha256": "ac139fb38290e7e4a866f9ce0842f0c9904fb5407ae19b4918f567f631a90c5e",
      "restore_path": "raw_reports/M5_ALL_FINITE_ROWS.json",
      "bytes": 55283,
      "sha256": "667982863524e8b819afb9d50d18c6fd6ac3a920f5c002926d9deecd4ee8f449",
      "json_complete_value": true
    },
    {
      "id": "R7",
      "encoding": "complete_raw_report_zlib_base64",
      "content_class": "complete_numeric_report",
      "payload_base64": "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",
      "compressed_bytes": 2414,
      "compressed_sha256": "9d3e2cac91c9022daa060c33be58085f1c0d23910389986e84cb1d177ef725a3",
      "restore_path": "raw_reports/CERTIFICATE.json",
      "bytes": 5449,
      "sha256": "3a9d70114cedbfb8557e99be5883b7044d71eef284315a242542b723cf741374",
      "json_complete_value": true
    }
  ]
}

```


# Fresh complete verification boundary

# Exact M105 fresh review boundary

Independently review the entire new all-m theorem and its full proof, without
using an earlier author or verifier verdict as a premise. The original full
fixed-plane-wave inverse obstacle problem is included verbatim as context;
this submission does not claim to solve it. The exact new theorem is the
complete ALL_M_STATEMENT and eight-section PROOF, with this explicit scope.

Establish F0--F2 INSIDE this verification from the unchanged directly readable
arithmetic, current complete driver and all seven original exact JSON reports.
They are not assumed oracle conditions. Check interval floor/ceiling rules,
root identities/isolation, all finite nonzero divisors, every one of the five
head blocks and inverse-row bounds and every m5 finite row. Restore the two
original source programs with their exact canonical bytes and run the current
driver in a fresh isolated directory. Check complete regenerated raw JSON
values and every exact integer, not selected decimals. The two timestamps in
the regenerated CERTIFICATE may change; no arbitrary numeric/path/version
normalization is authorized. Original imported source's old main must not be
invoked: the new driver imports its arithmetic and computes all current heads.

Then independently prove the unsampled infinite radial estimates, kappa
monotonicity on its exact index range, common m>=5 dominance, m<=4 finite-head
and both-direction coupling bounds, and the bounded-sequence Neumann inverse.
Audit the exact all-degree Legendre reduction, its two genuine low equations,
all convergent parity sums, paired injectivity, smooth Fourier completeness
for every azimuthal order, the scalar Dirichlet determinant and surviving
i eta h1 chi kernel. No assertion of new physical surjectivity for arbitrary
paired forcing is requested. Bounded sequence-space invertibility, the full
homogeneous kernel and high-degree eta-QTAIL invariance are UNCONDITIONAL
conclusions of this packet, not hypotheses left for another run.

The complete current M02 source is supplied unchanged. Its definitions,
Lemma1 radial bounds, the m=0 part of Lemmas2--3 with current HEAD_M0 data,
Lemma4 selected forced field construction/smoothness, and the scalar
two-wall determinant, compatibility and literal QTAIL definitions/necessity
of Lemma5 are the necessary source range. Prove the selected forced 0,2
field exists with the stated traces by this full m0 reconstruction. The
source's other paired-forcing surjectivity claims, older diagnostic decimals,
cubic continuation, GEOMETRY dependencies, QTAIL4 and old execution-history
assertions are not additional theorem targets or implicit premises here.
Full source text is retained; this boundary does not replace its used proof.

Check the exact whole scalar source change at BOTH radii, all cross terms,
the epsilon^2/2 convention, the degree1 coefficient/compatibility and every
degree>=2 coefficient. The assertion is scalar high-source/QTAIL invariance,
not invariance of all second-order sectors. Check the final branch definition:
initial seed field and both initial walls, spatial C-infinity and parameter
C2 pullback regularity, exact affine incidence, Eulerian second chain rule,
smooth traces and full outgoing derivatives. Radiation must follow from
fixed-sphere incoming coefficients and a uniform summable majorant, not from
formal differentiation of a limit at infinity.

ONLY the last no-C2-affine-branch corollary assumes failure of the precise
actual selected QTAIL. That failure is not proved or imported here. M104's
current/future verdict and the B17 chain are absent as premises. No QTAIL4,
other seed/incidence path, weaker pointwise differentiability, original
uniqueness theorem or exact physical counterpair is claimed.

All mathematics and the two arithmetic programs are complete directly readable
uncompressed text. SOURCE_BYTES contains full numerical-report bytes in a
strict reversible zlib/base64 representation; the complete standard-library
decoder recovers those original raw JSONs and the readable source bytes from
precise spans plus BOM/CRLF maps. In particular the8674-byte arithmetic source
has mixed LF/CRLF endings; do not hash normalized display text as its original
source. Verify every canonical byte length/SHA and all complete JSON values.
Mechanical decoding is not a mathematical proof or a substitute for replaying
the actual current certificate and auditing the infinite argument.

Earlier failed m4 dominance, v2's incorrect m4 metadata for an actual m5 probe,
v3's correction and all old raw records are preserved in the archival package.
They are not F0--F2 and are not a blanket request to authenticate every old
activity statement. The final proof's adverse mathematical checks are included
in full. No failed example is silently replaced, and no historical PASS fills
a missing premise. If any required argument or exact evidence is missing,
state that gap; do not silently enlarge hypotheses or acceptance scope.

# M105R endpoint correction and full independent re-review

The entire preceding fresh scope is retained verbatim. Review every stated
unconditional conclusion and the precisely conditional last corollary afresh.
The original M105 verdict is attached in full as immutable history, not a
mathematical premise or shortcut. In particular its comments about other
arguments do not discharge any step of this review.

The only author correction is the degree-zero endpoint in Section 2 equation
(11), its directly associated zero-case explanation/adverse check, and the
complete explicit endpoint supplement. Establish the weak bound on every
j>=m>=0, equality at j=m=0, and exactly where strictness is valid. Check all
downstream uses retain their original hypotheses and estimates. No original
theorem target, code, raw numerical report or conditional branch hypothesis
is removed or weakened. Check the full original statement, F0--F2, all finite
values and unsampled infinite estimates, all-m kernel, eta invariance and
branch regularity/radiation argument independently again.

The retained original failed PROOF and its false endpoint sentence are history
only. The operative equation (11) is the new complete PROOF plus SUPPLEMENT;
the old false universal strict assertion is not asserted again by this packet.

The original whole author archive and original wrong remain unedited. Only
complete numerical raw reports are reversibly compressed; the old unchanged
decoder and both arithmetic programs, all proofs and the repair explanation
are directly readable. Exact regenerated spans and CRLF maps bind the actual
corrected original bytes. No M104 verdict, actual QTAIL failure, global
uniqueness conclusion or successful M105R verdict is silently imported.

