import json
from classes import Participante, Transferencia

def cadastro(nome):
    try:
        with open("usuarios.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            
            #Transforma o dicionario em uma lista de chaves, põe ela ao contrário, usa o next para pegar o primeiro elemento
            #e como ele é str, converte para número inteiro
            ultimo_id = int(next(reversed(list(dados))))

    except (FileNotFoundError, json.JSONDecodeError):
        dados = {}
        ultimo_id = 0

    participante = Participante(ultimo_id+1, nome)

    dados[str(participante.id)] = participante.to_dict()

    with open("usuarios.json", "w", encoding="utf-8") as arquivo_escrever:
        json.dump(dados, arquivo_escrever, indent=4, ensure_ascii=False)

    return participante.id, dados

def realizar_transferencia(id_remetente, id_recebedor, valor):
    try:
        with open("transferencias.json", "r", encoding="utf-8") as arq_transf:
            dados_transf = json.load(arq_transf)
            
            #Transforma o dicionario em uma lista de chaves, põe ela ao contrário, usa o next para pegar o primeiro elemento
            #e como ele é str, converte para número inteiro
            ultimo_id = int(next(reversed(list(dados_transf))))

    except (FileNotFoundError, json.JSONDecodeError):
        dados_transf = {}
        ultimo_id = 0

    transferencia = Transferencia(ultimo_id+1, id_remetente, id_recebedor, valor)

    dados_transf[transferencia.id] = transferencia.to_dict()


    #BUSCA DO NOME
    with open("usuarios.json", "r", encoding="utf-8") as arquivo:
        dados_usuarios = json.load(arquivo)
        for user in dados_usuarios:
            if user == str(id_remetente):
                rem_nome = dados_usuarios[user]["nome"]
            if user == str(id_recebedor):
                rec_nome = dados_usuarios[user]["nome"]

    #Função Auxiliar
    atualizaParticipantes(id_remetente, id_recebedor, dados_usuarios, valor)

        
    #ADICIONA A TRANSFERÊNCIA FEITA
    with open("transferencias.json", "w", encoding="utf-8") as arquivo_escrever:
        json.dump(dados_transf, arquivo_escrever, indent=4, ensure_ascii=False)

    return transferencia.id, rem_nome, rec_nome

def validade_ids_transferencia(dados_usuarios):
    ids_validos = False
    continuar = "S"
    while ids_validos == False and continuar == "S":
        rem_valido = rec_valido = False
        try:
            remetente = int(input("\n[Remetente] Insira o seu ID: "))
            valor = input("Valor da Transferência: ")
            valor = valor.replace(",", ".")
            valor = float(valor)
            recebedor = int(input("[Recebedor] Insira o ID para o qual deseja enviar: "))

            for id in dados_usuarios:
                if int(id) == remetente:
                    rem_valido = True
                if int(id) == recebedor:
                    rec_valido = True
            if rem_valido == True and rec_valido == True and valor > 0:
                ids_validos = True
                return (ids_validos, remetente, recebedor, valor)
            elif valor <= 0:
                print("\nValor Inválido.")
            else:
                print("\nPelo menos um dos IDs constados na tentativa de transferência não existem. Tente novamente.")

        except ValueError:
            print("Entrada Incorreta.")

        if ids_validos == False:
            opcao_valida = False
            while opcao_valida == False:
                try:
                    opcao_continuar = int(input(
                        "\n1 - Retornar ao menu.\
                        \n2 - Tentar realizar transação novamente.\
                        \n\
                        \nInsira sua opção: "
                        ))

                    if opcao_continuar in (1, 2):
                        opcao_valida = True
                        if opcao_continuar == 1:
                            print("Retornando ao menu.")
                            continuar = "N"
                            return (ids_validos, 0, 0, 0)
                        elif opcao_continuar == 2:
                            continuar = "S"

                    else:
                        print("\nOpção Inválida.")
                
                except ValueError:
                    print("\nEntrada Incorreta.")
                    

def exibirtransacao(id_transferencia, remetente, recebedor, valor):
    
    with open("usuarios.json", "r", encoding="utf-8") as arq_transf:
        dados_usuarios = json.load(arq_transf)

    rem_nome = dados_usuarios[str(remetente)]["nome"]
    rec_nome = dados_usuarios[str(recebedor)]["nome"]

    print(f"\n  ⌜         ID TRANSFERÊNCIA : {id_transferencia}\
            \n |  Remetente: {rem_nome} [ID {remetente}]\
            \n |  Recebedor: {rec_nome} [ID {recebedor}]\
            \n |\
            \n |         Valor encaminhado: {valor:.2f}\
            \n  ∟")


def atualizaParticipantes(id_remetente, id_recebedor, dados_usuarios, valor):
    
    #1º INCREMENTA UMA UNIDADE A QUANT. DE TRANSAÇÕES AO REMETENTE E RECEBEDOR. 
    #E SE O ID DE AMBOS FOR O MESMO, LOGO A MESMA PESSOA, CONSIDERA 
    #SOMENTE FEITA UMA TRANSFERÊNCIA E PORTANTO SOMENTE UM INCREMENTO
    
    #2º INCREMENTA O VALOR ENVIADO E RECEBIDO PELO REMETENTE E RECEBEDOR RESPECTIVAMENTE.
    #INDEPENDENTE SE O ID FOR O MESMO
    if id_remetente != id_recebedor:
        dados_usuarios[str(id_remetente)]["transacoes_qtd"] += 1
        dados_usuarios[str(id_remetente)]["valorenviado"] += valor
        
        dados_usuarios[str(id_recebedor)]["transacoes_qtd"] += 1
        dados_usuarios[str(id_recebedor)]["valorrecebido"] += valor
    else:
        dados_usuarios[str(id_remetente)]["transacoes_qtd"] += 1
        dados_usuarios[str(id_remetente)]["valorenviado"] += valor
        dados_usuarios[str(id_remetente)]["valorrecebido"] += valor

    #ATUALIZA ALTERAÇÕES DE QTD TRANSACOES E VALORES PARA OS USUARIOS
    with open("usuarios.json", "w", encoding="utf-8") as arquivo_escrever:
        json.dump(dados_usuarios, arquivo_escrever, indent=4, ensure_ascii=False)


#Histórico de Participante específico.
def cons_historico(dados_usuarios):
    (id_valido, id_consulta) = validade_id_consultado(dados_usuarios)

    if id_valido:
        print(f"\nHISTORICO DO PARTICIPANTE - {dados_usuarios[str(id_consulta)]["nome"].upper()}")

        try:
            with open("transferencias.json", "r", encoding="utf-8") as arq_transf:
                dados_transf = json.load(arq_transf)

                nao_achou = True
                for transferencia in dados_transf:
                    if dados_transf[transferencia]["remetente"] == id_consulta or dados_transf[transferencia]["recebedor"] == id_consulta:
                        nao_achou = False
                        id_transferencia =dados_transf[transferencia]["id"]
                        id_remetente = dados_transf[transferencia]["remetente"]
                        id_recebedor = dados_transf[transferencia]["recebedor"]
                        valor_transferencia = dados_transf[transferencia]["valor"]

                        exibirtransacao(id_transferencia, id_remetente, id_recebedor, valor_transferencia)
                if nao_achou:
                    print("Sem registros de movimentações envolvendo esse participante.")
        except (FileNotFoundError, json.JSONDecodeError):
            print("Não há registros de transações até o momento.")


def validade_id_consultado(dados_usuarios):
    id_valido = False
    continuar = "S"
    while id_valido == False and continuar == "S":
        try:
            id_consulta = int(input("Insira o ID do usuário que deseja consultar: "))

            id_valido = False
            for id in dados_usuarios:
                if int(id) == id_consulta:
                    id_valido = True
                    return (id_valido, id_consulta)
            if id_valido == False:
                print("\nID inexistente.")
        except ValueError:
            print("Entrada Incorreta.")

        if id_valido == False:

            opcao_valida = False
            while opcao_valida == False:
                try:
                    opcao_continuar = int(input(
                        "\n1 - Retornar ao menu.\
                        \n2 - Tentar consultar novamente.\
                        \n\
                        \nInsira sua opção: "
                        ))

                    if opcao_continuar in (1, 2):
                        opcao_valida = True
                        if opcao_continuar == 1:
                            print("Retornando ao menu.")
                            continuar = "N"
                            return (id_valido, 0)
                        elif opcao_continuar == 2:
                            continuar = "S"

                    else:
                        print("\nOpção Inválida.")
                
                except ValueError:
                    print("\nEntrada Incorreta.")

#Participantes com determinada quantidade de transações.
def cons_qt_trans(meta):

    with open("usuarios.json", "r", encoding="utf-8") as arq_usuarios:
        dados_usuarios = json.load(arq_usuarios)

    atingiram_meta = []

    for user in dados_usuarios:
        if dados_usuarios[user]["transacoes_qtd"] >= meta:
            atingiram_meta.append((dados_usuarios[user]["id"],dados_usuarios[user]["transacoes_qtd"]))

    tamanho = len(atingiram_meta)
    for i in range(0, tamanho-1):
        max = i
        for j in range(i+1, tamanho):
            # Encontra o maior
            if atingiram_meta[j][1] > atingiram_meta[max][1]:
                max = j
        atingiram_meta[i], atingiram_meta[max] = atingiram_meta[max], atingiram_meta[i]

    for user in atingiram_meta:
        print(f"\n  ⌜         ID PARTICIPANTE : {user[0]}\
                \n |  Nome: {dados_usuarios[str(user[0])]["nome"]}\
                \n |  Nº Transações: {dados_usuarios[str(user[0])]["transacoes_qtd"]} \
                \n  ∟")

    if atingiram_meta == []:
        print("\n" \
        "Não há usuários que tenham atingido esse número de participações em transferências.")

def listarParticipantes(dados_usuarios):

    for participante in dados_usuarios:
        print(f"\n  ⌜         ID PARTICIPANTE : {participante}\
                \n |  Nome: {dados_usuarios[participante]["nome"]}\
                \n |  Nº Transações: {dados_usuarios[participante]["transacoes_qtd"]} \
                \n |  Valor Enviado: {dados_usuarios[participante]["valorenviado"]:.2f} \
                \n |  Valor Recebido: {dados_usuarios[participante]["valorrecebido"]:.2f} \
                \n  ∟\n")
    if dados_usuarios == {}:
        print("\nSem usuários cadastrados até o momento")

def listaTransacoes():
    try:
        with open("transferencias.json", "r", encoding="utf-8") as arq_transf:
            dados_transf = json.load(arq_transf)

    except (FileNotFoundError, json.JSONDecodeError):
        dados_transf = {}
    if dados_transf == {}:
        print("\nSem registros de tranferências até o momento.")
    else:
        for transferencia in dados_transf:
            id_transferencia = dados_transf[transferencia]["id"]
            id_remetente = dados_transf[transferencia]["remetente"]
            id_recebedor = dados_transf[transferencia]["recebedor"]
            valor_transferencia = dados_transf[transferencia]["valor"]

            exibirtransacao(id_transferencia, id_remetente, id_recebedor, valor_transferencia)
       