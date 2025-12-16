# Technical Report

## Clasificación
- **Título:** Posibles intentos de acceso no autorizados
- **Severidad:** medium
- **Probabilidad de falso positivo:** 20/100

## Resumen técnico
['El agente ubuntu-desktop-01 ha detectado múltiples intentos de autenticación en el servicio SSH.', 'Se han producido 30 intentos fallidos en los últimos 180 segundos desde la dirección IP 203.0.113.50.', 'Es posible que se estén realizando intentos de acceso no autorizados a la máquina.']

## Justificación
['La regla de Wazuh ha detectado múltiples intentos fallidos en el servicio SSH, lo que podría indicar intentos de acceso no autorizados.', 'Es importante investigar y determinar la causa real de los intentos fallidos para evitar falsos positivos.']

## IOCs
- **IPs:** 10.0.0.10, 203.0.113.50
- **Domains:** (vacío)
- **Hashes:** (vacío)
- **URLs:** (vacío)

## Acciones recomendadas
- Investigar la causa de los intentos fallidos y asegurarse de que no se han dejado las credenciales por defecto en el servicio SSH.
- Revisar el registro de acceso de la máquina para detectar cualquier actividad sospechosa
- Considerar implementar un sistema de detección de intrusiones más robusto

## Alerta original
```json
{
  "source": "wazuh",
  "timestamp": "2025-12-16T12:10:00Z",
  "agent": "ubuntu-desktop-01",
  "rule": {
    "id": "5710",
    "level": 10,
    "description": "Multiple authentication failures"
  },
  "data": {
    "agent_ip": "10.0.0.10",
    "src_ip": "203.0.113.50",
    "user": "test",
    "service": "sshd"
  },
  "raw": {
    "timestamp": "2025-12-16T12:10:00Z",
    "rule": {
      "id": "5710",
      "level": 10,
      "description": "Multiple authentication failures"
    },
    "agent": {
      "id": "001",
      "name": "ubuntu-desktop-01",
      "ip": "10.0.0.10"
    },
    "data": {
      "srcip": "203.0.113.50",
      "user": "test",
      "service": "sshd",
      "attempts": 30,
      "window_seconds": 180
    }
  }
}
