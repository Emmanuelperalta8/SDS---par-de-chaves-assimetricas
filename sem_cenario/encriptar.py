# encriptar.py
# Lê a chave pública gerada pelo gerar_chaves.py
# e encripta uma mensagem, salvando o resultado em um arquivo.
#
# IMPORTANTE: rode o gerar_chaves.py antes deste arquivo!

from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

# ── 1. Carrega a chave pública do arquivo ────────────────
with open("chave_publica.pem", "rb") as f:
    chave_publica = serialization.load_pem_public_key(f.read())

print("Chave pública carregada com sucesso!")

# ── 2. Define a mensagem que será encriptada ─────────────
mensagem = "Olá! Esta é uma mensagem secreta."

print(f"\nMensagem original: {mensagem}")

# ── 3. Encripta a mensagem ───────────────────────────────
# A mensagem precisa estar em bytes, por isso o .encode()
# O padding OAEP é o padrão seguro para RSA hoje em dia
mensagem_encriptada = chave_publica.encrypt(
    mensagem.encode("utf-8"),
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print(f"Mensagem encriptada (bytes): {mensagem_encriptada[:30]}...")

# ── 4. Salva a mensagem encriptada em arquivo ────────────
# Salvamos em bytes pois o conteúdo encriptado não é texto legível
with open("mensagem_encriptada.bin", "wb") as f:
    f.write(mensagem_encriptada)

print("\nMensagem encriptada salva em: mensagem_encriptada.bin")
print("Agora rode o decriptar.py para recuperar a mensagem!")