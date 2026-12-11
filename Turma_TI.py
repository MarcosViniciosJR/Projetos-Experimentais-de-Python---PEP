"""
Base de Dados - Turma de TI
Contém uma base fixa de dados para testes padrão e uma lista gerada aleatoriamente.
"""
import datetime as dtime
from faker import Faker
import random as rd


__autor__ = "Marcos Vincios 'JR'"


faker = Faker("pt_BR")


# Lista predefinida de Cursos e suas probabilidades (%)
Cursos_TI = [
    [
        ["Análise e Desenvolvimento de Sistemas", "ADS"],
        ["Ciência da Computação", "CC"],
        ["Sistemas de Informação", "SI"],
        ["Engenharia de Software", "ES"]
    ],
    [40, 25, 20, 15]
]


# Turma predefinida fixa para a Opção [1]
Turma_TI_fixa = [
    {
        "Matricula": "202401ADS001",
        "Nome": "Tiago Oliveira Santos",
        "Curso": ["Análise e Desenvolvimento de Sistemas", "ADS"],
        "Admissao": [2024, 1],
        "Notas": [3.8, 6.2]
    },
    {
        "Matricula": None,
        "Nome": "Ana Clara Souza Almeida",
        "Curso": ["Sistemas de Informação", "SI"],
        "Admissao": [2026, 2],
        "Notas": [9.0, 9.5]
    },
    {
        "Matricula": "202202CC002",
        "Nome": "Sofia Ribeiro",
        "Curso": ["Ciência da Computação", "CC"],
        "Admissao": [2022, 2],
        "Notas": [8.5, 9.2]
    },
    {
        "Matricula": None,
        "Nome": "Pedro Henrique Rocha Vasconcelos",
        "Curso": ["Engenharia de Software", "ES"],
        "Admissao": [2023, 1],
        "Notas": [4.2, 5.0]
    },
    {
        "Matricula": "202501ADS003",
        "Nome": "Júlia Vitória Pereira Batista",
        "Curso": ["Análise e Desenvolvimento de Sistemas", "ADS"],
        "Admissao": [2025, 1],
        "Notas": [7.8, 8.1]
    },
    {
        "Matricula": None,
        "Nome": "Carlos Eduardo de Oliveira e Silva",
        "Curso": ["Ciência da Computação", "CC"],
        "Admissao": [2025, 2],
        "Notas": [5.5, 6.8]
    },
    {
        "Matricula": "202301SI004",
        "Nome": "Maria Eduarda Albuquerque Cavalcanti Rezende",
        "Curso": ["Sistemas de Informação", "SI"],
        "Admissao": [2023, 1],
        "Notas": [6.0, 7.5]
    },
    {
        "Matricula": None,
        "Nome": "Mariana Costa Ferreira",
        "Curso": ["Engenharia de Software", "ES"],
        "Admissao": [2026, 1],
        "Notas": [7.0, 8.4]
    }
]


# Turma Aleatória para a Opção [2]

# Gerador de Nome Aleatório de Cada Aluno
def gerar_nome_variado():
    nome_aluno = [faker.first_name()]
    tamanho_nome = rd.randint(2, 4)

    while len(nome_aluno) < tamanho_nome:
        sobrenome = faker.last_name()
        if sobrenome not in nome_aluno:
            nome_aluno.append(sobrenome)
    return " ".join(nome_aluno)


# Gerador da Turma Aleatória
def gerar_turma_aleatoria():
    tamanho_turma = rd.randint(5, 20)
    Turma_TI_Aleatoria = []
    ano_atual = dtime.datetime.now().year

    for _ in range(tamanho_turma):
        nome = gerar_nome_variado()
        curso = rd.choices(Cursos_TI[0], weights=Cursos_TI[1])[0]

        ano = rd.randint(ano_atual - 4, ano_atual)
        semestre = rd.randint(1, 2)

        # Calculador das notas, baseado em pontos de "QI", determinando o alcance médio das notas
        # Obs.: esse valor não dita nenhum dado do aluno, é apenas um valor adicional para o cálculo de suas notas
        qi_base = rd.randint(25, 90)

        nota1 = round(rd.triangular(0, 100, max(0, qi_base - 8)) / 10, 1)
        nota2 = round(rd.triangular(0, 100, max(0, qi_base - 8)) / 10, 1)

        aluno = {
            "Matricula": None,
            "Nome": nome,
            "Curso": curso,
            "Admissao": [ano, semestre],
            "Notas": [nota1, nota2]
        }
        Turma_TI_Aleatoria.append(aluno)

    return Turma_TI_Aleatoria