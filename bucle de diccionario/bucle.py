txtword="supercalifragilisticoespialidoso"
def bucle(solucion):
    print(solucion)
    with open ("alfabeto.txt","r")as file:
            for palabra in file:
                palabra = palabra.strip()
                if txtword.startswith((solucion + palabra)):
                    bucle(solucion+palabra)
bucle("")

        
            

