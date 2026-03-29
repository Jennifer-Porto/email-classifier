import os
from dotenv import load_dotenv

load_dotenv()

def get_contas_email():
    contas = []
    total =  int(os.getenv("TOTAL_CONTAS", 0))

    for i in range(1,total+1):
        conta = {
            "email":os.getenv(f"CONTA_{i}_EMAIL"),
            "senha":os.getenv(f"CONTA_{i}_SENHA"),
            "servidor":os.getenv(f"CONTA_{i}_SERVIDOR"),
            "responsavel_id":os.getenv(f"CONTA_{i}_RESPONSAVEL_ID")
        }

        contas.append(conta)

    return contas

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
BITRIX_WEBHOOK_URL = os.getenv("BITRIX_WEBHOOK_URL")
PASTA_PROCESSADOS = os.getenv("PASTA_PROCESSADOS", "")