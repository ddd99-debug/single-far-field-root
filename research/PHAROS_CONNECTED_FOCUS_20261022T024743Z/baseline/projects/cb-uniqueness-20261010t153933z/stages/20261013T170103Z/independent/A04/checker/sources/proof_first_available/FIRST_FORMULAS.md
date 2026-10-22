# A04 first formulas: full periodic Green reflection

Execution backend: PHAROS. Status: AUTHOR_UNVERIFIED. No submission is
authorized. This is an internal step of the continuing geometric-rigidity
attack, not a claimed original-pair exclusion.

Use the full hypotheses and full scalar prescription of accepted fact
49bf9327e2f93d1d. Put F(n)=integral_0^L (w^2/tau) E_n(0)/n, so
F(n)=J7+B_n^(2). Every coefficient of the original walls and all forced
derivatives in that prescription are retained.

For positive even n put m=-n-6. The negative parameter is a formal Laurent
test only. The same rational coefficients define the two full columns
through relative degree 5. They obey every lower PDE/wall equation;
the degree+2 sine is the FULL h_j Z_j(C), while the degree+4 sine is the
chosen zero representative. D0 makes both finite columns periodic,
including at m. All denominators m+1,...,m+5 are nonzero.

For the two columns A and B, leading terms h_n R^n sin(n theta) and
h_m R^m sin(m theta), define their next lower-wall residuals S_n,i and
S_m,i and full next bulk sources G_n and G_m. The raw residuals are

 R_n=Pi_(n+6) G_n+(n+6)(S_n,1-sigma_m S_n,2)
     =(n+6)h_n E_n,
 R_m=Pi_(m+6) G_m+(m+6)(S_m,1-sigma_n S_m,2)
     =(m+6)h_m E_m,

where sigma_j=(-1)^(j/2), sigma_m=-sigma_n, and Pi_r denotes integration
against sin(r theta) on the full quadrant.

For D=partial_s-tau J_rot, v=(1,tau Y,-tau X), h=1-xX-yY, the exact
gauged operator L has real multiplication potential and

 B L A-A L B=div{B grad_perp A-A grad_perp B
                  +v h^(-2)(B D A-A D B)}.

The transverse gradient has zero s component. Integrate over the actual
moving quadrant sector and the whole periodic s circle; take the radial
Laurent residue. The radial derivative has zero residue and the full
s derivative integrates to zero. Leading OUTWARD-fluid derivatives are

 wall1: -n h_n R^(n-1), -m h_m R^(m-1),
 wall2: n sigma_n h_n R^(n-1), m sigma_m h_m R^(m-1).

Consequently the lateral residue is

 m h_m(S_n,1-sigma_m S_n,2)
  -n h_n(S_m,1-sigma_n S_m,2).

The volume residue is h_m Pi_(n+6)G_n-h_n Pi_(m+6)G_m.
Their equality gives integral(h_m R_n-h_n R_m)=0. Since

 h_n h_m=|tau(0)|/|tau| exp(4psi)=tau(0) w^2/tau,

this is nm tau(0)[F(m)-F(n)]=0. Thus the proposed FULL rational identity
is F(n)=F(-n-6), with no surviving lower-state correction on D0.

The residue argument includes all higher geometry: the first nonzero
wall residual is of degree n+6, so extra transverse normal/measure terms
raise degree; the D conormal terms raise degree by two relative to the
leading transverse derivative. Moving angular endpoints likewise cannot
change the degree -1 volume coefficient. No coefficient is discarded
before identifying the first nonzero residual.

The accepted rational denominator and degree bound then imply, with
lambda=(n+3)^2, that

 F(n)=A4 lambda^2+A2 lambda+A0+Aminus/(lambda-4).

This form is only a starting constraint. The actual task is to determine
its full highest coefficients modulo PERIODIC total derivatives and test
their geometric sign under P identically zero. No sign, nonvanishing,
rigidity, or dimension reduction has yet been established here.
