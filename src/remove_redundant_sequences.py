# Source: Sayani Ghosh, M.Tech thesis (2024), Appendix 8.1, p. 46.
# Transcribed example; wrapped PDF comments rejoined.

# Sample list of sequences
sequences = ["A", "B", "A", "C", "B", "A", "D", "D", "E"]

# Create an empty list to store unique sequences
unique_sequences = []

# Iterate through the original list and add sequences to the unique list if they are not already present
for sequence in sequences:
    if sequence not in unique_sequences:
        unique_sequences.append(sequence)

# The unique_sequences list now contains the unique sequences without repetitions
print(unique_sequences)
