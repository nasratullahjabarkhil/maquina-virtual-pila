# ESQUEMA DEL PROYECTO - Máquina Virtual Basada en Pila

## 📋 RESUMEN EJECUTIVO

**Proyecto:** Máquina Virtual con Ensamblador y Visualización  
**Lenguaje:** Python 3  
**Archivos:** 1 máquina virtual + 7 programas ejemplo + trazas HTML  

---

## 🏗️ ARQUITECTURA

```
┌─────────────────────────────────────────────────────────┐
│                 MÁQUINA VIRTUAL                         │
├─────────────────┬─────────────────┬─────────────────────┤
│     PILA        │    REGISTROS    │   CONTROL DE FLUJO  │
│   [valor_n]     │   r1: valor     │   IP = 0, 1, 2...   │
│   [valor_2]     │   r2: valor     │   instrucciones[]   │
│   [valor_1]     │   r3: valor     │                     │
└─────────────────┴─────────────────┴─────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────┐
│                  VISUALIZACIÓN                          │
├─────────────────┬───────────────────────────────────────┤
│   CONSOLA       │            HTML                       │
│ Estado paso     │  Página web con evolución             │
│ a paso          │  visual de pila y registros           │
└─────────────────┴───────────────────────────────────────┘
```

---

## 🔧 CONJUNTO DE INSTRUCCIONES

### 🧮 **ARITMÉTICAS**
| Instrucción   | Descripción    | Ejemplo     |
|---------------|----------------|-------------|
| `APILAR n`    | Apila número   | `APILAR 50` |
| `SUMAR`       | Suma 2 valores | `a + b`     |
| `RESTAR`      | Resta 2 valores| `a - b`     |
| `MULTIPLICAR` | Multiplica     | `a * b`     |
| `DIVIDIR`     | Divide         | `a / b`     |

### 💾 **REGISTROS**
| Instrucción | Descripción        | Ejemplo    |
|-------------|--------------------|------------|
| `STORE reg` | Guarda en registro | `STORE r1` |
| `LOAD reg`  | Carga de registro  | `LOAD r1`  |

### 📝 **TEXTO**
| Instrucción    | Descripción       | Ejemplo         |
|----------------|-------------------|-----------------|
| `PUSH_SYM txt` | Apila texto       | `PUSH_SYM Hola` |
| `CONCAT n`     | Une n elementos   | `CONCAT 3`      |
| `PRINT_SEQ n`  | Imprime secuencia | `PRINT_SEQ 5`   |

### 🎯 **CONTROL**
| Instrucción | Descripción       | Ejemplo    |
|-------------|-------------------|------------|
| `IMPRIMIR`  | Muestra resultado | `>>> 80.0` |
| `HALT`      | Detiene programa  | Fin        |

---

## 📁 ESTRUCTURA DE ARCHIVOS

```
PEC2/
├── 🐍 maquina_virtual.py       ← NÚCLEO DEL SISTEMA
├── 📄 programa_suma.asm        ← 50 + 30 = 80
├── 📄 programa_resta.asm       ← Resta básica
├── 📄 programa_multiplicacion.asm
├── 📄 programa_division.asm
├── 📄 programa_registros.asm   ← Uso de variables
├── 📄 programa_combinado.asm   ← Operaciones múltiples
├── 📄 coloFrase.asm           ← "Yo estudia en la casa"
├── 🌐 traza_*.html            ← Visualización web
└── 📖 README.md               ← Documentación completa
```

---

## 🎯 EJEMPLOS DE EJECUCIÓN

### **Ejemplo 1: Suma Simple**
```assembly
APILAR 50     │ Pila: [50]
APILAR 30     │ Pila: [30, 50]
SUMAR         │ Pila: [80]
IMPRIMIR      │ Salida: >>> 80.0
HALT          │ Fin
```

### **Ejemplo 2: Con Registros**
```assembly
APILAR 100    │ Pila: [100]
STORE r1      │ Pila: []            | r1=100
APILAR 50     │ Pila: [50]          | r1=100
STORE r2      │ Pila: []            | r1=100, r2=50
LOAD r1       │ Pila: [100]         | r1=100, r2=50
LOAD r2       │ Pila: [50, 100]     | r1=100, r2=50
SUMAR         │ Pila: [150]         | r1=100, r2=50
IMPRIMIR      │ Salida: >>>         150.0
```

### **Ejemplo 3: Texto**
```assembly
PUSH_SYM Yo      │ Pila:    [Yo]
PUSH_SYM estudia │ Pila:    [estudia, Yo]
PUSH_SYM en      │ Pila:    [en, estudia, Yo]
PUSH_SYM la      │ Pila:    [la, en, estudia, Yo]
PUSH_SYM casa    │ Pila:    [casa, la, en, estudia, Yo]
PRINT_SEQ 5      │ Salida:  >>> Yo estudia en la casa
```

---

## 🚀 USO DEL SISTEMA

### **Comando de Ejecución:**
```bash
python3 maquina_virtual.py <programa.asm>
```

### **Salidas Generadas:**
1. **Consola**: Estado paso a paso en tiempo real
2. **HTML**: Archivo `traza_<programa>.html` con visualización gráfica

---

## ✅ CUMPLIMIENTO DE REQUISITOS

| Requisito                           | Estado  | Implementación               |
|-------------------------------------|---------|------------------------------|
| **Máquina virtual basada en pila**  | ✅      | Pila + registros + control   |
| **Ensamblador ejecutable**          | ✅      | 11 instrucciones funcionales |
| **Visualización del proceso**       | ✅      | Consola + HTML estilizado    |
| **Relación con proyecto anterior**  | ✅      | Target para compilador       |

---

## 🔮 EXTENSIONES FUTURAS

- **Control de flujo**: `JMP`, `JEQ`, `JNE`
- **Etiquetas**: Saltos con nombres
- **Funciones**: `CALL`, `RET`
- **Arrays**: Estructuras de datos complejas

---