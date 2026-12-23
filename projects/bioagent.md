# BioAgent

[Back to my profile](../README.md#projects)

<img src="../assets/cards/bioagent.svg" width="480" alt="Schematic: question, design approved by a person, workflow, report">

**Status:** Ongoing, design stage. There is no released code yet.

## Question

Can a language model help a biologist plan and run a bioinformatics analysis without hiding decisions or inventing information about the experiment?

## Planned design

```mermaid
flowchart LR
    A[Research question<br>and metadata] --> B[Proposed<br>experimental design]
    B --> C{Approved<br>by a person?}
    C -- no --> B
    C -- yes --> D[Documented workflow,<br>selected and configured]
    D --> E[Report with methods<br>and versions]
```

- The assistant selects and configures documented tools and workflows. It does not improvise chains of commands.
- A person validates the experimental design before any analysis starts.
- Raw data are not sent to the language model by default.

| Item | Plan |
|:--|:--|
| First test case | Shotgun metagenomics |
| Next domain | Bulk RNA-seq |
| Planned workflow engine | Nextflow with nf-core pipelines |
| My contribution | Specification, design and development, with AI coding assistance |
| Repository | Will be linked here at the first working prototype |
