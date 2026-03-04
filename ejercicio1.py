# ejercicio1.py
# Ejercicio de Abstracción de Pacientes
# Autor: Maria Jose Garcia Parra

class Paciente:
    def __init__(self, nombre, cedula, genero, servicio):
        # Inicializamos con los datos (constructor directo)
        self.__nombre = nombre
        self.__id = cedula
        self.__sexo = genero
        self.__area = servicio

    # Getters
    def obtener_nombre(self):
        return self.__nombre

    def obtener_id(self):
        return self.__id

    def obtener_sexo(self):
        return self.__sexo

    def obtener_area(self):
        return self.__area


class ControlPacientes:
    def __init__(self):
        # Usamos un nombre de lista diferente
        self.__registro = []

    def buscar_paciente(self, documento):
        """Busca y retorna el objeto si la cédula coincide."""
        for p in self.__registro:
            if p.obtener_id() == documento:
                return p
        return None

    def añadir_paciente(self, nuevo_p):
        """Valida que no esté repetido antes de guardar."""
        existe = self.buscar_paciente(nuevo_p.obtener_id())
       
        if existe is None:
            self.__registro.append(nuevo_p)
            return True
        return False

    def contar_total(self):
        return len(self.__registro)


# Funciones para el programa

def capturar_numero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print(">> Error: Ingrese un número válido.")

def capturar_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor != "":
            return valor
        print(">> Error: No se permiten campos vacíos.")


def menu_principal():
    controlador = ControlPacientes()

    while True:
        print("\n--- GESTIÓN DE PACIENTES HOSPITALARIOS ---")
        print("1. Registrar ingreso")
        print("2. Consultar por cédula")
        print("3. Ver reporte de cantidad")
        print("4. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            print("\n[NUEVO REGISTRO]")
            n = capturar_texto("Nombre: ")
            c = capturar_numero("Cédula: ")
            g = capturar_texto("Género: ")
            s = capturar_texto("Servicio/Área: ")

            # Creamos el objeto pasando los datos al constructor
            obj_paciente = Paciente(n, c, g, s)
           
            if controlador.añadir_paciente(obj_paciente):
                print(">> Registrado con éxito.")
            else:
                print(">> Error: Esa cédula ya existe en el sistema.")

        elif opcion == "2":
            ced_buscar = capturar_numero("Ingrese la cédula a buscar: ")
            p_encontrado = controlador.buscar_paciente(ced_buscar)

            if p_encontrado:
                print("\n--- Información del Paciente ---")
                print("Nombre:  ", p_encontrado.obtener_nombre())
                print("Cédula:  ", p_encontrado.obtener_id())
                print("Género:  ", p_encontrado.obtener_sexo())
                print("Servicio:", p_encontrado.obtener_area())
            else:
                print(">> No se encontró ningún registro.")

        elif opcion == "3":
            total = controlador.contar_total()
            print(f">> Actualmente hay {total} pacientes registrados.")

        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print(">> Opción inválida.")

if __name__ == "__main__":
    menu_principal()