# ⚡ NetSage AI — Enterprise Cisco Network Intelligence & Diagnostic Platform

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B.svg)](https://streamlit.io)
[![Tests](https://img.shields.io/badge/Tests-14%20Passed%20(100%25)-success.svg)](file:///tests)
[![Cisco](https://img.shields.io/badge/Cisco-Packet%20Tracer%20%7C%20IOS%20%7C%20NX--OS-049fd9.svg)](https://cisco.com)
[![HITL](https://img.shields.io/badge/HITL-Mandatory%20Human%20Review-green.svg)](#human-in-the-loop-hitl-governance)

> **NetSage AI** is a mature, 5-year-level **Network Intelligence and AI Troubleshooting Platform** designed for Cisco enterprise networks and Packet Tracer lab problem diagnosis. NetSage AI combines **deterministic Python rule verification**, **AI multi-hypothesis root cause analysis**, **line-by-line CLI evidence parsing**, and **mandatory Human-in-the-Loop (HITL) audit logging**.

---

## 📑 Table of Contents
1. [Core Architectural Principles](#-core-architectural-principles)
2. [Platform Architecture & System Topology](#-platform-architecture--system-topology)
3. [The 12 Interactive Modules](#-the-12-interactive-modules)
4. [Mathematical Diagnostic Confidence Methodology](#-mathematical-diagnostic-confidence-methodology)
5. [Deterministic Rule Engine (26 Rules)](#-deterministic-rule-engine-26-rules)
6. [Responsible AI, Safety Guardrails & Correction History](#-responsible-ai-safety-guardrails--correction-history)
7. [Benchmark Incident Dataset (52 Cases)](#-benchmark-incident-dataset-52-cases)
8. [Installation & Quickstart Guide](#-installation--quickstart-guide)
9. [Automated Test Suite](#-automated-test-suite)

---

## 🏛️ Core Architectural Principles

- **Never say "Fixed" without supporting CLI evidence.** NetSage AI requires deterministic state comparison before verifying any remediation.
- **Fact vs Inference Separation.** Every piece of Cisco CLI telemetry is classified into verified operational facts vs AI diagnostic deductions.
- **Deterministic Source of Truth.** If an LLM suggests a configuration change that contradicts deterministic RFC/Cisco IOS rules, the system flags a discrepancy and blocks unverified deployment.
- **Hybrid AI Engine with Zero-API-Key Offline Mode.** Operates seamlessly with OpenAI (GPT-4o), Google Gemini 1.5, or local **DEMO AI MODE** using heuristic RAG and decision trees.

---

## 📐 Platform Architecture & System Topology

```mermaid
flowchart TD
    A[Cisco CLI Telemetry / Packet Tracer Output] --> B[Cisco CLI Parser & Evidence Vault]
    B --> C[Evidence Completeness Index]
    B --> D[Deterministic Rule Engine - 26 Python Rules]
    B --> E[Hybrid AI Diagnostic Engine - Cloud LLM / Demo RAG]
    
    D --> F[Conflict & Discrepancy Detector]
    E --> F
    
    C --> G[Mathematical Confidence Scorer]
    D --> G
    E --> G
    
    G --> H[Multi-Hypothesis RCA & Next-Best-Action]
    H --> I[Human Review & Decision Sign-Off]
    I -->|ACCEPT / EDIT / REJECT| J[Persistent Audit Trail - data/audit_log.csv]
    J --> K[Remediation Verification & Diff Engine]
```

---

## 🖥️ The 12 Interactive Modules

| # | Module Name | Description & Capabilities |
|---|---|---|
| **01** | **🌐 NOC Command Center** | Executive dashboard with Diagnostic Health Score (86%), Active Alarms, Enterprise Topology Status, and Priority Triage Queue. |
| **02** | **🔬 Diagnostic Workbench** | Full pipeline: Ingestion, Line-by-Line Fact Extraction, Deterministic Rule Evaluation, Multi-Hypothesis Candidate Causes, Next-Best-Action Decision Trees, Remediation Fixes, and HITL Sign-off. |
| **03** | **⚙️ Deterministic Rule Lab** | Complete catalog of 26 deterministic Python networking rules with an interactive live sandbox to test arbitrary CLI snippets. |
| **04** | **📚 Case Intelligence Browser** | Multi-faceted search and filter engine for all 52 benchmark cases across 12 networking domains with detailed topology context. |
| **05** | **📑 Evidence Vault & Parser** | Deep inspection of Cisco show command outputs, isolating verified facts from inferences and mapping each to OSI Layers 1-7. |
| **06** | **📝 Structured Prompt Studio** | Interactive library of System Directives, Zero-Shot, Few-Shot, and Chain-of-Thought prompts with JSON schemas. |
| **07** | **🧑‍💼 Human Oversight & Audit** | Immutable record of all AI diagnoses, human engineer approvals/modifications, and CSV audit trail exporter. |
| **08** | **📈 Analytics & MTTR Hub** | Quantifiable business intelligence: Mean Time to Resolution reduction (45m -> 8.5m / 81.1%), domain fault breakdowns, and AI concurrence charts. |
| **09** | **🖥️ Live NOC Telemetry** | Simulated live ISR routers, Catalyst 3850/2960 switches, and Cisco 2504 WLC telemetry with ping and traceroute simulators. |
| **10** | **📖 Cisco Knowledge Base** | Authoritative reference playbooks for 12 domains (VLAN, Trunking, OSPF, ACL, NAT, DHCP, WLAN, FHRP, Subnetting, etc.). |
| **11** | **🛡️ Responsible AI & Guardrails** | Transparent catalog of documented AI errors/hallucinations (e.g. suggesting disabling STP) and guardrails applied to prevent recurrence. |
| **12** | **🎯 5-Step Live Demo Flow** | Guided walkthrough demonstrating the complete NetSage AI troubleshooting lifecycle in 5 interactive stages. |

---

## 🧮 Mathematical Diagnostic Confidence Methodology

NetSage AI computes diagnostic confidence using a multi-factor formula rather than arbitrary LLM output:

$$\text{Confidence Score} = (E \times 0.35) + (R \times 0.30) + (S \times 0.20) + (A \times 0.15)$$

- **$E$ (Evidence Completeness Index - 35%):** Ratio of expected baseline show commands present in evidence for that incident category.
- **$R$ (Deterministic Rule Agreement - 30%):** Concurrence between deterministic Python rules and observed anomalies.
- **$S$ (Known-Case Similarity - 20%):** Heuristic and embedding similarity against 52 verified Cisco benchmark cases.
- **$A$ (AI Model Consistency - 15%):** Semantic coherence and absence of hallucinated tokens in the AI output.

---

## 🛡️ Responsible AI & Safety Guardrails

1. **Mandatory Advisory Boundary:** NetSage AI never pushes configurations directly to hardware. All changes require human engineer sign-off.
2. **STP Safety Guardrail:** The system rejects any AI suggestion that recommends disabling Spanning Tree Protocol or core safety loops.
3. **ACL Directional & Type Enforcement:** Rules enforce standard vs extended ACL boundary checks (preventing inbound standard ACL host blackholes).

---

## ⚡ Quickstart Guide

### 1. Clone & Install Dependencies
```bash
git clone <repository_url>
cd "cisco project"
pip install -r requirements.txt
```

### 2. Configure Environment (Optional for Cloud LLMs)
```bash
cp .env.example .env
# Set OPENAI_API_KEY or GEMINI_API_KEY if desired.
# If no key is set, NetSage AI operates in DEMO AI MODE automatically.
```

### 3. Run the Platform
```bash
streamlit run app.py
```

---

## 🧪 Automated Test Suite

Run all 14 unit tests across deterministic rules, CLI parsers, confidence scoring, audit log persistence, and remediation diff verification:

```bash
python -m pytest -v
```

```
============================= 14 passed in 1.19s ==============================
```

---
*Built with ❤️ for Cisco Network Engineers, NOC Operators, and Enterprise Network Architects.*
