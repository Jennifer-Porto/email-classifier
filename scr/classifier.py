import requests
import logger
from config.settings import OPENROUTER_API_KEY, OPENROUTER_MODEL


PROMPT_SISTEMA = """Você é um classificador de e-mails corporativos.
Analise o conteúdo do e-mail e classifique em exatamente uma das categorias fornecidas.
Responda APENAS com o nome da categoria, sem explicações, sem pontuação, sem texto adicional."""

CATEGORIAS = [
    "admissão",
    "rescisão",
    "folha de ponto",
    "férias",
    "atestado médico",
    "outros",
]


def classificar(assunto, corpo):
    """Envia o e-mail para a IA e retorna a categoria identificada."""
    prompt_usuario = f"""Categorias disponíveis: {", ".join(CATEGORIAS)}

Assunto: {assunto}
Corpo: {corpo[:2000]}

Qual a categoria deste e-mail?"""

    try:
        resposta = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": OPENROUTER_MODEL,
                "messages": [
                    {"role": "system", "content": PROMPT_SISTEMA},
                    {"role": "user", "content": prompt_usuario},
                ],
                "max_tokens": 20,
            },
            timeout=30,
        )

        resposta.raise_for_status()
        categoria = resposta.json()["choices"][0]["message"]["content"].strip().lower()

        if categoria not in CATEGORIAS:
            logger.warning(f"IA retornou categoria desconhecida: '{categoria}'")
            return None

        logger.info(f"Classificado como: {categoria}")
        return categoria

    except Exception as e:
        logger.error(f"Erro ao classificar e-mail: {e}")
        return None