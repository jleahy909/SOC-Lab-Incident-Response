# Investigation 02 - Multiple Failed Logins and Detection Engineering

## 1. Objective

Develop and validate a custom Wazuh correlation rule to detect repeated Windows authentication failures against the same account within a 60-second window.

## 2. Environment

- SIEM: Wazuh
- Endpoint: Windows 11
- Monitoring Agent: Windows-SOC-Lab-New
- Windows Security Event ID: 4625
- Baseline Wazuh Rule: 60122
- Custom Wazuh Rule: 100100

## 3. Detection Hypothesis

Three failed authentication attempts against the same account within 60 seconds may indicate password-guessing activity and should generate a higher-severity alert.

Failures distributed across three different accounts should not trigger this specific same-account correlation rule.

The detection is intended to identify potentially suspicious authentication patterns, not independently confirm malicious activity.
