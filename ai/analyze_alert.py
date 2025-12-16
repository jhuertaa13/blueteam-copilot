#!/usr/bin/env python3
import json
import sys
from typing import Any, Dict
import requests

MODEL = "llama3.1:8b"
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"

SYSTEM_PROMPT = """\
Eres un analista SOC senior (Blue Team). Convierte alertas técnicas en incidentes accionables.
Devuelve JSON ESTRICTO y SOLO JSON con estas claves exactas:

title: string
severity: one of ["low","medium","high","critical"]
summary: string (2-4 frases)
ioc: object { ips:[], domains:[], hashes:[], urls:[] } (arrays aunque estén vacíos)
recommended_actions: array (3-7 items)
false_positive_likelihood: integer 0-100
rationale: string (2-3 frases)

No inventes IOCs. Si faltan datos, indícalo en summary y ajusta severidad.
"""

def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python3 ai/analyze_alert.py samples/alert.json", file=sys.stderr)
        sys.exit(1)

    alert_path = sys.argv[1]
    try:
        with open(alert_path, "r", encoding="utf-8") as f:
            alert: Dict[str, Any] = json.load(f)
    except Exception as e:
        print(f"Error leyendo JSON: {e}", file=sys.stderr)
        sys.exit(2)

    payload = {
        "model": MODEL,
        "format": "json",          # <-- clave: fuerza salida JSON válida
        "stream": False,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "ALERTA (JSON):\n" + json.dumps(alert, ensure_ascii=False, indent=2)}
        ],
    }

    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=120)
        r.raise_for_status()
        data = r.json()
        content = data["message"]["content"]

        # content ya debería ser JSON estricto por format:"json"
        parsed = json.loads(content)
        print(json.dumps(parsed, ensure_ascii=False, indent=2))

    except requests.RequestException as e:
        print(f"Error llamando a Ollama API: {e}", file=sys.stderr)
        sys.exit(3)
    except Exception as e:
        print(f"Error procesando respuesta del modelo: {e}", file=sys.stderr)
        print("Respuesta cruda:", content if "content" in locals() else "", file=sys.stderr)
        sys.exit(4)

if __name__ == "__main__":
    main()

