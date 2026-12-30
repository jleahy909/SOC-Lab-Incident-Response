
# SOC Lab - Infrastructure Setup & Configuration

## 1. Overview

This document describes the deployment and configuration of my Security Operations Center (SOC) lab using Wazuh SIEM, Oracle VirtualBox, and a Windows 11 endpoint.

The environment was designed to provide hands-on experience with centralized security monitoring, virtualization, network configuration, Linux administration, and endpoint telemetry collection.

## 2. Lab Environment

### Hardware & Virtualization

The SOC lab is hosted on a Windows computer with 32 GB of RAM and over 500 GB of available storage at the start of deployment.

Oracle VirtualBox is used to host the Wazuh server.

| Component | Configuration |
|---|---|
| Virtualization | Oracle VirtualBox |
| SIEM | Wazuh 4.14.11 |
| Wazuh Server OS | Linux (Wazuh virtual appliance) |
| Server RAM | 8 GB |
| Virtual CPUs | 4 |
| Network Mode | NAT |
| Monitored Endpoint | Windows 11 |
| Endpoint Agent | Wazuh 4.14.11 |

## 3. Network Architecture

### Architecture Overview

The Wazuh server runs as a Linux virtual machine using VirtualBox NAT networking.

The Windows host communicates with the virtual machine using localhost port forwarding.

This approach allows the Wazuh server to access network resources while limiting inbound connections through the forwarded ports to the local Windows host.

### Port Forwarding Configuration

| Service | Host IP | Host Port | Guest IP | Guest Port | Protocol |
|---|---|---|---|---|---|
| Wazuh Dashboard | 127.0.0.1 | 8443 | 10.0.2.15 | 443 | TCP |
| Wazuh Agent | 127.0.0.1 | 1514 | 10.0.2.15 | 1514 | TCP |
| Agent Enrollment | 127.0.0.1 | 1515 | 10.0.2.15 | 1515 | TCP |
| SSH | 127.0.0.1 | 2222 | 10.0.2.15 | 22 | TCP |

### Networking Concepts

**NAT (Network Address Translation)**

VirtualBox NAT allows the Wazuh virtual machine to initiate outbound network connections through the Windows host without appearing as a separate device directly accessible on the physical network.

**Port Forwarding**

Port forwarding maps selected ports on the Windows host to services inside the Linux virtual machine.

Binding the host ports to `127.0.0.1` limits access through these forwarding rules to the Windows host itself.

**SSH (Secure Shell)**

SSH was configured to allow remote administration of the Linux server through Windows PowerShell.

The SSH forwarding rule maps Windows port `2222` to Linux port `22`.

### Architecture Diagram


### Architecture Diagram

```mermaid
flowchart TB
    subgraph Host["Windows 11 Host"]
        Agent["Wazuh Windows Agent"]
        Browser["Web Browser"]
        Terminal["PowerShell / SSH Client"]

        subgraph VM["VirtualBox NAT — Wazuh Linux VM"]
            Manager["Wazuh Manager"]
            Indexer["Wazuh Indexer"]
            Dashboard["Wazuh Dashboard"]
        end
    end

    Agent -->|"TCP 1514 / Agent events"| Manager
    Browser -->|"HTTPS 127.0.0.1:8443 → 443"| Dashboard
    Terminal -->|"SSH 127.0.0.1:2222 → 22"| VM
    Manager --> Indexer
    Dashboard --> Indexer
```



### Network Configuration Evidence

The following screenshot documents the VirtualBox NAT port forwarding configuration used to access the Wazuh virtual machine from the Windows host.

![VirtualBox NAT port forwarding configuration](evidence/virtualbox-nat-port-forwarding.png)


## 4. Wazuh Server Deployment

### Installation

Downloaded the official Wazuh 4.14.11 virtual appliance and imported it into Oracle VirtualBox.

Configured the virtual machine with 8 GB RAM, 4 virtual CPUs, and NAT networking.

### Service Verification

Verified that the three primary Wazuh components were running on the Linux virtual machine.

**Wazuh Manager**

```bash
sudo systemctl is-active wazuh-manager
```

Expected and observed result:

```text
active
```

**Wazuh Dashboard**

```bash
sudo systemctl is-active wazuh-dashboard
```

Expected and observed result:

```text
active
```

**Wazuh Indexer**

```bash
sudo systemctl is-active wazuh-indexer
```

Expected and observed result:

```text
active
```

All three services were confirmed active during the infrastructure validation process.

### Server IP Verification

Checked the virtual machine's network address using:

```bash
ip -4 addr show eth0
```

Confirmed the VM was assigned `10.0.2.15`.

### Dashboard Access

Configured VirtualBox port forwarding to access the Wazuh dashboard from the Windows host.

**Dashboard URL:**

```text
https://127.0.0.1:8443
```

The dashboard was successfully accessed through HTTPS from the Windows host.
## 5. Access Control & Security

### Credential Management

Changed the default Linux account password and Wazuh dashboard administrator password.

The Wazuh password-management utility was used to generate a new administrator password.

Passwords are not included in the public repository.

### Remote Administration

Configured SSH access using VirtualBox NAT port forwarding.

Connected to the Wazuh Linux server through Windows PowerShell:

```powershell
ssh -p 2222 wazuh-user@127.0.0.1
```

This provides command-line administration without requiring direct interaction with the VirtualBox console.

## 6. Windows Endpoint Monitoring

### Agent Installation

Installed Wazuh Agent 4.14.11 on the Windows 11 host.

Configured the agent to communicate with the Wazuh Manager through `127.0.0.1`.

**Agent Name:** `Windows-SOC-Lab-New`

**Agent Group:** `default`

### Service Verification

Verified the Wazuh Windows service using PowerShell:

```powershell
Get-Service -Name WazuhSvc
```

Started the service using:

```powershell
Start-Service -Name WazuhSvc
```

Confirmed that the service was running.

### Agent Registration

Verified the agent appeared in the Wazuh Endpoints dashboard.

The agent initially displayed a Pending status before transitioning to Active.

This confirmed successful enrollment and communication with the Wazuh Manager.

### Event Collection

Opened Wazuh Threat Hunting and verified that security events were being collected from `Windows-SOC-Lab-New`.

The initial monitoring session displayed 605 matching events, including:

- Wazuh agent startup and shutdown events
- Windows endpoint activity
- Security Configuration Assessment (SCA) results
- CIS Windows 11 benchmark findings

These events demonstrate centralized collection and analysis of Windows security telemetry.


### Endpoint Monitoring Evidence

The Windows 11 endpoint was enrolled in Wazuh and confirmed to be actively communicating with the manager.

The screenshot below shows agent `Windows-SOC-Lab-New` (ID `001`) with an Active status and Wazuh agent version 4.14.11.

![Active Windows Wazuh agent](evidence/wazuh-windows-agent-active.png)


### Windows Event Collection Verification

Wazuh Threat Hunting confirmed that the Windows endpoint was actively sending security monitoring events to the manager.

The dashboard returned 324 matching alerts within the selected 24-hour period. The displayed events included registry-monitoring alerts with Wazuh Rules 751 and 597 at Level 5.

![Windows endpoint event collection in Wazuh](evidence/wazuh-windows-event-collection.png)

## 7. Troubleshooting

### Issue 1 - API Connection Errors

**Problem:**

The Wazuh dashboard intermittently displayed:

```text
[API connection] No API available to connect
```

**Investigation:**

Verified that the Wazuh Manager service was running and the API was listening on TCP port `55000`.

Tested the API using:

```bash
curl -k -i https://127.0.0.1:55000/
```

The API returned HTTP 401 Unauthorized, confirming that the endpoint was responding but required authentication.

**Resolution:**

The dashboard subsequently established an API connection without additional configuration changes.

The exact underlying cause was not confirmed.

### Issue 2 - Dashboard HTTP 500 Error

**Problem:**

After changing the administrator password, the dashboard temporarily returned HTTP 500 Internal Server Error.

**Investigation:**

Reviewed Wazuh Dashboard logs and identified an authentication exception.

Verified that the Indexer service was active and that dashboard authentication settings were stored in its keystore.

**Resolution:**

A fresh browser session allowed successful login, and the dashboard subsequently became accessible.

No definitive root cause was established.

### Issue 3 - SSH Connection Refused

**Problem:**

The initial SSH connection attempt returned a connection refused error.

**Investigation:**

Verified that the Linux SSH service was active:

```bash
sudo systemctl is-active sshd
```

Tested the forwarded port from Windows:

```powershell
Test-NetConnection 127.0.0.1 -Port 2222
```

**Resolution:**

After confirming the forwarded port was reachable, the SSH connection succeeded.

## 8. Validation Results

| Component | Validation | Result |
|---|---|---|
| Wazuh Manager | Linux systemctl | Successful |
| Wazuh Dashboard | Browser access | Successful |
| Wazuh Indexer | Linux systemctl | Successful |
| Wazuh API | HTTPS response | Successful |
| SSH | Windows PowerShell connection | Successful |
| Windows Agent | Windows service status | Running |
| Agent Enrollment | Wazuh Endpoints dashboard | Active |
| Event Collection | Wazuh Threat Hunting | Verified |

## 9. Lessons Learned

This deployment provided practical experience with:

- Deploying Linux-based security infrastructure using virtualization
- Configuring NAT networking and localhost port forwarding
- Managing Linux system services
- Administering remote Linux systems through SSH
- Understanding the relationship between Wazuh's Manager, Indexer, Dashboard, and API
- Installing and verifying Windows monitoring agents
- Diagnosing application errors using service status checks and logs
- Validating security event collection through a SIEM

## 10. Supporting Evidence

The following screenshots document the configuration and validation of the Wazuh SOC lab infrastructure.

| Evidence | Description |
|---|---|
| [VirtualBox NAT Port Forwarding](evidence/virtualbox-nat-port-forwarding.png) | Documents the NAT forwarding rules used for Wazuh agent communication, enrollment, dashboard access, and SSH administration. |
| [Windows Agent Connectivity](evidence/wazuh-windows-agent-active.png) | Confirms that the Windows 11 endpoint was enrolled in Wazuh and reporting an Active status. |
| [Windows Event Collection](evidence/wazuh-windows-event-collection.png) | Shows Wazuh Threat Hunting displaying 324 matching endpoint alerts within the selected 24-hour period. |

These screenshots demonstrate infrastructure configuration, endpoint connectivity, and successful alert collection.

The screenshots were reviewed to ensure that credentials, authentication tokens, and unnecessary personal information were not exposed.