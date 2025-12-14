class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Libro '{self.titulo}' prestado")
        else:
            print(f"Libro '{self.titulo}' no disponible")

    def devolver(self):
        self.disponible = True

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanoMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanoMB = tamanoMB

    def prestar(self):
        print(f"Libro digital '{self.titulo}' siempre disponible")

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def listar_libros(self):
        for l in self.libros:
            estado = "Disponible" if l.disponible else "Prestado"
            print(f"{l.titulo} - {l.autor} ({estado})")

    def buscar_por_autor(self, autor):
        for l in self.libros:
            if l.autor.lower() == autor.lower():
                print(l.titulo)

    def prestar_libro(self, titulo):
        for l in self.libros:
            if l.titulo.lower() == titulo.lower():
                l.prestar()
                return
        print("Libro no encontrado")