# A finite family realizing the expanded hidden chamber

This supplies the geometry of throat.md. The aperture contracts relative to a fixed wavelength, but the chamber diameter, volume of hidden common fluid and outer body do not tend to zero. The shrinking family is a chosen design test. We never deform an arbitrary hypothetical match to these shapes.

## 1. Dimensions and outer face

Use $k=1$, $x$ the mirror normal, $u=(y,z)$, $r=|u|$. Choose $R$ the root of $\tan R=R$ between $\pi$ and $3\pi/2$ and $B=10R$, $H=12$. Let $0<\epsilon\ll1$. The outer rim is $r=\epsilon,x=0$. The external disk of wall is obtained from the part $t>-v_e$ of $t^2+r^2/B^2=1$ with $v_e=\sqrt{1-\epsilon^2/B^2}$. Put
$$
 \sigma=B^2v_e(t+v_e)/\epsilon^2,\quad
 S=(r^2-\epsilon^2)/(2\epsilon^2),\quad L=e^{-\sigma^{-1/3}} .
$$
Set
$$
 x=\epsilon S e^{-\sigma L}+[B(1+t)+\epsilon] L(1+z/(100B)).
 \tag{J1}
$$
As $\sigma\downarrow0$ its jet is that of $x=\epsilon S$. Indeed $S=\sigma-\epsilon^2\sigma^2/(2B^2 v_e^2)$. For $t<0$, $r>\epsilon$ the lower outside face is positive and bounded by $2.1\epsilon+1.01r^2/B$, since $\sigma e^{-\sigma L}\le1$ (split at one). For $r\le B/2$, the upper face with $t>0$ lies above $1.7B$ for all sufficiently small $\epsilon$, including the region $r<\epsilon$ where $S$ may be negative. For $r\ge B/2$ the first term is exponentially small with its derivatives in $t,u$, and $L\to1$ in $C^1$ uniformly there on the intervening signed interval. The first coordinate therefore increases with $t$ at fixed $u$, with derivative above $B/2$. This proves embeddedness, strict ordering and immersion through the fold. At the top pole the graph is smooth in $u$. This face is analytic in its open disk, with no open patch tangent to a nonzero rigid motion. Indeed the tangency would extend analytically to the whole disk and hold formally at the rim. The parabolic jet leaves only rotation about $x$ by the polynomial substitution of geometry.md, which is broken by the $z$ dependence in (J1). The whole example preserves $J$.

## 2. Lower annulus and inward lip

Use scaled lengths $v=r/\epsilon,\ X_1=x/\epsilon$ and write $\cos\phi=z/r$. For $1/2<v<1$ take a graph $X_1=F(v,\phi)<0$. Use
$$
 F=(v^2-1)/2+10^{-3}(1-v)^2e^{-(1-v)^{-1/3}}
                 \sin(1/(1-v))(1+\tfrac14\cos\phi)
                        \qquad (v\ge .8).
$$
For $v\le .65$ use
$$
 F=1/2-v+10^{-3}(v-1/2)^2\cos\phi.
$$
Interpolate the formulas on $[.65,.8]$ by a smooth convex combination constant to infinite order at the ends, with a real analytic transition on the open interval. For example normalize the two weights $e^{-1/(v-.65)}$ and $e^{-1/(.8-v)}$ to sum one, with the former weighting the first formula. Both values are in $(-.5,0)$ throughout their used regions. The two wall disks join smoothly at the outer rim. Each is transverse to the mirror and the mirrored sheets meet orthogonally. All outer jets are compatible with the parabolic separated model. The negative departure oscillates on approach to that rim, so the hypothesis of the signed radial comparison in rim-moments.md is not being used.

Continue the second formula through $v=1/2$ to $X_1>0$ by inversion near the circle. For $0\le X_1\le .15$ this gives a unique $v$ between $.34$ and $.5$ with derivative near $-1$. Interpolate this radius on $.05\le X_1\le .15$ by the same type of cutoff to the neck $v=.3$, retaining inversion before $.05$ and using $v=.3$ up to height $H-2$. On the entire part $0<X_1\le H-2$ we have $0<v<.5$, and $v\ge.3$. This is the boundary of a cavity on its smaller-radius side. The two materials overlap only in an open annular solid between $F$ and $-F$ for $1/2<v<1$. The inner crossing at $v=1/2$ also has opposite slopes of magnitude one, but belongs only to hidden fluid and material sides. It was not used as an exposed seam.

## 3. Sideways expansion

In the scaled $(v,X_1)$ coordinates continue the neck from $(.3,H-2)$ to $(2.3,H)$ by a smooth turn. Use tangent $(\sin\alpha,\cos\alpha)$ with $\alpha$ increasing from zero to $\pi/2$ flatly at the ends and $\alpha(1-t)=\pi/2-\alpha(t)$, and choose constant speed so both displacements are two. The interior lies toward smaller $v$ and then above the turn. Continue with $X_1=H$ up to $v=3$. Between $v=3$ and $v=4$ interpolate to the lower branch of the sphere
$$
          (x-H\epsilon-R)^2+r^2=R^2 .
$$
Use that sphere for the remaining cavity, omitting just the bottom disk $v<4$. The interpolation has $X_1=H+O(\epsilon)$ there. This is a smooth embedded disk completing the own wall. Its lower face for $r\ge4\epsilon$ is at least $H\epsilon+r^2/(2R)$, strictly above the outer lower face where present. On $\epsilon\le r\le4\epsilon$ the turn and joining graph are above $(H-2)\epsilon$ while the outer lower face is below $3\epsilon$. The cavity is below the outer top by the large choice of $B$. It contains a fixed ball of radius $R/2$ for small $\epsilon$, expanding far outside the aperture projection. The spherical part is **inside the hidden chamber**. One can also replace the sphere before the lip interpolation by a triaxial ellipsoid with axes $R,R(1+\epsilon^2),R(1+2\epsilon^2)$ along $x,y,z$ respectively. The strict margins and limiting domain remain valid.

The disks and annulus give a smooth embedded sphere. Take its bounded side as $A$. The vertical and radial ordering just proved shows that the material on the annulus is on the side of larger $x$, and the expanding cavity joins the unbounded own fluid through $I=\{x=0,v<1/2\}$. The sphere separates space into two connected open components with that whole common boundary, so the material is path connected, the boundary is one-sided and the own exterior is connected. The negative material occurs only over the negative annulus within $B_{2\epsilon}$. The plane outside the larger circle lies in $E$ by radial paths to infinity.

Let $C_\epsilon$ be this positive open cavity. It misses $M\bar A$, since up to $x=\epsilon/2$ it has $v<.5$, and above that the reflected solid's positive part is absent. Thus $C_\epsilon\cup I\cup M C_\epsilon$ is a bounded connected component of the joint fluid, its entire boundary consisting of real wall pieces and their meeting circle. All remaining joint fluid connects to infinity through the two exterior ends or the mirror annulus $v>1$ by the fiber ordering. The mixed domain of throat.md is the negative half-space with the small annular material excised, joined across $I$ to $C_\epsilon$. The upper wall disk of the positive chamber in this domain is entirely Dirichlet, even on its returning pieces with negative $x$ normal. The aperture area is $\pi\epsilon^2/4$, the common hidden volume tends to $8\pi R^3/3$, the overlap has volume $O(\epsilon^3)$ and $|A\triangle M A|$ is bounded below away from zero by the thick material between $2R$ and $B/2$ in transverse radius on a fixed interval of positive $x$. For example take $2R<r<3R$ and $B/2<x<B$. The lower and upper bounds in §1 place this whole set in $A$ and outside $M A$ for small $\epsilon$.

The chamber converges to the ball of radius $R$ centered at $(R,0,0)$. Its rescalings at intermediate scales fill every positive half-space compact set since the lower graph there has height $O(\epsilon+r^2)$ and the neck modification is confined below height $O(\epsilon)$ on $r<4\epsilon$. At scale $\epsilon$ the lower annulus and the fixed joining neck remain, the upper region becomes a half-space above $X_1=H$ off that neck, and the limiting mixed domain is connected with piecewise smooth boundary. The entire path through the disk of radius $.3$ survives. Thus all geometric hypotheses in throat.md hold. The limit ball has at least the three degree-one Dirichlet modes at frequency one, since $j_1(R)=(\sin R-R\cos R)/R^2=0$, including the two even under $J$. Only the limiting spectrum is claimed here. Arbitrary perturbations realizing the same three geometric limits are covered irrespective of their individual spectra.

This family was chosen to test whether a macroscopic resonant chamber can replace the graph in the narrow-mouth mechanism. The proof of exclusion is for the joint physical conditions. It does not decide $Ta=\beta$ by itself for every member. The prescribed $k,d$ are restored by the rotation and dilation formula in geometry.md.
