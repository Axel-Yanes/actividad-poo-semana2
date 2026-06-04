# Clase Libro

class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def mostrar_informacion(self):
        print("Título:", self.titulo)
        print("Autor:", self.autor)
        print("Páginas:", self.paginas)

    def leer(self):
        print("Estás leyendo el libro:", self.titulo)


# Creación de objetos
libro1 = Libro("Dune", "Frank Herbert", 784)
libro2 = Libro("El pianista", "Władysław Szpilman", 221)

# Uso de los métodos
print("LIBRO 1")
libro1.mostrar_informacion()
libro1.leer()

print("\nLIBRO 2")
libro2.mostrar_informacion()
libro2.leer()