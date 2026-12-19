# Keylogger — Visão Geral e Análise Educacional

## O que é
Keylogger é um mecanismo ou software capaz de registrar pressionamentos de teclas ou eventos de entrada. Em contextos legítimos (telemetria de acessibilidade ou testes autorizados), exige consentimento explícito; em cenários maliciosos, busca credenciais e dados sensíveis.

## Vetores comuns
* Pacotes comprometidos, anexos maliciosos ou extensões não auditadas.
* Persistência local sem controle de integridade de binários.

## Riscos operacionais
* Exfiltração de senhas, tokens de sessão e informações confidenciais.
* Comprometimento em cascata de contas privilegiadas.

## Mitigação resumida
* Autenticação multifator resistente a phishing (FIDO2/WebAuthn).
* Controle de execução (allowlisting) e assinatura de código.
* Detecção de hooks/processos anômalos e revisão de permissões.
