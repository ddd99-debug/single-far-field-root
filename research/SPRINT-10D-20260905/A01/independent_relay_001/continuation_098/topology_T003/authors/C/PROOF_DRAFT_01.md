# Draft01: whole equatorial-ray sign for the actual K40 sphere field

Status at writing: exact interval computation is running. All claims
depending on its return are CANDIDATE. This draft is preserved unchanged.
The first open arrow is successful certification of S38 on[2,39.9].

Fix k>0 and d in S2, R=40/k, and the coefficient-one incident wave
p(x)=exp(ik d.x). Write t=k|x| and mu=d.x/|x|. Set K=40 and

    w_l(t)=j_l(t)y_l(K)-j_l(K)y_l(t),
    c_n=binomial(2n,n)/4^n,
    a_(2n)=(4n+1)c_n j_(2n)(K)/[j_(2n)(K)^2+y_(2n)(K)^2].

The full actual field from the input, continued to t>0, satisfies

    Im U(t,0)=sum_(n>=0) a_(2n) w_(2n)(t).                 (1)

Indeed the radial factor in the input is i w_l/h_l(K).
For even l=2n, i^l P_l(0)=c_n>0 and
Im[i/h_l(K)]=j_l(K)/|h_l(K)|^2. Odd terms vanish at mu=0.
Equation(1) is a full-series identity, not a replacement of the field.

For every l>=40, l(l+1)>K^2. The radial ODE is

    (t^2 f')'=[l(l+1)-t^2]f.

j_l starts positive at0. If it first vanished at b<=K, integration
against j_l on(0,b), including the vanishing boundary limit at0, would
force the positive integral of t^2(j_l')^2+[l(l+1)-t^2]j_l^2 to vanish.
Thus j_l(K)>0. Also w_l(K)=0 and w_l'(K)=-1/K^2. It is positive just
inside K; any additional zero in(0,K) gives the same energy contradiction.
Consequently every term in(1) with even l>=40 is positive throughout(0,K).
It suffices to prove S38(t)=sum_even l<=38 a_l w_l(t)>0.

For0<t<=2, j0(t)=sin(t)/t>0, since sin(t)>=t-t^3/6>0 there.
For even l>=2, positivity follows from the same energy argument,
since l(l+1)>4. The Wronskian gives

    (y_l/j_l)'=1/[t^2 j_l(t)^2]>0.

When j_l(K) is nonzero,

    j_l(K)w_l(t)=j_l(K)^2 j_l(t)
                         [y_l(K)/j_l(K)-y_l(t)/j_l(t)].

The exact certificate checks j_l(K)w_l(2)>0 for all even l<=38.
Monotonicity then proves that every such term is positive on(0,2].
This includes the punctured central endpoint with no lower radius cut.

For39.9<=t<40 put delta=40-t and v_l(delta)=t w_l(t).
Then v_l(0)=0, v_l'(0)=1/40, and

    v_l''+[1-l(l+1)/(40-delta)^2]v_l=0.

For all even l<=38 and0<=delta<=1/10 the coefficient Q_l is in[0,1].
Before any first zero, concavity gives v_l<=delta/40. The integral
equation then gives v_l>=delta/40-delta^3/240. This excludes a first
zero up to1/10 and proves throughout that interval

    (599/600) delta/40 <= v_l <= delta/40.

Let Apos=sum_(a_l>0)a_l and Aneg=sum_(a_l<0)a_l. Then

    S38(t) >= delta/(40t) [(599/600)Apos+Aneg].             (2)

The bracket is checked strictly positive using exact interval arithmetic.
This divides out the outer zero only via a justified ODE inequality,
and includes every delta>0 up to1/10; the known wall t=40 remains zero.

The remaining compact interval[2,399/10] is covered by adaptive exact
rational interval arithmetic in equator-certificate.mjs. Each arithmetic
operation uses outward-rounded BigInt endpoints at scale10^100. Sine and
cosine at an exact rational midpoint are enclosed by Taylor polynomials
of degree361 and360, widened by40^362/362! and the interval radius.
All decisions are integer inequalities. Initial j0,j1,y0,y1 use these
enclosures, and the exact spherical recurrence generates all orders<=38.
Each accepted interval has a strictly positive lower endpoint for S38.
The certificate must return complete=true, with no budget/depth failures,
before this step is accepted. No sampled value is sufficient.

If it succeeds, (1),(2) and the other endpoint argument imply
Im U(t,0)>0 for EVERY0<t<40. Every bounded open E containing0 and
compactly inside B_R has a first exit on a chosen ray perpendicular to d.
That boundary point has0<t<40 and mu=0, so cannot be a complex zero.
Thus no such complete inner wall can exist. Smoothness, embedded-ball
topology, star-shapedness and rotational symmetry are unnecessary for
this last exit argument; the task's class is included.

The conclusion would close ONLY this fixed actual spherical source.
It would not imply general CB/SC uniqueness. No verifier has been called;
the lead owns independent review, verification and final adjudication.
