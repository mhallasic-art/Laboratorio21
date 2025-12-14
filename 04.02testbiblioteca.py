from biblioteca import *

b = Biblioteca()

b.agregar_libro(Libro("1984", "Orwell", 1949))
b.agregar_libro(Libro("It", "King", 1986))
b.agregar_libro(Libro("Dracula", "Stoker", 1897))

b.agregar_libro(LibroDigital("Python", "Guido", 2020, "PDF", 5))
b.agregar_libro(LibroDigital("IA", "Turing", 2021, "EPUB", 3))

b.listar_libros()
b.prestar_libro("1984")
b.prestar_libro("1984")
b.prestar_libro("Python")
b.buscar_por_autor("King")