# Workstation Compromise — Incident Response Playbook

**Playbook ID:** IR-PB-001  
**Category:** Endpoint Security / Unauthorized Remote Access  
**Primary Audience:** SOC Analysts and Incident Responders  
**Status:** Training Reference — Not Production-Validated

> **Training Notice:** This playbook was developed as part of a cybersecurity portfolio using an AI-generated incident simulation. ChatGPT assisted with drafting and review. The procedures are recommendations, not evidence of actions performed on a real compromised system. Organizations should adapt and authorize procedures according to their own incident response policies.

## 1. Purpose

Provide a structured response procedure for suspected unauthorized access to a Windows workstation, including suspicious RDP authentication, command execution, possible data staging, and potential exfiltration.

The playbook supports initial triage, escalation, containment, evidence preservation, eradication, recovery, and post-incident validation.

## 2. Activation Criteria

Consider activating this playbook when one or more of the following are observed:

- Repeated failed RDP authentication attempts followed by a successful login.
- Successful remote access from an unfamiliar or unauthorized source.
- Suspicious command execution following remote authentication.
- Unexpected administrative privileges or account changes.
- Unusual file archiving followed by external network communication.
- Endpoint alerts suggesting unauthorized remote control or persistence.

These indicators warrant investigation but do not individually prove compromise.

## 3. Initial Triage

1. Record the alert timestamp, affected endpoint, account, source IP, and detection details.
2. Review relevant Windows Security events:
   - `4624` — Successful logon.
   - `4625` — Failed logon.
   - `4634` — Account logoff.
   - `4672` — Special privileges assigned to a new logon.
   - `4688` — Process creation.
3. Identify the logon type, authentication pattern, and source address.
4. Compare the activity with approved remote access methods and expected user behavior.
5. Correlate related events using Logon IDs, process relationships, account names, timestamps, and network indicators.
6. Assign a provisional severity and escalate according to organizational procedures.

**Important:** Event ID 4672 does not independently establish malicious privilege escalation. It indicates that special privileges were assigned to a logon session.

## 4. Immediate Escalation and Containment

### 4.1 Escalation

Notify the SOC lead or incident response team when evidence suggests potentially unauthorized access, ongoing attacker activity, or sensitive data exposure.

Document the evidence supporting escalation and identify any time-sensitive risks.

### 4.2 Endpoint Isolation

When authorized, isolate the affected workstation using an approved EDR containment capability or other organizational procedure.

Objectives include preventing further unauthorized communication, remote access, and potential lateral movement.

Consider the business impact of isolation and the need to retain forensic access.

### 4.3 Account Containment

When authorized:

1. Temporarily disable or restrict the suspected compromised account.
2. Revoke active authentication sessions where supported.
3. Reset credentials through a trusted administrative process.
4. Investigate whether additional authentication factors, tokens, or credentials may have been compromised.
5. Contact the account owner through a verified channel to determine whether the activity was authorized.

Account containment and endpoint isolation may proceed in parallel when the incident's urgency requires it.

## 5. Evidence Preservation

Preserve evidence before disruptive remediation where feasible, without unnecessarily delaying urgent containment.

Relevant evidence may include:

| Evidence source | Investigative purpose |
|---|---|
| Windows Security logs | Authentication, session, privilege, and process history |
| PowerShell Operational logs | Script execution and command activity |
| EDR telemetry | Process relationships, file operations, and network connections |
| Firewall and VPN logs | External communication and remote access history |
| File-system artifacts | Created, modified, staged, or deleted files |
| Memory and volatile state | Running processes, active connections, and potentially transient evidence |

Document evidence source, collection time, analyst, handling actions, and cryptographic hashes where applicable.

Preserve relevant records in approved storage with appropriate access controls.

## 6. Determine Scope and Impact

Investigate:

- Which user accounts were involved?
- Which endpoints were accessed?
- Were additional administrative accounts created or used?
- Was there evidence of lateral movement?
- Were sensitive files accessed, archived, modified, or deleted?
- Did outbound network activity suggest possible data transfer?
- Can the activity be explained by authorized business or administrative operations?

Distinguish confirmed findings from suspected activity and unresolved questions.

Network transfer volume alone does not prove that a particular file was exfiltrated.

## 7. Eradication

After preserving required evidence, investigate and remediate confirmed malicious changes.

Review:

1. Unauthorized local or domain accounts.
2. Unexpected administrator memberships.
3. Scheduled tasks, services, startup entries, and other persistence mechanisms.
4. Suspicious installed software, scripts, and executable files.
5. Unauthorized RDP, firewall, or remote access configuration changes.
6. Additional potentially compromised credentials.

If system integrity cannot be established with sufficient confidence, rebuilding from a trusted image may be safer than relying solely on targeted cleanup.

## 8. Recovery

Coordinate restoration with the incident response team and affected business stakeholders.

Recommended activities include:

1. Restore the workstation from a verified trusted state when necessary.
2. Apply required security patches and approved system configurations.
3. Re-enable endpoint protection and centralized logging.
4. Restore clean business files from verified backups only when necessary.
5. Complete credential remediation and restore authorized account access.
6. Verify that remote access restrictions and required security controls are enforced.

Do not return an endpoint to service solely because it is functional or passes a malware signature scan.

## 9. Recovery Validation

Before restoring normal access, verify that:

- Endpoint protection is active, updated, and reporting correctly.
- No known unauthorized accounts or persistence mechanisms remain.
- Required Windows and PowerShell logging is operational.
- Legitimate users can authenticate through approved access methods.
- Relevant security configurations are enforced.

After restoration, apply heightened monitoring for recurring authentication anomalies, suspicious process execution, and incident-specific network indicators.

Define monitoring duration and exit criteria according to organizational risk and incident response policy.

## 10. Communication and Documentation

Maintain an incident record containing:

- Initial alert and severity.
- Evidence and significant timestamps.
- Affected accounts, endpoints, and other relevant assets.
- Confirmed findings, suspected activity, and unresolved questions.
- Containment and remediation decisions.
- Actions performed, timestamps, and responsible personnel.
- Recovery validation results and remaining risks.

Coordinate communications with security leadership and relevant business stakeholders.

Refer potential legal, privacy, regulatory, or external notification obligations to authorized personnel. Do not assume that every suspected incident requires organization-wide or public notification.

## 11. Incident Closure

Recommend closure only after:

1. The incident has been sufficiently investigated and its scope assessed.
2. Required containment and remediation actions are documented.
3. Recovery validation is satisfactory.
4. Remaining risks and evidence limitations have been reviewed.
5. Required escalation and notification decisions have been addressed.
6. Relevant lessons learned and security improvement actions have been recorded.

If data exposure remains unresolved, document the uncertainty and determine whether additional investigation or follow-up is required.

## 12. Related Portfolio Investigation

This playbook was developed alongside:

[Investigation 04 — Suspected Unauthorized RDP Access](../investigations/04-incident-response.md)

The investigation uses a fixed, AI-generated evidence dataset and documents a guided analysis of suspected remote access compromise, possible data staging, and proposed incident response activities.

This playbook has not been tested against a live compromised endpoint.
