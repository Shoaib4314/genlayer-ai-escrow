# AI Escrow & Dispute Resolver (GenLayer Intelligent Contract)

A decentralized freelance escrow and AI-arbitrated dispute resolution **Intelligent Contract** built for **GenLayer**.

## Overview
Traditional smart-contract escrows cannot evaluate off-chain deliverables or resolve subjective disputes without centralized human moderators. `AIEscrowDispute` leverages GenLayer's `gl.nondet.exec_prompt` and `gl.eq_principle.strict_eq` to reach decentralized validator consensus on whether a freelancer's deliverable satisfies the agreed task.

## Contract Methods

### Constructor
`__init__(client: str, freelancer: str, task_description: str)`
- Initializes the escrow in `OPEN` state.

### Write Methods
- `submit_deliverable(deliverable_url: str)`: Freelancer submits proof of work, moving state to `SUBMITTED`.
- `approve_release()`: Client approves the work directly, moving state to `RELEASED`.
- `raise_dispute(client_claim: str, freelancer_claim: str)`: Triggers decentralized AI arbitration across GenLayer validators and settles the state to either `RELEASED` or `REFUNDED` with a consensus `resolution_reason`.

### View Methods
- `get_escrow_state() -> dict`: Returns the full escrow state, deliverable URL, and resolution reason.

## Deployment (GenLayer Studio / CLI)
1. Open **GenLayer Studio** (`studio.genlayer.com`) or use `genlayer deploy`.
2. Paste `ai_escrow_dispute.py`.
3. Deploy with constructor arguments, e.g.:
   - `client`: `"0xClientAddress"`
   - `freelancer`: `"0xFreelancerAddress"`
   - `task_description`: `"Build a landing page with responsive mobile layout"`
4. Call `submit_deliverable`, then test `raise_dispute` or `approve_release`, and inspect `get_escrow_state`.
