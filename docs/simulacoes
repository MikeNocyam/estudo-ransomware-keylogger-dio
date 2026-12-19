"""Simulação educacional e segura do fluxo conceitual de ransomware.

Não realiza criptografia real nem altera arquivos fora de um diretório
temporário criado em memória/disco para demonstração de telemetria.
"""

from pathlib import Path
import hashlib
import tempfile


def simular_fluxo_seguro() -> None:
    with tempfile.TemporaryDirectory(prefix="lab_ransomware_") as tmp_dir:
        base = Path(tmp_dir)
        arquivos_teste = {
            "relatorio.txt": b"conteudo ficticio de teste 01",
            "planilha.csv": b"id,valor\n1,100\n",
        }

        snapshots_hashes: dict[str, str] = {}
        for nome, conteudo in arquivos_teste.items():
            caminho = base / nome
            caminho.write_bytes(conteudo)
            snapshots_hashes[nome] = hashlib.sha256(conteudo).hexdigest()

        # Simula detecção de "alteração suspeita" sem modificar o arquivo real
        evento_simulado = {
            "arquivos_alvo": list(arquivos_teste.keys()),
            "acao": "SIMULATED_RENAME_OR_LOCK_EVENT",
            "hashes_baseline": snapshots_hashes,
            "alerta": "Possivel atividade em massa detectada pelo EDR",
        }

        print("Simulação concluída (sem impacto destrutivo):")
        for chave, valor in evento_simulado.items():
            print(f"  {chave}: {valor}")


if __name__ == "__main__":
    simular_fluxo_seguro()
