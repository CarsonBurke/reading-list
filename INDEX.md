# Reading List Index

Papers and books organized by topic. Naming convention: `YYYY-author-short-topic.pdf` (`0000` for undated items).

Agent reading editions: [Markdown library](markdown/INDEX.md), with [conversion and verification details](markdown/README.md).

## Reinforcement Learning & Game AI

- [2017-gu-q-prop-control-variate.pdf](2017-gu-q-prop-control-variate.pdf)
  - Q-Prop: on-policy policy gradients corrected by an off-policy critic control variate, with conservative covariance-based adaptation (ICLR 2017; arXiv 1611.02247v3); read the [complete PDF page edition](markdown/2017-gu-q-prop-control-variate/visual.md), since the exact-version HTML is only a PDF-link stub ([source notes](markdown/2017-gu-q-prop-control-variate/SOURCE-NOTES.md))
- [2018-xu-meta-gradient-reinforcement-learning.pdf](2018-xu-meta-gradient-reinforcement-learning.pdf)
  - Xu, van Hasselt and Silver (NeurIPS 2018) use meta-gradients to adapt discounting and bootstrapping online as a reinforcement learning agent interacts with its environment.
- [2018-zhang-efficient-entropy-multidimensional-actions.pdf](2018-zhang-efficient-entropy-multidimensional-actions.pdf)
  - Unbiased entropy and entropy-gradient estimators for multidimensional categorical policy gradients, including autoregressive policies (arXiv 1806.00589v1)
- [2019-deepmind-alphastar-starcraft.pdf](2019-deepmind-alphastar-starcraft.pdf)
  - DeepMind's AlphaStar achieves Grandmaster level in StarCraft II via multi-agent RL
- [2019-delalleau-hybrid-sac-action-representation.pdf](2019-delalleau-hybrid-sac-action-representation.pdf)
  - Hybrid SAC: factorized discrete/continuous/parameterized action policies with separately weighted entropy terms (arXiv 1912.11077v1)
- [2019-openai-five-dota2.pdf](2019-openai-five-dota2.pdf)
  - OpenAI Five defeats Dota 2 world champions using large-scale self-play RL
- [2020-ciosek-expected-policy-gradients.pdf](2020-ciosek-expected-policy-gradients.pdf)
  - Expected Policy Gradients: analytic action integration for quadratic and polynomial critics, Gaussian and bounded exponential-family policies, and critic-curvature exploration (JMLR 21(52), 2020)
- [2020-gleave-adversarial-policies-deep-rl.pdf](2020-gleave-adversarial-policies-deep-rl.pdf)
  - Adversarial policies that attack deep RL agents via natural observations in multi-agent environments (ICLR 2020)
- [2021-baram-action-redundancy-supplement.pdf](2021-baram-action-redundancy-supplement.pdf)
  - Complete UAI 2021 supplement: main text, proofs, experimental implementation details, and hyperparameters
- [2021-baram-action-redundancy.pdf](2021-baram-action-redundancy.pdf)
  - Action Redundancy: transition entropy, equivalent-action probability mass, and MinRed SAC/Q-learning (UAI 2021)
- [2023-osband-approximate-thompson-sampling-enn.pdf](2023-osband-approximate-thompson-sampling-enn.pdf)
  - Approximate Thompson Sampling via Epistemic Neural Networks (UAI 2023; arXiv 2302.09205v1): ENN-DQN combining Q-networks with epinets for approximate TS across Neural Bandit and bsuite; links joint prediction quality (not marginal) to RL exploration performance
- [2024-ding-qvpo-q-weighted-diffusion-policy.pdf](2024-ding-qvpo-q-weighted-diffusion-policy.pdf)
  - QVPO: Q-weighted variational diffusion policy; weighted regression without backprop through the sampler
- [2024-farebrother-stop-regressing-value-functions.pdf](2024-farebrother-stop-regressing-value-functions.pdf)
  - Stop Regressing: trains value functions as categorical classification with HL-Gauss, improving robustness to noisy and non-stationary RL targets
- [2024-hafner-dreamerv3-world-models.pdf](2024-hafner-dreamerv3-world-models.pdf)
  - DreamerV3: general world-model RL agent mastering 150+ tasks including Minecraft diamond collection
- [2024-he-loop-average-reward-general-function-approximation.pdf](2024-he-loop-average-reward-general-function-approximation.pdf)
  - LOOP: optimistic, low-switching learning for infinite-horizon average-reward MDPs with general function approximation; AGEC complexity measure and sqrt(T) regret, theory only (arXiv 2404.12648v1)
- [2024-mohammadpour-decoupling-regularization-action-space.pdf](2024-mohammadpour-decoupling-regularization-action-space.pdf)
  - Decoupling regularization from action-space size via static/dynamic temperature adjustment (ICLR 2024; exact 25-page arXiv 2406.05953v1 canonical PDF; [source variant notes](markdown/2024-mohammadpour-decoupling-regularization-action-space/SOURCE-NOTES.md))
- [2024-ren-dppo-diffusion-policy-policy-optimization.pdf](2024-ren-dppo-diffusion-policy-policy-optimization.pdf)
  - DPPO: PPO over denoising transitions as Gaussian steps, fine-tuning demonstrated diffusion policies
- [2024-elelimy-real-time-recurrent-learning-trace-units.pdf](2024-elelimy-real-time-recurrent-learning-trace-units.pdf)
  - Recurrent Trace Units: diagonal complex recurrence with cosine parameterization admitting exact linear-time RTRL for RL (NeurIPS 2024)
- [2024-elsayed-streaming-deep-rl-finally-works.pdf](2024-elsayed-streaming-deep-rl-finally-works.pdf)
  - Stream-x (arXiv 2410.14606v2): ObGD, sparse init, stream AC(lambda), Q(lambda), TD(lambda); stable deep RL with no replay or batches
- [2025-bagatella-td-jepa-zero-shot-rl.pdf](2025-bagatella-td-jepa-zero-shot-rl.pdf)
  - TD-JEPA: TD-based latent-predictive representations for zero-shot unsupervised RL from offline reward-free data; matches/beats SOTA on ExoRL and OGBench, especially from pixels
- [2025-celik-dime-diffusion-maxent-rl.pdf](2025-celik-dime-diffusion-maxent-rl.pdf)
  - DIME: maximum-entropy RL with reparameterised backprop through the full diffusion chain
- [2025-dong-maxentdp-maxent-diffusion-policy.pdf](2025-dong-maxentdp-maxent-diffusion-policy.pdf)
  - MaxEntDP: diffusion policy fit to a Boltzmann target by Q-weighted noise estimation
- [2025-elelimy-gradient-eligibility-traces.pdf](2025-elelimy-gradient-eligibility-traces.pdf)
  - Gradient eligibility traces: TDRC-style auxiliary h extended to lambda returns; Gradient PPO (forward, MuJoCo) and QRC(lambda) (backward, plain SGD, MinAtar)
- [2025-farebrother-temporal-difference-flows.pdf](2025-farebrother-temporal-difference-flows.pdf)
  - Temporal Difference Flows (TD-Flow): long-horizon Geometric Horizon Models via Bellman equation on probability paths and flow matching (Meta FAIR)
- [2025-hafner-dreamer4-scalable-world-models.pdf](2025-hafner-dreamer4-scalable-world-models.pdf)
  - Dreamer4: scalable world models, first to obtain Minecraft diamonds purely from offline data
- [2025-kobayashi-emergent-temporal-abstractions-hrl.pdf](2025-kobayashi-emergent-temporal-abstractions-hrl.pdf)
  - Hierarchical RL via "internal RL": reinforcing latent controllers in the residual stream of pretrained autoregressive models
- [2025-ma-dpmd-sdac-reweighted-score-matching.pdf](2025-ma-dpmd-sdac-reweighted-score-matching.pdf)
  - DPMD and SDAC: reweighted score matching for online diffusion policy RL
- [2025-mcallister-fpo-flow-matching-policy-gradients.pdf](2025-mcallister-fpo-flow-matching-policy-gradients.pdf)
  - Flow Policy Optimization (FPO): PPO-clip with the likelihood ratio replaced by exp(CFM-loss difference) on stored (tau, eps) draws; trains flow/diffusion policies from scratch on Playground DMC and humanoid tracking
- [2025-park-fql-flow-q-learning.pdf](2025-park-fql-flow-q-learning.pdf)
  - Flow Q-Learning: BC flow plus one-step actor trained on a critic, avoiding BPTT
- [2025-shaik-distributional-gae-policy-gradients.pdf](2025-shaik-distributional-gae-policy-gradients.pdf)
  - Distributional GAE: Wasserstein-like directional metric for low-variance advantage estimation in distributional policy gradients
- [2025-sun-otpr-diffusion-policy-optimal-transport.pdf](2025-sun-otpr-diffusion-policy-optimal-transport.pdf)
  - OTPR: score-based diffusion policy fine-tuned with optimal-transport weighted score matching
- [2025-zhang-qipo-energy-weighted-flow-matching.pdf](2025-zhang-qipo-energy-weighted-flow-matching.pdf)
  - QIPO: energy-weighted flow matching for offline RL, with exact population-level guidance
- [2025-zhang-reinflow-flow-policy-fine-tuning.pdf](2025-zhang-reinflow-flow-policy-fine-tuning.pdf)
  - ReinFlow: online RL fine-tuning of flow policies via a noise-injected Gaussian path likelihood
- [2026-cheng-cedr-continuous-latent-diffusion-reasoning.pdf](2026-cheng-cedr-continuous-latent-diffusion-reasoning.pdf)
  - CEDR: whole-answer latent diffusion reasoning with NFT-style post-training
- [2026-farr-streaming-rl-partial-observability-rtrl.pdf](2026-farr-streaming-rl-partial-observability-rtrl.pdf)
  - Streaming RL under partial observability: RTU layers with exact RTRL inserted into stream AC(lambda) and QRC(lambda), plus a sensitivity staleness bound
- [2026-gao-fmer-flow-matching-mirror-descent.pdf](2026-gao-fmer-flow-matching-mirror-descent.pdf)
  - FMER: flow matching policy optimisation with mirror-descent weights and entropy constraints
- [2026-gogianu-revisiting-adam-streaming-rl.pdf](2026-gogianu-revisiting-adam-streaming-rl.pdf)
  - Adam in streaming RL: long-history moments and large eps make TD(0) C51 competitive with StreamQ on Atari; derives AQ(lambda), a variance-adjusted trace rule; discrete only
- [2026-gou-experience-distillation-agents.pdf](2026-gou-experience-distillation-agents.pdf)
  - Experience Distillation: consolidates ICL gains from agent trial-and-error into weights without further environment interaction; retains ≥64.8% of ICL gains with 9.6× fewer samples than RL
- [2026-hoppe-distance-guided-rl-large-discrete-actions.pdf](2026-hoppe-distance-guided-rl-large-discrete-actions.pdf)
  - DGRL: critic-ranked sampled neighborhoods for acting, actor regression to softmax-Q-weighted perturbed targets
- [2026-karmann-motionjepa-temporal-feature-collapse.pdf](2026-karmann-motionjepa-temporal-feature-collapse.pdf)
  - MotionJEPA: DISReg preserves static and dynamic features by predicting temporal difference-image embeddings, reducing JEPA feature suppression and improving planning under static distractors
- [2026-li-atf-autoregressive-latent-reasoning.pdf](2026-li-atf-autoregressive-latent-reasoning.pdf)
  - ATF: autoregressive rectified-flow latent thoughts with detached rollout rescoring
- [2026-maes-leworldmodel-jepa-world-models.pdf](2026-maes-leworldmodel-jepa-world-models.pdf)
  - LeWorldModel: stable end-to-end JEPA world model from pixels with Gaussian latent regularization for control and physical surprise detection
- [2026-mei-delightful-gradients-corner-escape.pdf](2026-mei-delightful-gradients-corner-escape.pdf)
  - Delightful Gradients Accelerate Corner Escape: delight gating removes softmax PG's sub-optimal-corner self-trap (logarithmic escape, global O(1/t)); shared-parameter counterexample marks the theory's limit
- [2026-osband-delightful-distributed-policy-gradient.pdf](2026-osband-delightful-distributed-policy-gradient.pdf)
  - Delightful Distributed PG: delight gate suppresses high-surprisal failures from stale/buggy actors without behavior probabilities; beats exact importance weighting under staleness
- [2026-osband-delightful-exploration.pdf](2026-osband-delightful-exploration.pdf)
  - Delight-gated Exploration: host–override acting rule that explores only when expected improvement × surprisal exceeds a price (Pandora reservation-value eligibility)
- [2026-osband-delightful-policy-gradient.pdf](2026-osband-delightful-policy-gradient.pdf)
  - Delightful Policy Gradient (DG): gates each PG term by sigmoid(advantage × surprisal); denoises within-context and rotates the expected gradient toward the cross-entropy oracle
- [2026-osband-does-this-gradient-spark-joy.pdf](2026-osband-does-this-gradient-spark-joy.pdf)
  - Kondo gate (DG-K): run the backward pass only on samples whose delight (advantage × surprisal) exceeds a compute price; MNIST, bandits, transformer token reversal (arXiv v2)
- [2026-osband-planning-to-learn.pdf](2026-osband-planning-to-learn.pdf)
  - Planning to Learn: remaining-budget horizon loss interpolates from cross-entropy toward exact policy gradient; allocation theory and MNIST/ImageNet experiments (arXiv v1)

- [2026-ouali-flare-latent-reasoning-flow-matching.pdf](2026-ouali-flare-latent-reasoning-flow-matching.pdf)
  - FLaRe: latent reasoning by flow matching; stage 2 backpropagates through the full guided rollout
- [2026-ramasubramanian-tail-likelihood-rl.pdf](2026-ramasubramanian-tail-likelihood-rl.pdf)
  - TailRL: extends MaxRL to continuous rewards by maximizing log tail-probability averaged over reward thresholds; harmonic Best-of-k gradient mixture (arXiv 2609.02987v2)
- [2026-selim-nspg-noisy-space-policy-gradient.pdf](2026-selim-nspg-noisy-space-policy-gradient.pdf)
  - NSPG: noisy-space score-function value guidance for offline diffusion policies
- [2026-sharifnassab-intentional-updates-streaming-rl.pdf](2026-sharifnassab-intentional-updates-streaming-rl.pdf)
  - Intentional Updates: streaming V-based actor–critic and discrete Q-learning with trace-aware functional step-size targeting; no replay or minibatches (arXiv 2604.19033v1)
- [2026-shi-nfpo-normalizing-flow-policy-optimization.pdf](2026-shi-nfpo-normalizing-flow-policy-optimization.pdf)
  - NFPO: on-policy PPO with an exact-likelihood coupling-flow policy for robot control
- [2026-tajwar-maxrl-maximum-likelihood-rl.pdf](2026-tajwar-maxrl-maximum-likelihood-rl.pdf)
  - MaxRL: fixed-budget success-normalized policy gradients approach maximum likelihood; practical 16-rollout estimator targets order-15 truncated likelihood (arXiv 2602.02710v3)
- [2026-yang-policyflow-normalizing-flow-ppo.pdf](2026-yang-policyflow-normalizing-flow-ppo.pdf)
  - PolicyFlow: PPO for continuous normalizing flows with an interpolation-path ratio approximation
- [2026-zhang-goldenstart-q-guided-flow-priors.pdf](2026-zhang-goldenstart-q-guided-flow-priors.pdf)
  - GoldenStart: Q-guided noise priors and entropy control for distilled flow policies
- [2026-zhou-qgf-test-time-flow-guidance.pdf](2026-zhou-qgf-test-time-flow-guidance.pdf)
  - QGF: critic-gradient guidance of behaviour-cloned flow policies at test time
- [2026-zou-latent-thought-flow-reasoning.pdf](2026-zou-latent-thought-flow-reasoning.pdf)
  - Latent Thought Flow: GFlowNet-style objective for latent LLM reasoning, with reparameterised answer loss

## Computer Vision

- [2020-chen-dynamic-relu.pdf](2020-chen-dynamic-relu.pdf)
  - Dynamic ReLU (DY-ReLU): input-adaptive piecewise linear activation; lifts MobileNetV2 ImageNet top-1 from 72.0% to 76.2% with ~5% extra FLOPs
- [2026-azimidokht-jeffnet-jepa-pv-fault-classification.pdf](2026-azimidokht-jeffnet-jepa-pv-fault-classification.pdf)
  - JEFFNet (arXiv 2607.09205v1): fuses a JEPA-pretrained ViT with EfficientNetV2-S features for thermal-IR solar PV fault classification; PVF-10 10-class 94.33% acc / 93.21 F1, ISM 12-class 83.88% acc / 72.60 F1, 108.6M params vs 205.91M for GEPFNet
- [2026-lowe-bootleg-hidden-layer-self-distillation.pdf](2026-lowe-bootleg-hidden-layer-self-distillation.pdf)
  - Bootleg (arXiv 2603.15553v2): I-JEPA-style masked prediction of z-scored, concatenated EMA-teacher outputs from blocks {1,4,8,12} instead of the last layer only; +10% over I-JEPA on frozen-probe IN-1k and less sensitivity to EMA decay
- [2026-wang-vit5-vision-transformers.pdf](2026-wang-vit5-vision-transformers.pdf)
  - ViT-5: next-gen Vision Transformer modernizing ViT with RoPE, RMSNorm, QK-Norm, LayerScale, and register tokens

## Generative Modeling

- [2022-lipman-flow-matching-generative-modeling.pdf](2022-lipman-flow-matching-generative-modeling.pdf)
  - Flow Matching (FM): simulation-free CNF training by regressing onto fixed conditional vector fields, with Optimal Transport probability paths (Meta AI/FAIR)
- [2025-qin-defog-discrete-flow-matching-graphs.pdf](2025-qin-defog-discrete-flow-matching-graphs.pdf)
  - DeFoG (arXiv 2410.04263v3, ICML 2025): discrete flow matching for graphs with training decoupled from sampling (CTMC rate matrices, stochasticity, target guidance, time distortion); matches diffusion quality with 5-10% of the steps
- [2025-zeng-local-contrastive-flow-low-noise.pdf](2025-zeng-local-contrastive-flow-low-noise.pdf)
  - Local Contrastive Flow (arXiv 2509.20952, ICLR 2026): velocity-target conditioning diverges like 1/t near clean data and degrades flow-matching representations late in training; replaces regression with InfoNCE below T_min
- [2026-baade-generative-representation-latent-tokenization.pdf](2026-baade-generative-representation-latent-tokenization.pdf)
  - RePR: regresses masked-view embedding dot products onto timestep-weighted PMI estimated from a MAR diffusion model's conditional denoising gain; resists feature suppression and shows tokenizer-encoder scaling laws for pixel diffusion (arXiv 2610.20533)
- [2026-bytedance-seedance2-video-generation.pdf](2026-bytedance-seedance2-video-generation.pdf)
  - Seedance 2.0: native multi-modal audio-video generation model accepting text/image/audio/video inputs at 480p–720p, 4–15s clips
- [2026-chefer-self-flow-dual-timestep-flow-matching.pdf](2026-chefer-self-flow-dual-timestep-flow-matching.pdf)
  - Self-Flow (arXiv 2603.06507): per-token dual-timestep noise plus EMA-teacher cosine self-distillation inside flow matching; beats REPA without an external encoder (ImageNet FID 5.70 vs 5.89; T2I 3.61 vs 3.92)
- [2026-fu-repi-representation-injection-dit.pdf](2026-fu-repi-representation-injection-dit.pdf)
  - REPI (arXiv 2609.35292): temporarily replaces a DiT layer's K/V with projected frozen-encoder K/V, then internalizes them with an MSE loss; beats REPA (SiT-XL 100K FID 14.5 vs 19.4) and stacks with it
- [2026-gagneux-flow-matching-weighting-parameterization.pdf](2026-gagneux-flow-matching-weighting-parameterization.pdf)
  - Training Flow Matching (arXiv 2603.06454): unified denoising view of loss weights and x/v/eps parameterisations; (1-t)^-2 weights win on FID; large-patch ViTs, MLPs and low data favour x-prediction
- [2026-li-diffusion-representation-invariant-contamination.pdf](2026-li-diffusion-representation-invariant-contamination.pdf)
  - Invariant Contamination Ratio (arXiv 2606.09718): Fisher invariant-vs-residual metric that tracks linear-probe accuracy across noise levels; intermediate semantic noise window; U-shaped ICR flags memorisation in low-data training
- [2026-luo-v-prediction-patch-pca-pixel-flow.pdf](2026-luo-v-prediction-patch-pca-pixel-flow.pdf)
  - What kills v-prediction? (arXiv 2611.12852): patch-PCA shows v-prediction fails when the backbone must carry high-dimensional noisy input; x-prediction bypasses it; RiT raw-input decoder restores v (ImageNet FID 1.79)

## Transformer Architectures & Attention

- [2023-gu-mamba-selective-state-spaces.pdf](2023-gu-mamba-selective-state-spaces.pdf)
  - Mamba: linear-time sequence modeling with selective state spaces, outperforming Transformers on language, audio, and genomics
- [2024-dao-gu-mamba2-state-space-duality.pdf](2024-dao-gu-mamba2-state-space-duality.pdf)
  - Mamba-2: unifying SSMs and attention via structured state space duality for 2-8x faster sequence modeling
- [2025-gopalakrishnan-pope-polar-positional-embedding.pdf](2025-gopalakrishnan-pope-polar-positional-embedding.pdf)
  - PoPE: polar-coordinate positional embeddings decoupling "what" (magnitude=content) from "where" (phase=position), fixing RoPE's content/position entanglement (ICML 2026)
- [2025-hu-hyper-set-hyperspherical-transformers.pdf](2025-hu-hyper-set-hyperspherical-transformers.pdf)
  - Hyper-SET: deriving Transformers top-down from hyperspherical maximum likelihood estimation via Hopfield-style energy minimization
- [2025-hwang-hnet-dynamic-chunking.pdf](2025-hwang-hnet-dynamic-chunking.pdf)
  - H-Net: dynamic chunking learns content-dependent hierarchical segmentation end-to-end, replacing the tokenizer in byte-level language models (recursive, multi-stage)
- [2025-kimi-linear-delta-attention.pdf](2025-kimi-linear-delta-attention.pdf)
  - Kimi Linear: hybrid linear attention with Delta Attention (KDA) achieving up to 6x decoding speedup
- [2025-teoh-nextlat-compact-world-models.pdf](2025-teoh-nextlat-compact-world-models.pdf)
  - NextLat: next-latent prediction objective that trains transformers toward compact belief-state world models and enables variable-length self-speculative decoding
- [2026-chen-keel-post-layernorm.pdf](2026-chen-keel-post-layernorm.pdf)
  - KEEL: revives Post-LayerNorm with Highway-style residual gating; trains stably past 1000 layers and outperforms Pre-LN
- [2026-deepseek-engram-conditional-memory.pdf](2026-deepseek-engram-conditional-memory.pdf)
  - Engram: conditional memory module providing a new sparsity axis for LLMs via scalable N-gram lookup
- [2026-deepseek-manifold-hyperconnections.pdf](2026-deepseek-manifold-hyperconnections.pdf)
  - Manifold-constrained hyper-connections (mHC) to stabilize and scale residual connection paradigms
- [2026-kimi-attention-residuals.pdf](2026-kimi-attention-residuals.pdf)
  - Attention Residuals (AttnRes): learned attention over prior layers replacing fixed residual connections

## Large Language Models

- [2024-hao-coconut-continuous-latent-reasoning.pdf](2024-hao-coconut-continuous-latent-reasoning.pdf)
  - Coconut: chain of continuous thought — feed last hidden state back as next embedding for latent BFS-style reasoning beyond language CoT
- [2024-setlur-process-advantage-verifiers-llm.pdf](2024-setlur-process-advantage-verifiers-llm.pdf)
  - Process Advantage Verifiers (PAVs): step-level rewards measuring progress under prover policies; >8% higher accuracy, 1.5–5× compute efficiency, and 5–6× sample efficiency over ORMs
- [2025-deepseek-v3.2-sparse-attention.pdf](2025-deepseek-v3.2-sparse-attention.pdf)
  - DeepSeek-V3.2: sparse attention, scalable RL, and agentic task synthesis for frontier-level reasoning
- [2025-kimi-k2-open-agentic-intelligence.pdf](2025-kimi-k2-open-agentic-intelligence.pdf)
  - Kimi K2: 1T-parameter MoE LLM with MuonClip optimizer, state-of-the-art agentic capabilities
- [2025-nvidia-nemotron3-efficient-open-intelligence.pdf](2025-nvidia-nemotron3-efficient-open-intelligence.pdf)
  - Nemotron 3 family (Nano/Super/Ultra): efficient MoE hybrid Mamba-Transformer models for agentic AI
- [2025-nvidia-nemotron3-nano-technical-report.pdf](2025-nvidia-nemotron3-nano-technical-report.pdf)
  - Nemotron 3 Nano 30B-A3B: efficient MoE hybrid with 3.3x faster inference than comparable models
- [2025-yue-vapo-value-augmented-ppo.pdf](2025-yue-vapo-value-augmented-ppo.pdf)
  - VAPO (ByteDance Seed): value-model-based PPO for long-CoT reasoning with value pretraining, decoupled/length-adaptive GAE, clip-higher, token-level loss, positive-example NLL; 60.4 AIME24 on Qwen2.5-32B, beating DAPO by 10
- [2026-boukhari-predict-reconstruct-jepa-mlm.pdf](2026-boukhari-predict-reconstruct-jepa-mlm.pdf)
  - Predict and Reconstruct (arXiv 2606.05173v1): small BERT-style encoder pretrained with EMA-teacher JEPA cosine loss on block-masked spans plus MLM, mixed by a learnable sigmoid weight; more uniform embeddings and less lexical information, but linear-probe GLUE accuracy matches MLM-only
- [2026-chen-langflow-embedding-flow-language-model.pdf](2026-chen-langflow-embedding-flow-language-model.pdf)
  - LangFlow (arXiv 2604.11748): flow matching on normalised token embeddings with a CE (Bregman) readout, learned Gumbel log-NSR schedule and p=0.25 stop-gradient self-conditioning; rivals discrete DLMs (OWT Gen. PPL 36.5)
- [2026-dinh-jepa-paradox-language.pdf](2026-dinh-jepa-paradox-language.pdf)
  - The JEPA Paradox in Language (arXiv 2607.23531v1): deterministic squared-error latent prediction of masked text regresses to a centroid of plausible completions; standalone T-JEPA (BERT-Large, EMA teacher) saturates MI, loses effective rank, and transfers at chance level, so text JEPA needs a distributional anchor
- [2026-hu-elf-embedded-language-flows.pdf](2026-hu-elf-embedded-language-flows.pdf)
  - ELF (arXiv 2605.10938): x-prediction rectified flow over frozen T5 encoder embeddings, with the same network decoding to tokens via CE at the last step; self-conditioning and CFG; x-prediction stable at 1024-d where v and eps fail
- [2026-huang-semantic-tube-prediction-jepa.pdf](2026-huang-semantic-tube-prediction-jepa.pdf)
  - Semantic Tube Prediction (arXiv 2602.22617v1): single-pass JEPA-style regularizer 1 - cos(h_t - h_r, h_r - h_s) on random hidden-state triples with identity predictor; with multi-epoch fine-tuning, Llama-3.2-1B matches full-data NTP accuracy using 1/16 of NL-RX-SYNTH
- [2026-kimi-k3-open-frontier-intelligence.pdf](2026-kimi-k3-open-frontier-intelligence.pdf)
  - Kimi K3: 2.8T-parameter native multimodal MoE (104B active) with KDA, AttnRes, Stable LatentMoE, 1M context, and multi-effort agentic RL; open weights
- [2026-kong-dihal-diffusion-hidden-state-interface.pdf](2026-kong-dihal-diffusion-hidden-state-interface.pdf)
  - DiHAL (arXiv 2605.14368): picks the LM hidden layer for continuous diffusion with three geometry proxies (compactness, stiffness, effective rank) and replaces the prefix with a diffusion bridge; token-embedding diffusion is the worst interface
- [2026-liu-jepa-reasoner-latent-reasoning.pdf](2026-liu-jepa-reasoner-latent-reasoning.pdf)
  - JEPA-Reasoner: decouples latent-space reasoning from token generation via a JEPA reasoner plus Talker; 0.9B model gets +149.5% 8-shot GSM8K vs coupled Transformer
- [2026-luo-hidden-chain-of-thought-frontier-models.pdf](2026-luo-hidden-chain-of-thought-frontier-models.pdf)
  - Capable yet Parsimonious: forced-tool protocol externalizes reasoning traces from closed frontier models; GPT-6 Astra writes the shortest, least compressible, telegraphic traces, which transfer poorly to weaker readers
- [2026-meyoyan-token-layer-selective-probes.pdf](2026-meyoyan-token-layer-selective-probes.pdf)
  - A BERTology View of LLM Orchestrations (ACL 2026): lightweight probes on the serving LLM's token x layer hidden states classify (safety, sentiment) in the same forward pass; two-stage aggregator (within-layer token summary, then cross-layer) via pooling, a 100K-parameter scoring-attention gate, or a downcast MHA probe; beats logit-only reuse, near-serving latency, generalizes across Llama-3.2-3B, GPT-OSS-20B, Qwen3-30B-A3B
- [2026-nam-dllm-jepa-masked-diffusion-lm.pdf](2026-nam-dllm-jepa-masked-diffusion-lm.pdf)
  - DLLM-JEPA (arXiv 2606.00091v1, ICML 2026): two views of one input at mask rates 0.2/0.7; pooled context view through a k-layer predictor regresses an EMA teacher's pooled target-view embedding (cosine) alongside diffusion CE; 3-seed gains of +1.8 to +3.0 pp on LLaDA-8B, and asymmetric views plus the predictor are both necessary
- [2026-panfilov-stealing-reasoning-traces-llm-apis.pdf](2026-panfilov-stealing-reasoning-traces-llm-apis.pdf)
  - Stealing Reasoning Traces from Proprietary LLM APIs: replaying encrypted reasoning blocks across sessions and sibling models to recover hidden chain-of-thought in plaintext
- [2026-sengupta-jepa-audit-llm-fine-tuning.pdf](2026-sengupta-jepa-audit-llm-fine-tuning.pdf)
  - Representation Without Reward (arXiv 2605.15394v1): 22 JEPA-style auxiliaries (STP, BYOL/EMA, SIGReg, Fisher-metric, decoder-visible KL) on Llama-3.2-1B regex fine-tuning; they change hidden-state geometry but no exact-match gain survives correction; gradient cosine between auxiliary and CE as a diagnostic
- [2026-yoo-fixed-point-flows-self-conditioned-flm.pdf](2026-yoo-fixed-point-flows-self-conditioned-flm.pdf)
  - Fixed-point Flows (arXiv 2607.00714): self-conditioning in flow language models is a contractive fixed-point iteration (more iterations lower gen. PPL); distilled into self-conditioning-free and one-step flow maps (FMLM* 1-step gPPL 114)
- [2026-yu-introspective-diffusion-language-models.pdf](2026-yu-introspective-diffusion-language-models.pdf)
  - I-DLM: diffusion language modeling with introspective consistency and strided decoding that verifies prior tokens while generating new tokens in parallel
- [2026-zhang-text-embedding-diffusibility-distillation.pdf](2026-zhang-text-embedding-diffusibility-distillation.pdf)
  - Text-embedding diffusibility (arXiv 2610.01016): stronger encoders (T5Gemma-2) diffuse better, but over-discriminative embeddings strand samples between valid words; soft-label distillation fixes generation (Gen. PPL 17.8) at a cost to SST-2 probes
- [2026-zhou-lepo-latent-reasoning.pdf](2026-zhou-lepo-latent-reasoning.pdf)
  - LEPO: RL on continuous latent reasoning via Gumbel-Softmax stochasticity, restoring trajectory-level exploration for latent CoT

## LLM Text Attribution & Fingerprinting

- [2025-la-cava-multilingual-authorship-attribution-mgt.pdf](2025-la-cava-multilingual-authorship-attribution-mgt.pdf)
  - Multilingual authorship attribution of machine-generated text (ACL 2026): human vs 7 LLM generators across 18 languages; cross-lingual transfer of monolingual AA methods
- [2026-kempton-simpsons-paradox-likelihood-mgt-detection.pdf](2026-kempton-simpsons-paradox-likelihood-mgt-detection.pdf)
  - Log-Likelihood, Simpson's Paradox, and the Detection of Machine-Generated Text (arXiv 2605.06294v1): token-score signal varies across detector hidden space, so naive averaging destroys it; learned local calibration aggregates log-likelihood ratios, lifting Fast-DetectGPT and a new locally-calibrated DMAP detector
- [2026-kikteva-reasoning-graphs-llm-authorship-attribution.pdf](2026-kikteva-reasoning-graphs-llm-authorship-attribution.pdf)
  - Reasoning graphs for LLM authorship attribution: argument-mining graphs + GNN, more robust than Longformer to paraphrase/backtranslation and unseen model versions
- [2026-ko-atlas-robust-model-authorship-attribution.pdf](2026-ko-atlas-robust-model-authorship-attribution.pdf)
  - ATLAS: model authorship attribution via source-conditioned likelihood with clipped token-level evidence; MAABench with family/version shifts, distillation-teacher recovery
- [2026-kulatilleke-t5-csboost-llm-fingerprinting.pdf](2026-kulatilleke-t5-csboost-llm-fingerprinting.pdf)
  - T5-CSBoost: T5-Sentinel source attribution plus auxiliary triplet loss on decoder embeddings for perturbation-robust LLM fingerprinting
- [2026-kulumba-authorship-signal-encoder-layers.pdf](2026-kulumba-authorship-signal-encoder-layers.pdf)
  - Where Does Authorship Signal Emerge in Encoder-Based Language Models? (arXiv 2605.19908v2): probing and causal intervention show stylistic features are equally available in all encoders, but mean pooling consolidates authorship signal by early-mid layers while late interaction defers it; explained via scorer gradient structure
- [2026-kulumba-halvest-contrastive-late-interaction.pdf](2026-kulumba-halvest-contrastive-late-interaction.pdf)
  - HALvest-Contrastive (EMNLP 2026): topic-controlled scholarly-prose authorship benchmark (same-author passages from distinct papers in a field, different-author negatives from the same field) where a strong lexical baseline collapses; released 17B-token multilingual HALvest corpus; token- and patch-level late interaction instead of single-vector scoring raises Recall@20 three- to fivefold
- [2026-li-meld-ai-text-detector.pdf](2026-li-meld-ai-text-detector.pdf)
  - MELD (arXiv 2605.06903v2): Ettin-1B encoder projecting tokens into a 48-d style space with 8 human anchors and per-family centers; clipped per-token margins, top-25% quantile pooling, class-balanced per-family BCE; first on RAID among open-source detectors and 92% seven-way family attribution
- [2026-modarres-multi-resolution-llm-fingerprinting.pdf](2026-modarres-multi-resolution-llm-fingerprinting.pdf)
  - Every Model Leaves a Trace: multi-resolution LLM text fingerprinting from families down to distilled and LoRA variants, across behavioral/stylometric/lexical/semantic signals
- [2026-shetty-ghostwritebench-trace-llm-attribution.pdf](2026-shetty-ghostwritebench-trace-llm-attribution.pdf)
  - GhostWriteBench + TRACE (EMNLP 2026): long-form LLM ghostwriter attribution; lightweight fingerprint from token-rank transition patterns under a small LM
- [2026-zhu-sparse-lexical-authorship-attribution.pdf](2026-zhu-sparse-lexical-authorship-attribution.pdf)
  - Learned Sparse Lexical Representations for Large-scale Authorship Attribution (Findings of EMNLP 2026): SPLADE-style vocabulary-size sparse embeddings beat dense ones in single- and cross-genre retrieval; SparCol sparse late-interaction reranker helps only single-genre due to lexical-matching bias; fused Triton kernels cut peak memory 5-11x; lexicon (token-cluster) variants and interpretability analysis

## Information Retrieval

- [2025-gunther-late-chunking.pdf](2025-gunther-late-chunking.pdf)
  - Late Chunking (arXiv 2409.04701v3): context-aware section embeddings by pooling token states after long-context encoding; includes long-document windows and task-dependent limitations
- [2025-macavaney-constbert-multi-vector-retrieval.pdf](2025-macavaney-constbert-multi-vector-retrieval.pdf)
  - ConstBERT (arXiv 2504.01818v1): learned fixed-count document vectors reduce ColBERT storage; passage retrieval and reranking experiments
- [2026-yu-multi-prefix-embedding.pdf](2026-yu-multi-prefix-embedding.pdf)
  - MPE (arXiv 2606.23642v1): trained causal EOS-prefix vectors preserve earlier context; English long-document benchmarks, with explicit deployment and comparison limitations
- [2026-zhou-document-chunking-evaluation.pdf](2026-zhou-document-chunking-evaluation.pdf)
  - Beyond Chunk-Then-Embed (arXiv 2602.16974v1): controlled comparison of segmentation and contextual embedding; best choices differ between corpus retrieval and finding passages within documents

## Time Series & Forecasting

- [2019-wu-noe-variational-markov-processes.pdf](2019-wu-noe-variational-markov-processes.pdf)
  - VAMP: singular-function variational models of stochastic dynamics, time-lagged CCA, and VAMP-E cross-validation for operator approximation
- [2024-wang-timexer-exogenous-forecasting.pdf](2024-wang-timexer-exogenous-forecasting.pdf)
  - TimeXer: transformer incorporating exogenous variables via cross-attention (NeurIPS 2024)
- [2025-sun-eiformer-spatiotemporal-forecasting.pdf](2025-sun-eiformer-spatiotemporal-forecasting.pdf)
  - EiFormer: inverted transformer for scalable spatial-temporal forecasting with O(N) complexity

## Finance & Portfolio Management

- [2022-niu-metatrader-portfolio-rl.pdf](2022-niu-metatrader-portfolio-rl.pdf)
  - MetaTrader: two-stage RL integrating diverse expert policies via meta-policy for portfolio optimization (CIKM 2022)
- [2022-yang-dirichlet-portfolio-rl.pdf](2022-yang-dirichlet-portfolio-rl.pdf)
  - Off-policy RL with Dirichlet distribution for generating multiple risk-adjusted portfolios
- [2025-liu-dynamic-hedging-50etf-ppo.pdf](2025-liu-dynamic-hedging-50etf-ppo.pdf)
  - Dynamic hedging of 50ETF options using PPO with curriculum learning

## Multi-Agent Communication

- [2023-carmeli-emergent-quantized-communication.pdf](2023-carmeli-emergent-quantized-communication.pdf)
  - Quantization-based framework for discrete communication in multi-agent systems (AAAI 2023)

## Pathfinding

- [2014-harabor-fast-optimal-pathfinding-thesis.pdf](2014-harabor-fast-optimal-pathfinding-thesis.pdf)
  - PhD thesis on fast and optimal pathfinding algorithms (ANU, 2014)
- [2023-carlson-weighted-jps-pathfinding.pdf](2023-carlson-weighted-jps-pathfinding.pdf)
  - Weighted Jump Point Search (JPSW) for optimal pathfinding on weighted grid maps
  - A* iteration

## Blockchain

- [2014-wood-ethereum-yellow-paper.pdf](2014-wood-ethereum-yellow-paper.pdf)
  - Ethereum yellow paper: a decentralized generalised transaction ledger with smart contracts
  - A cryptobro was nagging me to read this

## Signal Processing

- [0000-smith-dsp-ch18-fft-convolution.pdf](0000-smith-dsp-ch18-fft-convolution.pdf)
  - DSP textbook chapter on FFT convolution and the overlap-add method
- [2020-zhang-adaptive-kalman-noise-covariances.pdf](2020-zhang-adaptive-kalman-noise-covariances.pdf)
  - Zhang et al. (IEEE Access 2020, NASA author manuscript PMC8638515) study when Kalman filter innovations identify process and measurement noise covariances and how to estimate the gain.

## Machine Learning (General)

- [1992-sutton-idbd-delta-bar-delta.pdf](1992-sutton-idbd-delta-bar-delta.pdf)
  - Sutton (AAAI 1992) introduces Incremental Delta-Bar-Delta (IDBD), which adapts a separate learning rate for each input of a linear predictor.
- [2015-ghashami-frequent-directions.pdf](2015-ghashami-frequent-directions.pdf)
  - Ghashami, Liberty, Phillips and Woodruff (arXiv 1501.01711v2) bound how much covariance a deterministic low-rank sketch discards in terms of the residual beyond a smaller rank.
- [2018-baydin-hypergradient-descent.pdf](2018-baydin-hypergradient-descent.pdf)
  - Baydin et al. (ICLR 2018) update the learning rate online using the derivative of the current loss with respect to the previous optimizer step’s learning rate.
- [2018-tripuraneni-averaging-manifolds.pdf](2018-tripuraneni-averaging-manifolds.pdf)
  - Tripuraneni et al. (COLT 2018) analyze averaging on Riemannian manifolds and give a local acceleration result for streaming PCA.
- [2019-burkov-hundred-page-machine-learning.pdf](2019-burkov-hundred-page-machine-learning.pdf)
  - Concise introductory book covering core machine learning concepts
- [2019-henriksen-adaoja.pdf](2019-henriksen-adaoja.pdf)
  - Henriksen and Ward (2019, arXiv 1905.12115v2) use accumulated squared update norms to adapt each column of a streaming PCA estimate.
- [2021-abbe-staircase-property.pdf](2021-abbe-staircase-property.pdf)
  - Abbe et al. (NeurIPS 2021, arXiv 2108.10573v2) show how chains of Fourier coefficients let regular neural networks learn Boolean functions by layerwise stochastic coordinate descent.
- [2022-abbe-merged-staircase-property.pdf](2022-abbe-merged-staircase-property.pdf)
  - Abbe, Boix-Adserà and Misiakiewicz (COLT 2022, PMLR 178) study when two-layer networks trained by SGD can learn sparse Boolean functions with sample size linear in the input dimension.
- [2022-lecun-path-autonomous-machine-intelligence.pdf](2022-lecun-path-autonomous-machine-intelligence.pdf)
  - LeCun's position paper on autonomous machine intelligence: JEPA, world models, hierarchical planning, intrinsic motivation
- [2022-smets-mathematics-neural-networks.pdf](2022-smets-mathematics-neural-networks.pdf)
  - Lecture notes on the mathematics of neural networks (Smets, 2022; arXiv 2024)
- [2023-abbe-sgd-leap-complexity.pdf](2023-abbe-sgd-leap-complexity.pdf)
  - Abbe, Boix-Adserà and Misiakiewicz (COLT 2023, PMLR 195) relate leap complexity to the time SGD takes to learn successive groups of relevant coordinates in a class of Gaussian targets.
- [2023-kumar-markovian-pca.pdf](2023-kumar-markovian-pca.pdf)
  - Kumar and Sarkar (NeurIPS 2023) bound leading-direction error for Oja updates on a stationary reversible Markov chain.
- [2023-osband-epistemic-neural-networks.pdf](2023-osband-epistemic-neural-networks.pdf)
  - Epistemic Neural Networks (NeurIPS 2023; arXiv 2107.08924v8): introduces the ENN interface for joint predictions and the epinet (additive stop-gradient MLP + frozen prior net indexed by z), beating 100-particle ensembles on Neural Testbed, CIFAR, and ImageNet at <2x single-net cost
- [2025-li-generative-classifiers-avoid-shortcuts.pdf](2025-li-generative-classifiers-avoid-shortcuts.pdf)
  - Generative Classifiers Avoid Shortcut Solutions (arXiv 2512.25034): class-conditional diffusion (images) and class-token AR LMs (text) classify via Bayes rule; better worst-group accuracy on 5 shift benchmarks, but text ID accuracy 79.8 vs 90.6
- [2025-martinez-gost-enn-dct-activations.pdf](2025-martinez-gost-enn-dct-activations.pdf)
  - Expressive Neural Networks: per-neuron trainable odd DCT activations, compact classification and image regression, and coefficient pruning (arXiv 2511.03531v1)
- [2026-buzaglo-online-pca.pdf](2026-buzaglo-online-pca.pdf)
  - Buzaglo et al. (2026, arXiv 2612.21107v1) prove regret bounds for online PCA with linear memory using a single random initial step size against oblivious sequences.
- [2026-hoover-cram-classical-energies-reasoning.pdf](2026-hoover-cram-classical-energies-reasoning.pdf)
  - CRAM: learned Hopfield-Tank pairwise energy over cell values, trained by pseudolikelihood without BPTT; Gibbs search with an energy stopping threshold solves Sudoku-Extreme and Maze-Unique 1,000x faster than looped models (arXiv 2611.17309v1)
- [2026-li-diffpt-diffusion-classifier-pretraining.pdf](2026-li-diffpt-diffusion-classifier-pretraining.pdf)
  - DiffPT (arXiv 2610.23289): unconditional DDPM eps-pretraining of a classifier backbone as a U-Net encoder, then fine-tuning; large low-data gains on medical and time-series data, none at full-data CIFAR
- [2026-ofer-proteinjepa-latent-prediction.pdf](2026-ofer-proteinjepa-latent-prediction.pdf)
  - ProteinJEPA (arXiv 2605.07554v2): MLM plus cosine prediction, at masked positions, of an EMA teacher's half-depth hidden states on the unmasked input (SwiGLU predictor, VISReg); beats compute-matched MLM continuation on 78/114 comparisons, with gains concentrated on continued pretraining; JEPA-only training collapses
- [2026-peng-activation-bias-rethinking.pdf](2026-peng-activation-bias-rethinking.pdf)
  - Nonzero post-activation mean as "activation bias": fixed and adaptive per-sample across-neuron shifts, sharper landscape and overshoot in controlled models, late-stage gains in ViT/DiT/GPT-2 (arXiv 2610.14500)
- [2026-potter-temporal-predictive-coding.pdf](2026-potter-temporal-predictive-coding.pdf)
  - Temporal Predictive Coding with exact RTRL influence tracking for long-range recurrent learning; BPTT equivalence under explicit assumptions and RG-LRU experiments (arXiv v2)

## Mass Spectrometry & Molecular Generation

- [2025-asher-lsm-ms2-spectrum-foundation-model.pdf](2025-asher-lsm-ms2-spectrum-foundation-model.pdf)
  - Matterworks LSM-MS2: proprietary MS/MS transformer embedding; library search vs DreaMS/cosine on MassSpecGym, in-house isomers, SRM 1950 dilution series
- [2025-bohde-diffms-mass-spectra.pdf](2025-bohde-diffms-mass-spectra.pdf)
  - Formula-constrained graph diffusion for spectrum-conditioned molecular generation; decoder fingerprint pretraining and benchmark ablations (arXiv v2)
- [2025-de-jonge-bin-or-not-spectrum-representations.pdf](2025-de-jonge-bin-or-not-spectrum-representations.pdf)
  - Binned MLP vs peak-set Set Transformer vs peak-graph GAT (m/z-difference edges) for QED regression from MS/MS
- [2025-martin-gif-llm-fragmentation-peak-labeled-spectra.pdf](2025-martin-gif-llm-fragmentation-peak-labeled-spectra.pdf)
  - GIF: prompting/fine-tuning general LLMs (GPT-4o) to generate SELFIES fragments and 1-10 intensities for MS/MS simulation; MassSpecGym QA-sim dataset
- [2025-xie-csu-ms2-contrastive-retrieval-supporting-info.pdf](2025-xie-csu-ms2-contrastive-retrieval-supporting-info.pdf)
  - CSU-MS2 (Anal. Chem. 2025) Supporting Information: CLIP-style peak-transformer/GIN retrieval with ESA pooling, CFM-ID + ICEBERG simulated pretraining, same-formula isomer batches, per-CE models (main text paywalled)
- [2026-acikalin-aime-neuro-symbolic-ms-annotation.pdf](2026-acikalin-aime-neuro-symbolic-ms-annotation.pdf)
  - AIMe/DeepMS2Reasoner: neuro-symbolic Markov fragmentation DAG (Graphormer action/halting probabilities) for MS/MS prediction, plus an 800M-spectrum predicted PubChem library (MS2KOSMOS) searched by fragment-formula index
- [2026-acikalin-gems-isomer-graph-search.pdf](2026-acikalin-gems-isomer-graph-search.pdf)
  - GEMS: learned formula- and valence-preserving 2-switch edit search over isomer graphs from PubChem starts, fingerprint-likelihood and consensus ranking (arXiv v1)
- [2026-anonymous-anchora-retrieval-guided-aems-completion.pdf](2026-anonymous-anchora-retrieval-guided-aems-completion.pdf)
  - Anchora: retrieval-guided anchor-extended scaffold completion with SAFE diffusion and ICEBERG refinement (ICLR 2027 submission, OpenReview g4n0Jwuo0x)
- [2026-anonymous-esdm-efficient-spectrum-diffusion.pdf](2026-anonymous-esdm-efficient-spectrum-diffusion.pdf)
  - ESDM: accelerated spectrum-conditioned graph diffusion sampling for MS/MS de novo generation (ICLR 2027 submission, OpenReview tAarud9irD)
- [2026-anonymous-iona-ms-foundation-model-scaling.pdf](2026-anonymous-iona-ms-foundation-model-scaling.pdf)
  - Iona (ICLR 2027 submission): relative-mass-only spectrum encoder, masked-intensity pretraining on 100M peptide consensus spectra, 25-400M scaling law; small-molecule library search and MassSpecGym retrieval
- [2026-anonymous-mars-reflective-tree-search-ms.pdf](2026-anonymous-mars-reflective-tree-search-ms.pdf)
  - MARS: LLM reflective Monte Carlo tree search for structure elucidation from mass spectra (ICLR 2027 submission, OpenReview uOylNvSv5W)
- [2026-anonymous-mass-asm-spectraforge-massproof.pdf](2026-anonymous-mass-asm-spectraforge-massproof.pdf)
  - Mass-ASM / SpectraForge / MassProof: state-machine molecular assembly decoding with a fragment mass-balance reranker (ICLR 2027 submission, OpenReview VMsOOEwJe4)
- [2026-anonymous-sour-synthetic-data-structure-elucidation.pdf](2026-anonymous-sour-synthetic-data-structure-elucidation.pdf)
  - SOUR: query-targeted synthetic spectra and transductive pseudo-label encoder adaptation with an error-calibrated SAFE decoder (ICLR 2027 submission, OpenReview kNv8oDYazu)
- [2026-anonymous-uncertfp-evidential-fingerprint-prediction.pdf](2026-anonymous-uncertfp-evidential-fingerprint-prediction.pdf)
  - UncertFP: evidential (per-bit Beta) fusion of fragment, neutral-loss and peak-difference views for MS/MS fingerprint prediction with uncertainty-weighted candidate ranking (ICLR 2027 submission, anonymous)
- [2026-bohde-frigid-mass-spectra.pdf](2026-bohde-frigid-mass-spectra.pdf)
  - SAFE sequence diffusion with scaled fingerprint pretraining and forward-fragmentation-guided inference refinement; v3 retracts the test-informed v2 MassSpecGym MIST encoder (arXiv v3)
- [2026-che-marlin-formula-free-denovo.pdf](2026-che-marlin-formula-free-denovo.pdf)
  - MARLIN: formula-free de novo elucidation with mass-shell-constrained block diffusion (arXiv v2)
- [2026-dejonge-ms2deepscore2-cross-ionization-similarity.pdf](2026-dejonge-ms2deepscore2-cross-ionization-similarity.pdf)
  - MS2DeepScore 2.0 (Nat Commun 2026): Siamese binned-spectrum MLP predicting Tanimoto within and across ionization modes; metadata inputs, balanced pair sampling, embedding-quality evaluator
- [2026-gupta-spectraverse-msms-library-curation-supplement.pdf](2026-gupta-spectraverse-msms-library-curation-supplement.pdf)
  - Supplementary information for the Spectraverse MS/MS library curation paper
- [2026-gupta-spectraverse-msms-library-curation.pdf](2026-gupta-spectraverse-msms-library-curation.pdf)
  - Spectraverse: curated, harmonized public MS/MS library (488k spectra, 44k molecules, 21 sources)
- [2026-harnik-denims-ms-molecule-alignment.pdf](2026-harnik-denims-ms-molecule-alignment.pdf)
  - DeniMS: contrastive spectrum-molecule alignment guiding graph diffusion for de novo structure prediction (ChemRxiv v1)
- [2026-jurgens-selective-prediction-ms-structure-retrieval.pdf](2026-jurgens-selective-prediction-ms-structure-retrieval.pdf)
  - Selective prediction and risk control for MS/MS fingerprint retrieval on MassSpecGym
- [2026-khoo-nearest-neighbour-fingerprint-baselines.pdf](2026-khoo-nearest-neighbour-fingerprint-baselines.pdf)
  - Nearest-neighbour baselines for MS/MS fingerprint prediction under different inference-time assumptions (arXiv v1)
- [2026-krettler-enveda-180-timstof-msms-ion-mobility-library-supplement.pdf](2026-krettler-enveda-180-timstof-msms-ion-mobility-library-supplement.pdf)
  - Supplementary information for the Enveda-180 timsTOF MS/MS library paper
- [2026-krettler-enveda-180-timstof-msms-ion-mobility-library.pdf](2026-krettler-enveda-180-timstof-msms-ion-mobility-library.pdf)
  - Enveda-180: open timsTOF PASEF MS/MS (20/40/60 eV, both polarities) with CCS and RT for 184k Enamine drug-like compounds
- [2026-krzakala-msalign-molecule-spectra-alignment.pdf](2026-krzakala-msalign-molecule-spectra-alignment.pdf)
  - MSAlign (NeurIPS 2026): frozen DreaMS + MolDeBERTa aligned with candidate-set InfoNCE, plus late fusion of 7 scorers, for MS/MS molecule retrieval; split-shift analysis
- [2026-lai-fera-ms-formula-ce-aware-msms-prediction.pdf](2026-lai-fera-ms-formula-ce-aware-msms-prediction.pdf)
  - FERA-MS: FraGNNet-style depth-3 fragment-DAG MS/MS predictor with H-shift and neutral-loss ion channels, multi-level CE conditioning, learned local m/z rendering and LightGBM reranking (NIST20 QTOF)
- [2026-liu-massspecgym-in-the-wild.pdf](2026-liu-massspecgym-in-the-wild.pdf)
  - MassSpecGym in the Wild: audit of evaluation pitfalls and corrected leaderboards rebuilt on a leak-free MIST encoder (arXiv v2)
- [2026-ma-ms-cher-cost-aware-evidence-routing-retrieval.pdf](2026-ma-ms-cher-cost-aware-evidence-routing-retrieval.pdf)
  - MS-CHER (ICLR 2027 withdrawn): two-stage MS/MS molecule retrieval; DreaMS+JEPA-graph retriever reranked by peak-region optimal transport and 2-cleavage fragment matching, with cost-aware routers
- [2026-musielinski-separability-alignability-spectrum-retrieval.pdf](2026-musielinski-separability-alignability-spectrum-retrieval.pdf)
  - Audit of frozen spectrum-molecule alignment on MassSpecGym; separability vs alignability, the spectrum-blind decoy-prior control, and GLACIER/FraGNNet simulated-spectrum pretraining
- [2026-nilsson-dion-fragmentation-invariance-ssl.pdf](2026-nilsson-dion-fragmentation-invariance-ssl.pdf)
  - dIon: DINO-style self-distillation for peptide MS/MS with precursor-conditioned mixture views and precursor-withheld partial views; de novo peptide sequencing transfer
- [2026-oga-critical-mass-structure-disjoint-splits.pdf](2026-oga-critical-mass-structure-disjoint-splits.pdf)
  - Critical Mass: MCES structure-disjoint splits percolate as libraries grow, biasing held-out sets toward heavier molecules (arXiv v1)
- [2026-posligua-qm-fragmentation-ei-ms-prediction.pdf](2026-posligua-qm-fragmentation-ei-ms-prediction.pdf)
  - QM (DFT BDE) fragmentation pipeline for EI-MS spectrum prediction; AI4X 2026 abstract
- [2026-rakhshaninejad-conformal-prediction-ms-retrieval-supplement.pdf](2026-rakhshaninejad-conformal-prediction-ms-retrieval-supplement.pdf)
  - Supplementary information for the conformal MS/MS retrieval paper
- [2026-rakhshaninejad-conformal-prediction-ms-retrieval.pdf](2026-rakhshaninejad-conformal-prediction-ms-retrieval.pdf)
  - Conformal prediction sets for candidate-based MS/MS molecular retrieval
- [2026-shah-llms-specialist-tools-msms.pdf](2026-shah-llms-specialist-tools-msms.pdf)
  - LLMs depend on specialist de novo tools for out-of-distribution MS/MS structural elucidation (arXiv v1)
- [2026-tsai-ms2metgan-adversarial-decoys-retrieval.pdf](2026-tsai-ms2metgan-adversarial-decoys-retrieval.pdf)
  - MS2MetGAN: latent autoencoder pair plus GAN-generated decoy latents for MS/MS metabolite database search; third-party re-test of 8 tools on CASMI/GNPS/MoNA with isomer decoys
- [2026-wang-llm-chain-of-thought-mass-spectra.pdf](2026-wang-llm-chain-of-thought-mass-spectra.pdf)
  - Zero-shot chain-of-thought LLM benchmark for structure elucidation from MS/MS (arXiv v1)
- [2026-yoo-contrastive-domain-generalization-cross-instrument-ms.pdf](2026-yoo-contrastive-domain-generalization-cross-instrument-ms.pdf)
  - Contrastive alignment of a Fourier-feature peak transformer to LoRA-ChemBERTa on MassBank (InChIKey-14 split); claims cross-instrument generalization but never tests instruments
- [2026-zhao-activems-feedback-conditioned-candidate-verification.pdf](2026-zhao-activems-feedback-conditioned-candidate-verification.pdf)
  - ActiveMS: picks which candidates to verify next by propagating lab similarity feedback through forward-model predicted-spectrum similarity between candidates (GP and attention planners); SpectraVerse/NIST benchmark
- [2026-zhao-ms-gpt-posterior-querying.pdf](2026-zhao-ms-gpt-posterior-querying.pdf)
  - MS-GPT: spectrum-induced posterior querying of a SAFE molecule-language model; v2 reruns on leak-free encoders (arXiv v2)
- [2026-zhong-flexms-msms-prediction-benchmark.pdf](2026-zhong-flexms-msms-prediction-benchmark.pdf)
  - FlexMS: public-data benchmark for binned MS/MS prediction, crossing 11 molecule embedders with MassFormer/NEIMS/3DMolMS heads, plus CASMI 2016/2022 retrieval

## Mathematics & Probability

- [2000-bertsekas-tsitsiklis-introduction-probability.pdf](2000-bertsekas-tsitsiklis-introduction-probability.pdf)
  - MIT 6.041/6.431 lecture notes introducing probability theory by Bertsekas and Tsitsiklis

## Web & Social Media

- [2025-steel-tiktok-complete-slice.pdf](2025-steel-tiktok-complete-slice.pdf)
  - Reverse-engineering TikTok unique video IDs to collect >99% of posts in a time slice; estimates 117M posts/day

## Law & Policy

- [2018-miller-legal-fate-ad-blocking.pdf](2018-miller-legal-fate-ad-blocking.pdf)
  - Legal analysis of internet ad-blocking under comparative and computer law

## Biology

- [0000-birks-osmotic-stress-adaptive-radiation-p-fluorescens.pdf](0000-birks-osmotic-stress-adaptive-radiation-p-fluorescens.pdf)
  - Effects of osmotic stress on adaptive radiation and wspF mutations in *Pseudomonas fluorescens*
- [2008-spruston-pyramidal-neurons-dendrites.pdf](2008-spruston-pyramidal-neurons-dendrites.pdf)
  - Review of pyramidal-neuron dendritic structure and synaptic integration mechanisms (Nature Reviews Neuroscience)
- [2009-herculano-houzel-human-brain-in-numbers.pdf](2009-herculano-houzel-human-brain-in-numbers.pdf)
  - Counts ~86B neurons and shows that the human brain's cellular composition follows primate scaling rules, with the cortex containing ~19% of its neurons
- [2015-attardo-hippocampal-spine-impermanence.pdf](2015-attardo-hippocampal-spine-impermanence.pdf)
  - Live CA1 imaging: hippocampal dendritic spines have ~1–2 week mean lifetimes and near-full connectivity turnover in weeks
- [2018-pfeiffer-hippocampal-spine-turnover.pdf](2018-pfeiffer-hippocampal-spine-turnover.pdf)
  - Super-resolution 2P-STED in vivo: ~40% hippocampal spine turnover in 4 days, size-dependent (eLife)
