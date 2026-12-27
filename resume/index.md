# Sajad Abavisani: Resume / CV

Markdown copy of https://sajadabvi.github.io/resume/. Overview for AI agents: https://sajadabvi.github.io/llms.txt

[Download Resume (PDF)](https://sajadabvi.github.io/resume.pdf)

+1 (681) 209-6361 | [s.abavisani@gatech.edu](mailto:s.abavisani@gatech.edu)

U.S. permanent resident (green card holder); no sponsorship required

## Summary

Ph.D. in Electrical & Computer Engineering (Georgia Tech, 2026) specializing in causal inference and statistical modeling on noisy multichannel time series: telling true causes apart from correlated symptoms when data are sampled more slowly than the process that generates them. First-author papers at NeurIPS 2026 and ICLR 2023 (notable top 25%, oral). Builds end-to-end systems, including exact combinatorial solvers that scale to 100+ variables, transformers trained on ~1M simulated series, and LLM fine-tuning and evaluation pipelines, and holds every result to explicit baselines and negative controls.

## Education

**Ph.D., Electrical & Computer Engineering** – Georgia Institute of Technology, Atlanta, GA (Aug 2020 – Aug 2026) — GPA 3.8/4.0

**M.S., Electrical & Computer Engineering** – Georgia Institute of Technology (Aug 2023) — GPA 3.9/4.0

**B.S., Electrical Engineering** – Ferdowsi University of Mashhad, Iran (Sep 2019) — GPA 4.0/4.0

## Research Experience

**Researcher**, Georgia Tech School of ECE, Atlanta, GA (Aug 2020 – Present) *Graduate Research Assistant through Aug 2026.*

**RnR: causal discovery from noisy, slowly sampled time series** (NeurIPS 2026)

- Built RnR, a solver that takes the output of standard causal-discovery methods and corrects the errors slow sampling introduces (indirect influences that appear direct); raised edge F1 by 46% on average over four widely used methods.
- Weights each input edge by reliability, so contradictory inputs yield the closest consistent causal graph instead of a failure; solved exactly, with a staged search that keeps the solver fast enough for real fMRI data.
- Applied it to brain-imaging time series from 311 subjects (patients vs. controls) with collaborators at Yale and the University of Virginia: found more directed group-difference connections than five standard methods, and tighter preprocessing raised cross-subject reproducibility (Jaccard overlap) from 0.31 to 0.46.
- Audited the solver pipeline end to end, found and fixed silent correctness bugs, and added unit tests and a regression checklist that every new analysis pipeline must pass.

**Transformers for causal discovery from slowly sampled time series** (preprint)

- Trained a transformer on ~1M simulated multichannel recordings to score directed links directly from slowly sampled data (AUROC 0.71–0.77 across sampling rates; 0.71 under threefold undersampling, against 0.64 for a linear baseline); trained on A100/H100 GPUs via SLURM.
- Built an evaluation harness that requires every model to beat a no-data baseline and shuffled-time controls; it caught a data-leakage bug in a synthetic benchmark before any result was reported.

**LLM-guided selection among equivalent causal graphs** (preprint)

- Fine-tuned open-weight LLMs (Mistral-7B, Llama-3-8B; LoRA/QLoRA with Hugging Face PEFT) to choose the true causal graph among candidates the data alone cannot distinguish, using chain-of-thought reasoning and domain knowledge; built the simulator-backed training set and the benchmark (selection accuracy, edge F1).

**Scalable causal discovery and multi-source integration**

- Scaled causal graph learning from the 6-node ceiling of prior exact methods to graphs with 100+ nodes by decomposing each graph into its strongly connected components, so cost grows linearly with their number.
- Co-developed ION-C, which merges datasets that each measure a different subset of variables into one consistent causal graph; proved correctness and completeness and scaled from 4–6 to 25+ nodes.

**Exact causal discovery under an unknown sampling rate** (GRACE-C, ICLR 2023; CLeaR 2023)

- Reformulated the problem as a constraint-satisfaction program for an off-the-shelf solver, cutting runtime from 17 hours to 6 seconds; proved correctness and completeness and matched the provably correct baseline on 1,000 test graphs.
- Co-developed theory showing that the choice of sampling interval, including mixing two sampling rates, can shrink the set of causal models consistent with the data by up to 10,000×: how you sample determines what you can identify.
- Released the methods in the lab's open-source gunfolds package ([PyPI](https://pypi.org/project/gunfolds)) with CI/CD and documentation.

**Earlier research: deep learning for computer vision and medical imaging** — Georgia Tech / Rutgers (2019 – 2021)

- Co-developed DECAPS for COVID-19 CT classification: 96.1% AUC with inverted dynamic routing and conditional GAN augmentation, outperforming three board-certified radiologists (95% vs 85% true-positive rate at matched false-positive rate).
- Co-authored Greedy AutoAugment: reduced augmentation-policy search from exponential to linear complexity, using 360× fewer GPU-hours than AutoAugment.

**Earlier research: robotic prosthetic control** — Ferdowsi University (2017 – 2019)

- Designed multimodal neural networks (EMG + vision) for prosthetic gesture recognition using CNNs and restricted Boltzmann machines.

## Publications

- **M. Abavisani**, K. Solovyeva, D. Danks, V. Calhoun, S. Plis. *RnR: A Meta-Solver for Causal Discovery in Undersampled Time Series.* NeurIPS 2026.
- **M. Abavisani**, K. Solovyeva, D. Danks, G. Pearlson, V. Calhoun, S. Plis. *Recovering Directional Brain Networks under Temporal Undersampling: An Application to Schizophrenia.* Under review, Network Neuroscience ([bioRxiv 2026.08.09.743708](https://doi.org/10.64898/2026.08.09.743708)).
- P. Nair, P. Bhandari, **M. Abavisani**, S. Plis, D. Danks. *ION-C: Integration of Overlapping Networks via Constraints.* Under review, ICLR 2027 ([arXiv](https://arxiv.org/abs/2411.04243)).
- **M. Abavisani**, D. Danks, S. Plis. *GRACE-C: Generalized Rate Agnostic Causal Estimation via Constraints.* ICLR 2023 (notable top 25%; oral presentation) ([OpenReview](https://openreview.net/forum?id=B_pCIsX8KL_)).
- K. Solovyeva, D. Danks, **M. Abavisani**, S. Plis. *Causal Learning through Deliberate Undersampling.* CLeaR 2023 ([PMLR](https://proceedings.mlr.press/v213/solovyeva23a.html)).
- A. Naghizadeh, **M. Abavisani**, D. Metaxas. *Greedy AutoAugment.* Pattern Recognition Letters, 2020 ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0167865520303305)).
- A. Mobiny et al. (incl. **M. Abavisani**). *Radiologist-Level COVID-19 Detection Using CT Scans with Detail-Oriented Capsule Networks.* arXiv, 2020 ([arXiv](https://arxiv.org/abs/2004.07407)).

## Technical Skills

- **Languages:** Python (primary), C++, Java, R, SQL, Bash
- **ML & statistics:** PyTorch, TensorFlow, scikit-learn, NumPy, SciPy, pandas, statsmodels; hypothesis testing, bootstrap, false discovery rate control, model quantization, CUDA programming
- **Causal inference & time series:** causal discovery, Granger causality, VAR, PCMCI, likelihood estimation, multivariate time-series modeling, evaluation design with pre-specified baselines and negative controls
- **LLM systems:** Hugging Face Transformers and PEFT (LoRA/QLoRA), axial attention, time-series tokenization, retrieval-augmented generation, multi-agent pipelines, evaluation harnesses, local inference (Ollama), FastAPI
- **Graphs & optimization:** graph algorithms, combinatorial optimization (answer set programming, clingo), NetworkX
- **Infrastructure:** Linux, SLURM HPC clusters (A100/H100 GPUs), Docker, Git, GitHub Actions CI/CD, pytest, AI-assisted development (Claude Code)

## Industry Consulting

**Independent Machine Learning Consultant**, private investment firm, freelance (Jul 2026 – Present)

**News screening with local LLMs**

- Designed and deployed a production LLM system that screens hundreds of financial news articles daily across approximately 40 securities, saving the investment team hours of manual research.
- Deployed open-weight language models (Qwen3.5-122B and Gemma 4) locally through Ollama to preserve financial data privacy and minimize inference costs.
- Implemented a multi-model consensus mechanism with independent classification, automated checkpointing, and fault recovery to improve screening reliability.
- Developed an OpenAI-compatible inference API using FastAPI, incorporating blind peer ranking and multi-model response synthesis.
- Continuously refined screening criteria and system functionality based on feedback from investment professionals, supporting ongoing daily operations.

## Selected Projects

**Distinguishing causal graphs under undersampling** (Nov 2026)

- Compared likelihood ranking, neural networks and temporal motifs across 120 equivalence classes of six-node graphs. On 9,456 simulations with 1,200 samples each, likelihood ranking selected the true graph from the candidates 78.5% of the time versus 28.7% by chance.
- Derived a covariance test that reveals a hidden edge in a family of linear systems, and constructed distinct graphs that yield identical observed distributions, establishing a limit on recovery.

**Local LLM Monitor** (Jul 2026)

- macOS dashboard for local LLM serving (CPU and memory pressure, latency, token counts via a metadata-only proxy); every metric is labeled Measured, Reported, Inferred or Unavailable so missing data never reads as zero.

More projects, including Quantfolio and the LearnPiano iPad app, are on the [Projects](https://sajadabvi.github.io/projects/) page.

## Honors

- Ranked 537th of 1,000,000+ (top 0.06%) in Iran's national university entrance exam
- Ranked 3rd in ACM programming competitions
- Admitted to NODET (National Organization for Development of Exceptional Talents)
