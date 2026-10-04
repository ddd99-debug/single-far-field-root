# Actual source-normalized rank test: coarse certificate failure

AUTHOR_RESEARCH; lead reconstruction of B004 and one further bounded test. This is not a lower bound on the physical curvature or an obstruction to a zero-control state.

At the frozen seed, write C=J-R, J=L T^-1 V, where R comprises the actual two LOW plane-source columns, T is the complete shifted high operator and L the two actual low rows. B004's tiny exact rational calculation gives det R in [.020132,.023582] and ||R^-1||_infinity<13 on the whole [.08,.09]. The mathematical calculation was reproduced in lead/reproduction002 from byte-identical author code and the byte-identical frozen CERT alias; its output SHA is 84fa6f1ebfde134acf05080c3b90334f4d817c4911956b9c50a1ceda4810e5ba. This is author technical reproduction, not nonauthor acceptance.

Put Z=R^-1 J. Then C=R(Z-I). At an actual determinant root, rank C=1 exactly when Z!=I. The actual frozen endpoint Z12 values exceed 5633.995327 and 6182.054063 respectively. A sufficient ALL-INTERIOR test would be

    sup_I |Z12''| < 450719626.16,

because the scalar chord error is at most |I|^2 sup|Z12''|/8. This displayed inequality has not been proved. The endpoint trace instead crosses 2, so trace Z!=2 on the whole interval is not available as another shortcut. Neither fact locates a trace crossing at a determinant root.

## Actual differentiated source and explicit old-bound test

For the second actual phase column let h1=T^-1 V1, B=T^-1 T' and g1=T^-1 V1'. With the fixed row normalization, V1''=0 and

    h1'=g1-Bh1,
    h1''=2B^2h1-T^-1 T''h1-2Bg1.

Let ell=e1^T R^-1 L. Then Z12=ell h1 and Z12''=ell''h1+2ell'h1'+ell h1''. All derivatives of the actual R and L are retained. No finite head or tail deletion occurs.

The old complete norm bounds read in full are ||L||<1 and ||T^-1 T'||<407. Together with the proved new raw-source bound they give the coarse replacements ||ell||<13 and ||B||<407. At u=.08 the actual COMPLETE feedback for this phase has J_(2,1)<-729.652384, so ||h1||_infinity>729 since ||L||<1. In an unsigned triangle certificate using these particular three coarse bounds, the term for 2ell B^2h1 alone is

    2*13*407^2*H1, H1>=sup_I ||h1||,
    hence it exceeds 2*13*407^2*729=3139711146.

This already exceeds the sufficient chord threshold 450719626.16, before adding any of the other nonnegative norm-majorant terms. The exact integer multiplication and comparison were actually returned by functions JavaScript using BigInt. No matrix solve or floating arithmetic was performed.

Therefore this SPECIFIC use of the old aggregate inverse bounds cannot certify the weaker Z12 sign via that chord test. This is not a lower bound on |Z12''|: signed pairings, sharper componentwise bounds, cancellation between derivative terms or another test might work. The test pinpoints the needed improvement rather than naming lack of evidence as physical impossibility. It remains necessary to control the actual adjoint/source pairing ell T^-1(V1'-T'h1), and its required derivative or another true nonvanishing quantity.

## Reproduction-path failure retained

The first lead reproduction wrapper001 miscounted the parents of the stage directory and attempted to open a nonexistent parent native/inputs path. It returned ENOENT before any outside input content was obtained. It wrote no file outside current T015. The original wrapper and empty reproduction001 directory are retained. Wrapper002 corrects the root and checks equality with process.cwd BEFORE its input reads; it writes to a separate reproduction002 directory and succeeded. This was a path/tool error, not a mathematical rejection or failed rational inequality.
