import requests
import logger
from config.settings import BITRIX_WEBHOOK_URL


def criar_tarefa(assunto, corpo, responsavel_id, categoria):
    """Cria uma tarefa no Bitrix24 via webhook."""
    
    titulo = f"[{categoria.upper()}] {assunto}"
    
    payload = {
        "fields": {
            "TITLE": titulo,
            "DESCRIPTION": corpo,
            "RESPONSIBLE_ID": responsavel_id,
            "PRIORITY": "1",
        }
    }

    try:
        resposta = requests.post(
            url=f"{BITRIX_WEBHOOK_URL}tasks.task.add.json",
            json=payload,
            timeout=30,
        )
        resposta.raise_for_status()
        task_id = resposta.json()["result"]["task"]["id"]
        logger.info(f"Tarefa criada no Bitrix24: ID {task_id} | {titulo}")
        return task_id

    except Exception as e:
        logger.error(f"Erro ao criar tarefa no Bitrix24: {e}")
        return None