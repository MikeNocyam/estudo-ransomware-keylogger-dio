"""Simulação educacional e segura de detecção/registro de eventos de entrada.

Não instala hooks globais do sistema operacional nem captura teclas de
outros aplicativos; lê apenas uma lista fictícia de eventos para teste.
"""

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class EventoEntradaSimulado:
    timestamp: str
    origem: str
    categoria: str


def simular_coleta_auditada() -> list[EventoEntradaSimulado]:
    eventos_ficticios = ["CTRL", "ALT", "ENTER"]
    registros: list[EventoEntradaSimulado] = []

    for tecla in eventos_ficticios:
        # Registra apenas metadados sanitizados (nunca conteúdo sensível)
        categoria = "TECLA_CONTROLE" if tecla in {"CTRL", "ALT", "ENTER"} else "OUTRO"
        registros.append(
            EventoEntradaSimulado(
                timestamp=datetime.now(timezone.utc).isoformat(),
                origem="sandbox_unit_test",
                categoria=categoria,
            )
        )

    return registros


if __name__ == "__main__":
    for item in simular_coleta_auditada():
        print(item)
