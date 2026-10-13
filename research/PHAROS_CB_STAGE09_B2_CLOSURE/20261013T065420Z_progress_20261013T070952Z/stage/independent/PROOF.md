# Stage09 independent reconstruction

Work in progress. Candidate formulas are conjectures, not axioms. The proof is being reconstructed from the candidate geometry/PDE and the two expressly allowed accepted facts.

## 1. Permitted basis and physical jet

The only imported accepted facts are e134fee5ad2d6fa8 and
2c98210dc59fde04, with their full accepted proofs. Their old draft headings
inside the proof text are not treated as current status. The latter's
external predecessor edce6d1507222d53 was not opened; no extra assertion
from it is imported. Smooth one-sided jets and finite order are supplied
by the two permitted accepted statements themselves, with the finite-order
argument also given internally in each accepted proof.

Assume equal complete far fields for contradiction. The accepted basis
identifies the actual fields only in the unbounded common fluid E. The
positive local common-fluid quadrant at each exposed crossing lies in E;
limits give their equal full one-sided jets. Each jet satisfies the PDE
from its own fluid side and each full original wall substitution. No
Helmholtz continuation through material is asserted.

Every nonzero real constant projection of U1 has finite boundary order
at every original wall point. It is nonzero in its connected own exterior:
on the ray Rd its incident part is a nonzero sinusoid plus O(1/R).
Thus the real physical space has dimension two. If all transverse Taylor
sections of a projection vanished along the loop, their s derivatives
would vanish too, contrary to the accepted finite boundary order.

## 2. Direct conjugation in the candidate frame

Write rho=X^2+Y^2, u=xX+yY, h=1-u, Rrot=X partial_Y-Y partial_X,
and D=partial_s-tau Rrot. Let q=xi1 X+xi2 Y and r=eta1 X+eta2 Y.
The metric follows directly from Phi_s=hT+tau(Xe2-Ye1): its determinant
is h^2 and its inverse has g^ss=h^-2, g^sX=tau Y h^-2,
g^sY=-tau X h^-2. Consequently

    Delta=Delta_perp-(x partial_X+y partial_Y)/h+h^-1 D h^-1 D.

Put U=h^-1/2 V; zero trace on either actual wall is equivalent to V=0.
Since Dh=-q and Dq=r, direct differentiation gives

    h^1/2(Delta+k^2)h^-1/2
      =Delta_perp+k^2+h^-2(D^2+Kc/4)
        +2h^-3 qD+(1/2)h^-3 r+(5/4)h^-4 q^2.             (2.1)

In particular its degree-preserving, degree-one and degree-two pieces are

    L0=D^2+V0,
    L1=2uD^2+2qD+(Kc/2)u+r/2,
    L2=3u^2D^2+6uqD+(3Kc/4)u^2+(3/2)ur+(5/4)q^2.      (2.2)

This calculation uses the actual wall-adapted twist, not Frenet torsion.
For a first nonzero transverse degree n, denote V_(n+j) by P_j.
All lower states vanish, and the complete PDE rows needed here are

    Delta_perp P0=0, Delta_perp P1=0,
    Delta_perp P2=-L0 P0,
    Delta_perp P3=-L0 P1-L1 P0,
    Delta_perp P4=-L0 P2-L1 P1-L2 P0.                    (2.3)

Higher operator terms multiply zero lower states at these degrees.
This is a finite jet calculation; no infinite formal solution is assumed.

## 3. First two solved rows

Let H_j=Im(X+iY)^j and C_j=Re(X+iY)^j. The two axis traces of
harmonic P0 force n to be positive even and at least two, with P0=A H_n.
Direct substitution in both original graphs gives

    P1=-n A(a C_(n+1)+e H_(n+1)).

Set

    p=-(A''+(V0-n^2 tau^2)A)/(4(n+1)),
    q0=n(2tau A'+tau' A)/(4(n+1)).

Before imposing the second wall, P2=rho(p H_n+q0 C_n)+c2 C_(n+2)
+Bamp H_(n+2). The two wall values give respectively

    c2=n[(n+1)ae-b]A-q0,
    c2=n[(n+1)ae+f]A+q0.

Thus the first compatibility is exactly

    tau A'+[tau'/2+(n+1)(b+f)]A=0.                      (3.1)

Writing delta=b+f and v=(f-b)/2, the full second row is

    P2=rho(p H_n-(n delta A/2)C_n)
       +n[(n+1)ae+v]A C_(n+2)+Bamp H_(n+2).            (3.2)

Bamp is an unrestricted smooth periodic next amplitude at this stage.
It must be retained in P3 and the next compatibility; it is not zero
and is not assumed to satisfy a homogeneous equation.
