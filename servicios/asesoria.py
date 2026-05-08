from modelos.servicio import Servicio

class AsesoriaEspecializada(Servicio):

    def __init__(self, nombre, precio_base, experto):

        super().__init__(nombre, precio_base)
        self.experto = experto

    def calcular_costo(self, horas=1):

        return self.precio_base * horas

    def descripcion(self):
        return f"Asesoría realizada por {self.experto}"