class Libro:
    def __init__(self, titulo: str, autor: str, paginas: int):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.prestado = False

    def prestar(self) -> None:
        if not self.prestado:
            self.prestado = True
            print(f'"{self.titulo}" ha sido prestado.')
        else:
            print(f'"{self.titulo}" ya no está disponible.')

    def resumen(self) -> str:
        estado = "Prestado" if self.prestado else "Disponible"
        return f"{self.titulo} - {self.autor} ({self.paginas} págs.) [{estado}]"


if __name__ == "__main__":
    libro_1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro_2 = Libro("Clean Code", "Robert C. Martin", 464)

    libro_1.prestar()
    print(libro_1.resumen())
    print(libro_2.resumen())
    