use strict;
use warnings;
use JSON::PP;
use Digest::SHA qw(sha256_hex);
use Encode qw(encode);
use File::Copy qw(copy);
use POSIX qw(strftime);

# File integrity and receipt orchestration only; no mathematical computation.
my $stage='../../stages/20261014T075449Z';
my $out="$stage/authors/A/round07";
my $json=JSON::PP->new->utf8->canonical->pretty;
sub bytes { my($p)=@_; open my $f,'<:raw',$p or die "$p: $!"; local $/; return <$f>; }
sub obj { return $json->decode(bytes($_[0])); }
sub writej { my($p,$v)=@_; open my $f,'>:raw',$p or die "$p: $!"; print $f $json->encode($v); close $f or die $!; }
sub desc { my($p)=@_; my $b=bytes($p); return {bytes=>length($b),sha256=>sha256_hex($b)}; }
sub no_lf {my($s)=@_; $s =~ s/\n+\z//; return $s;}
my %expected=(
 'STATEMENT.md'=>[10068,'88d853339ae1b12a48d58a1c8b66d7ea44a42393db8c159eb565211e53855b5d'],
 'PROOF.md'=>[323193,'fb1a4a1cca0fcae0d865d38d5f7ed377e1088f0d485f1b618c6cad73a1a3df71'],
 'WHOLE_REMAINDER_AND_SOURCE.md'=>[333530,'4b69a05006d6ff52926248df81a427f8a621fcc06cefd7d474faec693a1eb82c']);
my %files;
for my $n (qw(STATEMENT.md PROOF.md WHOLE_REMAINDER_AND_SOURCE.md SOURCE_COMPARISON.md SOURCE_READINGS.md FAILED_TESTS.md COMPUTATION_INDEX.json)) {
 my $b=bytes("$out/$n");
 die "Changed copied file $n" unless $b eq bytes("$stage/authors/A/round06/$n");
 $files{$n}={%{desc("$out/$n")},exact_A06_copy=>JSON::PP::true,unified_diff=>''};
 if(exists $expected{$n}) { die "Frozen identity $n" unless length($b)==$expected{$n}[0] && sha256_hex($b) eq $expected{$n}[1]; }
}
my @ids=qw(49bf9327e2f93d1d 5c672a0e2a039ba2 ca96da6a801f83a9 aa913544e84338bb e134fee5ad2d6fa8 2c98210dc59fde04);
my %deps;
for my $id (@ids) {
 my $native=obj("$out/NATIVE_PREDECESSOR_$id.json");
 my $graph="../../fact_graph/facts/$id.md";
 my $g=bytes($graph);
 copy($graph,"$out/GRAPH_PREDECESSOR_$id.md") or die $!;
 my($s,$p)=$g=~/\n## statement\n(.*?)\n## proof\n(.*?)(?:\n## intuition\n|\z)/s;
 die "Graph sections $id" unless defined $s && defined $p;
 my $ns=encode('UTF-8',$native->{statement});
 my $np=encode('UTF-8',$native->{proof});
 my $sm=no_lf($s) eq $ns;
 my $pm=no_lf($p) eq $np;
 $deps{$id}={graph=>desc($graph),native_statement_bytes=>length($ns),native_proof_bytes=>length($np),graph_statement_exact_after_final_LF=>($sm?JSON::PP::true:JSON::PP::false),graph_proof_exact_after_final_LF=>($pm?JSON::PP::true:JSON::PP::false),predecessors=>$native->{predecessors}};
 die "Predecessor readback mismatch $id" unless $sm && $pm;
}
my $req=obj("$out/NATIVE_REQUEST.json");
die 'Request S mismatch' unless encode('UTF-8',$req->{statement}) eq bytes("$out/STATEMENT.md");
die 'Request P mismatch' unless encode('UTF-8',$req->{proof}) eq bytes("$out/PROOF.md");
die 'Unexpected direct refs' unless ref($req->{external_refs}) eq 'ARRAY' && @{$req->{external_refs}}==0;
my $src=obj("$out/PROOF_ATTEMPT_READBACK.json")->{entry};
die 'Source id mismatch' unless $src->{id} eq $req->{source_id};
die 'Full source evidence mismatch' unless encode('UTF-8',$src->{evidence}) eq bytes("$out/WHOLE_REMAINDER_AND_SOURCE.md");
my $slot=obj("$stage/control/SOLE_REVIEW_SLOT.json");
die 'Review slot conflict' unless $slot->{owner} eq 'stage11r2a round07' && $slot->{max_calls}==1 && $slot->{inflight}==0 && $slot->{state} eq 'A07_ONE_WHOLE_NATIVE_REVIEW_ALLOCATED';
copy("$stage/control/SOLE_REVIEW_SLOT.json","$out/SLOT_PREFLIGHT.json") or die $!;
copy("$stage/control/A07_DISPATCH_RECEIPT.json","$out/DISPATCH_PREFLIGHT.json") or die $!;
copy("$stage/control/ACTOR_REGISTRY_CURRENT.json","$out/ACTOR_RECORD_INHERITED.json") or die $!;
copy("$stage/control/MAIN_FACT_BINDING_C199.json","$out/B08_TERMINAL_PREFLIGHT.json") or die $!;
my %packet;
for my $n (qw(TASK_FROZEN.md DEPENDENCY_AND_SOURCE_AUDIT.md READING_EXPOSURE_LEDGER.md EXACT_DIFFS.md INHERITED_EXTERNAL_SOURCES.json NATIVE_REQUEST.json PROOF_ATTEMPT_REQUEST.json PROOF_ATTEMPT_READBACK.json PROOF_ATTEMPT_RECEIPT.json FACT_SEARCH_PREPARE.json)) {$packet{$n}=desc("$out/$n");}
for my $n (qw(RECONSTRUCTION_FROZEN.md REPORT.md GAPS.md READING_EXPOSURE_LEDGER.md SOURCE_AUDIT.md RESULT.json COMPUTATION_INDEX.json)) {
 die "Independent snapshot $n" unless bytes("$out/independent_snapshot/$n") eq bytes("$stage/independent/A_remainder_01/$n");
 $packet{"independent_snapshot/$n"}=desc("$out/independent_snapshot/$n");
}
my $now=strftime('%Y-%m-%dT%H:%M:%SZ',gmtime);
my $bind={at_utc=>$now,activation=>'20261014T075449Z',worker=>'stage11r2a',round=>7,status=>'FROZEN_BEFORE_ONLY_NATIVE_CALL',source_id=>$req->{source_id},files=>\%files,packet=>\%packet,predecessor_bindings=>\%deps,direct_predecessors=>$req->{predecessors},direct_external_refs=>$req->{external_refs},full_source_evidence_exact=>JSON::PP::true,request_exact=>JSON::PP::true,mathematical_changes=>[],metadata_changes_in_S_P_WHOLE=>[],slot_owner=>$slot->{owner},slot_inflight=>$slot->{inflight},native_fact_submit_calls_so_far=>0,old_original_table_all_zero=>JSON::PP::false,all_required_corrected_and_combined_residuals_zero_is_preserved_evidence=>JSON::PP::true,reader_exception=>'pharos status is role-restricted at worker home; used allocated native dispatch/sole-slot and terminal binding; observed named old checker, B author and verifier PIDs absent. ACTOR_RECORD_INHERITED predates the latest dispatch and is not current liveness.',gm_reader_correction=>'gm_get returns an entry wrapper; initial root-field comparison aborted before submission, then exact entry.evidence readback passed; no second gm_add.',all_pass=>JSON::PP::true};
writej("$out/PREPARE_BINDING.json",$bind);
print $json->encode({at_utc=>$now,all_pass=>JSON::PP::true,source_id=>$req->{source_id},statement_sha256=>$files{'STATEMENT.md'}{sha256},proof_sha256=>$files{'PROOF.md'}{sha256},whole_sha256=>$files{'WHOLE_REMAINDER_AND_SOURCE.md'}{sha256},predecessors=>scalar(@ids),direct_predecessors=>$req->{predecessors},request=>desc("$out/NATIVE_REQUEST.json"),prepare_binding=>desc("$out/PREPARE_BINDING.json")});
