#_______________________________________funciones_______________________________________________________________________________________

import time

personal = []

def inicio():
    print("Bienvenido a Hambuerguesas IT")
    encargado = input("Ingrese su nombre Encargad@: ")
    personal.append(encargado)
    #guarda los inicios de turno
    hora = time.ctime()
    with open("registros1.txt", "a") as registros:
        registros.write(f"IN {hora} Encargad@ {str(encargado)}\n")
    
    print(f"¡Bienvenid@ {str(encargado)}!\n", "Recuerda, siempre hay que recibir al ciente con una sonriza :)")
    
    menu_principal()
    

#____________________________________________________________________________________________________________________________

def salida(encSaliendo, hora):
    with open("registros1.txt", "a") as registros:
        registros.write(f"OUT {hora} Encargad@ {str(encSaliendo)}\n")
    print(f"Encargad@ {str(encSaliendo)}, turno cerrado correctamente ¡Hasta luego!. Ahora debe ingresar el nuevo encargad@.")
    personal.pop()
    inicio()

#_____________________________________________________________________________________________________________________________

def apagado(encSaliendo, hora):
    
    with open("registros1.txt", "a") as registros:
        registros.write(f"OUT {hora} Encargad@ {str(encSaliendo)}\n")
    print(f"Encargad@ {str(encSaliendo)}, turno cerrado correctamente ¡Hasta luego!")
    personal.pop()
    


#______________________________________________________________________________________________________________________________
def pedidos():  
    
    nombre_cliente = input("Ingrese nombre del cliente: ")
    combo_s = int(input("Ingrese cantidad Combo  S: "))
    combo_d = int(input("Ingrese cantidad Combo  D: "))
    combo_t = int(input("Ingrese cantidad Combo  T: "))
    combo_flurby = int(input("Ingrese cantidad Combo Flurby: "))
    
    total = combo_s * 5 + combo_d * 6 + combo_t * 7 + combo_flurby * 2
    print(f"La/el cliente {nombre_cliente}, debe abonar " + f"${total}")
    
    time.sleep(2)
    ingreso = int(input("Indique cuanto dinero ingresa: "))
    vuelto = ingreso - total
    
    # Guardar en archivo sin sobrescribir los pedidos anteriores
    hora = time.ctime()
    with open("ventas.txt", "a") as ventas:
        ventas.write(f"{nombre_cliente}, {hora}, CS = {combo_s}, CD = {combo_d}, CT = {combo_t}, CFl = {combo_flurby}, Total ${total}, Abona ${ingreso}, Vuelto ${vuelto}\n")
    
    print(f"Total a pagar ${total}\n" + f"Abona con ${ingreso}\n"+ f"Vuelto ${vuelto}")
    if vuelto < 0:
        print(f"La/el cliente {nombre_cliente}, debe " + f"${abs(vuelto)}")
    
    
    menu_principal()


#___________________________________________cosas________________________________________________________________________________________________

def menu_principal():
    time.sleep(2)
    print("Menú pincipal")
    print("1 - Ingreso nuevo pedido\n","2 - Cambio de turno\n","3 - Apagar sistema")
    accionEnc = int(input("Ingrese alguna opcion en numeros: "))
    if accionEnc == 1:
        time.sleep(1)
        print("Menú:\n","Combo Simple (Hamburguesa simple + Bebida + Fritas) costo 5 usd\n", "Combo Doble (Hamburguesa doble + Bebida + Fritas) costo 6 usd\n","Combo Triple (Hamburguesa Triple + Bebida + Fritas) costo 7 usd\n", "Postre:\n", "McFlurby (Helado de dulce de leche) costo 2 usd")
        pedidos()
    elif accionEnc == 2:
        print("Funcion de cambio de turno")   
        hora = time.ctime()
        salida(personal, hora)
    elif accionEnc == 3:
        print("Funcion/accion de apagado del sistema")
        hora = time.ctime()
        apagado(personal, hora)



inicio()




