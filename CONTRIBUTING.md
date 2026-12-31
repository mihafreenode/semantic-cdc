# Contribute a counterexample

Start with [the offline checks](docs/research.md). A useful change can be as small as a synthetic transaction that passes an existing test but changes the business answer.

1. State the business claim, version, settings and evidence boundary. Keep authorization, intent, visible execution and reconstructed events distinct.
2. Freeze a prediction. Add a minimal failing example, an ordinary control and a genuinely new validation case. Report the first failing revision and any withdrawn coverage.
3. Run python -B tools/check.py. If changing a public claim, follow [the editorial procedure](docs/maintenance.md). Keep a failed historical experiment intact and add a dated correction.
4. Use only material you can share under Apache-2.0. No production data, logs, credentials, application distributions, participant transcripts or reserved tests. Describe AI assistance and independent checks accurately.

For new blind work, use the [role cards](docs/roles.md). A contributor who has read the answers cannot act as a fresh investigator for those cases.