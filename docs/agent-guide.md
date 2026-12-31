# Can we recover one business event?

Start with a decision someone would make from the event. A warehouse might release an order when goods arrive. If your rule fires when someone merely confirms a purchase, the warehouse will promise stock it doesn’t have.

Use these prompts with a coding agent in your own project. Replace the bracketed text. Start with a read-only assessment. Run experiments only on an authorized, disposable copy with fictional data and external side effects disabled.

## 1. Find the smallest useful trial

```text
I need [consumer] to know when [business event] happens in [system].
Use the documentation and examples I provide. What could look like
that event without actually being one? Suggest two competing rules
and the cheapest observation that would distinguish them. List any
access or setup we would need. Make no changes or live connections.
```

Ask for one worked example. Here’s how to adapt the [workshop](workshop.md) to a receiving system.

| Step | Evidence to collect | What the rule must explain |
|---|---|---|
| Order 20 parts | Saved order and line IDs | No goods have arrived. |
| Receive 12 | Receipt ID, completed lines and inventory before and after | One receipt for 12. Eight remain pending. |
| Receive the last 8 | Second receipt and its link to the order | Two receipts share an order line. |
| Replay the second transaction | Original transaction identity and emitted events | The consumer still counts 20. |

These are predictions to test. Record any discrepancy, including a browser action that saved the wrong product. A stock increase alone could also be a return. Keep a return as an unseen test if the system supports it.

## 2. Capture the evidence your system can provide

- **Application.** Replace the [browser workflow](../lab/drive.cjs) with an approved way to perform the actions. Save the intended identities and quantities separately. Check the actual documents after each step.
- **Database.** Establish a consistent starting state and collect committed changes in order. Record source identity, transaction boundaries and evidence of continuity. If you have only snapshots, state which intermediate actions could have disappeared.
- **Mapping.** Replace the [Odoo rules](../integration/semantics.py). Document how identifiers, units, direction and completion relate to the consumer’s event. Check a second source of evidence, such as a receiving report. Record when it depends on the same fields as the mapping.

The [architecture notes](architecture.md) describe the assumptions behind the examples. The lab starts from known fixtures. Importing an existing company or changing database engines needs a separate design.

## 3. Challenge the rule

```text
Using only the approved evidence, predict the events at each commit.
Show the rows and prior state needed for each prediction. Find a case
where all candidate rules could agree and still be wrong. Propose a
test for it. If two explanations remain indistinguishable, say which
evidence would separate them and withhold the disputed claim.
```

A useful output fits on one page. Record the event, scope, rule, supporting observations, strongest counterexample and unresolved question. See [the quantity experiment](../experiments/quantities.py) for a small mechanical search.

## 4. Check a revision or upgrade

```text
Freeze the current rule and its expected outputs. Replay all applicable
cases unchanged before repairing anything. Separate blocked tests,
incorrect events and missing evidence. After each revision, rerun the
old cases and flag any lost coverage. Freeze the revised predictions
before an independent evaluator opens the unseen cases.
```

Compare ordered business effects at each relevant commit. A matching closing balance can hide a temporary debt or a correction to the wrong payment. [Two identical payments](../research/reports/09.md) make a good test.

For a blind study, give fresh investigators only their designated evidence. Keep the answer key, held-out observations and earlier solutions with the coordinator. The [research method](method.md) explains what the published examples can reproduce.
