# BioPython Entrez

# Here is the general process fo starting to work with Bio.Entrez
# import the module
from Bio import Entrez

# set your email (use your email not my email)
Entrez.email = "brant@lsu.edu"

# if we need a list of databases we can run:
entrez_db = Entrez.einfo() # this only runs the query

# now we need to view the results
result = Entrez.read(entrez_db)
print(result)


# Pubmed - Bluebird

esearch_query = Entrez.esearch(
    db="pubmed",
    term="sialia sialis[orgn]"
)
esearch_result = Entrez.read(esearch_query)
print(esearch_result)
# we have the list of the first 25 pubs, so let's get those details
for iden in esearch_result['IdList']:
    pubmed_entry = Entrez.efetch(
        db="pubmed",
        id=iden
    )
    result = Entrez.read(pubmed_entry)
    print(result)
    break

# the results are super highly nested - let's
# take a look at just this one
type(result)
result.keys()
result['PubmedArticle']
# so we can start digging down into this:
type(result['PubmedArticle'])
# hmmm - take a look at the list
result['PubmedArticle'][0]
type(result['PubmedArticle'][0])
# ok - so now check the keys...
result['PubmedArticle'][0].keys()
# let's look at each of these...
result['PubmedArticle'][0]['MedlineCitation']
result['PubmedArticle'][0]['PubmedData']
# so the meat of the citation is in MedlineCitation
# what is this MedlineCitation
type(result['PubmedArticle'][0]['MedlineCitation'])
# ok - so:
result['PubmedArticle'][0]['MedlineCitation'].keys()
# you sort of get the point...
# eventually, you get to items you want like:
result['PubmedArticle'][0]['MedlineCitation']['Article']['ArticleTitle']

# so let's go back to our loop:
for iden in esearch_result['IdList']:
    pubmed_entry = Entrez.efetch(
        db="pubmed",
        id=iden
    )
    result = Entrez.read(pubmed_entry)
    title = result['PubmedArticle'][0]['MedlineCitation']['Article']['ArticleTitle']
    print(title, "\n---")
    #break

# Nucleotide - Bluebird
# to find sequence records, we need to look up the taxonomy
# identifier for a give organism:
esearch_query = Entrez.esearch(db="taxonomy", term="sialia sialis[orgn]")
esearch_result = Entrez.read(esearch_query)
# this is a little confusing because it returns two results...
# let's take a quick look at the taxonomy page
# https://www.ncbi.nlm.nih.gov/datasets/taxonomy/browser/?taxon=172413
#
# the way we structured our query returns everything with this taxon name
# but we can chagne the query to restrict that:
esearch_query = Entrez.esearch(db="taxonomy", term='"Sialia sialis"[Scientific Name]')
# note the nested quotes...
esearch_result = Entrez.read(esearch_query)
# we need to extract the IdList
taxid = esearch_result['IdList'][0]
# now with taxid, we can query the nucleotide database... but we have to
# structure that query correctly:
query = "txid{}".format(taxid)
genbank_entries = Entrez.esearch(db="nucleotide", term=query)
# we ran the query, so let's get the data:
esearch_result = Entrez.read(genbank_entries)
print(esearch_result)

# we can extract the IdList
bb_seq_id = esearch_result['IdList']
# notice here that we have to switch to Entrez.efetch...
# it's because we're requesting sequence data...
for record in bb_seq_id:
    genbank_entry = Entrez.efetch(db="nucleotide", id=record)
    data = Entrez.read(genbank_entry)
    break

# that doesn't work, because with efetch, you MUST specify how
# you want the results returned (confusing, i know...)
for record in bb_seq_id:
    genbank_entry = Entrez.efetch(db="nucleotide", id=record, retmode="xml")
    data = Entrez.read(genbank_entry)
    break

# again, to get to the meat of the data, we have to drill into the results:
type(data)
len(data)
data[0]
data[0].keys()
data[0]['GBSeq_locus']
data[0]['GBSeq_length']
data[0]['GBSeq_taxonomy']


# we can also change some aspects of the mode of our search:
for record in bb_seq_id:
    genbank_record = Entrez.efetch(db="nucleotide", id=record, rettype="gb", retmode="text")
    break

record = SeqIO.read(genbank_record, 'genbank')