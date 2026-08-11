# Reading List Index

Papers and books organized by topic. Naming convention: `YYYY-author-short-topic.pdf` (`0000` for undated items).

## Reinforcement Learning & Game AI

- [2019-deepmind-alphastar-starcraft.pdf](2019-deepmind-alphastar-starcraft.pdf)
  - DeepMind's AlphaStar achieves Grandmaster level in StarCraft II via multi-agent RL
- [2019-openai-five-dota2.pdf](2019-openai-five-dota2.pdf)
  - OpenAI Five defeats Dota 2 world champions using large-scale self-play RL
- [2020-gleave-adversarial-policies-deep-rl.pdf](2020-gleave-adversarial-policies-deep-rl.pdf)
  - Adversarial policies that attack deep RL agents via natural observations in multi-agent environments (ICLR 2020)
- [2024-farebrother-stop-regressing-value-functions.pdf](2024-farebrother-stop-regressing-value-functions.pdf)
  - Stop Regressing: trains value functions as categorical classification with HL-Gauss, improving robustness to noisy and non-stationary RL targets
- [2024-hafner-dreamerv3-world-models.pdf](2024-hafner-dreamerv3-world-models.pdf)
  - DreamerV3: general world-model RL agent mastering 150+ tasks including Minecraft diamond collection
- [2025-farebrother-temporal-difference-flows.pdf](2025-farebrother-temporal-difference-flows.pdf)
  - Temporal Difference Flows (TD-Flow): long-horizon Geometric Horizon Models via Bellman equation on probability paths and flow matching (Meta FAIR)
- [2025-hafner-dreamer4-scalable-world-models.pdf](2025-hafner-dreamer4-scalable-world-models.pdf)
  - Dreamer4: scalable world models, first to obtain Minecraft diamonds purely from offline data
- [2025-kobayashi-emergent-temporal-abstractions-hrl.pdf](2025-kobayashi-emergent-temporal-abstractions-hrl.pdf)
  - Hierarchical RL via "internal RL": reinforcing latent controllers in the residual stream of pretrained autoregressive models
- [2025-shaik-distributional-gae-policy-gradients.pdf](2025-shaik-distributional-gae-policy-gradients.pdf)
  - Distributional GAE: Wasserstein-like directional metric for low-variance advantage estimation in distributional policy gradients
- [2026-gou-experience-distillation-agents.pdf](2026-gou-experience-distillation-agents.pdf)
  - Experience Distillation: consolidates ICL gains from agent trial-and-error into weights without further environment interaction; retains ≥64.8% of ICL gains with 9.6× fewer samples than RL
- [2026-maes-leworldmodel-jepa-world-models.pdf](2026-maes-leworldmodel-jepa-world-models.pdf)
  - LeWorldModel: stable end-to-end JEPA world model from pixels with Gaussian latent regularization for control and physical surprise detection

## Computer Vision

- [2020-chen-dynamic-relu.pdf](2020-chen-dynamic-relu.pdf)
  - Dynamic ReLU (DY-ReLU): input-adaptive piecewise linear activation; lifts MobileNetV2 ImageNet top-1 from 72.0% to 76.2% with ~5% extra FLOPs
- [2026-wang-vit5-vision-transformers.pdf](2026-wang-vit5-vision-transformers.pdf)
  - ViT-5: next-gen Vision Transformer modernizing ViT with RoPE, RMSNorm, QK-Norm, LayerScale, and register tokens

## Generative Modeling

- [2022-lipman-flow-matching-generative-modeling.pdf](2022-lipman-flow-matching-generative-modeling.pdf)
  - Flow Matching (FM): simulation-free CNF training by regressing onto fixed conditional vector fields, with Optimal Transport probability paths (Meta AI/FAIR)
- [2026-bytedance-seedance2-video-generation.pdf](2026-bytedance-seedance2-video-generation.pdf)
  - Seedance 2.0: native multi-modal audio-video generation model accepting text/image/audio/video inputs at 480p–720p, 4–15s clips

## Transformer Architectures & Attention

- [2023-gu-mamba-selective-state-spaces.pdf](2023-gu-mamba-selective-state-spaces.pdf)
  - Mamba: linear-time sequence modeling with selective state spaces, outperforming Transformers on language, audio, and genomics
- [2024-dao-gu-mamba2-state-space-duality.pdf](2024-dao-gu-mamba2-state-space-duality.pdf)
  - Mamba-2: unifying SSMs and attention via structured state space duality for 2-8x faster sequence modeling
- [2025-gopalakrishnan-pope-polar-positional-embedding.pdf](2025-gopalakrishnan-pope-polar-positional-embedding.pdf)
  - PoPE: polar-coordinate positional embeddings decoupling "what" (magnitude=content) from "where" (phase=position), fixing RoPE's content/position entanglement (ICML 2026)
- [2025-hu-hyper-set-hyperspherical-transformers.pdf](2025-hu-hyper-set-hyperspherical-transformers.pdf)
  - Hyper-SET: deriving Transformers top-down from hyperspherical maximum likelihood estimation via Hopfield-style energy minimization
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
- [2026-kimi-k3-open-frontier-intelligence.pdf](2026-kimi-k3-open-frontier-intelligence.pdf)
  - Kimi K3: 2.8T-parameter native multimodal MoE (104B active) with KDA, AttnRes, Stable LatentMoE, 1M context, and multi-effort agentic RL; open weights
- [2026-yu-introspective-diffusion-language-models.pdf](2026-yu-introspective-diffusion-language-models.pdf)
  - I-DLM: diffusion language modeling with introspective consistency and strided decoding that verifies prior tokens while generating new tokens in parallel
- [2026-zhou-lepo-latent-reasoning.pdf](2026-zhou-lepo-latent-reasoning.pdf)
  - LEPO: RL on continuous latent reasoning via Gumbel-Softmax stochasticity, restoring trajectory-level exploration for latent CoT

## Time Series & Forecasting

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

## Machine Learning (General)

- [2019-burkov-hundred-page-machine-learning.pdf](2019-burkov-hundred-page-machine-learning.pdf)
  - Concise introductory book covering core machine learning concepts
- [2022-lecun-path-autonomous-machine-intelligence.pdf](2022-lecun-path-autonomous-machine-intelligence.pdf)
  - LeCun's position paper on autonomous machine intelligence: JEPA, world models, hierarchical planning, intrinsic motivation
- [2022-smets-mathematics-neural-networks.pdf](2022-smets-mathematics-neural-networks.pdf)
  - Lecture notes on the mathematics of neural networks (Smets, 2022; arXiv 2024)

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
