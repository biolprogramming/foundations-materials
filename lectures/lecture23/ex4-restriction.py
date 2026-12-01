# Restriction

# BioPython also has useful packages for dealing with
# restriction enzymes:
from Bio import Restriction
# we can take a look at the enzymes
dir(Restriction)
# and for particular enzymes we can look up details:
dir(Restriction.EcoRI)
# and we can use some of these methods to give us addl. details:
Restriction.EcoRI.all_suppliers()

# we can also find out details on the enzyme itself:

# cut site:
Restriction.EcoRI.elucidate()

# blunt or overhang:
Restriction.EcoRI.is_blunt()

# optimal temp:
Restriction.EcoRI.opt_temp

# is there a 5' overhang?
Restriction.EcoRI.is_5overhang()

# is there a 3' overhang:
Restriction.EcoRI.is_3overhang()

# we can perform "virtual digestions"
from Bio import SeqIO
record = SeqIO.read("long_sequence.fasta", "fasta")
# see some details:
print(record)

# does EcoRI cut:
Restriction.EcoRI.search(record.seq)

# how about XPSI
Restriction.XspI.search(record.seq)
# where does it cut?
Restriction.XspI.site
# how does it cut?
Restriction.XspI.elucidate()
# show us the pieces that we get cutting w/ XspI
Restriction.XspI.catalyse(record.seq)

# we can run digests using batches of enzymes (versus 1 above):
my_batch = Restriction.RestrictionBatch(['XspI', 'SspI'])
my_batch.search(record.seq)
# but there is no catalyze for a batch of enzymes:
my_batch.catalyse(record.seq)

# we can restrict the batch by supplier:
Restriction.RestrictionBatch.show_codes()

# so let's get all enzymes from NEB:
my_batch = Restriction.RestrictionBatch(first=[], suppliers="N")
# let's see whats in here:
my_batch
# now let's see which of these enzymes digest this sequence...
my_batch.search(record.seq)
