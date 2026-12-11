# Changelog

Todas as atualizações e mudanças notáveis deste projeto serão documentadas neste arquivo.


## [0.0.0] - 11/12/2026 14:29
Criando a estrutura base do sistema de menu.


### Adicionado

- `codigo_principal.py`:
  - Cabeçalho com metadados do projeto (`__autor__`, `__versao__`, `__codigo_iniciado__`, `__codigo_finalizado__`).
  - Registro automático de data e hora no início e no encerramento da sessão.
  - Loop principal do menu (`while True`) com opção `0 - Sair`, validação de entrada e créditos finais.
- `README.md` & `CHANGELOG.md`:
  - Documentação inicial e histórico de versões do projeto.

<!-- 
====================================================================
COLA RÁPIDA DE ATUALIZAÇÃO (Invisível no GitHub - Copie e cole acima)
====================================================================

## [X.Y.Z] - DD/MM/AAAA HH:MM
### Adicionado
- `nome_arquivo.arq`:
  - descrição da adição

### Alterado
- `nome_arquivo.arq`:
  - descrição da alteração

### Corrigido
- `nome_arquivo.arq`:
  - descrição da correção

====================================================================
COMANDOS BÁSICOS DO GIT (Fluxo de envio para o GitHub)
====================================================================

--- APENAS NA PRIMEIRA VEZ (Criar e conectar repositório novo) ---
0. Iniciar o Git na pasta, conectar ao GitHub e enviar pela 1ª vez:
   git init
   git add .
   git commit -m "descrição da atualização (v0.0.0)"
   git branch -M main
   git remote add origin https://github.com
   git push -u origin main

--- FLUXO DO DIA A DIA (Atualizações seguintes) ---
1. Conferir o que foi alterado:
   git status

2. Preparar os arquivos para salvar:
   git add .

3. Registrar a versão localmente (use o prefixo certo):
   git commit -m "descrição da nova atualização (vX.Y.Z)"

4. Enviar as alterações para o GitHub:
   git push

====================================================================
GERAR EXECUTÁVEL (.EXE) COM PYINSTALLER (Windows PowerShell/Terminal)
====================================================================
0. Instalar o PyInstaller (apenas na primeira vez):
   pip install pyinstaller

1. Limpar o .exe e pastas temporárias da versão anterior:
   Remove-Item -Recurse -Force build, dist, *.spec -ErrorAction SilentlyContinue

2. Gerar um novo .exe único (o arquivo final fica dentro da pasta "dist"):
   pyinstaller --onefile --clean nome_arquivo.py

   (Opcional - se quiser salvar com o número da versão no nome):
   pyinstaller --onefile --clean --name "nome_arquivo.py_vX.Y.Z" nome_arquivo.py
====================================================================
-->