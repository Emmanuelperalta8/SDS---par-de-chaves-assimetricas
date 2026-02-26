# assinar.py
# Demonstra a assinatura digital — prova que uma mensagem
# foi enviada por quem diz ter enviado e não foi alterada.
#
# Fluxo:
#   - Assina com a chave PRIVADA (quem envia)
#   - Verifica com a chave PÚBLICA (quem recebe)
#
# IMPORTANTE: rode o gerar_chaves.py antes deste arquivo!

from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

# ── 1. Carrega as chaves ─────────────────────────────────
with open("chave_privada.pem", "rb") as f:
    chave_privada = serialization.load_pem_private_key(f.read(), password=None)

with open("chave_publica.pem", "rb") as f:
    chave_publica = serialization.load_pem_public_key(f.read())

print("Chaves carregadas com sucesso!")

# ── 2. Define a mensagem que será assinada ───────────────
mensagem = "Contrato: pagamento de R$1.000 em 30 dias."

print(f"\nMensagem original: {mensagem}")

# ── 3. Assina a mensagem com a chave PRIVADA ─────────────
# A assinatura é gerada a partir do conteúdo da mensagem
# Se a mensagem mudar, a assinatura deixa de ser válida
assinatura = chave_privada.sign(
    mensagem.encode("utf-8"),
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

print(f"\nAssinatura gerada (bytes): {assinatura[:30]}...")

# ── 4. Salva a assinatura em arquivo ─────────────────────
with open("assinatura.bin", "wb") as f:
    f.write(assinatura)

print("Assinatura salva em: assinatura.bin")

# ── 5. Verifica a assinatura com a chave PÚBLICA ─────────
# Cenário 1: mensagem original — deve passar
print("\n--- Verificações ---")

try:
    chave_publica.verify(
        assinatura,
        mensagem.encode("utf-8"),
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("✅ Mensagem ORIGINAL   → assinatura VÁLIDA")
except Exception:
    print("❌ Mensagem ORIGINAL   → assinatura INVÁLIDA")

# Cenário 2: mensagem adulterada — deve falhar
mensagem_adulterada = "Contrato: pagamento de R$9.999 em 30 dias."

try:
    chave_publica.verify(
        assinatura,
        mensagem_adulterada.encode("utf-8"),
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("✅ Mensagem ADULTERADA → assinatura VÁLIDA")
except Exception:
    print("❌ Mensagem ADULTERADA → assinatura INVÁLIDA (adulteração detectada!)")