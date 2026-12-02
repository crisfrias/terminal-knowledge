# Terminal Knowledge

Pequeña biblioteca local de herramientas Linux. La interfaz está escrita en Bash, ocupa toda la terminal (pantalla alternativa, como `man`) y usa los colores de la configuración Vim Slate.

## Instalación (Ubuntu / Debian)

```bash
sudo apt update
sudo apt install jq ncurses-bin
```

Para exportar también a PDF:

```bash
sudo apt install pandoc texlive-xetex fonts-dejavu-core
```

`texlive-xetex` ocupa bastante espacio. **La interfaz y la conversión a Markdown no requieren LaTeX.**

Ejecuta:

```bash
chmod +x terminal-knowledge.sh
./terminal-knowledge.sh
```

## Menú e interacción

- **Consultar herramientas:** lista todas las fichas si la búsqueda está vacía y muestra coincidencias en tiempo real (sin distinguir mayúsculas de minúsculas). Las flechas seleccionan la sugerencia resaltada; `Tab` la completa. Con `Enter`, una coincidencia abre directamente la ficha; varias abren un listado filtrado. Pulsa `e` desde una ficha para editarla.
- **Añadir / editar herramienta:** funciona como la búsqueda anterior. Si el título no existe, `Enter` abre una ficha nueva. Si existe, abre el editor para cambiar título, paquetes, descripción y opciones. Hay que seleccionar **Guardar ficha** para escribir el JSON. Las opciones se pueden añadir, editar y eliminar.
- **Navegación:** `Esc` y `q` cierran el programa desde cualquier pantalla. `Backspace` vuelve a la pantalla anterior en navegación; al escribir borra el carácter anterior. En el menú principal no hace nada. En búsqueda, `Enter` termina la edición y abre los resultados si existen; al regresar, `Backspace` vuelve al menú. Escribir de nuevo reactiva la edición. Los cambios sin guardar se descartan.

En campos de texto y búsqueda, `Ctrl+W` borra el carácter anterior, `Ctrl+U` vacía el campo y `Ctrl+V` seguido de `q` o `Q` permite introducir esa letra sin salir. `Enter` confirma. En el editor también funcionan las flechas izquierda/derecha, `Inicio`, `Fin` y `Supr`. Para navegar por una ficha larga utiliza flechas o `RePág`/`AvPág`.

### Datos de la ficha

- **Título:** nombre reconocible de la herramienta (`vim`, `git`, `ssh`, etc.).
- **Paquetes instalados:** nombres de paquetes separados por comas (`vim, vim-runtime`). Es una lista **manual**; el script no comprueba si están instalados.
- **Descripción:** una breve explicación.
- **Opciones / atajos:** tantas parejas de *opción* y *descripción* como quieras; por ejemplo, `Ctrl+D` → `Desplazarse media pantalla hacia abajo en Vim`.

## Argumentos de línea de comandos

```bash
./terminal-knowledge.sh --help
./terminal-knowledge.sh --list
./terminal-knowledge.sh --convert md vim
./terminal-knowledge.sh --convert pdf vim
./terminal-knowledge.sh --convert md "nombre con espacios"
./terminal-knowledge.sh --convert pdf vim --output /tmp/vim.pdf
```

Por defecto, las exportaciones se generan dentro de `exports/`. El nombre completo o el identificador de archivo se puede escribir con cualquier combinación de mayúsculas y minúsculas; usa comillas si hay espacios. No se admiten nombres parciales en la conversión por CLI para evitar ambigüedades.

## Estructura del repositorio

```text
terminal-knowledge/
├── terminal-knowledge.sh   # interfaz, almacenamiento y exportaciones
├── data/
│   └── vim.json            # ficha de ejemplo, editable
├── exports/
│   └── .gitkeep            # las exportaciones están ignoradas por Git
├── tests/
│   └── test_tui.py         # prueba de integración opcional (pexpect)
├── .gitignore
└── README.md
```

Las fichas JSON se guardan automáticamente en `data/`, una herramienta por archivo. El fichero de ejemplo muestra este formato:

```json
{
  "title": "vim",
  "packages": ["vim", "vim-runtime"],
  "description": "Editor de texto modal para trabajar desde la terminal.",
  "options": [
    {"option": "i", "description": "Entrar en modo inserción."},
    {"option": "Ctrl+D", "description": "Desplazarse media pantalla hacia abajo en modo normal."}
  ]
}
```

Puedes editar los JSON a mano si respetas el esquema y el formato UTF-8. El script usa `jq` para serializar los datos y escritura mediante archivo temporal, evitando JSON mal escapado o archivos parcialmente escritos en el guardado normal.

## Personalización visual

Los colores están definidos al inicio de `terminal-knowledge.sh` mediante códigos ANSI: fondo `#262626`, texto blanco, gris (`250`), gris oscuro (`244`), rojo `#E53535` y azul (`110`). No modifica tu `.bashrc` ni cambia de forma permanente los colores del terminal.

## Pruebas opcionales

La prueba de integración de la interfaz utiliza `pexpect` (solo para probar, no para ejecutar el programa):

```bash
python3 -m pip install pexpect
python3 tests/test_tui.py
```

## Notas

- Es un script diseñado para terminales Linux de al menos **50 columnas y 22 filas**, con soporte de secuencias ANSI y UTF-8.
 - La portada usa letras Minimal de trazos finos rojas, centradas y adaptadas al tamaño de la ventana. `TK_LARGE_HEADERS=0` activa el título sencillo. No requiere figlet ni secuencias DEC.
- El programa no borra fichas enteras desde la interfaz; puedes borrar el JSON correspondiente de `data/` si lo necesitas.
- Los cambios se guardan solo cuando eliges **Guardar ficha**. Salir con `q` o `Esc` mientras editas sin guardar descarta lo que no hayas persistido.

## Ramas por dispositivo (v5)

Requiere Git, un remoto `origin` y la rama compartida `main`.

**Subir los cambios a local**

- Usar una rama ya existente: selecciona una rama local o remota, guarda las fichas y hace push a esa rama. La lista incluye una opción fetch.
- Crear una nueva rama: crea la rama (nombre del equipo por defecto), guarda las fichas y hace push a esa rama.

**Actualizar en base al repositorio remoto**

- Actualizar rama en base al repositorio remoto: commit local de fichas, fetch, merge de la rama remota del dispositivo si existe, actualización de main y merge de main en la rama del dispositivo. No hace push.
- Subir mis cambios al repositorio remoto: realiza la actualización anterior y publica la rama del dispositivo, integra esta en main, publica main y vuelve a la rama del dispositivo.

Las dos últimas opciones requieren estar en una rama de dispositivo.

No se incluyen archivos fuera de `data/` en los commits automáticos. Si existen cambios ajenos a las fichas, la sincronización se detiene. No se fuerza ningún push ni se resuelven conflictos automáticamente. Tras un error revisa `git status`; una operación parcialmente completada puede dejarte en main o con un merge pendiente. Guarda la ficha en el editor antes de publicar; los campos que todavía no se han guardado no se publican. ESC/q y Salir abren una confirmación con No seleccionado; y abre el menú Git. Elegir No conserva los JSON locales sin publicarlos. BACK cancela la confirmación.

### Edición multilínea (v6)

En la descripción de la herramienta, el comando/atajo y la descripción de una opción, `Shift+Enter` inserta un salto de línea si el terminal emite una secuencia diferenciada (CSI 13;2u o CSI 27;2;13~). Xfce Terminal/VTE normalmente no distingue Shift+Enter de Enter: usa `Ctrl+N` o `Alt+Enter` para insertar un salto de línea. `Enter` confirma el campo, `Backspace` borra caracteres o une líneas, y las flechas permiten mover el cursor. Los saltos se conservan en JSON. Los nombres, paquetes y búsquedas siguen siendo de una sola línea.

### Cambios no guardados (v9)

El menú Git muestra los archivos pendientes de commit (`git status --porcelain=v1 --untracked-files=all`). M: modificado; A: añadido al índice; D: eliminado; ??: nuevo sin seguimiento. PgUp/PgDn desplazan el listado. «Eliminar cambios no guardados» pide confirmación (No por defecto) y restaura el repositorio al HEAD con `git reset --hard HEAD` y `git clean -fd`. Elimina cambios preparados y no preparados, así como archivos nuevos no ignorados; no mueve HEAD ni modifica el remoto. Los archivos ignorados normalmente se conservan; Git protege repositorios anidados. Se bloquea si hay una operación Git pendiente o el script no está en la raíz del repositorio. La confirmación de salida muestra No a la izquierda y Sí a la derecha.
