# Declaração de autoria
# Nome: Marcus Vinícius Leite dos Santos
# Declaro que este código foi desenvolvido por mim, com base no meu próprio
# entendimento e esforço. Não houve plágio ou cópia integral de terceiros.
# Ferramentas de IA, quando utilizadas, foram apenas como apoio ao aprendizado
# e não para a geração integral deste código.

import json
from classes import Participante, Transferencia
from funcoes import cadastro, realizar_transferencia, cons_historico, exibirtransacao, cons_qt_trans

operando = True

try:
    with open("usuarios.json", "r", encoding="utf-8") as arquivo:
        dados_usuarios = json.load(arquivo)

except (FileNotFoundError, json.JSONDecodeError):
    dados_usuarios = {}

while operando:
    escolhendo_menu = True
    while escolhendo_menu:
        print("\nTOTEM DE MOVIMENTAÇÕES - GAME-CON BAHIA POCKET\
            \n\
            \nOpções:\
            \n 1 - Cadastrar Usuário.\
            \n 2 - Realizar Transação.\
            \n 3 - Consultar Transações.\
            \n 4 - Sair.\
        ")
        
        try:
            opcao = int(input("Insira sua opção de escolha: "))
            if opcao in (1, 2, 3, 4):
                escolhendo_menu = False
            else:
                print("Opção Incorreta.")
        except ValueError:
            print("Entrada Incorreta.")

    match opcao:
        case 1:
            #Cadastro
            nome_valido = False
            while nome_valido == False:
                nome = input("Insira o nome do usuário a ser cadastrado: ")
                if nome not in("", ".", ",", " "):
                    nome_valido = True
                else:
                    print("Nome Inválido")
            #Pega ultimo ID  e expõe
            id, dados_usuarios = cadastro(nome)

            print(f"Usuário '{nome}' cadastrado com Sucesso!\nID: {id}")
        case 2:
            #Nova Transação
            rem_valido = rec_valido = False
            while rem_valido == False or rec_valido == False:
                rem_valido = rec_valido = False
                try:
                    remetente = int(input("[Remetente] Insira o seu ID: "))
                    valor = float(input("Valor da Transferência: "))
                    recebedor = int(input("[Recebedor] Insira o ID para o qual deseja enviar: "))

                    for id in dados_usuarios:
                        if int(id) == remetente:
                            rem_valido = True
                        if int(id) == recebedor:
                            rec_valido = True
                    if rem_valido == False or rec_valido == False:
                        print("Pelo menos um dos IDs constados na tentativa de transferência não existem. Tente novamente.")

                except ValueError:
                    print("Entrada Incorreta.")


            (id_transferencia, rem_nome, rec_nome) = realizar_transferencia(remetente, recebedor, valor)
            print(f"TRANSFERÊNCIA REALIZADA COM SUCESSO!\n")

            exibirtransacao(id_transferencia, remetente, recebedor, valor)
                  
        case 3:
            #Consultando
            escolhendo_consulta = True
            while escolhendo_consulta:
                print("Opções de Consulta:\
                    \n 1 - Histórico de Participante específico.\
                    \n 2 - Participantes com determinada quantidade de transações.\
                    \n 3 - Retornar ao menu.\
                    ")
                try:
                    opcao_consulta = int(input("Insira sua opção de escolha: "))
                    if opcao_consulta in (1, 2, 3):
                        escolhendo_consulta = False
                    else:
                        print("Opção Incorreta.")
                except ValueError:
                    print("Entrada Incorreta.")

            match opcao_consulta:
                case 1:
                    cons_historico(dados_usuarios)
                case 2:
                    try:
                        meta = int(input("Insira uma meta de número de transações: "))
                    except ValueError:
                        print("Entrada Incorreta.")

                    cons_qt_trans(meta)
                case 3:
                    pass
        case 4:
            print("\nPrograma Encerrado.")
            operando = False
            print("Opção Incorreta.")