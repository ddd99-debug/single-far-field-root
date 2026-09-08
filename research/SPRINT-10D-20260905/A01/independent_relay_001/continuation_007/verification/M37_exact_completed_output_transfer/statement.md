# Exact output-transfer theorem and reflected-ray countertest

Let 0<a<b, xi=a/b, D=b^2-a^2, and let y_l,j_l,h_l=j_l+i y_l
be the spherical Neumann, regular Bessel, and outgoing Hankel functions.
Choose l_0 sufficiently large, set nu_l=y_l(b)/y_l(a) for l>=l_0,
and choose any fixed finite real values below l_0. The ratios are
well-defined and positive at every sufficiently large index.

Put C_n=C_n^(3/2)=P_(n+1)'. For an entire function f of exponential
type with derivative-Legendre expansion f=sum f_n^G C_n, define
V f=sum nu_(n+1) f_n^G C_n. The series for V f is entire.

1. The exact jointly entire carrier kernel is

       E_nu(w,t)=sum_(n>=0) nu_(n+1) w^n/[2^n(3/2)_n]
                            0F1(n+5/2;w^2/4) C_n(t).

   It equals V(exp(wt)). If f(t)=sum a_m t^m and
   B_f(w)=sum m!a_m/w^(m+1), then for every positively oriented
   circle outside this Laurent series' convergence radius,

       V f(t)=(2 pi i)^-1 integral B_f(w)E_nu(w,t)dw.

   This acts on the completed function f, including a completed
   product, without transferring its separate factors.

2. For each fixed z>0, as T tends to positive infinity,

       (V exp(-izt))(iT)=xi^2 exp(z xi T)
                      [1+c_1/T+c_2/T^2+O(T^-3)],
       c_1=(1-xi^2)(b^2-z^2)/(4z xi),
       c_2=c_1^2/2+[D+3z^2(1-xi^2)]/(8z^2 xi^2).

   In particular, z=b gives c_1=0 and
   c_2=(1-xi^2)/(2xi^2)>0. Constants need not be uniform in
   z,a,b or in the finitely prescribed values. Conjugation gives
   the corresponding growing-ray formula for exp(+izt) at -iT,
   without a claim about its decaying ray iT.

3. Let gamma>0 and let epsilon_l be a complex sequence with
   epsilon_l=O(1/l). Define the entire function

       R(t)=i gamma sum_(l>=2) (-i)^l b^(3l)(1+epsilon_l)
                  P_l''(t)/[(2l-3)!!(2l-1)!!(2l+1)!!].

   For every fixed z>0, the denominator below is eventually
   nonzero and

       (V[exp(-izt)R(t)])(iT)
          /[xi^2 exp(z xi T)R(i xi T)] ->1.

   Consequently

       log |V[exp(-izt)R(t)](iT)|
        =z xi T+(3b/4^(1/3))xi^(1/3)T^(1/3)+o(T^(1/3)).

   The actual radiation remainder R_rad of the complete M33/M35
   first-order construction has exactly these coefficient
   hypotheses. This identifies an application, not a premise that
   R_rad is an uncanceled term in the completed second-order defect.

4. For the special low-mode convention nu_l=Re[h_l(b)/h_l(a)]
   below l_0, two sufficiently large choices of l_0 differing by
   one yield transforms whose difference on exp(+iat) is a
   nonzero polynomial in t. Thus the common infinite Neumann
   tail cannot imply for every such convention the relative law

       (V exp(+iat))(iT) ~ xi^2 exp(-a xi T).

   This is a countertest of a decaying-ray inference, without an
   assertion identifying the full asymptotic of either transform
   on that ray.

All conclusions above have complete proofs in EXACT_OUTPUT_TRANSFER.md.
The auxiliary exact-arithmetic program checks finite algebra identities
only; the text supplies the all-index, all-tail, and limiting arguments.
No conclusion is made about noncancellation or excessive growth of actual
N or N_nu, a nonlinear physical family, an exact distinct obstacle pair,
or unrestricted fixed-plane uniqueness. Infinite/continuous scattering
fields remain within the original Goal, which is not resolved here.
