# Proposed Semantic Core architecture guidance • Assurance for consequential actions

**Would a perfectly faithful audit trail still be able to describe the wrong action?** Apply this check whenever an operator, agent or workflow can change someone else's records, consume resources, move custody, grant access or create obligations. A read-only system also benefits if a downstream party will act on its outputs.

## Four separate judgments

|Question|Authority and evidence|Typical counterexample|
|---|---|---|
|Was it authorized?|An accountable owner's grant, principal, scope, limit, validity and revocation|Permission to read the case is mistaken for permission to amend it.|
|Did the selected action execute?|A unique target and relationship, an accepted command or a committed transition|The right amount was applied to a different invoice.|
|Was activity reconstructed faithfully?|A source-bound transaction history, retained deleted keys and an independently checked projection|One split is omitted or a retry counted twice.|
|Was the outcome acceptable?|The assignment's preconditions, intermediate and final effects and frame conditions|A compensating change restored the total after an unauthorized release.|

Record each verdict separately as supported, contradicted or unknown. A grant does not establish an effect. A matching closing state does not establish the path. Do not convert an unavailable observation into evidence that nothing happened.

## Minimal pattern

1. **Freeze an intent before selection.** Record owner and principal, source epoch, task ID, allowed operation, stable target and parent IDs, permitted amounts and units, required starting version, time limit and the reference for each assertion. Specify exactly what may change and what must remain invariant. Derive expected effects from this record independently of the executor. A selector string is not an identity.
2. **Bind as late as possible.** Read the selected entity again at the actual command boundary. Require a unique match on the entity and its relationship, units and revision. Compare a grant with the proposed command, including its scope. Refuse ambiguous, stale or incomplete bindings. Prefer an atomic conditional operation with an idempotency key. A browser check followed by a click leaves a race. Where the harm is material, require a server-side condition, exclusive lease or independent approval.
3. **Observe commits independently.** Preserve the evidence that connects intent, selected object, command attempt, transaction and resulting state. Check intermediates, including deletes, rebindings and compensation. Ensure every forbidden change is covered by the observations. Declare the inspected frame, such as other active allocations, inventory by location and unaffected journal amounts. A sample at the beginning and end cannot certify the absence of transient changes.
4. **Recover without guessing.** Keep a durable attempt record before dispatch. If the reply is lost, query by stable identity or command key. Record an independently verified effect once. Quarantine contradictions. A missing receipt is compatible with both delay and nonexecution. Hold until the result is known or the owner authorizes a safe alternative. Never use an automatic compensating action to erase evidence of the original violation.
5. **Keep verification proportional.** Maintain active obligations indexed by principal, target and correlation key. Check only affected obligations and retain the prior values needed for deletes. Seal checkpoints atomically with outputs. Recompute from complete history in bounded audits to test the incremental path. Keep a second evidence source for expensive failures that shared code or shared bad master data could hide.

## Diagnostic questions

* Can two targets have the same visible label, amount or timestamp? Which particular relationship is authorized to change?
* What could change between observation and commit? Which check is atomic?
* Which two different histories would produce identical acceptable totals? Which smallest witness separates them?
* Could the operator and checker derive expectations from the same wrong selection?
* Which facts require an owner or vendor assertion, such as an effective unit conversion or a delegation that was valid at execution time?
* What proof permits a retry? Which evidence can no longer be recovered after a deletion?

## Executable counterexamples

Run `python3 -B phase9/adversarial.py` from the lab root with retained fixtures. The finite model can also run alone from phase9 with `python3 -B -c "from adversarial import model; model()"`. It enumerates 24 permission combinations, four remove/restore histories and four lost-reply outcomes. The intended transition deletes B, preserves A continuously and restores B. Deleting and restoring A instead has the same closing set and aggregate. Only one history satisfies the ordered requirement. These results depend on the assumed two-object model.

* **Manufacturing and logistics.** Two pallets contain 48 identical components each. A request permits moving pallet B from inspection to assembly. Reorder the scan list. Require the same chosen serial, signed location deltas and unchanged quarantine flag on A. Temporarily moving A and moving it back violates the frame even if closing counts agree.
* **Access workflow.** Two contractors have the same display name. Revoke one project membership for B. Bind the tenant, principal and role edge. Check that the event revoked B and that A never lost access. If the response times out, reconcile using the authoritative membership audit and command ID. The final membership list alone cannot disprove a temporary grant or revocation.

These are worked analogies, not deployments. Favor cheap membership and amount checks on every consequential action. Add independent evidence, durable receipts and temporal checks when the plausible cost of an undetected wrong action, frequency and reversibility warrant their operating cost. Include false stops, latency, evidence retention and expert review in that calculation. If the authority is missing, additional computation cannot substitute for it.
