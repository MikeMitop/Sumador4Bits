# Taller:  Sumador de 4 bits

## 1. Descripción del proyecto
Implementación de un sumador y restador de 4 bits para números binarios,
utilizando exclusivamente compuertas lógicas AND, OR y NOT.


## 2. Compuertas lógicas básicas

### 2.1 AND (Multiplicación)

| Entrada A | Entrada B | Salida (A · B) | Descripción lógica |
|----------|----------|---------------|-------------------|
| 0        | 0        | 0             | Ambas entradas en nivel bajo |
| 0        | 1        | 0             | Solo la entrada B en nivel alto |
| 1        | 0        | 0             | Solo la entrada A en nivel alto |
| 1        | 1        | 1             | Ambas entradas en nivel alto |



Explicación: La compuerta AND produce una salida en nivel alto únicamente cuando
todas sus entradas se encuentran en nivel alto. En cualquier otro caso,
la salida permanece en nivel bajo.

### 2.2 OR (Suma Lógica)

| Entrada A | Entrada B | Salida (A + B) | Descripción lógica |
|----------|----------|---------------|-------------------|
| 0        | 0        | 0             | Ambas entradas en nivel bajo |
| 0        | 1        | 1             | Solo la entrada B en nivel alto |
| 1        | 0        | 1             | Solo la entrada A en nivel alto |
| 1        | 1        | 1             | Ambas entradas en nivel alto |


Explicación: La compuerta OR produce una salida en nivel alto cuando al menos una
de sus entradas se encuentra en nivel alto. Solo cuando ambas entradas
están en nivel bajo, la salida es baja.


### 2.3 NOT (Negación Lógica)

| Entrada A | Salida (A̅) |
|----------|-------------|
| 0        | 1           |
| 1        | 0           |


Explicación: La compuerta NOT realiza la operación de negación lógica,
invirtiendo el valor de la entrada. Cuando la entrada se encuentra
en nivel alto (1), la salida es nivel bajo (0), y viceversa.



Con estas tres primitivas, tenemos un conjunto funcionalmente completo. Cualquier función lógica posible, por compleja que sea, puede expresarse como una combinación de AND, OR y NOT.

## 3.  Compuerta Lógica XOR:

La compuerta XOR se utiliza para obtener el bit de suma en una operación binaria, ya que su salida es igual a 1 únicamente cuando las entradas son diferentes. Esto permite representar correctamente la suma de dos bits sin considerar el acarreo.

0 ⊕ 0 = 0  (Entradas iguales → salida 0)

0 ⊕ 1 = 1  (Entradas diferentes → salida 1)

1 ⊕ 0 = 1  (Entradas diferentes → salida 1)

1 ⊕ 1 = 0  (Entradas iguales → salida 0; el acarreo se maneja por separado)

## Derivación algebraica de la compuerta XOR

Partiendo de la tabla de verdad deseada para la compuerta XOR:

| A | B | Salida (Y) |
|---|---|------------|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Se obtiene la expresión lógica mediante la Suma de Productos,
tomando únicamente los casos en los que la salida es igual a 1:



- A = 0, B = 1 → ¬A · B  
- A = 1, B = 0 → A · ¬B  

Por lo tanto, la expresión lógica de la compuerta XOR es:

A ⊕ B = (¬A · B) + (A · ¬B)


### Compuertas requeridas
- Dos compuertas NOT (para obtener ¬A y ¬B).
- Dos compuertas AND (para los productos lógicos).
- Una compuerta OR (para la suma lógica final).


## 4. Medio Sumador (Half Adder):

Un medio sumador es un circuito combinacional que permite sumar dos bits
binarios sin considerar un acarreo de entrada.

Las salidas del medio sumador se definen como:

**Bit de suma (S):**  
  S = A ⊕ B

**Bit de acarreo (C):**  
  C = A · B


### Tabla de la Verdad:

| A | B | S (Suma) | C (Acarreo) |
|---|---|----------|-------------|
| 0 | 0 | 0        | 0           |
| 0 | 1 | 1        | 0           |
| 1 | 0 | 1        | 0           |
| 1 | 1 | 0        | 1           |


## 5. Sumador Completo (Full Adder)

Un sumador completo permite sumar tres bits:
dos bits de entrada y un bit de acarreo de entrada (Cin).

Se implementa utilizando dos medios sumadores y una compuerta OR.

Las ecuaciones del sumador completo son:

- S = A ⊕ B ⊕ Cin
- Cout = (A · B) + (Cin · (A ⊕ B))


| Cin | A | B | S (Suma) | Cout (Acarreo) |
|-----|---|---|----------|---------------|
| 0   | 0 | 0 | 0        | 0             |
| 0   | 0 | 1 | 1        | 0             |
| 0   | 1 | 0 | 1        | 0             |
| 0   | 1 | 1 | 0        | 1             |
| 1   | 0 | 0 | 1        | 0             |
| 1   | 0 | 1 | 0        | 1             |
| 1   | 1 | 0 | 0        | 1             |
| 1   | 1 | 1 | 1        | 1             |


Explicación: El sumador completo permite sumar tres bits simultáneamente. 
El bit de suma (S) representa el resultado menos significativo,
mientras que el bit de acarreo (Cout) indica si la suma excede
la capacidad de un solo bit.

## 6. Sumador de 4 Bits: 

Un sumador de 4 bits permite sumar dos números binarios de 4 bits utilizando
la conexión en cascada de cuatro sumadores completos.
El acarreo de salida de cada sumador completo se conecta al acarreo de entrada
del siguiente bit de mayor peso.

## Estructura del sumador de 4 bits

Se utilizan 4 sumadores completos.

El acarreo inicial (Cin) del bit menos significativo (LSB) se fija en 0.

Cada etapa calcula:

Un bit de suma.

Un acarreo que se propaga a la siguiente etapa.

### Funcionamiento por bits

El sumador de 4 bits opera de forma secuencial desde el bit menos significativo
(LSB) hasta el bit más significativo (MSB), propagando el acarreo entre etapas.

- Bit 0 (LSB):  
  A0 + B0 + Cin (0) → S0, C1

- Bit 1:  
  A1 + B1 + C1 → S1, C2

- Bit 2:  
  A2 + B2 + C2 → S2, C3

- Bit 3 (MSB):  
  A3 + B3 + C3 → S3, Cout

### Ecuaciones utilizadas

Cada etapa del sumador de 4 bits corresponde a un sumador completo,
cuyas ecuaciones son:

- S = A ⊕ B ⊕ Cin
- Cout = (A · B) + (Cin · (A ⊕ B))


### Ejemplo de operación

A = 0101  
B = 0011  

Resultado:  
S = 1000  
Cout = 0


## 7. Sustractor de 4 bits:

La resta binaria se implementa utilizando el método del complemento a dos.
Este método permite realizar la operación de resta empleando el mismo
sumador de 4 bits previamente diseñado.

Para calcular A − B, se realizan los siguientes pasos:

1. Se obtiene el complemento a uno de B mediante la compuerta NOT.
2. Se suma una unidad (1) al resultado para obtener el complemento a dos.
3. Se suma A con el complemento a dos de B utilizando el sumador de 4 bits.

El resultado corresponde a la diferencia A − B, mientras que el acarreo
final puede utilizarse para identificar el signo del resultado.

### Ejemplo de operación

A = 0101  
B = 0011  

Complemento a dos de B:
- NOT B = 1100
- +1     = 1101

Suma:
0101 + 1101 = 0010

Resultado: 0010


# Código en Python.

## Código Fuente:

```python
def gate_AND(a, b):
    if a == 1 and b == 1:
        return 1
    return 0

def gate_OR(a, b):
    if a == 1 or b == 1:
        return 1
    return 0

def gate_NOT(a):
    if a == 1:
        return 0
    return 1

def gate_XOR(a, b):
    not_a = gate_NOT(a)
    not_b = gate_NOT(b)
    
    term1 = gate_AND(not_a, b)
    term2 = gate_AND(a, not_b)
    
    return gate_OR(term1, term2)

def half_adder(a, b):
    s = gate_XOR(a, b)
    c = gate_AND(a, b)
    return s, c

def full_adder(cin, a, b):
    s1, c1 = half_adder(a, b)
    s_final, c2 = half_adder(s1, cin)
    c_final = gate_OR(c1, c2)
    return s_final, c_final

def sumador_restador_4bits(A_bits, B_bits, modo):
    A = list(reversed(A_bits))
    B = list(reversed(B_bits))
    
    resultado = []
    carry = modo 
    
    for i in range(4):
        bit_a = A[i]
        bit_b_in = B[i]
        
        bit_b_proc = gate_XOR(bit_b_in, modo)

        cin = carry
        sum_bit, cout = full_adder(cin, bit_a, bit_b_proc)
        
        resultado.append(sum_bit)
        carry = cout

    resultado_msb_first = list(reversed(resultado))
    return resultado_msb_first, carry

if __name__ == "__main__":
    num_A = [0, 1, 0, 1]
    num_B = [0, 0, 1, 1]
    
    res_suma, cout_suma = sumador_restador_4bits(num_A, num_B, 0)
    print(f"Resultado SUMA  (A + B): {res_suma} (Cout final: {cout_suma})")
    
    res_resta, cout_resta = sumador_restador_4bits(num_A, num_B, 1)
    print(f"Resultado RESTA (A - B): {res_resta} (Cout final: {cout_resta})")
```

## Ejemplo de Ejecución:

### Resta:

```python

--- INICIANDO RESTA ---
Entrada A (MSB->LSB): [0, 1, 0, 1]
Entrada B (MSB->LSB): [0, 0, 1, 1]
Etapa Bit 0 (LSB=0): A=1, B_proc=0, Cin=1 --> S=0, Cout=1
Etapa Bit 1 (LSB=0): A=0, B_proc=0, Cin=1 --> S=1, Cout=0
Etapa Bit 2 (LSB=0): A=1, B_proc=1, Cin=0 --> S=0, Cout=1
Etapa Bit 3 (LSB=0): A=0, B_proc=1, Cin=1 --> S=0, Cout=1
Resultado RESTA (A - B): [0, 0, 1, 0] (Cout final: 1)
```

### Suma:


```python


--- INICIANDO SUMA ---
Entrada A (MSB->LSB): [0, 1, 0, 1]
Entrada B (MSB->LSB): [0, 0, 1, 1]
Etapa Bit 0 (LSB=0): A=1, B_proc=1, Cin=0 --> S=0, Cout=1
Etapa Bit 1 (LSB=0): A=0, B_proc=1, Cin=1 --> S=0, Cout=1
Etapa Bit 2 (LSB=0): A=1, B_proc=0, Cin=1 --> S=0, Cout=1
Etapa Bit 3 (LSB=0): A=0, B_proc=0, Cin=1 --> S=1, Cout=0
Resultado SUMA  (A + B): [1, 0, 0, 0] (Cout final: 0)
``` 



## Pasos de Ejecución:


**1. Asegúrese de tener Python 3 instalado.**

   ```bash
   python --version
```

**2. Ingrese a la ruta del proyecto**

```bash
cd ruta/al/proyecto
```

**3. Ejecute el archivo de pruebas:**

```bash
python test.py
```


### Estructura del proyecto

```text
.
├── README.md  <- Documentación del Taller
├── sumador4bits.py <- Archivo con la implementación
└── test.py <- Archivo con las pruebas para el usuario

```

## Conclusiones

1. Se implementó correctamente un sumador y sustractor de 4 bits utilizando únicamente compuertas lógicas AND, OR y NOT, cumpliendo con las restricciones planteadas y validando los principios de la lógica digital.

2. El diseño modular basado en medio sumador y sumador completo permitió construir el sistema de forma ordenada y reutilizable, facilitando la comprensión y el mantenimiento del código.

3. Las pruebas realizadas confirmaron el correcto funcionamiento del sistema en operaciones de suma y resta, incluyendo casos de desbordamiento y detección de errores, garantizando la confiabilidad de la implementación.

## Autor:

Miguel Ángel Celis López

