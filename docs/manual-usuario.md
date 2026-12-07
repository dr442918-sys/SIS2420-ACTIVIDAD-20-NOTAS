# Manual de usuario - Sistema de Control de Notas

[Volver al README](../README.md)

## 1. Descripción del programa

El **Sistema de Control de Notas** es un programa en Python que se usa desde
el terminal mediante un menú. Permite registrar calificaciones de estudiantes,
consultarlas y calcular el promedio de cada uno. Las notas se guardan en el
archivo `datos/registros.txt`.

## 2. Instrucciones de ejecución

1. Instala Python 3 y abre un terminal en la carpeta del proyecto.
2. Ejecuta:

```bash
python main.py
```

3. También puedes usar el
   [cuaderno de Google Colab](https://colab.research.google.com/drive/1X065QWQAKYHRbCCWJUHLBXyuBMRPe9Wg?usp=sharing).

Al iniciar se muestra el menú principal:

![Menú principal](img/captura-01-menu.png)

## 3. Explicación de las funcionalidades

| Opción | Función | Qué hace |
|---|---|---|
| 1 | Registrar calificación | Pide estudiante, materia y nota |
| 2 | Mostrar calificaciones | Muestra una tabla con todas las notas |
| 3 | Calcular promedio | Calcula el promedio de un estudiante |
| 4 | Salir | Termina el programa |

**Reglas importantes**

- La nota debe ser un **número entre 0 y 100**. Si se ingresa otro valor, el
  programa muestra un error y vuelve a pedirla.
- El estudiante y la materia son **obligatorios**.
- Un promedio de **51 o más** se muestra como APROBADO.

## 4. Ejemplos de utilización

### Ejemplo 1: registrar una calificación

1. Elige la opción `1`.
2. Escribe `Ana`, `Matematica` y `60`.
3. El programa confirma: *Calificacion registrada correctamente.*

![Registro de una calificación](img/captura-02-registro.png)

### Ejemplo 2: mostrar notas y calcular el promedio

1. Elige la opción `2` para ver la tabla de notas.
2. Elige la opción `3` e ingresa `Ana`.
3. Con las notas 60 y 80, el promedio es **70.00** y el estado es APROBADO.

![Resultados](img/captura-03-resultados.png)

## 5. Capturas del funcionamiento

Las capturas anteriores muestran el menú, el registro de una nota y los
resultados de la consulta y del promedio.
