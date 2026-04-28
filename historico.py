historico = []

def registrar_sessao(pc_numero, cliente, inicio, fim, tempo, valor):
    sessao = {
        "pc" : pc_numero,
        "cliente" : cliente,
        "inicio" : inicio,
        "fim" : fim,
        "tempo" : tempo,
        "valor" : valor   
}   
    
    historico.append(sessao)

def mostrar_historico():
    print('\n=== HISTÓRICO DE SESSÕES ===')

    for sessao in historico:
        print(
            f'PC {sessao["pc"]} | '
            f'Início {sessao["inicio"]} | '
            f'Cliente {sessao["cliente"]} | '
            f'Fim {sessao["fim"]} | '  
            f'Tempo: {sessao["tempo"]} | '
            f'Valor: R${sessao["valor"]:.2f}'
        )