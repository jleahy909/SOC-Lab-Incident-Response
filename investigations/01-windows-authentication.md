# Investigation 01 - Windows Authentication Failure

## 1. Objective

Investigate a controlled failed Windows authentication attempt,
analyze Windows Security Event ID 4625, and verify detection
through the Wazuh SIEM.

## 2. Evidence Collected

### Windows Security Event

- Event ID: 4625
- Logon Type: 2 (Interactive)
- Failure Reason: Unknown user name or bad password
- Status: 0xC000006D
- Substatus: 0xC000006A
- Target Account: SOC-TestUser

### Wazuh SIEM Detection

- Rule ID: 60122
- Rule Description: Logon failure - Unknown user or bad password
- Rule Level: 5
- MITRE ATT&CK Mapping: T1531
- Endpoint: Windows-SOC-Lab-New
