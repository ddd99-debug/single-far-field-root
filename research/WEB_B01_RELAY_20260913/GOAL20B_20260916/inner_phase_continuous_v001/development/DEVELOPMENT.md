# Development and execution limitations

The original exact-Fraction repeated-power domain implementation exceeded the foreground execution window before producing an accepted certificate. Its real source is preserved as domain_exact_fraction_timeout.py. The accepted code evaluates the same upper-bound expressions with directed dyadic recurrence, retaining all tails. No threshold or input was changed to claim success.

A foreground node run for0256..0319 was interrupted after progress output and did not produce an accepted node JSON. Surviving stdout/stderr are preserved. An exit status was not captured for that interrupted call and is not reconstructed. Its later complete32-node pieces are separately recorded successful inputs. Another early long node attempt was interrupted; no complete output from it is used. The successful accepted coverage is exactly the13 recorded node blocks in REPLAY.json.

The initial regression used tiny exactly representable integers through a built-in complex4-point reference. The final regression uses exact integer-pair arithmetic throughout and was actually rerun twice (work final2/final3); only these final runs are the exported regression evidence. The earlier source snapshot was not separately retained and is not fabricated.

The first Fourier run stderr contains real/user/sys timing instrumentation. Its numeric output agrees exactly with its replay; stderr equality is not claimed. Final delivered code hashes are reported, not mislabelled as snapshots captured before every component invocation. Full replay.py was syntax/help checked; individually run components, not an asserted end-to-end wrapper replay, generated the research evidence.
