# =============================================================================
#  SISTEMA DE CIFRADO CRIPTOGRÁFICO — UCB
#  Proyecto N2 | Matemática Discreta
# =============================================================================
#  Descripción:
#    Sistema de cifrado por sustitución que combina conversión binaria,
#    espejo de bits y aritmética modular para cifrar/descifrar mensajes.
#
# ---------------------------------------------------------------------------
ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ."
N = 64  # Módulo = tamaño del alfabeto (2^6, permite 6 bits exactos)


# ---------------------------------------------------------------------------
# FUNCIONES AUXILIARES DE CONVERSIÓN BINARIA
# ---------------------------------------------------------------------------

def a_binario(numero):
    """
    Convierte un número entero (0–63) a su representación binaria
    de longitud fija de 6 bits.

    Ejemplo: a_binario(7) → '000111'
    """
    resultado = ""
    for i in range(6):
        resultado = str(numero % 2) + resultado
        numero = numero // 2
    return resultado  # Siempre 6 caracteres: garantiza longitud fija


def espejo(bits):
    """
    Invierte (refleja) una cadena de bits.
    Añade difusión al proceso: bits significativos cambian de posición.

    Ejemplo: espejo('000111') → '111000'
    """
    return bits[::-1]  # Inversión directa de la cadena


def a_decimal(bits):
    """
    Convierte una cadena de 6 bits a su valor decimal equivalente.

    Ejemplo: a_decimal('111000') → 56
    """
    resultado = 0
    potencia  = 1
    for i in range(5, -1, -1):       # Recorre de bit menos significativo a mayor
        if bits[i] == "1":
            resultado = resultado + potencia
        potencia = potencia * 2
    return resultado


# ---------------------------------------------------------------------------
# FUNCIONES DE BÚSQUEDA EN EL ALFABETO
# ---------------------------------------------------------------------------

def buscar_posicion(simbolo):
    """
    Retorna el índice (posición) de un símbolo dentro del alfabeto.
    Retorna -1 si el símbolo no pertenece al alfabeto definido.
    """
    for i in range(len(ALFABETO)):
        if ALFABETO[i] == simbolo:
            return i
    return -1  # Símbolo no encontrado → se omite en el cifrado


# ---------------------------------------------------------------------------
# INVERSO MODULAR (necesario para descifrar)
# ---------------------------------------------------------------------------

def inverso_modular(a, n):
    """
    Calcula el inverso modular de 'a' respecto a 'n' usando fuerza bruta.
    El inverso a_inv cumple: (a * a_inv) mod n = 1.

    Solo existe si mcd(a, n) = 1 (es decir, 'a' es coprimo con n).
    Para n=64, esto significa que 'a' debe ser impar.

    Retorna el inverso, o -1 si no existe.
    """
    for i in range(1, n):
        if (a * i) % n == 1:
            return i
    return -1  # No existe inverso → la clave 'a' no es válida


def es_clave_valida(a, n):
    """
    Verifica si el valor 'a' es coprimo con 'n'.
    Una clave es válida para cifrado si y solo si mcd(a, n) = 1.
    Para n=64 (potencia de 2), 'a' es válida si y solo si es impar.
    """
    return inverso_modular(a, n) != -1


# ---------------------------------------------------------------------------
# FUNCIÓN DE CIFRADO PRINCIPAL
# ---------------------------------------------------------------------------

def cifrar(mensaje, a, b):
    """
    Cifra un mensaje usando la función afín parametrizada por clave (a, b):

        f_k(x_t) = (a * x_t + b) mod n

    Donde x_t es el valor decimal del espejo binario del índice x.

    Parámetros:
        mensaje : str  — texto a cifrar
        a       : int  — clave multiplicativa (debe ser coprimo con 64)
        b       : int  — clave aditiva (0 ≤ b < 64)

    Retorna el mensaje cifrado como cadena de texto.
    """
    print()
    print("=" * 65)
    print("                  PROCESO DE CIFRADO")
    print("  Clave: a={}, b={}, n={}".format(a, b, N))
    print("=" * 65)
    print("  Orig   x     Binario   Espejo    x_t   f(x_t)  Cifrado")
    print("-" * 65)

    mensaje_cifrado = ""

    for simbolo in mensaje:
        # Paso 1: Obtener índice del símbolo en el alfabeto
        x = buscar_posicion(simbolo)

        if x == -1:
            print("  '{}' no está en el alfabeto → se omite.".format(simbolo))
            continue

        # Paso 2: Convertir índice a binario de 6 bits
        bits = a_binario(x)

        # Paso 3: Aplicar espejo a los bits
        bits_espejo = espejo(bits)

        # Paso 4: Convertir bits espejo a decimal → x_t
        x_t = a_decimal(bits_espejo)

        # Paso 5: Aplicar función afín f_k(x_t) = (a*x_t + b) mod n
        fx = (a * x_t + b) % N

        # Paso 6: Obtener símbolo cifrado
        cifrado = ALFABETO[fx]
        mensaje_cifrado = mensaje_cifrado + cifrado

        # Mostrar tabla del proceso
        orig_print    = simbolo if simbolo != " " else "SPC"
        cifrado_print = cifrado if cifrado  != " " else "SPC"
        print("  {:<6} {:<6} {:<9} {:<9} {:<6} {:<8} {}".format(
            orig_print, x, bits, bits_espejo, x_t, fx, cifrado_print))

    print("-" * 65)
    print("  Resultado cifrado: {}".format(mensaje_cifrado))
    print("=" * 65)
    return mensaje_cifrado


# ---------------------------------------------------------------------------
# FUNCIÓN DE DESCIFRADO
# ---------------------------------------------------------------------------

def descifrar(mensaje, a, b):
    """
    Descifra un mensaje usando el inverso de la función afín:

        f_k⁻¹(y) = a_inv * (y - b) mod n

    Luego aplica el espejo de bits para recuperar el índice original x.

    Parámetros:
        mensaje : str  — texto cifrado a descifrar
        a       : int  — clave multiplicativa usada para cifrar
        b       : int  — clave aditiva usada para cifrar

    Retorna el mensaje original como cadena de texto.
    """
    a_inv = inverso_modular(a, N)

    if a_inv == -1:
        print("  Error: la clave a={} no tiene inverso modular. No se puede descifrar.".format(a))
        return ""

    print()
    print("=" * 65)
    print("                 PROCESO DE DESCIFRADO")
    print("  Clave: a={}, a_inv={}, b={}, n={}".format(a, a_inv, b, N))
    print("=" * 65)
    print("  Cifr   y     x_t   Binario   Espejo    x    Original")
    print("-" * 65)

    mensaje_original = ""

    for simbolo in mensaje:
        # Paso 1: Obtener índice del símbolo cifrado
        y = buscar_posicion(simbolo)

        if y == -1:
            print("  '{}' no está en el alfabeto → se omite.".format(simbolo))
            continue

        # Paso 2: Aplicar inverso de la función afín → recuperar x_t
        x_t = (a_inv * (y - b)) % N

        # Paso 3: Convertir x_t a binario de 6 bits
        bits = a_binario(x_t)

        # Paso 4: Aplicar espejo para recuperar binario original
        bits_espejo = espejo(bits)

        # Paso 5: Convertir bits espejo a decimal → índice original x
        x = a_decimal(bits_espejo)

        # Paso 6: Obtener símbolo original
        original = ALFABETO[x]
        mensaje_original = mensaje_original + original

        # Mostrar tabla del proceso
        cifr_print = simbolo if simbolo  != " " else "SPC"
        orig_print = original if original != " " else "SPC"
        print("  {:<6} {:<6} {:<6} {:<9} {:<9} {:<5} {}".format(
            cifr_print, y, x_t, bits, bits_espejo, x, orig_print))

    print("-" * 65)
    print("  Resultado descifrado: {}".format(mensaje_original))
    print("=" * 65)
    return mensaje_original


# ---------------------------------------------------------------------------
# RELACIÓN FUNCIONAL R_k = {(x, f_k(x)) | x ∈ alfabeto}
# ---------------------------------------------------------------------------

def relacion_funcional(a, b):
    """
    Muestra la relación funcional completa del cifrado como conjunto de pares:

        R_k = { (x, f_k(x)) }  para todo x en {0, 1, ..., 63}

    Esta relación es:
      - Total: todo elemento del dominio tiene imagen
      - Funcional: cada x tiene exactamente una imagen
      - Biyectiva: cuando mcd(a, n) = 1 (clave válida)

    Parámetros:
        a : int — clave multiplicativa
        b : int — clave aditiva
    """
    print()
    print("=" * 65)
    print("  RELACIÓN FUNCIONAL  R_k  con  f(x) = ({} * x_esp + {}) mod {}".format(a, b, N))
    print("=" * 65)

    pares = ""
    for x in range(N):
        bits = a_binario(x)
        x_t  = a_decimal(espejo(bits))
        fx   = (a * x_t + b) % N
        pares = pares + "({},{})".format(x, fx)
        if x < N - 1:
            pares = pares + ", "
        if (x + 1) % 6 == 0:          # 6 pares por línea para legibilidad
            print("  " + pares)
            pares = ""
    if pares != "":
        print("  " + pares)

    print()
    print("  Leyenda de índices:")
    print("    0–25  → A–Z  |  26–51 → a–z  |  52–61 → 0–9  |  62 → Esp  |  63 → .")
    print("=" * 65)


# ---------------------------------------------------------------------------
# CLAVES VÁLIDAS: φ(n) — Función de Euler
# ---------------------------------------------------------------------------

def mostrar_claves_validas():
    """
    Calcula y muestra todas las claves multiplicativas 'a' válidas para n=64.

    Una clave 'a' es válida si y solo si mcd(a, 64) = 1.
    Como 64 = 2^6, los coprimos con 64 son exactamente los números impares
    en el rango {1, 3, 5, ..., 63}.

    Cantidad total: φ(64) = 64 × (1 - 1/2) = 32 claves válidas.

    Para cada clave 'a' válida, b puede ser cualquier valor en {0, ..., 63},
    lo que da:   Total de claves (a, b) = 32 × 64 = 2048 combinaciones.
    """
    print()
    print("=" * 65)
    print("  CLAVES VÁLIDAS — Función de Euler φ(n)")
    print("=" * 65)
    print("  n = {} = 2^6  →  mcd(a, 64) = 1  ↔  'a' es impar".format(N))
    print()

    claves = []
    for a in range(1, N):
        if es_clave_valida(a, N):
            claves.append(a)

    print("  Claves multiplicativas válidas (a):")
    fila = "  "
    for i, c in enumerate(claves):
        fila = fila + "{:>3}".format(c)
        if (i + 1) % 16 == 0:
            print(fila)
            fila = "  "
    if fila.strip():
        print(fila)

    print()
    print("  Total de claves 'a' válidas : φ(64) = 32")
    print("  Valores posibles de 'b'     : 64  (0 ≤ b < 64)")
    print("  ─────────────────────────────────────────────")
    print("  Total de claves (a, b)      : 32 × 64 = 2048 combinaciones")
    print()
    print("  Justificación:")
    print("    φ(2^k) = 2^k - 2^(k-1) = 2^(k-1)")
    print("    φ(64) = φ(2^6) = 2^5 = 32")
    print("=" * 65)


# ---------------------------------------------------------------------------
# DIAGRAMA DE HASSE (en texto)
# ---------------------------------------------------------------------------

def diagrama_hasse():
    """
    Muestra un diagrama de Hasse de la relación de divisibilidad entre
    las potencias de 2 que estructuran el sistema de cifrado.

    Relación de orden: a ≤_D b  ↔  a divide a b  (divisibilidad)
    Conjunto base: divisores de n=64 que son potencias de 2:
        D = {1, 2, 4, 8, 16, 32, 64}

    Esta relación nace del sistema porque:
      - n=64=2^6 determina la longitud binaria (6 bits)
      - Las claves válidas son coprimas con 64 → su estructura depende
        de las potencias de 2 que dividen a n.

    El diagrama de Hasse elimina aristas redundantes (transitividad).
    """
    print()
    print("=" * 65)
    print("  DIAGRAMA DE HASSE — Divisores de n=64 (potencias de 2)")
    print("  Relación: a | b  (a divide a b)")
    print("=" * 65)
    print()
    print("         64          ← n (módulo del sistema)")
    print("          |")
    print("         32          ← φ(64) = 32 claves válidas")
    print("          |")
    print("         16          ← bloques de 4 bits (sub-bloque)")
    print("          |")
    print("          8          ← byte medio")
    print("          |")
    print("          4          ← par de bits")
    print("          |")
    print("          2          ← base binaria")
    print("          |")
    print("          1          ← elemento mínimo (unidad)")
    print()
    print("  Propiedades del orden parcial (D, |):")
    print("    • Reflexivo  : a | a  para todo a en D")
    print("    • Antisimétrico: si a|b y b|a → a = b")
    print("    • Transitivo : si a|b y b|c → a|c")
    print()
    print("  Conexión con el sistema de cifrado:")
    print("    64 = 2^6  → longitud binaria fija de 6 bits")
    print("    32 = φ(64) → cantidad de claves multiplicativas válidas")
    print("    1        → elemento mínimo (toda clave divide a n por ser impar)")
    print("=" * 65)


# ---------------------------------------------------------------------------
# SELECCIÓN INTERACTIVA DE CLAVE
# ---------------------------------------------------------------------------

def seleccionar_clave():
    """
    Permite al usuario ingresar una clave personalizada (a, b) o usar la
    clave por defecto del sistema (a=5, b=0).

    Valida que 'a' sea coprimo con 64 (clave multiplicativa válida)
    y que 'b' esté en el rango permitido.

    Retorna la tupla (a, b, a_inv).
    """
    print()
    print("  Clave actual por defecto: a=5, b=0")
    print("  (a debe ser impar y entre 1–63; b entre 0–63)")
    cambiar = input("  ¿Deseas cambiar la clave? (s/n): ").strip().lower()

    if cambiar != "s":
        a_inv = inverso_modular(5, N)
        print("  Usando clave por defecto: a=5, b=0, a_inv={}".format(a_inv))
        return 5, 0, a_inv

    # Ingresar 'a'
    while True:
        try:
            a = int(input("  Ingresa la clave multiplicativa a (1–63, debe ser impar): "))
            if not es_clave_valida(a, N):
                print("  Error: a={} no es coprimo con 64 (debe ser impar). Intenta de nuevo.".format(a))
            else:
                break
        except ValueError:
            print("  Error: ingresa un número entero válido.")

    # Ingresar 'b'
    while True:
        try:
            b = int(input("  Ingresa la clave aditiva b (0–63): "))
            if b < 0 or b >= N:
                print("  Error: b debe estar entre 0 y 63.")
            else:
                break
        except ValueError:
            print("  Error: ingresa un número entero válido.")

    a_inv = inverso_modular(a, N)
    print("  Clave establecida: a={}, b={}, a_inv={}".format(a, b, a_inv))
    return a, b, a_inv


# ---------------------------------------------------------------------------
# MENÚ PRINCIPAL
# ---------------------------------------------------------------------------

def menu():
    """Muestra el menú principal del sistema de cifrado."""
    print()
    print("*" * 65)
    print("*   CRIPTOGRAFÍA UCB  |  n=64, Cifrado Afín + Espejo Binario    *")
    print("*   Alfabeto: A–Z, a–z, 0–9, espacio y punto  (64 símbolos)     *")
    print("*" * 65)
    print()
    print("  1. Cifrar mensaje")
    print("  2. Descifrar mensaje")
    print("  3. Ver relación funcional R_k")
    print("  4. Ver claves válidas y conteo (φ(n))")
    print("  5. Ver diagrama de Hasse")
    print("  6. Cambiar clave (a, b)")
    print("  7. Salir")


# ---------------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------

# Clave inicial por defecto
clave_a     = 5
clave_b     = 0
clave_a_inv = inverso_modular(clave_a, N)  # a_inv = 13 para a=5, n=64

seguir = True

while seguir:
    menu()
    print("  Clave activa: a={}, b={}, a_inv={}".format(clave_a, clave_b, clave_a_inv))
    opcion = input("\n  Elige una opción (1–7): ").strip()

    if opcion == "1":
        # Cifrar un mensaje con la clave activa
        mensaje = input("  Escribe el mensaje a cifrar: ")
        cifrar(mensaje, clave_a, clave_b)

    elif opcion == "2":
        # Descifrar un mensaje con la clave activa
        mensaje = input("  Escribe el mensaje a descifrar: ")
        descifrar(mensaje, clave_a, clave_b)

    elif opcion == "3":
        # Mostrar todos los pares de la relación funcional
        relacion_funcional(clave_a, clave_b)

    elif opcion == "4":
        # Mostrar claves válidas y conteo mediante función de Euler
        mostrar_claves_validas()

    elif opcion == "5":
        # Mostrar diagrama de Hasse de los divisores de n
        diagrama_hasse()

    elif opcion == "6":
        # Cambiar la clave activa
        clave_a, clave_b, clave_a_inv = seleccionar_clave()

    elif opcion == "7":
        print("\n  Hasta luego.")
        seguir = False

    else:
        print("\n  Opción no válida. Elige entre 1 y 7.")

    if seguir:
        input("\n  Presiona Enter para continuar...")


# =============================================================================
# LISTA DE CONSULTAS RECOMENDADAS PARA REVISAR EL FUNCIONAMIENTO
# =============================================================================
#
# 1. Cifrar el mensaje "Hola" con la clave por defecto (a=5, b=0)
#    → Opción 1 → mensaje: Hola
#    → Verificar que cada letra sigue el flujo: índice → binario → espejo → f(x)
#
# 2. Descifrar el resultado de la consulta anterior
#    → Opción 2 → pegar el texto cifrado
#    → El resultado debe ser exactamente "Hola"
#
# 3. Ver la relación funcional completa con clave por defecto
#    → Opción 3
#    → Confirmar que los 64 pares (x, f(x)) están presentes y son únicos
#
# 4. Ver el conteo de claves válidas
#    → Opción 4
#    → Verificar que hay exactamente 32 valores de 'a' coprimos con 64
#    → Total esperado de combinaciones (a, b): 32 × 64 = 2048
#
# 5. Ver el diagrama de Hasse
#    → Opción 5
#    → Revisar la cadena 1 | 2 | 4 | 8 | 16 | 32 | 64 y sus propiedades
#
# 6. Cambiar la clave a a=3, b=7 y cifrar "UCB"
#    → Opción 6 → a=3, b=7
#    → Opción 1 → mensaje: UCB
#    → Luego opción 2 con misma clave → debe recuperar "UCB"
#
# 7. Intentar ingresar una clave inválida (a=2, par)
#    → Opción 6 → a=2
#    → El sistema debe rechazarla indicando que no es coprima con 64
#
# 8. Cifrar y descifrar un mensaje con espacio: "Hola Mundo"
#    → Opción 1 → mensaje: Hola Mundo
#    → Verificar que el espacio (índice 62) se cifra y recupera correctamente
#
# 9. Probar la clave a=63, b=0 (máxima clave válida impar)
#    → Opción 6 → a=63, b=0
#    → Cifrar y descifrar cualquier mensaje para verificar consistencia
#
# 10. Ver relación funcional con clave a=3, b=7
#     → Opción 6 → a=3, b=7
#     → Opción 3
#     → Comparar con la relación funcional de la clave por defecto
# =============================================================================

