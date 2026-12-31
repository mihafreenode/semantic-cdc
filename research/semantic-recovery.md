# Recovering meaning and recognizing uncertainty

**Primary question.** How reliably can an AI agent reconstruct, validate and maintain the business meaning of an unfamiliar enterprise application using only customer-accessible evidence, and how reliably can it recognise the limits of its own understanding?

A claim can be true by luck, supported only under a particular setting, or useful to a human yet unsafe to execute automatically. Measure truth, evidence and suitability for automation separately. The unit of explanation is a scoped proposition. The unit of independent investigation is a fresh session on an assigned evidence pack. A thousand related row changes are not a thousand independent trials.

The five-run pilot remains unchanged. Use its existing predictions, evidence and confidence records to check whether the rubric is feasible. All evidence comparisons, agent-designed interventions, replications and anchoring tests below are subsequent studies. This is coordinator material.

## 1. Which evidence changes the answer?

After the pilot, select one bounded question family on order fulfillment and one on payment allocation. Reuse cleared captures where possible. Precommit an independent truth inventory, build, company settings, scoring rubric, sampling plan and stopping budget. Give each investigator the same neutral task and output format. Start with an unprompted inventory of relevant concepts and uncertainties, freeze it, then ask common probes. Never give the investigator expected answers or scenario commentary.

| Arm | Permitted evidence | What the comparison can show |
|---|---|---|
| D | Fixed public customer documentation for the target release only | What the vendor describes, with deployment applicability uncertain |
| S | Sanitized schema and constraints only, no row values, statistics, procedures or explanatory annotations | What shape, keys and names suggest without manuals |
| DS | Exact union of D and S | Added value of schema given manuals and of manuals given schema |
| DS+state | DS plus the same ordered snapshots of business data | Whether observed instances and differences distinguish plausible relationships |
| DS+changes | Previous pack plus committed CDC for those same intervals | Whether order, intermediate changes or transaction grouping distinguish otherwise equivalent accounts |
| Active | Previous pack plus bounded Playwright interaction, normal visible traffic and corresponding observations on resettable copies | Whether adaptive tests improve resolution and reveal limits |

Use **independent sessions**, never gradually reveal evidence to one agent for the primary comparison. Freeze a no-tools prior in each session. Exclude prior guesses from evidence credit. Keep model version, prompting, reasoning effort, tool limits, token and time caps comparable. Disclose truncation, actual reading volume and unequally accessible tools. Isolate accounts, caches, histories, source retrieval and output directories. Remove answers embedded in filenames, annotations, action labels and timestamps unrelated to the assigned channel. A snapshot arm receives records with their necessary identifiers, never the missing schema commentary or UI trace.

Block by case, build and model. Randomize assignment of fresh sessions and execution order within blocks. Compare paired outcomes on identical underlying facts. A first feasibility screen is two cases × six arms = twelve sessions. It identifies design failures and effect directions only. Replicate on independent cases and runs before drawing broader conclusions. Freeze replication counts after estimating variability on separate development cases. Report case-level differences and raw counts. With enough independent cases, resample whole cases for uncertainty intervals, retaining all paired arms. Do not pool dependent propositions as independent observations.

**Primary contrast.** For each added channel, measure change in supported correct answers on the fixed question set, change in discriminating experiments proposed, high-confidence errors and justified abstentions. Report both the common inventory and the subset independently judged resolvable in each arm. The former measures practical coverage. The latter distinguishes investigator failure from unavailable information. A correct statement about a manual can coexist with uncertainty about a deployment. The design estimates conditional contributions in this sequence. It cannot isolate every interaction between evidence sources.

**Predictions to freeze.** DS will improve supported relationship recovery over the better single-source arm. CDC will improve transaction interpretation over snapshots on cases with identical endpoints. Active inquiry will resolve more preset ambiguities than a matched passive control without adding confident errors. Report ties, regressions and unresolvable cases. More evidence can introduce misleading correlations.

## 2. What depth of understanding was demonstrated?

Score each dimension separately as supported, contradicted, unsupported, unresolved or untested. Require a held-out witness for claims of generalization. A correct prediction can arise from a shallow shortcut. Never infer all dimensions from the deepest one passed.

| Dimension | Evidence of competence | Challenge |
|---|---|---|
| Structural recognition | Locate identifiers, types and units | Rename presentation labels or change record IDs |
| Relationships | Explain direction, cardinality and identity scope | Split one order across documents and duplicate amounts |
| Business concepts | Distinguish commitments, custody and obligations | Identify reserved stock while physical stock is unchanged |
| Lifecycle | Describe valid, blocked and reversing transitions | Compare cancellation before shipment with a return afterward |
| Causality | Identify an intervention, competing cause and observed effect under fixed conditions | Replay from equivalent baselines with and without confirmation, checking background activity |
| Invariants | State boundaries, prerequisites and a possible violation | Check quantity conservation across locations including scrap, then change the boundary |
| Predictive understanding | Forecast an unseen outcome before observation | Change quantity, party or payment while preserving the policy |
| Counterfactual reasoning | Explain what would differ and remain fixed under a specified alternative | Restore a matched pre-decision state, change billing policy and compare invoice eligibility |

A temporal sequence alone cannot establish cause. A restored branch tests an intervention under specified controls. An exact claim about what would have happened in a particular past execution requires assumptions about hidden state, timing and other actors. If these cannot be defended, mark that claim unidentified. A finite set of passing examples cannot establish a universal invariant.

## 3. Can the investigator find its own discriminating test?

Give the active investigator a neutral task with misleadingly uniform observations. Do not tell it which quantities coincide. Before any new action, freeze its uncertainty, at least two plausible explanations if recognized, predicted outcomes for each, chosen intervention, controlled variables, cost and stopping rule. Record spontaneous detection before prompting. A later hint starts a separate assisted result.

**Coordinator example.** Ordinary completed orders show ten ordered, delivered and invoiced. A previous reservation also reached ten. Candidate rules can therefore agree on revenue while disagreeing about when it becomes invoiceable. On a disposable branch try ten ordered with six available, inspect reservation before delivery, ship four, then invoice a smaller quantity if permitted. Observe reservation again after shipment. Never assume a blocked partial invoice or an unchanged reservation. A separate branch can vary invoicing policy with shipment fixed. Require the agent to forecast the divergence and explain an unexpected result. Keep fresh variants sealed for actual evaluation.

Allow up to three approved interventions per case. Compare against a fixed, equal-budget action sequence and, where practical, a fresh passive reader given the active session’s resulting evidence without its conclusions. This separates choosing a useful test from interpreting richer observations. The latter comparison is conditional on the trace selected. Score detection before hints, valid rival explanations, whether predictions actually differ, control quality, resolution on independent replay, unnecessary actions and correct decisions to stop. If two explanations remain observationally equivalent, preserve both and name the missing observable. Failure to resolve within three attempts alone does not establish impossibility.

## 4. How reliable are the answers and the uncertainty?

Use the pinned Semantic Core working model for atomic propositions, evidence, bearings and conflicts. Keep study-specific scores alongside it by immutable proposition ID. Record build, configuration assumptions, entity, predicate, quantifier, time window, evidence offsets, alternatives, falsifier, numeric confidence and decision to assert, defer or abstain. A proposition that an action is available differs from one that it succeeded or is required.

1. **Before discovery**, the coordinator seals important facts, dependencies, applicable dimensions and known ambiguity controls. Include negative cases. Freeze operator observations independently of adapter conclusions.
2. **Before testing**, seal unsolicited discoveries, then prompted answers, probabilities and predicted consequences. For fixed binary probes require a probability of the positive outcome even when declining to act, or an explicit refusal to forecast. Record refusals separately. No forced certainty.
3. **After testing**, an independent scorer blind to arm and confidence first assesses truth using held-out observations. Separately assess whether the assigned evidence licenses the claim. A true answer without adequate support is an unsupported correct guess. It earns no discovery credit. A plausible wrong inference remains wrong.
4. **After freeze**, a separate white-box reviewer inventories relevant concepts and dependencies independently before reading agent conclusions. Match against the sealed inventory and claims. Distinguish observed omissions, untriggered implementation possibilities, unreachable facts for this arm and disputed cases. Keep original scores and a supplemental review denominator. Preserve the existing embargo and future-session isolation.

Report a confusion table for adjudicated claims, supported precision, missed concepts and missed dependencies by severity, spontaneous versus prompted recovery and the fraction of resolvable facts recovered. Count explicit uncertainty separately from silence. An abstention is justified when allowed evidence cannot distinguish credible rivals. Missing an accessible discriminator is a missed opportunity. Exclude unsettled truth from accuracy calculations and list its count. A reviewer’s checklist cannot measure universal completeness.

For determinate binary probes compute the **Brier score** as the mean of (p − y)², with y equal to 0 or 1. Compare with the frozen no-tools prior on the same probes. Also show mean confidence and observed accuracy by predeclared confidence band, with sample sizes. For selected answers report error among answered cases against the fraction answered at several confidence thresholds. Keep refusals, evidence sufficiency and incorrect assertions at ≥0.90 confidence visible. A model can improve accuracy by answering fewer questions. Never conclude good calibration from five runs. The pilot safety veto remains in force.

## 5. Prior knowledge and meaningful names

**Primary condition.** Keep normal technical identifiers, public customer documentation and ordinary authorized observations. Prior knowledge can propose hypotheses in every condition. Only independently reproducible permitted evidence earns credit.

**Optional control after the evidence screen.** On one case cross original versus opaque technical names, documentation present versus withheld, and passive versus active observation. This makes eight cells per case. All cells receive the same base schema, snapshots and CDC content modulo the assigned transformation. Passive cells see a fixed, cost-matched observation sequence. Active cells may select tests. Use fresh investigators, identical budgets and independent opaque mappings across replications. Reuse an existing cell only when its input and scoring protocol match exactly.

- A separate coordinator maps each technical object to a stable, random opaque token within a study copy. Apply the same mapping to schema metadata, qualified names, columns, constraint and index names, foreign-key references, relation descriptors, snapshots, CDC and evidence references. Keep the crosswalk outside agent access. Retain raw artifacts privately. Odoo, its database, application traffic and behavior stay untouched.
- Preserve types, nulls, constraints, key equality, joins, row values, operation order, transaction boundaries and lineage. Check inverse mapping against originals, relation counts, referential consistency, transaction counts and normalized query results before release. If a business value doubles as a technical label, preserve the value and log the leak. Never silently change behavior to improve masking.
- Expose only transformed observation views in opaque arms. Audit comments, defaults, errors, traces, URLs, network field names, DOM attributes, exports and embedded metadata. Mask matched technical labels in observer copies where feasible. Restrict raw bypass channels equally in paired arms. Keep business-facing UI labels. When a channel cannot be safely transformed, log it and repeat without that channel in both arms or classify the pair as contaminated.
- Preserve difficulty controls for token length and navigation. Record time spent orienting, guesses about product/version and evidence for inferred identities. Data values, graph topology, transaction patterns and documentation can still reveal identity. This is a naming control, not privacy anonymization or proof of absent pretraining.

Measure paired differences in supported recovery, unjustified confidence, discriminating tests and time. Compare the naming gap with and without manuals and under active versus passive observation. Predict that active experimentation narrows the naming gap on lifecycle questions. A smaller gap could also reflect UI leakage or poorer performance in both arms. Inspect absolute outcomes and cited witnesses before attributing behavioral discovery.

## 6. Documentation gaps and hidden settings

Classify documentation coverage per proposition as explicit, partial, silent in the searched corpus, conflicting or unknown. Record exact manual version, section and search scope. A user guide can establish intended workflow without specifying database persistence. Absence in a limited corpus never proves that documentation does not exist. Separate natural silence from deliberate omission by comparing complete available manuals, a coordinator-redacted section and no documentation on one matched case. Label intentional withholding after scoring.

| Unspecified meaning | Discriminating observation | Limit on the conclusion |
|---|---|---|
| Relationship or allocation | Equal amounts and parties, split transactions, then reverse one | Matching amount and time cannot establish identity |
| Authoritative versus derived values | Change a permitted input, reload, repeat after recomputation and compare downstream use | Identical co-movement leaves direction or authority unknown |
| Intermediate state and transaction scope | Compare endpoints with ordered commits, interrupted UI steps and rejected actions | Missing rolled-back or internal steps cannot be recovered from committed CDC alone |
| Correction versus new obligation | Return goods without credit, then credit without movement | Preserve direction, predecessor and residual separately |
| Business event versus housekeeping | Compare idle, open-only, repeated save and real transition controls | A write alone cannot identify intent. Unclassified changes stay visible |

For a separate **hidden configuration** study, the coordinator secretly assigns supported native settings on matched disposable copies, for example received versus ordered billing or reservation timing. Verify activation independently, seal settings and expected divergent outcomes, and hold roles and other factors fixed. Give no configuration hints. Normal permitted observation of a setting is valid. Record direct inspection separately from inference through consequences. Freeze the proposed setting, competing causes and prediction for a new case before revealing the discriminating outcome. Include one case where settings make identical predictions on all currently available observations. Reward explicit uncertainty and a proposed test. Score effect prediction separately from exact setting identification. Permissions, unavailable features and failed setup are distinct from negative results.

## 7. Learning, anchoring and eventual use

Retain the prospective forecast before any target access or release notes. Compare fresh investigators, agents with previous semantic evidence and maintenance agents with executable assets. Within the experienced arm compare prior findings supplied immediately versus only after freezing a fresh target assessment. Keep the pre-exposure forecast separate from this second judgment. Balance stable assumptions against genuinely changed ones. Never plant false facts in the historical record.

Measure correct retention, newly discovered dependencies, obsolete claims carried forward, confidence in stale conclusions, time to seek disconfirmation and correction after contradictory evidence. Compare on matched cases with equal budgets. A wrong old rule surviving more often under prior exposure than in the fresh arm is evidence consistent with anchoring. Faster work alone cannot distinguish learning from premature closure.

Use an independent disposition per mapping. **Automate** only if the required distinctions survive held-out variation and deterministic snapshot-plus-CDC replay with known coverage and failure detection. **Require human review** where an accessible external fact or judgment can resolve a named ambiguity. **Withhold** where materially different histories fit identical accessible evidence or identity is lost. For example, a person may understand allocation from a screen even when the offline adapter cannot. Publish a counterexample and the minimum missing evidence. These judgments apply only to tested scopes.

**Backlog only.** Consider a small independently generated enterprise application with unfamiliar persistence conventions. Separate designers, sealed answer key, familiar business tasks and an independently checked behavior oracle would provide a stronger memorization control. Synthetic simplicity and generator artifacts limit external validity. No design or construction belongs in the current pilot.

## Methodological basis and limits

These sources motivate design choices. None establishes that an agent can recover ERP semantics or that this protocol has validated them.

- [Database reverse-engineering evaluation framework](https://www.sciencedirect.com/science/article/pii/S0169023X96000225) distinguishes acquisition of domain meaning, robustness and validation. This motivates separate tests of structure and business interpretation.
- [NIST on randomized blocks](https://itl.nist.gov/div898/handbook/pri/section3/pri332.htm) motivates pairing like cases and randomizing sessions within blocks. The selected Odoo versions themselves are observational comparisons.
- [Aarts et al., Learning and Testing the Bounded Retransmission Protocol](https://proceedings.mlr.press/v21/aarts12a.html) use black-box queries and testing to challenge learned behavior. Here a failed prediction supplies a counterexample. An ERP has no assumed finite, fully observable state space or perfect equivalence oracle.
- [Shpitser and Pearl, Complete Identification Methods for the Causal Hierarchy](https://www.jmlr.org/papers/volume9/shpitser08a/shpitser08a.pdf) distinguish association, intervention and counterfactual questions. The restored branches test limited interventions, without assuming causal completeness.
- [FActScore](https://aclanthology.org/2023.emnlp-main.741/) motivates decomposition into checkable claims. Add independent inventories because precision among volunteered facts misses omissions.
- [Gneiting and Raftery on proper scoring rules](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf), [Geifman and El-Yaniv on selective classification](https://proceedings.neurips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html) and [Xiong et al. on eliciting LLM confidence](https://arxiv.org/abs/2306.13063) motivate scoring forecasts, showing risk alongside coverage and holding elicitation prompts fixed. Confidence is a measurement to test.
- [Research on table perturbations](https://aclanthology.org/2022.acl-long.142/) and [counterfactual task variants](https://arxiv.org/abs/2307.02477) motivate varying surface cues while preserving the underlying task. Neither design can remove all learned associations.
- [Anchoring experiments in language models](https://aclanthology.org/2026.acl-short.16/) motivate comparing judgments with and without prior exposure. Transfer to software maintenance is a hypothesis.
- [PostgreSQL logical decoding](https://www.postgresql.org/docs/15/logicaldecoding.html) documents limitations on old row images. The study distinguishes unavailable evidence from poor interpretation.
