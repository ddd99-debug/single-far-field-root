# Explicit current computational grounding for all complete inherited proofs

This is a new author rebinding, not a claim of historical byte identity.
The normative current executable is the full 8670-byte certify_blocks.py,
SHA 417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1.
The complete actual current M02 output is 125460 bytes,
SHA 7dfe6350e70cb77a6b6d0450755a66b6291be9cba954c2651d1c0f53f1445472.
All source bytes are supplied in SOURCE_BYTES.json; decode by binary writes.
The old tail 8666-byte code SHA is
6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94;
its old raw output SHA is
c5de86f8fd92cb81f6098a220d0b34c9ee13ebd0ea9713f9cb53aa033e55da8f.
Those historical files and both failed audits remain unchanged. No previous
mathematical acceptance or verifier reconstruction is a premise.

The only source differences between the tail implementation, generic staged
implementation and current certify_blocks.py are the destination log-path
constant and blank-line layout. The exact text diffs follow; an independent
AST comparison with only that destination string canonicalized is equal.
All current M02 raw JSON values except source_sha256 exactly equal the old
tail M02 values. The full current raw certificate is supplied, not a hash
substitution or selected subset. Its source hash must reproduce as written.

For the full tail proof and the m=0 specialization of the full generic
proof, every reference to finite roots, interval pivots, row bounds and the
tail rational inequality is grounded in THIS current program in mode 02
and THIS raw output. Its precision, exact interval rounding, root isolation,
finite dimensions, coefficients, LU recurrence, inverse norms and rational
tail computation are the same mathematical algorithm; the full source and
proof explain each required inequality and must be independently checked.
For the older m0-only proof's historical certify_linear.py/linear_certificate
names, use the same stated m0 finite inequalities, checked anew by the
current mode-02 implementation and raw block rows. This does NOT claim that
certify_linear.py has identical source bytes or metadata to certify_blocks.
The full old proof remains intact to supply its infinite-tail, head joining,
first-wall reconstruction and outgoing convergence derivations. The current
tail Lemma1 and actual-source Lemma0 also reconstruct their M02 use fully.
No missing old numerical output is substituted as an asserted premise.

The generic source document also contains m=1,2,3 paired-block assertions,
changed incidences and higher jets. They are included as intact historical
context, but neither those assertions nor their M13/M24/M35 computations are
premises or newly submitted claims in this M02/actual-quadratic packet. In
contrast EVERY mathematical statement in the full current tail proof and
METHOD, including exact entire order 1/3 and type, and EVERY mathematical
statement in the full current actual-source proof and METHOD are in scope.
The three original scalar-source bridges are now proved explicitly in the
NEW AUTHOR_BRIDGE_REPAIR, before any appeal to those consequences.

## Exact tail-to-current text diff (newline normalization only for display)

```diff
--- historical_tail/certify_blocks.py
+++ current_actual_source/certify_blocks.py
@@ -178,9 +178,10 @@
             'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
             'blocks':certificates,
             'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
-    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_tail_attack/block_'+mode+'_certificate.json')
+    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_actual_source/block_'+mode+'_certificate.json')
     dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
     print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))
 
 if __name__=='__main__': main()
 
+

```

## Exact generic-to-current text diff

```diff
--- historical_generic/certify_blocks.py
+++ current_actual_source/certify_blocks.py
@@ -178,8 +178,10 @@
             'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
             'blocks':certificates,
             'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
-    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_quadratic_continue/block_'+mode+'_certificate.json')
+    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_actual_source/block_'+mode+'_certificate.json')
     dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
     print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))
 
 if __name__=='__main__': main()
+
+

```
