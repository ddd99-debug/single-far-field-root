# D2/005 — reconstructed full-source failure of the fixed-m averaging family

AUTHOR_RESEARCH. Reconstruction and attack of M's D009 after closing the D008 radiation step in D2_004. This is an author proof, not independent acceptance. Initial D2 files and checksum binding are immutable.

## 1. Exact tested family and conclusion

Fix both original backgrounds D_1,D_2, the original k,d,p, h=pi/k, a finite R>=R_* and a fixed m>0 below the admissible radius cap. For each sufficiently large finite integer N set

    r_i=R+ih, b_i=m r_i/N, beta_i=b_i/h=m(i+R/h)/N,
    a_i=pi beta_i, L=log N, i=1,...,N.

All finite arrays are the actual disconnected sphere additions already defined in D2_001. Radii are positive, uniformly separated and below b_* for sufficiently large N. The old backgrounds remain fixed. Constants below may depend on k,m,R and the TWO actual fixed forward bounds; no uniformity as m->0 or as R varies with N is asserted.

We reconstruct the upper bound

    ||v_j||_l²X <= C sqrt(N) L^(-2/3), j=1,2,           (1.1)

for the ACTUAL solutions A_jv_j=g_j. It implies

    |t_N|<=C L^(-1/6)->0,
    ||F_(1,N)-F_(2,N)-(F_1-F_2)||_L²
       <= C{L^(-1/6)+sqrt(L/N)} ->0.                   (1.2)

Thus, for F=F_1-F_2 nonzero, this fixed-m, fixed-R large-N family does not produce any fixed fractional contraction of the pair residual. This concerns the actual multiple-scattering problem, not just a Taylor derivative or a monopole system. It does not exclude finite-N improvement, another choice of radii/locations, or other CB mechanisms.

## 2. The full single-sphere inverse and moments

Write S_a for the complete unit-sphere outgoing single layer. In the exact X,Y norms of D2_001,

    Re[S_a q,q]>=kappa ||q||_X²,
    kappa=1-4a_*²>0,
    ||S_a||_(X->Y)<=C_S=1+4a_*²+3a_*, 0<=a<=a_*.

These are D2_001's real diagonal estimate and D2_004's complete imaginary diagonal bound. The inverse exists with norm at most kappa^(-1), by the same closed-range/adjoint proof as before. These bounds use the existing sufficiently small cap; no new large-frequency interval is asserted.

Let t=xi·d, c_a=cos(at), s_a=sin(at). Define FULL bilinear moments

    M_c(a)=integral c_a S_a^(-1)c_a,
    M_s(a)=integral s_a S_a^(-1)s_a.                   (2.1)

The antipodal map xi->-xi commutes with S_a and its inverse. c_a is even and s_a odd. Both mixed bilinear moments therefore vanish exactly. All even or odd spherical degrees within the corresponding inverse remain present.

The kernel derivative partial_a S_a=i exp(ia|xi-eta|)/(4pi) has uniformly bounded value and separate first surface derivatives. D2_001's kernel-to-trace estimate proves operator-norm differentiability on this compact a interval. Its inverse derivative is -S_a^(-1)S_a' S_a^(-1). Repeating gives local analytic dependence if desired; only first derivatives are needed below.

At a=0, S0^(-1)1=1 and S0^(-1)t=3t. Since c_a=1+O_Y(a²), s_a=a t+O_Y(a³), and S_a^(-1)=S0^(-1)+O(a),

    M_c(a)=4pi+O(a), M_s(a)=4pi a²+O(a³),
    |M_c'|<=C, |M_s'|<=C a.                           (2.2)

There is also a direct positive-real bound that avoids relying solely on the asymptotics. For real f=c_a or s_a and q=S_a^(-1)f,

    [S_a q,q]=integral f conjugate(q)=conjugate(integral f q).

Consequently

    Re M_f>=kappa ||q||_X²
       >=kappa ||f||_Y²/C_S².                         (2.3)

For c_a, ||c_a||_Y²>=4pi cos²(a_*). For s_a,

    ||s_a||_Y²>=||s_a||_L²²
       >=(4pi/3)(sin(a_*)/a_*)² a².

The latter follows from sin(at)/(at)>=sin(a_*)/a_* for |at|<=a_*; the zero value is interpreted continuously. Together with duality, inverse boundedness, and ||s_a||_Y<=sqrt(4pi)a, this proves constants independent of a with

    Re M_c>=c_c>0, |M_c|<=C,
    Re M_s>=c_s a², |M_s|<=C a².                     (2.4)

For clarity, (2.3) is a HERMITIAN coercivity argument applied to a BILINEAR moment of a real profile; the conjugation displayed there is essential. No bilinear positivity is being assumed. This also shows that the denominators used next cannot vanish.

## 3. Exact rank-two local trial with full angular inverses

Put lambda_i=beta_i L/(2pi). Define

    tauhat_i=exp(-ikR){ S_ai^(-1)c_i/(1+lambda_i M_c(a_i))
                  -i S_ai^(-1)s_i/(1+lambda_i M_s(a_i)) },
    vhat_i=sqrt(b_i) tauhat_i.                        (3.1)

The tensor f tensor f here means q->f integral f q, without conjugation. Parity and (2.1) give the EXACT identity

    {S_ai+lambda_i(c_i tensor c_i+s_i tensor s_i)}tauhat_i
        =exp(-ikR)(c_i-i s_i)
        =exp(-ikR)exp(-ia_i xi·d).                    (3.2)

The trial is a full trace-space vector. No harmonic density is omitted or freely imposed as a physical loading. It will only be used to bound the true solution by its residual in the original complete system.

Equations (2.4) imply

    |1+lambda_i M_c|>=1+c beta_i L,
    |1+lambda_i M_s|>=1+c beta_i³ L.

Since ||S_ai^(-1)c_i||<=C and ||S_ai^(-1)s_i||<=C a_i,

    ||vhat||²<=C sum_i{ beta_i/(1+c beta_i L)²
                            +beta_i³/(1+c beta_i³ L)² }. (3.3)

Here constants include the fixed h and pi factors; they do not depend on N.

## 4. Complete arithmetic-grid sum estimates

Both nonnegative functions in (3.3) are unimodal on beta>=0, with maximum O(1/L). On a grid of step m/N, a sum of a nonnegative unimodal function is at most (N/m) times its integral over the containing beta interval plus twice its supremum. This follows by comparing grid rectangles to the integral separately on the increasing and decreasing sides of the maximum. The fixed shift R/h does not alter the step or this bound.

For the cosine majorant, put z=beta L. On the fixed interval beta<=beta_*,

    integral beta/(1+c beta L)² d beta
          <= C L^(-2) log(2+L).

For the sine majorant, put z=beta L^(1/3), and extend its positive integral to infinity:

    integral_0^infinity beta³/(1+c beta³ L)² d beta
       =L^(-4/3) integral_0^infinity z³/(1+c z³)² dz
       <=C L^(-4/3).                                 (4.1)

The last integral converges at both endpoints. The additional grid errors O(1/L) are bounded by C N L^(-4/3) for sufficiently large N. Since L^(-2)log(2+L)<=C L^(-4/3),

    ||vhat||<=C sqrt(N)L^(-2/3).                      (4.2)

No floating-point sum, frequency sampling or finite mode certificate occurs here.

## 5. The actual long-range residual

Decompose the SAME exact operator as

    A_j=diag S_ai+K+iJ+E+B_j,

where K=Re_H L_leading, J=Im_H L_leading. The diagonal S_ai is kept whole. D2_004 bounds J uniformly using the discrete Hilbert matrix; E and B_j have the full uniform bounds of D2_001. Thus

    ||(iJ+E+B_j)vhat||<=C sqrt(N)L^(-2/3).             (5.1)

In particular no imaginary sphere diagonal is double-counted here: it was already solved inside S_ai in (3.2).

Define, for the fixed value L=log N,

    f_c(beta)=beta M_c(pi beta)/(1+beta L M_c(pi beta)/(2pi)),
    f_s(beta)=-i beta M_s(pi beta)/(1+beta L M_s(pi beta)/(2pi)). (5.2)

Let z=beta M_c(pi beta) or beta M_s(pi beta). The bounds in section 2 give respectively Re z>=c beta, |z|<=C beta, |z'|<=C, and Re z>=c beta³, |z|<=C beta³, |z'|<=C beta². Also

    derivative_beta {z/(1+Lz/(2pi))}
         =z'/(1+Lz/(2pi))².

For all beta in the fixed permitted interval it follows that

    |f_c|+|f_s|<=C/L,
    |f_c'|+|f_s'|<=C.                                (5.3)

The constants do not grow with L. Therefore on the ACTUAL arithmetic grid

    |f(beta_l)-f(beta_i)|<=C min(|l-i|/N,1/L).         (5.4)

The exact real leading action on vhat is

    (Kvhat)_i=exp(-ikR) sqrt(b_i)/(4pi)
       {c_i sum_(l!=i) f_c(beta_l)/|l-i|
                +s_i sum_(l!=i) f_s(beta_l)/|l-i|}.    (5.5)

The local term in (3.2), multiplied by sqrt(b_i), replaces each sum in (5.5) by 2L f(beta_i), with exactly the same factor 1/(4pi). This checks the h and 2pi normalizations of the proposed trial.

The difference-of-values part is, uniformly in i, bounded by

    C sum_(n=1)^N min(n/N,1/L)/n
       <=C log(2+L)/L.                               (5.6)

Split at n=floor(N/L); below that point each term is <=C/N, and above it the harmonic sum is at most C log(2+L)/L. Both sides of i contribute only a constant factor.

For the remaining endpoint term put

    e_i=H_(i-1)+H_(N-i)-2log N.

The estimate |H_(q-1)-log q|<=C, q>=1, gives

    |e_i|<=C+|log(i/N)|+|log((N+1-i)/N)|.

Since log² x is decreasing and integrable on (0,1),

    sum_(i=1)^N log²(i/N)<=N integral_0^1 log²x dx=2N.

The reversed endpoint has the same bound. With b_i<=b_*, this proves

    sum_i b_i |e_i|²<=C N.                            (5.7)

There is no suppressed endpoint row. The uniform Y bounds of c_i,s_i, equations (5.3), (5.6), (5.7), and B_N=sum b_i=O(N) now give

    ||Kvhat-(local trial term)||_l²Y
        <=C sqrt(N)log(2+L)/L.                       (5.8)

Since log(2+L)/L=O(L^(-2/3)), this is small enough for the claimed final density scale.

## 6. Complete residual and actual solved densities

The actual plane portion of g_j is exactly the right side of (3.2) times sqrt(b_i). Its remaining old scattered field is NOT omitted:

    ||g_j-g_plane||<=C_j,src sqrt(S_N),
    S_N=(m/N)sum_i r_i^(-1)=O(L/N).

Combining (3.2), (5.1), (5.8), and this true source remainder proves

    ||A_j vhat-g_j||_l²Y <=C sqrt(N)L^(-2/3).         (6.1)

For each j the previously established COMPLETE inverse satisfies ||A_j^(-1)||<=c^(-1). Hence

    v_j=vhat+A_j^(-1)(g_j-A_jvhat),
    ||v_j||<=C sqrt(N)L^(-2/3).                       (6.2)

This is the bound on the actual full solutions, not an assertion that the trial has a relative-small error or identifies each actual charge. All old sphere sources, cross reactions, reflected old-wall returns, and both phase components have stayed in the residual calculation. The argument does not assume that the actual operator or its off-diagonal part is Neumann-small.

## 7. The actual coefficient tends to zero

From the exact definition of t_N in D2_004, duality gives

    |t_N|<=C sqrt(S_N)||v_2||
           <=C L^(-1/6)->0.                          (7.1)

The real and imaginary parts both tend to zero. This is the solved coefficient, not the formal sum m. The complete vector remainder from D2_004 satisfies, for fixed R,

    ||E_N||<=C sqrt(T_N)||v_2||,
    T_N=(m/N)sum_i r_i^(-3)<=m/(2NhR²),
    ||E_N||<=C L^(-2/3)->0.                           (7.2)

The earlier O(m/R) limsup was based on an O(sqrt(N)) source bound; (6.2) now improves it to a vanishing bound in THIS fixed family.

The exact paired resolvent identity also improves to

    ||v_1-v_2||<=C{sqrt(S_N)+S_N||v_2||}
       <=C{sqrt(L/N)+L^(1/3)/sqrt(N)}
       <=C sqrt(L/N).                                (7.3)

By D2_004's count-uniform full angular radiation bound,

    ||Q_1(v_1-v_2)||<=C sqrt(L/N)->0.                 (7.4)

Insert (7.1), (7.2), (7.4) into the exact physical pair identity

    F_N=(1-t_N)F-Q_1(v_1-v_2)-E_N

to obtain (1.2). As an algebraic cross-check, the older exact identity and ||Q_1-Q_2||<=C sqrt(S_N) give directly

    ||F_N-F||<=C||v_1-v_2||+C sqrt(S_N)||v_2||
             <=C{sqrt(L/N)+L^(-1/6)}.                 (7.5)

The two derivations agree. Individual array far fields need not tend to zero, and no such assertion is used.

## 8. What fails and what remains open

No bad arrow was found in D009 after reconstructing the full moment, weighted endpoint, radiation and actual-residual arguments. Section 2 strengthens the denominator check by deriving its positive-real lower bound directly from the full sphere coercivity, with the bilinear/Hermitian conjugation explicit.

The false step in the proposed averaging mechanism is to replace the actual t_N by the isolated derivative weight sum m. Here t_N->0. If F!=0, for every fixed delta>0, eventually

    ||F_N||>(1-delta)||F||.

Thus no fixed fractional contraction persists along the large-N end of this fixed-m family. In particular F_N cannot tend to (1-m)F when m>0 and F!=0. The tested family may still have useful isolated finite-N behavior; these estimates do not decide that. For F=0 the limiting statement gives no distinct exact equality pair.

The first open physical arrow for route D is now outside this asymptotic averaging argument: produce a useful finite complete-source contraction by a quantitatively different implementation. No general positive-array impossibility, global uniqueness theorem, or all-design lower bound has been proved.

## 9. Scoped author theorem (last)

For the two fixed lawful backgrounds at the same original coefficient-one plane, fix admissible sufficiently small m>0 and fixed sufficiently large finite R. Add the same N remote balls with centres -(R+i pi/k)d and radii m(R+i pi/k)/N. On the COMPLETE physical sphere systems, the exact weighted densities satisfy (6.2), their paired difference satisfies (7.3), the actual transfer coefficient satisfies t_N->0, and the complete L² far-field difference tends to the ORIGINAL pair residual as in (7.5). All statements concern finite admissible arrays and their asymptotic estimates, not an infinite physical obstacle. Proof: sections 2–7 with the full inverse and radiation identities already reconstructed in D2_001–004.

Each material is still disconnected from its added array, common exposed walls remain, and support grows with N. There is no CB endpoint, connected realization, bounded-support limit, new matched state, or canonical change. Independent review NOT_RUN; fresh NOT_SUBMITTED; formalization NOT_FORMALIZED. The original CB/SC question remains open. This is an actual source countertest for one proposed design, not a terminal stage result.
