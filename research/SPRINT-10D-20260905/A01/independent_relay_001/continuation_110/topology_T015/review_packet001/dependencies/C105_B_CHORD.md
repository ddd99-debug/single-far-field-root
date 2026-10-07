# Whole-inverse chord factorization and a small differentiated source tail

AUTHOR_RESEARCH. This sharpens the unsuccessful crude bound in COMPLETE_SEED_AND_DERIVATIVE.md. It does not prove a simple root. No old solve is replayed and no new finite linear solve or parameter sweep is used.

## Exact interpolation of the actual infinite solutions

Use the complete fixed-denominator high operator T(u)=D(.085)^(-1)P_high A(u), low row matrix L(u)=P12 A(u), and affine forcing V_j(u)=D(.085)^(-1)P_high r_j(u). Put m=.085, h=.005, x=u-m. Write

    T=T0+xT1+x^2T2, L=L0+xL1+x^2L2.

Here T1=T'(m), T2=T''/2, and likewise for L. Let h_j^- and h_j^+ be the ACTUAL complete high solutions at .08 and .09. Define

    hmid_j=(h_j^-+h_j^+)/2,
    hslope_j=(h_j^+-h_j^-)/.01,
    hbar_j(x)=hmid_j+x hslope_j,
    W_j=T1 hslope_j+T2 hbar_j.

Since T hbar_j-V_j is cubic and vanishes at both endpoints, direct polynomial multiplication gives

    T hbar_j-V_j=(x^2-h^2)W_j,
    h_j(u)-hbar_j=(h^2-x^2)T(u)^(-1)W_j.             (1)

One can check coefficients: the constant residual coefficient equals minus h^2 times its quadratic coefficient; its linear coefficient equals minus h^2 times its cubic coefficient. These identities use the true endpoint high equations, not approximate residuals.

Let Cbar be the affine interpolant of the ACTUAL old endpoint compatibility matrices. Then

    C-Cbar=(h^2-x^2)K,
    K_j=L T^(-1)W_j-L1 hslope_j-L2 hbar_j.           (2)

All inverse-to-low feedback is present in (2). It is not a head inverse or a diagonal residual estimate. Its derivative can be evaluated without replacing the actual forcing by a norm envelope:

    Y_j=T^(-1)W_j,
    K_j'=L'Y_j+L T^(-1)(T2 hslope_j-T'Y_j)-L2 hslope_j. (3)

This is a scan-free analytic target using the original actual endpoint solves. It still requires their coefficientwise content and the signed full adjoint/low-row response. Those vectors and the old rational preconditioner are local variables in the preserved old source and are NOT serialized in its JSON/stdout mathematical output. The staged C095 corrected-proof source contains the same output, not additional derivative values. Nothing here invents those missing values or reruns the old solve.

## Suppress the actual differentiated tail before bounding the source

Let H=max_(j=0,1; +/-)||h_j^+/-||_infinity, finite under the old complete inverse. Let Htail be the corresponding supremum over coefficients n>=32. The old complete tail equation gives

    Htail <= [G35+20 rho32 H]/.96,                   (4)

since G_(n+1)/G_n=70/(2n+1), so the maximum of G_n on n>=32 is G35. This large number is not treated as a sharp source bound.

In rows n>=35, every input index of T1 or T2 is at least32. The differentiated bounds proved in COMPLETE_SEED_AND_DERIVATIVE.md give

    sum_c |(T1)_nc|<64 rho_n,
    sum_c |(T2)_nc|<150 rho_n.

Moreover ||hslope||_(n>=32)<=200Htail and ||hbar||_(n>=32)<=Htail for real u in I. Therefore

    ||P_(n>=35) W_j||_infinity
        <=12950 rho35 [G35+20 rho32 H]/.96 =:eta,
    ||P_(n>=35) W_j'||_infinity
        <=30000 rho35 [G35+20 rho32 H]/.96 =:eta1.    (5)

Small EXACT factorial/rational arithmetic, preserved in sharp_tail_algebra.js and SHARP_TAIL_ALGEBRA.json, gives

    eta <10^(-15)+10^(-67) H,
    eta1<10^(-15)+10^(-67) H.                       (6)

The reason (6) is small is the rho35 factor on the differentiated operator BEFORE G35 is used. We do not infer a sharp small bound on h itself from G35. H has not been silently assigned a numerical value. If a fully numeric error bound is needed, the remaining coefficient10^(-67)H must also be bounded, for example by the old finite forcing and inverse estimates.

## Actual low-row and resolvent bounds

Only E0,...,E5 occur in L,L',L'': although M ei M can reach input degree8, its intermediate ei degree is at most5 in rows1,2. Write H_l(r)=(-i)^(l+1)e^(ir)S_l(r)/r. Exact polynomial multiplication through l=5 gives |S_l(r)|^2, in powers z=1/r,

    1;
    1+z^2;
    1+3z^2+9z^4;
    1+6z^2+45z^4+225z^6;
    1+10z^2+135z^4+1575z^6+11025z^8;
    1+15z^2+315z^4+6300z^6+99225z^8+893025z^10.

Their positive coefficients show |E_l|<=a/b<.101 for these six degrees. M has at most four entries per row, each at most one; M ei M has at most16 products. The actual I, v, alpha and beta bounds therefore imply, in the maximum absolute low-row-sum norm,

    ||L|| < .101[.21+4(.1+.09)(.21+9)+16(.09^2+.1^2)9]
           =123927/125000<1,
    ||L'||<.101[4(.21+9)+32(.09)9]=158469/25000<7,
    ||L''||<.101*32*9=3636/125<30.                  (7)

The exact complete polynomial comparison Kpre=I-P T in section5 of COMPLETE_SEED_AND_DERIVATIVE gives ||Kpre||<.289 and ||Kpre'||<289 on I. Hence

    ||T^-1||<8,
    ||T^-1 T'|| <=289/(1-.289)=289000/711<407,
    ||(T^-1)'||<3256.                             (8)

The last two estimates do NOT require an unknown bound on P^-1: T^-1 T'=-(I-Kpre)^-1 Kpre'.

Split W=Whead+Wtail at row35, and define Ktail=L T^-1 Wtail. The complete inverse is used even on this tail source; all return to the low rows is retained. Equations5,7,8 imply

    ||Ktail||<8eta,
    ||Ktail'||<3312eta+8eta1.                     (9)

Thus the differentiated source tail in this chord representation is explicitly controlled. The unresolved term is the signed finite-source expression

    Khead=L T^-1 P_(n<35)W-L1 hslope-L2 hbar,     (10)

still with the INFINITE T^-1. Whead depends on actual endpoint coefficients through index43 because the bandwidth is n-3,...,n+9. Formula10 does not assert that the remaining operator is finite or that backward feedback vanishes.

## Exact sign inequality still needed

For K with its two columns K0,K1, put

    G=det(K0,Cbar1)+det(Cbar0,K1), D=det(K0,K1), r=h^2-x^2.

Then the exact determinant identity and its derivative are

    F=det Cbar+rG+r^2 D,
    F'=(det Cbar)'-2xG+rG'-4xrD+r^2D'.             (11)

The old full endpoint data give (det Cbar)'<-7,000,000 throughout I. Therefore it would suffice to prove

    sup_I |-2xG+rG'-4xrD+r^2D'|<7,000,000.         (12)

A stronger unsigned sufficient inequality is

    .01 sup|G|+.000025 sup|G'|
       +.0000005 sup|D|+.000000000625 sup|D'|<7,000,000. (13)

The constants in (13) are coarse bounds |2x|<=.01, r<=h^2, |4xr|<=4h^3, r^2<=h^4. Signed (12) is preferable. Neither (12) nor (13) has been proved; (9) only controls their differentiated-source tail contribution. The low signed feedback in (10) remains the first nonautomatic calculation.

## Root's rational phase reduction independently checked

Read in full: data/c018_topology/T010.refs/ROOT_SEED_RATIONAL_PHASE_REDUCTION_003.md. The Hankel polynomial identity gives E_l=(a/b)S_l(b)/S_l(a) because exp(i(b-a))=1. Multiplying the real sine/cosine radial forms at a,b cancels their common angle and gives the stated rational phi_l(b). Finally

    exp(ia)f_l=(2l+1)(-1)^(l+1)a phi_l(b)/S_l(a).

The sign follows from i^(l+1)/(-i)^(l+1)=(-1)^(l+1); for l=1 it is positive. Real linearity of the WHOLE inverse gives Cstar=C R_a with R_a=[[cos a,sin a],[-sin a,cos a]], det R_a=1. R_a is u-independent, so F and every u derivative are unchanged. In formulas1-11 the endpoint solutions, Cbar and K acquire the same right factor, and the determinant identities are invariant. This can simplify a coefficient-specific exact calculation; it supplies no sign for12 by itself and changes no physical plane.

## Outcome and next mathematical input

No actual simple root is claimed. What the sharper attack establishes is an exact source-specific chord equation, explicit suppression of its differentiated infinite source tail, and small complete low-row bounds. A sharper analytic calculation on the true finite-source feedback10 could settle the root without a sweep, but its signed pairing is not in the old endpoint outputs. Replacing10 by the old global inverse norm returns to the demonstrably inadequate max-entry method. No new large certificate has been run.
