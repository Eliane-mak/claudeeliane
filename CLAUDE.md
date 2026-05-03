# CLAUDE.md

Este repositório já foi iniciado localmente com Git.

Para criar o repositório remoto no GitHub, abra o terminal como administrador e execute:

1. `gh auth login`
   - escolha `GitHub.com`
   - escolha `HTTPS`
   - faça login no navegador

2. `cd "c:\Users\Eliane Bispo\Desktop\claudeeliane"`

3. `gh repo create claudeeliane --public --source . --remote origin --push`
   - para repo privado, use `--private`

Depois de criar o repositório remoto, mantenha o projeto sincronizado com estes comandos:

- `git add .`
- `git commit -m "Atualização do projeto"`
- `git push`

Sempre que fizer alterações no projeto, execute os três comandos acima para enviar as mudanças ao GitHub.
