from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding


with open("alice_privada.pem", "rb") as f:
    alice_privada = serialization.load_pem_private_key(f.read(), password=None)

with open("beto_publica.pem", "rb") as f:
    beto_publica = serialization.load_pem_public_key(f.read())

print("=== ALICE — Receber mensagem do Beto ===\n")


with open("mensagem_encriptada.bin", "rb") as f:
    mensagem_encriptada = f.read()

with open("assinatura.bin", "rb") as f:
    assinatura = f.read()


mensagem = alice_privada.decrypt(
    mensagem_encriptada,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print(f"Mensagem recebida: {mensagem.decode('utf-8')}")


print("\nVerificando autenticidade...")

try:
    beto_publica.verify(
        assinatura,
        mensagem,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("✅ Assinatura VÁLIDA — a mensagem foi enviada pelo Beto e não foi alterada!")
except Exception:
    print("❌ Assinatura INVÁLIDA — a mensagem pode ter sido adulterada ou não veio do Beto!")