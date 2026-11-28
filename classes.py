class Participante:
    def __init__(self, id, nome):
        self.id = id
        self.nome = nome
        self.transacoes_qtd = 0
        self.valorenviado = 0.0
        self.valorrecebido = 0.0

    #Converte os valores dos atributos do objeto para valores em chaves de um dicionário JSON
    def to_dict(self):
        return {
            "id":self.id,
            "nome":self.nome,
            "transacoes_qtd": self.transacoes_qtd,
            "valorenviado": self.valorenviado,
            "valorrecebido":self.valorrecebido
        }

class Transferencia:
    def __init__(self, id, remetente, recebedor, valor):
        self.id = id
        self.remetente = remetente
        self.recebedor = recebedor
        self.valor = valor

    #Converte os valores dos atributos do objeto para valores em chaves de um dicionário JSON
    def to_dict(self):
        return {
            "id":self.id,
            "remetente": self.remetente,
            "recebedor": self.recebedor,
            "valor":self.valor
        }
        
