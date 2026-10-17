# Fixed-contact direction test (author research, not a T_QN counterexample)

Let P(y)=sum_j(y_j^4+y_j^2)-1. At A=0 choose the real orthonormal pair

nu=sqrt(2/3)*(1,-1/2,-1/2),  t=(0,1/sqrt(2),-1/sqrt(2)).

Writing omega=exp(2*pi*i/3), v=nu+i*t=sqrt(2/3)*(1,omega,omega^2).
Consequently sum v_j^2=0 and sum v_j^4=0, using 1+omega+omega^2=0.
The complete polynomial restriction is therefore

    P(A+zeta*(nu+i*t)) = -1 for every complex zeta.

There is no finite Q intersection in this tangent characteristic direction,
with any phase of zeta. The negative t direction has the same property by
complex conjugation. Thus two phases alone do not supply the missing root.

This is compatible with an ordinary strictly interior geometric test:
D_epsilon=B_epsilon(-epsilon*nu) has A=0 on its wall with outward normal
nu and is compactly contained in K whenever 0<epsilon<1/4. Indeed |y|
<=2epsilon<1/2 on its closure, so sum y_j^4+sum y_j^2<=|y|^4+|y|^2<1.
D_epsilon is a smooth CB ball with connected exterior. NO equal-data
assertion is made for this test, and no statement is made that this A is
the particular first contact selected by C144002 for a hypothetical pair.

The countercheck only prevents promoting the fixed-A equation
P(A+zeta*(nu+i*t))=0 into coverage of every tangent direction from strict
nesting or parameter count. To use full-Q families for the actual pair,
one must prove that its selected contacts avoid this loss, pay an alternate
contact, or control the missing characteristic direction by another input.
Nearby roots escaping to infinity do not provide uniform finite-germ or
microlocal bounds. No new excluded original competitor class is claimed.

This is an exact roots-of-unity calculation, not a numerical search.
