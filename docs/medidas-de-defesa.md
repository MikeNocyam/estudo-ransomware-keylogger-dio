# Medidas de Defesa e Resposta

## Prevenção
* **Identidade e acesso:** MFA, MFA/PAM, contas de serviço isoladas e rotação de segredos.
* **Superfície de ataque:** patch management, desativação de protocolos legados (ex.: SMBv1, FTP sem TLS) e firewall por segmento.
* **Endpoints:** EDR, bloqueio de macros/executáveis em diretórios temporários e controle de USB.

## Detecção e telemetria
* Centralizar logs de autenticação, processos, rede e alterações em massa de arquivos.
* Correlacionar alertas de falhas repetidas, picos de I/O e conexões externas incomuns.

## Resposta e recuperação
1. **Conter:** isolar hosts afetados da rede/VLAN e revogar sessões/tokens.
2. **Erradicar:** identificar causa raiz e remover artefatos em ambiente controlado.
3. **Recuperar:** restaurar a partir de snapshots/backups íntegros e validar integridade.
4. **Lições aprendidas:** atualizar regras de detecção e runbooks.
