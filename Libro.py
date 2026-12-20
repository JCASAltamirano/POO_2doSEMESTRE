# Programa sencillo de POO - Semana 2
# Ejemplo: clase Libro para representar libros en una biblioteca

class Libro:
    def __init__(self, titulo, autor, paginas):
        # Atributos del libro
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True

    def mostrar_info(self):
        if self.disponible:
            estado = "Disponible"
        else:
            estado = "Prestado"

        print("Titulo:", self.titulo)
        print("Autor:", self.autor)
        print("Paginas:", self.paginas)
        print("Estado:", estado)
        print("--------------------------")

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print("Se presto el libro:", self.titulo)
        else:
            print("El libro", self.titulo, "ya esta prestado.")

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print("Se devolvio el libro:", self.titulo)
        else:
            print("El libro", self.titulo, "ya estaba disponible.")


# Creacion de dos objetos a partir de la clase Libro
libro1 = Libro("Cien años de soledad", "Gabriel Garcia Marquez", 471)
libro2 = Libro("El principito", "Antoine de Saint-Exupery", 96)

# Probando los metodos de cada objeto
print("=== Informacion inicial ===")
libro1.mostrar_info()
libro2.mostrar_info()

print("=== Acciones con los libros ===")
libro1.prestar()
libro1.prestar()  # Intentar prestarlo otra vez
libro2.prestar()
print()

print("=== Despues de prestar ===")
libro1.mostrar_info()
libro2.mostrar_info()

libro1.devolver()
print()

print("=== Estado final de libro1 ===")
libro1.mostrar_info()