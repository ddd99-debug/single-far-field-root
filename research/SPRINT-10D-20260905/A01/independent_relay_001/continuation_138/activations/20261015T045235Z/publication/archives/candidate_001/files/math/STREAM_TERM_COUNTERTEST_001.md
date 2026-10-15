# Exact sign failure of an individual adjacent-degree stream term

Status: AUTHOR_RESEARCH; this is not a counterexample to the full stream-sign conjecture or T_sph.

## Exact formulas

Let delta=A-t, S=sin(delta), C=cos(delta). Directly from j_0,y_0,j_1,y_1,

    R_0=S/(At),
    R_1=[(1+At)S-delta C]/(A^2 t^2).

Differentiation gives

    W_01=R_0 R_1'-R_1 R_0'
         =[A sin(delta)cos(delta)-sin(delta)^2-t delta]/(A^3 t^4).       (1)

The phase coefficient is exactly

    b_01=Im(conjugate(C_0)C_1)=3 A^3/(A^2+1)>0,

and the angular determinant P_0 P_1'-P_0'P_1 is 1. Therefore the (0,1) contribution to STREAM_PAIRING_001 formula (2) has the sign of integral_A^t R_0 R_1 ds, equivalently of W_01 since t^2 W_01=2 integral_A^t R_0 R_1 ds.

## Exact countertest

Fix A=5pi/4. As t tends to zero from above, the numerator in (1) tends to

    A sin A cos A-sin^2 A=(A-1)/2>0.

Hence the (0,1) stream contribution is positive for all sufficiently small t>0. On the other hand, for t<A sufficiently close to A, both R_0 and R_1 are positive on (t,A), since each has derivative -1/A^2 at A. Thus integral_A^t R_0 R_1 ds<0 and the same contribution is negative there.

This is a symbolic fixed-parameter sign countertest, not a parameter scan. It disproves any attempt to show every adjacent-degree term in the complete stream expansion is negative. It does not determine the sign of the complete sum: all remaining low degrees and the full high-degree tail remain present and may compensate it.

A separate phase warning is also exact: C_0=-A exp(-iA), and with Q_2=1+3i/A-3/A^2 one has C_2=-5A exp(-iA)/Q_2, so

    Im(conjugate(C_0)C_2)=-15 A/|Q_2|^2<0.

Even the cross-degree phase coefficients do not all have the same sign.

## First false and open lines

False: termwise negativity of the full pair expansion follows from adjacent phase ordering.

Open: an exact regrouping, positivity representation, or other global closure argument for the full sum. No term may be omitted on the basis of this diagnostic.
