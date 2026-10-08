# Complete actual domains for the scoped aperture

Use exactly STATEMENT.md. Put b1=b0 composed with S and m(n)=max(b0(n),b1(n)). The range of each b_j is [(6-sqrt(65))/16,(6+sqrt(65))/16], so every material point has 9w<r<11w. Each b_j takes positive and negative values. Also m(n)>=5/16>0 and m(n)<1.

The whole smooth boundary is F_j=0, F_j=((r-L)/w)^2-b_j(n). At r!=L the radial derivative is nonzero. At r=L the sphere level n1-epsilon n2=a is regular since a<sqrt(1+epsilon^2), so the angular derivative is nonzero. This proves smoothness at the aperture rim as well as both radial faces; no rounding is performed.

The angular base b_j>0 is a spherical disk. Every material radial fiber is a single interval; this proves material connectedness. The two continuous radial face graphs over the closed disk meet at the common rim, so the full boundary is connected (each closed face is a disk; their union is the whole surface). The exterior has an inner and outer free radial region, which connect through the open angular aperture b_j<0. Points off the aperture have radial paths to one of those free regions. Hence the entire own exterior is connected.

Along each ray, the union of the two closed materials is exactly the closed interval [L-w sqrt(m(n)), L+w sqrt(m(n))]. Thus the common fluid consists of exactly

    H={0<=r<L-w sqrt(m(n))},
    O_infty={r>L+w sqrt(m(n))}.

The origin belongs to H; the notation at r=0 does not use a direction. H is star-shaped. O_infty is connected by radial paths and a remote sphere. There are no other hidden-fluid pockets in this test. Each own exterior connects these two common-fluid regions through the aperture of the other copy; that does NOT make the overlap connected.

D and S D are strictly different: at x=L e1 one has b0=-1/8 and b1=7/8, so this point and a neighborhood lie in S D but not closure(D); the reflected witness gives the reverse difference.

Both original walls intersect precisely where n1=0 and r=L plus or minus w sqrt((a+epsilon n2)/2). These are two disjoint smooth circles, one on boundary(H) and the other on boundary(O_infty). Their normals are transverse everywhere, as the explicit calculation in PROOF.md proves. There is no shared open old wall or complementary flat-wall seam. Both actual source walls remain present throughout the argument.

No D_2 is fabricated. Its material/boundary/exterior connectivity in STATEMENT.md is an antecedent of the scoped no-entry conclusion. No graph topology, thin limit or numerical geometry is substituted for Euclidean material.
