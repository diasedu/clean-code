DESCONTO_VIP     = 0.15
DESCONTO_REGULAR = 0.05

CLIENTE_VIP     = 'vip'
CLIENTE_REGULAR = 'reg'

TIPOS_CLIENTE_PERMITIDOS = [CLIENTE_VIP, CLIENTE_REGULAR]

def obter_total_carrinho(itens: list, tipo_cliente: str) -> dict:
    if len(itens) <= 0:
        print('A lista de entrada está vazia.')
        return None

    total = 0

    tipo_cliente = tipo_cliente.lower()
    for item in itens:
        preco = float(item.get('preco'))
        qtd   = int(item.get('qtd'))

        recalcula_total = deve_recalcular_total(qtd)
        
        if recalcula_total:
            total = recalcular_total(total, preco, qtd)

    percentual = obter_percentual(tipo_cliente)
    desconto   = calcular_desconto(total, percentual)

    total_com_desconto = aplicar_desconto(total, desconto)

    frete = obter_frete(total_com_desconto)

    total_final = aplicar_frete(total_com_desconto, frete)

    return {
        "total"   : total_final,
        "desconto": desconto,
        "frete"   : frete
    }


def obter_percentual(tipo_cliente: str) -> float:
    if tipo_cliente == CLIENTE_VIP: 
        return DESCONTO_VIP

    if tipo_cliente == CLIENTE_REGULAR:
        return DESCONTO_REGULAR

    return 0
    
def recalcular_total(total_acumulado: float, preco: float, qtd: int) -> float:
    return total_acumulado + (preco * qtd)

def deve_recalcular_total(qtd: int) -> bool:
    return qtd > 0

def calcular_total_com_desconto(total: float, desconto: float) -> float:
    return total - (total * desconto)

def calcular_desconto(total: float, percentual: float) -> float:
    return total * percentual

def aplicar_desconto(total: float, desconto: float) -> float:
    return total - desconto

def obter_frete(total: float) -> float:
    return 0 if total >= 200 else 25

def aplicar_frete(total: float, frete: float) -> float:
    return total + frete

def executar():
    itens = [
        {"nome": "Teclado", "preco": 120, "qtd": 1},
        {"nome": "Mouse", "preco": 50.0, "qtd": 2},
        {"nome": "Cabo", "preco": 15.0, "qtd": 0},
    ]

    dados_carrinho = obter_total_carrinho(itens=itens, tipo_cliente='novo')

    if dados_carrinho is None:
        return

    total_formatado = round(dados_carrinho.get('total'), 2)
    desconto        = round(dados_carrinho.get('desconto'), 2)
    frete           = dados_carrinho.get('frete')

    print(f'Total: R$ {total_formatado} (desconto: R$ {desconto}, frete: R$ {frete})')


executar()