# Máquina Virtual Basada en Pila - PEC2

## Descripción del Proyecto

Este proyecto implementa una **máquina virtual basada en pila** con su correspondiente **ensamblador** y **sistema de visualización**. El programa está diseñado para ser el backend de un compilador de lenguaje de alto nivel.

## Arquitectura del Sistema

### 1. Máquina Virtual (`maquina_virtual.py`)

**Componentes principales:**
- **Pila principal**: Almacena operandos y resultados de operaciones
- **Registros auxiliares**: Permiten almacenamiento temporal de variables
- **Puntero de instrucción (IP)**: Controla el flujo de ejecución
- **Sistema de trazas**: Registra cada paso de la ejecución

**Características:**
- Ejecución paso a paso con visualización en tiempo real
- Generación automática de trazas HTML
- Manejo de errores y validación de instrucciones
- Soporte para números y cadenas de texto

### 2. Conjunto de Instrucciones

#### Operaciones Aritméticas
- `APILAR <valor>`: Apila un número en la pila
- `SUMAR`: Suma los dos valores superiores de la pila
- `RESTAR`: Resta los dos valores superiores de la pila
- `MULTIPLICAR`: Multiplica los dos valores superiores de la pila
- `DIVIDIR`: Divide los dos valores superiores de la pila

#### Gestión de Registros
- `STORE <registro>`: Almacena el valor superior de la pila en un registro
- `LOAD <registro>`: Carga el valor de un registro en la pila

#### Operaciones con Texto
- `PUSH_SYM <símbolo>`: Apila un símbolo/texto en la pila
- `CONCAT <n>`: Concatena n elementos de la pila
- `PRINT_SEQ <n>`: Imprime n elementos como secuencia

#### Control y E/S
- `IMPRIMIR`: Imprime y elimina el valor superior de la pila
- `HALT`: Detiene la ejecución del programa

## Estructura de Archivos

```
PEC2/
├── maquina_virtual.py          # Implementación de la máquina virtual
├── programa_suma.asm           # Ejemplo: suma de dos números
├── programa_resta.asm          # Ejemplo: resta de dos números
├── programa_multiplicacion.asm # Ejemplo: multiplicación
├── programa_division.asm       # Ejemplo: división
├── programa_registros.asm      # Ejemplo: uso de registros
├── programa_combinado.asm      # Ejemplo: operaciones complejas
├── coloFrase.asm               # Ejemplo: manejo de texto
├── traza_*.html                # Archivos de visualización generados
└── README.md                   # Este documento
```

## Ejemplos de Programas

### 1. Suma Simple (`programa_suma.asm`)
```assembly
APILAR 50
APILAR 30
SUMAR
IMPRIMIR
HALT
```
**Resultado**: 80.0

### 2. Uso de Registros (`programa_registros.asm`)
```assembly
APILAR 100
STORE r1       
APILAR 50
STORE r2       
LOAD r1        
LOAD r2        
SUMAR
STORE r3       
LOAD r3
IMPRIMIR
HALT
```
**Resultado**: 150.0

### 3. Manejo de Texto (`coloFrase.asm`)
```assembly
PUSH_SYM Yo
PUSH_SYM estudia
PUSH_SYM en
PUSH_SYM la
PUSH_SYM casa
PRINT_SEQ 5
HALT
```
**Resultado**: "Yo estudia en la casa"

### 4. Operaciones Complejas (`programa_combinado.asm`)
```assembly
APILAR 5
APILAR 10
SUMAR          ; 15
STORE r1

APILAR 2
APILAR 3
MULTIPLICAR    ; 6
STORE r2

LOAD r1        ; 15
LOAD r2        ; 6
RESTAR         ; 9
IMPRIMIR
HALT
```
**Resultado**: 9.0

## Ejecución y Uso

### Ejecutar un programa:
```bash
python3 maquina_virtual.py <archivo.asm>
```

### Ejemplo:
```bash
python3 maquina_virtual.py programa_suma.asm
```

### Salida del programa:
1. **Consola**: Muestra paso a paso la evolución de la pila y registros
2. **Archivo HTML**: Genera `traza_<programa>.html` con visualización gráfica

## Visualización

### Salida en Consola
```
-------------------------------
IP = 0 | INSTR = APILAR 50
PILA:
REGISTROS: {}

-------------------------------
IP = 1 | INSTR = APILAR 30
PILA:
  [0] 50.0
REGISTROS: {}

-------------------------------
IP = 2 | INSTR = SUMAR 
PILA:
  [1] 30.0
  [0] 50.0
REGISTROS: {}
```

### Archivo HTML
Genera una página web estilizada que muestra:
- Estado de la pila en cada paso
- Contenido de los registros
- Instrucción ejecutada e IP actual
- Evolución visual paso a paso

## Características Técnicas

### Ventajas del Diseño:
- **Extensibilidad**: Fácil añadir nuevas instrucciones
- **Modularidad**: Separación clara entre VM y parser
- **Depuración**: Visualización completa del estado
- **Robustez**: Manejo de errores y validación

### Tipos de Datos Soportados:
- Números (enteros y decimales)
- Cadenas de texto
- Símbolos

### Capacidades:
- Operaciones aritméticas básicas
- Gestión de variables (registros)
- Manipulación de texto
- Control de flujo básico

## Relación con Proyecto Anterior

Esta máquina virtual está diseñada para ser el **target de compilación** de un lenguaje de alto nivel. Las instrucciones disponibles permiten:

- Traducir expresiones aritméticas
- Manejar variables y asignaciones
- Procesar cadenas de texto
- Implementar estructuras de control (con extensiones futuras)

## Posibles Extensiones

### Instrucciones Adicionales:
- `JMP <etiqueta>`: Salto incondicional
- `JEQ <etiqueta>`: Salto si igual
- `JNE <etiqueta>`: Salto si no igual
- `CMP`: Comparación de valores

### Características Avanzadas:
- Soporte para etiquetas
- Arrays y estructuras de datos
- Llamadas a funciones
- Gestión de memoria dinámica

## Conclusión

Este proyecto implementa exitosamente:
✅ **Máquina virtual basada en pila**
✅ **Ensamblador completo y funcional**
✅ **Sistema de visualización dual (consola + HTML)**
✅ **Preparación para integración con compilador de alto nivel**
