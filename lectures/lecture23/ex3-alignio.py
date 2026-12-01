# Alignments

# We can also use biopython to read and manipulate DNA alignment
# data. E.g. if we have one alignment we want to read:

from Bio import AlignIO

aln_nexus = AlignIO.read("sparrow.nexus", "nexus")
aln_nexus

aln_fasta = AlignIO.read("sparrow.fasta", "fasta")
aln_fasta

aln_phylip = AlignIO.read("sparrow.phylip", "phylip-relaxed")
aln_phylip

# note that once you have read an alignment into a variable
# the format no longer matters - Biopython normalizes the
# alignment to a standard format.

# AlignIO objects are composed of sequence records (one for each)
# individual in the alignment, so we can iterate over those:
for record in aln_nexus:
    # can we "print" but we can also print the
    # __str__ attribute of the record, which
    # shows it's strcture
    print(record.__str__)



# we can do things like get alignment length:
aln = AlignIO.read("sparrow.nexus", "nexus")
aln.get_alignment_length()
# how is this different than len(aln)?
len(aln)
# return a list of all sequences (versus iterating over them)
aln.get_all_seqs()

# add a sequence record, if we have one.  first we have to create
# the sequence record:
from Bio import Seq
from Bio import SeqRecord

seq_string = 'N' * aln.get_alignment_length()
seq_object = Seq.Seq(seq_string)
seq_record = SeqRecord.SeqRecord(
    seq_object, 
    id="bob_the_sparrow",
    name="",
    description=""
)

# now we can add it
aln.append(seq_record)
# now take a look at:
print(aln)

# if we have lots of sequences we want to add, we can
# add a list of them:
aln.extend([seq_record, seq_record, seq_record])
print(aln[25:])

# and just like sequence records, we can convert the format
# of alignments to whatever we want, e.g.:
aln = AlignIO.read("sparrow.nexus", "nexus")
# you can use "format" method
format(aln, "fasta")
# or you can use an f-string
f"{aln:phylip-relaxed}"

# you can slice alignments - this gets first 3 rows:
print(aln[0:3])
# this gets first 3 columns
print(aln[: , 0:3])
# this gets first 3 rows and first 3 columns
print(aln[0:3 , 0:3])

# here is a way to read in an alignment, select some rows/columns
# and write that out in a different format:
aln = AlignIO.read('sparrow.nexus', 'nexus')
short_aln = aln[0:10, 0:25]

with open('my_short_align.phylip', 'w') as outfile:
    AlignIO.write(short_aln, outfile, 'phylip')

# or, if you didn't want to shorten, but just convert format:
aln = AlignIO.read('sparrow.nexus', 'nexus')
with open('my_short_align.phylip', 'w') as outfile:
    AlignIO.write(short_aln, outfile, 'phylip')