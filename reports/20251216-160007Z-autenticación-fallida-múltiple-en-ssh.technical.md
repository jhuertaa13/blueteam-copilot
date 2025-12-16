# Technical Report

## Clasificación
- **Título:** Autenticación fallida múltiple en SSH
- **Severidad:** medium
- **Probabilidad de falso positivo:** 20/100

## Resumen técnico
['Se ha detectado un posible ataque de fuerza bruta en la cuenta test al intentar acceder a través del servicio sshd.', 'El agente ubuntu-desktop-01 informa que se han realizado 30 intentos fallidos en el último minuto.', 'No dispongo de suficiente información para determinar si este es un incidente real o no. Se recomienda revisar los logs del sistema y verificar la integridad del servicio sshd.']

## Justificación
['La regla de Wazuh que generó esta alerta es para detectar fuerza bruta en autenticaciones SSH.', 'El número de intentos fallidos y el tiempo transcurrido pueden indicar un ataque', 'No se cuenta con suficiente información para excluir la posibilidad de un incidente']

## IOCs
- **IPs:** 203.0.113.50
- **Domains:** (vacío)
- **Hashes:** (vacío)
- **URLs:** (vacío)

## Acciones recomendadas
- Revisar los logs del sistema para identificar el posible incidente
- Verificar la integridad del servicio sshd y su configuración
- Investigar el origen de la conexión sospechosa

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
