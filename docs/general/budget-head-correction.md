# Wrong budget head after sanction — what to do

Situation: the wrong budget head (account head) was chosen at sanction, and many transactions (commits, payments) already exist.

## The supported way: Acc Head to Head Fund Transfer (H2H)
Raise an **Acc Head to Head Fund Transfer** on the project: transfer from the wrong head to the correct one.
- Approval chain (`h2h_workflow`): applicant submits → Pending Staff Approval (staff, RnD) → Pending HoS Approval → Pending Dean Approval → Approved.
- It goes through its own approval workflow. When approved it is published to the Accounts Portal ledger on the `fund-head-transfer-events` topic. If publishing fails, the comment on the document says so and **Retry** sends it again.
- Only what the **source head has left after commitments** can move. The balance is read live from the Accounts ledger (the head's latest `commitableBalance`); if the ledger cannot be read the transfer is refused. An amount above that balance is rejected.
- The **receiving head must have an approved sanction** on the project and can never end up holding more than it was sanctioned (sanctioned − received − transferred in + transferred out − pending transfers in). Otherwise the transfer is rejected with the maximum it can receive.
- Source and destination must differ and the amount must be above zero.
- Overhead projects have a single head, so there is nothing to transfer.

## What it does not do
- It does **not** re-tag transactions already booked. Commits and payments already made under the wrong head stay on that head; only the **remaining balance** moves.
- Moving already-spent money to the right head needs the **Accounts team** (Accounts Portal ledger); the portal here cannot rewrite those transactions.
- A submitted/approved sanction is not edited in place, and a new Direct Purchase is not the correction route.

## Steps
1. Open Acc Head to Head Fund Transfer and pick the project.
2. Source = wrong head, destination = correct head, amount = at most the wrong head's remaining balance and within what the correct head can still receive.
3. Add the justification and supporting document, submit, and follow the approvals.
4. For amounts already spent under the wrong head, ask Accounts to correct those entries.
