# Fintech Core Reconciliation & SQA Automation Platform

![CI/CD Pipeline](https://github.com/jobaelhaquearif/Fintech-Core-Recon-and-SQA-Platform/actions/workflows/ci-pipeline.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Java](https://img.shields.io/badge/Java-17-orange?logo=openjdk)
![Frontend](https://img.shields.io/badge/Dashboard-HTML%20%7C%20Tailwind%20%7C%20Chart.js-teal)

An enterprise-grade, multi-language Fintech Payment Operations and Software Quality Assurance (SQA) ecosystem designed to simulate payment routing, execute automated 3-way financial reconciliation, and validate transaction integrity.

> **Data Privacy & Compliance Notice:** This repository strictly uses 100% synthetic/mock financial data generated programmatically. No real PII, PAN, or live production data is stored or processed.

## System Architecture

* `.github/workflows/ci-pipeline.yml` — Automated CI/CD Test & Build Pipeline (Python + Java)
* `payment-gateway-java/` — Core Payment Switch & Settlement Simulator (`Java`)
* `qa-automation-java/` — Financial Edge-Case Automated SQA Test Suite (`Java`)
* `recon-analytics-python/` — Synthetic Data Generator, 3-Way Recon Engine & Pytest Suite (`Python`)
* `command-center-web/` — Executive Operations & QA Command Center Dashboard (`HTML/Tailwind/JS`)
* `docs/ARCHITECTURE.md` — System Architecture & Reconciliation SOP Documentation

## Key Capabilities
1. **Multi-Channel Payment Switch (`Java`):** Simulates authorization routing (`VISA`, `Mastercard`, `MFS`, `NPSB IBFT`), enforces idempotency (`ISO-94`), transaction limits (`ISO-61`), and partial/full refund lifecycles.
2. **Automated 3-Way Reconciliation (`Python`):** Detects missing bank settlements, fee/amount variances, and duplicate settlements with automated dispute report generation.
3. **Financial SQA Gate (`Java` & `Pytest`):** Blocks releases automatically (`NO-GO`) if double-spending, over-refunding, or reconciliation leaks are detected.
4. **Executive Command Center (`HTML/JS`):** Interactive visual dashboard supporting local JSON ingestion with zero server-side data exposure.