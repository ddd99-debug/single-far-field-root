# Nonlinear interval magnitude: complete enclosure derivation

Terminal verdict: CERTIFIED_NUMERIC.

This complete enclosure proof uses the corrected v2 first-order interval source and JSON. The v1 inputs and nonlinear outputs are preserved in nonlinear_v1 and superseded by the actual successful run NONLINEAR_INTERVAL_ATTEMPT4.log. RH_MODE=RETHLAS_ONLY; backend identity UNVERIFIED. No verifier call.

## Statement to certify and hypotheses

Set k=1, q_t=q0+t(p-q0), q0=j1(r)s exp(i phi), and p=exp(i r mu). Let a,b be the first two j1 roots. Let W=-q0+A+B exp(2i phi) be the exact first-order representative from the parent range certificate. At the walls A=f_R=s²g_R and B=conjugate(f_R).

Assume a C2 physical zero-wall continuation with

U_t=q0+tW+(t²/2)V+o(t²),
r_a(t,omega)=a+t rho_a(omega)+(t²/2)eta_a(omega)+o(t²),

where rho_a,eta_a are real smooth. V has zero incident part and is outgoing. Let x_l be the real coefficient of P_l^1 in V's m=1 inner trace. The certified quantitative conclusion is x_20>7e14 and ||eta_a||_infinity>7e13. These are finite magnitude bounds; they do not exclude a smooth second derivative.

The conclusions are unchanged by any real radial homogeneous first-order selfmode. Applying them to all possible first-order representatives requires the parent's separate complete homogeneous-kernel classification.

## Input and arithmetic boundary

The parent first-order source, JSON, and complete first-order proof are copied into nonlinear_sources. SHA256 hashes are recorded in the output. The code imports only the definition/root prefix of the owned source; it neither reruns nor overwrites the copied input certificate.

The input has exact interval enclosures for H_2,...,H_65 and the uniform bound |H_l|_1<=T w_l for l>=66, w_l=16^l/l!, with T approximately 1e-12. These are whole-sequence enclosures, not finite zero-tail approximations. The first-order fields satisfy the complete range relation and retain the coefficient-one plane.

Every arithmetic operation in the nonlinear calculation is an interval operation in R/C with outward Decimal rounding at 110 digits. No composite expression is certified merely by running its final result in an upward context. Polynomial integrals are evaluated termwise using exactly zero for odd powers and 2/(n+1) for even powers; all rational factors are interval enclosed.

## Exact retained fields

Put G_l=H_l-H_(l+2) for l>=2 and G_0=G_1=0. The gauge values H_0=H_2,H_1=H_3 give

f_l=conjugate[-l(l-1)(H_l-H_(l+2))+2(2l+1)H_(l+2)].

Retain l=0,...,63, using all needed H enclosures through H_65. At R=a,b,

g_R=sum_(l>=2) conjugate[G_l h_l(R)/h_l(a)] P_l'',
A'_R=sum_(l>=0)[a_l j_l'(R)+(f_l-a_l j_l(a))h_l'(R)/h_l(a)]P_l,
B'_R=s² sum_(l>=2)G_l h_l'(R)/h_l(a)P_l'',

where a_l=(2l+1)i^l. The exact full outer range relation justifies g_b=conjugate(B_b)/s²; the computation does not impose equality on arbitrary truncated traces.

Use h_l'=l h_l/R-h_(l+1), the analogous j identity, and gamma_R=j1'(R)=j0(R). These are the same spherical-Bessel conventions as the input proof.

## All-order omitted tails

Set K=64. Increase T to include the certified |H_64|_1/w_64 and |H_65|_1/w_65 if needed. Then for l>=K,

|G_l|_1<=2T w_l,
|f_l|_1<=4l²T w_l.

These follow from w_(l+2)<=w_l and the exact coefficient identities.

On real mu in [-1,1],

|P_l|<=1, |P_l'|<=l(l+1)/2,
|P_l''|<=d_l=(l-1)l(l+1)(l+2)/8<=l^4.

The first inequality follows from the elementary integral representation with integrand (mu+i sqrt(1-mu²)cos(theta))^l. The positive-coefficient derivative expansion P_l'=sum_(j<l,opposite parity)(2j+1)P_j and its derivative give the next two bounds by evaluation at 1.

For l>=64 the parent analytic tail proof gives

eta(2l-1)!!R^(-l-1)<=-y_l(R)<=U(2l-1)!!R^(-l-1),
0<j_l(R)/[-y_l(R)]<1,

where eta=99/100, U=8/5, and 0<R<=8. With 4<a<=R<=b<8 this implies

|h_l(R)/h_l(a)|_1<7,
|h_l'(R)/h_l(a)|_1
 <=(4U/eta)(a/R)^(l+1)(3l+1)/R<=5l.

At R=a the first ratio is exactly one. The derivative estimate follows from the l,l+1 recurrence; its last inequality uses 160(3l+1)<495l for l>=64.

The exact plane tails obey

j_l(R)<=4^l/l!,
|j_l'(R)|<=l4^l/l!.

Hence the combined omitted incident derivative and its outgoing subtraction in A' are bounded by 18 sum_(l>=K) l²4^l/l!.

The ratios of l^p w_l, p<=5, are at most

[16/(K+1)] [(K+1)/K]^5 <1/3.

The ratio of l²4^l/l! is also below 1/3. The script checks these statements with exact fractions and then sums complete geometric majorants. Consequently valid sup-norm bounds are

epsilon_g(a)=3T w_K K^4,
epsilon_g(b)=7epsilon_g(a),
epsilon_B=15T w_K K^5,
epsilon_A=30T w_K K^3+27K²4^K/K!.

These include every omitted mode and the entire plane. No terminal truncation assumption remains.

## Exact nonlinear enclosure and self rows

Let n_g,n_A,n_B bound the retained sup norms by summing coefficient L1 norms against 1 or d_l. Set

e_R=(2/gamma_R)[conjugate(g_R)A'_R+g_RB'_R],
h_R=s Im(e_R).

The nonlinear remainder is bounded by

epsilon_e=(2/|gamma_R|)[
 epsilon_g(n_A+n_B)+n_g(epsilon_A+epsilon_B)
 +epsilon_g(epsilon_A+epsilon_B)].

This includes the tail-times-tail product. The retained polynomial projection is enclosed by interval arithmetic:

h_R,l=-(2l+1)/[2l(l+1)] integral_-1^1 s²P_l' Im(e_R)dmu.

The projection norm is at most (2l+1)/2; the code safely uses the weaker (2l+1)epsilon_e. Thus each exact full h_R,l lies in the retained integral interval plus this symmetric remainder interval.

Finally,

I_l x_l=R_l=h_b,l-Re(t_l)h_a,l,
t_l=h_l(b)/h_l(a), I_l=Im(t_l).

Interval division is used only if I_l excludes zero. The actual v2 run passes the transparent assertions R_20 in (0.0018,0.002), x_20 in (7e14,7.3e14). More precisely the certified output implies

7.15026514982680e14 < x_20 < 7.15027648713523e14,
5.34764817061848e19 < x_24 < 5.34896896950108e19.

R_20 is enclosed between 0.0018819379485914326... and 0.0018819409325522368..., while I_20 is approximately 2.6319834427916518933e-18 with strict positive interval endpoints.

## Geometric acceleration consequence

The reduced second-order equation is

V-H=-gamma_a s exp(i phi)tau,
tau=eta_a-2rho_a²/a-2rho_a,
H=-2rho_a(A'_a+B'_a exp(2i phi)).

Write subscript 0 for azimuthal average. The real m=1 coefficient equation gives

(s eta_0)_l=(Re H_1,l-x_l)/gamma_a
 +(2/a)(s(rho_a²)_0)_l+2(s rho_0)_l.

For the selected first variation rho_0=0 and
(rho_a²)_0=2s²|g_a|²/gamma_a².

For any real smooth q(mu), |(s q)_l|<=(2l+1)||q||_infinity. If G,A,B are the full sup bounds on g_a,A'_a,B'_a, set

M_H=(2/|gamma_a|)G(A+B),
Hcap=41M_H,
Qcap=(4/a)41G²/|gamma_a|².

Then

|(s eta_0)_20| >= [x_20_lower-Hcap]/|gamma_a|-Qcap,

and ||eta_a||_infinity is at least this quantity divided by 41. The actual v2 calculation produces a lower bound above 8.011e13; the final safe claim is 7e13. For the original fixed k, with the same incidence parameter t, the physical geometric acceleration bound is 7e13/k.

Adding a real radial homogeneous first-order selfmode changes rho by a constant. Its linear cross terms in H occupy m=0,2; its quadratic self term is m=1 with degree 1. The added terms in (rho²)_0 and rho_0 are constant, so multiplication by s again contributes only degree 1. Thus degree 20 is unchanged. This argument retains that homogeneous freedom rather than silently setting it to zero.

## Limits and reproducibility

Run the installed interpreter on NONLINEAR_INTERVAL_CERT.py. All inputs are owned copies. The long Windows paths use an extended absolute prefix.

The first run failed on long-path lookup and its rejected source is retained. Two corrected v1 runs exited 0, with field-only and geometric outputs and raw logs retained. The parent then identified an input-certificate outward-rounding defect in a composite expression for the tiny core-correction bound. The old inputs and output are preserved in nonlinear_v1. The corrected v2 input was inspected, copied, and actually rerun through the nonlinear calculation, exiting 0 with every assertion passing. NONLINEAR_INTERVAL_ATTEMPT4.log is the final actual raw stdout; NONLINEAR_INTERVAL_OUTPUT.json is the final structured output. The source and JSON input SHA256 hashes are respectively 7a6041c5df57e562d94d496152a218830b49e718c15b20c0d3c218ac046364bc and 91976aaa0a6d21327488226f586e3d867d52f774ce8ba65a414dc849e302a046. Every new composite enclosure in the nonlinear code uses full R interval arithmetic. No precision, truncation index, package, or runtime change was necessary.

The first missing arrow for nonexistence remains an exact infinite-sequence failure of rapid decay. A finite forced magnitude does not supply it. No original theorem, original counterpair, or nonlinear continuation is claimed.

