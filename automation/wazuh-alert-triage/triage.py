import argparse
import json
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "alerts.jsonl"

def load_alerts(file_path):
    """Read Wazuh alerts from a JSONL file."""
    alerts = []

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return alerts

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                alert = json.loads(line)
                if not isinstance(alert, dict):
                    raise ValueError("Alert must be a JSON object")
                alerts.append(alert)
            except (json.JSONDecodeError, ValueError) as error:
                print(f"Invalid alert on line {line_number}: {error}")

    return alerts


def analyze_alerts(alerts):
    """Summarize alert severity and detection rules."""
    severity_counts = Counter()
    rule_counts = Counter()
    event_counts = Counter()

    for alert in alerts:
        rule = alert.get("rule", {})

        severity = rule.get("level", "Unknown")
        rule_id = rule.get("id", "Unknown")

        severity_counts[severity] += 1
        rule_counts[rule_id] += 1
        windows = alert.get("data", {}).get("win", {})
        system = windows.get("system", {})
        event_id = system.get("eventID", "Unknown")
        event_counts[event_id] += 1

    print("\n=== WAZUH ALERT TRIAGE SUMMARY ===")
    print(f"Total alerts: {len(alerts)}")

    print("\nAlerts by severity:")
    for level, count in sorted(
        severity_counts.items(), key=lambda item: int(item[0])
        if str(item[0]).isdigit() else -1
    ):
        print(f"  Level {level}: {count}")

    print("\nMost frequent detection rules:")
    for rule_id, count in rule_counts.most_common(5):
        description = next(
            (
                alert.get("rule", {}).get("description", "Unknown")
                for alert in alerts
                if alert.get("rule", {}).get("id") == rule_id
            ),
            "Unknown"
        )

        print(f"  Rule {rule_id}: {count} alerts")
        print(f"    Description: {description}")

    print("\nWindows Event IDs:")
    for event_id, count in event_counts.most_common():
        print(f"  Event ID {event_id}: {count}")


    print("\n=== PRIORITY ALERTS (LEVEL 8+) ===")

    priority_alerts = [
        alert for alert in alerts
        if int(alert.get("rule", {}).get("level", 0)) >= 8
    ]

    priority_alerts.sort(
        key=lambda alert: int(alert["rule"]["level"]),
        reverse=True
    )

    if not priority_alerts:
        print("No priority alerts found.")
    else:
        for alert in priority_alerts:
            rule = alert.get("rule", {})
            print(f"\nTimestamp: {alert.get('timestamp')}")
            print(f"Level: {rule.get('level')}")
            print(f"Rule: {rule.get('id')}")
            print(f"Description: {rule.get('description')}")

def generate_report(alerts):
    """Generate a Markdown report from Wazuh alerts."""
    report_dir = BASE_DIR / "reports"
    report_dir.mkdir(exist_ok=True)

    report_path = report_dir / "wazuh-triage-report.md"

    severity_counts = Counter(
        str(alert.get("rule", {}).get("level", "Unknown"))
        for alert in alerts
    )

    rule_counts = Counter(
        str(alert.get("rule", {}).get("id", "Unknown"))
        for alert in alerts
    )

    priority_alerts = sorted(
        [
            alert for alert in alerts
            if int(alert.get("rule", {}).get("level", 0)) >= 8
        ],
        key=lambda alert: int(alert["rule"]["level"]),
        reverse=True
    )

    lines = [
        "# Wazuh Alert Triage Report",
        "",
        "## Summary",
        "",
        f"- Total alerts analyzed: {len(alerts)}",
        f"- Priority alerts (Level 8+): {len(priority_alerts)}",
        "",
        "## Alerts by Severity",
        "",
    ]

    for level, count in sorted(
        severity_counts.items(),
        key=lambda item: int(item[0])
        if item[0].isdigit() else -1
    ):
        lines.append(f"- Level {level}: {count}")

    lines.extend(["", "## Most Frequent Detection Rules", ""])

    for rule_id, count in rule_counts.most_common(5):
        lines.append(f"- Rule {rule_id}: {count} alerts")

    lines.extend(["", "## Priority Alerts", ""])

    if not priority_alerts:
        lines.append("No priority alerts found.")

    for alert in priority_alerts:
        rule = alert.get("rule", {})

        lines.extend([
            f"### Rule {rule.get('id', 'Unknown')}",
            "",
            f"- Timestamp: {alert.get('timestamp', 'Unknown')}",
            f"- Severity: {rule.get('level', 'Unknown')}",
            f"- Description: {rule.get('description', 'Unknown')}",
            ""
        ])

    lines.extend([
        "## Limitations",
        "",
        "- This report uses a sanitized sample of Wazuh alerts.",
        "- The sample is not representative of all lab activity.",
        "- Severity alone does not confirm malicious activity.",
        "- Account and source-IP correlation is not available "
        "in this reduced dataset.",
        ""
    ])

    report_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"\nReport generated: {report_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Analyze Wazuh JSONL alerts and generate a triage report."
    )

    parser.add_argument(
        "--input",
        type=Path,
        default=DATA_FILE,
        help="Path to the Wazuh JSONL alert file."
    )

    args = parser.parse_args()

    alerts = load_alerts(args.input)
    analyze_alerts(alerts)
    generate_report(alerts)


if __name__ == "__main__":
    main()
