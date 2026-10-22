# A distinct test on the original two-phase wall sources

PHAROS. AUTHOR_UNVERIFIED. This is a separate fallback calculation after
the complete P-zero coefficient failed to expose a sign. It uses the
accepted original-source identity in fact edce6d1507222d53, parts 1--3;
it does not rederive an angular-only closure model. No native submission.

Fix the actual equal-data pair and all of the orthogonal-loop hypotheses
of fact 49bf9327e2f93d1d, including the unchanged coefficient-one plane.
Let q_i=partial_(nu_i) U_i be its complete own-wall sources. Write

 D_T=d dot T, D_1=d dot e1, D_2=d dot e2,
 delta_i=d dot nu_i, d_Ti=d-delta_i nu_i,
 Fgap=k/(16pi^2) integral_S2 [1-(d dot omega)^2]|F(omega)|^2>0.

A05 correction: the definition of Fgap above is preserved exactly from
A04. Accepted edce6d1507222d53, statement part 3 and proof (5.5), gives
Fwd-E_D/k=k Fgap=-(1/k) integral_Gamma delta j_d.
Multiplication by -k gives the coefficient -k^2 Fgap below. A04 printed
-k Fgap at this point and in its remainder formula and limit; those
three occurrences are corrected here, without redefining Fgap.

The accepted identity, with every part of each original wall retained, is

 integral_Gamma_i delta_i Im(conjugate(q_i) d_Ti dot grad_Gamma_i q_i)
        =-k^2 Fgap<0.                                           (S1)

A unit complex rotation, used only to describe the same actual field,
makes its first nonzero transverse coefficient real. Its two real
projections then have distinct finite positive even origins n<m. Put
N=n+m and Delta=m-n. Their leading coefficients are alpha h_n and
beta h_m, with alpha>0 and beta a nonzero REAL number fixed by that
actual field. The physical phase current in (S1) is unchanged by this
unit rotation. No arbitrary real shear or new illumination is used.

All additional real coefficients below origin m remain in the real
projection. They cannot contribute to the two lowest powers of the
phase current: the imaginary projection starts at m.

The accepted complete first odd section, together with the real tube
gauge, gives the following own-normal derivatives for a real origin j:

 q_1[j]=j h_j t^(j-1){1+[x/2-(j+1)e]t}+O(t^(j+1)),
 q_2[j]=-j sigma_j h_j t^(j-1){1+[y/2+(j+1)a]t}+O(t^(j+1)),
 sigma_j=(-1)^(j/2).                                    (S2)

Here t is the actual signed graph parameter, separately on each wall.
To check the normals, the physical gradients of its defining functions
are

 grad(Y-f1)=e2-2at e1-tau t T+O(t^2),
 grad(X+f2)=e1+2et e2+tau t T+O(t^2).

Their lengths are 1+O(t^2). On a zero wall the derivative of the gauge
itself multiplies zero. Its remaining factors are 1+xt/2+O(t^2) and
1+yt/2+O(t^2). Substitution in
W_(j+1)=-j h_j(a C_(j+1)+e H_(j+1)) proves (S2), including the minus
sign on the second wall. This keeps all terms at the claimed order.

For real functions A_n t^(n-1)(1+b_n t) and
A_m t^(m-1)(1+b_m t), the imaginary current of their real/imaginary
combination has t derivative coefficient

 A_n A_m{Delta t^(N-3)
       +[Delta(b_n+b_m)+(b_m-b_n)]t^(N-2)}.

Its s derivative coefficient at the first possible order is
-Delta u A_n A_m t^(N-2), because
(log h_m-log h_n)'=-Delta u, u=delta/tau.

The induced wall metrics give

 wall1: d_T1 dot grad = (D_1+2at D_2)partial_t
                    +[D_T+O(t)]partial_s+O(t^2)partial_t,
        delta_1=D_2-2at D_1-tau t D_T+O(t^2),
        dS_1=(1-xt+O(t^2))ds dt;
 wall2: d_T2 dot grad = (D_2-2et D_1)partial_t
                    +[D_T+O(t)]partial_s+O(t^2)partial_t,
        delta_2=D_1+2et D_2+tau t D_T+O(t^2),
        dS_2=(1-yt+O(t^2))ds dt.

Thus for the complete symmetric collars |t|<epsilon, their contributions
C_i(epsilon) to the left side of (S1) are

 C_1(epsilon)=2 alpha beta n m Delta/(N-1) epsilon^(N-1)
             integral_0^L h_n h_m L_1 ds+O(epsilon^N),
 C_2(epsilon)=2 alpha beta n m Delta/(N-1) epsilon^(N-1)
             sigma_n sigma_m integral_0^L h_n h_m L_2 ds
             +O(epsilon^N),                              (S3)

where the COMPLETE leading weights are

 L_1=-(N+3)e D_1D_2+2a(D_2^2-D_1^2)
                       -tau D_TD_1-u D_TD_2,
 L_2= (N+3)a D_1D_2+2e(D_2^2-D_1^2)
                       +tau D_TD_2-u D_TD_1.             (S4)

Indeed the preceding odd power t^(N-3) integrates to zero on the actual
signed collar, and integral_-epsilon^epsilon t^(N-2)dt equals
2epsilon^(N-1)/(N-1). The h_n h_m factor is positive; the weights in
(S4) and the actual signed phase coefficient beta have no proved sign.
The source correlations are present in alpha,beta,n,m and h_n,h_m;
none of these has been independently selected.

Let R_i(epsilon) be the integral over the REST OF THE ENTIRE own wall,
including every component of that complement and all source zeros. The
original-source relation becomes exactly

 R_i(epsilon)=-k^2 Fgap-C_i(epsilon),
 R_1(epsilon)-R_2(epsilon)=C_2(epsilon)-C_1(epsilon).      (S5)

In particular R_i(epsilon) tends to the strictly negative number
-k^2 Fgap. This is a complete test of this proposed source transfer:
local P-zero data do not supply a nonnegative remainder, and its actual
remainder is negative for all sufficiently small collars. No hidden
fluid field, resonant response, boundary patch or incident term has
been deleted. No contradiction follows from (S1)--(S5).

This identifies the remaining concrete bridge: obtain an additional
relation on the COMPLETE remote own-wall phase currents, from the two
original wall/source correlations, that is incompatible with (S5).
The new local expansion is not such a relation, and repeating the
accepted strict global identity alone cannot supply it.
