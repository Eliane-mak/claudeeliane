#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from pathlib import Path

BASE_DIR = Path(__file__).parent

print()
print("=" * 55)
print("   CONFIGURACAO DO SISTEMA DE AGENTES")
print("   Eliane Silva | Hipnoterapeuta Sistemica")
print("=" * 55)
print()
print("Vou te ajudar a configurar tudo agora.")
print()
print("PASSO 1 de 2 — Criar sua conta e pegar a chave:")
print()
print("  1. Abra seu navegador (Chrome, Edge, etc)")
print("  2. Acesse: console.anthropic.com")
print("  3. Clique em 'Sign Up' (Criar conta)")
print("  4. Coloque seu email e crie uma senha")
print("  5. Confirme o email se pedir")
print("  6. Apos entrar, clique em 'API Keys' no menu da esquerda")
print("  7. Clique no botao 'Create Key'")
print("  8. Escreva um nome qualquer (ex: eliane) e confirme")
print("  9. COPIE a chave que aparece (comeca com sk-ant-...)")
print("     ATENCAO: ela so aparece uma vez!")
print()
input("Quando tiver a chave copiada, pressione ENTER aqui...")
print()
print("PASSO 2 de 2 — Cole sua chave abaixo:")
print("(Clique aqui com o mouse, depois clique com botao direito > Colar)")
print()

chave = input("Cole a chave aqui e pressione ENTER: ").strip()

if not chave:
    print()
    print("Nenhuma chave digitada. Tente novamente rodando este programa.")
    input("Pressione ENTER para fechar...")
    exit()

if not chave.startswith("sk-ant-"):
    print()
    print("Aviso: a chave parece diferente do esperado.")
    print("Normalmente comeca com 'sk-ant-'")
    continuar = input("Quer salvar mesmo assim? (s/n): ").strip().lower()
    if continuar != "s":
        print("Cancelado. Tente novamente.")
        input("Pressione ENTER para fechar...")
        exit()

env_path = BASE_DIR / ".env"
with open(env_path, "w", encoding="utf-8") as f:
    f.write(f"ANTHROPIC_API_KEY={chave}\n")

print()
print("Testando a conexao...")

try:
    import anthropic
    cliente = anthropic.Anthropic(api_key=chave)
    resposta = cliente.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=20,
        messages=[{"role": "user", "content": "Oi"}]
    )
    print()
    print("=" * 55)
    print("  TUDO CERTO! Sistema configurado com sucesso!")
    print("=" * 55)
    print()
    print("Para usar os agentes, rode o comando:")
    print()
    print("  python app.py")
    print()

except anthropic.AuthenticationError:
    print()
    print("ERRO: A chave parece invalida.")
    print("Verifique se copiou a chave completa e tente novamente.")
    os.remove(env_path)

except Exception as e:
    print()
    print(f"ERRO de conexao: {e}")
    print("Verifique sua internet e tente novamente.")

input("Pressione ENTER para fechar...")
