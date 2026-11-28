# Declaração de autoria
# Nome: Marcus Vinícius Leite dos Santos
# Declaro que este código foi desenvolvido por mim, com base no meu próprio
# entendimento e esforço. Não houve plágio ou cópia integral de terceiros.
# Ferramentas de IA, quando utilizadas, foram apenas como apoio ao aprendizado
# e não para a geração integral deste código.

import json
from classes import Participante, Transferencia
from funcoes import cadastro, realizar_transferencia, validade_ids_transferencia, cons_historico, exibirtransacao, cons_qt_trans, listarParticipantes, listaTransacoes

operando = True

try:
    with open("usuarios.json", "r", encoding="utf-8") as arquivo:
        dados_usuarios = json.load(arquivo)

except (FileNotFoundError, json.JSONDecodeError):
    dados_usuarios = {}

while operando:
    opcao_consulta = 0
    escolhendo_menu = True
    while escolhendo_menu:
        print("\nTOTEM DE MOVIMENTAÇÕES - GAME-CON BAHIA POCKET\
            \n\
            \nOpções:\
            \n 1 - Cadastrar Usuário.\
            \n 2 - Realizar Transação.\
            \n 3 - Consultas.\
            \n 4 - Sair.\
        ")
        
        try:
            opcao = int(input("Insira sua opção de escolha: "))
            if opcao in (1, 2, 3, 4):
                escolhendo_menu = False
            else:
                print("\nOpção Incorreta.")
        except ValueError:
            print("\nEntrada Incorreta.")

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

            print(f"\nUsuário '{nome}' cadastrado com sucesso!\nID: {id}")
        case 2:
            #Nova Transação
            if dados_usuarios == {}:
                print("Não há usuarios cadastrados até o momento.")
                ids_validos = False
            else:
                (ids_validos, remetente, recebedor, valor) = validade_ids_transferencia(dados_usuarios)

            if ids_validos == True:
                (id_transferencia, rem_nome, rec_nome) = realizar_transferencia(remetente, recebedor, valor)
                print(f"TRANSFERÊNCIA REALIZADA COM SUCESSO!\n")

                exibirtransacao(id_transferencia, remetente, recebedor, valor)
                  
        case 3:
            #Consultando
            escolhendo_consulta = True
            while escolhendo_consulta:
                print("\nOpções de Consulta:\
                    \n 1 - Histórico de Participante específico.\
                    \n 2 - Participantes com determinada quantidade de transações.\
                    \n 3 - Transações Registradas\
                    \n 4 - Participantes cadastrados\
                    \n 5 - Retornar ao menu.\
                    ")
                try:
                    opcao_consulta = int(input("Insira sua opção de escolha: "))
                    if opcao_consulta in (1, 2, 3, 4, 5):
                        escolhendo_consulta = False
                    else:
                        print("Opção Incorreta.")
                except ValueError:
                    print("\nEntrada Incorreta.")

            match opcao_consulta:
                case 1:
                    cons_historico(dados_usuarios)
                case 2:
                    try:
                        meta = int(input("\nInsira uma meta de número de transações: "))
                        if meta >= 0:
                            cons_qt_trans(meta)
                        else:
                            print("Meta Inválida. Quantidade negativa.")
                    except ValueError:
                        print("\nEntrada Incorreta.")
                case 3:
                    print("\nLISTA DAS TRANSAÇÕES REGISTRADAS:\n")
                    listaTransacoes()
                case 4:
                    print("\nLISTA DOS PARTICIPANTES CADASTRADOS:\n")
                    listarParticipantes(dados_usuarios)
                case 5:
                    pass
        case 4:
            print("\nPrograma Encerrado.")
            operando = False

    if opcao != 4 and opcao_consulta != 5:
        input("\n\nAperte ENTER para continuar.")