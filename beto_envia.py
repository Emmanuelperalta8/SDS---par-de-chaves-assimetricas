from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding


with open("beto_privada.pem", "rb") as f:
    beto_privada = serialization.load_pem_private_key(f.read(), password=None)


with open("alice_publica.pem", "rb") as f:
    alice_publica = serialization.load_pem_public_key(f.read())

print("=== BETO — Enviar mensagem para Alice ===\n")


mensagem = input("Beto, digite sua mensagem: ")


assinatura = beto_privada.sign(
    mensagem.encode("utf-8"),
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)


mensagem_encriptada = alice_publica.encrypt(
    mensagem.encode("utf-8"),
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

with open("mensagem_encriptada.bin", "wb") as f:
    f.write(mensagem_encriptada)

with open("assinatura.bin", "wb") as f:
    f.write(assinatura)

print("\nMensagem assinada e encriptada com sucesso!")
print("  mensagem_encriptada.bin  → enviado para a Alice")
print("  assinatura.bin           → enviado para a Alice")
print("\nAgora rode o alice_recebe.py para Alice ler a mensagem!")