use strict;
use warnings;
use JSON::PP;
use Digest::SHA qw(sha256_hex);
use POSIX qw(strftime);

# Inventory only: paths arrive on stdin from rg --files in this A07 packet.
my $base='../../stages/20261014T075449Z/authors/A/round07';
my $json=JSON::PP->new->canonical->pretty->utf8;
my @records;
my @sums;
while(my $p=<STDIN>) {
 chomp $p;
 next if $p eq "$base/OUTPUT_INDEX.json" || $p eq "$base/SHA256SUMS";
 open my $f,'<:raw',$p or die "$p: $!"; local $/; my $b=<$f>; close $f;
 my $r=$p; $r=~s/^\Q$base\E\/// or die "Outside A07: $p";
 push @records,{path=>$r,bytes=>length($b),sha256=>sha256_hex($b)};
 push @sums,sha256_hex($b).'  '.$r;
}
@records=sort {$a->{path} cmp $b->{path}} @records;
@sums=sort @sums;
my $v={at_utc=>strftime('%Y-%m-%dT%H:%M:%SZ',gmtime),activation=>'20261014T075449Z',worker=>'stage11r2a',round=>7,whole_object=>'WHOLE_REMAINDER_AND_SOURCE.md',source_id=>'aca8cd226317497f',native_status_authority=>'NATIVE_RECEIPT.json plus NATIVE_BINDING.json',no_automatic_follow_on=>JSON::PP::true,files=>\@records,index_excludes=>['OUTPUT_INDEX.json','SHA256SUMS']};
open my $ix,'>:raw',"$base/OUTPUT_INDEX.json" or die $!;
my $ib=$json->encode($v); print $ix $ib; close $ix;
push @sums,sha256_hex($ib).'  OUTPUT_INDEX.json';
open my $sf,'>:raw',"$base/SHA256SUMS" or die $!; print $sf join("\n",@sums),"\n";close $sf;
print $json->encode({inventory_entries=>scalar(@records),checksum_entries=>scalar(@sums),index_sha256=>sha256_hex($ib),index_bytes=>length($ib)});
