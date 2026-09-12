# Exact return from the coordinate convention to the fixed k,d

This is a routine normalization calculation, not a new contribution or an extension of a verifier's submitted scope. Choose O in SO(3) with O e_z=d. For any normalized auxiliary field U(y,t) and obstacle D(t), set

    y=k O^T x,   D^(k,d)(t)=k^(-1) O D(t),
    U^(k,d)(x,t)=U(k O^T x,t).

The chain rule gives (Delta_x+k²)U^(k,d)=k²(Delta_y+1)U. Entire incidence, smoothness, boundedness, connected exterior, nesting and exact zero boundary are preserved by this invertible similarity. The normalized plane exp(i y_3) becomes exp(i k x.dot.d) with coefficient EXACTLY ONE.

If the normalized outgoing field has expansion s(y)=exp(i|y|)F(y/|y|)/|y|+O(|y|^-2), then

    s^(k,d)(x)=exp(ik|x|)F(O^T hat_x)/(k|x|)+O(|x|^-2).

Thus its full far field is k^(-1)F(O^T hat_x); equality and all finite-order/flat mismatch estimates are preserved. The Sommerfeld condition follows either from this expansion with its differentiated remainder or directly from partial_r-ik=k(partial_(|y|)-i).

For the exact source identity, Phi_k(x,x')=k Phi_1(k O^T x,k O^T x'), the outward physical normal derivative is k times the normalized derivative, and physical surface area is k^-2 times normalized area. The factors cancel in S q. Hence both entire interior reproductions transform exactly as well.

This changes only units and coordinates. It cannot promote flat data agreement to exact agreement, and it does not supply admissible obstacles at the incidence endpoint t=1. The original target remains unresolved at its fixed k,d.
