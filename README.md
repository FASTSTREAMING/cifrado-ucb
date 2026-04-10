# Cifrado UCB

**Sistema de Cifrado Afín con Espejo Binario**
Proyecto N2 — Matemática Discreta — Universidad Católica Boliviana

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-stable-brightgreen)
![Made with love](https://img.shields.io/badge/made%20with-%E2%9D%A4-red)

---

## Descripción

Sistema de cifrado por sustitución que combina **conversión binaria**, **espejo de bits** y **aritmética modular** para cifrar y descifrar mensajes. Implementa una función afín sobre el grupo multiplicativo de enteros módulo 64, ofreciendo un total de **2048 combinaciones de clave** válidas.

El proyecto integra conceptos fundamentales de matemática discreta: teoría de números, funciones biyectivas, relaciones de orden parcial (diagrama de Hasse) y la función de Euler.

## Características

- **Alfabeto de 64 símbolos**: letras mayúsculas, minúsculas, dígitos, espacio y punto.
- **Cifrado afín reversible**: `f(x) = (a * x_t + b) mod 64`.
- **Transformación binaria con espejo**: añade difusión a la sustitución.
- **Validación automática de claves** mediante inverso modular.
- **Visualización paso a paso** del proceso de cifrado y descifrado.
- **Menú interactivo** con opciones para explorar cada componente matemático.
- **Análisis teórico integrado**: relación funcional, función de Euler, diagrama de Hasse.

## Estructura del repositorio

```
cifrado-ucb/
├── cifrado.py        # Programa principal (cifrado / descifrado / análisis)
├── index.html        # Página web del proyecto
├── game.html         # Mini-juego: Binary Snake
├── README.md         # Este documento
└── LICENSE           # Licencia MIT
```

## Requisitos

- Python 3.8 o superior.
- Sin dependencias externas (usa únicamente la biblioteca estándar).

## Uso

Clona el repositorio y ejecuta el programa:

```bash
git clone https://github.com/FASTSTREAMING/cifrado-ucb.git
cd cifrado-ucb
python3 cifrado.py
```

Al iniciar, verás el menú principal:

```
*   CRIPTOGRAFÍA UCB  |  n=64, Cifrado Afín + Espejo Binario    *
*   Alfabeto: A–Z, a–z, 0–9, espacio y punto  (64 símbolos)     *

  1. Cifrar mensaje
  2. Descifrar mensaje
  3. Ver relación funcional R_k
  4. Ver claves válidas y conteo (φ(n))
  5. Ver diagrama de Hasse
  6. Cambiar clave (a, b)
  7. Salir
```

### Ejemplo rápido

```
Clave activa: a=5, b=0
Mensaje: Hola
Resultado cifrado: ...
```

## Fundamento matemático

El sistema se basa en tres transformaciones compuestas:

1. **Indexación**: cada símbolo se mapea a un entero `x` en `[0, 63]`.
2. **Espejo binario**: `x` se convierte a 6 bits y se invierte el orden, obteniendo `x_t`.
3. **Función afín**: `f(x_t) = (a * x_t + b) mod 64`.

Para que la función sea biyectiva (y por tanto descifrable), la clave multiplicativa `a` debe ser coprima con 64. Como `64 = 2^6`, esto se cumple si y solo si `a` es impar. Por la función de Euler, existen exactamente **φ(64) = 32** valores válidos de `a`.

Combinando con `b ∈ [0, 63]`, el espacio total de claves es:

```
|K| = φ(64) × 64 = 32 × 64 = 2048
```

## Descifrado

El descifrado aplica el inverso modular de la función afín:

```
f⁻¹(y) = a_inv × (y - b) mod 64
```

donde `a_inv` cumple `(a × a_inv) mod 64 = 1`. El programa calcula `a_inv` automáticamente por búsqueda directa y valida que la clave sea reversible antes de operar.

## Licencia

Distribuido bajo la Licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más información.

## Autor

**FASTSTREAMING** — Universidad Católica Boliviana
Proyecto académico de Matemática Discreta.

---

> "La criptografía es el arte de escribir en clave, y la matemática discreta es su gramática."
