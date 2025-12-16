# BlueTeam Copilot – Automated Incident Analysis with Local AI

## Descripción
**BlueTeam Copilot** es un sistema automatizado de análisis de incidentes de ciberseguridad diseñado para equipos Blue Team.

El proyecto permite **normalizar alertas de distintas fuentes**, analizarlas mediante **IA local (LLM)** y generar **informes ejecutivos y técnicos** listos para su uso en entornos profesionales.

Todo el proceso se ejecuta **sin dependencias cloud**, priorizando privacidad, control y reproducibilidad.

---

## Problema que resuelve
En muchos entornos de seguridad:
- Las alertas llegan en formatos distintos
- El análisis manual consume mucho tiempo
- Los informes no están estandarizados
- Las herramientas generan ruido, pero no contexto

Este proyecto automatiza el proceso completo:
**alerta → análisis → decisión → informe**

---

## Arquitectura del sistema

1. **Collector**
   - Normaliza alertas de distintas fuentes (Wazuh, OpenVAS)
2. **AI Analyzer**
   - Analiza el incidente con IA local (Ollama / LLM)
   - Determina severidad, IOCs, acciones recomendadas
3. **Report Generator**
   - Genera informes:
     - Executive Summary
     - Technical Report
4. **Pipeline automático**
   - Todo el flujo se ejecuta con un solo comando

---

## ecnologías utilizadas
- Python 3
- Ollama (LLM local)
- JSON / Markdown
- Linux (Ubuntu / WSL)
- Conceptos Blue Team / SOC

---

## Uso rápido (Pipeline completo)

```bash
python3 pipeline.py wazuh samples/wazuh_raw_sample.json reports

