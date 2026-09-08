# Localized actual output transfer: exact statement

Fix the actual M33 first-order plane construction with k=1, d=e_z, the
first two positive j_1 zeros a<b, xi=a/b and the exact M35 real output
convention nu_l=y_l(b)/y_l(a) at all sufficiently large l. The finitely
many lower real values remain fixed. Let V(P_l')=nu_l P_l'. All conclusions
below concern these fixed data; no physical first-order load is replaced
with freely chosen finite data.

1. For R>0 and every fixed 0<delta<1, the normalized spherical Neumann
   coefficients obey, at every integer l>=0,

       -R^(l+1)y_l(R)/(2l-1)!!
          =1+integral_delta^1 f_R(x)x^l dx+e_(R,l),
       |e_(R,l)|<=C_(R,delta)delta^l,
       f_R(x)=R I_1(R sqrt((1-x)/x))/(2x sqrt(1-x)).

   This is a localized moment formula. No full finite-measure moment
   representation down to x=0 is asserted.

2. Put rho_R(y)=e^-y f_R(e^-y), with its analytic value at zero, and let
   the entire real-on-real function m solve the additive Volterra equation

       m+rho_a*m=rho_b-rho_a.

   For every finite L>0 there is a constant C_L such that

       nu_l=xi^(l+1)[1+integral_0^L m(y)e^(-ly)dy]+r_(L,l),
       |r_(L,l)|<=C_L(xi e^-L)^l.

   This includes the unchanged finite output convention. The exact
   first density values are

       m(0)=(b^2-a^2)/4,
       m'(0)=(b^2-a^2)/8+(b^2-a^2)^2/32.

3. For a completed entire function of exponential type
   f=sum_(n>=0) f_n^G C_n^(3/2), C_n^(3/2)=P_(n+1)', define

       S_s f=sum_(n>=0)s^(n+2)f_n^G C_n^(3/2),
       J_f(z)=sum_(n>=0)(3)_n f_n^G z^n/n!.

   J_f is entire. For all complex t and either square-root choice,

       S_s f(t)=(2s^2/pi)integral_-1^1 sqrt(1-u^2)
                           J_f(s[t+u sqrt(t^2-1)])du.

   The result is independent of that choice and entire in t. Exactly,

       V f=S_xi f+integral_0^L e^y m(y)S_(xi e^-y)f dy+R_L f,
       (R_L f)_l=r_(L,l)f_l.

   For each epsilon>0, L can be chosen so that
   |R_L f(t)|<=C_epsilon exp(epsilon |t|) globally. Constants need not
   be uniform in L or epsilon. Every product is completed before either
   J_f or V is formed.

4. Use the complete actual M40 definitions

       E_R=K_R-K_R^0,
       H_R=P_R-(1-t^2)L_R#,
       H_R^0=P_R^0-(1-t^2)(L_R^0)#,
       h_R=H_R-H_R^0,
       X_R^0=K_R^0H_R^0, X_R^1=E_RH_R^0,
       X_R^2=K_R^0h_R, X_R^3=E_Rh_R,
       A=(X_a^0+X_a^1+X_a^2)/kappa_a,
       B=(X_b^0+X_b^1+X_b^2)/kappa_b.

   Here K,L,P are the complete physical first-order functions, including
   their plane residual, and the superscript zero denotes the exact M35
   standing comparison. With f#(t)=conj(f(conj(t))), Pi removing the
   l=1 constant, and N=Pi(Tq_a-q_b), q_R=-Im_#(K_RH_R)/kappa_R,
   the actual identity for every epsilon>0 is

       N=-Im_#Pi{S_xi A+integral_0^L e^y m(y)S_(xi e^-y)A dy-B}
                                                    +R_3+r_epsilon.

   R_3 is the explicit E_3 remainder from M40,
   -Im_#Pi[V X_a^3/kappa_a-X_b^3/kappa_b]+Pi(T-V)q_a.
   The real-entire error satisfies
   |r_epsilon(t)|<=C_epsilon exp(epsilon|t|). For Ev N one uses exactly
   the four mixed completed products
   Ev[(X_a^1+X_a^2)/kappa_a], Ev[(X_b^1+X_b^2)/kappa_b] and Ev R_3.
   This is a global exact representation and therefore valid on each
   sector. The error is not claimed E_2 solely because epsilon is arbitrary.

5. For the same actual V, there is no representation

       V(exp(-ibt))=exp(-iat)F+exp(iat)G+Z_0

   in which F,G are entire with a common growth bound of order strictly
   below 1/2 and Z_0 is E_2. This follows from the complete M37 expansion
   xi^2 exp(aT)[1+(1-xi^2)/(2xi^2 T^2)+O(T^-3)] on iT and the proved
   fact that an entire function of order below 1/2 bounded on one ray
   is constant. It disproves closure of that strict amplitude class,
   not a noncancellation statement for actual N.

All five results are proved in LOCALIZED_ACTUAL_OUTPUT_REPRESENTATION.md.
The actual first-order and channel identities use the complete specified
M33/M35/M34/M37/M40 mathematical texts, not their verifier verdicts.

The final asymptotic of the actual completed generators J_A,J_(A#), and
their two-radius contrast with B,B#, is not established here. There is
no actual N nonrange theorem, nonlinear physical continuation, distinct
same-data obstacle pair or unrestricted fixed-plane uniqueness claim.
