"""
Sistema de Gestão e Cadastro de Dados - Turma de TI
Estado Atual: Adicionando funcionalidades e a Lista de Alunos da Turma de TI.
"""

__autor__ = "Marcos Vincios 'JR'"
__versao__ = "0.0.1"

__codigo_iniciado__ = "11/12/2026 15:56"
__codigo_finalizado__ = "11/12/2026 20:56"


import datetime as dtime
import random as rd
import Turma_TI as ti
from copy import deepcopy


# Cabeçalho do Sistema de Gestão e Cadastro da Turma de TI
print("="*99)
sessao_inicio = dtime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
print(f"\nSISTEMA DE CADASTRO E GESTÃO DA TURMA DE TI | Versão: {__versao__}\n"
      f"Iniciando Sessão em: {sessao_inicio}\n")
print("-"*99)


# Inicialização do Sistema, definindo uma lista fixa pronta, aleatória ou vazia
while True:
    print(f"\nDefinindo a Lista do Sistema\n\n"
          f"[1] Iniciar com a Lista da Turma Fixa Predefinida\n"
          f"[2] Iniciar com a Lista da Turma Gerada de Forma Aleatória\n"
          f"[3] Iniciar com a Lista da Turma Vazia\n")
    
    opcao_inicializacao = input("Escolha uma das opções de Lista da Turma de TI: ").strip()

    if opcao_inicializacao == "1":
        Turma_TI = deepcopy(ti.Turma_TI_fixa)
        print("\n-> [1] Turma Fixa Carregada e Definida\n")
        break

    elif opcao_inicializacao == "2":
        Turma_TI = ti.gerar_turma_aleatoria()
        print("\n -> [2] Turma Aleatória Carregada e Definida\n")
        break

    elif opcao_inicializacao == "3":
        Turma_TI = []
        print("\n -> [3] Turma Vazia Definida\n")
        break

    else:
        print("\nOpção Inválida.\nTente Novamente!")
        print("-"*99)


# Início do Sistema de Gestão e Cadastro
print("="*99)
print("\nIniciando o Menu de Gestão e Cadastro da Turma de TI...")
print("-"*99)
while True:
    print("\n[1] Exibir os Alunos da Turma de TI\n"
          "[2] Gerar as Matriculas dos Alunos\n"
          "[0] Sair\n")
    opcao = input("Digite uma opção: ").strip()

    print("-"*99)

    if opcao == "1":
        print("\nOpção Selecionada -> [1] Exibir os Alunos da Turma de TI")
        if not Turma_TI:
            print("\nA Turma não possui Alunos Cadastrados!\n")
        else:
            for i, aluno in enumerate(Turma_TI):
                if aluno["Matricula"] is None:
                    mat = "Matrícula não definida"
                else:
                    mat = aluno["Matricula"]

                print(f"\n[Aluno {i + 1:02d}] {aluno['Nome'].upper()}\n"
                      f"   Matrícula : {mat}\n"
                      f"   Curso     : {aluno['Curso'][0]} ({aluno['Curso'][1]})\n"
                      f"   Admissão  : {aluno['Admissao'][0]}/{aluno['Admissao'][1]:02d}\n"
                      f"   Notas     : Nota 1: {aluno['Notas'][0]:.1f} | Nota 2: {aluno['Notas'][1]:.1f}")
                print("-" * 60)

            print(f"\nTotal de Alunos Registrados na Turma: {len(Turma_TI)}")
        print("-"*99)

    elif opcao == "2":
        print("\nOpção Selecionada -> [2] Gerar as Matriculas dos Alunos\n")

        if not Turma_TI:
            print("A Turma não possui Alunos Cadastrados!\n")

        else:
            matriculas_existentes = []

            for aluno in Turma_TI:
                if aluno["Matricula"] is not None:
                    matriculas_existentes.append(aluno["Matricula"])

            novas_matriculas = 0

            for aluno in Turma_TI:
                if aluno["Matricula"] is None:
                    if len(aluno["Curso"]) < 2 or not aluno["Curso"][1]:
                        print(f"Curso e/ou sigla não definida para {aluno['Nome']}.\nMatrícula não realizada.")
                        continue

                    ano, semestre = aluno["Admissao"]
                    nome_curso, sigla = aluno["Curso"]

                    while True:
                        num_aleatorio = rd.randint(1, 9999)
                        nova_matricula = f"{ano}{semestre:02d}{sigla}{num_aleatorio:03d}"

                        if nova_matricula not in matriculas_existentes:
                            break

                    aluno["Matricula"] = nova_matricula
                    matriculas_existentes.append(nova_matricula)
                    novas_matriculas += 1
                    print(f"-> Matrícula [{nova_matricula}] gerada para {aluno['Nome']}")

            if novas_matriculas == 0:
                print("Nenhum aluno pendente recebeu matrícula!")
            else:
                print(f"\nTotal de novas matrículas geradas: {novas_matriculas}")

        print("-"*99)

    elif opcao == "0":
        print("\nOpção Selecionada -> [0] Sair")
        print("\nFinalizando Programa...")
        print("-"*99)
        break

    else:
        print("\nOpção Inválida.\nTente Novamente!")
        print("-"*99)


sessao_fim = dtime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
print(f"\nPrograma Encerrado! Finalizado em: {sessao_fim}\n")
print(f"Obrigado por utilizar meu Sistema! Desenvolvido por {__autor__} :3 | Versão {__versao__}")
print("="*99)