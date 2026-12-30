# SOC Lab & Incident Response

**Hands-on cybersecurity portfolio | Wazuh SIEM | Windows Security | Detection Engineering | Python Automation**

## Project Overview

I built a Security Operations Center (SOC) lab to gain practical experience with endpoint monitoring, log analysis, detection engineering, security investigations, incident response, and automation.

The environment uses a Linux-based Wazuh server running in Oracle VirtualBox and a monitored Windows 11 endpoint.

The project includes four documented security investigations, two custom Wazuh detection rules, a simulated incident response exercise, and a Python-based alert triage tool.

**Project scope:** Investigations 01–03 use activity generated and examined in my actual lab. Investigation 04 is an explicitly labeled, AI-generated incident response simulation. The automation tool was tested against sanitized Wazuh alerts and a reproducible synthetic dataset.

## Key Accomplishments

- Deployed and configured Wazuh SIEM with a monitored Windows 11 endpoint.
- Configured VirtualBox NAT networking, localhost port forwarding, and SSH administration.
- Investigated Windows authentication events and corresponding Wazuh alerts.
- Developed custom detection rules for repeated failed logins and PowerShell dynamic execution.
- Validated both custom detection rules using positive and negative-control tests.
- Analyzed a simulated workstation compromise and documented proposed incident response actions.
- Built a Python tool that parses Wazuh JSONL alerts, summarizes activity, prioritizes higher-severity alerts, and generates Markdown reports.
- Documented investigation findings, supporting evidence, technical limitations, and lessons learned.

## Lab Architecture

| Component | Implementation |
|---|---|
| Host and monitored endpoint | Windows 11 |
| Virtualization | Oracle VirtualBox |
| SIEM | Wazuh 4.14.11 |
| SIEM server | Linux-based Wazuh virtual appliance |
| Networking | VirtualBox NAT with localhost port forwarding |
| Endpoint monitoring | Wazuh Windows agent |
| Administrative tools | PowerShell, SSH, Windows Event Viewer |
| Automation | Python, JSONL, Git, Visual Studio Code |

The Wazuh server provides centralized alert collection and analysis. The Windows endpoint runs the Wazuh agent and supplies security telemetry, including authentication events and PowerShell activity.

Port forwarding allows the Windows host to access the Wazuh dashboard and administer the virtual machine without exposing those forwarded services directly through the host's external network interfaces.

**Detailed setup, troubleshooting, and validation:**

[Lab Infrastructure and Configuration](architecture/lab-setup.md)

## Security Investigations

### Investigation 01 — Windows Authentication Failure

**Type:** Hands-on lab investigation

Generated a controlled failed Windows login and investigated Security Event ID `4625`.

Analyzed the logon type, authentication failure codes, and target account. Correlated the Windows event with Wazuh Rule `60122` at Level 5.

**Outcome:** Verified authentication monitoring and classified the activity as an authorized, benign security test.

[Read Investigation 01](investigations/01-windows-authentication.md)

### Investigation 02 — Multiple Failed Logins and Detection Engineering

**Type:** Hands-on lab investigation and custom rule development

Created Wazuh Rule `100100` to detect three failed Windows authentication attempts against the same account within 60 seconds.

The rule uses the target username for correlation and generates a Level 10 alert.

Testing included a successful positive test and a negative-control test involving failures against different accounts.

**Outcome:** Validated account-specific authentication failure correlation.

[Read Investigation 02](investigations/02-multiple-failed-logins.md)

### Investigation 03 — Suspicious PowerShell Activity

**Type:** Hands-on lab investigation and custom rule development

Enabled PowerShell Script Block Logging and configured Wazuh to collect events from the PowerShell Operational channel.

Investigated Windows Event ID `4104` and developed Wazuh Rule `100101` to detect script blocks containing `Invoke-Expression`.

Verified that a controlled dynamic-execution test generated a Level 8 alert and that an ordinary PowerShell command did not trigger the custom rule during the negative-control test.

**Outcome:** Demonstrated PowerShell telemetry collection, detection development, and controlled validation.

[Read Investigation 03](investigations/03-powershell-activity.md)

### Investigation 04 — Suspected Unauthorized RDP Access

**Type:** AI-generated incident response simulation with guided analysis

Investigated a fictional case involving repeated failed RDP logins, successful remote access, PowerShell execution, Finance file archiving, and suspicious outbound network communication.

Correlated synthetic authentication, endpoint, PowerShell, firewall, and asset evidence to reconstruct the incident timeline and assess potential impact.

**Assessment:** Probable compromise, with possible but unconfirmed data exfiltration.

Developed proposed containment, evidence preservation, eradication, recovery, and monitoring recommendations.

**Important:** This was not a real compromise. The case evidence was generated with ChatGPT, and the investigation involved guided analysis and AI-assisted documentation. No real containment or recovery actions were performed.

[Read Investigation 04](investigations/04-incident-response.md)

[View Workstation Incident Response Playbook](incident-response/workstation-containment-playbook.md)

## Custom Detection Rules

Two custom Wazuh XML rules were developed and tested in the lab.

| Rule ID | Severity | Detection objective | Validation |
|---|---|---|---|
| `100100` | Level 10 | Three failed logins against the same account within 60 seconds | Positive and negative-control tests passed |
| `100101` | Level 8 | PowerShell script block containing `Invoke-Expression` | Positive and negative-control tests passed |

**Rule source files:**

- [Windows Failed-Login Correlation Rule](detection-rules/windows-failed-login-correlation.xml)
- [PowerShell Invoke-Expression Detection Rule](detection-rules/powershell-invoke-expression.xml)

Both detections identify activity that may warrant investigation. Neither rule independently establishes malicious intent.

## Python Security Automation

### Wazuh Alert Triage Tool

Developed a read-only Python command-line tool to automate basic Wazuh alert analysis.

The tool:

- Reads Wazuh alerts in JSONL format.
- Counts alerts by severity and detection rule.
- Displays rule descriptions and Windows Event ID distributions.
- Identifies priority alerts using a lab-defined Level 8 threshold.
- Handles empty datasets and malformed records.
- Generates Markdown triage reports.
- Accepts custom input file paths.

**Validation:** Tested against 30 sanitized Windows alerts exported from my Wazuh lab. Additional testing used empty input, malformed JSONL, and a five-record synthetic dataset.

The synthetic example produces five total alerts, including two priority alerts.

[View Python Tool, Usage Instructions, and Validation Evidence](automation/wazuh-alert-triage/README.md)

The tool is an alert summarization and prioritization utility, not a production-ready detection platform or autonomous incident response system.

## Repository Structure

```text
SOC-Lab-Incident-Response/
├── architecture/
│   └── lab-setup.md
├── automation/
│   └── wazuh-alert-triage/
│       ├── examples/
│       ├── evidence/
│       ├── .gitignore
│       ├── README.md
│       └── triage.py
├── detection-rules/
│   ├── windows-failed-login-correlation.xml
│   └── powershell-invoke-expression.xml
├── incident-response/
│   └── workstation-containment-playbook.md
├── investigations/
│   ├── evidence/
│   ├── 01-windows-authentication.md
│   ├── 02-multiple-failed-logins.md
│   ├── 03-powershell-activity.md
│   └── 04-incident-response.md
└── README.md
```

## Skills Demonstrated

**Security operations:** Wazuh SIEM administration, alert triage, Windows Event Viewer, security log analysis, event correlation, detection testing, and investigation documentation.

**Detection engineering:** Custom Wazuh XML rules, rule validation, Windows authentication monitoring, PowerShell Script Block Logging, and positive/negative-control testing.

**Systems and networking:** VirtualBox, Linux services, Windows administration, NAT, port forwarding, SSH, and troubleshooting.

**Programming and automation:** Python, JSON/JSONL parsing, exception handling, command-line arguments, alert aggregation, automated Markdown reporting, Git, and GitHub.

**Incident response:** Simulated incident classification, timeline reconstruction, evidence-based impact assessment, containment planning, recovery planning, and playbook development.

## Challenges and Lessons Learned

This project involved troubleshooting infrastructure connectivity, Windows agent installation, event collection, and detection logic.

An important lesson was that generating endpoint telemetry does not necessarily produce a corresponding SIEM alert. The PowerShell investigation required distinguishing event logging, ingestion, and detection coverage.

Custom detection testing reinforced the importance of negative controls and understanding false-positive conditions.

The automation work demonstrated how structured alert data can be processed into repeatable summaries while preserving clear limits on what the results establish.

The simulated incident response exercise emphasized distinguishing observed evidence from assumptions and separating immediate containment from eradication, recovery, and validation.

## Project Limitations

- This is a personal training environment, not a production SOC.
- Controlled lab activity is not equivalent to detecting a real-world attacker.
- Investigation 04 uses fictional evidence and guided analysis.
- The Python automation tool does not independently confirm incidents or correlate authentication activity by user and source IP.
- Only selected, redacted, or synthetic evidence is published. Sensitive raw operational logs are excluded.

## Development and AI Assistance

I developed this project as an independent cybersecurity learning and portfolio exercise.

ChatGPT provided instructional guidance, troubleshooting assistance, code and documentation drafting, and review of investigative reasoning.

I performed the hands-on lab setup, configuration, controlled testing, script execution, and validation. Investigation 04 additionally used ChatGPT-generated fictional evidence and a guided incident analysis process, as disclosed in its report.

The repository distinguishes hands-on lab work from simulated analysis and does not present AI-generated evidence as real-world security telemetry.

## Responsible Use

All hands-on security testing was performed in an environment I own or was authorized to use. The activities were designed for defensive cybersecurity education, detection validation, and incident response practice.
