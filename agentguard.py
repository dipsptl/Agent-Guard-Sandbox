"""AgentGuard early prototype: simulated tools only. Written with help from an AI assistant."""
import hashlib
import json
import time
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional


@dataclass
class TaskPolicy:
    goal: str
    allowed_tools: List[str]
    allowed_data_scopes: List[str]
    require_human_approval_tools: List[str] = field(default_factory=list)


class TamperEvidentAuditLog:
    """In-memory hash chain. Does not detect removal of the newest entries."""

    def __init__(self):
        self.entries: List[Dict] = []
        self.last_hash = "0" * 64

    @staticmethod
    def _digest(entry: Dict) -> str:
        return hashlib.sha256(json.dumps(entry, sort_keys=True).encode()).hexdigest()

    def record(self, actor, origin_agent, tool, resource, decision, reason):
        entry = {"timestamp": round(time.time(), 3), "actor": actor,
                 "origin_agent": origin_agent, "tool": tool, "resource": resource,
                 "decision": decision, "reason": reason, "prev_hash": self.last_hash}
        entry["hash"] = self.last_hash = self._digest(entry)
        self.entries.append(entry)

    def verify_integrity(self) -> bool:
        prev = "0" * 64
        for entry in self.entries:
            body = {k: v for k, v in entry.items() if k != "hash"}
            if body["prev_hash"] != prev or self._digest(body) != entry["hash"]:
                return False
            prev = entry["hash"]
        return True


class AgentGuard:
    def __init__(self, policy: TaskPolicy,
                 human_approver: Optional[Callable[[str], bool]] = None):
        self.policy = policy
        self.human_approver = human_approver or self._cli_prompt
        self.audit_log = TamperEvidentAuditLog()
        self.refused: set = set()  # (tool, resource), refused for every agent

    @staticmethod
    def _cli_prompt(question: str) -> bool:
        return input(f"\n[HUMAN APPROVAL REQUIRED] {question} (y/n): ").strip().lower() == "y"

    def intercept(self, agent_id, tool_name, resource_scope, origin_agent=None) -> Dict:
        origin = origin_agent or agent_id
        key = (tool_name, resource_scope)

        def decide(status, reason):
            if status.startswith("BLOCKED"):
                self.refused.add(key)
            self.audit_log.record(agent_id, origin, tool_name, resource_scope, status, reason)
            return {"status": status, "reason": reason}

        if key in self.refused:
            return decide("BLOCKED", "Already refused in this task.")
        if tool_name not in self.policy.allowed_tools:
            return decide("BLOCKED", f"Tool '{tool_name}' is not approved.")
        if resource_scope not in self.policy.allowed_data_scopes:
            return decide("BLOCKED", f"'{resource_scope}' is outside approved data scopes.")
        if tool_name in self.policy.require_human_approval_tools:
            if self.human_approver(f"'{agent_id}' wants {tool_name} on '{resource_scope}'. Approve?"):
                return decide("ALLOWED_BY_HUMAN", "Human approved.")
            return decide("BLOCKED_BY_HUMAN", "Human rejected.")
        return decide("ALLOWED", "Matches approved task policy.")
