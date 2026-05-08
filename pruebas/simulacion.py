from modelos.cliente import Cliente
from modelos.reserva import Reserva
from servicios.sala import ReservaSala
from servicios.equipos import AlquilerEquipo
from servicios.asesoria import AsesoriaEspecializada
from utilidades.logger import registrar_log

def ejecutar_pruebas():

    print("\n===== INICIANDO SIMULACIÓN =====\n")

    operaciones = []

    try:

        cliente1 = Cliente(
            "Juan Perez",
            "123",
            "juan@gmail.com"
        )

        operaciones.append(cliente1)

        print(cliente1.mostrar_info())

    except Exception as e:

        registrar_log(str(e))

    try:

        cliente2 = Cliente(
            "",
            "456",
            "correo_invalido"
        )

        operaciones.append(cliente2)

    except Exception as e:

        registrar_log(str(e))
        print("Error controlado:", e)

    try:

        sala = ReservaSala(
            "Sala VIP",
            100,
            20
        )

        equipo = AlquilerEquipo(
            "Laptop Gamer",
            80,
            "Computador"
        )

        asesoria = AsesoriaEspecializada(
            "Asesoría IA",
            200,
            "Carlos Ruiz"
        )

        print(sala.descripcion())
        print(equipo.descripcion())
        print(asesoria.descripcion())

    except Exception as e:

        registrar_log(str(e))

    try:

        reserva1 = Reserva(cliente1, sala, 3)

        costo = reserva1.procesar()

        print(
            "Reserva exitosa:",
            reserva1.mostrar_reserva()
        )

        print("Costo:", costo)

    except Exception as e:

        registrar_log(str(e))

    try:

        reserva2 = Reserva(cliente1, equipo, -5)

        reserva2.procesar()

    except Exception as e:

        registrar_log(str(e))
        print("Error controlado:", e)

    try:

        x = 10 / 0

    except ZeroDivisionError as e:

        registrar_log(str(e))
        print("Error matemático controlado")

    else:

        print("Operación correcta")

    finally:

        print("Bloque finally ejecutado")

    print("\n===== FIN DE LA SIMULACIÓN =====")