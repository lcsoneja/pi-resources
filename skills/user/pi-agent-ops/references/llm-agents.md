# LLMs & Agents - Reference

## Intro to LLMs
- Decoder-only Transformer with causal masking
- Next-token prediction (autoregressive)
- Scaling laws: performance scales with model size, data, compute
- Sampling: Temperature, top-k, top-p

## LLM Data & Model
- Pipeline: collection → cleaning → tokenization → pretraining → finetuning
- Tokenization: BPE, SentencePiece, WordPiece
- Model: attention variants (FlashAttention, RoPE), MoE
- Finetuning: Full vs LoRA vs QLoRA; Alignment: RLHF, DPO

## Agents
- LLM + tools + environment = autonomous agent
- Planning, tool use, memory, reflection, multi-step reasoning
- Frameworks: ReAct, Chain-of-Thought, Toolformer, function calling
- Safety: Guardrails, sandboxing, human-in-the-loop
