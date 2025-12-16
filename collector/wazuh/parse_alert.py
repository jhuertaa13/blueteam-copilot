#!/usr/bin/env python3
import json
import sys
from typing import Any, Dict


def pick(d: Dict[str, Any], keys, default=None):
    """Devuelve el primer valor existente para una lista de keys."""
    for k in keys:
        if k in d and d[k] not in (None, "", []):
            return d[k]
    return default


def normalize_wazuh_alert(alert: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convierte una alerta 'típica' de Wazuh a un formato normalizado compatible con ai/analyze_alert.py
    """
    rule = alert.get("rule", {}) if isinstance(alert.get("rule"), dict) else {}

    # timestamp suele venir como "timestamp" o "@timestamp"
    ts = pick(alert, ["timestamp", "@timestamp"], "unknown")

    agent = alert.get("agent", {}) if isinstance(alert.get("agent"), dict) else {}
    manager = alert.get("manager", {}) if isinstance(alert.get("manager"), dict) else {}

    # Algunos campos comunes
    agent_name = pick(agent, ["name", "id"], "unknown-agent")
    agent_ip = pick(agent, ["ip"], None)

    rule_id = pick(rule, ["id"], "unknown")
    rule_level = pick(rule, ["level"], None)
    rule_desc = pick(rule, ["description"], "Wazuh alert")

    # data suele incluir detalles (por ejemplo srcip, user, etc.)
    data = alert.get("data", {}) if isinstance(alert.get("data"), dict) else {}

    # intentamos localizar IP de origen
    src_ip = pick(data, ["srcip", "src_ip", "srcIp", "client_ip", "ip"], None)
    user = pick(data, ["user", "username"], None)
    service = pick(data, ["service", "program", "app"], None)

    normalized = {
        "source": "wazuh",
        "timestamp": ts,
        "agent": agent_name,
        "rule": {
            "id": str(rule_id),
            "level": rule_level,
            "description": rule_desc,
        },
        "data": {
            "agent_ip": agent_ip,
            "src_ip": src_ip,
            "user": user,
            "service": service,
        },
        # guardamos el evento original por trazabilidad
        "raw": alert,
    }

    return normalized


def main() -> None:
    if len(sys.argv) != 3:
        print("Uso: python3 collector/wazuh/parse_alert.py <input_alert.json> <output_normalized.json>", file=sys.stderr)
        sys.exit(1)

    in_path = sys.argv[1]
    out_path = sys.argv[2]

    with open(in_path, "r", encoding="utf-8") as f:
        alert = json.load(f)

    normalized = normalize_wazuh_alert(alert)

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(normalized, f, ensure_ascii=False, indent=2)

    print(f"OK -> {out_path}")


if __name__ == "__main__":
    main()

