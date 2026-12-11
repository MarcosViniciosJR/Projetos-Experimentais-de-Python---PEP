# Sistema de Gestão e Cadastro de Dados - Turma de TI
Projeto Experimental em Python (PEP) para gerenciar os dados e cadastros de uma turma de TI.

Versão Atual: v0.0.1 (Registro do histórico completo no CHANGELOG.md).


## Funcionalidades do Sistema (Em desenvolvimento)

**Inicialização da Base de Dados:**
- `[1]` **Iniciar com a Lista da Turma Fixa Predefinida:** Carrega a Lista da Turma Fixa Predefinida (protegida via `deepcopy`).
- `[2]` **Iniciar com a Lista da Turma Gerada de Forma Aleatória:** Gera uma Lista de Turma de forma aleatória (com nomes, cursos, admissão e notas variadas) fazendo uso de Random e Faker.
- `[3]` **Iniciar com a Lista da Turma Vazia:** Começa com a Lista da Turma Vazia.

**Menu Principal:**
- `[1]` **Exibir os Alunos da Turma de TI:** Exibe a lista de todos os alunos cadastrados na turma, mostrando matrícula, curso (nome e sigla), período de admissão (Ano/Semestre) e notas.
- `[2]` **Gerar as Matrículas dos Alunos:** Gera matrículas únicas no padrão `Ano` + `Semestre` + `SIGLA` + `Valor Aleatorio` (número aleatório de `1` a `9999` com preenchimento de zeros à esquerda) apenas para alunos com matrícula vazia (`None`).
- `[0]` **Sair:** Encerra o programa.

*Obs.: Outras opções de cadastro manual e cálculos ainda estão em andamento*


## Arquivos do Projeto

- `Sistema_Turma_TI.py`: Código principal do sistema com a interface de menu e regras de gestão da Turma de TI.
- `Turma_TI.py`: Módulo de base de dados contendo a lista predefinida fixa (`Turma_TI_fixa`) e o gerador de turma aleatória (`gerar_turma_aleatoria()`).
- `CHANGELOG.md`: Histórico de versões e atualizações do projeto.
- `README.md`: Documentação principal.


## Pré-requisitos

Para utilizar a geração de turma aleatória, é necessário instalar a biblioteca `Faker`:

```bash
pip install faker

## Autor

Marcos Vincios 'JR'