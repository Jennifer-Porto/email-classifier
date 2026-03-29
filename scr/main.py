from config.settings import get_contas_email, PASTA_PROCESSADOS
from email_reader import ler_emails_nao_lidos, marcar_como_lido, mover_para_pasta, marcar_como_importante
from classifier import classificar
from bitrix_client import criar_tarefa
from logger import logger


def processar_conta(conta):
    emails = ler_emails_nao_lidos(conta)

    for email in emails:
        uid = email["uid"]
        imap = email["imap"]

        logger.info(f"Processando: {email['assunto']}")

        categoria = classificar(email["assunto"], email["corpo"])

        if categoria:
            task_id = criar_tarefa(
                assunto=email["assunto"],
                corpo=email["corpo"],
                responsavel_id=conta["responsavel_id"],
                categoria=categoria,
            )

            if task_id:
                marcar_como_lido(imap, uid)
                mover_para_pasta(imap, uid, PASTA_PROCESSADOS)
        else:
            logger.warning(f"Fallback: e-mail não classificado — {email['assunto']}")
            marcar_como_importante(imap, uid)


def main():
    logger.info("=== Iniciando processamento ===")
    contas = get_contas_email()

    for conta in contas:
        logger.info(f"Processando conta: {conta['email']}")
        processar_conta(conta)

    logger.info("=== Processamento concluído ===")


if __name__ == "__main__":
    main()