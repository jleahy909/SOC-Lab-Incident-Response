# Investigation 04 — Suspected Unauthorized RDP Access

**Case ID:** IR-004  
**Investigation Type:** AI-Generated Incident Response Simulation  
**Scenario Date:** December 21, 2026  
**Initial Severity:** High  
**Final Classification:** Probable Compromise  
**Status:** Analysis Complete — Response Actions Proposed

> **Simulation and AI Disclosure:** This investigation uses a fictional evidence dataset generated with OpenAI's ChatGPT. No containment or recovery actions were performed on actual systems.

## 1. Objective

Investigate a suspected unauthorized Remote Desktop (RDP) session involving a Finance workstation.

The investigation focuses on identifying suspicious authentication patterns, correlating Windows and endpoint telemetry, evaluating possible data exfiltration, assessing the scope of potential compromise, and developing an appropriate incident response plan.

## 2. Environment and Evidence Sources

| Component | Description |
|---|---|
| Endpoint | `WIN-FIN-07` — Windows 11 Finance workstation |
| Primary Account | `m.chen` |
| Finance File Server | `FS-FIN-01` |
| Suspicious Source IP | `203.0.113.77` |
| Evidence Sources | Windows Security, PowerShell Operational, EDR, firewall, VPN, and asset records |
| Relevant Windows Events | 4624, 4625, 4634, 4672, 4688 |
| PowerShell Event | 4104 |

All event records and network addresses are simulated for training purposes.

The original case evidence is preserved in the repository:

[IR-004 Fixed Evidence Packet](evidence/04-simulation/IR-004-case-packet.md)

## 3. Initial Alert and Triage

The initial alert identified 14 failed Remote Desktop authentication attempts targeting account `m.chen` between 21:40:12 and 21:42:03 EST.

The attempts originated from `203.0.113.77`, which was not included in the organization's approved VPN or remote support gateway list.

A successful RDP authentication followed at 21:42:11 EST from the same source IP.

**Initial Assessment:** High severity — escalation warranted.

### Supporting Evidence

- `SEC-06`: Fourteen failed RDP authentication attempts within approximately two minutes.
- `SEC-07`: Successful remote interactive login from the same source address.
- `SEC-08`: Special privileges assigned to the successful session.
- `SEC-09` and `SEC-10`: Command Prompt and PowerShell launched under the same logon session.
- `ASSET-05`: The source IP was not part of the approved remote access infrastructure.

The combination of repeated authentication failures, successful remote access, and subsequent command execution warranted further investigation.

### Comparison With Routine Administrative Activity

The case also included an earlier remote login involving account `it.santos`.

That account experienced one failed login before successfully authenticating through the approved remote support gateway. The session ended shortly afterward.

Unlike the `m.chen` session, the supplied records did not establish suspicious follow-on command execution.

This comparison helped distinguish potentially routine administrative activity from the higher-risk authentication pattern.

## 4. Primary Investigative Questions

The investigation prioritized three questions:

1. **Was the successful RDP login authorized?** Determine whether the session belonged to the employee, approved IT personnel, or an unauthorized party.
2. **What actions occurred after authentication?** Examine process execution, PowerShell activity, file operations, and network communication.
3. **Was sensitive Finance data accessed or transferred?** Correlate file creation and deletion records with outbound network traffic while distinguishing suspected exfiltration from confirmed transfer.

These questions guided the investigation and informed the subsequent incident classification and response recommendations.

## 5. Incident Timeline

The following timeline reconstructs the significant activity observed on December 21, 2026. All times are Eastern Standard Time (EST).

| Time (EST) | Evidence | Observed Activity |
|---|---|---|
| 18:52:39 | SEC-02 | `m.chen`'s earlier local session ended. |
| 21:40:12–21:42:03 | SEC-06 | Fourteen failed RDP authentication attempts targeted `m.chen` from `203.0.113.77`. |
| 21:42:11 | SEC-07 | A successful RDP login occurred from the same IP address. Logon ID: `0x7A42F`. |
| 21:42:12 | SEC-08 | Windows assigned special privileges to session `0x7A42F`. |
| 21:43:01 | SEC-09, EDR-01 | `explorer.exe` launched `cmd.exe` under the suspicious session. |
| 21:43:33 | SEC-10, EDR-02 | `cmd.exe` launched `powershell.exe` with `-NoProfile -ExecutionPolicy Bypass`. |
| 21:43:41 | PS-02 | PowerShell executed commands to identify the user, hostname, and network configuration. |
| 21:44:09 | PS-03 | PowerShell queried local Administrators group membership. |
| 21:44:38 | PS-04 | PowerShell enumerated files in the employee's Finance directory. |
| 21:45:06 | PS-05 | PowerShell issued a command to compress Finance directory contents into `finance-audit.zip`. |
| 21:45:12 | EDR-03 | EDR recorded creation of `finance-audit.zip`, measuring 1,842,117 bytes. |
| 21:45:47 | EDR-04, FW-03 | PowerShell established an encrypted outbound connection to `203.0.113.77:443`. The firewall recorded approximately 2.3 MB outbound. |
| 21:46:10 | EDR-05 | PowerShell deleted `finance-audit.zip`. |
| 21:46:18 | FW-04 | An SMB connection attempt from the workstation to `FS-FIN-01` was blocked. |
| 21:46:52 | SEC-11 | The suspicious RDP session ended. |

### Timeline Interpretation

The sequence began with repeated failed remote authentications followed by a successful login from the same unrecognized external address.

The subsequent activity included system enumeration, local administrator discovery, Finance file enumeration, archive creation, encrypted outbound communication, and deletion of the temporary archive.

This combination is consistent with a potentially unauthorized remote session involving reconnaissance, possible data staging, and possible exfiltration.

However, the available evidence does not establish the identity of the person controlling the session or confirm that the archive was transmitted.

## 6. Evidence Correlation

### 6.1 Authentication and Process Execution

Records `SEC-07`, `SEC-08`, `SEC-09`, and `SEC-10` share Logon ID `0x7A42F`.

This connects the successful RDP authentication, assignment of special privileges, and subsequent Command Prompt and PowerShell process execution to the same Windows logon session.

Endpoint telemetry (`EDR-01` and `EDR-02`) further corroborates the process relationship:

`explorer.exe` → `cmd.exe` → `powershell.exe`

This supports the conclusion that the command execution occurred within the suspicious remote logon session rather than an unrelated session.

### 6.2 PowerShell Activity and File Creation

Record `PS-05` contains a PowerShell `Compress-Archive` command targeting files in the Finance directory.

Six seconds later, `EDR-03` records creation of the specified ZIP archive.

The relationship between the command, file path, and timestamps provides corroborating evidence that the archive was created.

The actual contents of the ZIP archive were not preserved in the supplied evidence.

### 6.3 Authentication Source and Outbound Network Activity

Records `SEC-06` and `SEC-07` identify `203.0.113.77` as the source of the failed and successful RDP authentication attempts.

Later, `EDR-04` records PowerShell establishing an outbound connection to the same address.

Record `FW-03` corroborates the outbound network session and reports approximately 2.3 MB sent from the workstation and 19 KB received.

The reuse of the same address across authentication and outbound communication increases suspicion that these activities were related.

The encrypted connection and network flow counters do not independently prove which information, if any, was exfiltrated.

### 6.4 Attempted Access to Finance File Server

Record `FW-04` identifies an attempted SMB connection from `WIN-FIN-07` to `FS-FIN-01` over port 445.

The connection was blocked by network segmentation controls.

This may indicate attempted access to another Finance resource, but the record does not establish successful file server access or lateral movement.

## 7. Evidence Limitations

The investigation relies on a fixed, synthetic dataset with incomplete visibility.

Important limitations include:

- The employee was not interviewed to verify whether the RDP session was authorized.
- No confirmed application-layer contents are available for the outbound TLS connection.
- The original contents of `finance-audit.zip` were not independently verified.
- The supplied records do not establish whether additional accounts or endpoints were compromised.
- A clean malware signature scan (`EDR-06`) does not establish that the workstation was uncompromised.

These limitations are considered in the final incident classification and response recommendations.

## 8. Incident Classification

**Final Classification:** Probable Compromise  
**Severity:** High  
**Confidence:** Moderate to High

The investigation identified strong indicators of potentially unauthorized remote access to `WIN-FIN-07`.

Records `SEC-06` and `SEC-07` show fourteen failed RDP authentication attempts followed by a successful login from the same unrecognized external IP address.

Records `SEC-08` through `SEC-10` associate special privileges and subsequent Command Prompt and PowerShell execution with the successful remote session.

PowerShell and endpoint records further document system enumeration, Finance file enumeration, archive creation, outbound network communication, and archive deletion.

The combined sequence strongly suggests potentially unauthorized activity.

However, the employee's authorization has not been independently verified, and the supplied evidence does not establish the identity or intent of the person controlling the session.

For these reasons, the incident is classified as a probable compromise rather than a confirmed compromise.

## 9. Potential Impact and Data Exfiltration Assessment

### 9.1 Finance Data Access and Staging

Record `PS-04` shows PowerShell enumerating files in the employee's Finance directory.

Record `PS-05` contains a command to compress the Finance directory contents into a temporary ZIP archive.

Record `EDR-03` confirms that `finance-audit.zip` was subsequently created.

These findings are consistent with potential data collection and staging.

The available evidence does not independently verify the archive's contents.

### 9.2 Possible Data Exfiltration

Record `EDR-04` shows `powershell.exe` establishing an outbound TLS connection to `203.0.113.77:443`.

Record `FW-03` corroborates the connection and reports approximately 2.3 MB outbound and 19 KB inbound.

The destination address matches the source of the earlier suspicious RDP activity.

Record `EDR-05` subsequently documents deletion of the temporary ZIP archive.

The sequence is consistent with possible staging, transfer, and cleanup activity.

However, the available records do not establish that `finance-audit.zip` was transmitted or identify the contents of the encrypted communication.

**Exfiltration Assessment:** Suspected, not confirmed.

### 9.3 Evidence Needed for Confirmation

Additional evidence that could clarify whether exfiltration occurred includes:

- Complete PowerShell execution records or command-line telemetry showing an upload operation involving the archive.
- Proxy, TLS inspection, or destination-side logs identifying the application-layer request and transferred content.
- File access records, forensic artifacts, or other endpoint telemetry linking the archive to the outbound transfer.

Network flow volume alone is insufficient to establish which data was transmitted.

## 10. Incident Scope

### 10.1 Primary Affected Account

**Account:** `m.chen`

The account was used in the suspicious remote session and subsequent command execution.

Credential compromise is suspected but has not been independently confirmed.

### 10.2 Primary Affected Endpoint

**Endpoint:** `WIN-FIN-07`

The workstation was accessed remotely and used for PowerShell execution, Finance file enumeration, archive creation, and outbound network communication.

Its integrity should be treated as potentially compromised pending further forensic investigation.

### 10.3 Additional Systems

**File Server:** `FS-FIN-01`

Record `FW-04` documents an attempted SMB connection from `WIN-FIN-07` to `FS-FIN-01` on port 445.

The connection was blocked by network segmentation.

This establishes an attempted connection, not successful access or compromise of the file server.

### 10.4 Scope Limitations

The supplied evidence does not establish additional compromised accounts or endpoints.

However, the absence of additional events in this fixed dataset does not prove that the incident was limited to one workstation.

Further review of authentication records, endpoint telemetry, network connections, and account activity would be necessary to establish the full scope.

**Current Scope Assessment:** One potentially compromised account and one potentially compromised workstation, with possible exposure of Finance information and an observed blocked connection attempt to a file server.

## 11. Containment and Evidence Preservation

**Response Status:** Proposed actions for a simulated incident. No actions were performed on real systems.

### 11.1 Immediate Escalation

Escalate the case to the incident response team due to evidence of potentially unauthorized RDP access, suspicious command execution, and possible Finance data exposure.

Notify the SOC lead, relevant security administrators, and appropriate management through established incident response procedures.

### 11.2 Endpoint Containment

Recommend isolating `WIN-FIN-07` using the organization's endpoint detection and response platform.

The objective is to prevent further unauthorized remote access, outbound communication, or lateral movement while preserving investigative access where possible.

Isolation could interrupt Finance operations. Responders should coordinate with the affected department and preserve volatile evidence when feasible without unnecessarily delaying urgent containment.

### 11.3 Account Containment

Recommend temporarily disabling account `m.chen`, revoking active authentication sessions, and resetting credentials through a trusted administrative channel.

The employee should be contacted through a verified communication method to determine whether the suspicious RDP activity was authorized.

Additional credential exposure should be investigated before restoring access.

### 11.4 Evidence Preservation

Before disruptive remediation, where feasible, preserve:

- Relevant Windows Security events, including authentication and process creation records.
- PowerShell Operational logs containing Event ID 4104.
- EDR process, network, and file-operation telemetry.
- Firewall, VPN, and remote access logs.
- File-system artifacts associated with `finance-audit.zip`.
- Relevant volatile evidence, such as process and network state, if available.

Record collection times, source systems, analyst actions, and evidence hashes where applicable.

Evidence should be stored securely with appropriate access controls to support further investigation.

## 12. Eradication Plan

Following containment and evidence preservation, the incident response team should investigate whether unauthorized changes remain on `WIN-FIN-07`.

Recommended checks include:

1. Identify unexpected local accounts and unauthorized administrator memberships.
2. Inspect scheduled tasks, services, startup locations, and other persistence mechanisms.
3. Review suspicious processes, scripts, installed software, and security configuration changes.
4. Investigate additional exposed credentials or unauthorized authentication paths.
5. Review Remote Desktop configuration and the external RDP exception identified in `ASSET-04`.

Any confirmed malicious changes should be removed using an approved remediation procedure.

If the workstation's integrity cannot be established with sufficient confidence, rebuilding it from a trusted image is preferable to relying solely on individual cleanup actions.

The supplied case evidence does not confirm that the attacker installed malware, created persistence, or modified accounts. These checks are investigative recommendations rather than established findings.

## 13. Recovery Plan

Once the security team determines that the threat has been adequately addressed, the organization can begin restoring normal operations.

### 13.1 Workstation Recovery

If necessary, rebuild `WIN-FIN-07` from a trusted, updated Windows image.

Reapply approved security configurations, endpoint protection, logging policies, and operating system updates.

### 13.2 Data Recovery

Verify the integrity and availability of Finance documents.

Restore affected files from verified clean backups only if data loss or corruption is established.

The simulated evidence confirms deletion of the temporary ZIP archive, not deletion of the original Finance documents.

### 13.3 Account Restoration

Restore `m.chen`'s access only after appropriate credential remediation and security review.

Verify that authentication uses approved access methods and that unauthorized sessions have been revoked.

### 13.4 Operational Considerations

Coordinate recovery with the Finance department to minimize business disruption.

Avoid reconnecting an untrusted workstation solely because it appears functional or passes a malware signature scan.

## 14. Recovery Validation and Monitoring

Before approving return to service, responders should verify that:

- Endpoint protection is active, updated, and reporting to the security monitoring platform.
- No known unauthorized accounts, persistence mechanisms, or suspicious configuration changes remain.
- Required Windows and PowerShell security logging is functioning.
- The legitimate employee can authenticate using approved methods.
- Relevant remote access restrictions and security policies are enforced.

### Heightened Post-Incident Monitoring

After restoration, conduct heightened monitoring for renewed suspicious authentication attempts, unexpected PowerShell activity, unauthorized account changes, and connections matching incident indicators.

In particular, review activity involving `203.0.113.77` and the affected account and endpoint.

This monitoring supplements normal SOC operations and helps evaluate whether remediation was effective.

### Closure Requirements

Before closing the incident, the response team should document:

- The outcome of containment, eradication, and recovery activities.
- Any remaining evidence gaps or unresolved risks.
- The results of recovery validation.
- Whether further investigation of possible Finance data exposure is required.
- Any necessary legal, privacy, management, or regulatory notification review.

**Case Limitation:** No actual response, recovery, or validation actions were executed during this simulated exercise. The procedures above represent proposed analyst recommendations.

## 15. Lessons Learned and Security Recommendations

### 15.1 Remote Access Security

The simulated incident demonstrated the risks associated with externally accessible RDP services.

Recommended improvements include:

- Restrict RDP access to approved VPN, remote access gateway, or zero-trust access infrastructure.
- Require multifactor authentication where supported by the access architecture.
- Review and remove unnecessary external RDP exceptions.
- Monitor repeated authentication failures followed by successful logins.
- Investigate remote access attempts from unusual or unrecognized source addresses.

### 15.2 Detection and Monitoring

Individual security events provided only partial visibility into the incident.

Correlating Windows authentication logs, process creation records, PowerShell Script Block Logging, EDR telemetry, and firewall events provided a more complete understanding of the activity.

Recommended improvements include:

- Correlate repeated failed RDP authentications with subsequent successful logins.
- Monitor suspicious PowerShell process execution and script activity.
- Alert on unusual file archiving followed by outbound communication.
- Maintain centralized logging and appropriate event retention.
- Tune detection rules to distinguish authorized administrative activity from suspicious behavior.

### 15.3 Network Segmentation

The blocked SMB connection to `FS-FIN-01` demonstrated the potential value of network segmentation.

Although the connection attempt was suspicious, the firewall record did not establish successful access to the file server.

Restricting unnecessary workstation-to-server communication can reduce opportunities for lateral movement.

### 15.4 Evidence Collection and Retention

The investigation could not confirm whether the Finance ZIP archive was exfiltrated.

More complete endpoint, network, and application-layer telemetry could improve the organization's ability to establish what occurred during encrypted outbound sessions.

Incident investigations should preserve relevant logs, forensic artifacts, and evidence collection records.

### 15.5 Incident Response Planning

The exercise reinforced the importance of separating containment, eradication, recovery, and validation into distinct response activities.

It also demonstrated the need to distinguish observed evidence from assumptions when assessing incident scope and impact.

## 16. Analyst Learning Outcomes

This exercise provided practical experience interpreting and correlating simulated SOC evidence.

The primary learning outcomes were:

1. **Alert triage:** Evaluating repeated failed RDP logins followed by successful authentication.
2. **Event correlation:** Associating authentication, privilege assignment, process execution, PowerShell activity, and network connections.
3. **Timeline reconstruction:** Organizing significant security events chronologically.
4. **Incident classification:** Distinguishing probable compromise from confirmed compromise.
5. **Impact assessment:** Recognizing evidence consistent with possible data exfiltration without treating it as confirmed.
6. **Scope assessment:** Differentiating a potentially compromised endpoint from another system involved in a blocked connection attempt.
7. **Incident response planning:** Developing justified containment, evidence preservation, eradication, and recovery recommendations.
8. **Recovery validation:** Understanding the role of endpoint health checks, security controls, and heightened monitoring after restoration.

During the exercise, I initially needed guidance on developing investigative questions, correlating separate evidence sources, and distinguishing immediate containment from later recovery and communication activities.

The guided review helped clarify these concepts and improve the precision of my conclusions.

## 17. Methodology and AI Assistance Disclosure

This investigation was conducted as a simulated SOC incident response exercise using a fictional evidence dataset generated with OpenAI's ChatGPT.

The dataset contains synthetic Windows Security events, PowerShell logs, endpoint detection records, firewall logs, VPN records, and asset information.

No actual attack was performed, and the evidence was not collected from a live environment.

### Investigation Process

I reviewed the supplied evidence, identified suspicious activity, reconstructed the incident timeline, assessed the potential impact and scope, and proposed incident response recommendations.

The investigation was completed interactively. I submitted my initial assessments and reasoning, received feedback, and refined my conclusions when additional explanation or corrections were necessary.

### Role of ChatGPT

ChatGPT was used to:

- Generate the fictional incident scenario and fixed evidence packet.
- Structure the investigation into learning objectives.
- Help distinguish observed evidence from unsupported conclusions.
- Assist with organizing, drafting, and editing the final report and response recommendations.

The report therefore reflects both my investigative participation and AI-assisted instruction and documentation.

### Scope and Authenticity

This case study demonstrates guided incident analysis, evidence correlation, security reasoning, and response planning.

It does not represent an independently conducted forensic investigation, a real-world incident, or containment and recovery operations performed against actual systems.

The original simulated evidence packet is retained in this repository so the findings can be reviewed against the supplied case data.

**Final Exercise Status:** Completed — Simulated Investigation and Response Planning.
