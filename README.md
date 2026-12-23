<!-- Lines marked "EDIT" are the ones to check or complete. They are invisible on the page. -->

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/banner-mobile.svg">
  <img src="assets/banner.svg" width="100%" alt="Nouara Aid. Bioinformatician, Computational Biology, Genomics and Metagenomics. The banner is a genome browser view with a DNA sequence, its coverage, and aligned short and long reads.">
</picture>
</p>

I am an early-career bioinformatician. I analyse sequencing data to study microbial communities and genomes, with a particular interest in microbiomes, human disease and reproducible workflows.

**[LinkedIn](https://www.linkedin.com/in/nouaraaid)** &nbsp;·&nbsp; **[Email](mailto:nouaraaid@gmail.com)** &nbsp;·&nbsp; **[Projects](#projects)** &nbsp;·&nbsp; **[Research experience](#research-experience)** &nbsp;·&nbsp; **[Toolbox](#technical-toolbox)**
<!-- EDIT: add ORCID, a personal site or a CV link here once you have one. -->

## About me

I'm a **Bioinformatician** holding a Master's degree in Bioinformatics from **Nantes Université**, passionate about applying computational methods to biological and biomedical research.

 **Research Interests**: Computational biology, bioinformatics, multi-omics & data science.

 **Goal**: Building reproducible analytical workflows and computational tools to explore complex biological data.

## Technical toolbox

**Used in my research internships**

| Area | Tools and data |
|:--|:--|
| Programming | `Python` `R` `Bash` |
| Metagenomics | [`Kraken2`](https://github.com/DerrickWood/kraken2) [`Bracken`](https://github.com/jenniferlu717/Bracken) [`Simka`](https://github.com/GATB/simka) |
| Human genomics | [`kGWASflow`](https://github.com/akcorut/kGWASflow) [`Samtools`](https://github.com/samtools/samtools) [`BCFtools`](https://github.com/samtools/bcftools) |
| Workflows and computing | [`Snakemake`](https://github.com/snakemake/snakemake) `Linux` `HPC` `SLURM` |
| Sequencing data | `Illumina` `PacBio HiFi` (first exposure) |

**Methods I have applied**

Metagenomic and microbial community analysis · alpha and beta diversity · PCoA · PERMANOVA · gene catalogue construction · functional annotation · k-mer-based association analysis

**Currently learning**

Nextflow · Docker · Apptainer · Git and GitHub Actions · single-cell analysis · multi-omics workflows

## Projects

Each card opens a page with the question, data, methods and my contribution. Boxes in the top corner show the status: filled for completed, partly filled for ongoing, empty for planned.

### 01 Research experience

<p>
  <a href="projects/rhizosphere-microbiome.md"><img src="assets/cards/rhizosphere-microbiome.svg" width="410" alt="Plant Rhizosphere Microbiome Analysis. Completed. M2 internship at US2B, Nantes Université."></a>
  <a href="projects/kmer-association.md"><img src="assets/cards/kmer-association.svg" width="410" alt="k-mer-Based Genomic Association Analysis. Completed. M1 internship at the Institut du Thorax."></a>
</p>

| Project | [Plant rhizosphere microbiome analysis](projects/rhizosphere-microbiome.md) |
|:--|:--|
| Question | How do glucosinolate- and strigolactone-related pathways influence the composition and diversity of the *Arabidopsis thaliana* rhizosphere microbiome? |
| Data | Illumina metagenomes, with some PacBio HiFi long reads |
| Methods | Kraken2, Bracken, Simka, diversity analysis, PCoA, PERMANOVA, gene catalogue, functional annotation |
| My part | Metagenomic data processing and microbial community analysis; taxonomic profiling, diversity analysis and statistical comparisons across experimental conditions, with contributions to gene catalogue construction and functional annotation. |
| Code | Not public: laboratory project |

| Project | [k-mer-based genomic association analysis](projects/kmer-association.md) |
|:--|:--|
| Question | Can k-mers, used directly instead of called variants, help find sequence associated with Brugada syndrome? |
| Data | Human genomic sequencing data (FASTQ, CRAM) |
| Methods | kGWASflow, Snakemake, Samtools, BCFtools, SLURM |
| My part | Data processing and k-mer association workflow runs on an HPC cluster |
| Code | Not public: laboratory project on human data |

### 02 Independent projects

<p>
  <a href="projects/skin-microbiome.md"><img src="assets/cards/skin-microbiome.svg" width="410" alt="Skin Microbiome and Inflammation. Planned. Public data, dataset to be selected."></a>
  <a href="projects/gut-microbiome.md"><img src="assets/cards/gut-microbiome.svg" width="410" alt="Gut Microbiome and Metabolic Health. Planned. Public data, dataset to be selected."></a>
</p>

Both are planned and have no results yet. I will fix the biological question, the public dataset and the statistical design before writing the pipeline.

### 03 Software and tools

<p>
  <a href="projects/bioagent.md"><img src="assets/cards/bioagent.svg" width="410" alt="BioAgent, AI-assisted bioinformatics analysis. Ongoing, design stage, no released code yet."></a>
</p>

**[BioAgent](projects/bioagent.md)** is a research and analysis assistant that I am designing. It should help choose and configure documented workflows, while a person approves the experimental design and the important decisions. Shotgun metagenomics is the first test case.

### 04 Computational biology experiments

A place for small, reproducible exercises: NGS data exploration, statistical analysis, pipeline building, and first steps in single-cell and multi-omics. The first ones are planned, and each will be linked here when it can be run from start to finish.

## Research experience

| | M2 internship | M1 internship |
|:--|:--|:--|
| **Laboratory** | US2B, Nantes Université | Institut du Thorax |
| **Field** | Microbiome, metagenomics | Human genomics |
| **System** | *Arabidopsis thaliana* rhizosphere | Brugada syndrome |
| **Design** | Col-0, gKO and sKO plants, bare soil control | k-mer-based association analysis |
| **Computing** | R, Python, Bash, Snakemake, HPC | Snakemake, Linux, HPC, SLURM |

<sub>Col-0: wild type. gKO: glucosinolate-deficient mutant. sKO: strigolactone-deficient mutant.</sub>
<!-- EDIT: add the exact dates of each internship if you want them shown. -->

## Currently exploring

- **Sequencing data:** NGS analysis with short and long reads
- **Reproducibility:** workflow development and containers
- **New data types:** single-cell and multi-omics integration
- **AI-assisted analysis:** where it helps, and where a person must decide

Beyond my internships, I would like to work on host–microbiome interactions, particularly the gut microbiome and nutrition, and the skin microbiome in acne and inflammation.

## GitHub activity

<p>
  <img src="profile/top-langs.svg" width="410" alt="Programming languages used in my public repositories">
  <img src="profile/stats.svg" width="410" alt="Summary of my public GitHub activity">
</p>

## Contact

France &nbsp;·&nbsp; [nouaraaid@gmail.com](mailto:nouaraaid@gmail.com) &nbsp;·&nbsp; [linkedin.com/in/nouaraaid](https://www.linkedin.com/in/nouaraaid)

<sub>The reference track in the banner is my name written in DNA, two bits per base (A=00, C=01, G=10, T=11), and the coverage is counted from the reads drawn below it. Everything is drawn by [one Python script](scripts/build_visuals.py). Code is under the [MIT License](LICENSE).</sub>
