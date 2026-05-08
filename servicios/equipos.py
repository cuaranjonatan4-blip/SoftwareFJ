from modelos.servicio import Servicio

class AlquilerEquipo(Servicio):

    def __init__(self, nombre, precio_base, tipo):

        super().__init__(nombre, precio_base)
        self.tipo = tipo

    def calcular_costo(self, dias=1, impuesto=0):

        total = self.precio_base * dias
        total += total * impuesto

        return total

    def descripcion(self):
        return f"Equipo tipo {self.tipo}"