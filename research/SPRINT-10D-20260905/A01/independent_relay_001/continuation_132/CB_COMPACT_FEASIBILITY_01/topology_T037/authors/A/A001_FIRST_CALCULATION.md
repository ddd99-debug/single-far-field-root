# A001 — actual sphere anchor and exact real tangent

AUTHOR calculation, J037/v1; RH_MODE=RETHLAS_ONLY, HISTORY_AWARE to the twelve specified T037 inputs. This is neither a final nonauthor review nor a matching construction. Requested model gpt-6-astra / ultra; backend UNKNOWN. No service, memory, Goal, Git or descendant request was made.

Put x=kr and A_l=k F_l/(4 pi); wall coefficients below are real dimensionless radial displacements f=k h. The full own-exterior solution is
U=sum_l (2l+1)i^l [j_l(kR)-j_l(x)h_l^(1)(kR)/h_l^(1)(x)]P_l(d.theta).
From h_l^(1)(z)~(-i)^(l+1)e^(iz)/z, A_l=i(2l+1)j_l(x)/h_l^(1)(x). In particular A_0=-e^(-ix)sin x. At a=n pi,b=(n+1)pi,

    A_0(a)-A_0(b)=0,
    A_1(a)-A_1(b)=3 pi/((a+i)(b+i)).

The signs in the supplied FF4 anchor are therefore correct. This pair is separated by pi/k but its complete degree-one residual is nonzero for every positive integer n.

The Wronskian j_l h_l'-j_l' h_l=i/x^2 gives the true material-normal derivative

    q_l/k=-(2l+1)i^(l+1)/(x^2 h_l^(1)(x)).

The shape derivative is the unique full outgoing field with wall trace -f q/k. Its A_L coefficient is

    D A_L[f]=-(-i)^(L+1) (f q/k)_L/h_L^(1)(x).

Define Q_j(x) by h_j^(1)(x)=(-i)^(j+1)(-1)^n Q_j(x)/x^(j+1) at x=n pi, and t_j=x^j/Q_j. Thus Q_0=1,Q_1=x+i,Q_2=x^2+3ix-3,Q_3=x^3+6ix^2-15x-15i. Exact Gaunt selection, with f=P_j, yields

    D A_0[P_j]=(-1)^(j+1)t_j,
    D A_1[P_j]=(-1)^j (3 t_1/(2j+1)) [j t_(j-1)+(j+1)t_(j+1)].

For j=0 the first summand is absent. The derivation uses the exact identities coefficient_0(P_j P_l)=delta_(jl)/(2j+1) and coefficient_1(P_j P_l)=0 except l=j-1,j+1, with values 3j/((2j-1)(2j+1)) and 3(j+1)/((2j+1)(2j+3)). Thus no PDE or incident-field truncation is involved. The derivative itself has all degrees. Rotation invariance about d and uniqueness give vanishing m!=0 for the entire actual response, including every nonlinear deformation in the axial class.

First open arrow: the four real low-output equations must be solved by real wall coefficients within a independently paid nonlinear inverse radius and fixed positive two-wall separation. The displayed residual and tangent alone do not supply that radius.
