import config
import database
import movimentacao
import financeiro as fin
from relatorios import mostrar_vagas, mostrar_relatorios, mostrar_faturamento
from relatorios import mostrar_precos, mostrar_comprovante, mostrar_resumo_final


def mostrar_menu():
    print()
    print("-" * 37)
    print("  SMARTPARK - SISTEMA")
    print("-" * 37)
    print("1 - Registrar entrada de veículo")
    print("2 - Registrar a saída de veículo")
    print("3 - Consultar vagas disponíveis")
    print("4 - Consultar faturamento")
    print("5 - Relatório de movimentações")
    print("6 - Consultar tabela de preços")
    print("0 - Encerrar sistema")
    print("-" * 37)


def ler_opcao():
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        opcao = -1
    return opcao


database.criar_tabelas()

print("Bem vindo ao SMARTPARK")
print("Horário de funcionamento: ", config.HORARIO_FUINCIONAMENTO)

opcao = -1
while opcao != 0:
    mostrar_menu()
    opcao = ler_opcao()
    print()

    # os números agora vêm sempre do banco de dados
    ocupadas = database.contar_ocupadas()

    match opcao:
        case 1:
            if movimentacao.tem_vaga(ocupadas):
                placa = movimentacao.pedir_placa()
                movimentacao.registrar_entrada(placa)
            else:
                print("Estacionamento lotado! Impossível registrar entrada agora.")

        case 2:
            if movimentacao.tem_veiculo(ocupadas):
                placa = movimentacao.pedir_placa()
                if database.veiculo_estacionado(placa):
                    horas = movimentacao.pedir_horas()
                    valor = fin.calcular_cobranca(horas)
                    movimentacao.registrar_saida(placa, horas, valor)
                    mostrar_comprovante(horas, valor, database.contar_ocupadas())
                else:
                    print("Não há veículo estacionado com essa placa")
            else:
                print("Não tem nenhum veículo estacionado")

        case 3:
            mostrar_vagas(ocupadas)

        case 4:
            mostrar_faturamento(database.faturamento_total(), database.total_saidas())

        case 5:
            mostrar_relatorios(database.total_entradas(), database.total_saidas(),
                               ocupadas, database.faturamento_total())

        case 6:
            mostrar_precos()

        case 0:
            print("Sistema encerrado")
            mostrar_resumo_final(database.total_entradas(), database.total_saidas(),
                                 database.faturamento_total())

        case _:
            print("Opção invalida! Digite um número de 0 à 6")