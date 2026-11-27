# Source: Sayani Ghosh, M.Tech thesis (2024), Appendix 8.2, p. 46.
# Transcribed example; not a full FASTA parser.

def remove_fasta_intro(fasta_string):
    lines = fasta_string.split('\n')
    sequence_lines = [line for line in lines if not line.startswith('>')]
    cleaned_sequence = '\n'.join(sequence_lines)
    return cleaned_sequence

fasta_sequence = '''>AMP1
MKLSVAGFLAFLAAVAAVPA
>AMP2
MSKIFITWLISFLISIFALV'''

cleaned_sequence = remove_fasta_intro(fasta_sequence)
print(cleaned_sequence)
