import proyecto

def test():
    v = []
    n_arch = "servivios.dat"
    op = 0
    cadena = None
    while op != 8:
        print("_"*80 , "\nMENU DE OPCIONES\n","_"*80)
        print("1). Generar arreglo de registros ")
        print("2). Mostrar el arreglo")
        print("3). Archivo con servicios con nivel de riego sea mayor a 3 ")
        print("4). Mostrar archivo anterior")
        print("5). Buscar servicio por codigo")
        print("6). Generar planilla por tipo de servicio y y niveles de riesgo")
        print("7). Analisis de cadena del punto 5")
        print("8).Presione 8 para salir! \n")
        op = proyecto.validar("Ingrese la opcion que desea ejecutar")
        print("_"*80)
        if op == 1:
            v = proyecto.write()
        if op == 2:
            proyecto.op2(v)
        if op == 3:
            proyecto.op3(v,n_arch)
        if op == 4:
            proyecto.op4(n_arch)
        if op == 5:
            cadena = proyecto.op5(v)
        if op == 6:
            proyecto.op6(v)
        if op == 7:
            proyecto.op7(cadena)
    print("Gracias por utilizar el programa! :)")



if __name__ == "__main__":
    test()
