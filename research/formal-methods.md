# Formal methods for black-box semantic recovery

**Future study, subject to separate approval.** Can explicit competing explanations help an agent reach a supported answer with fewer experiments, or recognize sooner that a requested fact is unavailable? Start after the semantic evidence screen. Keep the existing five-run pilot and its differential checks unchanged. No solver, proof language or formal specification is a pilot dependency.

### What would count as progress?

Consider an integration that needs delivered quantity. Two candidate mappings can disagree about invoicing yet agree on delivery in every admissible case. A downstream decision may be determined even while the whole model remains ambiguous. Conversely, if two feasible histories produce identical adapter inputs but different required events, every deterministic adapter using just those inputs must be wrong on at least one history. The important question is which distinction the consumer needs.

## 1. From hypotheses to an experiment

Use the existing evidence and isolation rules. The formal analysis gets exactly the investigator's evidence budget. It receives no coordinator crosswalk, hidden configuration, held-out answer, application source or reviewer finding. Store project-specific formal artifacts outside the Semantic Core pin.

1. **Generate alternatives.** Before running a solver, the agent proposes explicit mappings, lifecycle rules or short transformations and a plausible rival for each consequential distinction. Include alternatives such as a derived total, an outstanding quantity, a delayed update or a configuration-dependent rule. Record the hypothesis language, omitted possibilities, units, scope and confidence. Keep “none of these” as a possible research outcome.
2. **Specify what can be seen.** Define the observation channel, allowed actions, roles, reset assumptions, timing tolerance, decision deadline and target fact. Distinguish an investigator seeing customer screens from an offline adapter seeing only a starting snapshot and committed changes. Label each constraint as measured, documented, inferred or assumed and link it to a Semantic Core proposition and evidence offset. Keep uncertain assumptions switchable.
3. **Filter and challenge.** Retain a hypothesis if at least one permitted execution under it fits the entire observed trace. Require consistent latent settings across steps. A failed fit should produce the conflicting observations and assumptions. Recheck the conflict independently. If all alternatives fail, inspect capture gaps, units, timing and model omissions before proposing a new family. Preserve the rejected family and do not rescore training evidence as a fresh test.
4. **Design the next test.** Search approved business actions for predictions that differ between surviving alternatives. Freeze the candidate set, predicted observations including rejection or delay, experiment ranking, resource bound and stop condition. Validate the suggested sequence against actual permissions and normal operations. A proposed test is a business plan, never executable solver-generated browser code.
5. **Observe and refine.** The authorized operator executes through Playwright on a restored disposable copy. Attach traces, snapshots and commit references. Distinguish a failed locator, a denied action and a genuine negative result. Re-evaluate the candidates, retain the first unexpected witness and repeat only within budget. Stop on a supported decision, an indistinguishability result, an inconsistent model or the resource limit.
6. **Validate independently.** Freeze the revised proposition, executable interpretation and gaps before a fresh held-out case. The scorer compares outcomes against independent observations. Sealed white-box review later checks for omitted alternatives and dependencies. Record corrections alongside the original result. A successful formal check of the wrong abstraction is a research failure worth keeping.

### Choosing an experiment

For the first small study use a finite menu. Disallow unsupported operations, external effects and infeasible stock or accounting conditions. For each experiment and possible outcome, list the candidates still compatible with that outcome. Prioritize separating candidates that disagree about the required consumer fact.

With deterministic predictions and no trustworthy prior, maximize the **worst-case number of eliminated candidates per unit of cost**. This is the current count minus the largest surviving group, divided by positive estimated cost. Count distinct decision classes instead if that is the declared objective. Break ties by lower human time, then fewer resets. Freeze costs for setup, execution, waiting, restoration and review. Report those components separately. Compare the ranking with an unweighted one. With credible priors, compare expected information gain per cost and sensitivity to alternative priors.

For overlapping possible responses, a guaranteed discriminator requires disjoint response sets for the pair. If every single test has zero guaranteed gain, check a bounded adaptive sequence or report that limit. Do not silently assume deterministic behavior. A greedy one-step choice can miss a better sequence. Use “optimal” only for an exhaustively solved menu with declared cost function and horizon.

## 2. What can be established?

Let V(h) be all evidence available at the decision deadline for a feasible history h, and Q(h) the required business fact. Freeze what counts as equal evidence, including order, missing data and identity. Compare equality after only justified normalization. Preserve any information an actual consumer can use.

**Determinacy test.** Search for two feasible histories a and b with V(a) = V(b) and Q(a) ≠ Q(b). A realizable pair refutes exact recovery from that channel for that scope. A pair possible only in an abstraction is a candidate counterexample until feasibility is established. An exhaustive negative search establishes determinacy only over the modeled domain. It supplies neither an efficient reconstruction algorithm nor evidence that all real histories were included.

| Result | Licensed statement |
|---|---|
| Several candidates fit the observed data | The evidence so far does not decide among them. Another experiment may help. |
| No distinguishing trace found within a horizon | No separator was found under the stated bounds. Record whether the search was exhaustive. |
| Two hypotheses give the same possible observations for every permitted experiment in the model | They are observationally equivalent relative to that model, channel and action set. They can still differ on unobserved facts. |
| One candidate remains | Unique within the declared family. Challenge with a richer family and unseen cases. |
| Two feasible histories share the input but require different facts | Withhold the disputed output. Identify the smallest extra observable or relaxed deadline that would separate them. |
| No candidate fits, solver returns unknown, or search times out | Record these as three distinct outcomes. None establishes impossibility. |

A stronger equivalence claim needs an exhaustive finite argument or a proof covering all admissible sequences. For nondeterministic models specify whether the claim concerns possible traces, guaranteed discrimination or probabilities. Do not collapse these into one equivalence test.

## 3. Small experiments in order of value

### F1 · Column meanings and the price of an extra observation

After S1, use one masked exercise on a cleared copy of evidence. Assume provisionally that three same-unit columns bijectively encode cumulative ordered, delivered and invoiced quantities on a single line, with no returns, conversion or over-invoicing. Repeating (3, 3, 3) leaves all six permutations. A trusted observation of (3, 2, 2) locates the ordered column and leaves two alternatives. Observing (3, 2, 1) with independently known business quantities separates all six.

**Challenge minimality.** Three, two and one are the smallest strictly descending positive integers. If an uninvoiced line is observable, (2, 1, 0) also separates the six and may be cheaper. If partial invoicing is blocked, consider two checkpoints on one order, first (3, 0, 0), then (3, 2, 0). Verify that the observed grain and line identity survive the split. These are candidate interventions, not findings about Odoo.

Compare manual enumeration, agent-only selection and automated ranking on the same initial candidates. Limit the exercise to one order, up to three approved interventions per arm and one independent holdout. Repeat the analysis offline with a seventh explanation such as a computed remainder or a lagged total. Record whether apparent certainty disappears. If enumeration is equally informative and cheaper, stop there.

### F2 · An unavailable fact or merely a missing test?

Alongside S2, use two equal invoices for one customer and one partial receipt. Ask which invoice was credited. Under a deliberately reduced view containing only the party total and received amount, construct opposite allocations with the same visible result. Validate both branches. Then restore the actual authorized snapshot and CDC fields, and separately the normal UI. Seek a link that distinguishes the invoices and measure when it becomes available. Compare the claim at payment registration and after later allocation. A negative result on the reduced view says nothing by itself about the full channel. Record the minimum sufficient evidence, or an explicit gap.

### F3 · Incremental versus complete reconstruction

After H6 produces a stable reference or a reproducible discrepancy, choose one split receipt with two commits. Start with one independently specified full reconstruction from the starting snapshot and every complete commit through a chosen boundary. Compare a separate incremental updater at each boundary, including restoration from checkpoints, duplicate delivery, interrupted output and an irrelevant update. Recompute event history from the prefix rather than inferring it from final balances.

First check the base case. Then ask whether equality of the relevant state before an admissible commit implies equality after it. Include pending dependencies, replay identities, emitted occurrences, corrections, gaps, progress and normalized stock totals. Compare at matching committed positions after recovery. Physical redeliveries may repeat, while the consumer projection must apply each occurrence once. Deliberately omit one dependency or checkpoint update on a copied model and seek the shortest failing trace. Compare with plain differential testing. A bounded check covers only the examined schedules. A general induction argument also needs a transition model, base case and all preservation obligations. Even perfect agreement can conceal a shared semantic mistake, so retain independent UI and business checks.

### F4 · What stayed equivalent across an upgrade?

During Stage 4, only after the prospective forecast is sealed, align two builds on a shared business intent, starting quantities, roles and effective settings. Replay a split receipt and one correction where supported. Compare normalized observations after each common business milestone. Define the consumer-visible contract before testing, including intermediate availability, permitted latency, multiplicity, ordering, reversals and refusal to emit. Allow internal steps to differ only where the contract permits. Preserve differences in transaction shape separately.

Search paired transition models for the shortest feasible workflow exposing different contract outcomes. Test that witness on fresh copies. Report separately an unsupported action, a changed configuration, an adapter defect and a confirmed change of meaning. A common subset cannot establish compatibility for dropped workflows. If no witness is found, publish the tested scope, assumptions and bounds.

## 4. Tool choices to evaluate

No installation or selection is proposed now. Use the least machinery that answers the question. Require an independently checkable witness or explicit proof scope and account for encoding, debugging and review time.

| Candidate | Suitable question | Reason to defer or decline |
|---|---|---|
| Enumerated table and direct replay | Which of six mappings remain? Which test is cheapest? | Default reference for F1. Exhaustive tables grow quickly with history length. |
| [Z3](https://microsoft.github.io/z3guide/docs/optimization/intro/) | Can typed constraints admit two histories or synthesize a low-cost separating input? | Try when enumeration becomes cumbersome. Model fidelity, arithmetic choices, unknown results and objective weights need review. |
| [TLA+ with TLC](https://lamport.azurewebsites.net/tla/tools.html) | Which crash, checkpoint or replay interleaving breaks an invariant? | Useful for F3 if scheduling matters. Explicit state exploration can grow rapidly and a finite model does not verify the deployed consumer. |
| [Dafny](https://dafny.org/dafny/OnlineTutorial/guide.html) | Does a small pure update preserve the full-replay invariant under specified preconditions? | Consider after the state model stabilizes. Proving a surrogate leaves the connection to the deployed adapter to establish. |
| [Lean](https://lean-lang.org/doc/reference/latest/) | Can a reusable general determinacy or equivalence argument be checked independently? | Reserve for a stable, consequential theorem that justifies specialist effort. Checking a proof cannot validate the ERP assumptions. |

### Comparative evaluation

Freeze the rubrics before designing new experiments. In a first comparison give both arms the same hypothesis set, action menu, observations and time cap. Vary only the selection method. In a second comparison allow each agent to generate alternatives independently to measure end-to-end effects. Use fresh sessions, matched cases and independent scoring. Keep the experiment operator blind to expected results where practical. Include a resolvable case, an underdetermined one and a case outside the initial family.

- **Reliability prediction.** Formal assistance reduces confidently incorrect or unsupported commitments without reducing supported correct coverage. Count falsely rejected true hypotheses, omitted alternatives, false impossibility claims and held-out errors.
- **Effort prediction.** It lowers business actions and resets to a verified decision. Report total human minutes, model and solver runtime, elapsed time, memory, tokens, failed setups and review separately. A shorter experiment may cost more overall.
- **Early warning prediction.** It identifies a verified limitation earlier in elapsed time and actions than the matched agent-only investigation. Count premature warnings and missed limitations. A timeout is a censored run, never an early success.

Report raw paired outcomes, ties and regressions. A small screen supports a choice about further research, not a population-wide conclusion. Preserve failed encodings and counterexamples by reference in the research diary. Stop escalation if simpler methods achieve equivalent outcomes at lower cost.

## Research basis

- [Angluin, Learning Regular Sets from Queries and Counterexamples](https://www.sciencedirect.com/science/article/pii/0890540187900526) motivates alternating conjectures and counterexamples. An ERP cannot certify arbitrary conjectures. [Aarts et al.](https://proceedings.mlr.press/v21/aarts12a.html) illustrate active learning with black-box testing as a practical substitute.
- [Nash, Segoufin and Vianu, Views and Queries](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/NSV-tods10.pdf) distinguish information sufficient to determine a query from the ability to rewrite it. Extending a view to an observed history is this study's modeling choice. [Parameter identifiability and input-output equations](https://arxiv.org/abs/2007.14787) illustrates why structural identifiability depends on a specified model and observations. Its differential-equation results do not directly apply to ERP workflows.
- [State Identification for Labeled Transition Systems with Inputs and Outputs](https://arxiv.org/abs/1907.11034) and [active learning based on apartness](https://arxiv.org/abs/2107.05419) motivate explicit distinguishing observations and attention to nondeterminism.
- [Golovin, Krause and Ray on noisy active learning](https://proceedings.neurips.cc/paper_files/paper/2010/file/1e6e0a04d20f50967c64dac2d639a577-Paper.pdf) motivate resolving the class needed for a decision. [Bayesian experimental design under model misspecification](https://arxiv.org/abs/2304.07949) motivates challenging sensitivity to model assumptions. The simple ranking proposed here inherits no general optimality guarantee.
- [Jha et al., Oracle-Guided Component-Based Program Synthesis](https://people.eecs.berkeley.edu/~sseshia/pubdir/icse10-TR.pdf) describes seeking distinguishing inputs for competing programs. [A Theory of Formal Synthesis via Inductive Learning](https://arxiv.org/abs/1505.03953) helps frame what depends on the hypothesis language and the feedback available. The lab restricts synthesis to small candidate mappings and business action plans.
