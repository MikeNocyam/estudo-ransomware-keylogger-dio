# 🔐 Estudo e Simulação de Ransomware e Keylogger com Python

![Cibersegurança - Ransomware e Keylogger](images/capa.png)

> Projeto educacional desenvolvido como parte de um desafio da DIO, com foco no estudo de ameaças digitais, simulações seguras em Python e estratégias de defesa em cibersegurança.

## 📌 Sobre o projeto

Este projeto tem como objetivo estudar e compreender o funcionamento de dois tipos conhecidos de malware: **Ransomware** e **Keylogger**.

Por meio de conceitos teóricos, exemplos didáticos e simulações controladas utilizando Python, são apresentados os riscos dessas ameaças, seus possíveis impactos e as principais medidas de prevenção e proteção.

O projeto foi desenvolvido com finalidade exclusivamente educacional, buscando aplicar os conhecimentos adquiridos durante os estudos de cibersegurança.

## 🎯 Objetivos

- Compreender o funcionamento de Ransomware e Keylogger;
- Conhecer os riscos relacionados ao sequestro e à captura de informações;
- Aplicar conceitos básicos de Python em simulações educacionais;
- Identificar comportamentos suspeitos em sistemas;
- Estudar ferramentas e estratégias de defesa;
- Desenvolver boas práticas de segurança digital;
- Documentar os aprendizados e compartilhar conhecimento no GitHub.

## 🦠 1. Ransomware
![ransomware](images/ransomware.png)
### O que é?

Ransomware é um tipo de malware que pode criptografar arquivos de uma vítima e exigir um pagamento para supostamente recuperar o acesso aos dados.

Esse tipo de ameaça pode causar prejuízos financeiros, perda de informações e interrupção de atividades pessoais ou profissionais.

### Como funciona?

De maneira geral, um ataque de ransomware pode envolver:

1. Acesso inicial ao dispositivo;
2. Execução de código malicioso;
3. Tentativa de localizar arquivos;
4. Criptografia dos dados;
5. Exibição de uma mensagem exigindo resgate.

### Simulação educacional

Neste projeto, o comportamento do ransomware é estudado por meio de uma simulação controlada.

A proposta é trabalhar com arquivos fictícios e demonstrar visualmente o conceito de bloqueio e recuperação, sem afetar documentos pessoais ou dados reais.

**O que será demonstrado:**

- Criação de arquivos de teste;
- Representação visual de arquivos bloqueados;
- Exibição de uma mensagem fictícia de resgate;
- Demonstração conceitual do processo de recuperação.

## ⌨️ 2. Keylogger
![ransomware](images/keylogger.png)

### O que é?

Keylogger é um tipo de programa que registra teclas digitadas por um usuário.

Quando utilizado de maneira maliciosa, pode ser empregado para capturar informações privadas, como mensagens, dados pessoais e credenciais de acesso.

### Como funciona?

Um keylogger malicioso pode monitorar a entrada do teclado e armazenar as informações coletadas sem o conhecimento do usuário.

Esse comportamento representa um risco significativo à privacidade e à segurança digital.

### Simulação educacional

Para estudar esse conceito de forma segura, a proposta é desenvolver um exemplo que registre somente textos digitados voluntariamente dentro do próprio programa.

**O que será demonstrado:**

- Entrada de texto dentro de uma aplicação Python;
- Registro das informações fornecidas voluntariamente;
- Armazenamento de dados fictícios em arquivo de teste;
- Análise dos riscos relacionados à exposição de informações.

A simulação não realiza captura global de teclado, não funciona em segundo plano e não envia informações para terceiros.

## 🛡️ 3. Defesa e prevenção

Conhecer o funcionamento dessas ameaças é importante, mas saber como se proteger é fundamental.

Algumas medidas recomendadas:

| Medida | Finalidade |
|---|---|
| Antivírus atualizado | Identificar e bloquear ameaças conhecidas |
| Firewall | Controlar conexões de rede |
| Backup regular | Permitir recuperação de arquivos |
| Atualizações | Corrigir vulnerabilidades |
| Sandbox | Analisar arquivos em ambiente isolado |
| Senhas fortes | Reduzir riscos de acesso indevido |
| Autenticação multifator | Adicionar uma camada de proteção |
| Conscientização | Evitar links e arquivos suspeitos |

### Boas práticas

- Não abrir anexos de remetentes desconhecidos;
- Evitar downloads de fontes não confiáveis;
- Manter o sistema operacional atualizado;
- Utilizar senhas únicas e autenticação multifator;
- Realizar cópias de segurança regularmente;
- Não executar programas desconhecidos com privilégios administrativos.

## 🐍 4. Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python 3 | Desenvolvimento das simulações |
| Cryptography (Fernet) | Estudo conceitual de criptografia |
| pynput | Estudo da biblioteca e dos riscos de captura de teclado |
| smtplib | Estudo do funcionamento do envio de e-mails |
| GitHub | Versionamento e documentação |

As bibliotecas são estudadas de acordo com suas finalidades. Este projeto não implementa captura clandestina de teclado nem transmissão de informações coletadas.

## 📂 5. Estrutura do projeto

```text
estudo-ransomware-keylogger/
│
├── README.md
│
├── docs/
│   ├── ransomware.md
│   ├── keylogger.md
│   └── medidas-de-defesa.md
│
├── simulacoes/
│   ├── simulacao_ransomware.py
│   └── simulacao_keylogger.py
│
└── images/
    ├── capa.png
    └── evidencias.png
```

## 📚 6. Aprendizados

Durante o desenvolvimento deste projeto, foram explorados conceitos importantes relacionados à segurança da informação e ao funcionamento de ameaças digitais.

Entre os principais aprendizados estão:

- Compreensão dos riscos relacionados ao Ransomware;
- Entendimento do funcionamento dos Keyloggers;
- Aplicação de conceitos básicos de Python;
- Importância da proteção de dados pessoais;
- Conhecimento de medidas preventivas;
- Importância de ambientes controlados para estudos de segurança.

## ⚠️ Aviso de segurança

Este repositório possui finalidade exclusivamente educacional.

As simulações propostas são limitadas e não devem ser utilizadas para prejudicar sistemas, capturar informações de terceiros ou realizar atividades sem autorização.

Nenhum código deste projeto deve ser interpretado como uma ferramenta de malware operacional.

## 📖 7. Referências

- [Python — Documentação Oficial](https://docs.python.org/3/)
- [Cryptography — Documentação Oficial](https://cryptography.io/)
- [pynput — PyPI](https://pypi.org/project/pynput/)
- [smtplib — Documentação Python](https://docs.python.org/3/library/smtplib.html)
- [GitHub Docs](https://docs.github.com/)
- [DIO — Digital Innovation One](https://www.dio.me/)

## 🏁 Conclusão

Este projeto representa uma oportunidade de colocar em prática os conhecimentos adquiridos durante os estudos de cibersegurança. Compreender ameaças como Ransomware e Keylogger permite reconhecer seus riscos, identificar possíveis comportamentos maliciosos e desenvolver uma visão mais consciente sobre proteção de dados. A segurança digital exige aprendizado contínuo, responsabilidade e atenção às boas práticas.


---

Desenvolvido como projeto educacional para o desafio da DIO.

Autor: MikeNocyam

Formação: Cibersegurança — DIO
