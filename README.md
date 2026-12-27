# 🛡️ AgentGuard (Early Prototype)

![Python](https://shields.io)
![Dependencies](https://shields.io)
![Status](https://shields.io)

A lightweight Python layer that validates simulated AI agent requests against human-approved task boundaries. It enforces strict guardrails by:
* 🚫 **Blocking** unapproved tools and out-of-scope data.
* ✋ **Pausing** for human approval before executing high-risk actions.
* 🔒 **Persisting refusals** so a rejected request stays blocked across all agents within the same task.

> **⚠️ Disclaimer:** This is a research prototype created for a fellowship proposal. It is **not** production-ready security software.

---

## 📄 Documents
* [Project Proposal](./path-to-proposal) *(Update link)*
* [Prototype Appendix](./path-to-appendix) *(Update link)*

---

## 🚀 Quick Start

**Requirements:** Python 3.8 or newer (uses only the Python standard library—no external packages needed).

Run the test suite or the interactive demo from your terminal:

```bash
# Run all 25 evaluation test cases
python test_cases.py

# Run the demonstration script
python demo.py
