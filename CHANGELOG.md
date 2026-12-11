# Changelog

Todas as atualizações e mudanças notáveis deste projeto serão documentadas neste arquivo.


## [0.0.0] - 11/12/2026 14:29

Criando a estrutura base do sistema do menu.


### Adicionado

- `codigo_principal.py`:
  - Cabeçalho com metadados do projeto (`__autor__`, `__versao__`, `__codigo_iniciado__`, `__codigo_finalizado__`).
  - Registro automático de data e hora no início e no encerramento da sessão.
  - Loop principal do menu (`while True`) com opção `0 - Sair`, validação de entrada e créditos finais.
- `README.md` & `CHANGELOG.md`:
  - Documentação inicial e histórico de versões do projeto.

## [0.0.1] - 11/12/2026 20:56

Implementação de dados (fixa e aleatória) de alunos e das funcionalidades iniciais de exibição e geração de matrículas.

### Adicionado

- `Turma_TI.py`:
  - Base de dados predefinida (`Turma_TI_fixa`) contendo alunos com estrutura padronizada (`Matricula`, `Nome`, `Curso` como `[Nome, Sigla]`, `Admissao` como `[Ano, Semestre]` e `Notas`).
  - Gerador de nomes variados (`gerar_nome_variado()`) utilizando a biblioteca `Faker` (`pt_BR`).
  - Gerador dinâmico de turmas (`gerar_turma_aleatoria()`):
    - Sorteio de cursos com probabilidades ponderadas (`random.choices`) seguindo a proporção definida em `Cursos_TI` (ADS 40%, CC 25%, SI 20%, ES 15%).
    - Geração de notas individuais coerentes por aluno via distribuição triangular (`random.triangular`), utilizando um índice base (`qi_base`) como moda para manter consistência entre a Nota 1 e a Nota 2.

- `Sistema_Turma_TI.py`:
  - Menu de inicialização permitindo escolher entre Turma Fixa (com `deepcopy`), Turma Aleatória ou Turma Vazia.
  - Opção `[1] Exibir os Alunos da Turma de TI` com formatação detalhada e contagem total de registros.
  - Opção `[2] Gerar as Matriculas dos Alunos` no formato `AAAASSSIGLANNN` (ano, semestre de 2 dígitos, sigla do curso e número aleatório único de 1 a 9999 com zeros à esquerda para valores menores que 3 dígitos), validando a existência da sigla do curso e evitando duplicidades.

### Alterado

- `codigo_principal.py` renomeado para `Sistema_Turma_TI.py` para melhor refletir o escopo do projeto.
- `README.md`: Atualizado com a descrição das novas funcionalidades, lista de arquivos e dependência `Faker`.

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