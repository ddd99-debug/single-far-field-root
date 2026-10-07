# Direct full-operator check of the same collar compatibility

AUTHOR supplementary proof of the SAME full-circle statement in 009. This does not claim a new recurrence method or any additional geometry scope. It explicitly connects the all-mode calculation to the already-existing C075 every-resonance framework and checks tangential terms without a uniform Fourier inverse. Keep every physical and exposure hypothesis of 009.

Let x=a-1,y=b-1, K=kappa^2>0, and let D_phi=partial_phi. The exact transformed full operator in 009 is

    Delta_(x,y)+A(x,y)D_phi^2+Q(x,y),
    A=(1+x)^-2+(1+y)^-2,
    Q=A/4+16K/[((1+x)^2+(1+y)^2)^3].

Its homogeneous potential/operator coefficients through degree two are obtained by exact differentiation:

    T0=2D_phi^2+1/2+2K,
    T1=(-2D_phi^2-1/2-6K)(x+y),
    T2=(3D_phi^2+3/4+9K)(x^2+y^2)+24K xy.                (1)

Indeed A_xy=0, Q_x=Q_y=-1/2-6K, Q_xx=Q_yy=3/2+18K and Q_xy=24K at the corner. These coefficients retain all tangential derivatives of the ACTUAL field; they are not evaluated on a freely chosen Fourier mode.

Write P_j(phi,x,y) for the homogeneous transverse Taylor coefficients of the genuine common field W. They are smooth periodic functions of phi with polynomial values. Some P_j is not identically zero on the circle. Otherwise every such coefficient and every tangential derivative would vanish everywhere, contradicting the true full-field finite boundary order. Choose the least such n. All lower coefficient functions, and hence all their phi derivatives, are identically zero. The first equation and both face zeros give

    P_n=A_n(phi) H_n(x,y),
    H_n=r^n sin(n theta),   n even>=2,

where A_n is not identically zero. No claim of pointwise nonvanishing or a uniform finite order in phi is made.

Since the operator has no normal first derivatives, P_(n+1) is harmonic and zero on both axes, and its odd degree forces it to vanish. The following two equations are exactly

    Delta P_(n+2)=-T0 P_n,
    Delta P_(n+3)=-T1 P_n.

The latter forcing is retained; it is not asserted zero. The first equation has the full solution

    P_(n+2)=-r^2 [T0 A_n] H_n/[4(n+1)]
              +B_(n+2)(phi) H_(n+2),                 (2)

because both traces vanish. Here T0 acts on the amplitude, with constant coefficients in phi. At the next resonant degree,

    Delta P_(n+4)=-T0 P_(n+2)-T1 P_(n+1)-T2 P_n
                =-T0 P_(n+2)-T2 P_n.                (3)

The T1 term is zero solely because P_(n+1)=0. There is no P_(n+3) contribution to (3), since no normal first-order operator remains.

Project (3), at each phi, against sin((n+4)theta) on the normal quadrant. The zero face data of P_(n+4) make the angular Green boundary term zero. By (2), T0 P_(n+2) has only normal angular frequencies n,n+2, even though its amplitudes may contain up to four phi derivatives. Their projections vanish. The separated x^2+y^2 term of T2 similarly has only normal angular frequency n; its full D_phi^2 contribution vanishes in the projection for that reason. The ONLY remaining term is

    0=-24K A_n(phi) I_n,
    I_n=-n(n+4)/[12(n+1)(n+3)] !=0.

Thus A_n vanishes identically, contradicting its definition. This is a second derivation of the SAME full-field incompatibility, preserving all tangential derivatives rather than solving modewise inverses. It proves directly that the first automatic resonance is followed by a nonzero actual higher compatibility obstruction, precisely the kind of obligation already encoded in C075.

This crosscheck neither invokes the historical tau=s ninth-jet example nor pretends the old all-resonance machinery is new. The currently claimed physical scope remains the fully exposed collar of 009. Its original proof through every Fourier mode and every true smooth seam jet remains preserved; this file supplies an additional complete check of its most dangerous lower-term bookkeeping.
