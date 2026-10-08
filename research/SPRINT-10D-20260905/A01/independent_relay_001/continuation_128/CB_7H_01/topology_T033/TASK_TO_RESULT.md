# Actual role-to-result ledger

All current20 child roles completed before their normal close. This is not a hidden backend request count.

| Role | Native UUID | Output | Actual close |
|---|---|---|---|
| A | 01a1183c-9c47-7ab1-93c5-40282269beb5 | route_A | completed -> normal close |
| A2 | 01a1185a-5011-7111-8705-e8034f339f74 | route_A/second_author | completed -> normal close |
| A3 | 01a11890-f4a8-7361-9449-2ef70e97b227 | route_A/third_author | completed -> normal close |
| B | 01a1183c-9ea2-7053-ba2e-69bbe549f371 | route_B | completed -> normal close |
| B2 | 01a11852-72ed-7781-84ee-41811d246c3c | route_B/second_author | completed -> normal close |
| C | 01a1183d-220f-7382-9685-1dece8b0df11 | route_C | completed -> normal close |
| C2 | 01a1185d-6118-73d0-9be2-526b0f6489d3 | route_C/second_author | completed -> normal close |
| D2 | 01a11866-e581-7112-8170-3d97270eda75 | route_D/second_author | completed -> normal close |
| FINAL_R1 | 01a11909-5122-7b02-b062-5df2bd3d2d2d | final_reviews/R1 | completed -> normal close |
| FINAL_R2 | 01a11909-54fc-73e3-93e2-62be4cbe5642 | final_reviews/R2 | completed -> normal close |
| FINAL_R3 | 01a11909-58da-71c0-92a3-bbb99829ae64 | final_reviews/R3 | completed -> normal close |
| FINAL_R4 | 01a11917-1319-7722-8373-05748d181997 | final_reviews/R4 | completed -> normal close |
| Q1 | 01a118a2-b8e3-79a0-b47e-1257e5003ea7 | reviews/Q1 | completed -> normal close |
| Q2 | 01a118a2-bab0-7f60-9e12-d96bd9b01ec4 | reviews/Q2 | completed -> normal close |
| Q3 | 01a118a2-bc9d-7ff0-9757-ab1cf4649ca4 | reviews/Q3 | completed -> normal close |
| S1 | 01a118af-a638-7473-9f47-855a88935c3a | route_A/source_author_S1 | completed -> normal close |
| S2 | 01a118b3-0a86-7662-a46c-dbe0829349a9 | route_D/fresnel_author_S2 | completed -> normal close |
| S3 | 01a118ce-250e-76a2-aad7-21e796e9e4a1 | route_A/shape_moment_author_S3 | completed -> normal close |
| S4 | 01a118f3-7b49-7bb2-b632-c37ebdd7064f | route_D/profile_author_S4 | completed -> normal close |
| S5 | 01a11925-2950-7760-bc1b-63b2e6bb7ec3 | route_B/static_author_S5 | completed -> normal close |

Saved exact dispatch/update/wait/close arguments and returns are bound in TASK_TO_RESULT_RECEIPTS_004.json. Every actually issued spawn requested Astra/ultra and fork_context=false. The C2 original and FINAL_R4 planned argument files are preserved UNISSUED plans, not extra requests. B original full return is MISSING; its actual child ID recovery is explicitly qualified.

S5 followed its one queued M instruction through004–006 and returned normally; wait005 and normal_close001 are the completion/closure source. Reports or file existence alone were not used to close it. Earlier Q reviews cover only review_candidate001; R1–R4 cover all of final_candidate002 and supplement, not later author work.
