<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg" />
  <img alt="Peerapat T. / AI Engineer" src="assets/header-dark.svg" width="100%" />
</picture>

<p align="left">
  <a href="https://www.linkedin.com/in/peerapat-tocode/"><img src="assets/icon-linkedin.svg" width="28" height="28" alt="LinkedIn" /></a>&nbsp;
  <a href="https://github.com/p1tap?tab=repositories"><img src="assets/icon-github.svg" width="28" height="28" alt="Repositories" /></a>
</p>

I build multi-agent systems and eval-gated AI infrastructure: cross-machine orchestration, automated promotion gates, resilient inference, and production full-stack automation.

<!-- Uncomment once 5+ merged PRs across multiple repos:
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/oss-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/oss-light.svg" />
  <img alt="Open Source Contributions" src="assets/oss-dark.svg" width="100%" />
</picture>
-->

<!-- OSS_PRS:START -->
## Open Source &nbsp;<a href="https://github.com/pulls?q=is%3Apr+author%3Ap1tap+is%3Amerged+-user%3Ap1tap"><img src="assets/oss-total-merged.svg" height="20" align="absmiddle" alt="total merged PRs" /></a>

- [**`stablyai/orca`**](https://github.com/stablyai/orca) <img src="assets/stars-stablyai-orca.svg" height="18" align="absmiddle" alt="stars" /> <a href="https://github.com/stablyai/orca/pulls?q=is%3Apr+author%3Ap1tap+is%3Amerged"><img src="assets/merged-stablyai-orca.svg" height="18" align="absmiddle" alt="merged PRs" /></a>
  - [`#57032`](https://github.com/stablyai/orca/pull/57032) fix(antigravity): clear stale agy ACP auth state when chats switch back to Google
  - [`#56980`](https://github.com/stablyai/orca/pull/56980) fix(bots): deliver cross-machine peer replies to the group member turn that asked
<!-- OSS_PRS:END -->

## Projects

| Project | What it does | Stack |
| --- | --- | --- |
| [**LLM Gateway Platform**](https://github.com/p1tap/vbot-model-gateway) | Multi-provider k3s LLM gateway with failover, circuit breaking & eval-gated deploys. | `k3s` `Argo CD` `Terraform` `Redis` |
| [**RAG Evaluation Platform**](https://github.com/p1tap/vbot-rag-eval) | Eval-gated RAG pipeline with golden sets, multi-judge scoring & CI gates. | `Python` `RAG` `LLM-as-Judge` |
| [**Backbone Fine-Tuning**](https://github.com/p1tap/backbone-case-study) | Eval-gated LLM fine-tuning & behavioral regression release pipeline. | `PyTorch` `QLoRA` `vLLM` |
| [**GearFlow AI**](https://github.com/p1tap/toolshare-aws) | Serverless AWS marketplace with Bedrock RAG, Step Functions & Stripe. | `TypeScript` `React` `AWS Bedrock` |
| [**Vbot**](https://github.com/NU8B/Vbot) | Local multimodal AI character runtime (LLM, TTS/STT, avatar) for consumer GPUs. | `Python` `LLM` `TTS/STT` |
| [**Agent Selection Engine**](https://github.com/NU8B/agent_select_nono) | Hybrid vector + lexical routing engine with custom embeddings. | `Embeddings` `Vector Search` |

## Stack

| Area | Tools |
| --- | --- |
| **AI & Agents** | `TypeScript` `Python` `Multi-Agent Orchestration` `Tool Calling` `Evals` `PyTorch` `QLoRA/PEFT` `vLLM` `RAG` `Amazon Bedrock` |
| **Infra & Delivery** | `Docker` `Kubernetes (k3s)` `Argo CD` `Terraform` `GitHub Actions` `Prometheus` `Grafana` `k6` |
| **Full-stack & Data** | `React` `Next.js` `Node.js` `PostgreSQL` `SQLite` `MongoDB` `DynamoDB` `Redis` |
| **Cloud** | `Alibaba Cloud` `AWS (Lambda, API Gateway, Cognito, S3, Step Functions, Bedrock)` `Stripe` |
