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
## 4. Testing Methodology

### Test A - Baseline Detection

Three failed authentication attempts were generated against the local Windows account `SOC-TestUser` using intentionally incorrect credentials.

Windows recorded Security Event ID 4625 for each attempt.

Wazuh detected all three failures using its existing Rule 60122, assigning each event a severity level of 5.

No separate correlation alert was observed during this baseline test.

### Test B - Custom Correlation Rule

A custom Wazuh rule (ID 100100) was configured to detect three failed authentication attempts against the same account within 60 seconds.

The rule was assigned severity Level 10.

After validating the configuration and restarting the Wazuh manager, three additional failed logins were generated against `SOC-TestUser`.

**Result:** Wazuh successfully triggered Rule 100100, demonstrating that the correlation rule detected the repeated authentication failures.

### Test C - Negative-Control Test

Three failed authentication attempts were generated within a short period, targeting three different local Windows accounts:

- `SOC-TestUser`
- `SOC-TestUser2`
- `SOC-TestUser3`

Wazuh recorded each failure under Rule 60122 at Level 5.

**Result:** No new Rule 100100 alert was generated during this test.

This result supports that the custom detection correlates failures by target username rather than simply counting all failed logins on the endpoint.

## 5. Test Results

| Test | Expected Result | Observed Result | Outcome |
|---|---|---|---|
| Baseline | Individual Level 5 alerts | Three Rule 60122 alerts | Pass |
| Custom correlation | Level 10 alert after three same-account failures | Rule 100100 triggered | Pass |
| Negative control | No new Level 10 alert for three different accounts | Only Rule 60122 alerts observed | Pass |

## 6. Detection Limitations

This experiment demonstrates successful correlation under controlled conditions, but it does not establish that the rule is suitable for production deployment.

Potential limitations include:

- Legitimate users entering incorrect passwords repeatedly may trigger alerts.
- Password-spraying activity across multiple accounts may not trigger this same-account rule.
- Attackers may distribute attempts across longer time intervals to avoid the 60-second threshold.
- Additional testing would be required to evaluate detection reliability across different endpoints and authentication methods.

   ## 7. Supporting Evidence

### Baseline Detection

Three individual Windows authentication failures generated Wazuh Rule 60122 at Level 5.

![Baseline failed-login alerts](evidence/wazuh-baseline-failed-logins.png)

### Custom Correlation Detection

Custom Rule 100100 successfully triggered at Level 10 following repeated failed authentications against the same account.

![Custom Wazuh Rule 100100](evidence/wazuh-custom-rule-100100.png)

### Correlated Authentication Activity

The individual authentication failures and the custom correlation alert were observed in Wazuh.

![Multiple failed logins and correlation alert](evidence/wazuh-multiple-failed-logins.png)

### Negative-Control Test

Three failed authentications against three different accounts generated individual alerts without triggering a new Rule 100100 correlation alert.

![Negative-control test](evidence/wazuh-negative-control-test.png)
