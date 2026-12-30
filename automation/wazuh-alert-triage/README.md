# Wazuh Alert Triage Automation

## 1. Overview

This project is a Python-based security automation tool developed as part of my SOC Lab & Incident Response portfolio.

The tool processes Wazuh security alerts in JSON Lines (JSONL) format, summarizes detection activity, identifies higher-severity alerts, and generates a Markdown triage report.

It is intended to demonstrate Python scripting, security log parsing, alert prioritization, and basic SOC workflow automation.

The tool is read-only with respect to Wazuh and does not perform incident containment or change security configurations.

## 2. Features

- Parses Wazuh JSONL alert files.
- Handles malformed JSON records without stopping the entire analysis.
- Counts alerts by Wazuh rule severity.
- Identifies the most frequently triggered detection rules.
- Displays rule descriptions.
- Summarizes Windows Event IDs.
- Highlights alerts with Wazuh severity Level 8 or higher.
- Supports custom input paths through a command-line argument.
- Generates a Markdown report for analyst review.

**Important:** The Level 8 threshold is a lab-defined prioritization setting. A high-severity alert does not automatically indicate malicious activity.

## 3. Project Structure

```text
wazuh-alert-triage/
├── examples/
│   └── sample-alerts.jsonl
├── triage.py
├── .gitignore
└── README.md
```

The program creates a local `reports/` directory for generated reports.

Local datasets and generated reports are excluded from Git tracking.

## 4. Requirements

- Python 3.10 or newer
- A Windows, Linux, or macOS environment
- A Wazuh JSONL alert file or the included synthetic example

The tool uses only Python's standard library. No external Python packages are required.

## 5. How to Run

Open a terminal in the root of the `SOC-Lab-Incident-Response` repository.

Run the included example:

```powershell
python automation/wazuh-alert-triage/triage.py --input automation/wazuh-alert-triage/examples/sample-alerts.jsonl
```

Alternatively, navigate to the tool's directory:

```powershell
cd automation/wazuh-alert-triage
python triage.py --input examples/sample-alerts.jsonl
```

To analyze a different Wazuh JSONL file, replace the example path with the path to your own alert file:

```powershell
python triage.py --input "C:\path\to\alerts.jsonl"
```

Without `--input`, the program searches for `data/alerts.jsonl` inside the tool's directory.

## 6. Example Output

The included synthetic dataset contains five alerts.

Expected results:

| Metric | Value |
|---|---:|
| Total alerts | 5 |
| Level 3 | 1 |
| Level 5 | 2 |
| Level 8 | 1 |
| Level 10 | 1 |
| Priority alerts (Level 8+) | 2 |

The tool identifies Rules `100100` and `100101` as priority alerts in the example dataset.

These records are synthetic and are included solely for reproducible testing.

## 7. Markdown Report Generation

After processing the input file, the tool generates:

`reports/wazuh-triage-report.md`

The report includes:

- Total alert count
- Alert severity distribution
- Most frequent detection rules
- Priority alert details
- Analysis limitations

The report is generated automatically each time the script runs and replaces the previous report at that path.

## 8. Testing and Validation

The tool was tested using a sanitized sample of 30 Windows alerts exported from my Wazuh lab.

The sample contained:

| Severity | Alert Count |
|---|---:|
| Level 3 | 14 |
| Level 5 | 13 |
| Level 8 | 2 |
| Level 10 | 1 |
| **Total** | **30** |

Additional testing included:

**Empty dataset:** The program processed zero alerts without crashing.

**Malformed JSONL:** The program skipped an invalid record and processed the two valid test alerts.

**Synthetic example:** The program processed five synthetic alerts and identified two priority alerts.

These tests validate basic parsing, counting, prioritization, and report generation. They do not constitute comprehensive production testing.

## 9. Privacy and Data Handling

The real Wazuh alert sample was reduced to selected fields before being transferred from the lab server.

The local dataset excludes original usernames, computer names, IP addresses, command lines, and raw event messages.

Raw operational logs and locally generated reports are not included in this public repository.

The included example dataset is synthetic and contains no real endpoint telemetry.

Users should review input data and generated reports for sensitive information before sharing them.

## 10. Limitations and Future Improvements

The current implementation provides basic alert summarization rather than comprehensive incident detection.

Limitations include:

- Alert priority is determined primarily by rule severity.
- The tool does not independently verify whether an alert represents malicious activity.
- The current sanitized sample does not preserve the account and source-IP relationships needed for authentication correlation.
- The tool does not automatically retrieve alerts from a running Wazuh instance.
- Additional schema validation and testing would be necessary before production use.

Potential future improvements include authentication event correlation, filtering by time range, configurable severity thresholds, and more detailed analyst reporting.

## 11. Development and AI Assistance

I developed and tested this tool using my own Wazuh lab environment, Python, and Visual Studio Code.

ChatGPT assisted with instructional guidance, Python code drafting, troubleshooting, testing procedures, and documentation.

I performed the configuration steps, executed the scripts, investigated errors, and verified the results using real sanitized alert data and synthetic test records.

This project is a learning and portfolio exercise and is not presented as production-ready SOC software.

## 12. Validation Evidence

The following screenshots demonstrate the tool processing the included synthetic dataset.

### Python Terminal Output

The analyzer successfully processed five synthetic alerts, summarized their severity levels, and identified two priority alerts.

![Wazuh alert triage terminal output](evidence/automation-triage-terminal.png)

### Generated Markdown Report

The Python script automatically generated an analyst-readable Markdown report containing alert counts, severity distributions, detection rules, and priority alert details.

![Automatically generated Wazuh triage report](evidence/automation-triage-report.png)

**Evidence note:** Both screenshots use the synthetic example dataset. They do not depict an actual cybersecurity incident or confidential Wazuh logs. Real lab alert data was used separately during development and validation.
