# gerar_chaves.py
# Execute este arquivo UMA vez para criar seu par de chaves.
# Ele vai gerar dois arquivos na sua pasta:
#   chave_publica.pem  → pode compartilhar
#   chave_privada.pem  → guarde com segredo

from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend

# ── 1. Gera a chave privada ──────────────────────────────
# key_size=2048 é o tamanho em bits (mínimo recomendado)
# public_exponent=65537 é um valor padrão e seguro
chave_privada = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
    backend=default_backend()
)

# ── 2. Deriva a chave pública a partir da privada ────────
# Você nunca cria a pública do zero — ela sempre vem da privada
chave_publica = chave_privada.public_key()

# ── 3. Salva a chave PÚBLICA em arquivo ──────────────────
with open("chave_publica.pem", "wb") as f:
    f.write(chave_publica.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ))

# ── 4. Salva a chave PRIVADA em arquivo ──────────────────
with open("chave_privada.pem", "wb") as f:
    f.write(chave_privada.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    ))

print("Chaves geradas com sucesso!")
print("  chave_publica.pem  → criada")
print("  chave_privada.pem  → criada")