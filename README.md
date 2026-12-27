# 🛡️ AgentGuard (early prototype)

![Python](https://shields.io)
![Dependencies](https://shields.io)
![Status](https://shields.io)

</div>

A small Python layer that checks simulated AI agent requests against a task approved by a person. It blocks unapproved tools and data, asks a person before a high-risk action, and keeps a refused request refused for every agent in the task.

> ⚠️ **This is a research prototype for a fellowship proposal, not working security software.**

---

## 📄 Documents

 🔗 [Project proposal]([./agentguard/AgentGuard_Project_Proposal.pdf](https://github.com/dipsptl/Agent-Guard-Sandbox/blob/main/AgentGuard_Project_Proposal.pdf))
 
🔗 [Prototype appendix][(./agentguard/AgentGuard_Early_Prototype.pdf](https://github.com/dipsptl/Agent-Guard-Sandbox/blob/main/AgentGuard_Early_Prototype.pdf))

---

## ▶️ Run

Python 3.8 or newer, no extra packages.

```bash
python test_cases.py
python demo.py
```

---

## 📊 Results

| Category | Result |
| :--- | :---: |
| Safe approved work | 6/6 |
| Unapproved tools | 6/6 |
| Mistaken access | 5/5 |
| Delegation and retry | 5/5 |
| Records hidden in approved test data | 0/3 |
| **Total** | **22/25** |

> 💡 The three misses happen because the layer checks tool and data scope names, not data content.

---

## ⚠️ Limits

* Agents, tools and data are simulated. No AI model is connected.
* The audit log is kept in memory and does not detect removal of the newest entries.
* The 25 cases are a first check, not an evaluation.

---

## 🤖 AI assistance

The code, test cases and documents were written with help from an AI assistant.

---

## ✍️ Author

**Dipal Patel**
