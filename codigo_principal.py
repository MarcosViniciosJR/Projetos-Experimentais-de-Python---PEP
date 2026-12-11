"""
Sistema de cadastro e gestão de dados fictícios - Turma de TI
Estado Atual: Projetando o Menu do Cadastro da Turma de TI.
"""
import datetime as dtime

__autor__ = "Marcos Vincios 'JR'"
__versao__ = "0.0.0"

__codigo_iniciado__ = "11/12/2026 ~13:00"
__codigo_finalizado__ = "11/12/2026 14:29"

print("="*99)
sessao_inicio = dtime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
print(f"\nCADASTRO E GESTÃO DA TURMA DE TI | Versão: {__versao__}\n"
      f"Iniciando Sessão em: {sessao_inicio}\n")

print("-"*99)

while True:
    print("\n0- Sair\n")
    opcao = input("Digite uma opção: ").strip()


    if opcao == "0":
        print("\nOpção Selecionada -> 0- Sair")
        print("\nFinalizando Programa...")
        print("-"*99)
        break

    else:
        print("\nOpção Inválida Selecionada.\nTente Novamente!")
        print("-"*99)
sessao_fim = dtime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
print(f"\nPrograma Encerrado! Finalizado em: {sessao_fim}\n")
print(f"Obrigado por utilizar meu Sistema! Desenvolvido por {__autor__} :3 | Versão {__versao__}")
print("="*99)