use strict;
use warnings;
use JSON::PP;
use Digest::SHA qw(sha256_hex);
use Encode qw(encode);
use POSIX qw(strftime);

# Exact file/receipt binding only, not mathematical computation.
my $out='../../stages/20261014T075449Z/authors/A/round07';
my $id='19b5305b7bbd1e8b';
my $run='20261014T141341Z_88d853339ae1';
my $json=JSON::PP->new->canonical->pretty->utf8;
sub bytes {my($p)=@_;open my $f,'<:raw',$p or die "$p: $!";local $/;return <$f>;}
sub obj {return $json->decode(bytes($_[0]));}
sub desc {my($p)=@_;my $b=bytes($p);return {bytes=>length($b),sha256=>sha256_hex($b)};}
sub no_lf {my($s)=@_;$s=~s/\n+\z//;return $s;}
sub u8 {return encode('UTF-8',$_[0]);}
sub equal_json {return $json->encode($_[0]) eq $json->encode($_[1]);}
my $raw=obj("$out/NATIVE_RECEIPT.json");
my $rc=$raw->{structuredContent}{result};
die 'Missing native structured receipt' unless ref($rc) eq 'HASH';
my $req=obj("$out/NATIVE_REQUEST.json");
my $fact=obj("$out/NATIVE_FACT_GET.json");
my $verdict=obj("$out/NATIVE_VERDICT.json");
my $ev=obj("$out/NATIVE_VERIFICATION_GM.json")->{entry};
my $src=obj("$out/NATIVE_SOURCE_GET.json")->{entry};
my $g=bytes("../../fact_graph/facts/$id.md");
my $log=bytes("../../verifier/runs/$run/log.md");
my $s=bytes("$out/STATEMENT.md");
my $p=bytes("$out/PROOF.md");
my $w=bytes("$out/WHOLE_REMAINDER_AND_SOURCE.md");
my($gs,$gp)=$g=~/\n## statement\n(.*?)\n## proof\n(.*?)(?:\n## intuition\n|\z)/s;
die 'Missing actual graph sections' unless defined $gs && defined $gp;
my($pred)=$g=~/^predecessors: \[([^\n]*)\]$/m;
my @pred=split /,\s*/,$pred;
my $ns=u8($fact->{statement});my $np=u8($fact->{proof});
my %c=(
 accepted=>$rc->{accepted}?1:0,
 verdict_correct=>($verdict->{verdict} eq 'correct' && $ev->{verdict} eq 'correct')?1:0,
 nonempty_exact_fact_id=>($rc->{fact_id} eq $id && $fact->{fact_id} eq $id && $ev->{fact_id} eq $id)?1:0,
 no_write_error=>(!$rc->{write_error} && !$ev->{write_error})?1:0,
 critical_errors_empty=>(@{$verdict->{verification_report}{critical_errors}}==0)?1:0,
 gaps_empty=>(@{$verdict->{verification_report}{gaps}}==0)?1:0,
 repair_hints_empty=>($verdict->{repair_hints} eq '')?1:0,
 request_statement_exact=>(u8($req->{statement}) eq $s)?1:0,
 request_proof_exact=>(u8($req->{proof}) eq $p)?1:0,
 native_statement_final_LF_only=>($ns."\n" eq $s)?1:0,
 native_proof_final_LF_only=>($np."\n" eq $p)?1:0,
 actual_graph_statement_exact=>(no_lf($gs) eq $ns)?1:0,
 actual_graph_proof_exact=>(no_lf($gp) eq $np)?1:0,
 native_predecessors_exact=>equal_json($fact->{predecessors},$req->{predecessors})?1:0,
 graph_predecessors_exact=>equal_json(\@pred,$req->{predecessors})?1:0,
 native_glossary_exact=>equal_json($fact->{glossary_introduces},$req->{glossary_introduces})?1:0,
 graph_empty_glossary_explicit=>($g=~/^glossary_introduces: \{\}$/m)?1:0,
 graph_empty_external_refs_explicit=>($g=~/^external_refs: \[\]$/m)?1:0,
 request_empty_external_refs=>equal_json($req->{external_refs},[])?1:0,
 actual_graph_copy_exact=>($g eq bytes("$out/ACCEPTED_GRAPH.md"))?1:0,
 full_log_copy_exact=>($log eq bytes("$out/VERIFIER_LOG_FULL.md"))?1:0,
 full_statement_in_native_log=>(index($log,$s)>=0)?1:0,
 full_proof_in_native_log=>(index($log,$p)>=0)?1:0,
 terminal_verdict_in_full_log=>(index($log,bytes("$out/NATIVE_VERDICT.json"))>=0)?1:0,
 native_verdict_copy_exact=>(bytes("$out/NATIVE_VERDICT.json") eq bytes("../../verifier/runs/$run/verification.json"))?1:0,
 source_id_exact=>($src->{id} eq $req->{source_id} && $ev->{links}{source_id} eq $req->{source_id})?1:0,
 full_source_evidence_exact=>(u8($src->{evidence}) eq $w)?1:0,
 auto_verification_claim_exact=>(u8($ev->{claim}) eq $s)?1:0,
 auto_verification_predecessors_exact=>equal_json($ev->{links}{predecessors},$req->{predecessors})?1:0,
 auto_verification_report_exact=>equal_json($ev->{verification_report},$verdict->{verification_report})?1:0,
 original_A06_statement_unchanged=>($s eq bytes('../../stages/20261014T075449Z/authors/A/round06/STATEMENT.md'))?1:0,
 original_A06_proof_unchanged=>($p eq bytes('../../stages/20261014T075449Z/authors/A/round06/PROOF.md'))?1:0,
 original_A06_whole_unchanged=>($w eq bytes('../../stages/20261014T075449Z/authors/A/round06/WHOLE_REMAINDER_AND_SOURCE.md'))?1:0
);
for my $pid (qw(49bf9327e2f93d1d 5c672a0e2a039ba2 ca96da6a801f83a9 aa913544e84338bb e134fee5ad2d6fa8 2c98210dc59fde04)) {
 $c{"predecessor_unchanged_$pid"}=bytes("../../fact_graph/facts/$pid.md") eq bytes("$out/GRAPH_PREDECESSOR_$pid.md")?1:0;
}
my @failed=sort grep {!$c{$_}} keys %c;
my %checks=map {$_=>($c{$_}?JSON::PP::true:JSON::PP::false)} keys %c;
my $now=strftime('%Y-%m-%dT%H:%M:%SZ',gmtime);
my $binding={at_utc=>$now,accepted=>($c{accepted}?JSON::PP::true:JSON::PP::false),verdict=>$verdict->{verdict},fact_id=>$id,source_id=>$req->{source_id},verification_entry_id=>$ev->{id},run=>$run,verify_log=>$rc->{verify_log},calls=>1,retries=>0,checks=>\%checks,failed_checks=>\@failed,all_pass=>(@failed?JSON::PP::false:JSON::PP::true),statement=>desc("$out/STATEMENT.md"),proof=>desc("$out/PROOF.md"),whole=>desc("$out/WHOLE_REMAINDER_AND_SOURCE.md"),graph=>desc("$out/ACCEPTED_GRAPH.md"),log=>{%{desc("$out/VERIFIER_LOG_FULL.md")},lines=>scalar(()=$log=~/\n/g),statement_offset_bytes=>index($log,$s),proof_offset_bytes=>index($log,$p)},request=>desc("$out/NATIVE_REQUEST.json"),native_final_LF_removed=>{statement=>length($s)-length($ns),proof=>length($p)-length($np)},direct_predecessors=>$req->{predecessors},external_refs=>$req->{external_refs},source_record_actual_status=>$src->{status},source_record_actual_fact_id=>$src->{fact_id},source_linkage_note=>'Native fact_submit leaves the original proof_attempt status unverified and fact_id null. The separate automatic verification entry links its exact source_id to the accepted fact. No manual promotion or source rewriting was performed.',reading_scope=>'Full verifier log copied and byte-bound; exact entire S/P located in it. Header, terminal report and summary read. No fresh line-by-line semantic rereading of all 8694 log lines is claimed. Full original-source audit and author/checker exposure ledgers retained.',instruction_exception=>'Initial own local_memory tail read is disclosed in READING_ADDENDUM.md; no sibling memory or mathematical reliance.',scope=>'Entire Delta=0 finite rational identity plus exact necessary actual-source consumer at D0/P-zero orthogonal nowhere-zero-twist scope. All-zero and discrete nonzero alternatives remain; general N/X/CB/SC remain OPEN.'};
open my $bf,'>:raw',"$out/NATIVE_BINDING.json" or die $!;print $bf $json->encode($binding);close $bf;
print $json->encode({at_utc=>$now,all_pass=>$binding->{all_pass},failed_checks=>\@failed,fact_id=>$id,verdict=>$verdict->{verdict},graph=>$binding->{graph},log=>$binding->{log},native_final_LF_removed=>$binding->{native_final_LF_removed},binding=>desc("$out/NATIVE_BINDING.json")});
exit(@failed?1:0);
