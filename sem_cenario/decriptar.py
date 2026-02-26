# decriptar.py
# Lê a chave privada gerada pelo gerar_chaves.py
# e decripta o arquivo gerado pelo encriptar.py.
#
# IMPORTANTE: rode o gerar_chaves.py e o encriptar.py antes deste arquivo!

from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

# ── 1. Carrega a chave privada do arquivo ────────────────
with open("chave_privada.pem", "rb") as f:
    chave_privada = serialization.load_pem_private_key(f.read(), password=None)

print("Chave privada carregada com sucesso!")

# ── 2. Carrega a mensagem encriptada do arquivo ──────────
with open("mensagem_encriptada.bin", "rb") as f:
    mensagem_encriptada = f.read()

print(f"Mensagem encriptada (bytes): {mensagem_encriptada[:30]}...")

# ── 3. Decripta a mensagem ───────────────────────────────
# O padding precisa ser EXATAMENTE o mesmo usado na encriptação
# Se usar um padding diferente, vai dar erro
mensagem_decriptada = chave_privada.decrypt(
    mensagem_encriptada,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# ── 4. Converte de bytes para texto e exibe ──────────────
# O .decode() faz o inverso do .encode() que usamos no encriptar.py
print(f"\nMensagem decriptada: {mensagem_decriptada.decode('utf-8')}")
print("\nMensagem recuperada com sucesso!")