#!/usr/bin/perl
# Convert the GNU Rocket tracks of the demo to the format of librocket 0.11:
# - the number of keys was saved as a 64-bit size_t: keep its 4 low bytes only;
# - the name of the track is encoded in the file name (':' becomes '-3A').
# Usage: convert-tracks.pl DIRECTORY
#
# Written by Claude Opus 5.5 <noreply@anthropic.com>, reviewed by Nicolas HOUDELOT.
use strict;
use warnings;

my $dir = shift or die "usage: $0 DIRECTORY\n";
my @tracks = glob("$dir/sync_*.track");
die "no track found in $dir\n" unless @tracks;

for my $file (@tracks) {
    open(my $in, '<:raw', $file) or die "$file: $!\n";
    my $data = do { local $/; <$in> };
    close($in);

    my $keys = unpack('V', $data);
    # 8 bytes of header, then row (4), value (4) and type (1) for each key
    die "$file: unexpected size\n" unless length($data) == 8 + 9 * $keys;
    substr($data, 4, 4) = '';

    my ($name) = $file =~ m{/sync_([^/]*)\.track$};
    $name =~ s{([^A-Za-z0-9._])}{sprintf('-%02X', ord($1))}ge;
    unlink($file) or die "$file: $!\n";
    my $new = "$dir/sync_$name.track";
    open(my $out, '>:raw', $new) or die "$new: $!\n";
    print {$out} $data;
    close($out) or die "$new: $!\n";
    chmod(0644, $new);
}
