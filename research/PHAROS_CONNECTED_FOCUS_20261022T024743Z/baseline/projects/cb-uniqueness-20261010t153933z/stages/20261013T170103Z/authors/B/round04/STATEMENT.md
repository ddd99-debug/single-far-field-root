# Complete cubic fourteen-jet exclusion for the original fixed plane wave

Fix k>0 and d in the unit sphere before choosing two obstacles. The
incident field is p(x)=exp(ik d dot x) with coefficient exactly one.
Let D_i, i=1,2, be nonempty bounded open subsets of R^3 with connected
material, connected complete compact embedded one-sided smooth boundary
Gamma_i, and connected own exteriors G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be their actual sound-soft Helmholtz fields on G_i, locally
H^1 up to the wall, with outgoing s_i and complete complex far fields
F_i defined by s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).
Let E be the unbounded component of G_1 intersect G_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve gamma with orthogonal material-outward normals
nu_1,nu_2. Orient its arclength s by T=gamma'=nu_1 cross nu_2. Put
e_1=nu_2,e_2=nu_1 and define x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In the actual tube Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the
actual walls as (X,Y)=(r,f_1(s,r)) and (-f_2(s,r),r), respectively,
where f_i=sum_(a=2)^9 f_(i,a)(s)r^a+O(r^10). The coefficients contain
their Taylor factorials. All normal coefficients of order at least ten
remain unrestricted.

At a selected point put t=s-s0. Suppose the derivatives of orders zero
through FOURTEEN of x,y,tau and every f_(i,a),2<=a<=9, agree at zero
with the following reference functions, for a fixed real eta!=0:

    x^0=y^0=0, tau^0=t,
    f_(1,3)^0=-1/12-eta t,
    f_(2,3)^0=-1/12+eta t,
    f_(i,a)^0=0 for a in {2,4,5,6,7,8,9}.

**Whole candidate proposition.** Under these hypotheses F_1 and F_2
cannot be identical. There is no smallness hypothesis on eta or k.
This is an exact finite-jet sufficient condition at one exposed simple
twist zero, not a general CB theorem or an open perturbation theorem.

The complete necessary delayed-Q3 functional used in the proof has,
for each actual allowed origin n=2,8,14,..., the exact value

    C_n=eta f1(n)+eta^3 f3(n),
    f1(n)=-k^2(311n^2+2488n+2312)/(864D(n)),
    f3(n)=[116n^4+1856n^3+10095n^2+21368n+13580-216k^4]
                                                        /(96D(n)),
    D(n)=(n+1)(n+3)(n+5)(n+7).                         (S1)

Every actual phase with origin n must satisfy C_n=0. To compare these
zeros put lambda_n=(n+4)^2, N(lambda)=311lambda-2664,
W(lambda)=116lambda^2-1041lambda+540-216k^4, and

    J_n=864D(n)C_n/N(lambda_n)
       =eta[-k^2+9eta^2 W(lambda_n)/N(lambda_n)].       (S2)

The multiplier is positive for all real n>=2. For distinct real n,m>=2,
put u=lambda_n-36 and v=lambda_m-36. The ENTIRE divided difference is

    (J_n-J_m)/(n-m)
       =9eta^3(n+m+8)
          [36076uv+989712(u+v)+27110052+67176k^4]
                       /[N(lambda_n)N(lambda_m)].     (S3)

Thus it has the strict sign of eta. This preserves all zeros of C_n
and excludes two distinct actual origins. In particular the constant
limit of the cubic coefficient does not defeat the comparison: the
complete functional is multiplied by the explicitly positive factor
in(S2), rather than an unproved claim about the sign of its raw slope.

