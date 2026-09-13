# New proof: all signed tails and the actual characteristic geometry

The carrying physical construction and its entire certificate appear before this section. Its proof, rather than a historical verdict, supplies the exact bounded solution, whole traces and outgoing field. The new argument below does not use PROBE.json as evidence. That finite diagnostic only checks normalizations. Constants implicit in O may depend on the chosen exact u,chi, but not on n.

## Lemma 1: fixed-argument radial asymptotics

For either fixed x=a,b, with d_n=(2n-1)!!, the exact finite Hankel formula in the carrying proof gives
H_n(x)=-i d_n x^(-n-1)e^(ix) sum_(j=0)^n c_nj (-ix)^j,
c_nj=2^j n!(2n-j)!/[(n-j)!j!(2n)!].
For 0<=j<=n, write j! c_nj=product_(s=0)^(j-1) (2n-2s)/(2n-s). Each factor lies in [0,1]. For j<=n/2, the difference of this product from 1 is at most sum s/(2n-s)<=j^2/n. Thus |c_nj-1/j!|<=j^2/(n j!). For j>n/2, both coefficients are bounded by 1/j!, and the fixed-x exponential tail is O(1/n) (indeed faster than every inverse power). The sum is e^(-ix)+O(1/n). Therefore
H_n(x)=-i d_n x^(-n-1)(1+O(1/n)).
The regular series already displayed and bounded in the carrying proof gives j_n(x)=x^n/(2n+1)!!(1+O(1/n)). Its n>=32 imaginary-ratio bound gives, with the same rho_n as there,
e_r,n=q^(n+1)(1+O(1/n)), e_r,n+3/e_r,n=q^3(1+O(1/n)),
|e_i,n|/e_r,n<=rho_n,
rho_n=16*7^(2n+1)/[(2n+1)!!(2n-1)!!].
In particular rho_n times any fixed power of n tends to zero faster than any exponential. Also
f_n=i^n b^n/d_n (1+O(1/n))+O(q^(2n) b^n/d_n),
where the first O can be complex and bounded absolutely. This follows by comparing E_n j_n(a) with j_n(b); its ratio is O(q^(2n+1)). After the phase multiplication, the leading complex phase is exp(i(n*pi/2-chi)).

## Lemma 2: sharpen the actual inverse to the exact factorial weight

Let w_n=C^n/d_n, C=b/q. The complete normalized tail system from the carrying proof is
h_n+sum_(s=-3,-1,1,2,3,4,5,6,7,9) t_(n,s) h_(n+s)=g_n,
with nonexistent entries zero. All one-M off-diagonal entries have s=2,4,6 and are uniformly bounded. All remaining entries are bounded in absolute value by a constant times rho_n. This follows directly from the displayed A: all intermediate indices in M e_i M are n,n+2,n+4,n+6; denominators are bounded below by a constant e_r,n. The sole alpha e_i entry has index n+3. Uniform geometric e_r ratios bound the finitely many shifts, and rho_(n+j)<=rho_n for j>=0. Thus no backward or opposite-parity term has been dropped.

For fixed s>=0, w_(n+s)/w_n=O(n^(-s)); for s=-1,-3 it is O(n^(-s)). It follows that the absolute off-diagonal row sum after weight conjugation is
sum_s |t_(n,s)| w_(n+s)/w_n=O(n^-2)+O(rho_n n^3)=O(n^-2).       (4)
The forcing satisfies |g_n|<=C_1 w_n. Indeed in row n+3 the lowest plane index in its one-M part is n, higher indices are n+2,n+4,n+6 with ratios O(n^-2), O(n^-4), O(n^-6), and its alpha term has index n+3. Divide by a constant times e_r,n. Lemma 1 gives the bound, with finitely many indices absorbed.

There is no inference here that an already bounded solution automatically belongs to a weighted space. Choose N so large that (4) is <1/2 for n>=N and w_n decreases there. Fix the finitely many actual coefficients below N. Move all their contributions into the tail forcing; they occur only in rows N,N+1,N+2 and hence form a finitely supported vector in the w-weighted space. The tail matrix, conjugated by w, has diagonal 1 and off-diagonal norm <1/2. Its Neumann series gives a unique solution with sup_(n>=N)|h_n|/w_n finite. This solution is also bounded in the unweighted norm. The unweighted tail matrix has off-diagonal norm <.04 by the carrying proof, so its bounded solution with the fixed head is unique. It must coincide with the actual h. Consequently |h_n|<=C_2 w_n for ALL n, after enlarging C_2.

## Lemma 3: signed leading coefficient

Write m_n=M_(n+3,n). The exact diagonal is
D_n=m_n[v(alpha e_r,n+3-beta e_r,n)+u(alpha e_i,n+3+beta e_i,n)]
    =-v delta m_n q^(n+1)(1+O(1/n)), delta=beta-alpha q^3>0.
The leading numerator of the normalized forcing is
(beta/gamma)m_n [u Im f_chi,n-v Re f_chi,n].
All the other numerator terms are O(b^n/(d_n n^2)), except that the radial leading coefficient itself has error O(1/n). The alpha term f_chi,n+3 is smaller by O(n^-3). Since m_n tends to 5/16 and is bounded away from zero,
g_n=K kappa_n w_n+O(w_n/n), K=-beta/(v gamma q delta).
Lemma 2 and (4) show h_n-g_n=O(w_n/n^2), proving (1).
For even and odd indices respectively,
kappa_(2m)=(-1)^m(-u sin chi-v cos chi),
kappa_(2m+1)=(-1)^m(u cos chi-v sin chi).
The squares of the two amplitudes sum to u^2+v^2>0. Thus the absolute leading term survives on at least one whole parity subsequence, independently of the choice of compatible phase. This is an all-mode signed conclusion, not an estimate of one finite coefficient.

## Lemma 4: Laurent coefficients and outer bound

Set c_j=binomial(2j,j)/4^j. The generating identity
sum_(l>=0) P_l((w+w^-1)/2) t^l=(1-tw)^(-1/2)(1-t/w)^(-1/2)
follows from the usual Legendre generating formula (or its recurrence and initial terms). It gives the exact coefficient of w^n in P_(n+2j)(J(w)) as c_(n+j)c_j, where J(w)=(w+w^-1)/2. Normal convergence of the entire angular series on compact annuli justifies coefficient extraction and summation. Hence
A_n=sum_(j>=0) h_(n+2j)c_(n+j)c_j.
The positive c_j decrease and are <=1. The j=0 term satisfies
w_n c_n=(C/2)^n/n!.
For n sufficiently large the sum of the other absolute terms, divided by w_n c_n, is at most C_2 sum_(j>=1)[C^2/((2n+1)(2n+3))]^j=O(n^-2).
Apply (1) to the j=0 term to obtain the asserted asymptotic for A_n. Symmetry in w and 1/w gives A_-n=A_n; similarly for B.

For completeness an intentionally coarse factorial upper bound for B_n suffices; no unproved outer signed cancellation is assumed. From |h_n|<=C_2 C^n/d_n and the four-band M formula, the coefficients of Zh have magnitude <=C_3(n+1)^3 C^n/d_n. Since |E_n|<=6q^(n+1), and |f_n|<=16b^n/d_n for large n, the coefficients of F=f_chi-gamma E(Zh) satisfy
|F_n|<=C_4(n+1)^3 b^n/d_n<=C_4(n+1)^3 b^n/n!.
An elementary recurrence bound |P_n(z)|<=(2|z|+1)^n follows by induction from the three-term recurrence. Therefore
|F(z)|<=C_5(1+|z|)^3 exp(2b|z|+b).
The carrying whole-trace proof shows F/B is entire: B and B^# have no common zero and B^#F=BF^#. Since B has degree 3 with nonzero leading coefficient, outside a fixed circle |B(z)|>=c|z|^3; inside that circle the entire quotient is bounded. Thus for some finite constants C_6,J,
|h_b(z)|<=C_6(1+|z|)^J exp(2b|z|).
On |w|=r>=1 this gives |h_b(J(w))|<=C_7(1+r)^J exp(b(r+1/r)). Cauchy's Laurent estimate at r=n/b, for n>=b, yields
|B_n|<=C_8 n^J (e b/n)^n.
Using n!<=n^n and b<7, e<3, and absorbing n^J into a constant times (30/21)^n proves |B_n|<=C_0 30^n/n!. Finitely many n are absorbed into C_0. This does not assert 30 is a sharp outer type.

## Lemma 5: exact wall-coordinate derivative

Use meridian coordinates z=Z+i rho and eta=Z-i rho, distinguishing axial coordinate Z from the polynomial factor called Z earlier. A real axisymmetric radial wall has meridian parametrization
z_t=(R+t h_R(cos theta)+O(t^2)) e^(i theta),
eta_t=(R+t h_R(cos theta)+O(t^2)) e^(-i theta).
The Schwarz function is locally determined by S_R,t(z_t)=eta_t; at t=0 it is R^2/z. Differentiation at fixed theta gives
dot S_R(z)=2R h_R(J(z/R))/z.                                  (5)
Both sides continue as single-valued holomorphic functions on the punctured plane because h_R is entire. The chain rule for T_t=S_a,t composed with S_b,t, at z=bw, gives (3) exactly. This derivative formula requires only the local wall germs and consistent continuation of their derivatives; it does not assume finite-t global reflection.

The coefficient of w^(1-n) in dot T(bw) is
2q(q^-n A_n-q B_n).
By Lemma 4 this is
2q K kappa_n (C/(2q))^n/n! + O((C/(2q))^n/(n! n)) + O(30^n/n!).
Since C/(2q)=b/(2q^2)>6.9/(2*.101^2)>300, the second error cannot cancel the leading term on the nonzero parity subsequence. Infinitely many negative Laurent coefficients are therefore nonzero. A holomorphic function on a punctured disc with this property has an essential singularity there, by the Laurent classification of isolated singularities. If w^m T_t(bw) were jointly holomorphic on a product neighborhood, its t derivative at zero would be holomorphic there, contradicting the infinitely many negative powers of w^m dot T(bw). The same argument applies to differentiation in the compact-open holomorphic topology for real t.

## Main scoped theorem and physical boundary of use

Lemmas 1--5 prove every assertion of the submitted statement, on the exact physical first field in the preceding construction. They exclude a finite-pole common-disc continuation of the composed Schwarz map at its proposed contraction point. They do not infer a singularity of the actual source or of a nonzero-parameter physical field. Geometric Schwarz reflection is not a point-to-point Helmholtz reflection, and no nonlocal Riemann correction or Sommerfeld condition has been discarded in making a physical existence claim: no such existence claim is made here.

The original coefficient-one plane is retained in the first field throughout. q0 remains auxiliary. The first unproved original physical arrow remains a nonzero-parameter solution of the coupled whole-wall/outgoing problem with globally entire incidence and the prescribed first field, or a justified replacement. Even that would leave the exact plane endpoint. The annular coordinate repair and the transformed PDE are downstream author research in ATTACK.md, not premises of this theorem.

## Reproducibility

All new infinite estimates above are analytic and independent of the finite probe. The included carrying certificate source and output reconstruct the base and compatible full field. probe.py in this new directory uses the frozen definition-only c2lib.py with bytecode writes disabled, N=200, and 300-digit Decimal arithmetic. PROBE.json is explicitly finite evidence only and is not used to bound any remainder in this proof. No new package, formalization, runtime, or historical verdict is used.
