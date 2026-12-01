# BioPython 2

from Bio import SeqIO

# Rememer that we were discussing how to read different sequence
# files.  The basic gist of things is that if you only have one
# sequence to read, you can do something like:

with open('one_sequence.fasta', 'r') as infile:
    record = SeqIO.read(infile, 'fasta')

# and then the sequence in that file become available as "record"
# you can take a look at that:
record
record.id
record.description
record.seq


# if we have more than one sequence, we can open the file containing
# multiple sequences and iterate over those:
with open("my_file.fasta", "r") as infile:
    for record in SeqIO.parse(infile, 'fasta'):
        # now, for every sequence, do stuff
        print(record)
        print("\n")
# since this will iterate over all sequences
# record now hold the *last* sequence in the file.

# what is this sequence object that gets created
# and that we call "record"
# let's look at it:
record

# we can access the sequence data like so:
record.seq

# but we can access the other attributes, as well:
record.id
record.name
record.description

# sequence records also have a "format" method, so you can
# change their output format:
record.format("fasta")

# and if we want to see what that looks like when printed to the screen:
print(record.format("fasta"))

# and if we want some other type of format, we change the format specifier.
# that said, the new format has to make sense for the data type. So:
print(record.format("tab"))

# we can also read data like fastq files:
with open('my_file.fastq', 'r') as infile:
    for fastq in SeqIO.parse(infile, "fastq"):
        print(fastq)
        print("\n")


# fastq files are very similar to fasta files... except
# they also carry quality annotation for each base:
fastq.id
fastq.seq
fastq.letter_annotations


# We can write sequences out:
from Bio import Seq
from Bio import SeqRecord
from Bio import SeqIO

seq_string = 'ACGTACGT'
seq_object = Seq.Seq(seq_string)
seq_record = SeqRecord.SeqRecord(
    seq_object, 
    id="my_first_seq",
    name="",
    description=""
)

with open('my_first_file.fasta', 'w') as outfile:
    outfile.write(seq_record.format('fasta'))


# here is a pretty commong programming pattern
# that converts a fastq to a fasta
with open('my_file.fastq', 'r') as fq:
    with open('my_converted_file.fasta', 'w') as fa:
        for record in SeqIO.parse(fq, 'fastq'):
            fa.write(record.format('fasta'))