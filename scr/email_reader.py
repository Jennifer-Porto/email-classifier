import imaplib
import email
import logger
from email.header import decode_header


def conectar(conta):
    """Conecta ao servidor IMAP e retorna a conexão autenticada."""
    try:
        imap = imaplib.IMAP4_SSL(conta["servidor"])
        imap.login(conta["email"], conta["senha"])
        logger.info(f"Conectado: {conta['email']}")
        return imap
    except Exception as e:
        logger.critical(f"Falha ao conectar em {conta['email']}: {e}")
        return None

def decodificar_assunto(assunto_raw):
    """Normaliza para texto comum."""
    partes = decode_header(assunto_raw)
    assunto = ""
    for parte, encoding in partes:
        if isinstance(parte, bytes):
            assunto += parte.decode(encoding or "utf-8", errors="ignore")
        else:
            assunto += parte
    return assunto

def extrair_corpo(msg):
    """Percorre as partes do e-mail e extrai o texto."""
    corpo = ""
    if msg.is_multipart():
        for parte in msg.walk():
            tipo = parte.get_content_type()
            if tipo == "text/plain":
                payload = parte.get_payload(decode=True)
                corpo += payload.decode(parte.get_content_charset() or "utf-8", errors="ignore")
    else:
        payload = msg.get_payload(decode=True)
        corpo = payload.decode(msg.get_content_charset() or "utf-8", errors="ignore")
    return corpo.strip()

def ler_emails_nao_lidos(conta):
    """Lê todos os e-mails não lidos de uma conta e retorna lista de dicionários."""
    imap = conectar(conta)
    if not imap:
        return []

    imap.select("INBOX")
    _, ids = imap.search(None, "UNSEEN")  # UNSEEN = não lidos

    emails = []
    for uid in ids[0].split():
        _, data = imap.fetch(uid, "(RFC822)")
        msg = email.message_from_bytes(data[0][1])

        emails.append({
            "uid": uid,
            "assunto": decodificar_assunto(msg.get("Subject", "")),
            "remetente": msg.get("From", ""),
            "corpo": extrair_corpo(msg),
            "imap": imap,  # guarda a conexão para marcar como lido depois
        })

    logger.info(f"{len(emails)} e-mail(s) não lido(s) em {conta['email']}")
    return emails

def marcar_como_lido(imap, uid):
    imap.store(uid, "+FLAGS", "\\Seen")


def mover_para_pasta(imap, uid, pasta):
    if pasta:
        imap.copy(uid, pasta)
        imap.store(uid, "+FLAGS", "\\Deleted")
        imap.expunge()


def marcar_como_importante(imap, uid):
    imap.store(uid, "+FLAGS", "\\Flagged")
