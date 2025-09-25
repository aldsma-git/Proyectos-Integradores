import time

def pedidos():  
    
    nombre_cliente = input("Ingrese nombre del cliente: ")
    combo_s = int(input("Ingrese cantidad Combo  S: "))
    combo_d = int(input("Ingrese cantidad Combo  D: "))
    combo_t = int(input("Ingrese cantidad Combo  T: "))
    combo_flurby = int(input("Ingrese cantidad Combo Flurby: "))
    
    total = combo_s * 5 + combo_d * 6 + combo_t * 7 + combo_flurby * 2
    print(f"La/el cliente {nombre_cliente}, debe abonar " + f"${total}")
    
    time.sleep(4)
    ingreso = int(input("Indique cuanto dinero ingresa: "))
    vuelto = ingreso - total
    hora = time.ctime()
    
    # Guardar en archivo sin sobrescribir los pedidos anteriores
    with open("ventas.txt", "a") as registro:
        registro.write(f"{nombre_cliente}, {hora}, CS = {combo_s}, CD = {combo_d}, CT = {combo_t}, CFl = {combo_flurby}, Total ${total}, Abona ${ingreso}, Vuelto ${vuelto}\n")
    
    print(f"Total a pagar ${total}\n" + f"Abona con ${ingreso}\n"+ f"Vuelto ${vuelto}")
    if vuelto < 0:
        print(f"La/el cliente {nombre_cliente}, debe " + f"${abs(vuelto)}")


pedidos()


