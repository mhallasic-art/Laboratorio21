def copiar_texto(origen, destino):
    with open(origen, "r") as o, open(destino, "w") as d:
        d.write(o.read())

def copiar_binario(origen, destino):
    with open(origen, "rb") as o, open(destino, "wb") as d:
        d.write(o.read())