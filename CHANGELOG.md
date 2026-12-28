# Changelog · Asistente de Edición

Todos los cambios notables de este proyecto se documentan en este archivo.

## [v1.7.1] - 2026-12-21
### Añadido
- Script `agregar_exclusion.bat` para añadir automáticamente la carpeta del programa, el ejecutable y `%TEMP%` a las exclusiones de Windows Defender.
- `build.bat` ahora copia `agregar_exclusion.bat` a `dist\` junto a `EditionAssistant.exe` antes de finalizar.

### Documentado
- Sección de solución de problemas de Windows Defender / antivirus en `README.md`.
- Nota sobre el comportamiento del ejecutable sin cambios funcionales respecto a `v1.7.0`.

### Notas
- El binario `.exe` no cambia su lógica de activación; esta versión es de empaquetado y distribución.

## [v1.7.0] - 2026-12-21
### Añadido
- Switch tipo píldora (`ES` / `EN`) en la cabecera para cambiar de idioma con un clic.
- Autor **Jualard** visible en el pie de la interfaz, en `LICENSE`, `README` y workflow.
- Workflow de GitHub Actions para compilar `.exe` automáticamente en tags `v*`.

### Cambiado
- Sustituido el menú desplegable de idioma por el nuevo switch `PillSwitch`.
- Ajustado el diseño de la cabecera para acomodar switch y badge de administrador.

## [v1.6.0] - 2026-12-21
### Añadido
- Paso **7 · Activar Office (Ohook)** mediante `MAS_AIO.cmd /Ohook`.
- Detección de activación mediante PowerShell `SoftwareLicensingProduct` (independiente del idioma de Windows).
- Clasificación visual en tres estados: legal (verde), activado no legal/HWID (gris azulado) y no activado (rojo).

### Corregido
- Falso negativo al detectar HWID (`License Status: Notification` con clave `3V66T`).
- Actualización automática del estado al finalizar MAS (`start /wait`).

## [v1.5.0] - 2026-12-21
### Añadido
- Empaquetado de `MAS_AIO.cmd` dentro del `.exe` mediante `--add-data`.
- Ejecución local de MAS sin redirección a `massgrave.dev` en tiempo de ejecución.
- Copia de `MAS_AIO.cmd` a `%TEMP%` antes de ejecutarlo para evitar problemas con `_MEIPASS`.

## [v1.4.0] - 2026-12-21
### Añadido
- Interfaz multi-idioma Español / English con persistencia en `config.json`.
- Generación automática de `icono.ico` con Pillow si no existe.
- Icono aplicado a ventana y ejecutable (`--icon` y `--add-data`).

## [v1.3.0] - 2026-12-21
### Cambiado
- Renombrado el proyecto a **Asistente de Edición** / **Edition Assistant**.
- Sustituido el nombre anterior ("Windows Pro") por una identidad más sobria.

## [v1.2.0] - 2026-12-21
### Añadido
- Tarjetas clicables (`HoverCard`) con borde lateral de color y animación de hover.
- Detección automática de estado de activación (`slmgr /dli` y `/dlv`).
- Píldoras visuales para canal, clave parcial y legalidad.

## [v1.1.0] - 2026-12-21
### Corregido
- Error `[WinError 5] Acceso denegado` al lanzar MAS desde un `.exe` `--windowed`.
- Uso de `ShellExecuteW(..., "runas", ...)` y `start /wait` para elevar correctamente.

## [v1.0.0] - 2026-12-21
### Añadido
- Versión inicial con interfaz `customtkinter` en tema oscuro.
- 6 pasos guiados: punto de restauración, verificar edición, actualizar a Pro, activar KMS, activar permanente (HWID/MAS) y ver estado.
- Auto-elevación a administrador (`--uac-admin`).
- Registro en vivo con iconos y colores.