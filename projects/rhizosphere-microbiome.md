# Plant rhizosphere microbiome analysis

[Back to my profile](../README.md#projects)

<img src="../assets/cards/rhizosphere-microbiome.svg" width="480" alt="The four conditions: bare soil, Col-0, gKO and sKO">

**Status:** Completed, M2 internship at US2B, Nantes Université

## Question

Plants release compounds through their roots, and these can influence the microbes that live around them. This project looked at how plant genotype, root exudates and rhizosphere communities relate to each other in *Arabidopsis thaliana*, focusing on the glucosinolate and strigolactone pathways.

## Design

| Condition | Description |
|:--|:--|
| Col-0 | Wild-type *Arabidopsis thaliana* |
| gKO | Glucosinolate-deficient mutant |
| sKO | Strigolactone-deficient mutant |
| Bare soil | Control without a plant |

## Data and methods

The data were Illumina metagenomes. The project also gave me a first exposure to PacBio HiFi long reads.

```mermaid
flowchart LR
    A[Metagenomic reads] --> B[Kraken2 and Bracken<br>taxonomic profiles]
    A --> C[Simka<br>k-mer distances]
    B --> D[Alpha and beta diversity]
    C --> E[PCoA and PERMANOVA]
    D --> E
    A --> F[Gene catalogue]
    F --> G[Functional annotation]
```

**Tools:** Kraken2, Bracken, Simka, Snakemake, R, Python, Bash, Linux and HPC

## My contribution

- Analysed taxonomic profiles and compared communities between conditions
- Worked on the gene catalogue and its functional annotation
- Wrote analysis scripts in R, Python and Bash, and ran the work on an HPC cluster

## Code and results

This was a laboratory project, so its data, code and results are not published here. I will add links if they become public.
