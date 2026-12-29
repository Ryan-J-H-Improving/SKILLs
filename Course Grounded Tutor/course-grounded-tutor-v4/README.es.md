# Course Grounded Tutor V4.1.0

[English](./README.md) · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · **Español**

**Estudia con las diapositivas, las transcripciones y la notación de tu curso.** Practica únicamente lo que ya se ha explicado y demostrado. También puedes aportar guías de laboratorio, conjuntos de datos y exámenes anteriores.

## Instalación y primera clase

1. Descarga el repositorio y copia la carpeta completa `course-grounded-tutor-v4` al directorio de habilidades de tu agente. Desactiva la entrada anterior sin eliminar `.ai-course-tutor` del proyecto.
2. En Codex, la ubicación habitual es `~/.codex/skills/` o `%USERPROFILE%\.codex\skills\` en Windows. Para otros agentes, usa el directorio correspondiente. Las comprobaciones automáticas requieren Python 3.10 o posterior y permisos locales de lectura y escritura. La herramienta de recorte de figuras de PDF necesita PyMuPDF.
3. Abre un chat en el proyecto de la asignatura y adjunta el PDF y la transcripción de la clase. Por ejemplo:

> Usa $course-grounded-tutor-v4. Explícame la materia en inglés y redacta los apuntes en español. Aunque pregunte en español, sigue explicando en inglés.

**Cambiar el idioma de esta guía no cambia el de las clases.** Por defecto se utiliza el idioma del primer mensaje con contenido o, si solo adjuntas archivos, el predominante en el material. Puedes elegir otro idioma para los apuntes. Se conservan los símbolos y el código del curso.

## Estudio y exámenes

- **Clase**: el agente identifica la asignatura. La posición 2/8 indica en qué parte de la clase estás, no tu nivel de dominio. Tras explicar por qué hace falta una idea y mostrar un ejemplo, propone una sola serie de ejercicios. Si aciertas y no quedan dudas, avanza sin pedir confirmación.
- **Correcciones**: destaca la regla correcta y comprueba la idea con otro ejercicio. Si faltaba una explicación, no lo registra como un error tuyo.
- **Apuntes**: subraya o cita lo que quieras guardar. Si el agente no ve la selección, pega el fragmento. Añadirá las condiciones necesarias y, cuando ayuden, figuras revisadas desde tres perspectivas.
- **Repaso**: al terminar el trabajo de cada semana, el agente actualiza una guía acumulativa ordenada por requisitos previos. Al adjuntar un examen, puedes pedir: «Analiza el estilo de las preguntas y prepara otras de dificultad similar. No muestres aún las soluciones».

Para retomar el curso, abre otro chat en el mismo proyecto y pide continuar desde donde lo dejaste. Si hay ambigüedad, el agente te pedirá confirmación. **No publiques el material del curso, `.ai-course-tutor/` ni los apuntes personales.** Las comprobaciones validan la coherencia de los registros, no la exactitud de todas las explicaciones.

[Technical reference · English](./README.md#scripts) · [MIT](../../LICENSE)
