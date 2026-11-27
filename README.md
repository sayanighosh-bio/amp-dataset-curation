# Antimicrobial Peptide Dataset Curation

Historical research portfolio | M.Tech Biotechnology, NIT Durgapur | May 2024

## Research overview

This repository documents the data collection and preprocessing component of Sayani Ghosh's M.Tech dissertation, *Sequence-based analysis of antimicrobial peptide databases to design a novel peptide with potent antibacterial activity*, supervised by Dr. Sudipta Mondal at the National Institute of Technology Durgapur.

The study collected natural and synthetic antimicrobial peptide (AMP) sequence data from the Antimicrobial Peptide Database (APD) and the Data Repository of Antimicrobial Peptides (DRAMP). The corresponding datasets were combined separately and redundant sequences were removed using Microsoft Excel. The processed datasets supported subsequent sequence-composition analyses.

## Reported dataset sizes

| Source / stage | Natural AMP sequences | Synthetic AMP sequences |
| --- | ---: | ---: |
| APD | 3,154 | 13 |
| DRAMP | 4,441 | 1,783 |
| After preprocessing | 5,447 | 1,618 |

Source: dissertation Figure 11 (printed p. 22). These are historical counts, not newly computed results.

![Original dataset preprocessing diagram from the dissertation](figures/figure_11_dataset_preprocessing.png)

*Figure 11, Sayani Ghosh, M.Tech dissertation, 2024, p. 22. Cropped from the supplied dissertation PDF.*

## Repository contents

| Path | Description |
| --- | --- |
| `src/` | Transcribed illustrative Python snippets from Appendix 8.1–8.3 |
| `figures/` | Original thesis figure, extracted from PDF |
| `results/dataset_counts.csv` | Aggregate counts transcribed from Figure 11 |
| `docs/methodology.md` | Historical workflow and limitations |
| `docs/source_notes.md` | Source mapping, references and editorial notes |
| `CITATION.cff` | Dissertation citation metadata |

## Code and reproducibility

The Python files preserve the examples printed in the thesis. They use the Python standard library and are not an automated implementation of the complete historical data-curation workflow. The original source datasets, processed spreadsheets and standalone research scripts are not available in this repository. No new database download, experiment, analysis or regeneration of research results has been performed for this archival edition.

## Citation and provenance

Ghosh, S. (2024). *Sequence-based analysis of antimicrobial peptide databases to design a novel peptide with potent antibacterial activity*. M.Tech dissertation, Department of Biotechnology, National Institute of Technology Durgapur, India. Supervisor: Dr. Sudipta Mondal.

This portfolio edition was organized in November 2026 from the supplied 2024 dissertation. Research authorship is attributed to the dissertation author; the repository contains later transcription and documentation work. See [source notes](docs/source_notes.md) for the distinction.

No new license is granted by this archival edition. Rights in third-party material remain with their respective owners.


## Companion Research Repositories

- [Antimicrobial Peptide Sequence Composition Analysis](https://github.com/sayanighosh-bio/amp-sequence-composition-analysis)
- [Peptide Spaced Residue Analysis](https://github.com/sayanighosh-bio/peptide-spaced-residue-analysis)

[View full academic research portfolio](https://github.com/sayanighosh-bio)
