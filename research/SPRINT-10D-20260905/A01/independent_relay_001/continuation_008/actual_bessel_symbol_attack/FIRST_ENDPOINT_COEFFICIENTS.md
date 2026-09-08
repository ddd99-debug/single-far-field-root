# Exact first endpoint densities of the actual normalized symbols

This companion uses the exact definitions and full local Mellin algebra of `ACTUAL_BESSEL_SYMBOLS_v2.md` (and its wording/corollary successor `_v3`). It is a sequence/density calculation. It does not infer a reflected asymptotic merely from a coefficientwise expansion.

If z∈M has limit c and local Laplace density ρ, then for any fixed L>0 integration by parts, with the bounded derivative on [0,L], gives

    z_l=c+ρ(0)/l+O(l^{-2}).                     (1)

For z∈S the terms r^l with r<1 are exponentially small, and (1) holds with the endpoint density of its r=1 part. Thus its coefficient of 1/l is exactly the signed Mellin density at x=1. It is not an untracked asymptotic-error parameter.

The complete normalized Bessel densities in Section 3 give

    U_l(R)=1+R²/(4l)+O(l^{-2}),
    J_l(R)=1−R²/(4l)+O(l^{-2}).                 (2)

At y=0, multiplication of two symbols adds their first density values when both limits are 1, inversion negates that value, and any fixed integer shift leaves it unchanged. These facts follow directly from the convolution and Volterra formulas, since the convolution density vanishes at y=0.

Let D=b²−a². In the notation of the full proof, the actual first endpoint values are therefore

| Normalized symbol with limit 1 | Density at x=1, equivalently coefficient of 1/l |
| --- | --- |
| V_l=U_l(b)/U_l(a) | D/4 |
| E_l^*=(V_{l−2}−ξ²V_l)/(1−ξ²) | D/4 |
| B_l^*=J_l(b)−ξ^{2l+1}V_lJ_l(a) | −b²/4 |
| v_l^*=B_l^*/U_l(a) | −(a²+b²)/4 |
| s_l^*=[B_{l−2}^*+b²r_lB_l^*]/E_l^* | (a²−2b²)/4 |
| i_l^*=I_l/g_{a,l} | (a²−4b²)/4 |
| h_{a,l}=w_{a,l}^0/g_{a,l} | (a²−4b²)/4 |
| h_{b,l}=w_{b,l}^0/g_{b,l} | −3b²/4 |

Here is the full order check in the only nontrivial row. The second term in the braces of exact formula (5.3) is O(l^{-2}), the third O(l^{-6}), the fourth O(l^{-8}), and the last two are polynomially bounded times ξ^{2l}. Therefore only v_{l−2}^*s_{l−2}^*/E_l^* contributes to the first endpoint density. Its value is

    −(a²+b²)/4+(a²−2b²)/4−(b²−a²)/4
      =(a²−4b²)/4.

The exact ideal ratio R_l in (5.5) is O(l^{-6}); consequently passing from i^* to h_a changes no first density. The extra term in the second line of (5.6) is O(l^{-7}). Multiplication by V adds D/4, giving the h_b value −3b²/4. The rational factor d_{l−2} is already part of the exact ideal g; it has not been expanded a second time.

There is an exact matching first density in the other outer sequence appearing in the source's plane/radiation comparison. Set

    f_{b,l}^0=ν_l(s_l^0+s_{l+2}^0),
    f_{b,l}^{id}=ξ^{l+1} Cβ^l/D_{l−1},
    J_{b,l}^0=1/[b² y_l(b)²],
    J_{b,l}^{id}=b^{2l}/D_l².

Then

    f_{b,l}^0/f_{b,l}^{id}
       =V_l[s_l^*+A_{l+2}s_{l+2}^*]
       =1−b²/(4l)+O(l^{-2}),
    J_{b,l}^0/J_{b,l}^{id}=U_l(b)^{-2}
       =1−b²/(2l)+O(l^{-2}).

Their product has first density −3b²/4, exactly the same as w_{b,l}^0/g_{b,l}. Each normalized sequence also belongs to the full positive-support local Mellin class; this equality is therefore an equality of actual endpoint densities. It does not assert equality of the complete symbols or cancellation of a completed angular load. The angular conversion, differentiated operators, and final two-radius/# contrast require their own analysis.

All displayed expansions follow from exact local densities with O(l^{-2}) remainders and the retained geometric terms. No numerical samples, native verdict, or arbitrary O(1/l) sequence is used.
