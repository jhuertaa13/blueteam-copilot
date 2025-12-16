# Technical Report

## Clasificación
- **Título:** Multiple authentication failures on sshd service
- **Severidad:** high
- **Probabilidad de falso positivo:** 20/100

## Resumen técnico
['Se han detectado múltiples intentos de autenticación fallidos en el servicio sshd en la máquina ubuntu-desktop-01.', 'El agente informa que se han producido 30 intentos de autenticación fallidos en los últimos 180 segundos.', 'No se proporcionan IOCs.']

## Justificación
['El aumento de intentos de autenticación fallidos puede ser indicativo de un ataque de fuerza bruta o una configuración insegura.', 'Es importante revisar las configuraciones de seguridad del servicio sshd y verificar si hay algún problema con la autenticación.']

## IOCs
- **IPs:** 203.0.113.50
- **Domains:** (vacío)
- **Hashes:** (vacío)
- **URLs:** (vacío)

## Acciones recomendadas
- Revisar las configuraciones de seguridad del servicio sshd
- Verificar si hay algún problema con la autenticación en el servicio sshd
- Investigar la posible causa del aumento de intentos de autenticación fallidos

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
