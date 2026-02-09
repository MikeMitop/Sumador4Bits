

from sumador4bits import sumador_restador_4bits


def bits_to_str(bits):
   
    return "".join(str(b) for b in bits)



def probar_caso(nombre, A_bits, B_bits, modo, esperado_bits, comentario=""):
   
   
    operacion = "SUMA" if modo == 0 else "RESTA"

    print("\n========================================")
    print(f"PRUEBA: {nombre}  ({operacion})")
    print("----------------------------------------")
    print(f"Entrada A (MSB->LSB): {A_bits}  (bin: {bits_to_str(A_bits)})")
    print(f"Entrada B (MSB->LSB): {B_bits}  (bin: {bits_to_str(B_bits)})")
    print("========================================")

   
    resultado_bits, cout = sumador_restador_4bits(A_bits, B_bits, modo)

    print("\n--- PRUEBA ---")
    print(f"Resultado : {resultado_bits}  (bin: {bits_to_str(resultado_bits)}, Cout={cout})")
    print(f"Resultado esperado : {esperado_bits}  (bin: {bits_to_str(esperado_bits)})")

    if resultado_bits == esperado_bits:
        print(" PRUEBA EXITOSA")
    else:
        print("PRUEBA FALLIDA (Resultado Erroneo)")
    print("========================================\n")


#
if __name__ == "__main__":
   
    probar_caso(
        nombre="Suma básica 5 + 3",
        A_bits=[0, 1, 0, 1],        # 0101 (5)
        B_bits=[0, 0, 1, 1],        # 0011 (3)
        modo=0,                     # SUMA
        esperado_bits=[1, 0, 0, 0], # 1000 (8)
        
    )

    
    probar_caso(
        nombre="Suma con desbordamiento 15 + 1",
        A_bits=[1, 1, 1, 1],        # 1111 (15)
        B_bits=[0, 0, 0, 1],        # 0001 (1)
        modo=0,                     # SUMA
        esperado_bits=[0, 0, 0, 0], # 0000, pero con Cout=1
        
    )

   
    probar_caso(
        nombre="Resta 5 - 3 con resultado incorrecto",
        A_bits=[0, 1, 0, 1],        # 0101 (5)
        B_bits=[0, 0, 1, 1],        # 0011 (3)
        modo=1,                     # RESTA
        esperado_bits=[0, 1, 0, 0], # 0100 (4) -> a propósito incorrecto
    )
