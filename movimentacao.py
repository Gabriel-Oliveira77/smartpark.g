import config
import database


def ocupacao_positiva(ocupadas):
    if ocupadas < 0 or ocupadas > config.CAPACIDADE_MAXIMA:
        return False
    return True


def tem_vaga(ocupadas):
    return ocupacao_positiva(ocupadas) and ocupadas < config.CAPACIDADE_MAXIMA


def tem_veiculo(ocupadas):
    return ocupacao_positiva(ocupadas) and ocupadas > 0


def pedir_placa():
    placa = ""
    while placa == "":
        placa = input("Informe a placa do veículo: ").strip().upper()
        if placa == "":
            print("A placa não pode ficar vazia")
    return placa


def registrar_entrada(placa):
    if database.veiculo_estacionado(placa):
        print("Esse veículo já está estacionado!")
        return False
    database.registrar_entrada(placa)
    vagas_livres = config.CAPACIDADE_MAXIMA - database.contar_ocupadas()
    print("Entrada registrada com sucesso!")
    print("Vagas livres: ", vagas_livres)
    return True


def registrar_saida(placa, horas, valor):
    database.registrar_saida(placa, horas, valor)


def pedir_horas():
    valido = False
    horas = 0
    while not valido:
        try:
            horas = int(input("Quantas horas o veículo ficou: "))
        except ValueError:
            print("Informe só números inteiros")
        else:
            if horas <= 0:
                print("O valor informado precisa ser maior que 0")
            else:
                valido = True
        finally:
            print("---------------------------------")
    return horas
