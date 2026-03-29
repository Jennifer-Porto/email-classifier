# Email Classifier

Automação em Python que lê e-mails via IMAP, classifica o conteúdo usando IA (OpenRouter) e cria tarefas no Bitrix24 automaticamente.

## Funcionalidades

- Conexão com múltiplas contas de e-mail via IMAP
- Classificação inteligente por IA
- Criação automática de tarefas no Bitrix24
- Fallback para e-mails não classificados
- Log diário de operações

## Tecnologias

- Python 3.13
- OpenRouter API
- Bitrix24 Webhook
- imaplib, requests, python-dotenv

## Como usar

1. Clone o repositório
2. Crie e ative o ambiente virtual
```bash
   python -m venv venv
   venv\Scripts\activate
```
3. Instale as dependências
```bash
   pip install -r requirements.txt
```
4. Copie `.env.example` para `.env` e preencha com seus dados
5. Execute
```bash
   python -m src.main
```

## Configuração

Veja `.env.example` para todas as variáveis necessárias.

## Estrutura
```
email-classifier/
├── config/          # configurações e variáveis de ambiente
├── src/             # módulos da aplicação
│   ├── email_reader.py
│   ├── classifier.py
│   ├── bitrix_client.py
│   ├── logger.py
│   └── main.py
└── logs/            # logs diários gerados em execução
```