"""Nomes que não podem aparecer no perfil, guardados só como hash para não ficarem públicos."""
import hashlib
import re

HASHES = {"d505530d54df01f83321e03b24d528374e7ba08e61e4e7586bab5e17ac5f265e"}


def tem_proibido(texto):
    for palavra in set(re.findall(r"[\w-]+", texto.lower())):
        if hashlib.sha256(palavra.encode("utf-8")).hexdigest() in HASHES:
            return True
    return False
