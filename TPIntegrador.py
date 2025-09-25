import time

registros = []

def registrar_evento(usuario, tipo):
    ahora = time.ctime()  # fecha y hora estilo: 'Sat Oct 23 10:18:18 2021'
    registros.append(f"{usuario} , {ahora} , {tipo}")

registrar_evento(input("Nombre del usuario: "), input("entrada o salida?: "))

for r in registros:
    print(r)