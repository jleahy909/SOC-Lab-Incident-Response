# IR-004 — Suspected Unauthorized RDP Access

**Exercise type:** Fictional, fixed-evidence SOC incident response case study  
**Scenario date:** 2026-12-21  
**Time zone:** EST (UTC−05:00) throughout  
**Evidence version:** v1.0 — frozen case packet  
**Case status:** Open; no conclusion supplied

> **Evidence provenance:** Every record in this packet is synthetic training data. No log was collected from the learner's actual Wazuh lab or any real endpoint. All IP addresses in the 192.0.2.0/24, 198.51.100.0/24, and 203.0.113.0/24 ranges are documentation-only addresses.

## Scenario and analyst assignment

You are a SOC analyst supporting a small organization. A high-priority alert reports repeated failed Remote Desktop sign-ins on workstation `WIN-FIN-07`, assigned to the Finance department. Your task is to determine what happened, what can and cannot be established from the available evidence, the suspected scope, and the containment/eradication/recovery steps to recommend. Do not assume the alert means an attacker achieved access. Do not assume a successful sign-in proves malicious activity.

**Assets and identities**

| Identifier | Description |
|---|---|
| `WIN-FIN-07` | Windows 11 Finance workstation, assigned to employee `m.chen` |
| `WIN-IT-02` | IT support workstation |
| `FS-FIN-01` | Finance file server |
| `m.chen` | Finance employee; has local administrative rights on `WIN-FIN-07` per asset inventory snapshot |
| `it.santos` | IT support account |
| `203.0.113.77` | Unrecognized external address (documentation-only) |
| `198.51.100.20` | Organization VPN egress (documentation-only) |
| `192.0.2.55` | Approved remote support gateway (documentation-only) |

**Known constraints:** This is a simulation; no real system changes are authorized or necessary. Windows Security, PowerShell Operational, EDR, firewall and VPN data below represent separate evidence sources. The dataset is incomplete by design. Lack of a listed event does not prove an event did not occur. The employee has not yet been contacted, and no containment action has yet been taken.

## Evidence index

- `SEC` — Windows Security audit logs from `WIN-FIN-07`
- `PS` — PowerShell Operational Event ID 4104 from `WIN-FIN-07`
- `EDR` — endpoint process/network telemetry from `WIN-FIN-07`
- `FW` — perimeter and host network flow records
- `VPN` — organization remote access logs
- `ASSET` — asset and configuration snapshot

All timestamps are synthetic. Record IDs are local to this exercise and can be used as references in your analysis.

## A. Windows Security events — WIN-FIN-07

| Record | Time (EST) | Event ID | Account | Source IP | Logon type / Logon ID | Detail |
|---|---|---:|---|---|---|---|
| SEC-01 | 18:10:04 | 4624 | `m.chen` | `-` | Type 7 / `0x361A2` | Local workstation unlock |
| SEC-02 | 18:52:39 | 4634 | `m.chen` | `-` | `0x361A2` | Logoff |
| SEC-03 | 20:31:06 | 4625 | `it.santos` | `192.0.2.55` | Type 10 / `-` | Bad password: status `0xC000006D`, substatus `0xC000006A` |
| SEC-04 | 20:32:18 | 4624 | `it.santos` | `192.0.2.55` | Type 10 / `0x4B29E` | Successful remote interactive logon |
| SEC-05 | 20:34:07 | 4634 | `it.santos` | `-` | `0x4B29E` | Session logoff |
| SEC-06 | 21:40:12–21:42:03 | 4625 ×14 | `m.chen` | `203.0.113.77` | Type 10 / `-` | Repeated bad password; status `0xC000006D`, substatus `0xC000006A` |
| SEC-07 | 21:42:11 | 4624 | `m.chen` | `203.0.113.77` | Type 10 / `0x7A42F` | Successful remote interactive logon; auth package `Negotiate` |
| SEC-08 | 21:42:12 | 4672 | `m.chen` | `-` | `0x7A42F` | Special privileges assigned to new logon |
| SEC-09 | 21:43:01 | 4688 | `m.chen` | `-` | `0x7A42F` | New process `C:\Windows\System32\cmd.exe`; creator `C:\Windows\explorer.exe` |
| SEC-10 | 21:43:33 | 4688 | `m.chen` | `-` | `0x7A42F` | New process `C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe`; creator `cmd.exe`; command line `powershell.exe -NoProfile -ExecutionPolicy Bypass` |
| SEC-11 | 21:46:52 | 4634 | `m.chen` | `-` | `0x7A42F` | Session logoff |
| SEC-12 | 21:49:17 | 4625 | `svc.backup` | `-` | Type 5 / `-` | Failed service logon; status `0xC000006D`; source IP not populated |

## B. PowerShell Operational events — WIN-FIN-07

| Record | Time (EST) | Event ID | User context | Script block text / detail |
|---|---|---:|---|---|
| PS-01 | 19:18:22 | 4104 | `NT AUTHORITY\SYSTEM` | `Get-Service | Where-Object {$_.Status -eq 'Running'}` |
| PS-02 | 21:43:41 | 4104 | `m.chen` | `whoami /all; hostname; ipconfig /all` |
| PS-03 | 21:44:09 | 4104 | `m.chen` | `Get-LocalGroupMember -Group Administrators` |
| PS-04 | 21:44:38 | 4104 | `m.chen` | `Get-ChildItem 'C:\Users\m.chen\Documents\Finance' -Recurse -File | Select-Object FullName,Length` |
| PS-05 | 21:45:06 | 4104 | `m.chen` | `$p='C:\Users\m.chen\AppData\Local\Temp\finance-audit.zip'; Compress-Archive -Path 'C:\Users\m.chen\Documents\Finance\*' -DestinationPath $p -Force` |
| PS-06 | 21:45:29 | 4104 | `m.chen` | `Write-Output 'Audit completed'` |

## C. Endpoint detection and response (EDR) observations — WIN-FIN-07

| Record | Time (EST) | Observation |
|---|---|---|
| EDR-01 | 21:43:01 | `explorer.exe` started `cmd.exe` under `m.chen` interactive session `0x7A42F` |
| EDR-02 | 21:43:33 | `cmd.exe` started `powershell.exe` under session `0x7A42F`; command line matches `SEC-10` |
| EDR-03 | 21:45:12 | File created: `C:\Users\m.chen\AppData\Local\Temp\finance-audit.zip` (1,842,117 bytes); EDR has not recorded its contents |
| EDR-04 | 21:45:47 | `powershell.exe` made outbound TCP connection to `203.0.113.77:443`; TLS encrypted; EDR has no HTTP content or confirmed data volume |
| EDR-05 | 21:46:10 | File `finance-audit.zip` no longer present; EDR recorded a delete operation attributed to `powershell.exe` |
| EDR-06 | 21:47:22 | EDR automated malware scan: no known-malware signature match; scan outcome does **not** certify endpoint clean |

## D. Network and remote access evidence

| Record | Time (EST) | Source | Destination | Observation |
|---|---|---|---|---|
| FW-01 | 20:31–20:35 | `192.0.2.55` | `WIN-FIN-07:3389` | Allowed RDP sessions consistent with remote support gateway |
| FW-02 | 21:40–21:47 | `203.0.113.77` | `WIN-FIN-07:3389` | Allowed inbound RDP connection attempts; repeated authentication activity in same interval |
| FW-03 | 21:45:47–21:45:56 | `WIN-FIN-07` | `203.0.113.77:443` | Outbound TLS session; 2.3 MB from workstation, 19 KB received (flow-counter estimates, not application-layer proof of exfiltration) |
| FW-04 | 21:46:18 | `WIN-FIN-07` | `FS-FIN-01:445` | SMB connection attempt denied by network segmentation policy |
| VPN-01 | 21:00–22:00 | `m.chen` | Organization VPN | No VPN authentication events matching `m.chen` in this interval |
| VPN-02 | 20:29:50 | `it.santos` | Organization VPN | Successful support-user VPN sign-in from approved gateway |

## E. Asset and policy snapshot

| Record | Detail |
|---|---|
| ASSET-01 | `WIN-FIN-07`: Windows 11; Finance department; assigned to `m.chen` |
| ASSET-02 | `m.chen` is a member of the local Administrators group on `WIN-FIN-07` |
| ASSET-03 | Approved routine remote support uses `192.0.2.55` and requires a support ticket; no ticket data provided in this packet |
| ASSET-04 | External inbound RDP to `WIN-FIN-07` is allowed by an exception rule; business justification not provided |
| ASSET-05 | `203.0.113.77` is not on the published corporate VPN or approved remote support gateway list |
| ASSET-06 | The user's normal work schedule is approximately 09:00–18:00 EST; exceptions are possible |

## Evidence limitations and investigation rules

1. This file is the **entire starting evidence packet**, not a staged sequence of clue drops. You may inspect any section at any time.
2. All evidence is **synthetic** and must be labeled as simulated in any public GitHub report.
3. Event IDs have customary Windows meanings, but process-log and network records cannot independently establish user intent.
4. The presence of a compressed file and an encrypted outbound connection is not proof of successful exfiltration. The flow counts are not verified content inspection.
5. The absence of corroborating logs in this packet does not mean the activity did not happen; record unavailable evidence and confidence limits.
6. Findings must cite the specific record identifiers listed above (for example `SEC-07`, `PS-05`, `FW-03`).
7. No containment/recovery change is to be performed against real computers. Any response plan is a proposed course of action for the scenario.

## Exercises (complete independently)

### Objective 1 — Initial triage
Identify (a) whether the case warrants escalation and your provisional severity, (b) **three evidence-backed suspicious observations**, (c) **one plausible benign explanation or uncertainty**, and (d) the three highest-priority investigative questions. Cite relevant record IDs.

### Objective 2 — Timeline and evidence correlation
Build a timestamped timeline with at least eight significant events. Explain at least two event correlations using shared account, session ID, source address, process lineage, or timing. Separate observations from interpretations.

### Objective 3 — Incident classification and scope
State whether suspected compromise is confirmed, probable, possible, or unsupported on the available evidence. Evaluate signs of data staging and possible transfer separately. Identify known and unknown scope, and list additional evidence that could change your judgment.

### Objective 4 — Response and closure plan
Propose ordered containment, evidence preservation, escalation, eradication, recovery, and validation steps; discuss operational tradeoffs. Write a succinct final case assessment with limitations.

## Proposed portfolio outputs (not yet authored)

- `investigations/04-incident-response.md` — transparent simulated case report, learner's analysis and justifications
- `investigations/evidence/04-simulation/IR-004-case-packet.md` — original fixed case data
- `incident-response/workstation-containment-playbook.md` — concise, reusable proposed response procedure

Do not claim this case packet or the actions it describes are recordings from an actual Wazuh deployment.
