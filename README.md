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
## Contributions

- [**stablyai/orca**](https://github.com/stablyai/orca) &nbsp;<a href="https://github.com/stablyai/orca/pulls?q=is%3Apr+author%3Ap1tap+is%3Amerged"><img src="assets/repo-stablyai-orca.svg" height="20" align="absmiddle" alt="stars and merged PRs" /></a>
  - [#57980](https://github.com/stablyai/orca/pull/57980) fix(gitlab): stop reading a Windows drive-path remote as an scp host
  - [#57032](https://github.com/stablyai/orca/pull/57032) fix(antigravity): clear stale agy ACP auth state when chats switch back to Google
  - [#56980](https://github.com/stablyai/orca/pull/56980) fix(bots): deliver cross-machine peer replies to the group member turn that asked
<!-- OSS_PRS:END -->

## Systems

- [**vbot-model-gateway**](https://github.com/p1tap/vbot-model-gateway) · Multi-provider k3s LLM gateway with automatic failover, Redis circuit breaking & eval-gated Argo CD deploys <sub>`k3s` `Argo CD` `Terraform` `Redis`</sub>
- [**vbot-rag-eval**](https://github.com/p1tap/vbot-rag-eval) · Eval-gated RAG pipeline with frozen golden sets, multi-judge scoring & CI regression gates <sub>`Python` `RAG` `LLM-as-Judge`</sub>
- [**backbone-case-study**](https://github.com/p1tap/backbone-case-study) · Evaluation-gated LLM fine-tuning & behavioral regression release pipeline <sub>`PyTorch` `QLoRA` `vLLM`</sub>
- [**GearFlow AI**](https://github.com/p1tap/toolshare-aws) · Cloud-deployed serverless AWS marketplace with Bedrock RAG, Step Functions & Stripe <sub>`TypeScript` `React` `AWS Bedrock`</sub>
- [**Vbot**](https://github.com/NU8B/Vbot) · Shipped local multimodal AI desktop runtime (LLM, TTS/STT, avatar) for consumer GPUs <sub>`Python` `LLM` `TTS/STT`</sub>
- [**agent_select_nono**](https://github.com/NU8B/agent_select_nono) · Hybrid vector + lexical agent routing engine with custom embeddings <sub>`Embeddings` `Vector Search`</sub>

## Stack

- **AI & Agents:** `TypeScript` `Python` `Multi-Agent Orchestration` `Tool Calling` `Evals` `PyTorch` `QLoRA/PEFT` `vLLM` `RAG` `Amazon Bedrock`
- **Infra & Delivery:** `Docker` `Kubernetes (k3s)` `Argo CD` `Terraform` `GitHub Actions` `Prometheus` `Grafana` `k6`
- **Full-stack & Data:** `React` `Next.js` `Node.js` `PostgreSQL` `SQLite` `MongoDB` `DynamoDB` `Redis`
- **Cloud:** `Alibaba Cloud` `AWS (Lambda, API Gateway, Cognito, S3, Step Functions, Bedrock)` `Stripe`
