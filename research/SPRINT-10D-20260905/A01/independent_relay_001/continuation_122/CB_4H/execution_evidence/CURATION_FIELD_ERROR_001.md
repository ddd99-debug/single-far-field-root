# Local extraction field mismatch

The first execution of extract_public_query_receipts.py exited 1 at the assertion requiring a request key in every combined public-query record. No output receipt was written and no network or model call occurred. A targeted read of C2's actual JSON keys showed query and response; its original query values were then extracted under that real key. C1 uses request and response. This is a local data-field correction, not a mathematical rejection or permission retry. Original query/response bytes remain unchanged.
