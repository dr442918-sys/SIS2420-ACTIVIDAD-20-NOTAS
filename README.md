# Sistema de Control de Notas

![Python](https://img.shields.io/badge/Python-3-blue)
![Google Colab](https://img.shields.io/badge/Google%20Colab-ejecutable-orange)
![Actividad](https://img.shields.io/badge/Actividad-20-green)

## Descripción del sistema

Programa en Python con **menú interactivo** que permite registrar las
calificaciones de los estudiantes, consultarlas y calcular el promedio de
cada uno. Las notas se guardan en un archivo de texto para conservarlas
entre ejecuciones.

## Objetivo

Aplicar los conocimientos del semestre de **Actualización Tecnológica
(SIS-2420)**: Git, GitHub, Markdown, PlantUML, Python, Google Colab y LaTeX,
mediante el desarrollo de un proyecto de software básico.

## Funcionalidades principales

1. **Registrar calificación:** pide estudiante, materia y nota (0 a 100).
2. **Mostrar calificaciones:** lista todas las notas registradas en una tabla.
3. **Calcular promedio:** obtiene el promedio de un estudiante y su estado.
4. **Salir:** finaliza el programa.

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3 | Programa principal (`main.py`) |
| Google Colab | Ejecución del cuaderno (`proyecto.ipynb`) |
| Git y GitHub | Control de versiones, Issues, Kanban y Pull Requests |
| PlantUML | Diagrama de casos de uso |
| Markdown | Documentación |
| LaTeX y Overleaf | Informe técnico |

## Instrucciones de ejecución

Desde el terminal, dentro de la carpeta del proyecto:

```bash
python main.py
```

También se puede ejecutar en Google Colab:
[Abrir el cuaderno](https://colab.research.google.com/drive/1X065QWQAKYHRbCCWJUHLBXyuBMRPe9Wg?usp=sharing)

## Estructura del proyecto

```text
SIS2420-ACTIVIDAD-20-NOTAS/
├── README.md
├── main.py
├── proyecto.ipynb
├── datos/registros.txt
├── docs/manual-usuario.md
├── diagramas/diagrama.puml
└── diagramas/diagrama.png
```

## Diagrama UML

![Diagrama de casos de uso](diagramas/diagrama.png)

El código fuente del diagrama está en [diagrama.puml](diagramas/diagrama.puml).

## Datos del autor

- **Nombre:** David Moisés Ramírez
- **GitHub:** [dr442918-sys](https://github.com/dr442918-sys)
- **Asignatura:** Actualización Tecnológica (SIS-2420-A)
- **Universidad:** Universidad Técnica de Oruro, Facultad Nacional de Ingeniería

## Manual

Consulta el [manual de usuario](docs/manual-usuario.md).

## Tareas del proyecto

- [x] Programa en Python con menú interactivo
- [x] Cuaderno de Google Colab
- [x] Diagrama UML con PlantUML
- [x] README del proyecto
- [ ] Informe técnico en LaTeX
