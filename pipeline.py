#!/usr/bin/env python3
import sys
import subprocess
from pathlib import Path

def run(cmd):
    print(f"[+] Ejecutando: {' '.join(cmd)}")
    subprocess.check_call(cmd)

def main():
    if len(sys.argv) != 4:
        print(
            "Uso: python3 pipeline.py <wazuh|openvas> <alert_raw.json> <reports_dir>",
            file=sys.stderr
        )
        sys.exit(1)

    source = sys.argv[1]
    raw_alert = sys.argv[2]
    reports_dir = sys.argv[3]

    normalized = "samples/_normalized.json"

    if source == "wazuh":
        run([
            "python3",
            "collector/wazuh/parse_alert.py",
            raw_alert,
            normalized
        ])
    elif source == "openvas":
        run([
            "cp",
            raw_alert,
            normalized
        ])
    else:
        print("Fuente no soportada. Usa 'wazuh' u 'openvas'")
        sys.exit(1)

    run([
        "python3",
        "ai/analyze_alert.py",
        normalized
    ])

    run([
        "python3",
        "ai/generate_report.py",
        normalized,
        reports_dir
    ])

    print("\n✅ Pipeline completado correctamente")

if __name__ == "__main__":
    main()

