# k-mer-based genomic association analysis

[Back to my profile](../README.md#projects)

<img src="../assets/cards/kmer-association.svg" width="480" alt="Schematic: a sequence is cut into k-mers, then each k-mer is recorded as present or absent in each sample">

**Status:** Completed, M1 internship at the Institut du Thorax

## Question

Brugada syndrome is an inherited heart rhythm disorder. Association studies usually test variants called against a reference genome. A k-mer approach instead tests short sequences taken directly from the reads, which can include sequence that is missing from the reference. This project applied that approach in the context of Brugada syndrome.

## Data and methods

Human genomic sequencing data in FASTQ and CRAM format.

```mermaid
flowchart LR
    A[FASTQ and CRAM files] --> B[Processing with<br>Samtools and BCFtools]
    B --> C[k-mer counting and<br>presence/absence table]
    C --> D[k-mer association test]
```

**Tools:** kGWASflow, Snakemake, Samtools, BCFtools, Linux, HPC and SLURM

## My contribution

- Processed genomic data files on an HPC cluster
- Worked with kGWASflow, a Snakemake workflow for k-mer-based association
- Submitted and followed jobs with SLURM

The internship introduced me to association analysis. I do not present it as expertise in population or statistical genetics.

## Code and results

The project used human data and belongs to the laboratory, so nothing from it is shared here.
