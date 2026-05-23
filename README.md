# 🛡️ Enterprise FortiSOAR Automation & Threat Intelligence Simulator

An enterprise-grade orchestration and automation platform simulator engineered to demonstrate the end-to-end operational lifecycle of **FortiSOAR Connectors** and **Automated SOC Playbooks**. This repository architectural pattern mimics production security engineering workflows: parsing metadata infrastructure, enriching real-time contextual threat intelligence via REST APIs, and executing deterministic mitigation playbooks.

---

## 🚀 Key Architectural Pillars

* **Metadata-Driven UI Registration:** Fully implements the `info.json` structural standard required by SOAR architectures to handle global configuration and runtime parameters.
* **Live Threat Intelligence Enrichment:** Dynamically queries global threat repositories to capture server IPs, geographical hosting profiles, and ISP administrative ownership.
* **Deterministic Remediation Engine:** Simulates active mitigation by pushing automated block rules to edge defense systems (e.g., FortiGate Firewalls) upon detection of boundary-breaching indicators.
* **Production-Grade Failure Defenses:** Robust error handling targeting runtime anomalies such as `JSONDecodeError` and anti-bot challenge page encumbrances.

---

## 📁 Repository Directory Structure

```text
fortisoar-automation-simulator/
│
├── connector/
│   └── info.json          # Connector configuration & parameter mappings blueprint
│
├── src/
│   └── app.py             # Core Python workflow engine & interactive Streamlit UI
│
├── .gitignore             # Strict operational exclusion of bytecode & environment files
├── requirements.txt       # Production dependency pinning
└── README.md              # Architectural documentation