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
