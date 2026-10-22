# Exact PDE fields and residual polynomials for the six bands

Fix one c in{11,...,16}, h=1/2, J=9, Q=14, zeta=(kappa-c)/h, and the
actual source/coefficients of INPUT_c.json. Write p_s(zeta)=sum_j a_js zeta^j.
All sources are strictly inside the ORIGINAL K. Therefore

    u_c(y;kappa)=exp(i kappa y1)+sum_s p_s(zeta) Phi_kappa(y-z_s),
    Phi_kappa(z)=exp(i kappa |z|)/(4pi |z|)

is an exact exterior Helmholtz field, with the original incident coefficient1
and an outgoing scattered part. A frequency-dependent coefficient is constant
under spatial differentiation, so it introduces no PDE residual. No property
of the fitting matrix is required for this assertion.

At a spatial point put r_s=|y-z_s| and define

    B_(s,q)=Phi_c(y-z_s)*(i h r_s)^q/q!,
    I_q=exp(i c y1)*(i h y1)^q/q!,
    H_l=1_(0<=l<=Q)I_l+sum_(j+q=l,0<=j<=J,0<=q<=Q)sum_s a_js B_(s,q).

The polynomial H(zeta)=sum_(l=0)^23 H_l zeta^l approximates only the
boundary trace used for certification. The PDE field u_c is untruncated.
On a real chart,

    partial_u B_(s,q)=B_(s,q)[i c+(q-1)/r_s]
                         *[(y-z_s).y_u]/r_s,
    partial_u I_q=i c y1_u I_q+i h y1_u I_(q-1),  I_(-1)=0.

These follow by differentiating the exponential, amplitude1/r_s and the
power r_s^q. The v formulas are identical. They are precisely the real/
imaginary derivative graphs implemented by ev_c.py. In particular the
q=0 amplitude derivative and the incident I_(q-1) term are retained.

For t>=0,

    sum_(q>=Q+1)t^q/q! <= exp(t)t^(Q+1)/(Q+1)! = L_Q(t),

because (Q+1+m)!>=(Q+1)!m!. On real parameters |zeta|<=1, the source
coefficient modulus sum is at most A=sum_(j,s)|a_js|. Using r_s>D,
r_s<L, |y1|<R, |y_u|,|y_v|<.787 and4pi>12 gives

    |u_c-H| <= V=L_Q(hR)+A/(12D)L_Q(hL),
    |partial_u(u_c-H)|,|partial_v(u_c-H)| <=
      W=.787[c L_Q(hR)+h L_(Q-1)(hR)
            +A/(12D){(c+1/D)L_Q(hL)+h L_(Q-1)(hL)}].

The q factor produced by differentiating a power changes its omitted sum
to h L_(Q-1); the differentiated kernel amplitude contributes1/D. Thus W
bounds the derivative tail itself. No derivative of a value-error bound
or of a piecewise interpolant is substituted.

The positive series used for every exponential majorant is

    exp(t) <= sum_(j=0)^39 t^j/j! + [t^40/40!]/(1-t/41), 0<=t<2.

Every later term ratio is at most t/41. The strict rational domain check
and this exact Fraction value are in each analytic producer. All source
coefficient moduli are bounded by exact dyadic upper square roots, not
floating hypot or an empirical coefficient norm.

For the frequency variable the exact power-to-Chebyshev identity is

    zeta^l=sum_(m=0)^l C_lm T_m(zeta),
    C_lm=2^(1-l) binom(l,(l-m)/2) for m>0 of matching parity,
    C_l0=2^(-l) binom(l,l/2) for even l,

and all other entries are zero. It follows by expanding
((exp(i theta)+exp(-i theta))/2)^l and pairing conjugate powers. The entries
are nonnegative, sum to1 in each row, and are exactly representable dyadics
for l<=23. The evaluator checks these facts using Fractions. Thus the sum
of real/imaginary absolute transformed coefficients bounds |H(zeta)| at
every real |zeta|<=1; the same holds for either derivative polynomial.
Its evaluated nodal bound becomes rigorous after the separately paid
operation error from IEEE_c.json is added.

On a one-coordinate complex spatial slice, the geometric bounds in026 give
|y1|<.995, |r_s|<1.665, |Im r_s|<.105, |r_s|>Dc,
|y_u|,|y_v|<4 and |r_(s,u)|,|r_(s,v)|<B=4(D+.105)/Dc.
Because exp(c*.105)<6, summing all absolute finite power majorants gives

    M0 >=6 exp(h*.995)+A*6/(12Dc) exp(h*1.665),
    M1 >=24(c+h) exp(h*.995)
              +A*6/(12Dc)*B*(c+1/Dc+h) exp(h*1.665).

The q sum is bounded by the full exponential; q/|r_s| contributes h.
These suprema bound the residual polynomial and its separately
differentiated polynomials for EVERY real frequency parameter. The exact
ceilings, geometry and coefficient budget are recomputed per family.
Together with the completed spatial nodes and the interpolation proof,
these establish the continuous G,T used by the full physical transfer.
