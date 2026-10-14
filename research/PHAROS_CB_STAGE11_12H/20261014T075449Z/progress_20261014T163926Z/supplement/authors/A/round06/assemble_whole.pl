use strict;
use warnings;
use Digest::SHA qw(sha256_hex);
use JSON::PP;
use FindBin;

# Text assembly and provenance only; mathematical work runs via pharos compute.
my $project='/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z';
my $out=$FindBin::Bin;
my $comp="$project/computation/stage11r2a_a06_generated";
my $sealed="$project/stages/20261013T170103Z/authors/A/round07/WHOLE_PERIODIC_TRANSFER.md";
sub readall { my($p)=@_; open my $f,'<:raw',$p or die "$p: $!"; local $/; return <$f>; }
sub writeall { my($p,$s)=@_; open my $f,'>:raw',$p or die "$p: $!"; print $f $s; close $f or die $!; }
sub info { my($p)=@_; my $s=readall($p); return {path=>$p,bytes=>length($s),sha256=>sha256_hex($s)}; }
my $old=readall($sealed);
my ($aux)=$old =~ /## Final FI, FC coefficient expressions\s+```text\n(.*?)```/s;
defined $aux or die 'Missing full FI/FC block';
my $auxbody="# Complete auxiliary polynomials\n\nAUTHOR_UNVERIFIED. These complete candidate expressions were checked against the independently generated coefficients and the full geometric source substitutions. They are subtrahends in exact residual identities, not generation inputs.\n\n```text\n$aux```\n";
writeall("$out/FULL_AUXILIARY_POLYNOMIALS.md",$auxbody);
my $proof=readall("$out/PROOF_BODY.md");
$proof.="\n\n# Appendix B. Complete original-source comparison\n\n".readall("$out/SOURCE_COMPARISON.md");
$proof.="\n\n# Appendix C. Independently generated full coefficient certificate\n\n".readall("$comp/RAW_CERTIFICATE.md");
$proof.="\n\n# Appendix D. Full auxiliary-polynomial certificate\n\n".$auxbody;
$proof.="\n\n# Appendix E. Exact residual expressions\n\nThe two nonzero original raw-table differences are retained below. Their corrected versions and every combined/source residual are exactly zero. These are rational-polynomial expressions, not sampled residual norms.\n\n```json\n".readall("$comp/full_residuals.json")."```\n";
writeall("$out/PROOF.md",$proof);
my $whole="# A06 whole remainder and original-source consumer\n\nPHAROS. AUTHOR_UNVERIFIED. ZERO fact_submit. This complete object contains its standalone statement, derivation, full source comparison, all expanded coefficient columns, auxiliary polynomials and exact residuals.\n\n";
$whole.=readall("$out/STATEMENT.md")."\n\n".$proof;
writeall("$out/WHOLE_REMAINDER_AND_SOURCE.md",$whole);
my $raw=decode_json(readall("$comp/raw_coefficients.json"));
my $res=decode_json(readall("$comp/residual_summary.json"));
my @scripts=("$project/computation/stage11r2a_a06_generate.py","$project/computation/stage11r2a_a06_compare.py");
my @outputs=map {"$comp/$_"} qw(raw_coefficients.json RAW_CERTIFICATE.md residual_summary.json full_residuals.json);
my $idx={execution_backend=>'PHAROS',tier=>'DEFAULT',native_verified=>JSON::PP::false,
 scripts=>[map {info($_)} @scripts],outputs=>[map {info($_)} @outputs],
 command_workdir=>$project,
 commands=>['pharos compute computation/stage11r2a_a06_generate.py','pharos compute computation/stage11r2a_a06_compare.py'],
 generator_seconds=>$raw->{elapsed_seconds},comparison_seconds=>$res->{elapsed_seconds},
 generation_inputs=>'Accepted complete recurrence and geometric definitions only; no old script or claimed coefficient output',
 comparison_inputs=>'New raw output; sealed full coefficient tables only as comparison targets; full source formulas and candidate T0',
 original_tables_exact=>$res->{all_zero},
 all_required_combined_and_corrected_zero=>$res->{all_required_combined_and_corrected_zero},
 raw_correction=>$res->{raw_table_correction},
 sealed_source=>info($sealed),
 limitation=>'Computational evidence accompanies a written finite-rational/product-rule certificate; not a native verdict'};
writeall("$out/COMPUTATION_INDEX.json",JSON::PP->new->canonical->pretty->encode($idx));
my @public=qw(FIRST_FORMULA.md STATEMENT.md PROOF_BODY.md PROOF.md SOURCE_COMPARISON.md FAILED_TESTS.md SOURCE_READINGS.md RESULT.md FULL_AUXILIARY_POLYNOMIALS.md WHOLE_REMAINDER_AND_SOURCE.md COMPUTATION_INDEX.json GM_RECEIPT.json ROUND_REPORT.md NATURAL_COMPLETION.json assemble_whole.pl);
writeall("$out/OUTPUT_INDEX.json",JSON::PP->new->canonical->pretty->encode({status=>'AUTHOR_UNVERIFIED',files=>[map {info("$out/$_")} @public]}));
print JSON::PP->new->canonical->encode({whole=>info("$out/WHOLE_REMAINDER_AND_SOURCE.md"),proof=>info("$out/PROOF.md"),corrected_combined=>$res->{all_required_combined_and_corrected_zero}}),"\n";
