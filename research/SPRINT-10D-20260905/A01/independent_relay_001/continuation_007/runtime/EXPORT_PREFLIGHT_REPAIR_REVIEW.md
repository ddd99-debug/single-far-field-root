# c007 export repair review — finite checks, before publication

The three requested repairs have been independently read and checked. No additional defect was found within this repair scope. This is not an actual Git index/HEAD validation or a mathematical verdict. The exporter, freezer, and complete `validate()` entry point were not executed; no Git command or mutation was performed. The previous preflight report and its JSON were preserved unchanged.

Reviewed source hashes:

| Source | SHA256 |
| --- | --- |
| `.runtime/export_continuation007.py` | `9fd1af22f6dee7c095858e097bb6c79c8f04ecc8473cfd3e94cecec6eff97eab` |
| `.runtime/freeze_c007.py` | `25c7defc5454a21aa6facc4a73e4f32cd9dea4d833c436258671aa2416eb8bc3` |
| `continuation_007/runtime/validate_continuation.py` | `9962fe1857d73796c14bd5430fc40e1833760a5382c54487965615631669afaf` |

All three hashes remained unchanged from the start to the end of the finite checks. Complete inputs, outcomes, source line positions, and observed native status are recorded in EXPORT_PREFLIGHT_REPAIR_REVIEW.json, SHA256 `39cacb6f32066c200804384aa31841642b79675f226e89999896a6f95e324010`.

## Full-paper text exclusion

The terminal native-lead selection now accepts a `.txt` file only when its complete native-relative path is exactly `patch_error_001.txt`. This excludes both previously identified helper paper extracts, irrespective of their directory name. The actual selection expression was extracted from the reviewed script's AST and evaluated without copying files.

Ten finite path cases behaved as intended: root patch-error text and an ordinary proof Markdown file were accepted; a helper-local file with the same patch-error basename, both offending paper extracts, a `sources` text, a PDF, and files below `candidates`, `downloads`, or `__pycache__` were rejected. Testing every currently present native-lead `.txt` selected only the 798-byte root patch-error record. `Martin_2019.txt`, `Kress_2000.txt`, and `sources/colton_kress_survey.txt` were all rejected. Their private bytes and hashes remain untouched.

This test covers the actual current native-lead filter and current text filenames. It is not a claim that arbitrary future content placed in a permitted Markdown or JSON file is automatically classified as literature by its contents.

## UTF-8 gates

The `cp` function validates UTF-8 at its first executable statement, before directory creation, copying, or inventory insertion. The freezer validates each selected c007 file before appending it to the intended inventory. The actual-tree validator validates every entry of `current`, which is built from the selected Git blob bytes, before the checksum-manifest checks. Thus the previously demonstrated ordinary-text gap is closed in the actual validation path; the older standalone `check_exports` helper need not itself become the universal decoder.

Nine byte samples were applied to each of three actual code fragments: the complete extracted `cp` function with in-memory fake paths, the freezer's extracted decoder expression, and the validator's extracted current-blob loop using its real `text()` function. This gives 27 checked outcomes. The accepted samples were ASCII, empty text, Chinese/Greek UTF-8, and BOM-prefixed UTF-8. The rejected samples were an isolated continuation byte, byte FF, a truncated UTF-8 sequence, CP936 Chinese bytes, and BOM-prefixed UTF-16. Every outcome matched the expected result.

For every invalid input, `cp` rejected before any fake mkdir/copy event or inventory mutation. Every valid input was copied byte-for-byte in memory, including preservation of the UTF-8 BOM. These gates validate encoding; they do not transcode or normalize source bytes. The checks used the existing bundled Python and performed no filesystem fixture writes or package installation.

## Metadata and unchanged boundaries

The replacement inventory fields distinguish excluded full private session logs, excluded full private session memory, selected structured audit evidence, excluded literature full text, and selected author stdout exported as exact text. This resolves the earlier ambiguity without mislabeling the intentionally selected proof-audit records as a full session transcript.

The request/prompt matching, native MCP-envelope filename, extracted report filename, separately HTTP-named responses, private author-log snapshots, `.log.txt` renaming, and current versus historical checksum semantics remain as described in the earlier preflight. The added UTF-8 checks do not change hashes, line endings, or those transport distinctions.

The native-lead status record was read only as contextual evidence. No native work was started or resumed here, and no pending verification was inferred to have succeeded. The controller still needs to run the terminal export, regenerate final intended manifests after all artifacts are present, and validate the actual stage and committed tree. This repair review makes no `PASS_PUBLICATION_INTEGRITY` claim.
