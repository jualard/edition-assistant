# Asistente de Edición · Edition Assistant

**Autor:** Jualard  
**Versión actual:** v1.7.1  
**Licencia:** MIT

Utilidad de escritorio para Windows 10 y 11 que permite **diagnosticar el estado de licencia**, **crear puntos de restauración**, **actualizar la edición** y **activar Windows / Office** mediante scripts locales empaquetados dentro del propio ejecutable.

> ⚠️ **Aviso importante**
> Los pasos de activación KMS, HWID/MAS y Ohook realizan activación **no oficial**, lo que puede infringir los términos de licencia de Microsoft. El uso es responsabilidad del usuario. La herramienta solo automatiza comandos y scripts que el usuario podría ejecutar manualmente.

---

## Características

- 🖥️ Interfaz moderna con tema oscuro (`customtkinter`).
- 🌐 Switch de idioma tipo píldora **ES / EN** con persistencia.
- 🔍 Detección robusta del estado de activación vía PowerShell (`SoftwareLicensingProduct`) y `slmgr`.
- 🏷️ Tres estados visuales: legal (verde), activado no legal / HWID-KMS (gris azulado) y no activado (rojo).
- 🛠️ 7 pasos guiados con confirmación antes de acciones sensibles.
- 📦 `MAS_AIO.cmd` empaquetado dentro del `.exe` (sin descargas en tiempo de ejecución).
- 📜 Registro en vivo de cada operación.
- 🎨 Icono generado automáticamente si no existe (`Pillow`).
- 🔒 Auto-elevación a administrador (`--uac-admin`).

---

## Pasos incluidos

| # | Paso | Descripción |
|---|------|-------------|
| 1 | Punto de restauración | Crea un punto de restauración del sistema |
| 2 | Verificar edición | Comprueba si la edición actual puede pasar a Pro |
| 3 | Actualizar a Pro | Cambia la edición usando clave genérica de Microsoft |
| 4 | Activar (KMS) | Activación temporal con servidor KMS |
| 5 | Activación permanente | HWID / MAS (local, automático) |
| 6 | Ver estado | Muestra la salida completa de `slmgr` |
| 7 | Activar Office (Ohook) | Activación permanente de Office con MAS local |

---

## Requisitos

- Windows 10 / 11 (para el `.exe` compilado)
- Python 3.10+ (solo para ejecutar desde código o compilar)
- Permisos de administrador

---

## Windows Defender / Antivirus

Si Windows Defender elimina `EditionAssistant.exe` o bloquea `MAS_AIO.cmd` al ejecutar los pasos de activación:

1. Ejecuta `agregar_exclusion.bat` como administrador (una sola vez).
2. O añade manualmente la carpeta del programa, `EditionAssistant.exe` y `%TEMP%` a las exclusiones de Defender.

`build.bat` copia automáticamente `agregar_exclusion.bat` a `dist\` al compilar.

---

## Ejecutar desde código

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py