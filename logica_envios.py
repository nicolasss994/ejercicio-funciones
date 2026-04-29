def crear_envio(lista_envios, nombre_cliente, sector, valor_producto):
    print("-"*15, " DATOS DEL ENVIO ", "-"*15)
    print(f"Nombre cliente: {nombre_cliente}")
    print(f"Sector: {sector}")
    print(f"Valor: {valor_producto}")
    return lista_envios.append({"nombre_cliente": nombre_cliente, "sector": sector, "valor": valor_producto, "estado": "Pendiente"})

def calcular_tarifa(sector):
    if sector == "hospicio":
        return "La tarifa a Hospicio será de 3.000"
    elif sector == "iquique":
        return "La tarifa a Iquique es 1500"
    else:
        return "La tarifa es de 2000"
    
def finalizar_entrega(lista_envios, indice):
    paquete_encontrado = lista_envios[indice]
    return paquete_encontrado["estado"] == "Entregado"