from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend

chave_privada = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
    backend=default_backend()
)

chave_publica = chave_privada.public_key()


with open("alice_publica.pem", "wb") as f:
    f.write(chave_publica.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ))


with open("alice_privada.pem", "wb") as f:
    f.write(chave_privada.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    ))

print("Chaves da Alice geradas com sucesso!")
print("  alice_publica.pem   → compartilhe com o Beto")
print("  alice_privada.pem   → Alice guarda em segredo!")