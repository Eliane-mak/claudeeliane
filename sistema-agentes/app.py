#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
from pathlib import Path

try:
    import anthropic
except ImportError:
    print("\nERRO: Biblioteca 'anthropic' nao encontrada.")
    print("Execute no terminal: pip install anthropic")
    sys.exit(1)

BASE_DIR = Path(__file__).parent

AGENTES = {
    "1": {
        "nome": "Estrategista de Negocio",
        "arquivo": "estrategista",
        "descricao": "Plano para R$50k, ofertas, prioridades, decisoes estrategicas",
    },
    "2": {
        "nome": "Marketing Digital",
        "arquivo": "marketing",
        "descricao": "Instagram, Google Ads, conteudo, captacao de clientes",
    },
    "3": {
        "nome": "Analista Financeiro",
        "arquivo": "financas",
        "descricao": "Precificacao, pacotes, projecoes, impostos, ROI dos anuncios",
    },
    "4": {
        "nome": "Gestor de Processos",
        "arquivo": "processos",
        "descricao": "Fluxo de clientes, SOPs prontos, ferramentas, delegacao",
    },
    "5": {
        "nome": "Especialista em Vendas",
        "arquivo": "vendas",
        "descricao": "Scripts WhatsApp, discovery call, objecoes, follow-up 7 dias",
    },
    "6": {
        "nome": "Copywriter Especialista",
        "arquivo": "copywriter",
        "descricao": "Roteiros Reels, legendas, copy de anuncios, emails, paginas de venda",
    },
    "7": {
        "nome": "Especialista em Lancamento",
        "arquivo": "lancamento",
        "descricao": "Lancamento do programa em grupo: cronograma, textos, estrategia",
    },
    "8": {
        "nome": "Customer Success e Retencao",
        "arquivo": "customer-success",
        "descricao": "Fidelizar clientes, depoimentos, indicacoes, reativacao, upsell",
    },
}


def carregar_contexto():
    caminho = BASE_DIR / "contexto" / "negocio.md"
    with open(caminho, "r", encoding="utf-8") as f:
        return f.read()


def carregar_agente(nome_arquivo):
    caminho = BASE_DIR / "agentes" / f"{nome_arquivo}.md"
    with open(caminho, "r", encoding="utf-8") as f:
        return f.read()


def obter_api_key():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if api_key:
        return api_key
    env_path = BASE_DIR / ".env"
    if env_path.exists():
        with open(env_path, "r") as f:
            for linha in f:
                linha = linha.strip()
                if linha.startswith("ANTHROPIC_API_KEY="):
                    return linha.split("=", 1)[1].strip().strip('"').strip("'")
    return None


def mostrar_menu():
    print()
    print("=" * 68)
    print("   SISTEMA DE AGENTES ESPECIALISTAS — ELIANE SILVA")
    print("   Hipnoterapeuta Sistemica | Meta: R$50.000/mes")
    print("=" * 68)
    print()
    for chave, agente in AGENTES.items():
        print(f"  [{chave}] {agente['nome']}")
        print(f"       {agente['descricao']}")
        print()
    print("  [0] Sair")
    print()
    print("=" * 68)


def conversa_com_agente(chave, cliente_anthropic, contexto):
    agente = AGENTES[chave]

    try:
        prompt_sistema = carregar_agente(agente["arquivo"])
    except FileNotFoundError:
        print(f"\nERRO: Arquivo do agente '{agente['arquivo']}.md' nao encontrado.\n")
        return

    sistema_completo = (
        prompt_sistema
        + "\n\n---\n## DADOS DO NEGOCIO (use sempre que relevante):\n"
        + contexto
    )

    mensagens = []

    print()
    print("=" * 68)
    print(f"  {agente['nome'].upper()}")
    print("  'sair' = voltar ao menu | 'limpar' = nova conversa")
    print("=" * 68)
    print()

    while True:
        try:
            entrada = input("Voce: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n")
            break

        if entrada.lower() in ["sair", "exit", "voltar", "menu"]:
            print("\nVoltando ao menu...\n")
            break

        if entrada.lower() in ["limpar", "reset", "novo"]:
            mensagens = []
            print("\nConversa reiniciada.\n")
            continue

        if not entrada:
            continue

        mensagens.append({"role": "user", "content": entrada})
        print()
        print(f"{agente['nome']}: ", end="", flush=True)

        texto_resposta = ""
        try:
            with cliente_anthropic.messages.stream(
                model="claude-sonnet-4-6",
                max_tokens=2048,
                system=sistema_completo,
                messages=mensagens,
            ) as stream:
                for texto in stream.text_stream:
                    print(texto, end="", flush=True)
                    texto_resposta += texto

        except anthropic.AuthenticationError:
            print("\n\nERRO: Chave de API invalida. Verifique o arquivo .env\n")
            break
        except anthropic.RateLimitError:
            print("\n\nERRO: Limite de uso atingido. Aguarde alguns segundos.\n")
            continue
        except anthropic.APIConnectionError:
            print("\n\nERRO: Sem conexao com a internet. Verifique e tente novamente.\n")
            continue
        except Exception as e:
            print(f"\n\nERRO inesperado: {e}\n")
            break

        print("\n")
        mensagens.append({"role": "assistant", "content": texto_resposta})


def main():
    print()
    print("Iniciando Sistema de Agentes Especialistas...")

    api_key = obter_api_key()
    if not api_key:
        print()
        print("ERRO: Chave da API nao encontrada.")
        print()
        print("Para configurar:")
        print("  1. Acesse https://console.anthropic.com")
        print("  2. Crie uma conta e va em 'API Keys'")
        print("  3. Copie o arquivo '.env.exemplo' para '.env'")
        print("  4. Abra o '.env' e cole sua chave")
        print()
        sys.exit(1)

    try:
        contexto = carregar_contexto()
    except FileNotFoundError:
        print("ERRO: Arquivo 'contexto/negocio.md' nao encontrado.")
        sys.exit(1)

    cliente_anthropic = anthropic.Anthropic(api_key=api_key)

    while True:
        mostrar_menu()
        try:
            escolha = input("  Qual especialista? ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nAte logo!\n")
            break

        if escolha == "0":
            print("\nAte logo!\n")
            break

        if escolha in AGENTES:
            conversa_com_agente(escolha, cliente_anthropic, contexto)
        else:
            print(f"\n  Opcao '{escolha}' invalida. Escolha um numero de 0 a 8.\n")


if __name__ == "__main__":
    main()
