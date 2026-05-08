from modelos.servicio import Servicio

class ReservaSala(Servicio):

    def __init__(self, nombre, precio_base, capacidad):

        super().__init__(nombre, precio_base)
        self.capacidad = capacidad

    def calcular_costo(self, horas=1, descuento=0):

        total = self.precio_base * horas
        total -= total * descuento

        return total

    def descripcion(self):
        return f"Sala para {self.capacidad} personas"