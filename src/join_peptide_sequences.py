# Source: Sayani Ghosh, M.Tech thesis (2024), Appendix 8.3, pp. 46–47.
# Transcribed example for amino acid composition (AAC) only.

multi_line_string = """ MKLSVAGFLAFLAAVAAVPA
MSKIFITWLISFLISIFALV
"""

single_line_string = ''.join(multi_line_string.strip().split('\n'))

print(single_line_string)
