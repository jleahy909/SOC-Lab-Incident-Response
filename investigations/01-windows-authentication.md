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

## 3. Investigation Analysis

A controlled authentication test was performed using a local Windows account named `SOC-TestUser`. An intentionally incorrect password was supplied to simulate a failed login attempt.

Windows recorded Security Event ID 4625, indicating that authentication failed.

Analysis of the event revealed:

- **Logon Type 2:** The authentication attempt was classified as an interactive logon.
- **Status 0xC000006D:** Windows reported an authentication failure.
- **Substatus 0xC000006A:** The failure was caused by an incorrect password.

The event was subsequently identified in Wazuh Threat Hunting. Wazuh generated Rule ID 60122 with a severity level of 5, confirming that the SIEM received and detected the failed authentication event.

### Initial Assessment

The event was initially classified as suspicious because an authentication failure involving an unfamiliar account could indicate unauthorized access.

However, a single failed login does not provide sufficient evidence to conclude that malicious activity occurred. Additional context, including the source of the authentication attempt and surrounding login activity, would be necessary.

### Final Disposition

**Classification:** Benign - Authorized Security Test

The activity was confirmed to be part of a controlled SOC lab exercise. The failed authentication was deliberately generated, and Windows correctly rejected the invalid credentials.

No unauthorized access was demonstrated.

### Outcome

The investigation successfully demonstrated the ability to generate, identify, and analyze a Windows authentication failure using Windows Event Viewer and Wazuh SIEM.

## 4. Supporting Evidence

### Windows Event Viewer

![Windows Event ID 4625](evidence/windows-4625-failed-logon.png)

### Wazuh SIEM

![Wazuh Rule 60122](evidence/wazuh-60122-alert.png)
