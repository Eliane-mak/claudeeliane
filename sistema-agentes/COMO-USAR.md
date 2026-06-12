# COMO USAR O SISTEMA DE AGENTES — ELIANE SILVA

## O que e isso?
8 especialistas de IA que conhecem o seu negocio de hipnoterapia em detalhe.
Cada um tem profundidade real na sua area — como contratar 8 consultores top
que estao disponiveis 24h, sem hora marcada, sem mensalidade cara.

---

## PASSO 1: Instalar o Python (so na primeira vez)
1. Acesse https://www.python.org/downloads/ e baixe a versao mais recente
2. Na instalacao, MARQUE a opcao "Add Python to PATH"
3. Abra o PowerShell e teste: `python --version`
   - Se aparecer um numero, esta instalado.

---

## PASSO 2: Instalar a biblioteca (so na primeira vez)
No PowerShell, dentro da pasta `sistema-agentes`, execute:
```
pip install anthropic
```

---

## PASSO 3: Configurar sua chave de API (so na primeira vez)
1. Acesse https://console.anthropic.com e crie sua conta (gratuito)
2. Va em "API Keys" e clique em "Create Key"
3. Copie a chave que aparece (comeca com `sk-ant-...`)
4. Na pasta `sistema-agentes`, faca uma copia do arquivo `.env.exemplo`
5. Renomeie essa copia para `.env`
6. Abra o `.env` com o Bloco de Notas e cole sua chave:
   ```
   ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxx
   ```
7. Salve e feche.

---

## PASSO 4: Rodar o sistema
No PowerShell, dentro da pasta `sistema-agentes`, execute:
```
python app.py
```

O menu com os 8 especialistas vai aparecer. So escolher o numero.

---

## OS 8 ESPECIALISTAS

| # | Especialista | Quando usar |
|---|---|---|
| 1 | Estrategista de Negocio | "Como chego nos R$50k?" / "Qual oferta criar primeiro?" |
| 2 | Marketing Digital | "Que conteudo postar?" / "Como usar o Google Ads?" |
| 3 | Analista Financeiro | "Como precificar meu pacote?" / "Qual meu lucro real?" |
| 4 | Gestor de Processos | "Como organizar meu assistente?" / "Qual ferramenta usar?" |
| 5 | Especialista em Vendas | "Como responder objecao?" / "Script para WhatsApp" |
| 6 | Copywriter | "Escreve o roteiro do meu Reel" / "Copy para anuncio" |
| 7 | Especialista em Lancamento | "Como lancar meu programa?" / "Textos para o carrinho" |
| 8 | Customer Success | "Como fidelizar clientes?" / "Como pedir depoimento?" |

---

## EXEMPLOS PRATICOS DE PERGUNTAS

**Estrategista:**
- "Qual e minha prioridade nos proximos 30 dias?"
- "Como estruturo meu programa em grupo?"
- "Por onde comecar para chegar nos R$50.000?"

**Marketing:**
- "Me da 5 ideias de Reels para essa semana"
- "Como configurar meu Google Ads com R$600?"
- "Qual hashtag usar para hipnoterapia feminina?"

**Financeiro:**
- "Como precificar um pacote de 5 sessoes?"
- "Quanto vou pagar de imposto faturando R$50k?"
- "Qual o ROI esperado dos meus anuncios?"

**Processos:**
- "Me da o script completo para o assistente usar no WhatsApp"
- "Como montar meu CRM no Notion?"
- "Qual a sequencia de onboarding para clientes novos?"

**Vendas:**
- "Como responder quando dizem 'e muito caro'?"
- "Me da o script da discovery call completo"
- "Como fazer follow-up sem parecer insistente?"

**Copywriter:**
- "Escreve o roteiro completo do Reel sobre trauma no corpo"
- "Me da a legenda para o depoimento da minha cliente"
- "Escreve o texto do meu anuncio no Google Ads"

**Lancamento:**
- "Me da o cronograma completo de 30 dias para lancar meu programa"
- "Que mensagem mandar no WhatsApp no dia do lancamento?"
- "Como fazer aquecimento da audiencia antes de abrir o carrinho?"

**Customer Success:**
- "Como pedir depoimento sem ser inconveniente?"
- "Me da o script de reativacao para cliente que sumiu"
- "Como criar um programa de indicacao?"

---

## DICAS DE USO

- Seja especifica: quanto mais detalhe voce da, melhor a resposta
- "limpar" durante a conversa reinicia sem fechar o programa
- "sair" volta ao menu para trocar de especialista
- Voce pode pedir ao agente para reescrever, adaptar, simplificar
- Salve as respostas importantes em documentos separados
- Seu assistente tambem pode usar o sistema

---

## CUSTO DE USO
Cada conversa usa a API da Anthropic. Custo estimado: R$0,05-0,30 por conversa.
Acompanhe em https://console.anthropic.com/usage

---

## ESTRUTURA DE ARQUIVOS
```
sistema-agentes/
├── app.py                    programa principal
├── COMO-USAR.md              este guia
├── requirements.txt          dependencias
├── .env                      sua chave de API (voce cria)
├── .env.exemplo              modelo
├── agentes/
│   ├── estrategista.md       Especialista 1
│   ├── marketing.md          Especialista 2
│   ├── financas.md           Especialista 3
│   ├── processos.md          Especialista 4
│   ├── vendas.md             Especialista 5
│   ├── copywriter.md         Especialista 6
│   ├── lancamento.md         Especialista 7
│   └── customer-success.md   Especialista 8
├── contexto/
│   └── negocio.md            dados do seu negocio (atualizar quando mudar)
└── pesquisa-mercado/
    └── nicho.md              pesquisa completa do mercado
```

## ATUALIZANDO O CONTEXTO
Quando mudar precos, metas, ofertas ou equipe: edite `contexto/negocio.md`.
Todos os 8 agentes usam esse arquivo automaticamente.
