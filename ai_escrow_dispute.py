# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *
import json


class AIEscrowDispute(gl.Contract):
    """
    AI-Powered Freelance Escrow & Dispute Resolution Intelligent Contract.
    Holds agreement terms, deliverable proof, and uses decentralized AI consensus
    to fairly resolve disputes between a client and a freelancer.
    """

    client: str
    freelancer: str
    task_description: str
    deliverable_url: str
    status: str  # "OPEN", "SUBMITTED", "DISPUTED", "RELEASED", "REFUNDED"
    resolution_reason: str

    def __init__(self, client: str, freelancer: str, task_description: str):
        self.client = client
        self.freelancer = freelancer
        self.task_description = task_description
        self.deliverable_url = ""
        self.status = "OPEN"
        self.resolution_reason = ""

    @gl.public.write
    def submit_deliverable(self, deliverable_url: str) -> None:
        if self.status != "OPEN":
            raise Exception("Escrow is not open for submission.")
        self.deliverable_url = deliverable_url
        self.status = "SUBMITTED"

    @gl.public.write
    def approve_release(self) -> None:
        if self.status not in ("SUBMITTED", "DISPUTED"):
            raise Exception("No deliverable submitted to approve.")
        self.status = "RELEASED"
        self.resolution_reason = "Approved directly by client."

    @gl.public.write
    def raise_dispute(self, client_claim: str, freelancer_claim: str) -> None:
        if self.status != "SUBMITTED":
            raise Exception("Dispute can only be raised after deliverable submission.")

        self.status = "DISPUTED"

        prompt = f"""
        You are an impartial AI arbitrator for a decentralized freelance escrow.
        Evaluate the agreement and both parties' claims fairly.

        Agreed Task: {self.task_description}
        Submitted Deliverable: {self.deliverable_url}
        Client Claim: {client_claim}
        Freelancer Claim: {freelancer_claim}

        Decide whether funds should be "RELEASED" (to freelancer) or "REFUNDED" (to client).
        Respond ONLY with valid JSON in this exact format:
        {{"decision": "RELEASED" or "REFUNDED", "reason": "short clear explanation"}}
        """

        def nondet():
            raw = gl.nondet.exec_prompt(prompt)
            cleaned = raw.replace("```json", "").replace("```", "").strip()
            data = json.loads(cleaned)
            decision = data.get("decision", "REFUNDED").upper()
            if decision not in ("RELEASED", "REFUNDED"):
                decision = "REFUNDED"
            return json.dumps({"decision": decision, "reason": str(data.get("reason", ""))})

        consensus_raw = gl.eq_principle.strict_eq(nondet)
        result = json.loads(consensus_raw)
        self.status = result["decision"]
        self.resolution_reason = result["reason"]

    @gl.public.view
    def get_escrow_state(self) -> dict:
        return {
            "client": self.client,
            "freelancer": self.freelancer,
            "task_description": self.task_description,
            "deliverable_url": self.deliverable_url,
            "status": self.status,
            "resolution_reason": self.resolution_reason,
        }
