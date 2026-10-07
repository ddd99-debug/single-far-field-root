# Exact positive-thickness ball-to-torus geometry

All coordinates and dimensions below are fixed finite real numbers. They do not depend on a mode cutoff. The construction is legal for every fixed physical `k>0,d`; the obstruction holds at every frequency, so no frequency-dependent scaling is required.

## 1. Smooth bulb and straight tube

Use coordinates `(x,y,z)`, `r²=y²+z²`. Set

`δ=1/10`, `c=1/100`, `σ=1/10000`, `a1=1`, `a2=2`.

Let `E(t)=exp(-1/t)` for `t>0`, and `E(t)=0` for `t<=0`. Define

`H(q)=0` for `q<=0`,

`H(q)=q E(q)/(E(q)+E(c-q))` for `0<q<c`,

`H(q)=q` for `q>=c`.

This is C∞, nondecreasing, positive for positive arguments, and infinitely flat at zero. For `0<q<c`, `0<H(q)<=q`; the cutoff fraction is strictly increasing, so `H'(q)>0`. It joins the identity to infinite order at `q=c`.

For `a∈{1,2}` define a profile on `-4-a<x<6` by

`R_a(x)=a²-(x+4)²` if `x<=-4`,

`R_a(x)=δ²+H(a²-(x+4)²-δ²)` if `x>=-4`.

The two formulas agree on a neighborhood of `x=-4`. Put

`L_a={-4-a<x<6, y²+z²<R_a(x)}`.

This is a ball-like bulb with a circular tube of radius exactly `δ` on

`x>=x_a:=-4+sqrt(a²-δ²)`.

The left pole is exactly spherical. The only artificial end face is at `x=6`, and it will lie in the interior of the torus. The central node agrees with a radius-`a` sphere except near its attachment cap. `L_1⊂L_2` follows from monotonicity of `H` and of `a²`.

## 2. One solid torus and a common smooth rounding

Set

`C={ (sqrt((x-8)²+y²)-2)²+z² < 1/4 }`.

This is an ordinary solid torus of major radius `2` and minor radius `1/2`. It meets the straight tube near its leftmost ring point `(6,0,0)`. The entire end disk `{x=6,r<=δ}` is strictly inside `C`, so that end face is not a physical wall of `L_a∪C`.

The cylinder/torus boundary intersections lie in

`W={5.4<x<5.8, y²+z²<(1/5)²}`.

There the two defining functions are

`f_L=y²+z²-δ²`,

`f_C=(sqrt((x-8)²+y²)-2)²+z²-1/4`.

The raw union is `min(f_L,f_C)<0`. Smooth its one corner using the following fixed prescription. Choose the standard nonnegative even mollifier `ρ(s)=K exp[-1/(1-s²)]` for `|s|<1`, zero otherwise, normalized to integral one. Set `τ=10^-6` and

`A_τ(t)=∫ |t-s| τ^-1 ρ(s/τ) ds`,

`m_τ(u,v)=(u+v-A_τ(u-v))/2`.

Use `m_τ(f_L,f_C)<0` in `W` and the original union outside `W`. This prescription agrees at the boundary of `W`: wherever the zero level meets that boundary, `|f_L-f_C|` is much larger than `τ`, and `A_τ(t)=|t|` for `|t|>=τ`. For example the radial face has `f_L=0.03`, the left face has `f_C>0.1` near the cylinder wall, and the right face is strictly inside the torus.

The rounded zero level is regular. The two weights in `∇m_τ` are nonnegative and sum to one. If the torus weight is positive, its x-component is strictly negative because `x<8` and `sqrt((x-8)²+y²)>2` on `W`. If that weight is zero, the level is the cylinder `r=δ`, with nonzero radial normal. Thus no critical zero is introduced. The smoothing is identical for `a=1,2`, because the two bulb profiles already equal `δ²` throughout `W`. Call the resulting smooth materials `D_a^0`.

This rounding merely replaces one transverse boundary corner by a smooth connecting arc in the two defining-function coordinates. Those coordinates have independent gradients at the intersection. The arc bounds the same local side of the union and is isotopic to the rounded quadrant; it neither creates a component nor attaches a new handle.

## 3. A small ambient shear creates an exactly planar inner collar

Write `x_2=-4+sqrt(4-δ²)`. Choose C∞ cutoffs satisfying

* `χ_x=1` on `|x-x_2|<=σ`, and zero on `|x-x_2|>=2σ`;
* `χ_y=1` on `|y|<=δ/8`, and zero on `|y|>=δ/4`;
* `χ_z=1` on `|z-δ|<=δ/4`, and zero on `|z-δ|>=δ/2`, with `|χ_z'|<=8/δ`.

Such cutoffs are obtained by smoothing a piecewise-linear cutoff with a smaller support margin. Let

`b(y)=χ_y(y)[δ-sqrt(δ²-y²)]`

on `|y|<δ/2`, extended by zero elsewhere, and define the physical ambient map

`F(x,y,z)=(x,y,z+χ_x(x)χ_z(z)b(y))`.

Its Jacobian determinant is `1+χ_xχ_z'b`. Since

`0<=b<=δ(1-sqrt(15)/4)` and `8(1-sqrt(15)/4)<1`,

this determinant is strictly positive. For each fixed `(x,y)` the z-map is strictly increasing and equals the identity outside a compact interval. Hence `F` is a global C∞ diffeomorphism. This is a physical modification of the material, not a coordinate change applied to the Helmholtz equation.

Finally set `D1=F(D_1^0)` and `D2=F(D_2^0)`. Nesting is preserved.

In the local strip `|x-x_2|<σ`, `|y|<δ/8`, the inner cylinder's upper wall is mapped to the exact plane `z=δ`. The outer upper wall is mapped to

`z=δ+h(t,y)`, `t=x_2-x`,

where

`q(t)=2 sqrt(4-δ²)t-t²`,

`h(t,y)=sqrt(δ²+H(q(t))-y²)-sqrt(δ²-y²)`.

Both physical walls lie in the region where the cutoffs equal one: on this strip `|q(t)|<4σ`, and the unflattened height change is at most `4σ/(2 sqrt(δ²-(δ/8)²))<δ/4`. Thus the displayed formulas are exact. For `t<=0` close to zero, `h=0`; for `0<t<σ`, `h>0`. The identity

`h=H(q)/(sqrt(δ²+H(q)-y²)+sqrt(δ²-y²))`

proves infinite flatness at `t=0`. All tube and wall dimensions remain strictly positive.

## 4. Topology, exterior, and a non-diagonal witness

Before rounding and shear, the central bulb plus its tube is a 3-ball attached to the solid torus by one neck. Cutting the neck once separates a ball from a solid torus. The material boundary is assembled from a sphere with one disk removed, a torus boundary with one disk removed, and their intervening annulus. It is connected and homeomorphic to `T²`. Equivalently the material is a regular neighborhood of a circle with one finite dangling edge; deleting that dangling edge does not change its deformation-retract homotopy type. The overlap at the torus is one ball, so van Kampen also gives `π1=Z`. The rounding and ambient diffeomorphism preserve these statements. Thus both materials belong to CB and not to SC.

Their exteriors are connected without any topological assumption about the comparison region. Before shear, every vertical material fiber is an interval centered at `z=0`: this is explicit for both `L_a` and `C`; in the rounding zone `f_L-f_C` is independent of `z` and `m_τ(f_L,f_C)=z²+m_τ(f_L(x,y,0),f_C(x,y,0))`, so it remains true there. Every exterior point can therefore escape vertically, upward or downward according to its side, and these paths join outside a containing ball. The shear maps exterior paths to exterior paths and is the identity at infinity.

The point `(-4,3/2,0)` belongs to `D2` and not to `closure(D1)`. It is untouched by the shear and by the torus rounding. This is an exact non-diagonal witness.

## 5. The actual fluid port

Take `Σ=∂B_3((-4,0,0))`. Both materials meet it only in the same solid tube cap on its right side, with circular edge `y²+z²=δ²`. The shear is supported strictly inside this sphere; the torus and its rounding lie outside. The true common fluid port is

`S=Σ\closure(D1)=Σ\closure(D2)`.

It is a sphere with a closed cap removed, not a whole sphere. The solid cap is not a fluid port and receives no Cauchy unknown. Every material wall inside and outside the sphere, including the flattened wall, flat seam, tube, and torus junction, remains a physical homogeneous Dirichlet wall.
