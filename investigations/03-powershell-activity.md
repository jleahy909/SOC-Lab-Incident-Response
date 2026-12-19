# Investigation 03 - Suspicious PowerShell Activity

## 1. Objective

Investigate PowerShell script execution using Windows Event Viewer and Wazuh SIEM, identify gaps in existing detection coverage, and develop a custom Wazuh rule to detect dynamic PowerShell execution.

## 2. Environment

- Operating System: Windows 11
- SIEM: Wazuh
- Endpoint Agent: Windows-SOC-Lab-New
- Event Channel: Microsoft-Windows-PowerShell/Operational
- Windows Event ID: 4104
- Custom Detection Rule: 100101
- Detection Severity: Level 8

## 3. Detection Hypothesis

PowerShell commands using `Invoke-Expression` may warrant investigation because they execute dynamically supplied code.

A custom Wazuh detection should identify script blocks containing `Invoke-Expression` while avoiding alerts for ordinary PowerShell commands that do not use that execution method.

The presence of `Invoke-Expression` is not sufficient to confirm malicious activity.

## 4. Logging and Telemetry Configuration

PowerShell Script Block Logging was enabled on the Windows endpoint to capture executed PowerShell code in Event ID 4104.

The following Windows Event Channel was added to the Wazuh agent configuration:

```xml
<localfile>
  <location>Microsoft-Windows-PowerShell/Operational</location>
  <log_format>eventchannel</log_format>
</localfile>
```

The agent configuration was validated, and the Wazuh Windows agent was restarted.

Windows Event Viewer confirmed that PowerShell commands were being recorded. Wazuh also successfully received PowerShell Operational events.

## 5. Initial Detection Assessment

A controlled PowerShell test was performed using `Invoke-Expression` to execute a harmless `Write-Output` command.

Windows Event Viewer recorded the activity as Event ID 4104, including the `Invoke-Expression` instruction and the dynamically executed command.

No matching Wazuh alert was observed for the initial test during the relevant time window.

This identified a gap in the observed alert coverage for our test scenario. It did not establish that the event had failed to reach the Wazuh manager.

## 6. Custom Detection Rule

Custom Wazuh Rule `100101` was developed to detect script blocks containing `Invoke-Expression`.

The rule:

- Uses existing Wazuh PowerShell detection Rule `91802` as its parent.
- Inspects the `win.eventdata.scriptBlockText` field.
- Matches the full `Invoke-Expression` cmdlet name using a case-insensitive regular expression.
- Generates a Level 8 alert when the rule conditions match.

The configuration was validated using `wazuh-analysisd -t`, and the Wazuh manager was restarted successfully.

## 7. Detection Testing

### Positive Test

The following harmless PowerShell commands were executed:

```powershell
$command = 'Write-Output "SOC-LAB-INV03-RULE-100101-TEST"'
Invoke-Expression $command
```

**Expected:** Wazuh generates Rule 100101 at Level 8.

**Observed:** Wazuh successfully generated Rule 100101, with the description "PowerShell dynamic execution using Invoke-Expression detected."

**Result:** Pass.

### Negative-Control Test

A standard PowerShell command was executed without dynamic execution:

```powershell
Write-Output "SOC-LAB-INV03-NEGATIVE-CONTROL"
```

Windows Event Viewer recorded the activity as Event ID 4104 at approximately 7:15 PM on December 18, 2026.

A Wazuh search covering the negative-control period found no new Rule 100101 alerts.

**Expected:** No new Rule 100101 alert.

**Observed:** No new Rule 100101 alert.

**Result:** Pass.

## 8. Detection Limitations

The detection rule successfully identified the tested `Invoke-Expression` activity, but it has limitations:

- Legitimate PowerShell scripts using `Invoke-Expression` may trigger alerts.
- Other dynamic execution methods or aliases may not match the rule.
- Script Block Logging must be enabled and collected for the detection to work.
- The rule identifies potentially suspicious behavior but cannot independently determine malicious intent.
- Further testing would be required before deploying the rule in a production environment.

## 9. Supporting Evidence

### PowerShell Logging Verification

Windows Event ID 4104 confirms that PowerShell Script Block Logging was enabled and recording script content.

![PowerShell Event ID 4104 baseline](evidence/windows-powershell-4104-baseline.png)

### Dynamic PowerShell Execution

Windows recorded the command executed through `Invoke-Expression`.

![Dynamic PowerShell execution](evidence/windows-powershell-dynamic-execution.png)

A separate Event ID 4104 record captured the `Invoke-Expression` instruction itself.

![Invoke-Expression execution](evidence/windows-powershell-invoke-expression.png)

### Successful Custom Detection

Wazuh generated Rule 100101 at Level 8 after detecting `Invoke-Expression` in PowerShell script block text.

![Wazuh PowerShell Rule 100101](evidence/wazuh-powershell-rule-100101.png)

### Negative-Control Test

Windows Event Viewer recorded the ordinary PowerShell command without dynamic execution.

![Windows negative-control event](evidence/windows-powershell-negative-control.png)

During the corresponding test period, Wazuh generated no new Rule 100101 alerts.

![Wazuh negative-control results](evidence/wazuh-powershell-negative-control.png)

## 10. Detection Rule

The custom Wazuh detection rule developed for this investigation is available here:

[PowerShell Invoke-Expression Detection Rule](../detection-rules/powershell-invoke-expression.xml)

## 11. Final Assessment

**Classification:** Benign — Authorized Security Testing

### Investigation Summary

A controlled PowerShell execution test was conducted to evaluate Windows Script Block Logging and Wazuh's ability to identify potentially suspicious PowerShell behavior.

Windows Event Viewer successfully recorded the activity using Event ID 4104.

During the initial test, no corresponding Wazuh alert was observed. A custom detection rule, ID 100101, was subsequently developed to identify PowerShell script blocks containing `Invoke-Expression`.

The rule was validated and activated successfully.

### Detection Results

The positive test generated a Level 8 Wazuh alert when `Invoke-Expression` was executed.

The negative-control test demonstrated that an ordinary `Write-Output` command did not generate a new Rule 100101 alert.

Both tests produced the expected results.

### Security Assessment

The observed activity was authorized and deliberately generated for security testing.

Although `Invoke-Expression` can be used in malicious PowerShell scripts, its presence alone does not establish malicious intent.

Additional evidence, such as the initiating process, execution context, subsequent activity, and known administrative behavior, would be required to assess a real-world alert.

### Lessons Learned

- Enabled and validated PowerShell Script Block Logging.
- Investigated Event ID 4104 in Windows Event Viewer.
- Configured Wazuh to collect PowerShell Operational events.
- Evaluated existing PowerShell detection coverage.
- Developed and validated a custom Wazuh detection rule.
- Performed positive and negative-control testing.
- Documented technical findings and supporting evidence.

### Investigation Outcome

**Status:** Completed

The investigation successfully demonstrated endpoint telemetry collection, PowerShell activity analysis, custom detection development, and controlled detection validation.
