# 🧮 Calculadora desarrollada por IA

Calculadora en Python con interfaz web hecha en [Streamlit](https://streamlit.io/), desarrollada con **[Claude Code](https://claude.com/claude-code)**, el asistente de programación de Anthropic que trabaja desde la terminal.

> **Propósito del proyecto:** aprender a trabajar con IA **con criterio y veracidad**. No se trata solo de pedirle código a la IA. También hay que entender qué hace, comprobar que funciona y documentar con honestidad qué hizo la IA y qué decidió la persona.

---

## ✨ Funcionalidades

- Cuatro operaciones básicas: **sumar, restar, multiplicar y dividir**.
- Interfaz web con dos campos numéricos y un botón por operación.
- El resultado se muestra en grande, con la operación completa (por ejemplo, `7 ÷ 2 = 3.5`).
- La división entre cero muestra un **mensaje amigable** en lugar de un error técnico.
- Pruebas automáticas con **pytest**.

## 📁 Estructura del proyecto

```
.
├── app.py                    # Interfaz web con Streamlit
├── requirements.txt          # Dependencias: pytest y streamlit
├── src/
│   └── calculator.py         # Lógica de la calculadora (add, subtract, multiply, divide)
└── tests/
    └── test_calculator.py    # Pruebas unitarias con pytest
```

### `src/calculator.py`

Módulo sin dependencias externas con cuatro funciones puras:

| Función | Qué hace | Nota |
|---|---|---|
| `add(a, b)` | `a + b` | |
| `subtract(a, b)` | `a - b` | El orden importa |
| `multiply(a, b)` | `a * b` | |
| `divide(a, b)` | `a / b` | Lanza `ValueError("No se puede dividir por cero")` si `b == 0` |

Las funciones usan *type hints* (`float`), pero Python no los comprueba al ejecutar.

### `app.py`

Interfaz Streamlit que importa las funciones de `src/calculator.py`. Guarda el resultado en `st.session_state` para que no se pierda cuando Streamlit vuelve a ejecutar el script. Captura el `ValueError` de la división entre cero para mostrar un mensaje claro.

## 🚀 Cómo ejecutarlo

Requisitos: **Python 3.10 o superior**. Se probó con Python 3.14.3.

```bash
# 1. Clonar el repositorio
git clone https://github.com/<tu-usuario>/calculadora-desarrollada-por-IA.git
cd calculadora-desarrollada-por-IA

# 2. Crear y activar un entorno virtual
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar las pruebas
python -m pytest -v

# 5. Lanzar la aplicación web
streamlit run app.py
```

La aplicación se abre en <http://localhost:8501>.

> 💡 Usa `python -m pytest` en lugar de solo `pytest`. Las pruebas importan `src.calculator` y `python -m` añade la carpeta raíz del proyecto al `sys.path`.

## ✅ Verificación realizada

Estas comprobaciones se ejecutaron de verdad durante el desarrollo:

- `python -m pytest -v` → **2 pruebas superadas** (`test_add` y `test_divide_by_zero`).
- La aplicación arrancó y respondió `ok` en el endpoint de salud de Streamlit (`/_stcore/health`).
- Se simularon las pulsaciones de los botones con `streamlit.testing.v1.AppTest`:

| Entrada | Operación | Resultado mostrado |
|---|---|---|
| 7 y 2 | Sumar | `7 + 2 = 9` |
| 7 y 2 | Restar | `7 − 2 = 5` |
| 7 y 2 | Multiplicar | `7 × 2 = 14` |
| 7 y 2 | Dividir | `7 ÷ 2 = 3.5` |
| 7 y 0 | Dividir | Mensaje: *"No se puede dividir entre cero…"* |

## 🤖 Cómo se construyó con Claude Code

Todo el trabajo se hizo conversando con Claude Code (modelo **Claude Opus 5.5**) desde la terminal, en Windows 11. Pasos:

1. **Exploración:** Claude Code listó los archivos y explicó la estructura del proyecto. Partíamos de `src/calculator.py`, `tests/test_calculator.py` y `requirements.txt`.
2. **Comprensión:** explicó `calculator.py` línea por línea e incluyó detalles poco obvios. Por ejemplo, los *type hints* no se validan, `divide` siempre devuelve `float` y `0.1 + 0.2` da `0.30000000000000004`.
3. **Desarrollo:** a partir de una petición concreta (dos campos, cuatro botones, resultado grande, error amable), creó `app.py`.
4. **Entorno y pruebas:** creó el entorno virtual, instaló las dependencias, ejecutó los tests y lanzó la aplicación.
5. **Comprobación:** no se dio por buena la app solo porque arrancara. Se simuló cada botón para confirmar los resultados.
6. **Publicación:** creó este README, el `.gitignore` y el repositorio en GitHub.

### Qué hizo la IA y qué hizo la persona

- **La persona** decidió qué construir, con qué requisitos y en qué orden. También revisó los resultados y decidió publicarlos.
- **Claude Code** escribió el código de `app.py`, ejecutó los comandos, verificó los resultados e informó de las limitaciones que encontró.
- El código inicial de la calculadora (`src/` y `tests/`) ya existía antes de esta sesión.

## ⚠️ Limitaciones conocidas

Se documentan a propósito, porque la veracidad también consiste en decir qué falta:

- **Cobertura de pruebas incompleta:** solo se prueban la suma y la división entre cero. Faltan pruebas para `subtract`, `multiply` y la división normal, y no hay pruebas automatizadas de `app.py`.
- **Precisión de decimales:** usa `float`, así que pueden aparecer pequeños errores de redondeo. Para cálculos exactos (por ejemplo, de dinero) habría que usar `decimal.Decimal`.
- **Los tipos no se validan:** `add("ho", "la")` devuelve `"hola"` porque Python no aplica los *type hints*. En la interfaz web no ocurre, porque los campos solo admiten números.

## 🛣️ Próximos pasos

- [ ] Añadir las pruebas que faltan en `calculator.py`.
- [ ] Añadir pruebas de la interfaz con `streamlit.testing.v1.AppTest`.
- [ ] Configurar integración continua (GitHub Actions) para ejecutar las pruebas en cada *push*.
- [ ] Publicar la app en [Streamlit Community Cloud](https://streamlit.io/cloud).

---

Hecho con 🤖 [Claude Code](https://claude.com/claude-code) y criterio humano.
