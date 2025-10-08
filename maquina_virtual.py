# Importa el módulo sys para acceder a argumentos de línea de comandos
import sys
# Importa el módulo html para escapar caracteres especiales en HTML
import html

# Define la clase principal MaquinaVirtual
class MaquinaVirtual:
    # Constructor de la clase
    def __init__(self):
        # Inicializa la pila vacía para almacenar valores
        self.pila = []
        # Inicializa el diccionario de registros vacío
        self.registros = {}
        # Inicializa el puntero de instrucción a 0
        self.ip = 0
        # Inicializa la lista de instrucciones vacía
        self.instrucciones = []
        # Inicializa la lista de trazas vacía
        self.traza = []
        # Guarda el nombre del archivo original
        self.nombre_archivo_original = None

    # Método para cargar un programa en la máquina virtual
    def cargar_programa(self, instrucciones):
        # Asigna las instrucciones recibidas a la máquina
        self.instrucciones = instrucciones

    # Método principal que ejecuta el programa
    def ejecutar(self):
        # Bucle principal de ejecución
        while self.ip < len(self.instrucciones):
            # Desempaqueta la instrucción actual y sus argumentos
            op, *arg = self.instrucciones[self.ip]
            # Obtiene el primer argumento si existe
            arg = arg[0] if arg else None
            # Guarda el estado actual en la traza
            self.guardar_estado(op, arg)
            # Muestra el estado actual
            self.mostrar_estado(op, arg)

            # Procesa la instrucción APILAR
            if op == "APILAR":
                # Añade un valor numérico o texto a la pila
                self.pila.append(float(arg) if str(arg).isdigit() else arg)
            # Procesa la instrucción SUMAR
            elif op == "SUMAR":
                # Extrae dos valores y suma
                b, a = self.pila.pop(), self.pila.pop()
                self.pila.append(a + b)
            # Procesa la instrucción RESTAR
            elif op == "RESTAR":
                # Extrae dos valores y resta
                b, a = self.pila.pop(), self.pila.pop()
                self.pila.append(a - b)
            # Procesa la instrucción MULTIPLICAR
            elif op == "MULTIPLICAR":
                # Extrae dos valores y multiplica
                b, a = self.pila.pop(), self.pila.pop()
                self.pila.append(a * b)
            # Procesa la instrucción DIVIDIR
            elif op == "DIVIDIR":
                # Extrae dos valores y divide
                b, a = self.pila.pop(), self.pila.pop()
                self.pila.append(a / b)
            # Procesa la instrucción IMPRIMIR
            elif op == "IMPRIMIR":
                # Imprime y elimina el valor superior de la pila
                print(">>>", self.pila.pop())
            # Procesa la instrucción PUSH_SYM
            elif op == "PUSH_SYM":
                # Añade un símbolo a la pila
                self.pila.append(arg)
            # Procesa la instrucción CONCAT
            elif op == "CONCAT":
                # Concatena n elementos de la pila
                n = int(arg)
                # Extrae n elementos de la pila
                elems = []
                for i in range(n):
                    elems.append(self.pila.pop())
                # Los invierte para mantener el orden original
                elems.reverse()
                # Convierte cada elemento a texto y los une con espacios
                resultado = ""
                for i, elem in enumerate(elems):
                    if i > 0:
                        resultado += " "
                    resultado += str(elem)
                self.pila.append(resultado)
            # Procesa la instrucción PRINT_SEQ
            elif op == "PRINT_SEQ":
                # Imprime n elementos como secuencia
                n = int(arg)
                # Extrae n elementos de la pila
                elems = []
                for i in range(n):
                    elems.append(self.pila.pop())
                # Los invierte para mantener el orden original
                elems.reverse()
                # Convierte cada elemento a texto y los une con espacios
                resultado = ""
                for i, elem in enumerate(elems):
                    if i > 0:
                        resultado += " "
                    resultado += str(elem)
                print(">>>", resultado)
            # Procesa la instrucción STORE
            elif op == "STORE":
                # Almacena un valor en un registro
                self.registros[arg] = self.pila.pop()
            # Procesa la instrucción LOAD
            elif op == "LOAD":
                # Carga un valor desde un registro
                self.pila.append(self.registros[arg])
            # Procesa la instrucción HALT
            elif op == "HALT":
                # Detiene la ejecución
                break
            # Maneja instrucciones desconocidas
            else:
                # Muestra error y detiene la ejecución
                print(f"❌ ERROR: instrucción desconocida '{op}'")
                break

            # Incrementa el puntero de instrucción
            self.ip += 1

        # Genera el archivo HTML con la traza
        self.exportar_html(self.nombre_archivo_original)

    # Método para mostrar el estado actual de la máquina
    def mostrar_estado(self, op, arg):
        # Imprime una línea separadora
        print("\n-------------------------------")
        # Muestra el puntero de instrucción y la instrucción actual
        print(f"IP = {self.ip} | INSTR = {op} {arg if arg else ''}")
        # Muestra el contenido de la pila
        print("PILA:")
        for i, val in enumerate(reversed(self.pila)):
            print(f"  [{len(self.pila)-1-i}] {val}")
        # Muestra el contenido de los registros
        print("REGISTROS:", self.registros)

    # Método para guardar el estado actual en la traza
    def guardar_estado(self, op, arg):
        # Añade el estado actual a la lista de trazas
        self.traza.append({
            "ip": self.ip,
            "op": op,
            "arg": arg,
            "pila": list(self.pila),
            "registros": dict(self.registros)
        })

    # Método para exportar la traza a HTML
    def exportar_html(self, nombre_archivo_original=None):
        # Inicializa la variable para las filas HTML
        filas = ""
        # Genera HTML para cada paso en la traza
        for paso in self.traza:
            # Genera HTML para la pila
            pila_html = ""
            for v in reversed(paso["pila"]):
                pila_html += f"<div class='cell'>{html.escape(str(v))}</div>"
            
            # Genera HTML para los registros
            regs_html = ""
            for k, v in paso["registros"].items():
                regs_html += f"<div><b>{k}</b>: {html.escape(str(v))}</div>"
            # Construye la fila HTML para este paso
            filas += f"""
            <div class='step'>
                <div class='meta'>IP={paso['ip']} | {paso['op']} {paso['arg'] or ''}</div>
                <div class='pila'>{pila_html or '[vacía]'}</div>
                <div class='regs'>{regs_html or '[sin registros]'}</div>
            </div>
            """

        # Construye el documento HTML completo
        html_code = f"""
        <html><head><meta charset="utf-8"><style>
        body{{font-family:Arial; background:grey;}}
        .step{{background:white; padding:10px; margin:10px; border-radius:8px;}}
        .cell{{display:inline-block; border:1px solid #ccc; padding:5px; margin:3px; border-radius:5px;}}
        .meta{{font-weight:bold; margin-bottom:5px;}}
        </style></head><body>
        <h1>Ejecución de la Máquina Virtual</h1>
        {filas}
        </body></html>
        """

        # Genera el nombre del archivo basado en el archivo original
        if nombre_archivo_original:
            # Extrae el nombre sin la extensión .asm
            nombre_base = nombre_archivo_original.replace(".asm", "").split("/")[-1]
            nombre_html = f"traza_{nombre_base}.html"
        else:
            nombre_html = "traza.html"
        
        # Guarda el HTML en un archivo
        with open(nombre_html, "w", encoding="utf-8") as f:
            f.write(html_code)
        # Confirma la generación del archivo
        print(f"\n✅ Archivo '{nombre_html}' generado con la evolución de la pila.")

# Función para leer archivo ASM
def leer_asm(nombre_archivo):
    # Abre y lee el archivo, ignorando comentarios y líneas vacías
    with open(nombre_archivo, "r", encoding="utf-8") as f:
        todas_las_lineas = f.readlines()
    
    # Filtra las líneas válidas
    lineas = []
    for linea in todas_las_lineas:
        linea = linea.strip()
        if linea and not linea.startswith("//"):
            lineas.append(linea)
    
    # Convierte las líneas en tuplas de instrucciones
    instrucciones = []
    for linea in lineas:
        partes = linea.split()
        instrucciones.append(tuple(partes))
    
    return instrucciones

# Punto de entrada principal del programa
if __name__ == "__main__":
    # Verifica que se proporcionó un archivo como argumento
    if len(sys.argv) < 2:
        print("Uso: python maquina_virtual.py archivo.asm")
        sys.exit(1)

    # Lee el programa, crea la máquina virtual y lo ejecuta
    programa = leer_asm(sys.argv[1])
    vm = MaquinaVirtual()
    vm.nombre_archivo_original = sys.argv[1]  # Guarda el nombre del archivo original
    vm.cargar_programa(programa)
    vm.ejecutar()
