# V3 changelog — citation-scope repair

V2 remains frozen at SHA256 57485a976149e8983737f0fa2bbb82657b0ece987c7e323547b33bd0b8ea36ef.
V3 complete packet: NESTED_PHYSICAL_COUNTERTESTS_AND_J_RANGE_FROZEN_V3.md.
V3 SHA256: 7b633c4dee94695b1dc0f29ddf2ad27d63b7215fd3ac94c6a1fd5555959f10a6.

The full M25 V2 response was read. It returned **wrong** because Section 8 attributed an unsupported inclusion biconditional to Albicker–Griesmaier Theorem 5.3. It also identified the finite-order-definition locator error. The response reported no other mathematical errors or gaps. This is the actual prior response, not a fresh verification of V3.

Changes:
1. Replaced the biconditional by the separate implications (8.1) and (8.2), including the source's open bounded Lipschitz and connected-exterior hypotheses.
2. Made the forward condition closure(B) contained in D explicit. Retained the distinct reverse obstruction B not contained in D. No boundary-contact extension is claimed.
3. Corrected the locator to the unnumbered definition preceding Remark 5.1 and Lemma 5.2.
4. Updated the version header.

The proof bodies in Sections 1-7 and 9 were compared programmatically and are byte-identical as decoded UTF-8 substrings to V2. No construction was changed. V1 and V2 hashes were checked before and after creation. No native submission was made by this worker.

Primary verification: the original PDF was rendered locally with the already installed Poppler, and PDF pages 14-15 (printed pages 12-13) were visually inspected in full. The closure over B is visible in Theorem 5.3(a) and again in the first line of its proof. Part (b) has B not contained in D, without replacing it by a closure condition. The unnumbered definition and subsequent Remark 5.1/Lemma 5.2 are visible on printed page 12.

Original response SHA256: 4e870b0016f75b60a7048a48b7f5c0b60528f268690d50f0ee5d4f7bb788fecd.
Primary PDF SHA256: 3c36d7cfe91057dddc07a032442aeba385691f5ba169fef8f238b5744501ee9f.
No downloaded PDF/text is copied into the public package.
