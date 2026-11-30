Biblioteca=[]
print("-----Bienvenido a la Biblioteca-----")
print("------MÉNU------")
op=0
while op!=5:
    print("1. REGISTRAR")
    print("2. VER")
    print("3. BUSQUEDA")
    print("4. MODIFICAR REGISTRO")
    print("5. SALIR")
    op=int(input("Ingresa una opcion"))
    if (op==1):
        print("-----REGISTRAR-----")
        cantidad =int(input("¿Cuántos Libros deseas registrar? "))
        # REGISTRAR LIBROS
        for i in range(cantidad):
            print("Libro", i + 1)
            Libro= {
            "Título": input("Ingresa el Título: "),
            "Autor": input("Ingresa el Autor: "),
            "Categoria": input("Ingresa la Categoria: "),
            "Cantidad": int(input("Ingresa la Cantidad en Stock")),
            "Prestamos": int(input("Ingresa el Prestamo: "))
            }
            Biblioteca.append(Libro)
            print("Se a Registrando")
        #MOSTRAR LIBROS
    elif(op==2):
        print("-----VER-----")
        print("LISTA DE LIBROS")
        for Libro in Biblioteca:
         print("Título:", Libro.get("Título"))
         print("Autor:", Libro.get("Autor"))
         print("Categoria:", Libro.get("Categoria"))
         print("Cantidad:", Libro.get("Cantidad"))
         print("Prestamos:", Libro.get("Prestamos"))
    elif(op==3):
       print("-----BUSCAR-----")
       print("Los Libros Registrados son:")
       for Libro in Biblioteca:
            print("Título:", Libro.get("Título"))
       LibrosBuscar=input("¿Qué Libro Deseas Buscar?: ")
       for Libro in Biblioteca:
            if Libro.get("Título")==LibrosBuscar:
                Encontrado=True
                print("Libro Encontrado")
                print("Aparece",LibrosBuscar)
            else:
               Encontrado==False
       
    elif (op==4):
        print("-----MODIFICAR REGISTRO-----")
        Modificar=input("¿Qué Libro Deceas Modificar?:")

        Encontrado=False

        for libro in Biblioteca:
            if libro["Título"]==Modificar:
             Nuevo=input("Escribe el Nuevo Título")
             Libro["Título"]=Nuevo
             Encontrar=True
             print("Libro Modificado Correctamente")
             if Encontrado==False:
                print("No se Encontro Libro")
                
        Eliminar=input("¿Qué Libro Deceas Eliminar")
        if Biblioteca.remove(Eliminar):
           print("Se a Eliminado el Libro")
        else:
           print("No se Borro Ningun Libro")
    elif (op==5):
       print("Saliendo")
