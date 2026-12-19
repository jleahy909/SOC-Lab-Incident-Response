# Investigation 03 - Suspicious PowerShell Activity

## 1. Objective

Investigate PowerShell script execution using Windows Event Viewer and Wazuh SIEM, identify gaps in existing detection coverage, and develop a custom Wazuh rule to detect dynamic PowerShell execution.

## 2. Environment

- Operating System: Windows 11
- SIEM: Wazuh
- Endpoint Agent: Windows-SOC-Lab-New
- Event Channel: Microsoft-Windows-PowerShell/Operational
- Windows Event ID: 4104
- Custom Detection Rule: 100101
- Detection Severity: Level 8

## 3. Detection Hypothesis

PowerShell commands using `Invoke-Expression` may warrant investigation because they execute dynamically supplied code.

A custom Wazuh detection should identify script blocks containing `Invoke-Expression` while avoiding alerts for ordinary PowerShell commands that do not use that execution method.

The presence of `Invoke-Expression` is not sufficient to confirm malicious activity.
