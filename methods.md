---
layout: default
title: Methods
nav_order: 5
---

# PennLINC Writing Style Guide: Methods
{: .no_toc}

*Updated 2026-12-18*

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

## Purpose

- Methods tell the reader what was done and *why*. This should be presented in enough detail to judge the analysis and to re-implement it independently. They are a scientific description, not instructions for running the code: those instructions belong in the project's replication guide (see below).

## Methods versus the replication guide

- Every PennLINC paper has two descriptions of the work, and each has its own job. The Methods say what was done and why. The replication guide (the project's GitHub Pages site, made from PennLINC/paper-template) says how to run the code, step by step.

- What goes in the Methods: the sample and how it was built, the measures, the models, the tests, every choice that could change a result and the reason for it, and tool names with versions. Write for an outside scientist with no access to our cluster.

- What goes in the replication guide: script and notebook names, the order to run them, CUBIC paths, directory layout, containers and environments, config files, job submission commands, runtime notes and credits for borrowed code. Write for a lab member with the repository open.

- Keep them consistent. Sample sizes, parameters and versions must match between the Methods, the replication guide and the released code. When they disagree, fix whichever is wrong before submission.

## General principles

- Mirror the Results. Describe analyses in the same order as the Results and with the same locked terms, so a reader can jump from a finding to how it was tested. Methods subheadings are plain labels ("Sample construction", "Developmental models"), not claims.

- Open each subsection with its purpose and accompanying rationale. The methods describe your thought process, not only what you did. One sentence at the start of a subsection should define what question the analysis answers; the steps follow. Lab example: "To evaluate whether age effects were enriched in superficial tract regions compared to deep regions of each tract, we adapted recently developed tools for network enrichment significance testing (NEST)..." (Luo 2026, *Nature Communications*).

- Justify every choice a reviewer might question, such as a threshold, parameter, atlas or covariate. One clause is usually enough. Lab example: "A value of k = 3 was chosen over higher values (i.e., k = 4–6) given that this basis complexity resulted in the lowest model Akaike information criterion (AIC) for the majority of cortical regions." (Sydnor 2023, *Nature Neuroscience*). Give the reason at the point of the choice, not only in the Discussion's limitations. Do not name the objection with a loaded word ("may appear arbitrary"), which plants the worry; state the choice and the reason.

- Describe the decision, not the command. Name each tool with its version, give the parameters that affect results and cite the method paper. Leave script names, flags, config files and file paths to the replication guide. For lab pipelines (fMRIPrep, QSIPrep, XCP-D, ASLPrep), adapt and smooth the boilerplate the pipeline generates, which is written to be reused but often not publication-quality.

- "As previously described" needs a summary. Give one or two sentences on what was done before the citation, so the paper stands on its own.

- If a method is new to many readers, add one plain sentence on what it assumes, or cite an accessible tutorial where they can learn it.

- Avoid engineering-style citation call outs. These tend to be confusing and incomplete; for example “As in \[1\]”.

## Recommended organization

- This is the usual order in lab papers; adapt it to the paper and the journal.

- Participants: one paragraph per dataset: who, how recruited, the kind of sample (community, clinical, population-representative), its role (discovery or replication) and the citation to the dataset paper. As always, cite the original dataset not subsequent uses of it.

- Sample construction: exclusions in the order applied, with the number removed at each step in each dataset, ending at the final n. Pair it with a flowchart (CONSORT diagram) and a demographics table. Lab example: "The following exclusion and quality assurance criteria were applied successively in the order described below and are summarized in Fig. S6." (Luo 2026).

- Acquisition: scanner, coil, sequence and key parameters for each dataset (TR, TE, voxel size, directions and b-values, scan length). Use a table when there are several datasets.

- Image processing: preprocessing (pipeline and version), quality assurance (the metric and the cut-off), postprocessing and derived measures, then harmonization across sites or scanners if used (the method and which effects it preserved).

- In general, avoid notation whenever possible. If notation is included, also assume many readers won’t read it and accompany it with accessible prose.

- General approach to statistics: one short paragraph on the model family, standard covariates, multiple-comparison correction and the null model for spatial tests (such as spin tests), so later subsections need not repeat it. Sydnor 2025 (*Nature Neuroscience*) does this under "General approach to hypothesis testing".

- One subsection per Results analysis: state the model explicitly (outcome, smooth and linear terms, covariates, random effects; an equation if it helps), the test and how significance was judged.

- Sensitivity analyses: for each, the confound it addresses and what was changed.

- Data and code availability: where the data are and how to get access; the code at github.com/PennLINC/\<project\> with a tagged release or Zenodo DOI; and the link to the project's replication guide.

## Statistical reporting

- For every test, give its name, whether it was one- or two-sided, the n and its unit (participants, regions, vertices), and the correction method with its threshold and the family it was applied over ("FDR Q \< 0.05 across 400 regions").

- Say how each effect size and interval reported in the Results was computed (for example, how a GAM age effect was converted to partial R²; as ever consider RESI).

- For prediction models, say how folds were split (by site, by family), how tuning was nested and how the null distribution was built.

- Give the number of permutations or spins.

- Define every symbol in an equation in the sentence that follows it.

## Imaging reporting standards (COBIDAS)

- The OHBM Committee on Best Practices in Data Analysis and Sharing (COBIDAS) report lists what an MRI Methods section should include, from acquisition through data sharing (Nichols et al., 2017, *Nature Neuroscience*; <https://doi.org/10.1038/nn.4500>). An online checklist version is at <https://github.com/ohbm/eCOBIDAS>. This guide does not repeat it: run through its checklists before submission.

## Common failure modes

- Most important to avoid: An analysis reported in the Results with no Methods description.

- "As previously described" with nothing else.

- Missing counts at exclusion steps, or a final n that differs between the Methods, Results, figures and demographics table.

- Tool names without versions, or versions, parameters or sample sizes that differ from the replication guide or the released code.

- Recipe creep: script names, CUBIC paths, command-line flags or job details in the Methods. These belong in the replication guide.

- Prepositional pile-up in sample and acquisition sentences ("of", "in", "from" phrases stacked before the verb). Split the sentence, or move the detail into a table.

- Choices with no reason given (why this atlas, this motion threshold, this k).

- An order that does not match the Results, or a term that changes between sections ("S–A axis" in Results, "hierarchy rank" in Methods).

- Findings reported in the Methods, or method details creeping into the Results.

- A multiple-comparison correction stated without the family it covered.

## Journal formats

- Nature portfolio: Methods follow the main text, and the Reporting Summary must match the Methods exactly (n, tests, exclusions).

- Cell Press: STAR Methods uses fixed headings and a Key Resources Table that lists data, software and versions.

- Check each journal's word limit and move detail that is not needed for replication to the Supplement, not out of the paper.
