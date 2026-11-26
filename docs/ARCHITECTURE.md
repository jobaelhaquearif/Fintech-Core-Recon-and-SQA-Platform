# System Architecture & Reconciliation SOP

## 1. End-to-End Data & Verification Flow
1. **Synthetic Data Generation (`Python`):** Generates ISO-8583 style transaction logs (`VISA_CARD`, `MASTERCARD`, `MFS_WALLET`, `NPSB_IBFT`) with controlled anomaly injection (`MISSING_IN_BANK`, `AMOUNT_MISMATCH`, `DUPLICATE_SETTLEMENT`).
2. **3-Way Reconciliation Engine (`Python`):** Cross-matches Gateway logs against Bank Settlement files, flags variances, exports `dispute_action_report.csv`, and generates telemetry metrics in `recon_summary.json`.
3. **Core Payment Switch (`Java`):** Simulates authorization routing, enforces idempotency keys (`ISO-94`), validates transaction ceilings (`ISO-61`), and manages partial/full refund state transitions.
4. **Automated SQA Suite (`Java`):** Executes financial edge-case assertions and generates a `GO / NO-GO` release readiness gate (`qa-test-results.json`).
5. **Executive Command Center (`HTML/Tailwind/Chart.js`):** Client-side visualization portal capable of ingesting local JSON telemetry without transmitting data to external servers.

## 2. Security & Compliance Controls
* **Zero-PII Policy:** Strict `.gitignore` rules block all `.csv`, `.xlsx`, `.log`, and local output artifacts from version control.
* **Client-Side Telemetry Parsing:** The web dashboard uses the browser `FileReader` API so operational files never leave the user's local machine.