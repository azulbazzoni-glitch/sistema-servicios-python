import random, os, os.path, pickle
#Una empresa de vigilancia y seguridad privada requiere un programa que le permita gestionar los datos de los servicios
#que ofrece. De cada Servicio se tiene su código (un entero), su nombre (una cadena), la descripción general del mismo
#(una cadena con un texto terminado en punto y con palabras separadas por un blanco (por ejemplo: “Vigilancia
#integral en barrios cerrados.”), el importe a facturar por ese servicio (un valor de tipo float), un número entre 0 y 14
#que indica el tipo de servicio (por ejemplo: 0: vigilancia en calles de barrio abierto, 1: vigilancia perimetral en barrios
#cerrados, etc.), y otro número, pero entre 0 y 9 para indicar el nivel de riesgo que implica ese servicio (por ejemplo: 0:
#bajo riesgo, 1: riesgo leve, 2: riesgo moderado, etc.).

class Servicio:
    def __init__(self,cod,nom,desc,imp,tipo,ries):
        self.codigo = cod
        self.nombre = nom
        self.descripcion = desc
        self.importe = imp
        self.tipo = tipo
        self.riesgo = ries

def validar(mensaje):
    n = int(input(mensaje))
    while n < 0:
        n = int(input("ingrese un valor valido: "))
    return n

#1. Generar un arreglo de registros que contenga los datos de todos los servicios. Puede generarlo cargando los datos
#en forma manual o generando los datos en forma aleatoria. El arreglo debe permanecer ordenado por el nombre
#de los servicios en todo momento durante la carga. Debe considerar que esta opción puede ser invocada varias
#veces a lo largo del programa, y que en cada ejecución pueden agregarse tantos registros como desee el operador,
#sin eliminar los datos que ya estaban cargados. Será considerada la eficiencia de la estrategia de carga y los
#algoritmos que aplique.

def add_in_order(vector, registro):
    n = len(vector)
    pos = n
    izq,der = 0,n-1
    while izq <= der:
        c = (der + izq) // 2
        if vector[c].nombre == registro.nombre:
            pos = c
            break
        if vector[c].nombre > registro.nombre:
            der = c - 1
        else:
            izq = c + 1
    if izq > der :
        pos = izq
    vector[pos:pos] = [registro]

def write():
    v = []
    n = validar("Ingrese la cantidad de registros a crear: ")
    letras = "abcdefghijklmnñopqrstuvwxyz"
    palabras = "Vigilancia integral en barrios cerrados.", "Vigilancia en local comercial", "Seguridad en evento privado","resguardo de bienes muebles", "vigilancia en calles de barrio abierto"
    for i in range (n):
        cod = random.randint(0,10000)
        nom = random.choice(letras)+random.choice(letras)+random.choice(letras)+random.choice(letras)+random.choice(letras)
        desc =random.choice(palabras)
        imp =round(random.random()*100000000,2)
        tipo = random.randint(0,14)
        ries = random.randint(0,9)
        registro = Servicio(cod,nom,desc,imp,tipo,ries)
        add_in_order(v,registro)

    return v

#Mostrar el arreglo generado en el punto anterior, a razón de un registro por línea en la consola de salida. Al final
#del listado muestre el importe promedio de todos los registros mostrados.
def display(registro):
    r = " "
    r += "{:<20}".format("Codigo: "+str(registro.codigo)+" |")
    r += "{:<20}".format("Nombre: "+registro.nombre+" |")
    r += "{:<60}".format("Descripcion: "+registro.descripcion+" |")
    r += "{:<20}".format("Importe"+str(registro.importe)+" |")
    r += "{:<20}".format("Tipo: "+str(registro.tipo)+" |")
    r += "{:<20}".format("Riesgo"+str(registro.riesgo))
    return r

def op2(v):
    if  len(v) == 0:
        print("Arreglo no creado! - Crear primero")
        return
    for registro in v:
        print(display(registro))

#Recorra el arreglo que generó en el punto 1, y genere a partir de él un archivo binario de registros, con los datos
#de todos los servicios de ese arreglo en los que el nivel de riego sea mayor a 3.
def op3(v,nom_arch):
    if  len(v) == 0:
        print("Arreglo no creado! - Crear primero")
        return
    m = open(nom_arch,"wb")
    for registro in v:
        if registro.riesgo > 3:
            pickle.dump(registro,m)
    print("Archivo creado con exito! ")
    m.close()

#Muestre el archivo creado en el punto anterior, y al final del listado agregue una línea adicional indicando la
#cantidad de registros que se mostraron.
def op4(nom_arch):
    if not os.path.exists(nom_arch):
        print("Archivo no creado aun!")
        return
    m = open(nom_arch,"rb")
    t = os.path.getsize(nom_arch)
    contador = 0
    while m.tell() < t:
        registro = pickle.load(m)
        print(display(registro))
        contador += 1
    print("El arreglo posee ",contador," registros")


#5. Determine si existe en el arreglo creado en el punto 1 un servicio cuyo código coincida con el valor cod que se
#carga por teclado. Si existe, muestre sus datos completos, detenga la búsqueda y retorne la cadena contenida en el
#campo descripción de su historial profesional. Si no existe, informe con un mensaje y retorne la cadena “No
#existe.”.
def op5(v):
    if  len(v) == 0:
        print("Arreglo no creado! - Crear primero")
        return
    cod = validar("Ingrese el codigo que desee buscar: ")
    for registro in v:
        if registro.codigo == cod:
            print(display(registro))
            cadena = registro.descripcion
            return cadena
    print("No existe el codigo buscado!")

#6. A partir del arreglo creado en el punto 1, determine cuántos servicios hay para cada una de las posibles
#combinaciones entre tipo de servicio y y niveles de riesgo (un total de 15 filas * 10 columnas = 150 contadores). Genere todos los
#contadores posibles, pero muestre solo los resultados que sean diferentes de cero y que correspondan a los tipos
#de servicios mayores al número x que se carga por teclado.
def op6(v):
    if  len(v) == 0:
        print("Arreglo no creado! - Crear primero")
        return
    matriz = [[0]*10 for i in range(15)]
    for registro in v:
        for f in range(15):
            for c in range(10):
                if registro.tipo ==f and registro.riesgo ==c:
                    matriz[f][c] += 1

    for f in range(15):
        for c in range(10):
             if matriz[f][c] != 0:
                 print("Hay ",matriz[f][c],"de tipo ",f," y ademas de riego tipo ",c)


  #7. Tome la cadena retornada en el punto 5 (si existía el registro buscado), y determine cuántas palabras de esa
#cadena tenían un número impar de caractres, y además tenían dos o más veces la combinación "pe". Como se dijo,
#la cadena debe terminar con un punto y las palabras deben separarse entre ellas con un (y solo un) espacio en
#blanco. La cadena debe ser procesada caracter a caracter, a razón de uno por cada vuelta del ciclo que itere sobre
#ella.
def op7(cad):
    if cad == None:
        print("cadena no existente ejecute el punto 5!")
        return
    ban_p = False
    hay_pe = 0
    caracteres = 0
    buscado = 0
    for car in cad:
        if car == "p" or car == "P" :
            ban_p = True
        if car == "e" or car == "E" and ban_p == True:
            hay_pe += 1
            ban_p = False
        if car == " " or car == ".":
            if hay_pe >=2 and (caracteres % 2) == 0:
                buscado += 1
            caracteres,ban_p,hay_pe = 0,False,0
            continue
        caracteres +=1
    print("En la cadena cargada hay ",buscado," palabras con la silaba pe repetida 2 o + veces y con cantidad par de caracteres")
