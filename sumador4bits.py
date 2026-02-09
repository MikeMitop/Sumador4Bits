import sys


def gate_AND(a, b):
    """
    AND: Salida 1 solo si ambas entradas son 1.
    """
    if a == 1 and b == 1:
        return 1
    return 0

def gate_OR(a, b):
    """
    OR: Salida 1 si al menos una entrada es 1.
    """
    if a == 1 or b == 1:
        return 1
    return 0

def gate_NOT(a):
    """
    NOT: Invierte el valor de entrada (0->1, 1->0).
    """
    if a == 1:
        return 0
    return 1


def gate_XOR(a, b):
    """
    A ⊕ B = (¬A · B) + (A · ¬B)
    """
    not_a = gate_NOT(a)
    not_b = gate_NOT(b)
    
    term1 = gate_AND(not_a, b)  # (¬A · B)
    term2 = gate_AND(a, not_b)  # (A · ¬B)
    
    return gate_OR(term1, term2)


def half_adder(a, b):
    """
    Suma dos bits sin acarreo de entrada.
    Salidas: Suma (S), Acarreo (C)
    Ecuaciones: S = A ⊕ B, C = A · B
    """
    s = gate_XOR(a, b)
    c = gate_AND(a, b)
    return s, c


def full_adder(cin, a, b):
    """
    Suma tres bits: A, B y Acarreo de entrada (Cin).
    Implementado con dos Medios Sumadores y una OR,
    cumpliendo:
        S = A ⊕ B ⊕ Cin
        Cout = (A · B) + (Cin · (A ⊕ B))
    """
    # Primer medio sumador: A + B
    s1, c1 = half_adder(a, b)      # s1 = A ⊕ B, c1 = A · B

    # Segundo medio sumador: (A ⊕ B) + Cin
    s_final, c2 = half_adder(s1, cin)  # c2 = Cin · (A ⊕ B)

    # Acarreo final: OR de los acarreos intermedios
    c_final = gate_OR(c1, c2)
    
    return s_final, c_final



def sumador_restador_4bits(A_bits, B_bits, modo):
   
    A = list(reversed(A_bits))
    B = list(reversed(B_bits))
    
    resultado = []
    
    carry = modo 
    
    operation_name = "RESTA" if modo == 1 else "SUMA"
    print(f"\n--- INICIANDO {operation_name} ---")
    print(f"Entrada A (MSB->LSB): {A_bits}")
    print(f"Entrada B (MSB->LSB): {B_bits}")
    
    # Ripple Carry: procesamos bit a bit
    for i in range(4):
        bit_a = A[i]
        bit_b_in = B[i]
        
        # XOR controlado:
        # modo = 1 -> B ⊕ 1 = ¬B (invertimos B para complemento a 1)
        # modo = 0 -> B ⊕ 0 = B (no se altera)
        bit_b_proc = gate_XOR(bit_b_in, modo)

        cin = carry
        sum_bit, cout = full_adder(cin, bit_a, bit_b_proc)
        
        resultado.append(sum_bit)

        print(f"Etapa Bit {i} (LSB={0}): A={bit_a}, B_proc={bit_b_proc}, Cin={cin} --> S={sum_bit}, Cout={cout}")
        
        # El acarreo de salida alimenta la siguiente etapa
        carry = cout

    resultado_msb_first = list(reversed(resultado))
    return resultado_msb_first, carry


if __name__ == "__main__":
   
    num_A = [0, 1, 0, 1]  # MSB->LSB
    num_B = [0, 0, 1, 1]  # MSB->LSB
    

    res_suma, cout_suma = sumador_restador_4bits(num_A, num_B, 0)
    print(f"Resultado SUMA  (A + B): {res_suma} (Cout final: {cout_suma})")
    
    res_resta, cout_resta = sumador_restador_4bits(num_A, num_B, 1)
    print(f"Resultado RESTA (A - B): {res_resta} (Cout final: {cout_resta})")
