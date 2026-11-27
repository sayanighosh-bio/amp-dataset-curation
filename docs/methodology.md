# Historical methodology

Source: dissertation Sections 4.1.1, 4.2.1 and 5.1 (printed pp. 16–17 and 21–22).

1. Identify APD and DRAMP as data sources. The dissertation records access on 6 October 2023.
2. Download natural and synthetic AMP sequence datasets in XLSX format.
3. Combine the two natural AMP datasets into one spreadsheet and remove duplicate sequences using Excel's Remove Duplicates feature on the sequence column.
4. Repeat the same process for the synthetic AMP datasets.
5. Retain the resulting natural and synthetic sequence collections for downstream analyses.

## Appendix examples

The three scripts illustrate exact duplicate removal on a sample list, FASTA header removal on a short example, and joining sequence lines for AAC analysis. The dissertation describes the actual merging and duplicate removal in Excel; these snippets do not establish that the full dataset was curated by Python.

## Limitations

- Original historical datasets and spreadsheets are unavailable for this portfolio edition.
- The reported aggregate counts have been transcribed, not recomputed.
- The FASTA header example is not a general record parser.
- Joining sequence lines is included as an AAC example only; it is not suitable for counting adjacent residues across distinct peptide records.
- The full historical preprocessing cannot be independently reproduced from the supplied PDF alone.
