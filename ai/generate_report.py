#!/usr/bin/env python3
import json
import sys
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any, Dict


def slugify(s: str) -> str:
    keep = []
    for ch in s.lower():
        if ch.isalnum():
            keep.append(ch)
        elif ch in (" ", "-", "_"):
            keep.append("-")
    out = "".join(keep)
    while "--" in out:
        out = out.replace("--", "-")
    return out.strip("-")[:60] or "incident"


def load_json(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def executive_md(incident: Dict[str, Any], source_alert: Dict[str, Any]) -> str:
    title = incident.get("title", "Incident")
    severity = incident.get("severity", "unknown")
    summary = incident.get("summary", "")
    fp = incident.get("false_positive_likelihood", "N/A")
    src = source_alert.get("source", "unknown")
    ts = source_alert.get("timestamp", "unknown")

    return f"""# Executive Summary

**Título:** {title}  
**Severidad:** {severity.upper()}  
**Fuente:** {src}  
**Timestamp:** {ts}  
**Prob. falso positivo:** {fp}/100

## Qué ha pasado
{summary}

## Impacto probable
- Riesgo de compromiso o acceso no autorizado.
- Posible impacto en disponibilidad o seguridad.

## Recomendación inmediata
- Revisar el incidente y aplicar las acciones técnicas recomendadas.
"""


def technical_md(incident: Dict[str, Any], source_alert: Dict[str, Any]) -> str:
    title = incident.get("title", "Incident")
    severity = incident.get("severity", "unknown")
    summary = incident.get("summary", "")
    rationale = incident.get("rationale", "")
    actions = incident.get("recommended_actions", [])
    ioc = incident.get("ioc", {})
    fp = incident.get("false_positive_likelihood", "N/A")

    def bullet_list(items):
        if not items:
            return "- (sin datos)"
        return "\n".join([f"- {x}" for x in items])

    return f"""# Technical Report

## Clasificación
- **Título:** {title}
- **Severidad:** {severity}
- **Probabilidad de falso positivo:** {fp}/100

## Resumen técnico
{summary}

## Justificación
{rationale}

## IOCs
- **IPs:** {", ".join(ioc.get("ips", [])) or "(vacío)"}
- **Domains:** {", ".join(ioc.get("domains", [])) or "(vacío)"}
- **Hashes:** {", ".join(ioc.get("hashes", [])) or "(vacío)"}
- **URLs:** {", ".join(ioc.get("urls", [])) or "(vacío)"}

## Acciones recomendadas
{bullet_list(actions)}

## Alerta original
```json
{json.dumps(source_alert, ensure_ascii=False, indent=2)}
"""

def main() -> None:
    if len(sys.argv) != 3:
        print(
            "Uso: python3 ai/generate_report.py <samples/alert.json> <reports_dir>",
            file=sys.stderr,
        )
        sys.exit(1)

    alert_path = sys.argv[1]
    reports_dir = Path(sys.argv[2]).expanduser().resolve()
    reports_dir.mkdir(parents=True, exist_ok=True)

    analyze_cmd = ["python3", "ai/analyze_alert.py", alert_path]
    output = subprocess.check_output(
        analyze_cmd, text=True, stderr=subprocess.STDOUT
    )
    incident = json.loads(output)

    source_alert = load_json(alert_path)

    timestamp = datetime.utcnow().strftime("%Y%m%d-%H%M%SZ")
    base_name = f"{timestamp}-{slugify(incident.get('title', 'incident'))}"

    (reports_dir / f"{base_name}.incident.json").write_text(
        json.dumps(incident, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    write(
        reports_dir / f"{base_name}.executive.md",
        executive_md(incident, source_alert),
    )
    write(
        reports_dir / f"{base_name}.technical.md",
        technical_md(incident, source_alert),
    )

    print(f"OK -> {reports_dir}/{base_name}.*")
if __name__ == "__main__":
    main()

