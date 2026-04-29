from logica_envios import crear_envio
from logica_envios import calcular_tarifa
from logica_envios import finalizar_entrega

envios = []

while True:
    print()
    print("-"*15, " MENU DE ENVIOS ", "-"*15)
    print("1. Crear envio")
    print("2. Calcular tarifa")
    print("3. Pedidos por enviar")
    print("4. Finalizar entrega")
    print("5. Salir")
    opcion = input("Inserta una opcion: ")
    
    match opcion:
        case "1": #lista_envios, nombre_cliente, sector, valor_producto
            nombre = input("Cual es el nombre de la persona a recibir?: ").capitalize()
            sector = input("A que sector va? (hospicio, iquique, otro): ").lower()
            valor = int(input("Cual es el valor del producto?: "))
            crear_envio(envios, nombre, sector, valor)
        case "2":
            if not envios:
                print("No tienes envios creados.")
            else:
                posicion = int(input("Indicame la posicion de tu envio: "))
                envio_encontrado = envios[posicion]
                calcular_tarifa(envio_encontrado["sector"])
        case "3": 
            if not envios:
                print("No tienes envios creados.")
            else:
                print("-"*15, " LISTA DE PEDIDOS ", "-"*15)
                for i in range(len(envios)):
                    print(f"{i}. Cliente: {envios[i]['nombre_cliente']} | Sector: {envios[i]['sector']} | Valor: {envios[i]['valor']} | Estado: {envios[i]['estado']}")
        case "4":
            if not envios:
                print("No tienes envios creados.")
            else:
                numero = int(input("Ingresa el numero del pedido a finalizar: "))
                envio_encontrado = envios[numero]
                finalizar_entrega(envios, numero)
                print("Tu pedido ha sido entregado correctamente!")
        case "5":
            print("Saliendo...")
            break