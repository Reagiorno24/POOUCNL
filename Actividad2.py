#Esta es la clase Padre, la cual de aqui heredara a sus clases hijos Alumnos y Maestros, pididendo datos de una persona
class Persona ():
     def __init__(self, nombre,Apellido1, Apellido2, FechadeN, CURP ):
         self.nombre = nombre
         self.Apellido1 = Apellido1
         self.Apellido2 = Apellido2
         self.FechadeN = FechadeN
         self.CURP = CURP
#Esta es la clase Alumno, la cual aqui exclusivamente guardara los datos de un alumno para que se inscriba!         
class Alumno(Persona) :
    def __init__(self, nombre, Apellido1, Apellido2, FechadeN, CURP, UsuarioA, MatriculaA):
        super().__init__(nombre, Apellido1, Apellido2, FechadeN, CURP)
        self.UsuarioA = UsuarioA
        self.MatriculaA = MatriculaA
         #utilizo un metodos para cuando termine el resistro , lanze un mensaje con los datos registrados
    def mostrarDatos(self):
        print("\n--- DATOS DEL ALUMNO ---")
        print("Nombre: ", self.nombre)
        print("Appelido Parterno: ", self.Apellido1)
        print("Apellido: ", self.Apellido2)
        print("Fecha de Nacimiento :", self.FechadeN)
        print("Usuario: ", self.UsuarioA)
        print("Matricula: ", self.MatriculaA)
    #Ademas de que el registro ah sido completado
    def registroA(self):
        print("¡Felcidades! \t Alumno Registrado! \n")

#Esta es la clase Profesor, la cual aqui guardara los datos del maestro para que se inscriba!
class Maestro(Persona):
    def __init__(self, nombre, Apellido1, Apellido2, FechadeN, CURP, MatriculaP,UsuarioP ):
        super().__init__(nombre, Apellido1, Apellido2, FechadeN, CURP)
        self.UsuarioP = UsuarioP
        self.MatriculaP = MatriculaP
        #utilizo un metodos para cuando termine el resistro , lanze un mensaje con los datos registrados
    def mostrarDatos(self):
        print("\n--- DATOS DEL Profesor ---")
        print("Nombre:", self.nombre)
        print("Edad:", self.Apellido1)
        print("Edad:", self.Apellido2)
        print("Matrícula:", self.FechadeN)
        print("Carrera:", self.UsuarioP)
        print("Edad:", self.MatriculaP)
        #Ademas de que el registro ah sido completado
    def registroP(self):
        print("¡Felcidades! \t Profesor Registrado! \n")
        
#El programa main consiste en que le pediremos al usuario que registre los datos dependiendo de quien es el que lo este registrando, si el alumno o el profesor        
def main () :
   
    tipo = input("Selecciona (Alumno/Profesor): ")
    #decido utilizar un if-else para que el usuario diga que es lo que va registrar, si un alumno o un profesor
    if tipo.lower() == "alumno" :
    #le pido los datos al alumno
        nombrea = input("Ingresa tu Nombre: ")
        apellido1a = input("Ingresa tu Apellido Parterno: ")
        apellido2a = input("Ingresa tu Apellido Materno: ")
        fechaNa = int(input("ngresa tu fecha de Nacimiento: "))
        curpa = input("Ingresa tu CURP")
        matricula = input("Ingresa tu Matricula: ")
        Usuario = input("Ingresa tu Usuario: ")
        
        
    #aqui se van guardando los datos de acuerdo a como los va pidiendo    
        resgistroalum = Alumno(nombrea, apellido1a,apellido2a, fechaNa, curpa, matricula, Usuario)
        
        resgistroalum.mostrarDatos()
        resgistroalum.registroA()
    
    #Estos son los datos del profesor
    elif tipo.lower() == "profesor" :
        nombreP = input("Ingresa tu Nombre: ")
        apellido1P = input("Ingresa tu Apellido Parterno: ")
        apellido2P = input("Ingresa tu Apellido Materno: ")
        fechaNP = int(input("ngresa tu fecha de Nacimiento: "))
        curpP = input("Ingresa tu CURP")
        matriculaP = input("Ingresa tu Matricula: ")
        UsuarioP = input("Ingresa tu Usuario: ")
        
        
        
        resgistroProfe = Maestro(nombreP, apellido1P,apellido2P, fechaNP, curpP, matriculaP, UsuarioP)
        
        resgistroProfe.mostrarDatos()
        resgistroProfe.registroP()
    #En dado caso que el usuario no escriba alguna de las datos, el programa le comenta que tiene un error
    else:
        print("Opción incorrecta")
main()