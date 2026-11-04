
#  SOC Lab & Incident Response

A hands-on Security Operations Center (SOC) lab focused on security monitoring, threat detection, log analysis, and incident response using Wazuh SIEM.

---

##  Project Overview

This project is a hands-on Security Operations Center (SOC) lab designed to develop practical experience in security monitoring, threat detection, log analysis, and incident response.

The lab uses **Wazuh SIEM** to collect and analyze security events from a Windows 11 endpoint monitored by a Linux-based Wazuh server.

The objective is to build a functional SOC environment capable of detecting suspicious activity, investigating security alerts, and documenting security incidents using real-world cybersecurity methodologies.

##  Technologies Used

| Technology | Purpose |
|---|---|
| Wazuh 4.14.9 | SIEM and endpoint security monitoring |
| Oracle VirtualBox | Virtualization and network configuration |
| Linux | Hosting the Wazuh server |
| Windows 11 | Monitored endpoint |
| PowerShell | Agent installation and troubleshooting |

*Additional technologies will be documented as they are implemented.*

##  Lab Architecture

### Environment Overview

The lab consists of a Wazuh SIEM server running inside an Oracle VirtualBox virtual machine and a Windows 11 endpoint running the Wazuh monitoring agent.

**Wazuh Server Configuration**
- Virtualization platform - Oracle VirtualBox
- Memory allocation - 8 GB RAM
- CPU allocation - 4 virtual CPUs
- Networking - NAT
- SIEM components - Wazuh Manager, Indexer, and Dashboard

**Windows Endpoint Configuration**
- Operating system - Windows 11 Home
- Monitoring software - Wazuh Agent 4.14.9
- Agent name - Windows-SOC-Lab
- Agent status - Successfully enrolled and connected

### Network Configuration

VirtualBox NAT networking was configured to allow communication between the Windows endpoint and the Wazuh server while restricting forwarded services to the local host.

| Service | Host Port | Guest Port | Protocol |
|---|---|---|---|
| Wazuh Dashboard | 8443 | 443 | TCP |
| Agent Communication | 1514 | 1514 | TCP |
| Agent Enrollment | 1515 | 1515 | TCP |

All port forwarding rules were bound to `127.0.0.1` on the Windows host.

### Architecture Diagram

> **TO ADD:** Network architecture diagram showing the Windows endpoint, VirtualBox NAT, Wazuh server, and communication ports.

##  Implementation & Configuration

### 4.1 Wazuh Server Deployment

Deployed the official Wazuh 4.14.9 virtual appliance using Oracle VirtualBox.

Configured the virtual machine with 8 GB of RAM, 4 virtual CPUs, and NAT networking. Verified that the Wazuh Manager and Dashboard services were running using Linux `systemctl` commands.

Configured local port forwarding to access the Wazuh dashboard from the Windows host.

Changed the default Linux account and Wazuh dashboard administrator passwords.

### 4.2 Windows Agent Deployment

Installed the Wazuh Windows agent and configured it to communicate with the Wazuh Manager through local NAT port forwarding.

The initial installation failed with Windows Installer error **1603**. Investigation of the MSI installation logs identified error **1925**, indicating insufficient installation privileges.

Resolved the issue by running PowerShell with administrator privileges and reinstalling the agent.

Successfully started the Wazuh service and verified that the Windows endpoint appeared as **Active** in the Wazuh dashboard.

### 4.3 Endpoint Monitoring Verification

Verified that Wazuh successfully collected and displayed Windows security events.

Accessed the Threat Hunting dashboard to review event descriptions, rule severity levels, authentication events, and Windows service activity.

Confirmed the environment was generating security alerts that could be examined through the Wazuh interface.

### Implementation Screenshots

> **TO ADD:** Screenshots showing the Wazuh dashboard, active Windows agent, network configuration, and event collection.

##  Threat Detection & Security Investigations

> **TO COMPLETE:** Add documented investigations as they are performed.

### Investigation 1 - Windows Service Configuration Change

**Objective:** Investigate a Windows service startup configuration change detected by Wazuh.

**Detection:** Wazuh Rule 61104 - Service startup type was changed.

**Evidence and Analysis:**

> **TO COMPLETE:** Record the Windows Event ID, affected service, event details, investigation process, and evidence.

**Findings:**

> **TO COMPLETE:** Explain whether the activity was legitimate or suspicious and why.

**Supporting Screenshots:**

> **TO ADD:** Investigation screenshots.

### Investigation 2 - To Be Determined

> **TO COMPLETE:** Add the second controlled security investigation.

### Investigation 3 - To Be Determined

> **TO COMPLETE:** Add the third controlled security investigation.

##  Custom Detection Rules

> **TO COMPLETE:** Document custom Wazuh detection rules developed during the project.

For each detection rule, document:

- Detection objective
- Rule logic and configuration
- Testing methodology
- Alerts generated
- False-positive considerations
- Relevant MITRE ATT&CK techniques

##  Python Security Automation

> **TO COMPLETE:** Document Python scripts developed to assist with log analysis, alert processing, or incident investigation.

### Automation Tool 1 - To Be Determined

**Purpose:**

> **TO COMPLETE**

**Implementation:**

> **TO COMPLETE**

**Results:**

> **TO COMPLETE**

##  Incident Response Reports

> **TO COMPLETE:** Add formal reports based on completed security investigations.

Each report will contain:

1. Incident summary
2. Detection and initial triage
3. Evidence collected
4. Timeline of events
5. Investigation findings
6. Impact and severity assessment
7. Remediation recommendations
8. Lessons learned

##  Skills Demonstrated

### Infrastructure & Systems

- Virtual machine deployment and configuration
- Windows and Linux system administration
- NAT networking and port forwarding
- Service management and troubleshooting

### Security Operations

- Wazuh SIEM deployment and configuration
- Windows endpoint monitoring
- Security event collection and analysis
- SIEM dashboard navigation and alert inspection

### Technical Troubleshooting

- Windows Installer log analysis
- MSI installation error diagnosis
- PowerShell administrative operations
- Windows service installation and verification

> **TO ADD:** Additional technical skills after completing security investigations, custom detection rules, and Python automation.

##  Key Takeaways

> **TO COMPLETE:** Summarize the most important technical concepts learned, challenges encountered, and security skills developed throughout the project.

---

##  Disclaimer

All security testing is conducted on systems I own or am explicitly authorized to use. Any simulated suspicious activity will be performed within a controlled lab environment.
