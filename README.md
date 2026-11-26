# Fintech Core Reconciliation & SQA Automation Platform

An enterprise-grade, multi-language Fintech Payment Operations and Software Quality Assurance (SQA) ecosystem designed to simulate payment routing, execute automated 3-way financial reconciliation, monitor ATM/Kiosk telemetry, and validate transaction integrity.

> **Data Privacy & Compliance Notice:** This repository strictly uses 100% synthetic/mock financial data generated programmatically. No real PII, PAN, or live production data is stored or processed.

## System Architecture

* .github/workflows/ci-pipeline.yml - Automated CI/CD Test & Build Pipeline
* payment-gateway-java/ - Core Payment Switch & Settlement Simulator (Java)
* qa-automation-java/ - API & Financial Edge-Case Test Suite (Java)
* recon-analytics-python/ - 3-Way Recon Engine, ATM Telemetry & Synthetic Data (Python)
* command-center-web/ - Executive Operations & QA Dashboard (HTML/Tailwind/JS)
* docs/ - Architecture & SOP Documentation
* docker-compose.yml - Containerized Stack Configuration

## Core Modules
1. Payment Switch Simulator (Java): Simulates multi-channel routing (Card, MFS, IBFT) with ISO-8583/JSON response codes (00, 05, 51, 91).
2. 3-Way Reconciliation & ATM Telemetry (Python): Generates synthetic transaction logs, detects duplicates/mismatches across Gateway vs. Bank vs. Ledger, and monitors ATM hardware SLA.
3. SQA Automation Framework (Java): Validates idempotency, double-spend prevention, partial refund limits, and reversal workflows.
4. Executive Command Center (HTML/CSS/JS): Visualizes reconciliation match rates, channel volumes, and QA release readiness gates.
