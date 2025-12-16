# Dev Log -BlueTeam Copilot

## Día 1 - Entorno base
	- Instalado WSL2 en Windows 11
	- Instalado Ubuntu 24.04 LTS (WSL)
	- Actualizado el sistema e instaladas dependencias base (curl, git, certificados)
	- Instalado Docker Engine + Docker Compose
	- Verificación: 'docker run hello-world' OK
## IA Local
	- Instalación de Ollama como motor de IA local
	- Descarga del modelo llama3.1:8b
	- Verificación de funcionamiento con análisis de texto de seguridad
	- Motivo: uso de IA sin coste, sin dependencia cloud y con enfoque en privacidad.
## Analizador de incidentes (IA)
	- Implementaod "ai/analyze_alert.py" para convertit alertas JSON en incidentes accionables
	- Integración con Ollama vía API local (127.0.0.1:11434) usando 'format: "json"' para salida estricta
	- Resultado: severidad + resumen + IOCs + acciones recomendadas + probabilidad de falso positivo
## Soporte multi-fuente
	- Validado el analizador con alertas tipo:
	 - IDS (Suricata)
	 - SIEM/Host (Wazuh)
	 - Vulnerabilidades (OpenVAS)
	- El sistema clasifica correctamente severidades y acciones según contexto
	- Objetivo: reducir y priorizar incidentes reales
