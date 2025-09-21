"""
Programa: CalculoDescuentoPython.py
Descripción: Calcula el descuento de una compra usando una función con
parámetro obligatorio (monto) y un parámetro opcional (porcentaje, 10% por defecto).
Incluye dos llamadas de ejemplo (como pide la tarea) y un modo interactivo opcional.
"""

def calcular_descuento(monto, porcentaje=10):
    """Calcula el valor del descuento dado un monto y un porcentaje.
    
    Parámetros:
        monto (float): total de la compra (debe ser >= 0)
        porcentaje (float): porcentaje de descuento (por defecto 10)
        
    Retorna:
        float: valor del descuento
    """
    if monto < 0:
        raise ValueError("El monto no puede ser negativo.")
    if porcentaje < 0:
        raise ValueError("El porcentaje no puede ser negativo.")
    descuento = monto * (porcentaje / 100)
    return descuento


def mostrar_resultados(monto, porcentaje=None):
    """Imprime en pantalla el monto, el descuento y el total a pagar."""
    if porcentaje is None:
        # Usa el valor por defecto de 10%
        descuento = calcular_descuento(monto)
        porcentaje_mostrado = 10
    else:
        descuento = calcular_descuento(monto, porcentaje)
        porcentaje_mostrado = porcentaje
    
    total_pagar = monto - descuento
    print("Monto de la compra:", monto)
    print(f"Descuento aplicado ({porcentaje_mostrado}%):", round(descuento, 2))
    print("Monto final a pagar:", round(total_pagar, 2))


if __name__ == "__main__":
    print("=== Ejecución de ejemplo (dos llamadas requeridas por la tarea) ===\n")
    
    # Llamada 1: usando solo el monto (porcentaje por defecto = 10%)
    monto1 = 100
    print("Llamada 1 (monto=", monto1, ", porcentaje=10% por defecto)")
    mostrar_resultados(monto1)
    
    print("\n---\n")
    
    # Llamada 2: usando monto y porcentaje específico
    monto2 = 200
    porcentaje2 = 20
    print("Llamada 2 (monto=", monto2, f", porcentaje={porcentaje2}% especificado)")
    mostrar_resultados(monto2, porcentaje2)
    
    print("\n=== Modo interactivo opcional ===")
    print("Puedes probar con tus propios valores. Si no deseas, presiona Enter para salir.")
    
    try:
        entrada_monto = input("Ingresa un monto (o Enter para salir): ").strip()
        if entrada_monto != "":
            monto_usuario = float(entrada_monto)
            entrada_porcentaje = input("Ingresa un porcentaje de descuento (o Enter para usar 10%): ").strip()
            if entrada_porcentaje == "":
                mostrar_resultados(monto_usuario)
            else:
                porcentaje_usuario = float(entrada_porcentaje)
                mostrar_resultados(monto_usuario, porcentaje_usuario)
        else:
            print("Saliendo del modo interactivo.")
    except ValueError as e:
        print("Error:", e)
