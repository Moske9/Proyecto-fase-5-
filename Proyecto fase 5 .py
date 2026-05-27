# ============================================================
# AUDITORÍA DE INVENTARIO - Sistema de Reabastecimiento
# ============================================================

# Matriz de inventario: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["ART-001", "Papel Bond A4",        15,  50],
    ["ART-002", "Tóner Impresora",       3,  10],
    ["ART-003", "Bolígrafos Azules",    80,  30],
    ["ART-004", "Carpetas Archivadoras", 5,  20],
    ["ART-005", "Grapadora",            12,   5],
    ["ART-006", "Resaltadores",          2,  15],
    ["ART-007", "Cinta Adhesiva",       25,  25],
]

# ============================================================
# MÓDULO: Calcular cantidad a pedir
# ============================================================
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    - Si stock_actual < stock_minimo → pedir la diferencia
    - Si stock_actual >= stock_minimo → pedir cero (no se necesita)
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# ============================================================
# LÓGICA PRINCIPAL: Auditar inventario y generar pedidos
# ============================================================
def auditar_inventario(inventario):
    print("=" * 60)
    print("       AUDITORÍA DE INVENTARIO - LISTA DE PEDIDOS")
    print("=" * 60)
    print(f"{'Código':<10} {'Nombre':<25} {'Stock':>6} {'Mínimo':>7} {'Pedir':>7}")
    print("-" * 60)

    pedidos = []

    for articulo in inventario:
        codigo      = articulo[0]
        nombre      = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        estado = "⚠ PEDIR" if cantidad_pedir > 0 else "✓ OK"
        print(f"{codigo:<10} {nombre:<25} {stock_actual:>6} {stock_minimo:>7} {cantidad_pedir:>7}  {estado}")

        if cantidad_pedir > 0:
            pedidos.append((nombre, cantidad_pedir))

    print("=" * 60)

    # Resumen de pedidos
    print("\n📦 RESUMEN DE PEDIDOS A REALIZAR:")
    print("-" * 40)

    if pedidos:
        for nombre, cantidad in pedidos:
            print(f"  → {nombre}: {cantidad} unidades")
    else:
        print("  ✓ No se requieren pedidos. Inventario suficiente.")

    print("-" * 40)
    print(f"  Total de artículos a reponer: {len(pedidos)}")
    print("=" * 60)

# ============================================================
# EJECUCIÓN
# ============================================================
auditar_inventario(inventario)