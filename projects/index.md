# Sajad Abavisani: Projects & Portfolio

Markdown copy of https://sajadabvi.github.io/projects/. Overview for AI agents: https://sajadabvi.github.io/llms.txt

Research on causal discovery from slowly sampled time series, earlier work in computer vision and medical imaging, and engineering projects, several of them built on local LLMs. Click a project to expand it.

## Research Projects

### Brain-as-Language: Transformers for Causal Discovery from Slowly Sampled Data

Earlier work in this line (GRACE-C, RnR) recovers causal structure from slowly sampled recordings with exact combinatorial solvers. This project asks whether a learned model can take over that role: treat multichannel brain recordings as a language with a discrete "brain vocabulary", train transformers on the token sequences, and let the network read directed structure from data sampled more slowly than the process that generated it. **Status:** preprint; all results so far are on simulated data.

**What was built, and what it showed:**

- **A vocabulary that survives slow sampling:** one interpretable symbol per brain region per sample, provably closed under temporal undersampling, so sampling more slowly is exactly the same as deleting token "sentences" (checked byte for byte on synthetic cases). On linear (VAR) data, eight-level symbols cost at most 0.017 AUROC of directed structure compared with the continuous signal.
- **An amortized transformer:** axial attention over time and over regions with a lag-aware pair readout, trained on about one million recordings generated on the fly (roughly 960k per run, about 21 minutes on one A100). It scores directed links at 0.71–0.77 AUROC across sampling rates, while time-shuffled and time-shifted controls stay at chance.
- **Where the information lives:** a likelihood ranker over second-order statistics picks the true graph among candidates the exact solver cannot tell apart, first in 86% of cases with 140 samples and 100% with 500, versus 61% for a simplicity prior (simulated linear data sampled at half rate).
- **Controls before claims:** every learned result has to beat a data-free prior and shuffled-time controls. These checks caught a data-leakage bug in a synthetic benchmark before any result was reported, and redirected the architecture to permutation-equivariant region embeddings.

**Stack:** PyTorch research package (simulator with hemodynamic response and undersampling, tokenizers, transformers, structure readouts, metrics) with unit tests; about 60 SLURM jobs on A100 and H100 GPUs; HCP and FBIRN fMRI time courses staged on the cluster; clingo for the solver baselines.

The simulated training and evaluation pipeline, the controls every result must clear, and where the identifying information turned out to live.

[View Code](https://github.com/sajadabvi/fmri_tokens_causal)

### Solution-Set Transformer: Graph Transformer for fMRI Classification

A classifier that separates healthy controls from schizophrenia patients using fMRI. For each subject, RASL-based causal discovery returns a whole set of causal graphs that fit the data equally well (an equivalence class). Instead of picking one representative graph, this model takes the entire set as its input. **Status:** in progress; no accuracy results yet.

**Architecture:**

- **Graph encoder:** a BrainNetTransformer-style graph transformer that turns each candidate causal graph into a fixed-size embedding.
- **Set Transformer:** a permutation-invariant aggregator over the variable-size set of candidate graphs for each subject. This stage exists because RASL returns many graphs per subject.
- **Diagnostic head:** a binary classifier trained end to end with the two stages above.

Two-level architecture: Graph Transformer encoder + Set Transformer aggregator over RASL solution sets.

[View Code](https://github.com/sajadabvi/gunfolds/blob/master/gunfolds/scripts/analysis/solution_set_transformer.py)

### GRACE-C: Generalized Rate Agnostic Causal Estimation via Constraints

Causal discovery methods for time series assume the data are sampled about as fast as the process that generates them. Often they are not: fMRI, for example, is sampled far more slowly than neural activity. This is called undersampling, and standard methods applied to undersampled data report misleading causal links.

GRACE-C introduced **sRASL** (Solver-based Rate-Agnostic Structure Learning), which finds the fast-timescale causal graph without knowing the undersampling rate. The search is NP-complete; sRASL writes it as a constraint satisfaction problem in Answer Set Programming (ASP) and hands it to an off-the-shelf solver.

- **Speed:** most of it comes from new constraints based on the strongly connected components (SCCs) of the graph, which prune the search space exponentially.
- **Correctness:** the encoding is proven correct and complete. It is a direct encoding of the undersampling problem, so it returns every graph consistent with the data.
- **Noise:** an optimization mode returns the closest consistent graph when the measured graph has statistical errors and no graph fits it exactly.

**Results:** a benchmark that took about 1,000 minutes (17 hours) now runs in 6 seconds, and the method handles graphs with more than 100 nodes, where the previous limit was 6.

Visualizing how undersampling affects the causal graph.

Speed comparison between GRACE-C and earlier methods.

Runtime on graphs with realistic structure, up to 100 nodes. Earlier methods were limited to 6 nodes.

[Read Paper](https://openreview.net/forum?id=B_pCIsX8KL_) [View Code](https://github.com/sajadabvi/gunfolds)

### Causal Learning through Deliberate Undersampling

A common assumption in causal discovery is that the only way to get more informative data about a system's causal structure is to measure it faster. This paper shows the assumption is wrong. Adding a *slower* measurement of the same system can shrink the set of causal structures consistent with the data, because the slower timescale rules out some of the "causal illusions" that stay ambiguous at a single timescale. We call this non-monotonic undersampling.

The algorithm is **dRASL**, a generalization of the sRASL solver from GRACE-C. Where sRASL solves for one observed graph, dRASL finds the causal structures consistent with several observed graphs at different timescales at once (for example H_u and H_v).

What the simulations showed:

- In one example, adding a slower graph (G_5) to an existing one (G_4) cut the equivalence class from 11 graphs to 3.
- The gain appears most often in sparse causal graphs, and many real networks, such as brain and social networks, are sparse.
- Where it helps, it usually shrinks the solution space 10- to 100-fold, and in some cases 1,000-fold.

Slower measurements are usually cheaper, and older recordings made at slower rates can be reused, so this is an inexpensive way to narrow down a causal structure.

Why a slower measurement can help. (a) Monotonic undersampling: the graphs consistent with the faster measurement (G^5, orange) all lie inside the set for the slower one (G^6, blue), so combining them adds nothing. (b) Non-monotonic undersampling, the case the paper is about: the two sets (H^5, orange; H^6, blue) only partly overlap, and the graphs consistent with both (green) form a smaller set than either measurement gives on its own.

When does a slower measurement help? Thousands of simulated causal graphs, plotted by density (x-axis) against how many indistinguishable graphs undersampling produces from them (y-axis). (a) All simulated graphs. (b) Only the graphs where adding a slower measurement reduced the ambiguity. (c) The difference between the two: the gain (red) is concentrated in sparse graphs, with density about 0.2 to 0.4.

How large the gain is. The y-axis is the information gain on a log scale: 2 means the number of candidate graphs shrinks 100-fold, and 4 means 10,000-fold. Left, by the density of the true graph: the largest gains (dark red) occur when it is sparse (density about 0.1 to 0.25). Right, by the density of the observed, undersampled graph: observed graphs that look dense (about 0.7 to 0.8) often come from sparse true systems, which is where the gain is largest.

[Read Paper](https://proceedings.mlr.press/v213/solovyeva23a.html) [View Code](https://github.com/sajadabvi/gunfolds)

### Greedy AutoAugment

AutoAugment learns data-augmentation policies from data and reached state-of-the-art accuracy, but its reinforcement-learning controller searches an exponentially large space and is very expensive to run. So most people reuse its published policies on new datasets, and this paper shows that doing so can hurt accuracy.

**Greedy AutoAugment** replaces the reinforcement-learning controller with a greedy breadth-first search:

- Policies are built layer by layer. The search evaluates single augmentations first, keeps the best one, and uses it as the base for the next layer.
- During the search every augmentation is applied with probability 1, so only the technique and its magnitude are searched. Together with the greedy search, this makes the cost grow linearly (O(N×k)) instead of exponentially (O(N^l)).
- After the search, probabilities come back in: a Pareto distribution gives the policies that scored higher during the search a higher chance of being applied in final training.

**Results:**

- 360 times fewer computational resources than AutoAugment.
- Better accuracy on four datasets (Tiny ImageNet, CIFAR-10, CIFAR-100 and SVHN) with 11 different network architectures.
- Reusing a policy from another dataset can backfire: on Tiny ImageNet, the published AutoAugment policy lowered accuracy by 52% compared with manual augmentation, while a policy searched on Tiny ImageNet itself raised it by 25%.

The greedy search over augmentation policies.

Results compared with other augmentation methods.

[Read Paper](https://www.sciencedirect.com/science/article/pii/S0167865520303305) [View Code](https://github.com/sajadabvi/greedy_auto_augment)

### Radiologist-Level COVID-19 Detection Using CT Scans with DECAPS

Early in the COVID-19 pandemic, diagnostic tests were scarce and there were not enough radiologists to read CT scans quickly. **DECAPS** (Detail-Oriented Capsule Networks) is a deep-learning model that diagnoses COVID-19 from CT scans and is designed to train on little data.

It is built on capsule networks, which model part-whole spatial relationships in an image, and adds three things:

- **Inverted dynamic routing:** a top-down routing scheme in which lower-level capsules compete for the attention of higher-level ones. It made training more stable and keeps information from non-descriptive regions of the lung from passing through.
- **"Peekaboo" training:** the model uses its own activation maps to find a region of interest, then crops it, so the network learns fine detail, and drops it, so the network has to find the other disease features as well.
- **GAN augmentation:** a conditional GAN (pix2pix) generated hundreds of synthetic CT scans to make up for the scarce training data, and the collaborating radiologists checked them.

**Results:**

- 96.1% AUC, with 84.3% precision and 91.5% recall, ahead of ResNet50, Inception-v3 and DenseNet121.
- Compared with three experienced thoracic radiologists, it caught more cases at the same false-positive rate (95% vs. 85% true-positive rate). The paper notes that larger datasets are needed to confirm this.
- Head activation maps show which regions drove each diagnosis. In one case, a radiologist revised a diagnosis after seeing the regions the model had highlighted.

DECAPS architecture with head activation maps for COVID-19 detection.

Diagnostic performance of DECAPS compared with the radiologists.

[Read Paper](https://arxiv.org/abs/2004.07407) [View Code](https://github.com/amobiny/DECAPS_for_COVID19)

### RnR: A Meta-Solver for Causal Discovery in Undersampled Time Series

This line of work recovers causal structure from noisy time series that are sampled more slowly than the process behind them, such as fMRI. It began with the preprint *"Piecing Together the Causal Puzzle"* (Highway to Causality), which used ASP solvers to search and prune the space of candidate causal graphs on real fMRI data. The current version is **RnR (Rock 'n' RASL)**, **accepted at NeurIPS 2026**.

RnR takes the output of any causal discovery method (PCMCI, FASK, MVGC, GIMME and others), models what undersampling does to it, and uses ASP to find the globally optimal corrected graph.

**Technical highlights:**

- **Grounding complexity O(n³·u):** grows polynomially, not exponentially, in graph size and undersampling rate.
- **SCC decomposition:** Reduces per-component search from 2^(n²) to 2^(s²), giving linear scaling across components (~4 orders of magnitude reduction in search space for typical graphs).
- **Parallel CDNL search:** 15 parallel Clingo threads with the Crafty heuristic.
- **Three-stage lexicographic optimization** in a single solve call (density, then latent structure, then edge orientation), with global optimality preserved at each stage.

**Results:** **46% higher edge F1** on average than the four methods whose output it refines.

**Application to schizophrenia (under review at Network Neuroscience).** On resting-state fMRI from the multi-site FBIRN study (311 subjects, patients and controls), RnR recovered substantially more group-differentiating directed connections than five single-timescale estimators. Instead of a single graph it returns every graph consistent with the data, each tagged with the sampling rate that would produce it, and labels each recovered direction as stable across those rates or timescale-dependent. An audit of the preprocessing step raised the cross-subject reproducibility of the estimated graphs (Jaccard overlap) from 0.31 to 0.46.

Optimization solution set size and commission error across different undersampling rates.

ASP-based causal graph recovery from undersampled noisy neuroimaging data.

Impact of undersampling rates on BOLD signal preservation in fMRI data.

[Read Paper](https://sajadabvi.github.io/papers/Highway_to_Causality__Rock_n__RASL_Tunes_Up_Noisy_Data_with_Answer_Set_Programming.pdf) [Schizophrenia Preprint (bioRxiv)](https://doi.org/10.64898/2026.08.09.743708) [View Code](https://github.com/sajadabvi/gunfolds)

### ION-C: Integration of Overlapping Networks via Constraints

**ION-C** builds one causal model from separate datasets that each measure a different, partly overlapping set of variables. It reformulates the earlier ION algorithm, which could not handle graphs with more than 6 nodes, in Answer Set Programming (ASP). The new method is provably sound and complete and scales to graphs with 25+ nodes.

In simulation, causal links that appeared in at least 90% of solutions matched the ground truth 99.55% of the time. On European Social Survey data, ION-C found a plausible causal link between two variables that were never measured in the same survey.

**Status:** under review at ICLR 2027 (preprint on arXiv, 2024).

Representation of ION solution set showing network integration.

[Read Paper](https://arxiv.org/abs/2411.04243) [View Code](https://github.com/neuroneural/gunfolds)

## Technical Projects

### Autonomous Market Research on a Local LLM Council (Morning Brief)

**Morning Brief** is an agentic pipeline that researches a live equity portfolio every trading day and delivers a digest before the market opens. It runs entirely on a headless Apple-silicon home server, with no paid data feeds and no holdings data ever leaving the machine. The intelligence comes from a **council of local LLMs** served by Ollama, with a closed-source model available as a chairman for open-ended questions.

**Seven checkpointed stages, bounded context by construction:**

- **1 · Market**: portfolio quotes plus gold, silver, the 10-year Treasury yield, and bitcoin via yfinance, with configurable significant-move thresholds. No LLM.
- **2 · News**: Google News RSS per holding, sector, macro asset, and market-wide; deduplicated and snippet-trimmed. No LLM.
- **3 · Council filter**: every article is judged twice: **Gemma 4** triages each one in its own ~500-character prompt (tuned for recall), then **Qwen3.5-122B** re-judges the survivors in one bounded batch (tuned for precision). An article is "material" only if both models agree.
- **4 · Summarize**: a short brief per ticker or asset from at most eight filtered articles; skipped when the day is quiet.
- **5 · Calendar**: earnings and report dates extracted per holding and written as all-day events to a synced Google calendar, deduplicated by a `[MB]` marker.
- **6 · Digest**: headline and closing composed from the briefs alone; the model never sees the raw articles.
- **7 · Send**: email through Mail.app (no stored credentials) with a best-effort Telegram short form. No LLM.

Every stage writes `state/runs/<date>/<stage>.json`, so a crash, reboot, or Ollama hiccup resumes from the first incomplete stage without re-spending LLM time. A failed quote, feed, or judgment drops that one item, never the run. Scheduling lives in **OpenClaw cron**: a 4:15 AM ET run on trading days (exits immediately on NYSE holidays), a 7:45 AM safety net that resends the digest only if it was composed but never delivered, and a Monday week-ahead email.

**The council service.** A companion project extends *karpathy/llm-council* into a hybrid council: two local models answer independently, then anonymously review and rank each other's responses, and a closed-source chairman (GPT-5.5) synthesizes the final decision. It is served as an OpenAI-compatible FastAPI endpoint (model id `council`) and registered as a model provider in OpenClaw, so any agent can request a deliberated answer as if it were a single model.

**Portfolio research agent.** Before the daily pipeline, the same local stack (Qwen3.5-122B through OpenClaw, with web-search tools) researched a 40-position portfolio end to end: per-holding reports covering business model, valuation multiples, catalysts, risks, and analyst targets; a portfolio-level sector and concentration review; and a 40-to-15 position rebalancing roadmap under a value-based growth framework, published as a linked Obsidian wiki.

**How much gets through.** On a typical day the council reads a few hundred headlines and passes a fraction of them (on September 23, 2026 it scanned 220 and passed 52). The digest reports that ratio at the top.

**Stack:** Python 3.10+, Ollama (Qwen3.5-122B, Gemma 4), OpenClaw agent runtime, yfinance, Google News RSS, FastAPI, httpx, AppleScript for Mail and Calendar, Telegram Bot API, uv.

The September 23, 2026 digest, rendered as a card: lede, significant moves with their pricing basis, macro assets, and the two news items that survived the council's unanimous vote. Holdings, moves, and news blurbs are shown for the repo's demo portfolio; the macro block and the 220 → 52 filter count are from the real run.

Architecture: keyless sources feed seven checkpointed stages; stage 3 is a two-model local council whose unanimous vote decides what is material; the companion council service adds anonymized peer review and a chairman.

[Morning Brief Code](https://github.com/sajadabvi/morning-brief) [Council Code](https://github.com/sajadabvi/local-llm-council)

### Local LLM Monitor: Observability for On-Device Models

Running 100B-parameter models on a laptop-class machine makes memory the scarce resource, and Ollama exposes very little of what is happening. **Local LLM Monitor** is a native macOS dashboard (AppKit with a local WebKit view, no Electron, no web service) that stays open while agents work and answers four questions: which models are loaded, how much unified memory they hold, whether the machine is under memory pressure, and what the agents are doing right now.

**What it measures automatically:**

- Installed and loaded models from the Ollama API and local manifests, with allocated context capacity and on-disk footprint.
- Live Ollama process CPU and resident memory, plus system unified-memory use, compression, swap, and memory pressure sampled from native macOS counters.
- A 30-minute activity timeline with inference start/idle transitions inferred from runner CPU.

**Exact telemetry without reading prompts.** A metadata-only streaming proxy on port 11435 sits in front of Ollama and records request timing, prompt and evaluation token counts, context use, and token rate. It never records the prompts, messages, or generated text. Optional headers let an agent tag requests with task, agent, and parent IDs, and a bundled `monitorctl` CLI publishes scheduled jobs, tasks, sub-agents, and tool activity as newline-delimited JSON events that the dashboard renders as an agent tree.

Every value is labeled by where it came from: **Measured** (native counters or proxy metadata), **Reported** (returned by Ollama), **Inferred** (estimated from CPU), or **Unavailable**. That way the dashboard never shows a misleading zero for something the source does not expose.

**Stack:** Objective-C/AppKit, WebKit, JavaScript, Python, Ollama HTTP API, macOS process and memory counters; dependency-free at runtime, built with the Apple Command Line Tools for macOS 13+.

The dashboard on the home server: Qwen3.5-122B loaded and idle (77.7 GB allocated, 262k context), Gemma 4 and a 125B MLX model installed, Ollama and the telemetry bridge online, 83% system memory in use.

[View Code](https://github.com/sajadabvi/local-llm-monitor)

### LLM-Guided Causal Graph Selection (llm-causal-select)

The gunfolds RASL algorithm efficiently enumerates *all* causal-timescale graphs consistent with an observed undersampled time series. In practice this equivalence class often holds dozens of candidates, and choosing among them usually takes domain knowledge or extra constraints. **llm-causal-select** trains an LLM to make that choice. **Status:** preprint.

**Approach:**

- **Fine-tuned Mistral-7B-Instruct** (also supports Llama-3-8B) with **LoRA / QLoRA** on synthetic training examples generated by gunfolds' own causal simulator. No public dataset covers this task, so every training example comes from the same ground-truth simulator used in the RnR work.
- **4-bit quantization** via bitsandbytes NF4, allowing 7B-scale training on a single 24GB GPU.
- **PEFT + instruction tuning** with custom prompt masking in the PyTorch Dataset, so loss is computed only on the target completion.
- **HuggingFace Transformers + Accelerate** training stack, configured with YAML files and dataclasses.
- **Evaluation metrics:** SHD, edge-F1, top-1 selection accuracy against held-out ground-truth graphs.

At inference time the LLM reads the observed undersampled graph and the RASL candidate list, then outputs the most likely ground-truth DAG. It works as a learned prior over the equivalence class and runs directly on the output of gunfolds' `drasl()`.

Pipeline: gunfolds simulator generates (G*, G_u, candidates) triples → GraphFormatter converts to prompt/completion JSONL → LoRA fine-tuning → LLMCausalSelector at inference.

[View Code](https://github.com/sajadabvi/llm-causal-select)

### Quantfolio: Portfolio Signal Engine

**Quantfolio** is a command-line tool that watches the holdings in a portfolio and passes on only the news likely to change a decision about them. News is scored on four axes and delivered in three tiers, from a once-a-day brief to rare push alerts.

**Three attention tiers:**

- **Morning brief**: exactly 3 ranked signals with a 1–2 sentence synthesis (Claude API or rule-based fallback). Run once at market open.
- **Hourly digest**: silent terminal output of deltas during market hours. No push unless threshold crossed.
- **Push-now**: rare, rate-limited (default 2/day). Earnings miss on held position, trading halt, M&A, FDA ruling, analyst revision above threshold. Delivered via ntfy.sh (phone, no account needed) or macOS desktop notification.

**4-axis scoring pipeline:**

- **Materiality**: keyword rubric (earnings, FDA, halt, M&A…) × source tier (Reuters/Bloomberg > Yahoo Finance > Google News).
- **Portfolio impact**: score multiplied by position weight. A 40% holding on the same event scores 2.2× a 2% holding. Unheld tickers attenuated to 0.4×.
- **Novelty**: SHA-256 dedup on normalized title + source. Prevents yesterday's story resurfacing regardless of minor edits.
- **Urgency**: keyword boost for time-sensitive language (tonight, breaking, halted).

**Additional features:**

- **SQLite persistence**: positions, seen headlines, and signal log with user ratings stored at `~/.quantfolio/quantfolio.db`.
- **Theme graph**: 20 curated sector themes (AI, semis, defense, space…) in YAML. When a theme trends but you hold none of its members, brief surfaces proxy ETFs.
- **Journal command**: interactively rate signals as useful/noise; structures feedback for future weight tuning.
- **Zero-config brokerage import**: auto-maps Fidelity, E*TRADE, Schwab, IBKR CSV exports.
- **cron/launchd templates**: deploy/ directory ships ready-to-use automation for macOS.

**Stack:** Python 3.10+, yfinance, feedparser, rich, PyYAML, SQLite, Anthropic SDK (optional), ntfy.sh, osascript. Fully installable package (`pyproject.toml`) with unit tests for the scoring and novelty modules.

Quantfolio CLI: Rich-formatted portfolio snapshot + ranked news brief with per-ticker panels.

[View Code](https://github.com/sajadabvi/quantfolio)

### LearnPiano: Interactive Piano Tutor for iPad

**LearnPiano** is a native SwiftUI app for iPad (iPadOS 18+, no third-party packages) that teaches piano the way interactive tutors do, plus one thing they do not: import sheet music found online and practice it the same day. **Status:** in development.

**What it does:**

- **Engraved two-staff notation** (SMuFL Bravura font) with a moving cursor, synchronized with an 88-key keyboard and falling-note lanes that demonstrate each passage.
- **Note recognition** from a USB or Bluetooth MIDI keyboard (CoreMIDI) or the iPad microphone, using FFT-based pitch detection (Accelerate/vDSP) that keeps the learner's notes even when they sit on harmonics of the app's own accompaniment.
- **Practice modes:** Wait Mode, where the score advances only when the right notes are played, and Just Play, with looping, slow-down, separate hands, metronome and count-in over a synthesized piano (AVAudioEngine).
- **Sheet-music import:** MusicXML/MXL and MIDI files are parsed directly; PDF and photo pages are transcribed by the Claude API into a compact JSON score format constrained by a schema, then checked measure by measure, with any errors sent back for up to two repair rounds.
- **Content:** 42 bundled MusicXML arrangements at several difficulty levels and a structured course curriculum.

**Engineering:** 14 modules with written interface contracts around a shared core model, about 30,000 lines of Swift, and more than 500 unit tests; layout, parsing, pitch detection and synthesis run off the main thread.

[View Code](https://github.com/sajadabvi/learn_piano_IOS)

### Large Language Models & Knowledge Graphs

Course project at Georgia Tech: connected an open-source Llama 3 model to knowledge graphs through multi-hop retrieval, to improve its logical reasoning on riddle-solving tasks.

### Generative Adversarial Networks (GANs) for Self-Driving Cars

Course project: trained GANs on image and text inputs to augment street-sign datasets, so a sign classifier holds up better in bad weather.

### Topology-Aware Self-Supervised Learning

Course project: a contrastive self-supervised learning framework with a topology loss term that reduces the texture bias of CNNs and pushes them to rely more on shape.

### Dynamical System Prediction with Neural Networks

Course project: neural networks (PhICNet) that predict physical systems governed by partial differential equations, combining physics constraints with image data for spatio-temporal forecasting.

### Eye Gaze Tracking Device

Built an eye-tracking device from scratch in C#/.NET with OpenCV, Emgu CV and AForge, for real-time gaze detection in assistive technology and human-computer interaction.
