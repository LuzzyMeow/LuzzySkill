# 03 · 学术九源技能全量清单（405 个 SKILL.md）

本清单由脚本从每个 `SKILL.md` 的 YAML frontmatter 逐条抽取 `name` 与 `description`（原文照录，未改写、未截断；最长 1021 字符，完整正文在归档内），路径相对技能根目录。**405 条 = 9 个仓库里所有带 SKILL.md 的技能**；`paper-qa` 与 `thesis-skills` 不以 SKILL.md 组织，见 `04-adapters.md`。

## 汇总

| 仓库 | SKILL.md 数 | 归档路径 | 定位 |
|---|---|---|---|
| academic-research-skills | 5 | `references/upstream/academic-research-skills/` | 学术研究技能组（Claude Code 五件套，CC BY-NC 4.0） |
| scientific-agent-skills | 177 | `references/upstream/scientific-agent-skills/` | 科学智能体技能库（177 个，MIT） |
| nature-skills | 24 | `references/upstream/nature-skills/` | Nature 系期刊工作流（24 个，Apache-2.0） |
| research-paper-writing-skills | 1 | `references/upstream/research-paper-writing-skills/` | ML/CV/NLP 论文写作（1 个，MIT） |
| qinyan-academic-skills | 187 | `references/upstream/qinyan-academic-skills/` | 沁言学术 187 个（17 个中文分类；12 个中文原生、1 个支持中文输出（research-proposal）、174 个英文；MIT） |
| cnki-skills | 10 | `references/upstream/cnki-skills/` | 知网操作（10 个，MIT，需浏览器 MCP） |
| scholar-kit | 1 | `references/upstream/scholar-kit/` | 科研全生命周期单技能（MIT） |
| paper-qa | 0 | `references/upstream/paper-qa/` | PaperQA2（Python 包，Apache-2.0，无 SKILL.md） |
| thesis-skills | 0 | `references/upstream/thesis-skills/` | 学位论文检查流水线（CLI，MIT，无 SKILL.md） |
| **合计** | **405** | | |

---

## academic-research-skills（5 个）

1. **academic-paper** · `references/upstream/academic-research-skills/academic-paper/SKILL.md`
   说明：12-agent academic paper writing pipeline. 11 modes (full/plan/outline/revision/revision-coach/abstract/lit-review/format-convert/citation-check/disclosure/rebuttal-audit). 6 paper types, 5 citation formats, bilingual abstracts, LaTeX/DOCX-via-Pandoc/PDF output. Style Calibration + Writing Quality Check + Anti-Patterns with IRON RULE markers. Triggers: write paper, academic paper, guide my paper, parse reviews, I got reviewer comments, revision roadmap, should we push back, conference rebuttal, grant panel response, audit my rebuttal, check my response draft, AI disclosure, check citations, citation check, check my references, verify references, look over the refs, 寫論文, 學術論文, 引導我寫論文, 審查意見, 我收到審查意見, 修訂路線圖, 評估回覆, 檢查引用, 引用檢查, 檢查參考文獻, 核對文獻, 논문 작성, 초록 작성, 논문 수정, 논문 계획을 도와줘, 심사 의견을 받았어, 심사 의견 반영, 답변서 점검, AI 사용 고지, 인용 확인, 인용 형식 검사, enmendar mi artículo, redactar artículo, guía mi artículo, analizar reseñas, auditar mi respuesta, verificar borrador de respuesta, verificar citas, divulgación de IA.

2. **academic-paper-reviewer** · `references/upstream/academic-research-skills/academic-paper-reviewer/SKILL.md`
   说明：Multi-perspective academic paper review with dynamic reviewer personas. Runs a 5-seat, role-separated review panel (Journal-Fit Reviewer + 3 peer-review roles + Devil's Advocate) with field-specific expertise; role separation is not a claim of independent error processes. Supports full review, re-review (verification), quick assessment, methodology focus, Socratic guided, and calibration modes. Triggers on: review paper, peer review, manuscript review, referee report, review my paper, critique paper, simulate review, editorial review, calibrate reviewer, reviewer calibration, measure reviewer accuracy, 審查論文, 論文審查, 模擬審查, 同儕審查, 幫我審這篇, 以審查人角度評估, 審查者校準, 논문 심사, 동료 심사, 모의 심사, 심사자 관점에서 평가, 심사자 보정, revisar artículo, revisión entre pares, revisión de manuscrito, informe de árbitro, revisa mi artículo, criticar artículo, simular revisión, revisión editorial, calibrar revisor.

3. **academic-pipeline** · `references/upstream/academic-research-skills/academic-pipeline/SKILL.md`
   说明：Orchestrator for the full academic research pipeline: research -> write -> integrity check -> review -> revise -> re-review -> re-revise -> final integrity check -> finalize. Coordinates deep-research, academic-paper, and academic-paper-reviewer into a seamless 10-stage workflow with mandatory, coverage-bounded integrity checks, two-stage peer review, and auditable quality-assurance artifacts. Triggers on: academic pipeline, research to paper, full paper workflow, paper pipeline, end-to-end paper, research-to-publication, complete paper workflow, 연구부터 논문까지, 연구 주제 설정부터 논문 완성까지, 논문 전체 워크플로, flujo de trabajo académico, investigación a artículo, flujo completo de artículo, pipeline de investigación completa, publicación de investigación, flujo de trabajo completo del artículo.

4. **deep-research** · `references/upstream/academic-research-skills/deep-research/SKILL.md`
   说明：Universal deep research agent team. 13-agent pipeline for rigorous academic research on any topic. 8 modes: full research, quick brief, paper review, lit-review, fact-check, three-way literature scan, Socratic guided research dialogue, and systematic review with optional meta-analysis. Covers research question formulation, Socratic mentoring, methodology design, systematic literature search, source verification, cross-source synthesis, risk of bias assessment, meta-analysis, APA 7.0 report compilation, editorial review, devil's advocate challenges, ethics review, and post-research literature monitoring. Triggers on: research, deep research, literature review, systematic review, meta-analysis, PRISMA, evidence synthesis, fact-check, WHY HOW WHAT papers, 3W literature scan, guide my research, help me think through, 研究, 深度研究, 文獻回顧, 文獻探討, 系統性回顧, 後設分析, 事實查核, 三段式文獻掃描, 引導我的研究, 幫我釐清, 幫我想想, 我不確定要研究什麼, 研究方向, 研究主題, 심층 연구, 문헌 조사, 체계적 문헌고찰, 메타분석, 사실 확인, 연구 방향을 잡아줘, 연구 주제 정하는 것을 도와줘, revisión de literatura, metaanálisis

5. **sr-screener** · `references/upstream/academic-research-skills/sr-screener/SKILL.md`
   说明：Protocol-driven study screening for systematic, scoping and rapid reviews. Turns a proposal or PROSPERO protocol into confirmed eligibility rules, then screens titles/abstracts and full texts with two blinded AI reviewers and a third-reviewer adjudicator: ordered exclusion codes, no silent defaults, resumable batch runs, QC (seed studies, near-miss rechecks, kappa and PABAK), PRISMA 2020 counts, EndNote/Zotero RIS groups, an Excel log, a methods draft and a literature_corpus handoff to academic-paper. Reads RIS, PubMed .nbib, Web of Science and CSV exports; removes duplicates. 8 modes: protocol, quick, pilot, ta-screen, ft-screen, adjudicate, audit, report. Use it to screen records against eligibility criteria, pilot screening, resolve screening conflicts, audit exclusions or report the selection process. Triggers on: screen these papers, title/abstract screening, full-text screening, screening conflicts, inclusion criteria, PRISMA flow, غربالگری مقالات, اسکرینینگ عنوان و چکیده, معیارهای ورود و خروج.

## scientific-agent-skills（177 个）

6. **13c-metabolic-flux** · `references/upstream/scientific-agent-skills/skills/13c-metabolic-flux/SKILL.md`
   说明：Estimates intracellular metabolic fluxes from steady-state carbon-13 isotope-tracing measurements using validated atom maps, mfapy isotope simulation, constrained multistart fitting, and flux-profile diagnostics. Use for 13C-MFA, carbon tracing, mass isotopomer distributions (MDVs/MIDs), positional isotopomers, parallel tracer experiments, and determining whether labeling data constrain a pathway flux. Distinguishes measured-label inference from COBRA flux balance analysis and flags experiments requiring nonstationary MFA.

7. **adaptyv** · `references/upstream/scientific-agent-skills/skills/adaptyv/SKILL.md`
   说明：Uses the Adaptyv Bio Foundry API and Python SDK to design protein characterization experiments, estimate costs, submit sequences, monitor laboratory progress, and retrieve results. Applies to Adaptyv Foundry, its target catalog, binding screening and affinity assays, thermostability, expression, fluorescence, epitope binning, and enzyme activity workflows, including code using adaptyv or FoundryClient.

8. **aeon** · `references/upstream/scientific-agent-skills/skills/aeon/SKILL.md`
   说明：This skill should be used for time series machine learning tasks including classification, regression, clustering, forecasting, anomaly detection, segmentation, and similarity search. Use when working with temporal data, sequential patterns, or time-indexed observations requiring specialized algorithms beyond standard ML approaches. Particularly suited for univariate and multivariate time series analysis with scikit-learn compatible APIs.

9. **alphagenome** · `references/upstream/scientific-agent-skills/skills/alphagenome/SKILL.md`
   说明：Looks up precomputed AlphaGenome Atlas effects for any GRCh38 single-nucleotide variant (AVI score with Phred and 18 SHAP feature attributions, plus raw and quantile scores for RNA-seq, DNase, ATAC, ChIP-TF, ChIP-histone, CAGE, PRO-cap, splicing, polyadenylation and contact-map tracks), scores variants or scans windows on demand with the AlphaGenome model for human and mouse (variant scoring, in silico mutagenesis, REF-versus-ALT track prediction), and builds Atlas website deep links. Use when the user mentions AlphaGenome, AlphaGenome Atlas, AVI or AlphaGenome Variant Impact, DeepMind variant effect prediction, or wants to prioritise or mechanistically interpret non-coding, regulatory, splicing, enhancer, promoter, or chromatin-accessibility effects of SNVs from a VCF, credible set, or region. Research use only; not a clinical tool.

10. **analytical-method-validation** · `references/upstream/scientific-agent-skills/skills/analytical-method-validation/SKILL.md`
   说明：Plans, executes, and documents validation, verification, and transfer of analytical procedures under the governing framework - ICH Q2(R2) and Q14, USP <1220>/<1225>/<1226>, ICH M10 bioanalytical, CLSI EP, or ISO/IEC 17025. Use for HPLC, LC-MS/MS, GC, CE, ICP-MS, dissolution, qNMR, qPCR, NIR, and ligand binding or cell-based assays whenever the question is whether a procedure is fit for its intended purpose. Triggers include "method validation", "analytical method validation", "AMV", "validation protocol", "acceptance criteria", "linearity", "reportable range", "accuracy and precision", "repeatability", "intermediate precision", "recovery", "LOD", "LOQ", "detection limit", "quantitation limit", "specificity", "robustness", "method transfer", "method comparison", "Deming", "Passing-Bablok", "Bland-Altman", "equivalence testing", "OOS investigation", "ICH Q2", "Q2(R2)", "Q14", "USP 1225", "ICH M10", "incurred sample reanalysis", "ISR", "CLSI EP", and any request to show that an assay works.

11. **anndata** · `references/upstream/scientific-agent-skills/skills/anndata/SKILL.md`
   说明：Handles annotated matrices in single-cell analysis, .h5ad and Zarr files, and integration with the scverse ecosystem. This is the data format skill—for analysis workflows use scanpy; for probabilistic models use scvi-tools; for population-scale queries use cellxgene-census.

12. **arbor** · `references/upstream/scientific-agent-skills/skills/arbor/SKILL.md`
   说明：Applies Arbor Hypothesis Tree Refinement to research artifacts with repeatable evaluators, including model training, agent harnesses, data synthesis and benchmark optimization. Uses persistent hypotheses, isolated experiments, evidence propagation and held-out candidate comparison for multi-experiment research runs. Includes a standard-library state manager and guidance for the RUC-NLPIR Arbor CLI.

13. **arboreto** · `references/upstream/scientific-agent-skills/skills/arboreto/SKILL.md`
   说明：Infers candidate gene regulatory networks from bulk or single-cell expression data using AertsLab Arboreto GRNBoost2 and GENIE3. Use for transcription factor-target association ranking, compatible Dask execution, sparse expression inputs, and network stability checks.

14. **astropy** · `references/upstream/scientific-agent-skills/skills/astropy/SKILL.md`
   说明：Core Python library for astronomy and astrophysics workflows that need Astropy APIs, including units/quantities, coordinates, FITS I/O, tables, time systems, WCS, and cosmology. Use when implementing or debugging astronomical data analysis code with Astropy.

15. **autoskill** · `references/upstream/scientific-agent-skills/skills/autoskill/SKILL.md`
   说明：Analyzes user-requested Screenpipe history windows to detect repeated research workflows, match existing scientific skills, and stage new skill drafts or composition recipes for review. Requires a reachable Screenpipe HTTP API, normally on localhost:3030. Detection and embedding inference run locally; the selected LLM receives redacted app/title cluster summaries and matched skill descriptions. Use only when the user explicitly asks to analyze their recent work and propose skills.

16. **benchling-integration** · `references/upstream/scientific-agent-skills/skills/benchling-integration/SKILL.md`
   说明：Benchling Python SDK and REST API integration for registry entities, inventory, ELN entries, workflows, Benchling Apps, and Data Warehouse queries. Use when automating lab data with benchling-sdk or the v2 API.

17. **bgpt-paper-search** · `references/upstream/scientific-agent-skills/skills/bgpt-paper-search/SKILL.md`
   说明：Searches BGPT scientific papers by topic or DOI and retrieves claim-level evidence extracted from full text, including experiments, reported statistics, scope, limitations, and provenance. Use for literature reviews, evidence synthesis, and finding experimental details beyond abstracts.

18. **bids** · `references/upstream/scientific-agent-skills/skills/bids/SKILL.md`
   说明：Organizes, queries, validates, and converts Brain Imaging Data Structure (BIDS) datasets. Supports organizing neuroscience and biomedical data (MRI, EEG, MEG, iEEG, PET, microscopy, NIRS, motion capture, EMG, MR spectroscopy, behavioral), querying BIDS layouts, validating compliance, converting DICOM to BIDS, writing metadata sidecars, or creating BIDS derivatives.

19. **biopython** · `references/upstream/scientific-agent-skills/skills/biopython/SKILL.md`
   说明：Provides Biopython workflows for sequence manipulation, file parsing (FASTA/GenBank/PDB), phylogenetics, and programmatic NCBI/PubMed access (Bio.Entrez). Supports batch processing, custom molecular-biology pipelines, BLAST automation, structure analysis, and motif analysis.

20. **bioservices** · `references/upstream/scientific-agent-skills/skills/bioservices/SKILL.md`
   说明：Provides a Python interface to bioinformatics services including UniProt, KEGG, ChEMBL, Reactome, QuickGO, and UniChem. Used for cross-database protein annotation, pathway retrieval, chemical identifier mapping, and integrated biological data workflows with BioServices.

21. **bulk-rnaseq** · `references/upstream/scientific-agent-skills/skills/bulk-rnaseq/SKILL.md`
   说明：Prepares bulk RNA-seq FASTQ, Salmon, STAR or featureCounts output for gene-level differential expression. Covers nf-core/rnaseq and standalone quantification, biological replication, strandedness, reference provenance, validated count assembly and a PyDESeq2 handoff. Use for FASTQ-to-counts analysis, nf-core/rnaseq configuration, STAR/Salmon quantification, or building a counts matrix for DESeq2. For single-cell data use scanpy; for statistical fitting alone use pydeseq2.

22. **cantera** · `references/upstream/scientific-agent-skills/skills/cantera/SKILL.md`
   说明：Runs Cantera homogeneous chemical reactors and evaluates ignition delay with mechanism provenance, conservation checks, and numerical refinement. Use for combustion kinetics, closed adiabatic ideal-gas constant-volume or constant-pressure ignition, temperature histories, or mechanism-specific ignition-delay comparisons.

23. **cellprofiler** · `references/upstream/scientific-agent-skills/skills/cellprofiler/SKILL.md`
   说明：Runs reproducible CellProfiler microscopy pipelines for nuclear segmentation, cell counts, and per-object fluorescence measurements. Supports image/channel manifests, headless batch execution, segmentation overlays, and measurement QC for 2D fluorescence assays.

24. **cellxgene-census** · `references/upstream/scientific-agent-skills/skills/cellxgene-census/SKILL.md`
   说明：Queries the CZ CELLxGENE Census programmatically for versioned public single-cell and spatial transcriptomics data. Use when you need population-scale cell metadata, gene expression slices, Census summary counts, source H5AD URIs/downloads, embeddings, spatial Census data, or reference atlas comparisons across organisms, tissues, diseases, assays, and cell types. For analyzing your own local single-cell data use scanpy, anndata, or scvi-tools.

25. **cirq** · `references/upstream/scientific-agent-skills/skills/cirq/SKILL.md`
   说明：Google quantum computing framework. Use when targeting Google Quantum AI hardware, designing noise-aware circuits, or running quantum characterization experiments. Best for Google hardware, noise modeling, and low-level circuit design. For IBM hardware use qiskit; for quantum ML with autodiff use pennylane; for physics simulations use qutip.

26. **citation-management** · `references/upstream/scientific-agent-skills/skills/citation-management/SKILL.md`
   说明：Comprehensive citation management for academic research. Search OpenAlex, PubMed, and Google Scholar for papers, extract accurate metadata, validate citations, and generate properly formatted BibTeX entries. This skill should be used when you need to find papers, verify citation information, convert DOIs to BibTeX, or ensure reference accuracy in scientific writing.

27. **clinical-decision-support** · `references/upstream/scientific-agent-skills/skills/clinical-decision-support/SKILL.md`
   说明：Prepares and validates research-only clinical decision-support evaluation, evidence-profile, cohort, survival, biomarker/model, privacy, and governance artifacts. Supports aggregate or synthetic research documentation and traceability, excluding patient care and live clinical operation.

28. **clinical-reports** · `references/upstream/scientific-agent-skills/skills/clinical-reports/SKILL.md`
   说明：Creates safety-bounded draft structures and runs local deterministic checks for clinical case, diagnostic, trial, safety, and aggregate research reports. Use only with synthetic, de-identified, or aggregate inputs and verified source-fact manifests; every output requires qualified review.

29. **cobrapy** · `references/upstream/scientific-agent-skills/skills/cobrapy/SKILL.md`
   说明：Performs constraint-based metabolic modeling with COBRApy, including FBA, pFBA, FVA, gene knockouts, flux sampling, growth media, production envelopes, gap filling, and SBML model validation for systems biology and metabolic engineering.

30. **consciousness-council** · `references/upstream/scientific-agent-skills/skills/consciousness-council/SKILL.md`
   说明：Structures a multi-perspective council exercise for decisions, research trade-offs, and creative challenges. Simulates thinking archetypes, separates evidence from assumptions and values, and synthesizes a conditional recommendation. Use when the user requests a council, panel, devil's advocate analysis, "mind council", or deliberate comparison of perspectives on a difficult choice.

31. **dask** · `references/upstream/scientific-agent-skills/skills/dask/SKILL.md`
   说明：Scales pandas, NumPy, and custom Python research workflows beyond memory or across clusters with Dask. Covers DataFrames, Arrays, Bags, Futures, chunking, schedulers, and distributed diagnostics. Use for partitioned file processing, scientific array computation, or parallel tasks whose memory and dependency structure require Dask.

32. **database-lookup** · `references/upstream/scientific-agent-skills/skills/database-lookup/SKILL.md`
   说明：Queries documented public database APIs with explicit endpoints, filters, pagination, and provenance. Used when a scientific, regulatory, financial, or other database-backed fact must be retrieved reproducibly from a named source rather than inferred from general knowledge.

33. **datalad** · `references/upstream/scientific-agent-skills/skills/datalad/SKILL.md`
   说明：Retrieves, versions, and publishes scientific datasets with DataLad and git-annex, and captures computational provenance with datalad run, rerun, and containers-run. Use when cloning or fetching data from OpenNeuro, DANDI, datasets.datalad.org, or any DataLad dataset; when a file in a dataset reads as a broken symlink or a small pointer instead of real data; when an analysis needs a machine-readable record of how each output was produced so it can be re-executed; or when publishing a dataset to siblings such as a GitHub repository plus a storage remote. Also use to decide between DataLad and plain Git for a data-carrying repository.

34. **datamol** · `references/upstream/scientific-agent-skills/skills/datamol/SKILL.md`
   说明：Pythonic wrapper around RDKit with simplified interface and sensible defaults. Preferred for standard drug discovery including SMILES parsing, standardization, descriptors, fingerprints, clustering, 3D conformers, parallel processing. Returns native rdkit.Chem.Mol objects. For advanced control or custom parameters, use rdkit directly.

35. **deepchem** · `references/upstream/scientific-agent-skills/skills/deepchem/SKILL.md`
   说明：Builds molecular property prediction and MoleculeNet workflows with DeepChem, including SMILES featurization, scaffold or grouped holdouts, masked labels, graph models and explicit pretrained encoder transfer. Used for ADMET, toxicity, solubility and chemistry ML when DeepChem data/model contracts and scientific validation are needed.

36. **deepspot-m** · `references/upstream/scientific-agent-skills/skills/deepspot-m/SKILL.md`
   说明：Generates transcriptome-wide virtual spatial transcriptomics from H&E histology with DeepSpot-M. Used for predicted log1p-CPM expression from 224x224 tiles at about 20x, querying the released protein-coding gene panel by symbol, and whole-slide prediction after resolution-aware tiling with histolab.

37. **deeptools** · `references/upstream/scientific-agent-skills/skills/deeptools/SKILL.md`
   说明：NGS analysis toolkit. BAM to bigWig conversion, QC (correlation, PCA, fingerprints), heatmaps/profiles (TSS, peaks), for ChIP-seq, RNA-seq, ATAC-seq visualization.

38. **depmap** · `references/upstream/scientific-agent-skills/skills/depmap/SKILL.md`
   说明：Retrieves and analyzes Cancer Dependency Map (DepMap) release data, including CRISPR Chronos gene effects, cancer model annotations, omics biomarkers, and PRISM drug sensitivity. Supports cancer-selective dependency, co-essentiality, and candidate synthetic-lethality analyses with release-aware identifiers and statistical checks.

39. **dhdna-profiler** · `references/upstream/scientific-agent-skills/skills/dhdna-profiler/SKILL.md`
   说明：Applies the DHDNA framework as an exploratory rubric for reasoning and writing patterns in supplied text. Used for explicit requests for DHDNA, cognitive-style reflection, a thinking-pattern profile, or comparisons of textual reasoning. Scores describe evidence in the sample, not validated psychological traits or personal identity.

40. **diffdock** · `references/upstream/scientific-agent-skills/skills/diffdock/SKILL.md`
   说明：Predicts protein-small-molecule binding poses with DiffDock and DiffDock-L from PDB or sequence plus SMILES/SDF/MOL2. Covers batch docking, pose triage, confidence interpretation, and validation. Use for molecular docking and virtual-screening pose generation, not binding-affinity prediction.

41. **dnanexus-integration** · `references/upstream/scientific-agent-skills/skills/dnanexus-integration/SKILL.md`
   说明：Builds and operates reproducible genomics workloads on DNAnexus with the dx CLI, dxpy, apps/applets, native workflows, dxCompiler, and Nextflow. Supports DNAnexus data transfers, dxapp.json development, execution monitoring, workflow import, and project automation.

42. **esm** · `references/upstream/scientific-agent-skills/skills/esm/SKILL.md`
   说明：Uses the Biohub esm Python SDK for ESM3 protein generation, ESMC embeddings, and ESMFold2 all-atom folding. Applies to local model inference and Biohub hosted clients, including former Forge workflows; distinguishes the separate legacy fair-esm distribution.

43. **etetoolkit** · `references/upstream/scientific-agent-skills/skills/etetoolkit/SKILL.md`
   说明：Analyzes, manipulates, compares, annotates, and visualizes phylogenetic or other hierarchical trees with ETE 4. Supports Newick/Nexus tree I/O, topology edits and pattern matching, Robinson-Foulds comparisons, gene-tree evolutionary events and reconciliation, NCBI/GTDB taxonomy, SmartView exploration, and publication rendering. Applies to existing trees after alignment and phylogenetic inference, rather than inferring trees from raw sequences.

44. **exa-search** · `references/upstream/scientific-agent-skills/skills/exa-search/SKILL.md`
   说明：Searches scientific and technical web content with Exa and extracts page or PDF text from URLs in batches. Supports scholarly discovery with the publication category and academic domain filters. Applies to requests to search the web, look up current research, fetch a page, or extract an article using Exa.

45. **experimental-design** · `references/upstream/scientific-agent-skills/skills/experimental-design/SKILL.md`
   说明：Designs experiments and studies BEFORE data is collected — choosing a design, randomizing, blocking, and laying out treatment combinations so results are interpretable. Use whenever someone is planning a study, asks how to assign subjects/samples to groups, mentions randomization, blocking, stratification, controls, factorial or fractional-factorial designs, design of experiments (DOE), screening many factors, response-surface optimization, crossover or repeated-measures or split-plot designs, cluster/group randomization, Latin squares, plate layouts, batch/run-order effects, replication vs. pseudoreplication, or sequential/adaptive/group-sequential designs. Trigger even for informal phrasings like "how should I set up this experiment", "how do I avoid confounding", "what's the best way to test these 6 factors", or "assign these mice to conditions". For computing the sample size or power once the design is chosen, use statistical-power; for analyzing data already collected, use statistical-analysis.

46. **exploratory-data-analysis** · `references/upstream/scientific-agent-skills/skills/exploratory-data-analysis/SKILL.md`
   说明：Performs bounded, local exploratory analysis of explicitly supported scientific files. Supports redacted CSV/TSV/JSON profiles; optional NumPy, HDF5, FASTA/FASTQ, and basic image metadata inspection; missingness/leakage audits; outlier and transformation sensitivity; and rigorous EDA report scaffolds. Other domain formats are reference-only and unknown formats fail closed.

47. **fictiv** · `references/upstream/scientific-agent-skills/skills/fictiv/SKILL.md`
   说明：Operates Fictiv (app.fictiv.com), the on-demand manufacturing platform, end to end in the user's browser. Covers uploading CAD parts, configuring process, material, finish, threads, tolerances and inspections, getting instant or manual quotes, reading and fixing DFM feedback, choosing lead time and region, checking out and paying (card or PO), tracking orders, reordering, and troubleshooting. Applies when the user mentions Fictiv, wants a part CNC machined, 3D printed, sheet-metal fabricated, urethane cast, injection or compression molded, or die cast through an online service, asks to "get a quote" or "order parts" for a STEP/SLDPRT/STL file, wants to check a Fictiv quote or order status, or has a problem with a Fictiv upload, DFM warning, price or checkout. Also applies when the user wants custom parts manufactured and has a Fictiv account, even if Fictiv is not named.

48. **flowio** · `references/upstream/scientific-agent-skills/skills/flowio/SKILL.md`
   说明：Reads, inspects, and writes Flow Cytometry Standard (FCS) 2.0, 3.0, and 3.1 files with FlowIO. Use for low-level FCS metadata and channel inspection, NumPy event extraction, multi-dataset files, table export, and FCS 3.1 creation; use FlowKit for compensation, cytometry transforms, gating, or FlowJo workspaces.

49. **flowkit** · `references/upstream/scientific-agent-skills/skills/flowkit/SKILL.md`
   说明：Analyzes flow cytometry data with FlowKit, including spillover compensation, logicle and biexponential transforms, hierarchical gating, GatingML strategies, and supported FlowJo 10 workspaces. Use for reproducible gate counts, population percentages, gated fluorescence summaries, or reproducing a FlowJo analysis in Python. For FCS metadata inspection or file-format repair alone, use FlowIO.

50. **fluidsim** · `references/upstream/scientific-agent-skills/skills/fluidsim/SKILL.md`
   说明：Plans, configures, inspects, restarts, and analyzes bounded FluidSim computational-fluid-dynamics simulations with explicit numerical-validity and HPC safety checks. Use for FluidSim solver selection, parameter review, FFT/MPI setup, output diagnostics, or restart compatibility.

51. **folklore-variant-evidence** · `references/upstream/scientific-agent-skills/skills/folklore-variant-evidence/SKILL.md`
   说明：Retrieves ClinGen gene-disease validity assertions for a public gene or disease, and reviews source-linked public evidence and literature for one supported GRCh38 germline nuclear SNV or simple indel through Folklore Clinical Variant Interpretation MCP. Used when a scientific agent must branch deterministically on resolved, ambiguous, not-found, invalid, unsupported, or unavailable variant outcomes; chain a resolved public variant into related literature or publication details; or preserve evidence provenance without accepting patient, phenotype, family, segregation, or private case data.

52. **generate-image** · `references/upstream/scientific-agent-skills/skills/generate-image/SKILL.md`
   说明：Generates or edits images with AI models through the OpenRouter Image API (Gemini, Seedream, Recraft, GPT-Image, Riverflow). Use for photos, illustrations, artwork, concept art, visual assets, logos, and image editing or compositing from reference images. For flowcharts, circuits, pathways, and other technical diagrams, use the scientific-schematics skill instead.

53. **geniml** · `references/upstream/scientific-agent-skills/skills/geniml/SKILL.md`
   说明：Supports audited local Geniml genomic-interval workflows: validate BED and universe contracts, plan Region2Vec or scEmbed runs, inspect model/tokenizer compatibility, and assess consensus universes.

54. **genomic-coordinates** · `references/upstream/scientific-agent-skills/skills/genomic-coordinates/SKILL.md`
   说明：Converts genomic intervals between coordinate conventions, normalises and compares variant representations, and detects assembly or contig-naming mismatches before they corrupt an analysis. Used whenever coordinates cross a format, tool, or assembly boundary - converting between BED, GFF/GTF, VCF, SAM/BAM, WIG, PSL, genePred, Picard interval_list, or region strings; reconciling 0-based half-open with 1-based inclusive; left-aligning or trimming indels; checking whether two variant records describe the same change; mapping genomic to transcript, CDS, or protein positions; auditing a BED/GTF/VCF for convention violations; or diagnosing GRCh37 vs hg19 vs GRCh38 vs T2T, chr-prefix, and liftover problems. Triggers include "off by one", "0-based", "1-based", "half-open", "coordinate system", "left-align", "normalize variant", "bcftools norm", "chr prefix", "wrong genome build", "liftover", "REF mismatch", and "HGVS".

55. **genomic-intelligence** · `references/upstream/scientific-agent-skills/skills/genomic-intelligence/SKILL.md`
   说明：Predicts regulatory features, gene structure, and expression directly from DNA sequence using Genomic Intelligence's hosted transformer DNA language models — no local GPU or model weights. Six tasks over a REST API and a hosted MCP server (keyless public demo): promoter regions, splice donor/acceptor sites, enhancer activity, chromatin state, sequence-to-expression (log TPM), and de-novo gene annotation, plus a composite find-genes-then-predict-expression workflow. Use when the user has a gene symbol, a genomic region, or a DNA/FASTA sequence and wants any of these predictions, mentions Genomic Intelligence, genomicintelligence.ai, api.genomicintelligence.ai, or mcp.genomicintelligence.ai.

56. **geomaster** · `references/upstream/scientific-agent-skills/skills/geomaster/SKILL.md`
   说明：Supports geospatial research workflows for remote sensing, vector and raster GIS, spatial statistics, terrain and network analysis, and machine learning for Earth observation. Use when processing satellite imagery, aligning coordinate systems and raster grids, accessing STAC catalogs, analyzing geospatial time series, or implementing scientific GIS workflows in Python, R, Julia, JavaScript, C++, Java, Go, or Rust.

57. **geopandas** · `references/upstream/scientific-agent-skills/skills/geopandas/SKILL.md`
   说明：Guidance and local audit tools for Python workflows that directly use GeoPandas GeoSeries, GeoDataFrame, spatial operations, or vector-data I/O.

58. **get-available-resources** · `references/upstream/scientific-agent-skills/skills/get-available-resources/SKILL.md`
   说明：Detects host inventory and effective CPU, memory, disk, scheduler, container, and accelerator limits when a user asks for resource-aware planning or before a clearly resource-sensitive local workload. Produces a redacted JSON snapshot and conservative planning helpers without stress tests or assuming visible host hardware is usable.

59. **gget** · `references/upstream/scientific-agent-skills/skills/gget/SKILL.md`
   说明：Queries 20+ bioinformatics resources through CLI/Python. Supports quick lookups of gene info, BLAST/BLAT, viral sequence downloads, PDB/mmCIF structures, G2P residue annotations, enrichment analysis, OpenTargets, COSMIC, CELLxGENE, and 8cube mouse specificity/expression data. Best for interactive exploration and simple queries. For batch processing or advanced BLAST use biopython; for multi-database Python workflows use bioservices.

60. **ginkgo-cloud-lab** · `references/upstream/scientific-agent-skills/skills/ginkgo-cloud-lab/SKILL.md`
   说明：Guides protocol selection, input preparation, pricing checks, and browser ordering on Ginkgo Bioworks Cloud Lab (cloud.ginkgo.bio). Applies to cell-free, E. coli, and Pichia protein expression; HiBiT, A280, and LabChip readouts; IVT mRNA/circRNA synthesis; thermal shift assays; Echo-MS methods; SPR target onboarding; plate-reader assay onboarding; and fluorescent pixel art.

61. **glycoengineering** · `references/upstream/scientific-agent-skills/skills/glycoengineering/SKILL.md`
   说明：Analyzes and engineers protein glycosylation by scanning canonical N-glycosylation sequons, describing S/T-rich regions, checking curated glycan evidence, and preparing NetNGlyc, NetOGlyc and GlycoSHIELD workflows. Use for glycoprotein engineering, antibody Fc glycosylation, glycan shielding, and site-specific glycoproteomics interpretation.

62. **gtars** · `references/upstream/scientific-agent-skills/skills/gtars/SKILL.md`
   说明：Supports Gtars for local genomic interval models and set algebra, overlaps and counts, consensus and coverage, tokenization, fragment processing, and refget/BEDbase planning across Python, Rust, and the CLI.

63. **histolab** · `references/upstream/scientific-agent-skills/skills/histolab/SKILL.md`
   说明：Extracts and preprocesses whole-slide histology image tiles with Histolab. Use for WSI inspection, tissue masks, random/grid/score-based tile extraction, H&E stain normalization, and tile dataset preparation. For multiplexed imaging or deep learning inference pipelines, use pathml.

64. **hugging-science** · `references/upstream/scientific-agent-skills/skills/hugging-science/SKILL.md`
   说明：Discovers and evaluates scientific datasets, models, methodology posts, and Spaces through the Hugging Science catalog. Used when selecting scientific ML resources in biology, chemistry, genomics, materials, climate, physics, astronomy, medicine, mathematics, protein design, single-cell analysis, or PDE modeling, and when checking their actual datasets, Transformers, native-runtime, Inference Providers, or Gradio interfaces.

65. **hypogenic** · `references/upstream/scientific-agent-skills/skills/hypogenic/SKILL.md`
   说明：Plans and audits use of ChicagoHAI HypoGeniC/HypoRefine for LLM-assisted hypothesis generation from labeled text datasets. Use for the `hypogenic` package, its task configs, hypothesis banks, or HypoBench datasets—not for manual hypothesis formulation or scientific validation.

66. **hypothesis-generation** · `references/upstream/scientific-agent-skills/skills/hypothesis-generation/SKILL.md`
   说明：Formulates evidence-bounded scientific questions, candidate hypotheses, rival explanations, causal or associational claims, discriminating predictions, measurements, and preregistration-ready analysis plans. Used when turning observations or preliminary findings into transparent, testable research plans without treating hypotheses as facts.

67. **imaging-data-commons** · `references/upstream/scientific-agent-skills/skills/imaging-data-commons/SKILL.md`
   说明：Queries and downloads public cancer imaging data from NCI Imaging Data Commons. Supports IDC collection discovery, DICOM access, radiology (CT, MR, PET) and pathology AI datasets, metadata SQL, visualization, licensing, and citations. Uses public metadata and download routes without authentication; optional BigQuery and Google Healthcare routes require Google credentials.

68. **infographics** · `references/upstream/scientific-agent-skills/skills/infographics/SKILL.md`
   说明：Creates and reviews infographics with Nano Banana 2 via OpenRouter. Use for statistical summaries, timelines, comparisons, processes, and visual explanations with supplied data or optional Sonar research. Supports ten layouts, eight style presets, reference images, and accessible palette starting points.

69. **iso-standards-readiness** · `references/upstream/scientific-agent-skills/skills/iso-standards-readiness/SKILL.md`
   说明：Prepares and structurally reviews readiness evidence for ISO management-system and laboratory-competence standards - ISO 13485 medical device QMS, ISO 14971 device risk management, ISO/IEC 17025 testing and calibration laboratories, and ISO 15189 medical laboratories. Use when organizing declared scope, controlled documents, risk-management files, scope of accreditation, traceability, CAPA, external-provider controls, or bounded local evidence manifests, and when separating ISO certification from laboratory accreditation, FDA QMSR inspection, CLIA certification, MDSAP, and EU MDR/IVDR evidence boundaries. Not for legal applicability, compliance, certification, or accreditation decisions; contains no clause text.

70. **lab-hardware-cad** · `references/upstream/scientific-agent-skills/skills/lab-hardware-cad/SKILL.md`
   说明：Designs custom laboratory hardware as parametric build123d models and exports fabrication artifacts as STEP, STL, and DXF files - microfluidic chips and molds, optomechanical mounts and breadboard adapters, cuvette and microplate holders, tube racks, animal-behavior rigs, and 3D-printed instrument fixtures. Use when a research task needs a physical part that must mate with standardized labware, an optical table, a cage system, or a printer, CNC, or laser process.

71. **labarchive-integration** · `references/upstream/scientific-agent-skills/skills/labarchive-integration/SKILL.md`
   说明：Integrates with the official LabArchives ELN REST-like API and Inventory API v1. Supports regional endpoint selection, signed-request construction, user authorization and UID flows, local LA container validation, and verified LabArchives integration workflows.

72. **lamindb** · `references/upstream/scientific-agent-skills/skills/lamindb/SKILL.md`
   说明：Manages biological datasets and models with LaminDB, including artifact registration, lineage tracking, schema validation, Bionty ontology annotation, query/search, collections, branches, storage, and workflow integrations. Use for reproducible biological data curation or a LaminDB lakehouse.

73. **latchbio-integration** · `references/upstream/scientific-agent-skills/skills/latchbio-integration/SKILL.md`
   说明：Builds, registers, debugs, and operates bioinformatics workflows on Latch using the Python SDK, CLI, Latch Data and Registry, Nextflow, Snakemake, programmatic execution, and Latch MCP. Use when authoring or deploying Latch workflows, configuring resources or interfaces, moving data, integrating Registry, or launching and monitoring runs.

74. **latex-posters** · `references/upstream/scientific-agent-skills/skills/latex-posters/SKILL.md`
   说明：Creates research posters in LaTeX using beamerposter, tikzposter, or baposter. Use for conference posters, academic presentations, multi-column scientific layouts, figure integration, typography, compilation, and PDF preflight.

75. **liteparse** · `references/upstream/scientific-agent-skills/skills/liteparse/SKILL.md`
   说明：Local document and PDF parsing that returns spatial text with bounding boxes. Use for extracting text from PDFs, DOCX, Office files, and images; running OCR on scans; producing layout-preserved JSON for RAG; batch-ingesting folders of papers; or rendering pages to PNG for multimodal agents. Distinguishing capabilities are spatial text boxes, Markdown, page raster output, and local parsing with optional custom HTTP OCR.

76. **literature-review** · `references/upstream/scientific-agent-skills/skills/literature-review/SKILL.md`
   说明：Conducts systematic, scoping, and narrative literature reviews using PubMed, arXiv, bioRxiv, Semantic Scholar, and other appropriate sources. Use for research synthesis, reproducible literature searches, screening, citation checking, or preparing Markdown and PDF reviews. Tracks search coverage, records versus studies, and evidence limitations; supports meta-analysis planning but does not supply a meta-analysis engine.

77. **mageck** · `references/upstream/scientific-agent-skills/skills/mageck/SKILL.md`
   说明：Analyzes pooled CRISPR screen FASTQ reads and guide-count matrices with MAGeCK, validates guide libraries and contrasts, measures replicate and library QC, and produces gene hit rankings with effect sizes and FDR. Use for new knockout, CRISPRi, or CRISPRa screen analysis, enrichment or depletion contrasts, and MAGeCK count/test workflows; existing public dependency-score lookup belongs to DepMap.

78. **marine-carbonate-chemistry** · `references/upstream/scientific-agent-skills/skills/marine-carbonate-chemistry/SKILL.md`
   说明：Solves seawater carbonate chemistry with PyCO2SYS for chemical oceanography, ocean acidification, and marine carbon-cycle research. Use for paired total alkalinity, dissolved inorganic carbon, pH, or seawater pCO2/fCO2 measurements; carbonate speciation; aragonite and calcite saturation; Revelle factors; lab-to-in-situ temperature and pressure corrections; and measurement uncertainty propagation. Applies to carbonate-system calculations, not general aqueous speciation or air-sea gas-flux estimation.

79. **markdown-mermaid-writing** · `references/upstream/scientific-agent-skills/skills/markdown-mermaid-writing/SKILL.md`
   说明：Writes scientific Markdown documentation and Mermaid diagrams for workflows, relationships, timelines, and schemas. Provides syntax references, document templates, accessibility guidance, and version-aware rendering checks. Use when a user requests Markdown, Mermaid, or a text-based structural diagram; quantitative scientific figures require suitable plotting tools.

80. **market-research-reports** · `references/upstream/scientific-agent-skills/skills/market-research-reports/SKILL.md`
   说明：Builds evidence-traceable market research reports and assumption-driven market sizing or forecast scenarios. Use for market definition, industry and customer evidence, competitive landscapes, TAM/SAM/SOM reconciliation, forecast sensitivity, and auditable report scaffolds.

81. **markitdown** · `references/upstream/scientific-agent-skills/skills/markitdown/SKILL.md`
   说明：Converts heterogeneous documents and selected URIs to Markdown with Microsoft MarkItDown for text analysis, search, and LLM/RAG ingestion. Covers safe local conversion, streams, Office/PDF/data formats, batch workflows, plugins, vision OCR, Azure extraction, and the official MCP server.

82. **matchms** · `references/upstream/scientific-agent-skills/skills/matchms/SKILL.md`
   说明：Processes, cleans, compares, and searches tandem mass spectra with matchms. Use for MS/MS file I/O, metadata harmonization, peak filtering, spectral similarity, library matching, score matrices, and molecular-similarity networks. Use pyopenms instead for LC-MS feature detection or proteomics pipelines.

83. **matlab** · `references/upstream/scientific-agent-skills/skills/matlab/SKILL.md`
   说明：Builds, reviews, migrates, and plans MATLAB or GNU Octave numerical workflows. Use for arrays, tabular/time data, tests, projects, graphics, MAT files, and explicit Python interoperability.

84. **matplotlib** · `references/upstream/scientific-agent-skills/skills/matplotlib/SKILL.md`
   说明：Creates and customizes scientific plots with Matplotlib. Used for fine-grained control over plot elements, novel plot types, and scientific workflows. Export to PNG/PDF/SVG for publication. For quick statistical plots use seaborn; for interactive plots use plotly; for publication-ready multi-panel figures with journal styling, use scientific-visualization.

85. **medchem** · `references/upstream/scientific-agent-skills/skills/medchem/SKILL.md`
   说明：Applies medicinal chemistry filters for compound triage, using drug-likeness rules (Lipinski, Veber, CNS), structural alert catalogs (PAINS, NIBR, ChEMBL), complexity metrics, and the medchem query language for library filtering.

86. **modal** · `references/upstream/scientific-agent-skills/skills/modal/SKILL.md`
   说明：Modal is a serverless cloud platform for running Python on demand, including on-demand GPUs. Use when deploying or serving AI/ML models, running GPU-accelerated workloads (training, fine-tuning, inference), serving web endpoints, scheduling batch jobs, or scaling Python code to cloud containers with the Modal SDK.

87. **molecular-dynamics** · `references/upstream/scientific-agent-skills/skills/molecular-dynamics/SKILL.md`
   说明：Runs and analyzes molecular dynamics simulations with OpenMM and MDAnalysis. Sets up protein/small molecule systems, defines force fields, runs energy minimization and production MD, and analyzes trajectories (RMSD, RMSF, contact maps, free energy surfaces). For structural biology, drug binding, and biophysics.

88. **molfeat** · `references/upstream/scientific-agent-skills/skills/molfeat/SKILL.md`
   说明：Featurizes small molecules with Molfeat for QSAR/QSPR, chemical similarity, virtual screening, and molecular ML. Covers ECFP/MACCS fingerprints, RDKit descriptors, pharmacophores, pretrained embeddings, configuration persistence, and molecule-to-label alignment.

89. **ncats-arax** · `references/upstream/scientific-agent-skills/skills/ncats-arax/SKILL.md`
   说明：Queries the NCATS Translator ARAX production API for bounded, typed, provenance-rich one-hop and endpoint-pinned two-hop biomedical knowledge-graph relationships. Use for Biolink-constrained RTX-KG2 lookup, explicit selected-provider ARAX federation, separate entity normalization, qualifier-aware graph traversal, and inspection of TRAPI edge bindings, publications, and knowledge-source provenance. Do not use for inference, ranking, open-ended pathfinding, clinical guidance, or sensitive queries.

90. **networkx** · `references/upstream/scientific-agent-skills/skills/networkx/SKILL.md`
   说明：Creates, analyzes, and visualizes complex networks and graphs in Python with NetworkX. Use when working with network/graph data structures, computing graph algorithms (shortest paths, centrality, clustering), detecting communities, generating synthetic networks (random, scale-free, small-world), reading/writing graph file formats, or drawing network topologies. Common applications include social, biological, transportation, and citation networks.

91. **neurokit2** · `references/upstream/scientific-agent-skills/skills/neurokit2/SKILL.md`
   说明：Builds and audits reproducible NeuroKit2 research workflows for physiological time-series preprocessing, event/interval analysis, multimodal alignment, variability, and complexity. Use when code imports neurokit2 or needs its current APIs, schemas, and method-aware validation—not for diagnosis or device validation.

92. **neuropixels-analysis** · `references/upstream/scientific-agent-skills/skills/neuropixels-analysis/SKILL.md`
   说明：Analyzes Neuropixels extracellular recordings end-to-end with SpikeInterface. Covers loading SpikeGLX/Open Ephys/NWB data, preprocessing, drift/motion correction, Kilosort4 (and CPU) spike sorting, quality metrics, and unit curation (threshold-based, model-based UnitRefine, and AI-assisted visual review). Use when working with Neuropixels 1.0/2.0 recordings, spike sorting, or extracellular electrophysiology analysis.

93. **nextflow** · `references/upstream/scientific-agent-skills/skills/nextflow/SKILL.md`
   说明：Builds, runs, and debugs Nextflow DSL2 pipelines and nf-core workflows. Use for Nextflow, nf-core, .nf files, nextflow.config, processes/channels/operators, samplesheets, nf-test, modules/subworkflows, container and executor configuration, HPC/SLURM or cloud deployment, and failed or resumed pipeline runs.

94. **nmrglue** · `references/upstream/scientific-agent-skills/skills/nmrglue/SKILL.md`
   说明：Processes calibrated one-dimensional complex NMR free-induction decays with nmrglue into phased spectra, peak candidates, and signed integration regions. Use for raw 1D NMR processing, ppm-axis verification, apodization, Fourier transformation, manual phasing, baseline correction, or reproducible spectral integration.

95. **nwb-conversion** · `references/upstream/scientific-agent-skills/skills/nwb-conversion/SKILL.md`
   说明：Converts neuroscience acquisition data to Neurodata Without Borders files with NeuroConv and PyNWB, preserves metadata and timebases, checks evidence-based clock alignment, and produces schema validation, NWB Inspector findings and round-trip checks. Use for NWB conversion and synchronization of planar single-channel two-photon TIFF imaging plus timestamped behavioral position CSV; this skill does not perform spike sorting or claim tested support for arbitrary acquisition formats.

96. **omero-integration** · `references/upstream/scientific-agent-skills/skills/omero-integration/SKILL.md`
   说明：Inspects and automates microscopy data workflows against OMERO.server with omero-py, BlitzGateway, OMERO CLI, tables, annotations, ROIs, rendering, and documented OMERO.web APIs. Use this skill for scoped OMERO inventory, metadata export, import/export planning, or reviewed write workflows.

97. **onekgpd** · `references/upstream/scientific-agent-skills/skills/onekgpd/SKILL.md`
   说明：Queries the 1000 Genomes Project dataset (3,202 whole-genome-sequenced individuals, GRCh38) at the level of individual participants. Use when a question is about individuals or variants in the 1000 Genomes Project cohort: which individuals carry variants matching specific criteria in a gene or region, which individuals are homozygous-reference at a position, which variants exist in the dataset or carried by specified individuals in a gene or region, the relatedness between two specified individuals. Variants are returned with 1000 Genomes allele frequencies (AF), gnomAD v4.1 exome and genome AF, AlphaMissense score, and HGVSp annotations.

98. **ontology-term-resolution** · `references/upstream/scientific-agent-skills/skills/ontology-term-resolution/SKILL.md`
   说明：Resolves free-text scientific labels to ontology term IDs and validates existing CURIEs against the EBI Ontology Lookup Service (OLS4). Also looks up prefixes in Bioregistry, resolves compact identifiers via Identifiers.org, maps lab shorthand with ZOOMA, and builds Ontobee term pages. Use whenever an ontology identifier must be produced or checked - annotating tissue, cell type, disease, phenotype, assay, chemical, organism, sex, or developmental stage fields; preparing metadata for GEO, ENA, BioSamples, CELLxGENE, HCA, or ISA-Tab submission; auditing a metadata table of term IDs; checking whether a term is obsolete and what replaced it; or deciding HPO vs HP. Triggers include "ontology term", "ontology ID", "CURIE", "controlled vocabulary", "UBERON", "CL:", "MONDO", "HPO", "EFO", "ChEBI", "NCBITaxon", "GO term", "PATO", "Zooma", "Bioregistry", "Identifiers.org", "Ontobee", "annotate this tissue/cell type/disease", and any request to emit or verify an identifier shaped like PREFIX:0001234.

99. **open-notebook** · `references/upstream/scientific-agent-skills/skills/open-notebook/SKILL.md`
   说明：Organizes research with the self-hosted Open Notebook alternative to NotebookLM. Supports source ingestion (PDFs, web pages, audio, video, and Office documents), cited document chat, text and vector search, notes, custom transformations, and multi-speaker podcasts. Use when automating Open Notebook through its REST API or configuring its local or cloud AI providers, including OpenAI, Anthropic, Google, Ollama, Groq, and Mistral.

100. **openpiv** · `references/upstream/scientific-agent-skills/skills/openpiv/SKILL.md`
   说明：Performs Particle Image Velocimetry (PIV) analysis with OpenPIV. Use when extracting velocity fields from PIV image pairs, analyzing fluid dynamics or flow visualization experiments, cross-correlating interrogation windows, validating and replacing spurious PIV vectors, or computing vorticity, strain rate, and turbulence statistics from measured velocity fields.

101. **opentrons-integration** · `references/upstream/scientific-agent-skills/skills/opentrons-integration/SKILL.md`
   说明：Authors, reviews, migrates, simulates, and troubleshoots official Opentrons Python Protocol API v2 protocols for Flex and OT-2 robots. Use for robot-specific liquid handling, deck and labware setup, pipettes, modules, runtime parameters, liquid classes, and Opentrons App analysis. Use pylabrobot instead when one workflow must support multiple robot vendors.

102. **optimize-for-gpu** · `references/upstream/scientific-agent-skills/skills/optimize-for-gpu/SKILL.md`
   说明：GPU-accelerates scientific Python on NVIDIA hardware and verifies that the result is correct and faster. Use for CUDA/GPU optimization; CPU-bound NumPy, SciPy, pandas, scikit-learn, NetworkX, scikit-image, vector-search, image-processing, graph, simulation, or file-I/O workloads; CuPy, cuDF, cuML, cuGraph, cuVS, cuCIM, KvikIO, Warp, Newton, Numba-CUDA, or RAFT questions; and profiling, memory-transfer, kernel, or multi-GPU bottlenecks. Also use when large data-parallel Python code is slow and GPU acceleration is a plausible option, even if the user does not name CUDA.

103. **pacsomatic** · `references/upstream/scientific-agent-skills/skills/pacsomatic/SKILL.md`
   说明：Prepares and launches nf-core/pacsomatic matched tumor-normal PacBio HiFi genomics workflows from unaligned BAM inputs. Supports samplesheet generation, pinned Nextflow launch artifacts, local checks, LSF/Slurm/PBS Pro/SGE launcher submission, and startup troubleshooting. Use for pacsomatic run preparation and execution, not general short-read somatic analysis or medical imaging PACS.

104. **paper-lookup** · `references/upstream/scientific-agent-skills/skills/paper-lookup/SKILL.md`
   说明：Searches 18 scholarly APIs for papers, preprints, citations, open-access full text, repository records, and journal OA status, and returns results with reproducible provenance. Covers PubMed, PMC, Europe PMC, bioRxiv, medRxiv, arXiv, OpenAlex, Crossref, Semantic Scholar, CORE, Unpaywall, OpenCitations, PubTator3, Zenodo, Figshare, ROR, BioStudies, and DOAJ. Use when searching for papers, citations, DOI/PMID/arXiv lookups, abstracts, full text, open-access PDFs, preprints, citation graphs, author publications, biomedical entity annotations, deposited records (Zenodo, Figshare, BioStudies), institution ROR IDs, or any scholarly literature query. Triggers on mentions of any supported database or requests like "find papers on X", "look up this DOI", "who cites this paper", or "get me the PDF".

105. **paperclip** · `references/upstream/scientific-agent-skills/skills/paperclip/SKILL.md`
   说明：Searches and reads biomedical papers, FDA/PMDA/EMA documents, clinical trials, and protein records with the GXL Paperclip CLI and Python SDK. Supports source-scoped search, full-text grep, metadata SQL, map/reduce extraction, figure analysis, optional repositories and claim verification, and line-pinned citations. Use when a task names GXL paperclip, asks to install or authenticate it, or requests literature retrieval and evidence extraction through Paperclip.

106. **paperzilla** · `references/upstream/scientific-agent-skills/skills/paperzilla/SKILL.md`
   说明：Reads projects, searches project feeds, and retrieves recommendations and canonical papers in Paperzilla through the pz CLI. Supports recent recommendations, paper details, markdown-based summaries, recommendation feedback, JSON export, and Atom feed URLs.

107. **parallel-web** · `references/upstream/scientific-agent-skills/skills/parallel-web/SKILL.md`
   说明：Uses Parallel CLI for web search, URL extraction, deep research, structured data enrichment, entity discovery, and recurring web monitoring. Best for requests that explicitly need current web evidence, academic-source discovery, repeated entity lookups, exhaustive reports, or ongoing change tracking.

108. **pathml** · `references/upstream/scientific-agent-skills/skills/pathml/SKILL.md`
   说明：Supports local computational pathology research with PathML: slide loading and tiling, preprocessing and QC, h5path storage, multiplex quantification, spatial graphs, and bounded model inference. Use for whole-slide H&E, CODEX, Vectra, Mesmer, HoVer-Net, and HACTNet workflows.

109. **pathogen-variant-surveillance** · `references/upstream/scientific-agent-skills/skills/pathogen-variant-surveillance/SKILL.md`
   说明：Queries public GenSpectrum LAPIS data for pathogen genomic surveillance, current lineage nomenclature, weekly sequence proportions, reporting delays, and descriptive mutation frequencies. Use for variant surveillance, Pango lineage validation, dominant submitted lineages, Nextclade assignment provenance, SARS-CoV-2, influenza/H5N1 clades, RSV, mpox, measles, dengue, or LAPIS queries. Distinguishes sequence prevalence from infection prevalence, clades from genotypes, missing calls from reference matches, and sampling changes from biological growth advantage.

110. **pathway-enrichment** · `references/upstream/scientific-agent-skills/skills/pathway-enrichment/SKILL.md`
   说明：Performs pathway and gene-set enrichment analysis on gene lists or ranked gene data and interprets the results. Used when the user has a set of genes (differentially expressed genes from PyDESeq2/Scanpy, CRISPR-screen hits, cluster marker genes, proteomics hits) and wants to know which biological pathways, GO terms, or gene sets are over-represented or enriched. Covers over-representation analysis (ORA / Enrichr / Fisher / hypergeometric), ranked Gene Set Enrichment Analysis (GSEA / preranked), single-sample scoring (ssGSEA/GSVA), and functional profiling via gseapy, g:Profiler, Enrichr libraries, MSigDB, GO, KEGG, Reactome, and WikiPathways — plus gene-ID mapping, choosing the right background universe, multiple-testing correction, redundancy reduction, dotplots/enrichment maps, and publication-ready tables. Use this for "pathway analysis", "enrichment analysis", "GO enrichment", "KEGG/Reactome pathways", "GSEA", "over-representation", "functional annotation", or "what pathways are my genes in".

111. **peer-review** · `references/upstream/scientific-agent-skills/skills/peer-review/SKILL.md`
   说明：Prepares evidence-bounded, constructive peer-review drafts and structured manuscript assessments. Supports authorized review of scientific manuscripts, protocols, preprints, or research proposals; reporting-guideline selection; claim–evidence checks; methods, statistics, reproducibility, ethics, figure/table, and citation critique; or revision-response planning.

112. **pennylane** · `references/upstream/scientific-agent-skills/skills/pennylane/SKILL.md`
   说明：Builds and differentiates PennyLane quantum circuits, hybrid PyTorch or JAX models, molecular VQE and QAOA workflows. Use for variational quantum algorithms, quantum machine learning, simulator validation, and moving validated circuits to provider plugins. For hardware-specific compilation use qiskit or cirq; for open-system dynamics use qutip.

113. **phylogenetics** · `references/upstream/scientific-agent-skills/skills/phylogenetics/SKILL.md`
   说明：Builds and analyzes phylogenetic trees using MAFFT multiple sequence alignment, IQ-TREE maximum likelihood with ModelFinder and branch support, and FastTree approximate inference. Uses ETE3 for tree summaries and visualization. Applies to homologous nucleotide or protein sequences, microbial gene trees, protein families, and cautiously interpreted dated phylogenies.

114. **pi-agent** · `references/upstream/scientific-agent-skills/skills/pi-agent/SKILL.md`
   说明：Builds with and operates Pi, the minimal terminal coding harness. Use for installing Pi, configuring providers/models/settings/environment variables, creating Pi skills/extensions/packages/themes/prompt templates, embedding Pi through the SDK, integrating over RPC or JSON event streams, parsing sessions, running local models through the llama.cpp router, developing custom Pi providers and TUI components, or using ecosystem packages such as pi-subagents (delegation/orchestration), pi-mcp-adapter (MCP servers), pi-interview (interactive forms), and pi-web-access (web search, fetching, video understanding).

115. **pkpd-modeling** · `references/upstream/scientific-agent-skills/skills/pkpd-modeling/SKILL.md`
   说明：Pharmacokinetic and pharmacodynamic modelling and simulation - non-compartmental analysis, compartmental and population PK, PK/PD and exposure-response, TMDD, PBPK orientation, bioequivalence, allometric scaling and first-in-human dose, drug interaction prediction, and Bayesian therapeutic drug monitoring. Use when analysing concentration-time data, deriving exposure metrics, fitting PK or PD models, or evaluating dosing regimens. Triggers include "pharmacokinetics", "pharmacodynamics", "PK/PD", "NCA", "non-compartmental", "AUC", "Cmax", "lambda z", "half-life", "clearance", "volume of distribution", "compartmental model", "population PK", "popPK", "NONMEM", "nlmixr2", "Pharmpy", "Monolix", "exposure-response", "Emax", "EC50", "indirect response", "effect compartment", "TMDD", "PBPK", "bioequivalence", "RSABE", "ABEL", "allometric scaling", "first-in-human", "MABEL", "drug-drug interaction", "DDI", "ICH M12", "concentration-QTc", "therapeutic drug monitoring", "MIPD", and "dosing regimen".

116. **polars** · `references/upstream/scientific-agent-skills/skills/polars/SKILL.md`
   说明：High-performance DataFrame library for Python ETL, analytics, and pandas migration. It supports expression-based data manipulation with lazy query optimization, parallel execution, streaming out-of-core processing, Arrow interoperability, and optional GPU execution.

117. **polars-bio** · `references/upstream/scientific-agent-skills/skills/polars-bio/SKILL.md`
   说明：Performs genomic interval overlap, nearest, merge, coverage, complement and subtraction on Polars DataFrames, and reads or writes BED, VCF, BCF, BAM, CRAM, GFF, GTF, FASTA and FASTQ data. Use for coordinate-aware genomic joins, read-depth analysis, lazy bioinformatics I/O, SQL queries or migration from bioframe.

118. **pptx-posters** · `references/upstream/scientific-agent-skills/skills/pptx-posters/SKILL.md`
   说明：Creates and audits editable scientific posters in macro-free PowerPoint (.pptx) from author-approved local content and assets. Used when the requested deliverable is a PowerPoint research/conference poster and exact physical, printer, accessibility, provenance, and package-security checks are required.

119. **primekg** · `references/upstream/scientific-agent-skills/skills/primekg/SKILL.md`
   说明：Queries a pinned Precision Medicine Knowledge Graph (PrimeKG) CSV for typed gene, drug, disease, and phenotype nodes, direct associations, disease context, and one- or two-hop paths. Use for PrimeKG reproducibility, biological association lookup, and hypothesis generation with relation and data provenance preserved.

120. **primer-design** · `references/upstream/scientific-agent-skills/skills/primer-design/SKILL.md`
   说明：Designs and audits PCR and RT-qPCR primers with Primer3, explicit thermodynamic conditions, reference-based off-target amplification searches, and traceable sequence coordinates. Use for designing primer pairs, checking existing primers, exon-junction or isoform-specific assays, variant masking, cloning tails, multiplex compatibility, and interpreting Primer-BLAST results. Includes bounded local in-silico PCR and BLAST screening; distinguishes computational candidates from experimentally validated assays.

121. **protocolsio-integration** · `references/upstream/scientific-agent-skills/skills/protocolsio-integration/SKILL.md`
   说明：Reads, validates, and safely exports protocols.io data with current official REST/MCP contracts, or creates non-executing mutation plans. The bundled client makes bounded official-host GET requests only with explicit --execute. Use only for tasks explicitly targeting protocols.io or an exact protocols.io protocol version.

122. **pufferlib** · `references/upstream/scientific-agent-skills/skills/pufferlib/SKILL.md`
   说明：Version-aware guidance for PufferLib reinforcement-learning environments, vectorization, policies, PuffeRL training, evaluation, and safe checkpoint review. Covers the native 5.0 build and environment API, published 3.0.0 Gymnasium/PettingZoo adaptation, and a pinned historical 4.0 profile.

123. **pybamm** · `references/upstream/scientific-agent-skills/skills/pybamm/SKILL.md`
   说明：Simulates lithium-ion battery charge, discharge and rest experiments with PyBaMM, records parameter-set provenance, checks mesh and solver sensitivity, and compares predicted voltage curves with measured cycling data. Use for SPM or DFN electrochemical battery modeling, C-rate protocols, voltage cutoffs, parameter studies and numerical validation of battery simulations.

124. **pycalphad** · `references/upstream/scientific-agent-skills/skills/pycalphad/SKILL.md`
   说明：Computes finite-temperature CALPHAD equilibria, phase fractions, and phase compositions from thermodynamic TDB databases using pycalphad. Use for alloy phase stability, equilibrium temperature sweeps, tie lines, lever-rule checks, or reproducible phase-fraction calculations with explicit components and mole-fraction conditions.

125. **pydeseq2** · `references/upstream/scientific-agent-skills/skills/pydeseq2/SKILL.md`
   说明：Performs bulk RNA-seq differential expression analysis with PyDESeq2, including count validation, formula designs, explicit contrasts, Wald tests, FDR correction, coefficient-matched LFC shrinkage, and result visualization. Use for PyDESeq2 or Python DESeq2 workflows with biological replicates.

126. **pydicom** · `references/upstream/scientific-agent-skills/skills/pydicom/SKILL.md`
   说明：Reads, inspects, writes, transforms, and preflights local DICOM datasets and pixel data. Applies to DICOM metadata, transfer syntaxes, compression plugins, frames, private elements, JSON, and bounded de-identification review.

127. **pyhealth** · `references/upstream/scientific-agent-skills/skills/pyhealth/SKILL.md`
   说明：Builds and validates PyHealth clinical machine-learning pipelines for EHR, signals, imaging, and medical codes. Use for PyHealth dataset loading, MIMIC-III/IV, eICU or OMOP prediction tasks, patient-level evaluation, mortality/readmission/length-of-stay modeling, medication recommendation, sleep staging, Trainer checkpoints, and ICD/ATC/NDC/RxNorm mapping.

128. **pylabrobot** · `references/upstream/scientific-agent-skills/skills/pylabrobot/SKILL.md`
   说明：Develops and reviews PyLabRobot lab-automation resources, liquid-handling plans, offline simulations, and supported-device integrations. Supports PyLabRobot protocols and API questions; keep physical execution behind an explicit operator safety gate.

129. **pymatgen** · `references/upstream/scientific-agent-skills/skills/pymatgen/SKILL.md`
   说明：Analyzes, validates, converts, and transforms materials structures and computed materials data with pymatgen. Use for local phase diagrams, symmetry sensitivity, electronic-structure I/O, and bounded Materials Project queries.

130. **pymc** · `references/upstream/scientific-agent-skills/skills/pymc/SKILL.md`
   说明：Builds and checks Bayesian models with PyMC, including hierarchical models, NUTS MCMC, variational inference, mutable-data predictions, posterior predictive checks, diagnostics, and PSIS-LOO model comparison. Use for probabilistic modeling and uncertainty inference in PyMC.

131. **pymoo** · `references/upstream/scientific-agent-skills/skills/pymoo/SKILL.md`
   说明：Solves and validates single-, multi-, and many-objective optimization with pymoo, including NSGA-II, NSGA-III, MOEA/D, constraints, Pareto approximations, reference directions, and ZDT/DTLZ benchmarks for engineering and research problems.

132. **pyopenms** · `references/upstream/scientific-agent-skills/skills/pyopenms/SKILL.md`
   说明：Processes mass spectrometry data with pyOpenMS. Supports proteomics and metabolomics workflows—feature detection, peptide/protein identification, label-free quantification, adduct/accurate-mass annotation, and complex LC-MS/MS pipelines. Supports extensive file formats and algorithms. For simple spectral comparison and small-molecule library matching use matchms.

133. **pysam** · `references/upstream/scientific-agent-skills/skills/pysam/SKILL.md`
   说明：Provides Python/HTSlib workflows for genomic files. Used when reading, querying, filtering, or writing SAM/BAM/CRAM, VCF/BCF, FASTA/FASTQ, or tabix data with pysam, including pileup, coverage, indexing, and CRAM references.

134. **pytdc** · `references/upstream/scientific-agent-skills/skills/pytdc/SKILL.md`
   说明：Provides Therapeutics Data Commons workflows through PyTDC for registry discovery, dataset access, task-aware splits, evaluator metrics, benchmark groups, and bounded molecular-oracle scoring. Use when working with TDC therapeutic ML datasets or benchmarks.

135. **pytorch-lightning** · `references/upstream/scientific-agent-skills/skills/pytorch-lightning/SKILL.md`
   说明：Deep learning framework (PyTorch Lightning / lightning package). Organize PyTorch code into LightningModules, configure Trainers for multi-GPU/TPU, implement data pipelines, callbacks, logging (W&B, TensorBoard, MLflow), distributed training (DDP, FSDP, DeepSpeed), for scalable neural network training.

136. **pyzotero** · `references/upstream/scientific-agent-skills/skills/pyzotero/SKILL.md`
   说明：Manages Zotero reference libraries using the pyzotero Python client: retrieves, creates, updates, and deletes items, collections, tags, and attachments via the Zotero Web API v3 or local API. Applies when working with Zotero libraries programmatically, managing bibliographic references, exporting citations, searching library contents, uploading PDF attachments, or building research automation workflows that integrate with Zotero.

137. **qiime2-amplicon** · `references/upstream/scientific-agent-skills/skills/qiime2-amplicon/SKILL.md`
   说明：Processes paired-end 16S amplicon reads into QIIME 2 ASVs and taxonomy with retained artifact provenance. Checks paired FASTQ manifests, primer orientation diagnostics, predicted post-trimming overlap, sample IDs, runtime versions and read retention, and guides selection of compatible taxonomic classifiers.

138. **qiskit** · `references/upstream/scientific-agent-skills/skills/qiskit/SKILL.md`
   说明：Builds, simulates, transpiles, and executes quantum circuits with Qiskit and IBM Quantum Runtime. Use for Qiskit 2.x circuits and operators, V2 Sampler or Estimator primitives, target-aware transpilation, local or noisy simulation, IBM QPU execution, Runtime sessions or batches, error mitigation, and Qiskit ecosystem packages.

139. **qutip** · `references/upstream/scientific-agent-skills/skills/qutip/SKILL.md`
   说明：Simulate and audit closed and open quantum-system models with QuTiP 5, including deterministic, trajectory, steady-state, spectral, and phase-space workflows. Use for local quantum-dynamics work where physical assumptions, dimensions, and numerical convergence must be explicit.

140. **rdkit** · `references/upstream/scientific-agent-skills/skills/rdkit/SKILL.md`
   说明：Cheminformatics toolkit for fine-grained molecular control. SMILES/SDF parsing, descriptors (MW, LogP, TPSA), fingerprints, substructure search, 2D/3D generation, similarity, reactions. For standard workflows with simpler interface, use datamol (wrapper around RDKit). Use rdkit for advanced control, custom sanitization, specialized algorithms.

141. **relion** · `references/upstream/scientific-agent-skills/skills/relion/SKILL.md`
   说明：Validates and executes RELION single-particle cryo-EM refinement and half-map postprocessing. Supports STAR optics/acquisition checks, particle-stack consistency, gold-standard half sets, soft-mask validation, diagnostic Fourier shell correlation, and restart guidance.

142. **relsa-severity-assessment** · `references/upstream/scientific-agent-skills/skills/relsa-severity-assessment/SKILL.md`
   说明：Supports multivariate severity assessment and exploratory endpoint-time score forecasting for laboratory animal studies using the RELSA (RELative Severity Assessment) score and ARIMA-based foRcast forecasting. Use when combining welfare readouts — body weight or weight loss, body temperature, clinical or nesting scores, biomarkers, activity, heart rate, burrowing, wheel running — into one severity score per animal per day, when asking which animals are at risk of reaching a humane endpoint at a specified future observation time, when defining attention/danger zones or thresholds on a severity scale by kernel density estimation, or when reporting severity for a 3Rs, refinement, animal-welfare, or EU Directive 2010/63/EU severity-assessment context. Covers directionality ("turned" variables), baseline normalization, reference sets, RELSA weights, ARIMA prediction intervals, and RMSE/PICP/MPIW evaluation.

143. **research-grants** · `references/upstream/scientific-agent-skills/skills/research-grants/SKILL.md`
   说明：Supports research proposal preparation and review for NSF, NIH, DOE, DARPA, and Taiwan NSTC, including opportunity-specific requirements, aims, review criteria, budgets, broader impacts, forms, and resubmissions. Use for investigator-authored grant development, compliance matrices, and proposal critiques.

144. **research-lookup** · `references/upstream/scientific-agent-skills/skills/research-lookup/SKILL.md`
   说明：Compiles current scholarly evidence for a scientific manuscript or research brief when the user explicitly asks to gather literature, references, background evidence, competing findings, or a manuscript research packet. Uses Parallel Search by default, Parallel Extract for source retrieval, Parallel Research for explicitly deep/exhaustive work, optional explicit Parallel Chat, and optional Perplexity only when requested or allowed as a failure fallback.

145. **rowan** · `references/upstream/scientific-agent-skills/skills/rowan/SKILL.md`
   说明：Rowan is a cloud-native molecular modeling and medicinal-chemistry workflow platform with a Python API. Use for pKa and macropKa prediction, conformer and tautomer ensembles, docking and analogue docking, protein-ligand cofolding, MSA generation, molecular dynamics, permeability, descriptor workflows, and related small-molecule or protein modeling tasks. Ideal for programmatic batch screening, multi-step chemistry pipelines, and workflows that would otherwise require maintaining local HPC/GPU infrastructure.

146. **scanpy** · `references/upstream/scientific-agent-skills/skills/scanpy/SKILL.md`
   说明：Performs Scanpy single-cell RNA-seq QC, normalization, HVG selection, PCA/UMAP/t-SNE, clustering, exploratory marker ranking, pseudobulk preparation, visualization, and Seurat or SingleCellExperiment RDS conversion to h5ad. Applies to established exploratory scRNA-seq workflows with explicit count and expression provenance; complementary skills cover scvi-tools models and AnnData format details.

147. **scholar-evaluation** · `references/upstream/scientific-agent-skills/skills/scholar-evaluation/SKILL.md`
   说明：Provides qualitative-first, evidence-traceable developmental review of scholarly works and audit low-stakes research-assessment rubrics with optional local quality controls. Never use for ranking people or consequential decisions.

148. **scientific-brainstorming** · `references/upstream/scientific-agent-skills/skills/scientific-brainstorming/SKILL.md`
   说明：Facilitates evidence-aware scientific ideation with independent generation, structured discussion, explicit assumptions, transparent evaluation, adversarial review, and decision logs. Use for early-stage research brainstorming or prioritizing candidate directions; hand off empirical validation, study design, ethics or regulatory review, and clinical questions to appropriate experts or skills.

149. **scientific-critical-thinking** · `references/upstream/scientific-agent-skills/skills/scientific-critical-thinking/SKILL.md`
   说明：Evaluates scientific claims and evidence quality. Applies to experimental design validity, biases and confounders, statistical interpretation, evidence grading frameworks (GRADE, Cochrane Risk of Bias), and teaching critical analysis. Supports evidence appraisal and identifying flaws; formal peer review writing belongs to peer-review.

150. **scientific-schematics** · `references/upstream/scientific-agent-skills/skills/scientific-schematics/SKILL.md`
   说明：Generates scientific diagram drafts using Nano Banana 2 AI with smart iterative refinement. Uses Gemini 3.7 Flash for quality review. Refines when the review requests improvement, with at most two generations. Specialized in neural network architectures, system diagrams, flowcharts, biological pathways, and complex scientific visualizations.

151. **scientific-slides** · `references/upstream/scientific-agent-skills/skills/scientific-slides/SKILL.md`
   说明：Builds slide decks and presentations for research talks. Used for making PowerPoint slides, conference presentations, seminar talks, research presentations, thesis defense slides, or any scientific talk. Provides slide structure, design templates, timing guidance, and visual validation. Works with PowerPoint and LaTeX Beamer.

152. **scientific-visualization** · `references/upstream/scientific-agent-skills/skills/scientific-visualization/SKILL.md`
   说明：Creates and audits truthful, accessible, publication-ready scientific figures with Matplotlib, Seaborn, or Plotly. Use it for figure design, multi-panel layouts, uncertainty and missing-data displays, color/contrast review, image metadata validation, and journal export planning.

153. **scientific-writing** · `references/upstream/scientific-agent-skills/skills/scientific-writing/SKILL.md`
   说明：Drafts, revises, and audits scientific manuscripts or reports with explicit evidence provenance, reporting-guideline coverage, authorship accountability, confidentiality controls, and local consistency checks. Use for manuscript sections, references, declarations, tables, figures, or submission preparation when scientific accuracy and traceability matter.

154. **scikit-bio** · `references/upstream/scientific-agent-skills/skills/scikit-bio/SKILL.md`
   说明：Biological data toolkit. Sequence analysis, alignments, phylogenetic trees, diversity metrics (alpha/beta, UniFrac), ordination (PCoA), PERMANOVA, FASTA/Newick I/O, for microbiome analysis.

155. **scikit-learn** · `references/upstream/scientific-agent-skills/skills/scikit-learn/SKILL.md`
   说明：Supports machine learning in Python with scikit-learn. Applies when working with supervised learning (classification, regression), unsupervised learning (clustering, dimensionality reduction), model evaluation, hyperparameter tuning, preprocessing, or building ML pipelines. Provides comprehensive reference documentation for algorithms, preprocessing techniques, pipelines, and best practices.

156. **scikit-survival** · `references/upstream/scientific-agent-skills/skills/scikit-survival/SKILL.md`
   说明：Builds, evaluates, and audits right-censored or competing-risk survival workflows with scikit-survival, including leakage-safe preprocessing, model selection, probability prediction, and censoring-aware metrics.

157. **scvelo** · `references/upstream/scientific-agent-skills/skills/scvelo/SKILL.md`
   说明：Performs RNA velocity analysis with scVelo from spliced and unspliced single-cell RNA counts. Fits deterministic or dynamical models, examines gene phase portraits, builds velocity graphs, estimates relative latent time, and ranks velocity-associated genes. Use for directional trajectory hypotheses and kinetic-model diagnostics alongside Scanpy; velocity alone does not establish cell fate or causal drivers.

158. **scvi-tools** · `references/upstream/scientific-agent-skills/skills/scvi-tools/SKILL.md`
   说明：Fits probabilistic models for single-cell omics, including scVI batch integration, scANVI annotation, totalVI CITE-seq, MultiVI RNA/ATAC integration, and posterior differential expression. Use for generative modeling, reference mapping, multimodal analysis, or model-based uncertainty; use scanpy for standard preprocessing and exploratory analysis.

159. **seaborn** · `references/upstream/scientific-agent-skills/skills/seaborn/SKILL.md`
   说明：Creates Seaborn statistical visualizations with pandas integration for distributions, relationships, categorical comparisons, regression displays, pair plots, and heatmaps. Supports function and objects interfaces with explicit aggregation, uncertainty, and missing-data handling. Best suited to static exploratory plots; plotly covers interactive figures and scientific-visualization covers publication styling.

160. **shap** · `references/upstream/scientific-agent-skills/skills/shap/SKILL.md`
   说明：Explain and audit machine-learning predictions with SHAP. Use for selecting SHAP explainers and maskers, computing and validating feature attributions, handling multi-output explanations, and producing local or global SHAP visualizations.

161. **simpy** · `references/upstream/scientific-agent-skills/skills/simpy/SKILL.md`
   说明：Builds, inspects, tests, and analyzes bounded process-based discrete-event simulations with SimPy. Use for event scheduling, resource queues, interrupts, monitoring, independent replications, warm-up, and reproducible output analysis.

162. **stable-baselines3** · `references/upstream/scientific-agent-skills/skills/stable-baselines3/SKILL.md`
   说明：Trains and evaluates single-agent reinforcement learning with Stable Baselines3 (PPO, SAC, DQN, TD3, DDPG, A2C), Gymnasium custom environments, vectorized rollouts, callbacks, and checkpoint normalization. Applies to reproducible RL experiments, continuous control, discrete actions, and SB3-Contrib recurrent or masked policies.

163. **statistical-analysis** · `references/upstream/scientific-agent-skills/skills/statistical-analysis/SKILL.md`
   说明：Guided statistical analysis for research data - test selection, assumption checking, effect sizes, power analysis, Bayesian alternatives, and APA-formatted reporting. Use whenever a user wants to compare groups, test a hypothesis, analyze experimental or survey data, check statistical assumptions, compute required sample sizes, or write up results - even if they never name a specific test. Covers t-tests, ANOVA, chi-square, correlation, regression, non-parametric and Bayesian methods. For low-level model APIs, see the statsmodels and pymc skills.

164. **statistical-power** · `references/upstream/scientific-agent-skills/skills/statistical-power/SKILL.md`
   说明：Calculates sample sizes and statistical power for study planning. Applies when someone asks "how many subjects/samples/replicates do I need", wants an a priori power analysis, a minimum detectable effect (MDE), a power curve, or needs to justify a sample size for a grant, IRB protocol, or pre-registration. Covers closed-form power for t-tests, ANOVA, proportions, correlations, chi-square, and regression, plus simulation-based (Monte Carlo) power for complex designs — logistic/Poisson regression, mixed models, cluster-randomized trials, survival, and interactions. Also handles requests that only mention an effect size, alpha, or "80% power" without saying "power analysis" explicitly. For laying out the study (randomization, blocking, factorial/DOE, crossover, sequential designs) use experimental-design; for analyzing data already collected and reporting it use statistical-analysis.

165. **statsmodels** · `references/upstream/scientific-agent-skills/skills/statsmodels/SKILL.md`
   说明：Fits and diagnoses Python statistical models including OLS, GLM, discrete and mixed models, ARIMA and SARIMAX. Supports coefficient inference, marginal effects, model comparison and time series forecasting with explicit design and uncertainty checks. Used for econometrics and statistical modeling; for guided test selection with APA reporting, see statistical-analysis.

166. **sympy** · `references/upstream/scientific-agent-skills/skills/sympy/SKILL.md`
   说明：Performs exact symbolic mathematics with SymPy for algebra, calculus, equation solving, symbolic linear algebra, physics, and lambdify or LaTeX code generation. Use when a task needs symbolic results, explicit assumptions, or exact arithmetic; use NumPy or SciPy for purely numerical workloads.

167. **tamarind** · `references/upstream/scientific-agent-skills/skills/tamarind/SKILL.md`
   说明：Provides access to a collection of open-source molecular design and structural biology tools on the Tamarind Bio platform, via its REST API or MCP server — no local GPUs required. Tamarind bundles popular open-source models for structure prediction (AlphaFold, Boltz, Chai, ESMFold), protein, binder, and de novo design (RFdiffusion, ProteinMPNN, BoltzGen), antibody and nanobody design and developability, protein-ligand docking (DiffDock, Autodock Vina), binding-affinity prediction, MSA generation, and molecular dynamics. Use when the user mentions Tamarind or tamarind.bio, wants to run any of these open-source tools in the cloud, references app.tamarind.bio/api or the x-api-key header, or needs to submit batches of sequences for structural or biophysical characterization.

168. **tellurium** · `references/upstream/scientific-agent-skills/skills/tellurium/SKILL.md`
   说明：Simulates biochemical kinetic models from SBML or Antimony with Tellurium and libRoadRunner, checks model units, compares deterministic parameter perturbations, and exports and replays SBML plus SED-ML COMBINE archives. Use for reaction-network time courses, kinetic parameters, concentration dynamics and reproducible simulation experiments; steady-state constraint-based metabolic flux analysis belongs to cobrapy.

169. **tiledbvcf** · `references/upstream/scientific-agent-skills/skills/tiledbvcf/SKILL.md`
   说明：Stores and retrieves genomic variant calls with TileDB-VCF. Use for indexed single-sample VCF/BCF ingestion, incremental cohorts, region and sample queries, streaming results, allele statistics, QC, and VCF/BCF export locally or through TileDB Cloud.

170. **timesfm-forecasting** · `references/upstream/scientific-agent-skills/skills/timesfm-forecasting/SKILL.md`
   说明：Performs zero-shot time-series forecasting with Google's TimesFM, including regular-grid CSV preparation, quantile forecasts, XReg covariates, and held-out evaluation. Uses the Apache-licensed TimesFM 2.5 checkpoint by default and documents the distinct TimesFM 3.0 multivariate API and weight-license requirements.

171. **torch-geometric** · `references/upstream/scientific-agent-skills/skills/torch-geometric/SKILL.md`
   说明：Supports PyTorch Geometric (PyG) graph neural networks — node/link/graph classification, message passing (GCN, GAT, GraphSAGE, GIN), heterogeneous graphs, neighbor sampling, and custom datasets. Use when working with torch_geometric, not for general NetworkX analytics or non-graph PyTorch models.

172. **torchdrug** · `references/upstream/scientific-agent-skills/skills/torchdrug/SKILL.md`
   说明：Builds and troubleshoots TorchDrug 0.2.1 workflows for molecular graphs, property prediction, self-supervised pretraining, molecule generation, retrosynthesis, protein representation learning, and knowledge graph reasoning. Use when code imports torchdrug or needs its datasets, models, tasks, or Engine.

173. **transformers** · `references/upstream/scientific-agent-skills/skills/transformers/SKILL.md`
   说明：Hugging Face Transformers for loading Hub models, running pipeline inference, text generation, and Trainer fine-tuning on NLP, vision, audio, and multimodal tasks. Applies when working with AutoModel, pipelines, tokenizers, generation configs, or TrainingArguments within Transformers.

174. **treatment-plans** · `references/upstream/scientific-agent-skills/skills/treatment-plans/SKILL.md`
   说明：Formats and structurally validates local treatment-plan documentation after clinical decisions have already been supplied and verified by authorized licensed professionals. Use for source traceability, clinician-authored intervention records, goals and checkpoints, shared-decision records, reconciliation handoffs, and release gates—not for clinical decision-making.

175. **umap-learn** · `references/upstream/scientific-agent-skills/skills/umap-learn/SKILL.md`
   说明：Applies UMAP-learn to nonlinear dimensionality reduction, 2D/3D embeddings, clustering preprocessing, supervised or semi-supervised UMAP, DensMAP, AlignedUMAP, and Parametric UMAP workflows.

176. **uncertainty-and-units** · `references/upstream/scientific-agent-skills/skills/uncertainty-and-units/SKILL.md`
   说明：Tracks physical units and propagates measurement uncertainty in scientific calculations using pint and uncertainties. Use for unit conversion and dimensional checking, GUM uncertainty budgets, Type A and Type B evaluation, coverage factors and expanded uncertainty, Monte Carlo propagation, significant-figure and plus-minus reporting, error propagation through curve fits, CODATA constants, auditing Python code for stripped units or broken uncertainty propagation, and order-of-magnitude plausibility checks using dimensionless groups (Reynolds, Peclet, Damkohler, Knudsen, Biot, Womersley), characteristic scales such as diffusion time or Debye length, and observed magnitude ranges. Trigger on "is this number physically reasonable", "sanity check these units", "what regime is this flow in", or a result that looks off by orders of magnitude.

177. **usfiscaldata** · `references/upstream/scientific-agent-skills/skills/usfiscaldata/SKILL.md`
   说明：Queries the U.S. Treasury Fiscal Data REST API for federal financial data. No API key required. Use for national debt (Debt to the Penny), Daily Treasury Statements, Monthly Treasury Statements, Treasury securities auctions, interest rates, foreign exchange rates, savings bonds, or U.S. government revenue and spending statistics.

178. **vaex** · `references/upstream/scientific-agent-skills/skills/vaex/SKILL.md`
   说明：Processes large tabular scientific datasets with Vaex expressions, filtered views, streamed statistics, binned visualizations, and file conversion. Use for larger-than-RAM HDF5, Arrow, CSV, or Parquet analysis, virtual feature engineering, or Vaex ML preprocessing; distinguishes these operations from estimators and conversions that materialize data.

179. **venue-templates** · `references/upstream/scientific-agent-skills/skills/venue-templates/SKILL.md`
   说明：Prepares journal manuscripts, conference papers, research posters, and grant documents using venue-specific formatting guidance and bundled LaTeX scaffolds. Supports selecting an official template, checking current page or anonymity rules, adapting academic writing to a venue, or inspecting a submission PDF.

180. **waypoint-bio** · `references/upstream/scientific-agent-skills/skills/waypoint-bio/SKILL.md`
   说明：Supports work with Outpost Bio's open microbiome foundation models - the Waypoint checkpoints (Waypoint-6m, Waypoint-45m, Waypoint-170m), the Atlas pretraining corpus, the Compass eight-task benchmark, or the `waypoint` CLI from the `waypoint-bio` package. Covers embedding microbiome samples, fine-tuning on taxonomic abundance data, benchmarking a checkpoint on Compass, pretraining a GPT-2 model on taxonomic abundance profiles, and converting MetaPhlAn, Kraken2, QIIME 2, or MGnify abundance tables into waypoint format.

181. **what-if-oracle** · `references/upstream/scientific-agent-skills/skills/what-if-oracle/SKILL.md`
   说明：Supports structured what-if scenario analysis for research planning, experimental contingencies, and scientific project decisions. Explores favorable, reference, adverse, wild-card, contrarian, and second-order scenarios with explicit assumptions, evidence, and decision triggers. Use to stress-test a research plan under uncertainty; scenario narratives do not estimate causal effects or calibrated forecast probabilities.

182. **zarr-python** · `references/upstream/scientific-agent-skills/skills/zarr-python/SKILL.md`
   说明：Stores and queries chunked N-D scientific arrays with Zarr-Python 3, including codecs, sharding, S3/GCS storage, and NumPy/Dask/Xarray integration. Use for array layout, bounded I/O, format migration, or scientific metadata preservation.

## nature-skills（24 个）

183. **nature-academic-search** · `references/upstream/nature-skills/skills/nature-academic-search/SKILL.md`
   说明：Search literature across sources, verify or manage citations, and build MeSH strategies or citation-impact audits. Use for 文献检索、引文核对、参考文献管理、严格他引 and evidence-backed citer profiles; not for translating a paper or drafting manuscript prose.

184. **nature-citation** · `references/upstream/nature-skills/skills/nature-citation/SKILL.md`
   说明：Find and verify Nature/CNS-family literature supporting manuscript claims, with claim-to-source mapping and reference-manager export. Use for Nature系列引用、CNS支撑文献、分段补引用 when this journal scope is requested; use broader literature search for unrestricted sources.

185. **nature-data** · `references/upstream/nature-skills/skills/nature-data/SKILL.md`
   说明：Draft or audit manuscript Data/Code Availability statements, dataset access routes, repository plans, and FAIR metadata. Use for 数据可用性声明、数据共享、数据仓库选择 and dataset citations; not general data cleaning or statistical analysis.

186. **nature-downloader** · `references/upstream/nature-skills/skills/nature-downloader/SKILL.md`
   说明：Use when a user needs lawful academic full text, CNKI institutional access, English OA retrieval, publisher API access, institutional browser fallback, or supporting information downloads.

187. **nature-experiment-log** · `references/upstream/nature-skills/skills/nature-experiment-log/SKILL.md`
   说明：标准化实验日志记录——直接上传或读取本地图片、语音和文字，产出带 YAML frontmatter 的 Markdown；可选集成飞书 CLI 与 Obsidian。

188. **nature-figure** · `references/upstream/nature-skills/skills/nature-figure/SKILL.md`
   说明：Create, revise, audit, and export manuscript scientific figures in Python or R. Use for 论文配图、科研绘图、多面板图 and submission-ready plots, or explicitly requested AI-generated graphical abstracts and mechanism schematics. Not for interactive dashboards, data cleaning, or statistics-only analysis.

189. **nature-image2ppt** · `references/upstream/nature-skills/skills/nature-image2ppt/SKILL.md`
   说明：Reconstruct slide images, screenshots, scanned PDFs, or image-only PPTX files as object-level editable PowerPoint. Use for 图片转可编辑PPT、截图还原PPT and diagram reconstruction; not authoring a new deck from research notes.

190. **nature-literature-pipeline** · `references/upstream/nature-skills/skills/nature-literature-pipeline/SKILL.md`
   说明：Complete automated literature discovery pipeline: multi-source search → six-dimension scoring → fine reading → formatted delivery → archival. Combines a configurable engine with daily cron-driven application layer. Works with Feishu, Telegram, or any messaging platform.

191. **nature-paper-card** · `references/upstream/nature-skills/skills/nature-paper-card/SKILL.md`
   说明：Build a structured deep-reading Paper Card for one scientific paper, analysing methods, experiment-to-claim evidence, limitations, and research ideas. Use for 论文精读卡、方法拆解、证据链分析; not full-paper bilingual translation or formal peer review.

192. **nature-paper-to-patent** · `references/upstream/nature-skills/skills/nature-paper-to-patent/SKILL.md`
   说明：Turn research papers or inventor materials into evidence-grounded Chinese invention patent drafts and technical disclosures. Use for 技术交底书、专利撰写、现有技术对比 and Chinese DOCX patent packages; not general manuscript writing.

193. **nature-paper-trans** · `references/upstream/nature-skills/skills/nature-paper-trans/SKILL.md`
   说明：将英文论文 PDF 的指定页面或全文逐页翻译为简体中文图片型 PDF，尽量保留原文的版式、分栏、图表和公式；最终仅交付中文 PDF。用于论文阅读翻译，不用于可编辑 Word 重建或逐字审校。

194. **nature-paper-xray** · `references/upstream/nature-skills/skills/nature-paper-xray/SKILL.md`
   说明：Read one supplied paper closely enough to reconstruct how its authors actually got there, rather than restating what the abstract claims. Use for 精读论文, 讲透这篇论文, 把这篇读懂, 作者为什么这么设计, 这个公式怎么推出来的, paper x-ray, and deep single-paper comprehension before building on, reviewing, presenting, or citing that paper. Recovers the real starting point and the bet the authors placed, separates load-bearing design from decoration, grounds each key formula in a worked micro-example with concrete numbers, and checks how far the evidence actually reaches, including where the authors are confident and where the paper does not report something. Delivers a structured Markdown long-read by default. Not a summary, not a translation, not a peer review.

195. **nature-paper2ppt** · `references/upstream/nature-skills/skills/nature-paper2ppt/SKILL.md`
   说明：Create or improve a Chinese academic PPTX from a scientific paper or research reading notes, with source figures and speaker notes. Use for 论文做PPT、文献汇报、组会PPT and paper-based conference or defense presentations.

196. **nature-paper2word** · `references/upstream/nature-skills/skills/nature-paper2word/SKILL.md`
   说明：Compile an academic Markdown manuscript into a journal- or school-compliant Word (.docx): declared typography, native OMML equations, three-line tables, cross-references, per-section page numbers, CSL bibliographies (GB/T 7714, APA, Nature, IEEE), and pre/post-export quality gates. 把学术论文的 Markdown 稿件导出为符合期刊或学位论文规范的 Word：摘要、公式编号、三线表、题注、交叉引用、目录域、参考文献。Use when the user wants a submission-ready .docx — 论文转 Word、学位论文排版、期刊投稿排版、prepare submission docx — or a readable copy of a manuscript. Not for PDF, HTML or LaTeX output, and not for slide decks or grant forms. Also use for reference-paper reformatting and format requirements supplied as PDF, Word, images or pasted text, with automatic image-text recognition. 参考论文样式提取、按参考文档重排版、期刊排版要求、图片与扫描件识别。

197. **nature-polishing** · `references/upstream/nature-skills/skills/nature-polishing/SKILL.md`
   说明：Polish, translate, or tighten existing academic prose while preserving facts, terminology, and evidence boundaries. Use for 论文润色、学术翻译、正文精简, or manuscript LaTeX layout fixes. Use nature-writing when the main task is drafting new sections or rebuilding the manuscript argument.

198. **researchwrite** · `references/upstream/nature-skills/skills/nature-proposal-writer/SKILL.md`
   说明：Compose, revise, or audit research proposals, opening reports, and research plans from supporting evidence. Use for 研究计划、开题报告、科研项目申请书. Invoked as researchwrite for compatibility; use nature-writing for general manuscript sections.

199. **nature-reader** · `references/upstream/nature-skills/skills/nature-reader/SKILL.md`
   说明：Create source-grounded Chinese-English paper readers with aligned text, figures, tables, and equations. Use for 全文翻译、中英文对照、论文精读 or source-linked questions about a paper; respect a requested excerpt or question without generating a full reader.

200. **nature-ref-verifier** · `references/upstream/nature-skills/skills/nature-ref-verifier/SKILL.md`
   说明：对学术文献逐条执行多源交叉验证，逐字段对比作者、标题、年份、卷期、页码， 标记卷年/DOI年冲突、作者顺序异常、页码偏差等问题，输出结构化验证报告。 可批量处理整篇论文/开题报告的参考文献列表，也可单条校验，支持与 Zotero 同步修正。

201. **nature-response** · `references/upstream/nature-skills/skills/nature-response/SKILL.md`
   说明：Draft, audit, or revise responses to peer review, revision cover letters, and marked-manuscript or LaTeX revision packages. Use for 审稿意见回复、逐点回复、返修信、 rebuttals and edits to existing response drafts. Initial-submission materials belong to nature-writing; simulated peer review belongs to nature-reviewer.

202. **nature-reviewer** · `references/upstream/nature-skills/skills/nature-reviewer/SKILL.md`
   说明：Provide evidence-grounded mock peer review of scientific manuscripts or excerpts, covering significance, validity, and major/minor concerns. Use for 模拟审稿、投稿前自审、审稿人视角评估; not author rebuttal drafting.

203. **nature-shared** · `references/upstream/nature-skills/skills/nature-shared/SKILL.md`
   说明：Internal shared-reference support package for installed Nature Skills, including nature-writing, nature-polishing, nature-response, nature-reader, and nature-paper2ppt. Do not invoke it as a standalone user workflow. Load only the specific core or journal-format file requested by another Nature skill.

204. **nature-social-science** · `references/upstream/nature-skills/skills/nature-social-science/SKILL.md`
   说明：社会科学及相邻学科学术写作与选题论证工作台，覆盖选题构思、文献梳理、论证组织、学术表达四大要素。Use for 找论文题目/研究问题、把兴趣或宽泛主题变成可讨论的研究方向、文献综述与领域版图、区分"研究少"与真正未决的知识问题、设计证据路线与主张边界、新颖性审计与"审稿人2"式攻击、博士/论文可行性评估、导师沟通话术、或检查论文中的过度断言与概念混用。也适用于开题报告、研究计划书、学位论文的选题阶段与论证自检。

205. **nature-statistics** · `references/upstream/nature-skills/skills/nature-statistics/SKILL.md`
   说明：Audit or improve manuscript statistical reporting, including experimental units, replication, uncertainty, tests, and figure statistics. Use for 统计审查、统计方法小节、图注统计 and reviewer concerns; compute new analyses only when requested with data.

206. **nature-writing** · `references/upstream/nature-skills/skills/nature-writing/SKILL.md`
   说明：Draft or restructure scientific manuscript arguments, sections, and initial-submission materials from author-provided evidence. Use for 论文写作、章节起草、论证重构、正文压缩、首次投稿材料. Use nature-polishing for language-only edits to existing prose and nature-response for post-decision correspondence.

## research-paper-writing-skills（1 个）

207. **research-paper-writing** · `references/upstream/research-paper-writing-skills/research-paper-writing/SKILL.md`
   说明：Improve academic paper writing quality for ML/CV/NLP-style papers with clear section structure, paragraph flow, and reviewer-facing presentation. Use when drafting or revising Abstract, Introduction, Related Work, Method, Experiments, or Conclusion; polishing figures/tables; checking claim-support alignment; or performing self-review before submission.

## qinyan-academic-skills（187 个）

### 01-论文检索与文献管理（10 个）

208. **bgpt-paper-search** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/bgpt-paper-search/SKILL.md`
   说明：Search scientific papers and retrieve structured experimental data extracted from full-text studies via the BGPT MCP server. Returns 25+ fields per paper including methods, results, sample sizes, quality scores, and conclusions. Use for literature reviews, evidence synthesis, and finding experimental details not available in abstracts alone.

209. **biorxiv-database** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/biorxiv-database/SKILL.md`
   说明：Efficient database search tool for bioRxiv preprint server. Use this skill when searching for life sciences preprints by keywords, authors, date ranges, or categories, retrieving paper metadata, downloading PDFs, or conducting literature reviews.

210. **citation-management** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/citation-management/SKILL.md`
   说明：Comprehensive citation management for academic research. Search Google Scholar and PubMed for papers, extract accurate metadata, validate citations, and generate properly formatted BibTeX entries. This skill should be used when you need to find papers, verify citation information, convert DOIs to BibTeX, or ensure reference accuracy in scientific writing.

211. **literature-review** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/literature-review/SKILL.md`
   说明：Conduct comprehensive, systematic literature reviews using multiple academic databases (PubMed, arXiv, bioRxiv, Semantic Scholar, etc.). This skill should be used when conducting systematic literature reviews, meta-analyses, research synthesis, or comprehensive literature searches across biomedical, scientific, and technical domains. Creates professionally formatted markdown documents and PDFs with verified citations in multiple citation styles (APA, Nature, Vancouver, etc.).

212. **openalex-database** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/openalex-database/SKILL.md`
   说明：Query and analyze scholarly literature using the OpenAlex database. This skill should be used when searching for academic papers, analyzing research trends, finding works by authors or institutions, tracking citations, discovering open access publications, or conducting bibliometric analysis across 240M+ scholarly works. Use for literature searches, research output analysis, citation analysis, and academic database queries.

213. **parallel-web** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/parallel-web/SKILL.md`
   说明：Search the web, extract URL content, and run deep research using the Parallel Chat API and Extract API. Use for ALL web searches, research queries, and general information gathering. Provides synthesized summaries with citations.

214. **perplexity-search** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/perplexity-search/SKILL.md`
   说明：Perform AI-powered web searches with real-time information using Perplexity models via LiteLLM and OpenRouter. This skill should be used when conducting web searches for current information, finding recent scientific literature, getting grounded answers with source citations, or accessing information beyond the model knowledge cutoff. Provides access to multiple Perplexity models including Sonar Pro, Sonar Pro Search (advanced agentic search), and Sonar Reasoning Pro through a single OpenRouter API key.

215. **pubmed-database** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/pubmed-database/SKILL.md`
   说明：Direct REST API access to PubMed. Advanced Boolean/MeSH queries, E-utilities API, batch processing, citation management. For Python workflows, prefer biopython (Bio.Entrez). Use this for direct HTTP/REST work or custom API implementations.

216. **pyzotero** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/pyzotero/SKILL.md`
   说明：Interact with Zotero reference management libraries using the pyzotero Python client. Retrieve, create, update, and delete items, collections, tags, and attachments via the Zotero Web API v3. Use this skill when working with Zotero libraries programmatically, managing bibliographic references, exporting citations, searching library contents, uploading PDF attachments, or building research automation workflows that integrate with Zotero.

217. **research-lookup** · `references/upstream/qinyan-academic-skills/skills/01-论文检索与文献管理/research-lookup/SKILL.md`
   说明：Look up current research information using the Parallel Chat API (primary) or Perplexity sonar-pro-search (academic paper searches). Automatically routes queries to the best backend. Use for finding papers, gathering research data, and verifying scientific information.

### 02-科学写作与学术交流（6 个）

218. **medical-imaging-review** · `references/upstream/qinyan-academic-skills/skills/02-科学写作与学术交流/medical-imaging-review/SKILL.md`
   说明：Write comprehensive literature reviews for medical imaging AI research. Use when writing survey papers, systematic reviews, or literature analyses on topics like segmentation, detection, classification in CT, MRI, X-ray, ultrasound, or pathology imaging. Triggers on requests for "review paper", "survey", "literature review", "综述", "systematic review", or mentions of writing academic reviews on deep learning for medical imaging.

219. **paper-2-web** · `references/upstream/qinyan-academic-skills/skills/02-科学写作与学术交流/paper-2-web/SKILL.md`
   说明：This skill should be used when converting academic papers into promotional and presentation formats including interactive websites (Paper2Web), presentation videos (Paper2Video), and conference posters (Paper2Poster). Use this skill for tasks involving paper dissemination, conference preparation, creating explorable academic homepages, generating video abstracts, or producing print-ready posters from LaTeX or PDF sources.

220. **peer-review** · `references/upstream/qinyan-academic-skills/skills/02-科学写作与学术交流/peer-review/SKILL.md`
   说明：Structured manuscript/grant review with checklist-based evaluation. Use when writing formal peer reviews with specific criteria methodology assessment, statistical validity, reporting standards compliance (CONSORT/STROBE), and constructive feedback. Best for actual review writing, manuscript revision. For evaluating claims/evidence quality use scientific-critical-thinking; for quantitative scoring frameworks use scholar-evaluation.

221. **research-proposal** · `references/upstream/qinyan-academic-skills/skills/02-科学写作与学术交流/research-proposal/SKILL.md`
   说明：Generate academic research proposals for PhD applications. Use when user asks to "write a research proposal", "create PhD proposal", "generate research plan", "撰写研究计划", "写博士申请", "doctoral proposal", or mentions specific research topics for PhD application. Supports STEM, humanities, and social sciences with field-specific adaptations. Follows Nature Reviews-style academic writing conventions. Supports both English and Chinese output based on user preference.

222. **scientific-writing** · `references/upstream/qinyan-academic-skills/skills/02-科学写作与学术交流/scientific-writing/SKILL.md`
   说明：Core skill for the deep research and writing tool. Write scientific manuscripts in full paragraphs (never bullet points). Use two-stage process with (1) section outlines with key points using research-lookup then (2) convert to flowing prose. IMRAD structure, citations (APA/AMA/Vancouver), figures/tables, reporting guidelines (CONSORT/STROBE/PRISMA), for research papers and journal submissions.

223. **venue-templates** · `references/upstream/qinyan-academic-skills/skills/02-科学写作与学术交流/venue-templates/SKILL.md`
   说明：Access comprehensive LaTeX templates, formatting requirements, and submission guidelines for major scientific publication venues (Nature, Science, PLOS, IEEE, ACM), academic conferences (NeurIPS, ICML, CVPR, CHI), research posters, and grant proposals (NSF, NIH, DOE, DARPA). This skill should be used when preparing manuscripts for journal submission, conference papers, research posters, or grant proposals and need venue-specific formatting requirements and templates.

### 03-学术演示与可视化（9 个）

224. **generate-image** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/generate-image/SKILL.md`
   说明：Generate or edit images using AI models (FLUX, Nano Banana 2). Use for general-purpose image generation including photos, illustrations, artwork, visual assets, concept art, and any image that is not a technical diagram or schematic. For flowcharts, circuits, pathways, and technical diagrams, use the scientific-schematics skill instead.

225. **infographics** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/infographics/SKILL.md`
   说明：Create professional infographics using Nano Banana Pro AI with smart iterative refinement. Uses Gemini 3 Pro for quality review. Integrates research-lookup and web search for accurate data. Supports 10 infographic types, 8 industry styles, and colorblind-safe palettes.

226. **latex-posters** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/latex-posters/SKILL.md`
   说明：Create professional research posters in LaTeX using beamerposter, tikzposter, or baposter. Support for conference presentations, academic posters, and scientific communication. Includes layout design, color schemes, multi-column formats, figure integration, and poster-specific best practices for visual communication.

227. **markdown-mermaid-writing** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/markdown-mermaid-writing/SKILL.md`
   说明：Comprehensive markdown and Mermaid diagram writing skill. Use when creating any scientific document, report, analysis, or visualization. Establishes text-based diagrams as the default documentation standard with full style guides (markdown + mermaid), 24 diagram type references, and 9 document templates.

228. **paper-slide-deck** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/paper-slide-deck/SKILL.md`
   说明：Generate professional slide deck images from academic papers and content. Creates comprehensive outlines with style instructions, auto-detects figures from PDFs, then generates individual slide images. Use when user asks to "create slides", "make a presentation", "generate deck", or "slide deck" for papers.

229. **pptx-posters** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/pptx-posters/SKILL.md`
   说明：Create research posters using HTML/CSS that can be exported to PDF or PPTX. Use this skill ONLY when the user explicitly requests PowerPoint/PPTX poster format. For standard research posters, use latex-posters instead. This skill provides modern web-based poster design with responsive layouts and easy visual integration.

230. **scientific-schematics** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/scientific-schematics/SKILL.md`
   说明：Create publication-quality scientific diagrams using Nano Banana 2 AI with smart iterative refinement. Uses Gemini 3.1 Pro Preview for quality review. Only regenerates if quality is below threshold for your document type. Specialized in neural network architectures, system diagrams, flowcharts, biological pathways, and complex scientific visualizations.

231. **scientific-slides** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/scientific-slides/SKILL.md`
   说明：Build slide decks and presentations for research talks. Use this for making PowerPoint slides, conference presentations, seminar talks, research presentations, thesis defense slides, or any scientific talk. Provides slide structure, design templates, timing guidance, and visual validation. Works with PowerPoint and LaTeX Beamer.

232. **scientific-visualization** · `references/upstream/qinyan-academic-skills/skills/03-学术演示与可视化/scientific-visualization/SKILL.md`
   说明：Meta-skill for publication-ready figures. Use when creating journal submission figures requiring multi-panel layouts, significance annotations, error bars, colorblind-safe palettes, and specific journal formatting (Nature, Science, Cell). Orchestrates matplotlib/seaborn/plotly with publication styles. For quick exploration use seaborn or plotly directly.

### 04-研究方法与科学思维（10 个）

233. **consciousness-council** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/consciousness-council/SKILL.md`
   说明：Run a multi-perspective Mind Council deliberation on any question, decision, or creative challenge. Use this skill whenever the user wants diverse viewpoints, needs help making a tough decision, asks for a council/panel/board discussion, wants to explore a problem from multiple angles, requests devil's advocate analysis, or says things like "what would different experts think about this", "help me think through this from all sides", "council mode", "mind council", or "deliberate on this". Also trigger when the user faces a dilemma, trade-off, or complex choice with no obvious answer.

234. **dhdna-profiler** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/dhdna-profiler/SKILL.md`
   说明：Extract cognitive patterns and thinking fingerprints from any text. Use this skill when the user wants to analyze how someone thinks, understand cognitive style, profile writing or speech patterns, compare thinking styles between people, asks "what's my thinking style", "analyze how this person reasons", "cognitive profile", "thinking pattern", "DHDNA", "digital DNA", or wants to understand the mind behind any text. Also trigger when the user provides text and wants deeper insight into the author's reasoning patterns, decision-making style, or cognitive signature.

235. **hypothesis-generation** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/hypothesis-generation/SKILL.md`
   说明：Structured hypothesis formulation from observations. Use when you have experimental observations or data and need to formulate testable hypotheses with predictions, propose mechanisms, and design experiments to test them. Follows scientific method framework. For open-ended ideation use scientific-brainstorming; for automated LLM-driven hypothesis testing on datasets use hypogenic.

236. **nsfc-proposal** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/nsfc-proposal/SKILL.md`
   说明：撰写国家自然科学基金（NSFC）申请书，覆盖青年科学基金（C类）、优秀青年科学基金（B类）、国家杰出青年科学基金（A类）2026年度最新规范。提供分阶段写作工作流：基本信息、摘要、立项依据、研究内容、研究基础、个人简历、伦理与AI辅助声明等模块；内置文献检索策略与质量自查清单。工具中性，适配 Claude Code / Cursor / Codex / OpenClaw / Gemini CLI。触发词：国家自然科学基金、国自然、NSFC、青基、青年基金、优青、杰青、面上项目、natural science foundation of china、nsfc grant、青年科学基金申报

237. **nssfc-proposal** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/nssfc-proposal/SKILL.md`
   说明：撰写国家社会科学基金（NSSFC）年度项目申请书，依据 2025 年全国哲学社会科学工作办公室官方模板，覆盖重点项目（A）、一般项目（B）、青年项目（C）、西部项目（X）四类。提供分阶段写作工作流：数据表、选题说明（300字）、选题依据、研究内容、创新之处、研究基础、经费概算、活页匿名化等模块；内置社科文献检索策略与质量自查清单。工具中性，适配 Claude Code / Cursor / Codex / OpenClaw / Gemini CLI。触发词：国家社会科学基金、国社科、社科基金、NSSFC、哲学社会科学、重点项目、一般项目、青年项目、西部项目、社科申报、活页

238. **research-grants** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/research-grants/SKILL.md`
   说明：Write competitive research proposals for NSF, NIH, DOE, DARPA, and Taiwan NSTC. Agency-specific formatting, review criteria, budget preparation, broader impacts, significance statements, innovation narratives, and compliance with submission requirements.

239. **scholar-evaluation** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/scholar-evaluation/SKILL.md`
   说明：Systematically evaluate scholarly work using the ScholarEval framework, providing structured assessment across research quality dimensions including problem formulation, methodology, analysis, and writing with quantitative scoring and actionable feedback.

240. **scientific-brainstorming** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/scientific-brainstorming/SKILL.md`
   说明：Creative research ideation and exploration. Use for open-ended brainstorming sessions, exploring interdisciplinary connections, challenging assumptions, or identifying research gaps. Best for early-stage research planning when you do not have specific observations yet. For formulating testable hypotheses from data use hypothesis-generation.

241. **scientific-critical-thinking** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/scientific-critical-thinking/SKILL.md`
   说明：Evaluate scientific claims and evidence quality. Use for assessing experimental design validity, identifying biases and confounders, applying evidence grading frameworks (GRADE, Cochrane Risk of Bias), or teaching critical analysis. Best for understanding evidence quality, identifying flaws. For formal peer review writing use peer-review.

242. **what-if-oracle** · `references/upstream/qinyan-academic-skills/skills/04-研究方法与科学思维/what-if-oracle/SKILL.md`
   说明：Run structured What-If scenario analysis with multi-branch possibility exploration. Use this skill when the user asks speculative questions like "what if...", "what would happen if...", "what are the possibilities", "explore scenarios", "scenario analysis", "possibility space", "what could go wrong", "best case / worst case", "risk analysis", "contingency planning", "strategic options", or any question about uncertain futures. Also trigger when the user faces a fork-in-the-road decision, wants to stress-test an idea, or needs to think through consequences before committing.

### 05-生物信息与基因组学（21 个）

243. **anndata** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/anndata/SKILL.md`
   说明：Data structure for annotated matrices in single-cell analysis. Use when working with .h5ad files or integrating with the scverse ecosystem. This is the data format skill—for analysis workflows use scanpy; for probabilistic models use scvi-tools; for population-scale queries use cellxgene-census.

244. **arboreto** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/arboreto/SKILL.md`
   说明：Infer gene regulatory networks (GRNs) from gene expression data using scalable algorithms (GRNBoost2, GENIE3). Use when analyzing transcriptomics data (bulk RNA-seq, single-cell RNA-seq) to identify transcription factor-target gene relationships and regulatory interactions. Supports distributed computation for large-scale datasets.

245. **biopython** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/biopython/SKILL.md`
   说明：Comprehensive molecular biology toolkit. Use for sequence manipulation, file parsing (FASTA/GenBank/PDB), phylogenetics, and programmatic NCBI/PubMed access (Bio.Entrez). Best for batch processing, custom bioinformatics pipelines, BLAST automation. For quick lookups use gget; for multi-service integration use bioservices.

246. **bioservices** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/bioservices/SKILL.md`
   说明：Unified Python interface to 40+ bioinformatics services. Use when querying multiple databases (UniProt, KEGG, ChEMBL, Reactome) in a single workflow with consistent API. Best for cross-database analysis, ID mapping across services. For quick single-database lookups use gget; for sequence/file manipulation use biopython.

247. **cellxgene-census** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/cellxgene-census/SKILL.md`
   说明：Query the CELLxGENE Census (61M+ cells) programmatically. Use when you need expression data across tissues, diseases, or cell types from the largest curated single-cell atlas. Best for population-scale queries, reference atlas comparisons. For analyzing your own data use scanpy or scvi-tools.

248. **deeptools** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/deeptools/SKILL.md`
   说明：NGS analysis toolkit. BAM to bigWig conversion, QC (correlation, PCA, fingerprints), heatmaps/profiles (TSS, peaks), for ChIP-seq, RNA-seq, ATAC-seq visualization.

249. **etetoolkit** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/etetoolkit/SKILL.md`
   说明：Phylogenetic tree toolkit (ETE). Tree manipulation (Newick/NHX), evolutionary event detection, orthology/paralogy, NCBI taxonomy, visualization (PDF/SVG), for phylogenomics.

250. **flowio** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/flowio/SKILL.md`
   说明：Parse FCS (Flow Cytometry Standard) files v2.0-3.1. Extract events as NumPy arrays, read metadata/channels, convert to CSV/DataFrame, for flow cytometry data preprocessing.

251. **geniml** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/geniml/SKILL.md`
   说明：This skill should be used when working with genomic interval data (BED files) for machine learning tasks. Use for training region embeddings (Region2Vec, BEDspace), single-cell ATAC-seq analysis (scEmbed), building consensus peaks (universes), or any ML-based analysis of genomic regions. Applies to BED file collections, scATAC-seq data, chromatin accessibility datasets, and region-based genomic feature learning.

252. **gget** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/gget/SKILL.md`
   说明：Fast CLI/Python queries to 20+ bioinformatics databases. Use for quick lookups: gene info, BLAST searches, AlphaFold structures, enrichment analysis. Best for interactive exploration, simple queries. For batch processing or advanced BLAST use biopython; for multi-database Python workflows use bioservices.

253. **gtars** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/gtars/SKILL.md`
   说明：High-performance toolkit for genomic interval analysis in Rust with Python bindings. Use when working with genomic regions, BED files, coverage tracks, overlap detection, tokenization for ML models, or fragment analysis in computational genomics and machine learning applications.

254. **lamindb** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/lamindb/SKILL.md`
   说明：This skill should be used when working with LaminDB, an open-source data framework for biology that makes data queryable, traceable, reproducible, and FAIR. Use when managing biological datasets (scRNA-seq, spatial, flow cytometry, etc.), tracking computational workflows, curating and validating data with biological ontologies, building data lakehouses, or ensuring data lineage and reproducibility in biological research. Covers data management, annotation, ontologies (genes, cell types, diseases, tissues), schema validation, integrations with workflow managers (Nextflow, Snakemake) and MLOps platforms (W&B, MLflow), and deployment strategies.

255. **phylogenetics** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/phylogenetics/SKILL.md`
   说明：Build and analyze phylogenetic trees using MAFFT (multiple alignment), IQ-TREE 2 (maximum likelihood), and FastTree (fast NJ/ML). Visualize with ETE3 or FigTree. For evolutionary analysis, microbial genomics, viral phylodynamics, protein family analysis, and molecular clock studies.

256. **pydeseq2** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/pydeseq2/SKILL.md`
   说明：Differential gene expression analysis (Python DESeq2). Identify DE genes from bulk RNA-seq counts, Wald tests, FDR correction, volcano/MA plots, for RNA-seq analysis.

257. **pysam** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/pysam/SKILL.md`
   说明：Genomic file toolkit. Read/write SAM/BAM/CRAM alignments, VCF/BCF variants, FASTA/FASTQ sequences, extract regions, calculate coverage, for NGS data processing pipelines.

258. **scanpy** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/scanpy/SKILL.md`
   说明：Standard single-cell RNA-seq analysis pipeline. Use for QC, normalization, dimensionality reduction (PCA/UMAP/t-SNE), clustering, differential expression, and visualization. Best for exploratory scRNA-seq analysis with established workflows. For deep learning models use scvi-tools; for data format questions use anndata.

259. **scikit-bio** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/scikit-bio/SKILL.md`
   说明：Biological data toolkit. Sequence analysis, alignments, phylogenetic trees, diversity metrics (alpha/beta, UniFrac), ordination (PCoA), PERMANOVA, FASTA/Newick I/O, for microbiome analysis.

260. **scvelo** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/scvelo/SKILL.md`
   说明：RNA velocity analysis with scVelo. Estimate cell state transitions from unspliced/spliced mRNA dynamics, infer trajectory directions, compute latent time, and identify driver genes in single-cell RNA-seq data. Complements Scanpy/scVI-tools for trajectory inference.

261. **scvi-tools** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/scvi-tools/SKILL.md`
   说明：Deep generative models for single-cell omics. Use when you need probabilistic batch correction (scVI), transfer learning, differential expression with uncertainty, or multi-modal integration (TOTALVI, MultiVI). Best for advanced modeling, batch effects, multimodal data. For standard analysis pipelines use scanpy.

262. **tiledbvcf** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/tiledbvcf/SKILL.md`
   说明：Efficient storage and retrieval of genomic variant data using TileDB. Scalable VCF/BCF ingestion, incremental sample addition, compressed storage, parallel queries, and export capabilities for population genomics.

263. **zarr-python** · `references/upstream/qinyan-academic-skills/skills/05-生物信息与基因组学/zarr-python/SKILL.md`
   说明：Chunked N-D arrays for cloud storage. Compressed arrays, parallel I/O, S3/GCS integration, NumPy/Dask/Xarray compatible, for large-scale scientific computing pipelines.

### 06-化学信息与药物发现（12 个）

264. **datamol** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/datamol/SKILL.md`
   说明：Pythonic wrapper around RDKit with simplified interface and sensible defaults. Preferred for standard drug discovery including SMILES parsing, standardization, descriptors, fingerprints, clustering, 3D conformers, parallel processing. Returns native rdkit.Chem.Mol objects. For advanced control or custom parameters, use rdkit directly.

265. **deepchem** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/deepchem/SKILL.md`
   说明：Molecular ML with diverse featurizers and pre-built datasets. Use for property prediction (ADMET, toxicity) with traditional ML or GNNs when you want extensive featurization options and MoleculeNet benchmarks. Best for quick experiments with pre-trained models, diverse molecular representations. For graph-first PyTorch workflows use torchdrug; for benchmark datasets use pytdc.

266. **diffdock** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/diffdock/SKILL.md`
   说明：Diffusion-based molecular docking. Predict protein-ligand binding poses from PDB/SMILES, confidence scores, virtual screening, for structure-based drug design. Not for affinity prediction.

267. **matchms** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/matchms/SKILL.md`
   说明：Spectral similarity and compound identification for metabolomics. Use for comparing mass spectra, computing similarity scores (cosine, modified cosine), and identifying unknown compounds from spectral libraries. Best for metabolite identification, spectral matching, library searching. For full LC-MS/MS proteomics pipelines use pyopenms.

268. **medchem** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/medchem/SKILL.md`
   说明：Medicinal chemistry filters. Apply drug-likeness rules (Lipinski, Veber), PAINS filters, structural alerts, complexity metrics, for compound prioritization and library filtering.

269. **molecular-dynamics** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/molecular-dynamics/SKILL.md`
   说明：Run and analyze molecular dynamics simulations with OpenMM and MDAnalysis. Set up protein/small molecule systems, define force fields, run energy minimization and production MD, analyze trajectories (RMSD, RMSF, contact maps, free energy surfaces). For structural biology, drug binding, and biophysics.

270. **molfeat** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/molfeat/SKILL.md`
   说明：Molecular featurization for ML (100+ featurizers). ECFP, MACCS, descriptors, pretrained models (ChemBERTa), convert SMILES to features, for QSAR and molecular ML.

271. **pyopenms** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/pyopenms/SKILL.md`
   说明：Complete mass spectrometry analysis platform. Use for proteomics workflows feature detection, peptide identification, protein quantification, and complex LC-MS/MS pipelines. Supports extensive file formats and algorithms. Best for proteomics, comprehensive MS data processing. For simple spectral comparison and metabolite ID use matchms.

272. **pytdc** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/pytdc/SKILL.md`
   说明：Therapeutics Data Commons. AI-ready drug discovery datasets (ADME, toxicity, DTI), benchmarks, scaffold splits, molecular oracles, for therapeutic ML and pharmacological prediction.

273. **rdkit** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/rdkit/SKILL.md`
   说明：Cheminformatics toolkit for fine-grained molecular control. SMILES/SDF parsing, descriptors (MW, LogP, TPSA), fingerprints, substructure search, 2D/3D generation, similarity, reactions. For standard workflows with simpler interface, use datamol (wrapper around RDKit). Use rdkit for advanced control, custom sanitization, specialized algorithms.

274. **rowan** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/rowan/SKILL.md`
   说明：Cloud-based quantum chemistry platform with Python API. Preferred for computational chemistry workflows including pKa prediction, geometry optimization, conformer searching, molecular property calculations, protein-ligand docking (AutoDock Vina), and AI protein cofolding (Chai-1, Boltz-1/2). Use when tasks involve quantum chemistry calculations, molecular property prediction, DFT or semiempirical methods, neural network potentials (AIMNet2), protein-ligand binding predictions, or automated computational chemistry pipelines. Provides cloud compute resources with no local setup required.

275. **torchdrug** · `references/upstream/qinyan-academic-skills/skills/06-化学信息与药物发现/torchdrug/SKILL.md`
   说明：PyTorch-native graph neural networks for molecules and proteins. Use when building custom GNN architectures for drug discovery, protein modeling, or knowledge graph reasoning. Best for custom model development, protein property prediction, retrosynthesis. For pre-trained models and diverse featurizers use deepchem; for benchmark datasets use pytdc.

### 07-临床医学与精准医疗（18 个）

276. **cbioportal-database** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/cbioportal-database/SKILL.md`
   说明：Query cBioPortal for cancer genomics data including somatic mutations, copy number alterations, gene expression, and survival data across hundreds of cancer studies. Essential for cancer target validation, oncogene/tumor suppressor analysis, and patient-level genomic profiling.

277. **clinical-decision-support** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/clinical-decision-support/SKILL.md`
   说明：Generate professional clinical decision support (CDS) documents for pharmaceutical and clinical research settings, including patient cohort analyses (biomarker-stratified with outcomes) and treatment recommendation reports (evidence-based guidelines with decision algorithms). Supports GRADE evidence grading, statistical analysis (hazard ratios, survival curves, waterfall plots), biomarker integration, and regulatory compliance. Outputs publication-ready LaTeX/PDF format optimized for drug development, clinical research, and evidence synthesis.

278. **clinical-reports** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/clinical-reports/SKILL.md`
   说明：Write comprehensive clinical reports including case reports (CARE guidelines), diagnostic reports (radiology/pathology/lab), clinical trial reports (ICH-E3, SAE, CSR), and patient documentation (SOAP, H&P, discharge summaries). Full support with templates, regulatory compliance (HIPAA, FDA, ICH-GCP), and validation tools.

279. **clinicaltrials-database** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/clinicaltrials-database/SKILL.md`
   说明：Query ClinicalTrials.gov via API v2. Search trials by condition, drug, location, status, or phase. Retrieve trial details by NCT ID, export data, for clinical research and patient matching.

280. **clinpgx-database** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/clinpgx-database/SKILL.md`
   说明：Access ClinPGx pharmacogenomics data (successor to PharmGKB). Query gene-drug interactions, CPIC guidelines, allele functions, for precision medicine and genotype-guided dosing decisions.

281. **clinvar-database** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/clinvar-database/SKILL.md`
   说明：Query NCBI ClinVar for variant clinical significance. Search by gene/position, interpret pathogenicity classifications, access via E-utilities API or FTP, annotate VCFs, for genomic medicine.

282. **cosmic-database** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/cosmic-database/SKILL.md`
   说明：Access COSMIC cancer mutation database. Query somatic mutations, Cancer Gene Census, mutational signatures, gene fusions, for cancer research and precision oncology. Requires authentication.

283. **depmap** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/depmap/SKILL.md`
   说明：Query the Cancer Dependency Map (DepMap) for cancer cell line gene dependency scores (CRISPR Chronos), drug sensitivity data, and gene effect profiles. Use for identifying cancer-specific vulnerabilities, synthetic lethal interactions, and validating oncology drug targets.

284. **fda-database** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/fda-database/SKILL.md`
   说明：Query openFDA API for drugs, devices, adverse events, recalls, regulatory submissions (510k, PMA), substance identification (UNII), for FDA regulatory data analysis and safety research.

285. **histolab** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/histolab/SKILL.md`
   说明：Lightweight WSI tile extraction and preprocessing. Use for basic slide processing tissue detection, tile extraction, stain normalization for H&E images. Best for simple pipelines, dataset preparation, quick tile-based analysis. For advanced spatial proteomics, multiplexed imaging, or deep learning pipelines use pathml.

286. **imaging-data-commons** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/imaging-data-commons/SKILL.md`
   说明：Query and download public cancer imaging data from NCI Imaging Data Commons using idc-index. Use for accessing large-scale radiology (CT, MR, PET) and pathology datasets for AI training or research. No authentication required. Query by metadata, visualize in browser, check licenses.

287. **monarch-database** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/monarch-database/SKILL.md`
   说明：Query the Monarch Initiative knowledge graph for disease-gene-phenotype associations across species. Integrates OMIM, ORPHANET, HPO, ClinVar, and model organism databases. Use for rare disease gene discovery, phenotype-to-gene mapping, cross-species disease modeling, and HPO term lookup.

288. **neurokit2** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/neurokit2/SKILL.md`
   说明：Comprehensive biosignal processing toolkit for analyzing physiological data including ECG, EEG, EDA, RSP, PPG, EMG, and EOG signals. Use this skill when processing cardiovascular signals, brain activity, electrodermal responses, respiratory patterns, muscle activity, or eye movements. Applicable for heart rate variability analysis, event-related potentials, complexity measures, autonomic nervous system assessment, psychophysiology research, and multi-modal physiological signal integration.

289. **neuropixels-analysis** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/neuropixels-analysis/SKILL.md`
   说明：Neuropixels neural recording analysis. Load SpikeGLX/OpenEphys data, preprocess, motion correction, Kilosort4 spike sorting, quality metrics, Allen/IBL curation, AI-assisted visual analysis, for Neuropixels 1.0/2.0 extracellular electrophysiology. Use when working with neural recordings, spike sorting, extracellular electrophysiology, or when the user mentions Neuropixels, SpikeGLX, Open Ephys, Kilosort, quality metrics, or unit curation.

290. **pathml** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/pathml/SKILL.md`
   说明：Full-featured computational pathology toolkit. Use for advanced WSI analysis including multiplexed immunofluorescence (CODEX, Vectra), nucleus segmentation, tissue graph construction, and ML model training on pathology data. Supports 160+ slide formats. For simple tile extraction from H&E slides, histolab may be simpler.

291. **pydicom** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/pydicom/SKILL.md`
   说明：Python library for working with DICOM (Digital Imaging and Communications in Medicine) files. Use this skill when reading, writing, or modifying medical imaging data in DICOM format, extracting pixel data from medical images (CT, MRI, X-ray, ultrasound), anonymizing DICOM files, working with DICOM metadata and tags, converting DICOM images to other formats, handling compressed DICOM data, or processing medical imaging datasets. Applies to tasks involving medical image analysis, PACS systems, radiology workflows, and healthcare imaging applications.

292. **pyhealth** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/pyhealth/SKILL.md`
   说明：Comprehensive healthcare AI toolkit for developing, testing, and deploying machine learning models with clinical data. This skill should be used when working with electronic health records (EHR), clinical prediction tasks (mortality, readmission, drug recommendation), medical coding systems (ICD, NDC, ATC), physiological signals (EEG, ECG), healthcare datasets (MIMIC-III/IV, eICU, OMOP), or implementing deep learning models for healthcare applications (RETAIN, SafeDrug, Transformer, GNN).

293. **treatment-plans** · `references/upstream/qinyan-academic-skills/skills/07-临床医学与精准医疗/treatment-plans/SKILL.md`
   说明：Generate concise (3-4 page), focused medical treatment plans in LaTeX/PDF format for all clinical specialties. Supports general medical treatment, rehabilitation therapy, mental health care, chronic disease management, perioperative care, and pain management. Includes SMART goal frameworks, evidence-based interventions with minimal text citations, regulatory compliance (HIPAA), and professional formatting. Prioritizes brevity and clinical actionability.

### 08-蛋白质工程与结构生物学（7 个）

294. **adaptyv** · `references/upstream/qinyan-academic-skills/skills/08-蛋白质工程与结构生物学/adaptyv/SKILL.md`
   说明：Cloud laboratory platform for automated protein testing and validation. Use when designing proteins and needing experimental validation including binding assays, expression testing, thermostability measurements, enzyme activity assays, or protein sequence optimization. Also use for submitting experiments via API, tracking experiment status, downloading results, optimizing protein sequences for better expression using computational tools (NetSolP, SoluProt, SolubleMPNN, ESM), or managing protein design workflows with wet-lab validation.

295. **alphafold-database** · `references/upstream/qinyan-academic-skills/skills/08-蛋白质工程与结构生物学/alphafold-database/SKILL.md`
   说明：Access AlphaFold 200M+ AI-predicted protein structures. Retrieve structures by UniProt ID, download PDB/mmCIF files, analyze confidence metrics (pLDDT, PAE), for drug discovery and structural biology.

296. **esm** · `references/upstream/qinyan-academic-skills/skills/08-蛋白质工程与结构生物学/esm/SKILL.md`
   说明：Comprehensive toolkit for protein language models including ESM3 (generative multimodal protein design across sequence, structure, and function) and ESM C (efficient protein embeddings and representations). Use this skill when working with protein sequences, structures, or function prediction; designing novel proteins; generating protein embeddings; performing inverse folding; or conducting protein engineering tasks. Supports both local model usage and cloud-based Forge API for scalable inference.

297. **glycoengineering** · `references/upstream/qinyan-academic-skills/skills/08-蛋白质工程与结构生物学/glycoengineering/SKILL.md`
   说明：Analyze and engineer protein glycosylation. Scan sequences for N-glycosylation sequons (N-X-S/T), predict O-glycosylation hotspots, and access curated glycoengineering tools (NetOGlyc, GlycoShield, GlycoWorkbench). For glycoprotein engineering, therapeutic antibody optimization, and vaccine design.

298. **interpro-database** · `references/upstream/qinyan-academic-skills/skills/08-蛋白质工程与结构生物学/interpro-database/SKILL.md`
   说明：Query InterPro for protein family, domain, and functional site annotations. Integrates Pfam, PANTHER, PRINTS, SMART, SUPERFAMILY, and 11 other member databases. Use for protein function prediction, domain architecture analysis, evolutionary classification, and GO term mapping.

299. **pdb-database** · `references/upstream/qinyan-academic-skills/skills/08-蛋白质工程与结构生物学/pdb-database/SKILL.md`
   说明：Access RCSB PDB for 3D protein/nucleic acid structures. Search by text/sequence/structure, download coordinates (PDB/mmCIF), retrieve metadata, for structural biology and drug discovery.

300. **uniprot-database** · `references/upstream/qinyan-academic-skills/skills/08-蛋白质工程与结构生物学/uniprot-database/SKILL.md`
   说明：Direct REST API access to UniProt. Protein searches, FASTA retrieval, ID mapping, Swiss-Prot/TrEMBL. For Python workflows with multiple databases, prefer bioservices (unified interface to 40+ services). Use this for direct HTTP/REST work or UniProt-specific control.

### 09-机器学习与人工智能（14 个）

301. **aeon** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/aeon/SKILL.md`
   说明：This skill should be used for time series machine learning tasks including classification, regression, clustering, forecasting, anomaly detection, segmentation, and similarity search. Use when working with temporal data, sequential patterns, or time-indexed observations requiring specialized algorithms beyond standard ML approaches. Particularly suited for univariate and multivariate time series analysis with scikit-learn compatible APIs.

302. **hypogenic** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/hypogenic/SKILL.md`
   说明：Automated LLM-driven hypothesis generation and testing on tabular datasets. Use when you want to systematically explore hypotheses about patterns in empirical data (e.g., deception detection, content analysis). Combines literature insights with data-driven hypothesis testing. For manual hypothesis formulation use hypothesis-generation; for creative ideation use scientific-brainstorming.

303. **pufferlib** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/pufferlib/SKILL.md`
   说明：High-performance reinforcement learning framework optimized for speed and scale. Use when you need fast parallel training, vectorized environments, multi-agent systems, or integration with game environments (Atari, Procgen, NetHack). Achieves 2-10x speedups over standard implementations. For quick prototyping or standard algorithm implementations with extensive documentation, use stable-baselines3 instead.

304. **pymc** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/pymc/SKILL.md`
   说明：Bayesian modeling with PyMC. Build hierarchical models, MCMC (NUTS), variational inference, LOO/WAIC comparison, posterior checks, for probabilistic programming and inference.

305. **pymoo** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/pymoo/SKILL.md`
   说明：Multi-objective optimization framework. NSGA-II, NSGA-III, MOEA/D, Pareto fronts, constraint handling, benchmarks (ZDT, DTLZ), for engineering design and optimization problems.

306. **pytorch-lightning** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/pytorch-lightning/SKILL.md`
   说明：Deep learning framework (PyTorch Lightning). Organize PyTorch code into LightningModules, configure Trainers for multi-GPU/TPU, implement data pipelines, callbacks, logging (W&B, TensorBoard), distributed training (DDP, FSDP, DeepSpeed), for scalable neural network training.

307. **scikit-learn** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/scikit-learn/SKILL.md`
   说明：Machine learning in Python with scikit-learn. Use when working with supervised learning (classification, regression), unsupervised learning (clustering, dimensionality reduction), model evaluation, hyperparameter tuning, preprocessing, or building ML pipelines. Provides comprehensive reference documentation for algorithms, preprocessing techniques, pipelines, and best practices.

308. **scikit-survival** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/scikit-survival/SKILL.md`
   说明：Comprehensive toolkit for survival analysis and time-to-event modeling in Python using scikit-survival. Use this skill when working with censored survival data, performing time-to-event analysis, fitting Cox models, Random Survival Forests, Gradient Boosting models, or Survival SVMs, evaluating survival predictions with concordance index or Brier score, handling competing risks, or implementing any survival analysis workflow with the scikit-survival library.

309. **shap** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/shap/SKILL.md`
   说明：Model interpretability and explainability using SHAP (SHapley Additive exPlanations). Use this skill when explaining machine learning model predictions, computing feature importance, generating SHAP plots (waterfall, beeswarm, bar, scatter, force, heatmap), debugging models, analyzing model bias or fairness, comparing models, or implementing explainable AI. Works with tree-based models (XGBoost, LightGBM, Random Forest), deep learning (TensorFlow, PyTorch), linear models, and any black-box model.

310. **stable-baselines3** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/stable-baselines3/SKILL.md`
   说明：Production-ready reinforcement learning algorithms (PPO, SAC, DQN, TD3, DDPG, A2C) with scikit-learn-like API. Use for standard RL experiments, quick prototyping, and well-documented algorithm implementations. Best for single-agent RL with Gymnasium environments. For high-performance parallel training, multi-agent systems, or custom vectorized environments, use pufferlib instead.

311. **timesfm-forecasting** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/timesfm-forecasting/SKILL.md`
   说明：Zero-shot time series forecasting with Google's TimesFM foundation model. Use for any univariate time series (sales, sensors, energy, vitals, weather) without training a custom model. Supports CSV/DataFrame/array inputs with point forecasts and prediction intervals. Includes a preflight system checker script to verify RAM/GPU before first use.

312. **torch-geometric** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/torch-geometric/SKILL.md`
   说明：Graph Neural Networks (PyG). Node/graph classification, link prediction, GCN, GAT, GraphSAGE, heterogeneous graphs, molecular property prediction, for geometric deep learning.

313. **transformers** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/transformers/SKILL.md`
   说明：This skill should be used when working with pre-trained transformer models for natural language processing, computer vision, audio, or multimodal tasks. Use for text generation, classification, question answering, translation, summarization, image classification, object detection, speech recognition, and fine-tuning models on custom datasets.

314. **umap-learn** · `references/upstream/qinyan-academic-skills/skills/09-机器学习与人工智能/umap-learn/SKILL.md`
   说明：UMAP dimensionality reduction. Fast nonlinear manifold learning for 2D/3D visualization, clustering preprocessing (HDBSCAN), supervised/parametric UMAP, for high-dimensional data.

### 10-材料科学与物理计算（10 个）

315. **astropy** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/astropy/SKILL.md`
   说明：Comprehensive Python library for astronomy and astrophysics. This skill should be used when working with astronomical data including celestial coordinates, physical units, FITS files, cosmological calculations, time systems, tables, world coordinate systems (WCS), and astronomical data analysis. Use when tasks involve coordinate transformations, unit conversions, FITS file manipulation, cosmological distance calculations, time scale conversions, or astronomical data processing.

316. **cirq** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/cirq/SKILL.md`
   说明：Google quantum computing framework. Use when targeting Google Quantum AI hardware, designing noise-aware circuits, or running quantum characterization experiments. Best for Google hardware, noise modeling, and low-level circuit design. For IBM hardware use qiskit; for quantum ML with autodiff use pennylane; for physics simulations use qutip.

317. **cobrapy** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/cobrapy/SKILL.md`
   说明：Constraint-based metabolic modeling (COBRA). FBA, FVA, gene knockouts, flux sampling, SBML models, for systems biology and metabolic engineering analysis.

318. **fluidsim** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/fluidsim/SKILL.md`
   说明：Framework for computational fluid dynamics simulations using Python. Use when running fluid dynamics simulations including Navier-Stokes equations (2D/3D), shallow water equations, stratified flows, or when analyzing turbulence, vortex dynamics, or geophysical flows. Provides pseudospectral methods with FFT, HPC support, and comprehensive output analysis.

319. **matlab** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/matlab/SKILL.md`
   说明：MATLAB and GNU Octave numerical computing for matrix operations, data analysis, visualization, and scientific computing. Use when writing MATLAB/Octave scripts for linear algebra, signal processing, image processing, differential equations, optimization, statistics, or creating scientific visualizations. Also use when the user needs help with MATLAB syntax, functions, or wants to convert between MATLAB and Python code. Scripts can be executed with MATLAB or the open-source GNU Octave interpreter.

320. **pennylane** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/pennylane/SKILL.md`
   说明：Hardware-agnostic quantum ML framework with automatic differentiation. Use when training quantum circuits via gradients, building hybrid quantum-classical models, or needing device portability across IBM/Google/Rigetti/IonQ. Best for variational algorithms (VQE, QAOA), quantum neural networks, and integration with PyTorch/JAX/TensorFlow. For hardware-specific optimizations use qiskit (IBM) or cirq (Google); for open quantum systems use qutip.

321. **pymatgen** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/pymatgen/SKILL.md`
   说明：Materials science toolkit. Crystal structures (CIF, POSCAR), phase diagrams, band structure, DOS, Materials Project integration, format conversion, for computational materials science.

322. **qiskit** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/qiskit/SKILL.md`
   说明：IBM quantum computing framework. Use when targeting IBM Quantum hardware, working with Qiskit Runtime for production workloads, or needing IBM optimization tools. Best for IBM hardware execution, quantum error mitigation, and enterprise quantum computing. For Google hardware use cirq; for gradient-based quantum ML use pennylane; for open quantum system simulations use qutip.

323. **qutip** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/qutip/SKILL.md`
   说明：Quantum physics simulation library for open quantum systems. Use when studying master equations, Lindblad dynamics, decoherence, quantum optics, or cavity QED. Best for physics research, open system dynamics, and educational simulations. NOT for circuit-based quantum computing—use qiskit, cirq, or pennylane for quantum algorithms and hardware execution.

324. **simpy** · `references/upstream/qinyan-academic-skills/skills/10-材料科学与物理计算/simpy/SKILL.md`
   说明：Process-based discrete-event simulation framework in Python. Use this skill when building simulations of systems with processes, queues, resources, and time-based events such as manufacturing systems, service operations, network traffic, logistics, or any system where entities interact with shared resources over time.

### 11-数据分析与统计建模（11 个）

325. **dask** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/dask/SKILL.md`
   说明：Distributed computing for larger-than-RAM pandas/NumPy workflows. Use when you need to scale existing pandas/NumPy code beyond memory or across clusters. Best for parallel file processing, distributed ML, integration with existing pandas code. For out-of-core analytics on single machine use vaex; for in-memory speed use polars.

326. **exploratory-data-analysis** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/exploratory-data-analysis/SKILL.md`
   说明：Perform comprehensive exploratory data analysis on scientific data files across 200+ file formats. This skill should be used when analyzing any scientific data file to understand its structure, content, quality, and characteristics. Automatically detects file type and generates detailed markdown reports with format-specific analysis, quality metrics, and downstream analysis recommendations. Covers chemistry, bioinformatics, microscopy, spectroscopy, proteomics, metabolomics, and general scientific data formats.

327. **matplotlib** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/matplotlib/SKILL.md`
   说明：Low-level plotting library for full customization. Use when you need fine-grained control over every plot element, creating novel plot types, or integrating with specific scientific workflows. Export to PNG/PDF/SVG for publication. For quick statistical plots use seaborn; for interactive plots use plotly; for publication-ready multi-panel figures with journal styling, use scientific-visualization.

328. **networkx** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/networkx/SKILL.md`
   说明：Comprehensive toolkit for creating, analyzing, and visualizing complex networks and graphs in Python. Use when working with network/graph data structures, analyzing relationships between entities, computing graph algorithms (shortest paths, centrality, clustering), detecting communities, generating synthetic networks, or visualizing network topologies. Applicable to social networks, biological networks, transportation systems, citation networks, and any domain involving pairwise relationships.

329. **plotly** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/plotly/SKILL.md`
   说明：Interactive visualization library. Use when you need hover info, zoom, pan, or web-embeddable charts. Best for dashboards, exploratory analysis, and presentations. For static publication figures use matplotlib or scientific-visualization.

330. **polars** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/polars/SKILL.md`
   说明：Fast in-memory DataFrame library for datasets that fit in RAM. Use when pandas is too slow but data still fits in memory. Lazy evaluation, parallel execution, Apache Arrow backend. Best for 1-100GB datasets, ETL pipelines, faster pandas replacement. For larger-than-RAM data use dask or vaex.

331. **seaborn** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/seaborn/SKILL.md`
   说明：Statistical visualization with pandas integration. Use for quick exploration of distributions, relationships, and categorical comparisons with attractive defaults. Best for box plots, violin plots, pair plots, heatmaps. Built on matplotlib. For interactive plots use plotly; for publication styling use scientific-visualization.

332. **statistical-analysis** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/statistical-analysis/SKILL.md`
   说明：Guided statistical analysis with test selection and reporting. Use when you need help choosing appropriate tests for your data, assumption checking, power analysis, and APA-formatted results. Best for academic research reporting, test selection guidance. For implementing specific models programmatically use statsmodels.

333. **statsmodels** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/statsmodels/SKILL.md`
   说明：Statistical models library for Python. Use when you need specific model classes (OLS, GLM, mixed models, ARIMA) with detailed diagnostics, residuals, and inference. Best for econometrics, time series, rigorous inference with coefficient tables. For guided statistical test selection with APA reporting use statistical-analysis.

334. **sympy** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/sympy/SKILL.md`
   说明：Use this skill when working with symbolic mathematics in Python. This skill should be used for symbolic computation tasks including solving equations algebraically, performing calculus operations (derivatives, integrals, limits), manipulating algebraic expressions, working with matrices symbolically, physics calculations, number theory problems, geometry computations, and generating executable code from mathematical expressions. Apply this skill when the user needs exact symbolic results rather than numerical approximations, or when working with mathematical formulas that contain variables and parameters.

335. **vaex** · `references/upstream/qinyan-academic-skills/skills/11-数据分析与统计建模/vaex/SKILL.md`
   说明：Use this skill for processing and analyzing large tabular datasets (billions of rows) that exceed available RAM. Vaex excels at out-of-core DataFrame operations, lazy evaluation, fast aggregations, efficient visualization of big data, and machine learning on large datasets. Apply when users need to work with large CSV/HDF5/Arrow/Parquet files, perform fast statistics on massive datasets, create visualizations of big data, or build ML pipelines that do not fit in memory.

### 12-科学数据库（22 个）

336. **bindingdb-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/bindingdb-database/SKILL.md`
   说明：Query BindingDB for measured drug-target binding affinities (Ki, Kd, IC50, EC50). Search by target (UniProt ID), compound (SMILES/name), or pathogen. Essential for drug discovery, lead optimization, polypharmacology analysis, and structure-activity relationship (SAR) studies.

337. **brenda-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/brenda-database/SKILL.md`
   说明：Access BRENDA enzyme database via SOAP API. Retrieve kinetic parameters (Km, kcat), reaction equations, organism data, and substrate-specific enzyme information for biochemical research and metabolic pathway analysis.

338. **chembl-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/chembl-database/SKILL.md`
   说明：Query ChEMBL bioactive molecules and drug discovery data. Search compounds by structure/properties, retrieve bioactivity data (IC50, Ki), find inhibitors, perform SAR studies, for medicinal chemistry.

339. **datacommons-client** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/datacommons-client/SKILL.md`
   说明：Work with Data Commons, a platform providing programmatic access to public statistical data from global sources. Use this skill when working with demographic data, economic indicators, health statistics, environmental data, or any public datasets available through Data Commons. Applicable for querying population statistics, GDP figures, unemployment rates, disease prevalence, geographic entity resolution, and exploring relationships between statistical entities.

340. **drugbank-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/drugbank-database/SKILL.md`
   说明：Access and analyze comprehensive drug information from the DrugBank database including drug properties, interactions, targets, pathways, chemical structures, and pharmacology data. This skill should be used when working with pharmaceutical data, drug discovery research, pharmacology studies, drug-drug interaction analysis, target identification, chemical similarity searches, ADMET predictions, or any task requiring detailed drug and drug target information from DrugBank.

341. **ena-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/ena-database/SKILL.md`
   说明：Access European Nucleotide Archive via API/FTP. Retrieve DNA/RNA sequences, raw reads (FASTQ), genome assemblies by accession, for genomics and bioinformatics pipelines. Supports multiple formats.

342. **ensembl-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/ensembl-database/SKILL.md`
   说明：Query Ensembl genome database REST API for 250+ species. Gene lookups, sequence retrieval, variant analysis, comparative genomics, orthologs, VEP predictions, for genomic research.

343. **gene-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/gene-database/SKILL.md`
   说明：Query NCBI Gene via E-utilities/Datasets API. Search by symbol/ID, retrieve gene info (RefSeqs, GO, locations, phenotypes), batch lookups, for gene annotation and functional analysis.

344. **geo-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/geo-database/SKILL.md`
   说明：Access NCBI GEO for gene expression/genomics data. Search/download microarray and RNA-seq datasets (GSE, GSM, GPL), retrieve SOFT/Matrix files, for transcriptomics and expression analysis.

345. **gnomad-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/gnomad-database/SKILL.md`
   说明：Query gnomAD (Genome Aggregation Database) for population allele frequencies, variant constraint scores (pLI, LOEUF), and loss-of-function intolerance. Essential for variant pathogenicity interpretation, rare disease genetics, and identifying loss-of-function intolerant genes.

346. **gtex-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/gtex-database/SKILL.md`
   说明：Query GTEx (Genotype-Tissue Expression) portal for tissue-specific gene expression, eQTLs (expression quantitative trait loci), and sQTLs. Essential for linking GWAS variants to gene regulation, understanding tissue-specific expression, and interpreting non-coding variant effects.

347. **gwas-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/gwas-database/SKILL.md`
   说明：Query NHGRI-EBI GWAS Catalog for SNP-trait associations. Search variants by rs ID, disease/trait, gene, retrieve p-values and summary statistics, for genetic epidemiology and polygenic risk scores.

348. **hmdb-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/hmdb-database/SKILL.md`
   说明：Access Human Metabolome Database (220K+ metabolites). Search by name/ID/structure, retrieve chemical properties, biomarker data, NMR/MS spectra, pathways, for metabolomics and identification.

349. **jaspar-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/jaspar-database/SKILL.md`
   说明：Query JASPAR for transcription factor binding site (TFBS) profiles (PWMs/PFMs). Search by TF name, species, or class; scan DNA sequences for TF binding sites; compare matrices; essential for regulatory genomics, motif analysis, and GWAS regulatory variant interpretation.

350. **kegg-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/kegg-database/SKILL.md`
   说明：Direct REST API access to KEGG (academic use only). Pathway analysis, gene-pathway mapping, metabolic pathways, drug interactions, ID conversion. For Python workflows with multiple databases, prefer bioservices. Use this for direct HTTP/REST work or KEGG-specific control.

351. **metabolomics-workbench-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/metabolomics-workbench-database/SKILL.md`
   说明：Access NIH Metabolomics Workbench via REST API (4,200+ studies). Query metabolites, RefMet nomenclature, MS/NMR data, m/z searches, study metadata, for metabolomics and biomarker discovery.

352. **opentargets-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/opentargets-database/SKILL.md`
   说明：Query Open Targets Platform for target-disease associations, drug target discovery, tractability/safety data, genetics/omics evidence, known drugs, for therapeutic target identification.

353. **pubchem-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/pubchem-database/SKILL.md`
   说明：Query PubChem via PUG-REST API/PubChemPy (110M+ compounds). Search by name/CID/SMILES, retrieve properties, similarity/substructure searches, bioactivity, for cheminformatics.

354. **reactome-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/reactome-database/SKILL.md`
   说明：Query Reactome REST API for pathway analysis, enrichment, gene-pathway mapping, disease pathways, molecular interactions, expression analysis, for systems biology studies.

355. **string-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/string-database/SKILL.md`
   说明：Query STRING API for protein-protein interactions (59M proteins, 20B interactions). Network analysis, GO/KEGG enrichment, interaction discovery, 5000+ species, for systems biology.

356. **uspto-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/uspto-database/SKILL.md`
   说明：Access USPTO APIs for patent/trademark searches, examination history (PEDS), assignments, citations, office actions, TSDR, for IP analysis and prior art searches.

357. **zinc-database** · `references/upstream/qinyan-academic-skills/skills/12-科学数据库/zinc-database/SKILL.md`
   说明：Access ZINC (230M+ purchasable compounds). Search by ZINC ID/SMILES, similarity searches, 3D-ready structures for docking, analog discovery, for virtual screening and drug discovery.

### 13-实验室自动化与集成（9 个）

358. **benchling-integration** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/benchling-integration/SKILL.md`
   说明：Benchling R&D platform integration. Access registry (DNA, proteins), inventory, ELN entries, workflows via API, build Benchling Apps, query Data Warehouse, for lab data management automation.

359. **dnanexus-integration** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/dnanexus-integration/SKILL.md`
   说明：DNAnexus cloud genomics platform. Build apps/applets, manage data (upload/download), dxpy Python SDK, run workflows, FASTQ/BAM/VCF, for genomics pipeline development and execution.

360. **ginkgo-cloud-lab** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/ginkgo-cloud-lab/SKILL.md`
   说明：Submit and manage protocols on Ginkgo Bioworks Cloud Lab (cloud.ginkgo.bio), a web-based interface for autonomous lab execution on Reconfigurable Automation Carts (RACs). Use when the user wants to run cell-free protein expression (validation or optimization), generate fluorescent pixel art, or interact with Ginkgo Cloud Lab services. Covers protocol selection, input preparation, pricing, and ordering workflows.

361. **labarchive-integration** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/labarchive-integration/SKILL.md`
   说明：Electronic lab notebook API integration. Access notebooks, manage entries/attachments, backup notebooks, integrate with Protocols.io/Jupyter/REDCap, for programmatic ELN workflows.

362. **latchbio-integration** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/latchbio-integration/SKILL.md`
   说明：Latch platform for bioinformatics workflows. Build pipelines with Latch SDK, @workflow/@task decorators, deploy serverless workflows, LatchFile/LatchDir, Nextflow/Snakemake integration.

363. **omero-integration** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/omero-integration/SKILL.md`
   说明：Microscopy data management platform. Access images via Python, retrieve datasets, analyze pixels, manage ROIs/annotations, batch processing, for high-content screening and microscopy workflows.

364. **opentrons-integration** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/opentrons-integration/SKILL.md`
   说明：Official Opentrons Protocol API for OT-2 and Flex robots. Use when writing protocols specifically for Opentrons hardware with full access to Protocol API v2 features. Best for production Opentrons protocols, official API compatibility. For multi-vendor automation or broader equipment control use pylabrobot.

365. **protocolsio-integration** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/protocolsio-integration/SKILL.md`
   说明：Integration with protocols.io API for managing scientific protocols. This skill should be used when working with protocols.io to search, create, update, or publish protocols; manage protocol steps and materials; handle discussions and comments; organize workspaces; upload and manage files; or integrate protocols.io functionality into workflows. Applicable for protocol discovery, collaborative protocol development, experiment tracking, lab protocol management, and scientific documentation.

366. **pylabrobot** · `references/upstream/qinyan-academic-skills/skills/13-实验室自动化与集成/pylabrobot/SKILL.md`
   说明：Vendor-agnostic lab automation framework. Use when controlling multiple equipment types (Hamilton, Tecan, Opentrons, plate readers, pumps) or needing unified programming across different vendors. Best for complex workflows, multi-vendor setups, simulation. For Opentrons-only protocols with official API, opentrons-integration may be simpler.

### 14-文档处理与数据工具（7 个）

367. **denario** · `references/upstream/qinyan-academic-skills/skills/14-文档处理与数据工具/denario/SKILL.md`
   说明：Multiagent AI system for scientific research assistance that automates research workflows from data analysis to publication. This skill should be used when generating research ideas from datasets, developing research methodologies, executing computational experiments, performing literature searches, or generating publication-ready papers in LaTeX format. Supports end-to-end research pipelines with customizable agent orchestration.

368. **docx** · `references/upstream/qinyan-academic-skills/skills/14-文档处理与数据工具/docx/SKILL.md`
   说明：Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files). Triggers include: any mention of 'Word doc', 'word document', '.docx', or requests to produce professional documents with formatting like tables of contents, headings, page numbers, or letterheads. Also use when extracting or reorganizing content from .docx files, inserting or replacing images in documents, performing find-and-replace in Word files, working with tracked changes or comments, or converting content into a polished Word document. If the user asks for a 'report', 'memo', 'letter', 'template', or similar deliverable as a Word or .docx file, use this skill. Do NOT use for PDFs, spreadsheets, Google Docs, or general coding tasks unrelated to document generation.

369. **markitdown** · `references/upstream/qinyan-academic-skills/skills/14-文档处理与数据工具/markitdown/SKILL.md`
   说明：Convert files and office documents to Markdown. Supports PDF, DOCX, PPTX, XLSX, images (with OCR), audio (with transcription), HTML, CSV, JSON, XML, ZIP, YouTube URLs, EPubs and more.

370. **open-notebook** · `references/upstream/qinyan-academic-skills/skills/14-文档处理与数据工具/open-notebook/SKILL.md`
   说明：Self-hosted, open-source alternative to Google NotebookLM for AI-powered research and document analysis. Use when organizing research materials into notebooks, ingesting diverse content sources (PDFs, videos, audio, web pages, Office documents), generating AI-powered notes and summaries, creating multi-speaker podcasts from research, chatting with documents using context-aware AI, searching across materials with full-text and vector search, or running custom content transformations. Supports 16+ AI providers including OpenAI, Anthropic, Google, Ollama, Groq, and Mistral with complete data privacy through self-hosting.

371. **pdf** · `references/upstream/qinyan-academic-skills/skills/14-文档处理与数据工具/pdf/SKILL.md`
   说明：Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple PDFs into one, splitting PDFs apart, rotating pages, adding watermarks, creating new PDFs, filling PDF forms, encrypting/decrypting PDFs, extracting images, and OCR on scanned PDFs to make them searchable. If the user mentions a .pdf file or asks to produce one, use this skill.

372. **pptx** · `references/upstream/qinyan-academic-skills/skills/14-文档处理与数据工具/pptx/SKILL.md`
   说明：Use this skill any time a .pptx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations; reading, parsing, or extracting text from any .pptx file (even if the extracted content will be used elsewhere, like in an email or summary); editing, modifying, or updating existing presentations; combining or splitting slide files; working with templates, layouts, speaker notes, or comments. Trigger whenever the user mentions \"deck,\" \"slides,\" \"presentation,\" or references a .pptx filename, regardless of what they plan to do with the content afterward. If a .pptx file needs to be opened, created, or touched, use this skill.

373. **xlsx** · `references/upstream/qinyan-academic-skills/skills/14-文档处理与数据工具/xlsx/SKILL.md`
   说明：Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xlsx, .xlsm, .csv, or .tsv file (e.g., adding columns, computing formulas, formatting, charting, cleaning messy data); create a new spreadsheet from scratch or from other data sources; or convert between tabular file formats. Trigger especially when the user references a spreadsheet file by name or path — even casually (like \"the xlsx in my downloads\") — and wants something done to it or produced from it. Also trigger for cleaning or restructuring messy tabular data files (malformed rows, misplaced headers, junk data) into proper spreadsheets. The deliverable must be a spreadsheet file. Do NOT trigger when the primary deliverable is a Word document, HTML report, standalone Python script, database pipeline, or Google Sheets API integration, even if tabular data is involved.

### 15-金融与经济数据（6 个）

374. **alpha-vantage** · `references/upstream/qinyan-academic-skills/skills/15-金融与经济数据/alpha-vantage/SKILL.md`
   说明：Access real-time and historical stock market data, forex rates, cryptocurrency prices, commodities, economic indicators, and 50+ technical indicators via the Alpha Vantage API. Use when fetching stock prices (OHLCV), company fundamentals (income statement, balance sheet, cash flow), earnings, options data, market news/sentiment, insider transactions, GDP, CPI, treasury yields, gold/silver/oil prices, Bitcoin/crypto prices, forex exchange rates, or calculating technical indicators (SMA, EMA, MACD, RSI, Bollinger Bands). Requires a free API key from alphavantage.co.

375. **edgartools** · `references/upstream/qinyan-academic-skills/skills/15-金融与经济数据/edgartools/SKILL.md`
   说明：Python library for accessing, analyzing, and extracting data from SEC EDGAR filings. Use when working with SEC filings, financial statements (income statement, balance sheet, cash flow), XBRL financial data, insider trading (Form 4), institutional holdings (13F), company financials, annual/quarterly reports (10-K, 10-Q), proxy statements (DEF 14A), 8-K current events, company screening by ticker/CIK/industry, multi-period financial analysis, or any SEC regulatory filings.

376. **fred-economic-data** · `references/upstream/qinyan-academic-skills/skills/15-金融与经济数据/fred-economic-data/SKILL.md`
   说明：Query FRED (Federal Reserve Economic Data) API for 800,000+ economic time series from 100+ sources. Access GDP, unemployment, inflation, interest rates, exchange rates, housing, and regional data. Use for macroeconomic analysis, financial research, policy studies, economic forecasting, and academic research requiring U.S. and international economic indicators.

377. **hedgefundmonitor** · `references/upstream/qinyan-academic-skills/skills/15-金融与经济数据/hedgefundmonitor/SKILL.md`
   说明：Query the OFR (Office of Financial Research) Hedge Fund Monitor API for hedge fund data including SEC Form PF aggregated statistics, CFTC Traders in Financial Futures, FICC Sponsored Repo volumes, and FRB SCOOS dealer financing terms. Access time series data on hedge fund size, leverage, counterparties, liquidity, complexity, and risk management. No API key or registration required. Use when working with hedge fund data, systemic risk monitoring, financial stability research, hedge fund leverage or leverage ratios, counterparty concentration, Form PF statistics, repo market data, or OFR financial research data.

378. **market-research-reports** · `references/upstream/qinyan-academic-skills/skills/15-金融与经济数据/market-research-reports/SKILL.md`
   说明：Generate comprehensive market research reports (50+ pages) in the style of top consulting firms (McKinsey, BCG, Gartner). Features professional LaTeX formatting, extensive visual generation with scientific-schematics and generate-image, deep integration with research-lookup for data gathering, and multi-framework strategic analysis including Porter Five Forces, PESTLE, SWOT, TAM/SAM/SOM, and BCG Matrix.

379. **usfiscaldata** · `references/upstream/qinyan-academic-skills/skills/15-金融与经济数据/usfiscaldata/SKILL.md`
   说明：Query the U.S. Treasury Fiscal Data API for federal financial data including national debt, government spending, revenue, interest rates, exchange rates, and savings bonds. Access 54 datasets and 182 data tables with no API key required. Use when working with U.S. federal fiscal data, national debt tracking (Debt to the Penny), Daily Treasury Statements, Monthly Treasury Statements, Treasury securities auctions, interest rates on Treasury securities, foreign exchange rates, savings bonds, or any U.S. government financial statistics.

### 16-地理空间与遥感（2 个）

380. **geomaster** · `references/upstream/qinyan-academic-skills/skills/16-地理空间与遥感/geomaster/SKILL.md`
   说明：Comprehensive geospatial science skill covering remote sensing, GIS, spatial analysis, machine learning for earth observation, and 30+ scientific domains. Supports satellite imagery processing (Sentinel, Landsat, MODIS, SAR, hyperspectral), vector and raster data operations, spatial statistics, point cloud processing, network analysis, cloud-native workflows (STAC, COG, Planetary Computer), and 8 programming languages (Python, R, Julia, JavaScript, C++, Java, Go, Rust) with 500+ code examples. Use for remote sensing workflows, GIS analysis, spatial ML, Earth observation data processing, terrain analysis, hydrological modeling, marine spatial analysis, atmospheric science, and any geospatial computation task.

381. **geopandas** · `references/upstream/qinyan-academic-skills/skills/16-地理空间与遥感/geopandas/SKILL.md`
   说明：Python library for working with geospatial vector data including shapefiles, GeoJSON, and GeoPackage files. Use when working with geographic data for spatial analysis, geometric operations, coordinate transformations, spatial joins, overlay operations, choropleth mapping, or any task involving reading/writing/analyzing vector geographic data. Supports PostGIS databases, interactive maps, and integration with matplotlib/folium/cartopy. Use for tasks like buffer analysis, spatial joins between datasets, dissolving boundaries, clipping data, calculating areas/distances, reprojecting coordinate systems, creating maps, or converting between spatial file formats.

### 17-平台与基础设施（3 个）

382. **get-available-resources** · `references/upstream/qinyan-academic-skills/skills/17-平台与基础设施/get-available-resources/SKILL.md`
   说明：This skill should be used at the start of any computationally intensive scientific task to detect and report available system resources (CPU cores, GPUs, memory, disk space). It creates a JSON file with resource information and strategic recommendations that inform computational approach decisions such as whether to use parallel processing (joblib, multiprocessing), out-of-core computing (Dask, Zarr), GPU acceleration (PyTorch, JAX), or memory-efficient strategies. Use this skill before running analyses, training models, processing large datasets, or any task where resource constraints matter.

383. **iso-13485-certification** · `references/upstream/qinyan-academic-skills/skills/17-平台与基础设施/iso-13485-certification/SKILL.md`
   说明：Comprehensive toolkit for preparing ISO 13485 certification documentation for medical device Quality Management Systems. Use when users need help with ISO 13485 QMS documentation, including (1) conducting gap analysis of existing documentation, (2) creating Quality Manuals, (3) developing required procedures and work instructions, (4) preparing Medical Device Files, (5) understanding ISO 13485 requirements, or (6) identifying missing documentation for medical device certification. Also use when users mention medical device regulations, QMS certification, FDA QMSR, EU MDR, or need help with quality system documentation.

384. **modal** · `references/upstream/qinyan-academic-skills/skills/17-平台与基础设施/modal/SKILL.md`
   说明：Run Python code in the cloud with serverless containers, GPUs, and autoscaling. Use when deploying ML models, running batch processing jobs, scheduling compute-intensive tasks, or serving APIs that require GPU acceleration or dynamic scaling.

### 沁言学术skills（10 个）

385. **qinyan-citation** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-citation/SKILL.md`
   说明：沁言学术文献引用 - 先通过沁言学术OpenAPI检索文献，然后按照GB/T 7714、IEEE、APA、MLA、Chicago、Harvard等标准格式输出引用参考文献。严格遵循学术规范，未获取的信息保留省略号。触发词：文献引用、参考文献、引用格式、citation、reference format、生成引用、引用管理、参考文献格式

386. **qinyan-nature-figures** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-figures/SKILL.md`
   说明：面向 Nature Portfolio 与高影响力期刊的证据驱动科研绘图技能。用于从原始或汇总数据设计单图与多面板 figure、选择合适图形语法、编写 Python/R 绘图代码、重绘现有图件、生成机制示意图草案、撰写图注并导出可编辑 SVG/PDF 与高分辨率 TIFF/PNG；同时检查数据完整性、颜色可访问性、统计标注和最终尺寸可读性。触发场景包括 Nature 绘图、科研作图、论文配图、scientific figure、publication plot、multi-panel figure、graphical abstract、机制图、图形摘要和 figure audit。

387. **qinyan-nature-polishing** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-polishing/SKILL.md`
   说明：面向 Nature、Nature Communications 及高影响力期刊的学术语言重构与润色技能。用于中译英、英文精修、摘要压缩、段落逻辑修复、术语统一、语气校准、过度声称检查和去除模板化 AI 文风，同时严格保持数据、引用意图和科学含义不变。触发场景包括 Nature 润色、SCI 英文润色、academic editing、paper polishing、proofreading、rewrite、中文论文英译、abstract polishing、语言降重和学术表达优化。

388. **qinyan-nature-review** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-review/SKILL.md`
   说明：面向 Nature、Nature Communications 及高影响力期刊的可追溯投稿前评审技能。用于模拟同行评审、检查原创性与广泛意义、压力测试技术严谨性、核验主张—证据链、评估可重复性与表达清晰度，并生成带严重级别、证据指针和解决标准的审稿报告及交叉综合。触发场景包括 Nature review、模拟审稿、投稿前预审、peer review、reviewer report、manuscript critique、novelty assessment、rigour check、找论文问题和审稿意见模拟。

389. **qinyan-nature-statistics** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-statistics/SKILL.md`
   说明：面向 Nature Portfolio 与高影响力期刊的实验设计一致型统计分析、审查和报告技能。用于定义独立实验单位与重复层级、制定统计分析计划、检查数据质量、选择模型与估计量、计算效应量和不确定性、处理多重比较与敏感性分析，并重写 Methods、Results、表格和图注中的统计文本。触发场景包括 Nature 统计、数据统计、statistical analysis、p value、sample size、effect size、confidence interval、replicates、multiple comparisons、统计方法、图注统计和审稿人统计意见。

390. **qinyan-nature-writing** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-nature-writing/SKILL.md`
   说明：面向 Nature、Nature Communications 及同等级综合期刊的证据驱动论文写作技能。用于从已核验的结果、图表、实验记录或中英文草稿构建标题、摘要、引言、结果、方法、讨论、结论和首次投稿材料；也用于重组论文论证、建立 claim–evidence map、控制声称边界和开展投稿前完整性检查。触发场景包括 Nature 写作、论文起草、章节重写、scientific writing、manuscript drafting、abstract、introduction、results narrative、discussion、cover letter、投稿材料。

391. **qinyan-paper-analysis** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-analysis/SKILL.md`
   说明：沁言学术论文分析 - 对单篇学术论文进行深度分析解读，提取研究目标、方法论、主要发现和研究限制。通过沁言学术OpenAPI的analyze接口实现。触发词：论文分析、论文解读、分析论文、paper analysis、analyze paper、论文解析

392. **qinyan-paper-polish** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-polish/SKILL.md`
   说明：沁言学术通用论文润色优化 - 按照专业学术规范对中英文学术论文、学位论文和专业报告进行语言润色，提升表达质量、逻辑连贯性和格式规范性。适用于未指定期刊的常规润色；若用户明确要求 Nature/Nature Communications 风格、章节级论证重构、声称—证据边界审查或投稿级英文精修，改用 qinyan-nature-polishing。触发词：论文润色、论文修改、润色优化、paper polishing、academic writing、论文改写、文本润色、报告润色

393. **qinyan-paper-search** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-paper-search/SKILL.md`
   说明：沁言学术文献检索 - 支持从 Google Scholar、万方(Wanfang)、PubMed、ArXiv 四大学术数据库检索文献。智能选择检索策略：中文优先万方、英文优先Google Scholar、医学类优先PubMed、理工计算机类优先ArXiv。使用沁言学术OpenAPI。触发词：文献检索、论文搜索、搜索论文、查找文献、paper search、find papers、search literature

394. **qinyan-topic-analysis** · `references/upstream/qinyan-academic-skills/skills/沁言学术skills/qinyan-topic-analysis/SKILL.md`
   说明：沁言学术AI选题分析 - 基于大量文献检索结果，为科研人员提供智能选题建议，包括选题方向、研究价值、研究内容概述、研究难点分析和相关文献推荐。使用沁言学术OpenAPI进行文献检索。触发词：选题分析、选题建议、研究选题、topic analysis、research topic、帮我选题、选题推荐

## cnki-skills（10 个）

395. **cnki-advanced-search** · `references/upstream/cnki-skills/skills/cnki-advanced-search/SKILL.md`
   说明：Perform advanced search on CNKI with field filters like author, title, journal, date range, source category (SCI/EI/CSSCI/北大核心). Use when user needs precise filtered search beyond simple keywords.

396. **cnki-download** · `references/upstream/cnki-skills/skills/cnki-download/SKILL.md`
   说明：Download a paper PDF/CAJ from CNKI. Requires user to be logged in. Use when user wants to download a specific paper.

397. **cnki-export** · `references/upstream/cnki-skills/skills/cnki-export/SKILL.md`
   说明：Export paper from CNKI and push to Zotero, or save as RIS file. Use when user wants to save a paper to Zotero or export citation data.

398. **cnki-journal-index** · `references/upstream/cnki-skills/skills/cnki-journal-index/SKILL.md`
   说明：Query journal indexing/inclusion status on CNKI - check which databases include a journal (北大核心, CSSCI, CSCD, SCI, EI, etc.), get impact factors and evaluation data. Use when user asks about a journal's level, indexing, or ranking.

399. **cnki-journal-search** · `references/upstream/cnki-skills/skills/cnki-journal-search/SKILL.md`
   说明：Search for journals/publications on CNKI by name, ISSN, CN, or sponsor. Use when the user wants to find a specific journal or browse publications.

400. **cnki-journal-toc** · `references/upstream/cnki-skills/skills/cnki-journal-toc/SKILL.md`
   说明：Browse journal issues, view table of contents, and download original TOC PDF from CNKI. Use when user wants to see papers in a specific journal issue or download the original cover/TOC pages.

401. **cnki-navigate-pages** · `references/upstream/cnki-skills/skills/cnki-navigate-pages/SKILL.md`
   说明：Navigate CNKI search result pages (next/previous/specific page) or change sort order. Use when user wants to see more results or change sorting.

402. **cnki-paper-detail** · `references/upstream/cnki-skills/skills/cnki-paper-detail/SKILL.md`
   说明：Extract full paper details from a CNKI paper page including title, authors, affiliations, abstract, keywords, fund, classification. Use when the user needs detailed information about a specific paper.

403. **cnki-parse-results** · `references/upstream/cnki-skills/skills/cnki-parse-results/SKILL.md`
   说明：Parse current CNKI search results page into structured paper data (title, authors, journal, date, citations). Use after a search has been performed and you need to extract the results.

404. **cnki-search** · `references/upstream/cnki-skills/skills/cnki-search/SKILL.md`
   说明：Search CNKI (中国知网) for papers by keyword. Use when the user wants to find academic papers on a topic.

## scholar-kit（1 个）

405. **scholar-kit** · `references/upstream/scholar-kit/SKILL.md`
   说明：Full-lifecycle academic research skill: search & download papers from CNKI (知网), OpenAlex, Semantic Scholar, arXiv, PubMed, NSSD, DBLP, BASE, and local Zotero/PDF libraries; offline-screen SCI/SSCI/A&HCI/ESCI, CCF-A/B/C, and CAS Early Warning journals; slice long theses; build structured comparison matrices & search-verified gaps; audit claim polarity & unbacked statistics; generate empirical/regression/benchmark tables (Markdown, LaTeX, Word three-line docx); format GB/T 7714, APA, pure-ASCII BibTeX & reconcile drifted titles; match submission venues and draft peer-review rebuttals. Use when asked to 搜索/下载论文, 写文献综述/对比矩阵, 选题/引文追踪, 格式化或核验参考文献, 生成描述统计/相关矩阵/回归表/实验对比表, 投稿选刊/预警排查, 审稿返修/Rebuttal, or 学术润色/改写Word. DO NOT USE for general web search or code documentation lookup.

## paper-qa（0 个 SKILL.md）

见 `04-adapters.md`。

## thesis-skills（0 个 SKILL.md）

见 `04-adapters.md`。

---

## 附录 A · 跨仓同名技能（123 组）

同一技能名在多个仓库各有一份**内容不同**的实现（多为同一上游的不同版本/二次封装，**并非中文翻译**；qinyan 侧同名技能绝大多数仍是英文），本库**两份都保留**，不做合并删除。路由时：只有 qinyan 的 12 个中文原生技能与 `research-proposal`（可出中文）才按中文场景优先；英文投稿或需要英文原文用 `scientific-agent-skills` 版；同名英文技能不要因为放在 qinyan 目录里就当中文技能用。

adaptyv（scientific-agent-skills / qinyan-academic-skills） · aeon（scientific-agent-skills / qinyan-academic-skills） · anndata（scientific-agent-skills / qinyan-academic-skills） · arboreto（scientific-agent-skills / qinyan-academic-skills） · astropy（scientific-agent-skills / qinyan-academic-skills） · benchling-integration（scientific-agent-skills / qinyan-academic-skills） · bgpt-paper-search（scientific-agent-skills / qinyan-academic-skills） · biopython（scientific-agent-skills / qinyan-academic-skills） · bioservices（scientific-agent-skills / qinyan-academic-skills） · cellxgene-census（scientific-agent-skills / qinyan-academic-skills） · cirq（scientific-agent-skills / qinyan-academic-skills） · citation-management（scientific-agent-skills / qinyan-academic-skills） · clinical-decision-support（scientific-agent-skills / qinyan-academic-skills） · clinical-reports（scientific-agent-skills / qinyan-academic-skills） · cobrapy（scientific-agent-skills / qinyan-academic-skills） · consciousness-council（scientific-agent-skills / qinyan-academic-skills） · dask（scientific-agent-skills / qinyan-academic-skills） · datamol（scientific-agent-skills / qinyan-academic-skills） · deepchem（scientific-agent-skills / qinyan-academic-skills） · deeptools（scientific-agent-skills / qinyan-academic-skills） · depmap（scientific-agent-skills / qinyan-academic-skills） · dhdna-profiler（scientific-agent-skills / qinyan-academic-skills） · diffdock（scientific-agent-skills / qinyan-academic-skills） · dnanexus-integration（scientific-agent-skills / qinyan-academic-skills） · esm（scientific-agent-skills / qinyan-academic-skills） · etetoolkit（scientific-agent-skills / qinyan-academic-skills） · exploratory-data-analysis（scientific-agent-skills / qinyan-academic-skills） · flowio（scientific-agent-skills / qinyan-academic-skills） · fluidsim（scientific-agent-skills / qinyan-academic-skills） · generate-image（scientific-agent-skills / qinyan-academic-skills） · geniml（scientific-agent-skills / qinyan-academic-skills） · geomaster（scientific-agent-skills / qinyan-academic-skills） · geopandas（scientific-agent-skills / qinyan-academic-skills） · get-available-resources（scientific-agent-skills / qinyan-academic-skills） · gget（scientific-agent-skills / qinyan-academic-skills） · ginkgo-cloud-lab（scientific-agent-skills / qinyan-academic-skills） · glycoengineering（scientific-agent-skills / qinyan-academic-skills） · gtars（scientific-agent-skills / qinyan-academic-skills） · histolab（scientific-agent-skills / qinyan-academic-skills） · hypogenic（scientific-agent-skills / qinyan-academic-skills） · hypothesis-generation（scientific-agent-skills / qinyan-academic-skills） · imaging-data-commons（scientific-agent-skills / qinyan-academic-skills） · infographics（scientific-agent-skills / qinyan-academic-skills） · labarchive-integration（scientific-agent-skills / qinyan-academic-skills） · lamindb（scientific-agent-skills / qinyan-academic-skills） · latchbio-integration（scientific-agent-skills / qinyan-academic-skills） · latex-posters（scientific-agent-skills / qinyan-academic-skills） · literature-review（scientific-agent-skills / qinyan-academic-skills） · markdown-mermaid-writing（scientific-agent-skills / qinyan-academic-skills） · market-research-reports（scientific-agent-skills / qinyan-academic-skills） · markitdown（scientific-agent-skills / qinyan-academic-skills） · matchms（scientific-agent-skills / qinyan-academic-skills） · matlab（scientific-agent-skills / qinyan-academic-skills） · matplotlib（scientific-agent-skills / qinyan-academic-skills） · medchem（scientific-agent-skills / qinyan-academic-skills） · modal（scientific-agent-skills / qinyan-academic-skills） · molecular-dynamics（scientific-agent-skills / qinyan-academic-skills） · molfeat（scientific-agent-skills / qinyan-academic-skills） · networkx（scientific-agent-skills / qinyan-academic-skills） · neurokit2（scientific-agent-skills / qinyan-academic-skills） · neuropixels-analysis（scientific-agent-skills / qinyan-academic-skills） · omero-integration（scientific-agent-skills / qinyan-academic-skills） · open-notebook（scientific-agent-skills / qinyan-academic-skills） · opentrons-integration（scientific-agent-skills / qinyan-academic-skills） · parallel-web（scientific-agent-skills / qinyan-academic-skills） · pathml（scientific-agent-skills / qinyan-academic-skills） · peer-review（scientific-agent-skills / qinyan-academic-skills） · pennylane（scientific-agent-skills / qinyan-academic-skills） · phylogenetics（scientific-agent-skills / qinyan-academic-skills） · polars（scientific-agent-skills / qinyan-academic-skills） · pptx-posters（scientific-agent-skills / qinyan-academic-skills） · protocolsio-integration（scientific-agent-skills / qinyan-academic-skills） · pufferlib（scientific-agent-skills / qinyan-academic-skills） · pydeseq2（scientific-agent-skills / qinyan-academic-skills） · pydicom（scientific-agent-skills / qinyan-academic-skills） · pyhealth（scientific-agent-skills / qinyan-academic-skills） · pylabrobot（scientific-agent-skills / qinyan-academic-skills） · pymatgen（scientific-agent-skills / qinyan-academic-skills） · pymc（scientific-agent-skills / qinyan-academic-skills） · pymoo（scientific-agent-skills / qinyan-academic-skills） · pyopenms（scientific-agent-skills / qinyan-academic-skills） · pysam（scientific-agent-skills / qinyan-academic-skills） · pytdc（scientific-agent-skills / qinyan-academic-skills） · pytorch-lightning（scientific-agent-skills / qinyan-academic-skills） · pyzotero（scientific-agent-skills / qinyan-academic-skills） · qiskit（scientific-agent-skills / qinyan-academic-skills） · qutip（scientific-agent-skills / qinyan-academic-skills） · rdkit（scientific-agent-skills / qinyan-academic-skills） · research-grants（scientific-agent-skills / qinyan-academic-skills） · research-lookup（scientific-agent-skills / qinyan-academic-skills） · rowan（scientific-agent-skills / qinyan-academic-skills） · scanpy（scientific-agent-skills / qinyan-academic-skills） · scholar-evaluation（scientific-agent-skills / qinyan-academic-skills） · scientific-brainstorming（scientific-agent-skills / qinyan-academic-skills） · scientific-critical-thinking（scientific-agent-skills / qinyan-academic-skills） · scientific-schematics（scientific-agent-skills / qinyan-academic-skills） · scientific-slides（scientific-agent-skills / qinyan-academic-skills） · scientific-visualization（scientific-agent-skills / qinyan-academic-skills） · scientific-writing（scientific-agent-skills / qinyan-academic-skills） · scikit-bio（scientific-agent-skills / qinyan-academic-skills） · scikit-learn（scientific-agent-skills / qinyan-academic-skills） · scikit-survival（scientific-agent-skills / qinyan-academic-skills） · scvelo（scientific-agent-skills / qinyan-academic-skills） · scvi-tools（scientific-agent-skills / qinyan-academic-skills） · seaborn（scientific-agent-skills / qinyan-academic-skills） · shap（scientific-agent-skills / qinyan-academic-skills） · simpy（scientific-agent-skills / qinyan-academic-skills） · stable-baselines3（scientific-agent-skills / qinyan-academic-skills） · statistical-analysis（scientific-agent-skills / qinyan-academic-skills） · statsmodels（scientific-agent-skills / qinyan-academic-skills） · sympy（scientific-agent-skills / qinyan-academic-skills） · tiledbvcf（scientific-agent-skills / qinyan-academic-skills） · timesfm-forecasting（scientific-agent-skills / qinyan-academic-skills） · torch-geometric（scientific-agent-skills / qinyan-academic-skills） · torchdrug（scientific-agent-skills / qinyan-academic-skills） · transformers（scientific-agent-skills / qinyan-academic-skills） · treatment-plans（scientific-agent-skills / qinyan-academic-skills） · umap-learn（scientific-agent-skills / qinyan-academic-skills） · usfiscaldata（scientific-agent-skills / qinyan-academic-skills） · vaex（scientific-agent-skills / qinyan-academic-skills） · venue-templates（scientific-agent-skills / qinyan-academic-skills） · what-if-oracle（scientific-agent-skills / qinyan-academic-skills） · zarr-python（scientific-agent-skills / qinyan-academic-skills）

---

## 附录 B · 无 SKILL.md 的仓库

- `paper-qa`：Python 包（`pqa` CLI / `paperqa` 库），184 个文件，用法见 `04-adapters.md` §1。
- `thesis-skills`：46 个编号模块 + 规则包 + runner 的 CLI 流水线，387 个文件，用法见 `04-adapters.md` §2。
