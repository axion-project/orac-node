# ORAC-Node

**Modular Flow Orchestration Engine**  
Built for structured, fault-tolerant pipelines in synchronous and asynchronous environments.

---

## 🚀 Overview

`orac-node` is a lightweight, pluggable execution engine designed to model control flow as connected **Nodes**.  
It supports:

- ✅ Sync & Async flows
- 🔁 Retry logic with fallback
- 🔀 Conditional transitions
- ⚙️ Batch & parallel execution
- 📊 Flow introspection with `.describe()`
- ⏱️ Async timeout support
- 🧩 Composable graph API via `>>` and `- "action" >> node`

Inspired by tactical systems thinking, built for real-world ops.

---

## 🔧 Installation

```bash
git clone https://github.com/aedininsight/orac-node.git
cd orac-node
pip install -e .

