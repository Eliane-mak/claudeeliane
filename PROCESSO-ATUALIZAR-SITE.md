# Processo para atualizar o site (emp.elianebisposantos.com)

Guia de referência de como publicar/atualizar as páginas HTML do site da Eliane.
Serve como modelo-base para adaptar depois ao processo das alunas (que pode variar
conforme a hospedagem de cada uma).

## Como o site está estruturado

- O site **não é WordPress puro** nas páginas principais — são arquivos `.html`
  estáticos (ex: `index.html`, `links.html`, `mentoria.html`, `terapia.html`,
  `150-ideias.html`, `ebook.html`, `blog.html`, artigos, etc.)
- O **WordPress** existente é usado só para hospedar **imagens e o CSS**
  (`wp-content/uploads/site-mpu/...`), que os arquivos `.html` carregam via link.
- Tudo fica dentro da pasta **`emp.elianebisposantos.com`**, na raiz da conta
  cPanel (`/home2/elian342/emp.elianebisposantos.com`).

## Passo a passo para atualizar uma página

1. Editar o arquivo localmente em `Desktop\claudeeliane\` (ex: `links.html`)
2. Acessar o **cPanel** (login da hospedagem — HostGator)
3. Abrir o **Gerenciador de Arquivos** (File Manager)
4. Entrar na pasta **`emp.elianebisposantos.com`**
5. Clicar em **Upload**
6. Selecionar o arquivo atualizado em `Desktop\claudeeliane\`
7. Quando perguntar se quer **substituir/sobrescrever** o arquivo existente,
   confirmar que sim
8. Aguardar a barra chegar a 100% — pronto, a página já está atualizada
   (ex: `https://emp.elianebisposantos.com/links.html`)

## Observações

- Esse processo serve para qualquer arquivo `.html` do site (basta repetir
  os passos 4–8 com o arquivo correto).
- Para imagens/CSS novos, o destino é uma subpasta dentro de
  `wp-content/uploads/site-mpu/` (dentro da mesma pasta `emp.elianebisposantos.com`).
- **Para as alunas**: este processo é específico da hospedagem HostGator/cPanel
  da Eliane. Cada aluna pode ter hospedagem diferente (ex: WordPress puro,
  outro provedor, etc.) — adaptar os passos conforme o caso na hora de criar
  o material para elas.
