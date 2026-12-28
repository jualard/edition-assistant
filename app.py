import os
import sys
import re
import json
import shutil
import subprocess
import threading
import ctypes
import customtkinter as ctk
from tkinter import messagebox

# ---------- Configuración visual ----------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

APP_TITLE = "Asistente de Edición"
APP_VERSION = "v1.7.0"
APP_AUTHOR = "Jualard"
APP_SIZE = "860x820"

COLOR_BG = "#0b0e14"
COLOR_CARD = "#151923"
COLOR_CARD_HOVER = "#1e2433"
COLOR_CARD2 = "#1c212e"
COLOR_CARD2_HOVER = "#262d3d"
COLOR_BORDER = "#2a3142"
COLOR_ACCENT = "#3b82f6"
COLOR_SUCCESS = "#22c55e"
COLOR_WARN = "#f59e0b"
COLOR_DANGER = "#ef4444"
COLOR_GRAY_OK = "#64748b"
COLOR_GRAY_OK_TEXT = "#e2e8f0"
COLOR_TEXT = "#f1f5f9"
COLOR_TEXT_DIM = "#94a3b8"
COLOR_MUTED = "#64748b"

ICON_NAME = "icono.ico"
CONFIG_FILE = "config.json"
MAS_SCRIPT_NAME = "MAS_AIO.cmd"

GENERIC_KEYS = {
    "3V66T",
    "T83GX",
    "8HVX7",
    "2YV77",
    "WXCHG",
}

# ---------- Traducciones ----------
TRANSLATIONS = {
    "es": {
        "title": "Asistente de Edición",
        "subtitle": "Diagnóstico y actualización de Windows / Office",
        "admin": "ADMIN",
        "no_admin": "SIN PERMISOS",
        "status_header": "ESTADO DE ACTIVACIÓN",
        "refresh": "↻ Refrescar",
        "detecting": "Detectando...",
        "activated_legal": "✓ Windows activado legalmente",
        "activated_not_legal": "✓ Windows activado (No legal / HWID-KMS)",
        "not_activated": "✗ Windows NO está activado",
        "channel": "Canal",
        "key": "Clave parcial",
        "legal": "Licencia legal",
        "not_legal": "No legal (KMS/MAK)",
        "hwid_not_legal": "Activado HWID (No legal)",
        "unknown_legal": "Legalidad indeterminada",
        "legal_short": "legal",
        "not_legal_short": "no legal",
        "unknown_short": "indeterminada",
        "steps_header": "PASOS",
        "step1_title": "1 · Punto de restauración",
        "step1_sub": "Crea un punto de restauración del sistema",
        "step2_title": "2 · Verificar edición",
        "step2_sub": "Comprueba si puedes pasar a Pro",
        "step3_title": "3 · Actualizar a Pro",
        "step3_sub": "Cambia la edición usando clave genérica",
        "step4_title": "4 · Activar (KMS)",
        "step4_sub": "Activación temporal con servidor KMS",
        "step5_title": "5 · Activación permanente",
        "step5_sub": "HWID / MAS (local, automático)",
        "step6_title": "6 · Ver estado",
        "step6_sub": "Muestra el estado de activación actual",
        "step7_title": "7 · Activar Office (Ohook)",
        "step7_sub": "Activación permanente de Office (MAS local)",
        "log_header": "REGISTRO",
        "clear": "Limpiar",
        "ready": "Listo. Ejecuta los pasos en orden.",
        "busy": "Hay una tarea en curso. Espera...",
        "need_admin": "Se requieren permisos de administrador.",
        "restart_admin_q": "¿Reiniciar como administrador?",
        "perm_title": "Permisos",
        "confirm": "Confirmar",
        "upgrade_q": "Esto cambiará la edición de Windows usando una clave genérica.\n¿Deseas continuar?",
        "kms_q": "Usa un servidor KMS NO oficial. La activación es temporal.\n¿Deseas continuar?",
        "hwid_q": "Se ejecutará el script MAS empaquetado localmente con permisos de administrador.\nLa activación HWID requiere conexión a Internet para registrar la licencia en Microsoft.\n¿Deseas continuar?",
        "office_q": "Se ejecutará el script MAS empaquetado localmente para activar Office con Ohook.\n¿Deseas continuar?",
        "restore_enabling": "Habilitando restauración del sistema...",
        "restore_creating": "Creando punto de restauración...",
        "restore_ok": "Punto de restauración creado correctamente.",
        "restore_fail": "No se pudo crear: {}",
        "check_edition": "Consultando edición actual...",
        "edition": "Edición: {}",
        "check_targets": "Comprobando ediciones destino disponibles...",
        "can_upgrade": "SÍ se puede actualizar a Windows Pro.",
        "cannot_upgrade": "Professional no aparece como destino.",
        "prep_services": "Preparando servicios...",
        "launching_changepk": "Lanzando changepk.exe...",
        "changepk_warn": "Se abrirá una ventana con el progreso. Es normal que termine con error.",
        "upgrade_done": "Proceso lanzado. Reinicia el equipo para completar la actualización.",
        "apply_key": "Aplicando clave genérica...",
        "config_kms": "Configurando servidor KMS...",
        "request_act": "Solicitando activación...",
        "updating_status": "Actualizando estado...",
        "launching_mas": "Ejecutando MAS_AIO.cmd local (HWID automático)...",
        "launching_ohook": "Ejecutando MAS_AIO.cmd local (Ohook Office)...",
        "mas_missing": "No se encontró MAS_AIO.cmd dentro del paquete.",
        "mas_fail": "No se pudo iniciar MAS: {}",
        "mas_wait": "Esperando a que termine MAS...",
        "mas_opened": "MAS finalizado. Actualizando estado...",
        "status_full": "Estado de licencia (salida completa):",
        "task_running": "Hay una tarea en curso. Espera...",
        "error": "Error: {}",
        "settings": "Idioma",
        "lang_es": "ES",
        "lang_en": "EN",
        "footer": f"{APP_TITLE} {APP_VERSION} · por {APP_AUTHOR}",
    },
    "en": {
        "title": "Edition Assistant",
        "subtitle": "Windows / Office edition diagnostics and upgrade",
        "admin": "ADMIN",
        "no_admin": "NO PERMISSIONS",
        "status_header": "ACTIVATION STATUS",
        "refresh": "↻ Refresh",
        "detecting": "Detecting...",
        "activated_legal": "✓ Windows legally activated",
        "activated_not_legal": "✓ Windows activated (Non-legal / HWID-KMS)",
        "not_activated": "✗ Windows is NOT activated",
        "channel": "Channel",
        "key": "Partial key",
        "legal": "Legal license",
        "not_legal": "Not legal (KMS/MAK)",
        "hwid_not_legal": "HWID activated (Non-legal)",
        "unknown_legal": "Legality unknown",
        "legal_short": "legal",
        "not_legal_short": "not legal",
        "unknown_short": "unknown",
        "steps_header": "STEPS",
        "step1_title": "1 · Restore point",
        "step1_sub": "Create a system restore point",
        "step2_title": "2 · Check edition",
        "step2_sub": "Check if you can upgrade to Pro",
        "step3_title": "3 · Upgrade to Pro",
        "step3_sub": "Change edition using generic key",
        "step4_title": "4 · Activate (KMS)",
        "step4_sub": "Temporary activation with KMS server",
        "step5_title": "5 · Permanent activation",
        "step5_sub": "HWID / MAS (local, automatic)",
        "step6_title": "6 · View status",
        "step6_sub": "Show current activation status",
        "step7_title": "7 · Activate Office (Ohook)",
        "step7_sub": "Permanent Office activation (local MAS)",
        "log_header": "LOG",
        "clear": "Clear",
        "ready": "Ready. Run the steps in order.",
        "busy": "A task is running. Please wait...",
        "need_admin": "Administrator permissions required.",
        "restart_admin_q": "Restart as administrator?",
        "perm_title": "Permissions",
        "confirm": "Confirm",
        "upgrade_q": "This will change the Windows edition using a generic key.\nDo you want to continue?",
        "kms_q": "This uses an UNOFFICIAL KMS server. Activation is temporary.\nDo you want to continue?",
        "hwid_q": "The bundled MAS script will run with administrator permissions.\nHWID activation requires an Internet connection to register the license with Microsoft.\nDo you want to continue?",
        "office_q": "The bundled MAS script will run to activate Office via Ohook.\nDo you want to continue?",
        "restore_enabling": "Enabling system restore...",
        "restore_creating": "Creating restore point...",
        "restore_ok": "Restore point created successfully.",
        "restore_fail": "Could not create: {}",
        "check_edition": "Querying current edition...",
        "edition": "Edition: {}",
        "check_targets": "Checking available target editions...",
        "can_upgrade": "YES, you can upgrade to Windows Pro.",
        "cannot_upgrade": "Professional not listed as target.",
        "prep_services": "Preparing services...",
        "launching_changepk": "Launching changepk.exe...",
        "changepk_warn": "A progress window will open. It is normal for it to end with an error.",
        "upgrade_done": "Process launched. Restart your PC to complete the upgrade.",
        "apply_key": "Applying generic key...",
        "config_kms": "Configuring KMS server...",
        "request_act": "Requesting activation...",
        "updating_status": "Updating status...",
        "launching_mas": "Running local MAS_AIO.cmd (automatic HWID)...",
        "launching_ohook": "Running local MAS_AIO.cmd (Ohook Office)...",
        "mas_missing": "MAS_AIO.cmd was not found inside the bundle.",
        "mas_fail": "Could not start MAS: {}",
        "mas_wait": "Waiting for MAS to finish...",
        "mas_opened": "MAS finished. Updating status...",
        "status_full": "License status (full output):",
        "task_running": "A task is running. Please wait...",
        "error": "Error: {}",
        "settings": "Language",
        "lang_es": "ES",
        "lang_en": "EN",
        "footer": f"{APP_TITLE} {APP_VERSION} · by {APP_AUTHOR}",
    },
}


def load_lang():
    try:
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if data.get("lang") in ("es", "en"):
                    return data["lang"]
    except Exception:
        pass
    return "es"


def save_lang(lang):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({"lang": lang}, f)
    except Exception:
        pass


# ---------- Utilidades ----------
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


def writable_icon_path():
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    folder = os.path.join(base, "EditionAssistant")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, ICON_NAME)


def generar_icono(ruta):
    try:
        from PIL import Image, ImageDraw
    except Exception:
        return False
    try:
        size = 256
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        draw.rounded_rectangle(
            [12, 12, size - 12, size - 12], radius=56,
            fill="#0F172A", outline="#0078D4", width=8
        )

        nodos = [(128, 70), (74, 156), (182, 156), (128, 198)]
        color_linea = "#38BDF8"
        draw.line([nodos[0], nodos[1]], fill=color_linea, width=10)
        draw.line([nodos[0], nodos[2]], fill=color_linea, width=10)
        draw.line([nodos[1], nodos[2]], fill=color_linea, width=10)
        draw.line([nodos[1], nodos[3]], fill=color_linea, width=10)
        draw.line([nodos[2], nodos[3]], fill=color_linea, width=10)

        for x, y in nodos:
            draw.ellipse(
                [x - 20, y - 20, x + 20, y + 20],
                fill="#0078D4", outline="#FFFFFF", width=5
            )

        draw.polygon(
            [(128, 162), (108, 134), (120, 134),
             (120, 108), (136, 108), (136, 134), (148, 134)],
            fill="#10B981"
        )

        img.save(
            ruta, format="ICO",
            sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
        )
        return True
    except Exception:
        return False


def obtener_icono():
    packed = resource_path(ICON_NAME)
    if os.path.exists(packed):
        return packed
    local = os.path.abspath(ICON_NAME)
    if os.path.exists(local):
        return local
    target = writable_icon_path()
    if os.path.exists(target):
        return target
    if generar_icono(target):
        return target
    return None


def obtener_mas_script():
    packed = resource_path(MAS_SCRIPT_NAME)
    if os.path.exists(packed):
        return packed
    local = os.path.abspath(MAS_SCRIPT_NAME)
    if os.path.exists(local):
        return local
    return None


def is_admin() -> bool:
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return False


def relaunch_as_admin():
    try:
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable,
            " ".join([f'"{a}"' for a in sys.argv]), None, 1
        )
    except Exception:
        pass
    sys.exit()


def run_cmd(cmd, shell=True):
    try:
        p = subprocess.run(
            cmd, shell=shell, capture_output=True, text=True,
            encoding="utf-8", errors="ignore"
        )
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as e:
        return 1, str(e)


def detect_activation_status():
    result = {
        "activated": False,
        "channel": "Desconocido",
        "partial_key": "—",
        "legal": None,
        "status_kind": "not_activated",
        "raw": "",
    }

    code, out = run_cmd('cscript //nologo C:\\Windows\\System32\\slmgr.vbs /dli')
    if code != 0 or "License" not in out:
        code, out = run_cmd('cscript //nologo C:\\Windows\\System32\\slmgr.vbs /dlv')
    result["raw"] = out

    ps_cmd = (
        'powershell -NoProfile -Command "'
        '$p = Get-CimInstance SoftwareLicensingProduct -Filter \'PartialProductKey IS NOT NULL\' | '
        'Where-Object { $_.Name -like \'*Windows*\' } | Select-Object -First 1; '
        'if ($p) { Write-Output ($p.LicenseStatus.ToString() + \'|\' + $p.Description) }"'
    )
    _, ps_out = run_cmd(ps_cmd)
    license_status = None
    if ps_out and "|" in ps_out:
        parts = ps_out.strip().split("|", 1)
        try:
            license_status = int(parts[0].strip())
        except ValueError:
            license_status = None

    if license_status in (1, 2, 3):
        result["activated"] = True
    elif license_status == 5:
        result["activated"] = False
    else:
        if re.search(r"License Status:\s*(Licensed|Notification)", out, re.IGNORECASE):
            result["activated"] = True
        elif re.search(r"Estado de licencia:\s*(Con licencia|Notificaci)", out, re.IGNORECASE):
            result["activated"] = True

    channels = [
        (r"VOLUME_KMSCLIENT", "VOLUME_KMSCLIENT"),
        (r"VOLUME_MAK", "VOLUME_MAK"),
        (r"OEM:DM", "OEM:DM"),
        (r"OEM:NONSLP", "OEM:NONSLP"),
        (r"OEM:SLP", "OEM:SLP"),
        (r"Retail", "Retail"),
    ]
    for pattern, name in channels:
        if re.search(pattern, out, re.IGNORECASE):
            result["channel"] = name
            break

    m = re.search(r"Partial Product Key:\s*(\w{5})", out, re.IGNORECASE)
    if not m:
        m = re.search(r"Clave de producto parcial:\s*(\w{5})", out, re.IGNORECASE)
    if m:
        result["partial_key"] = m.group(1)

    ch = result["channel"]
    pk = result["partial_key"]

    if not result["activated"]:
        result["legal"] = False
        result["status_kind"] = "not_activated"
    else:
        if ch == "Retail" and pk in GENERIC_KEYS:
            result["legal"] = False
            result["status_kind"] = "not_legal_active"
        elif ch.startswith("OEM:") and pk not in GENERIC_KEYS:
            result["legal"] = True
            result["status_kind"] = "legal"
        elif ch == "Retail" and pk not in GENERIC_KEYS:
            result["legal"] = True
            result["status_kind"] = "legal"
        elif ch in ("VOLUME_KMSCLIENT", "VOLUME_MAK"):
            result["legal"] = False
            result["status_kind"] = "not_legal_active"
        else:
            result["legal"] = False
            result["status_kind"] = "not_legal_active"

    return result


class PillSwitch(ctk.CTkFrame):
    """Switch tipo píldora para alternar idioma ES / EN."""

    def __init__(self, parent, command, initial="es", **kwargs):
        super().__init__(
            parent,
            fg_color=COLOR_CARD2,
            corner_radius=16,
            border_width=1,
            border_color=COLOR_BORDER,
            width=96,
            height=32,
            **kwargs
        )
        self.pack_propagate(False)
        self._command = command
        self._state = initial
        self._hover = False

        self.lbl_es = ctk.CTkLabel(
            self, text="ES", width=40, height=24,
            font=ctk.CTkFont(size=11, weight="bold"),
            corner_radius=12
        )
        self.lbl_es.place(x=4, y=4)

        self.lbl_en = ctk.CTkLabel(
            self, text="EN", width=40, height=24,
            font=ctk.CTkFont(size=11, weight="bold"),
            corner_radius=12
        )
        self.lbl_en.place(x=52, y=4)

        for w in (self, self.lbl_es, self.lbl_en):
            w.bind("<Button-1>", self._toggle)
            w.bind("<Enter>", self._on_enter)
            w.bind("<Leave>", self._on_leave)
            try:
                w.configure(cursor="hand2")
            except Exception:
                pass

        self._refresh()

    def _refresh(self):
        if self._state == "es":
            self.lbl_es.configure(
                fg_color=COLOR_ACCENT, text_color="#ffffff"
            )
            self.lbl_en.configure(
                fg_color="transparent", text_color=COLOR_TEXT_DIM
            )
        else:
            self.lbl_es.configure(
                fg_color="transparent", text_color=COLOR_TEXT_DIM
            )
            self.lbl_en.configure(
                fg_color=COLOR_ACCENT, text_color="#ffffff"
            )

    def set_state(self, state):
        if state in ("es", "en") and state != self._state:
            self._state = state
            self._refresh()

    def _toggle(self, _e=None):
        self._state = "en" if self._state == "es" else "es"
        self._refresh()
        if callable(self._command):
            self._command(self._state)

    def _on_enter(self, _e=None):
        self._hover = True
        self.configure(border_color=COLOR_ACCENT)

    def _on_leave(self, _e=None):
        self._hover = False
        self.configure(border_color=COLOR_BORDER)


class HoverCard(ctk.CTkFrame):
    def __init__(self, parent, title, subtitle, accent, command, **kwargs):
        super().__init__(
            parent,
            fg_color=COLOR_CARD2,
            corner_radius=12,
            border_width=1,
            border_color=COLOR_BORDER,
            **kwargs
        )
        self._command = command
        self._accent = accent
        self._hover = False
        self._base_fg = COLOR_CARD2
        self._hover_fg = COLOR_CARD2_HOVER

        self.bar = ctk.CTkFrame(self, fg_color=accent, width=4, corner_radius=2)
        self.bar.place(x=0, y=10, relheight=0.82)

        self.inner = ctk.CTkFrame(self, fg_color="transparent")
        self.inner.pack(fill="both", expand=True, padx=(16, 10), pady=12)

        self.lbl_title = ctk.CTkLabel(
            self.inner, text=title,
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=COLOR_TEXT,
            anchor="w"
        )
        self.lbl_title.pack(anchor="w")

        self.lbl_sub = ctk.CTkLabel(
            self.inner, text=subtitle,
            font=ctk.CTkFont(size=11),
            text_color=COLOR_TEXT_DIM,
            anchor="w",
            justify="left",
            wraplength=195
        )
        self.lbl_sub.pack(anchor="w", pady=(2, 0))

        for w in (self, self.inner, self.lbl_title, self.lbl_sub, self.bar):
            w.bind("<Enter>", self._on_enter)
            w.bind("<Leave>", self._on_leave)
            w.bind("<Button-1>", self._on_click)
            try:
                w.configure(cursor="hand2")
            except Exception:
                pass

    def update_text(self, title, subtitle):
        self.lbl_title.configure(text=title)
        self.lbl_sub.configure(text=subtitle)

    def _on_enter(self, _e=None):
        if self._hover:
            return
        self._hover = True
        self.configure(fg_color=self._hover_fg, border_color=self._accent)
        self.lbl_title.configure(text_color="#ffffff")
        self.bar.configure(fg_color=self._accent)

    def _on_leave(self, _e=None):
        self._hover = False
        self.configure(fg_color=self._base_fg, border_color=COLOR_BORDER)
        self.lbl_title.configure(text_color=COLOR_TEXT)

    def _on_click(self, _e=None):
        if callable(self._command):
            self._command()


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.lang = load_lang()
        self.t = TRANSLATIONS[self.lang]
        self.title(self.t["title"])
        self.geometry(APP_SIZE)
        self.minsize(800, 740)
        self.configure(fg_color=COLOR_BG)

        icon_path = obtener_icono()
        if icon_path:
            try:
                self.iconbitmap(icon_path)
            except Exception:
                pass

        self._busy = False
        self._build_ui()
        self.refresh_activation_status()
        self._log(self.t["ready"], "info")

    def _build_ui(self):
        header = ctk.CTkFrame(self, fg_color=COLOR_CARD, corner_radius=0, height=84)
        header.pack(fill="x")
        header.pack_propagate(False)

        left = ctk.CTkFrame(header, fg_color="transparent")
        left.pack(side="left", padx=24, pady=16)

        self.lbl_title = ctk.CTkLabel(
            left, text="⚙  " + self.t["title"],
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=COLOR_TEXT
        )
        self.lbl_title.pack(anchor="w")

        self.lbl_subtitle = ctk.CTkLabel(
            left, text=self.t["subtitle"],
            font=ctk.CTkFont(size=12),
            text_color=COLOR_TEXT_DIM
        )
        self.lbl_subtitle.pack(anchor="w")

        right = ctk.CTkFrame(header, fg_color="transparent")
        right.pack(side="right", padx=24)

        self.badge = ctk.CTkLabel(
            right,
            text=self.t["admin"] if is_admin() else self.t["no_admin"],
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#ffffff",
            fg_color=COLOR_SUCCESS if is_admin() else COLOR_DANGER,
            corner_radius=10, padx=12, pady=5
        )
        self.badge.pack(side="right", padx=(10, 0))

        self.lang_switch = PillSwitch(
            right, command=self._on_lang_switch, initial=self.lang
        )
        self.lang_switch.pack(side="right")

        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=22, pady=18)

        # Estado
        status_card = ctk.CTkFrame(
            main, fg_color=COLOR_CARD, corner_radius=16,
            border_width=1, border_color=COLOR_BORDER
        )
        status_card.pack(fill="x", pady=(0, 16))

        status_top = ctk.CTkFrame(status_card, fg_color="transparent")
        status_top.pack(fill="x", padx=20, pady=(16, 4))

        self.lbl_status_header = ctk.CTkLabel(
            status_top, text=self.t["status_header"],
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color=COLOR_MUTED
        )
        self.lbl_status_header.pack(side="left")

        self.btn_refresh = ctk.CTkButton(
            status_top, text=self.t["refresh"], width=100, height=28,
            fg_color="transparent", border_width=1,
            border_color=COLOR_BORDER, text_color=COLOR_TEXT_DIM,
            hover_color=COLOR_CARD_HOVER, corner_radius=8,
            command=self.refresh_activation_status
        )
        self.btn_refresh.pack(side="right")

        self.lbl_status_main = ctk.CTkLabel(
            status_card, text=self.t["detecting"],
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=COLOR_TEXT
        )
        self.lbl_status_main.pack(anchor="w", padx=20, pady=(4, 8))

        pills = ctk.CTkFrame(status_card, fg_color="transparent")
        pills.pack(fill="x", padx=20, pady=(0, 16))

        self.pill_channel = ctk.CTkLabel(
            pills, text=f"{self.t['channel']}: —",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=COLOR_TEXT,
            fg_color=COLOR_CARD2, corner_radius=8, padx=10, pady=4
        )
        self.pill_channel.pack(side="left", padx=(0, 8))

        self.pill_key = ctk.CTkLabel(
            pills, text=f"{self.t['key']}: —",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=COLOR_TEXT,
            fg_color=COLOR_CARD2, corner_radius=8, padx=10, pady=4
        )
        self.pill_key.pack(side="left", padx=(0, 8))

        self.pill_legal = ctk.CTkLabel(
            pills, text="—",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#ffffff",
            fg_color=COLOR_CARD2, corner_radius=8, padx=10, pady=4
        )
        self.pill_legal.pack(side="left")

        # Pasos
        steps_card = ctk.CTkFrame(
            main, fg_color=COLOR_CARD, corner_radius=16,
            border_width=1, border_color=COLOR_BORDER
        )
        steps_card.pack(fill="x", pady=(0, 16))

        self.lbl_steps_header = ctk.CTkLabel(
            steps_card, text=self.t["steps_header"],
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color=COLOR_MUTED
        )
        self.lbl_steps_header.pack(anchor="w", padx=20, pady=(16, 10))

        grid = ctk.CTkFrame(steps_card, fg_color="transparent")
        grid.pack(fill="x", padx=14, pady=(0, 14))
        for i in range(3):
            grid.grid_columnconfigure(i, weight=1, uniform="col")

        self.cards = []
        pasos = [
            ("step1_title", "step1_sub", COLOR_ACCENT, self.step_restore),
            ("step2_title", "step2_sub", COLOR_ACCENT, self.step_check),
            ("step3_title", "step3_sub", COLOR_WARN, self.step_upgrade),
            ("step4_title", "step4_sub", COLOR_WARN, self.step_kms),
            ("step5_title", "step5_sub", COLOR_DANGER, self.step_hwid),
            ("step6_title", "step6_sub", COLOR_ACCENT, self.step_status),
            ("step7_title", "step7_sub", COLOR_GRAY_OK, self.step_office),
        ]
        for idx, (tk, sk, color, cmd) in enumerate(pasos):
            row, col = divmod(idx, 3)
            card = HoverCard(grid, self.t[tk], self.t[sk], color, cmd)
            card.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")
            self.cards.append((card, tk, sk))

        self.progress = ctk.CTkProgressBar(
            main, height=6, corner_radius=4,
            progress_color=COLOR_ACCENT, fg_color=COLOR_CARD2
        )
        self.progress.pack(fill="x", pady=(0, 14))
        self.progress.set(0)

        # Registro
        log_card = ctk.CTkFrame(
            main, fg_color=COLOR_CARD, corner_radius=16,
            border_width=1, border_color=COLOR_BORDER
        )
        log_card.pack(fill="both", expand=True)

        log_header = ctk.CTkFrame(log_card, fg_color="transparent")
        log_header.pack(fill="x", padx=20, pady=(14, 8))

        self.lbl_log_header = ctk.CTkLabel(
            log_header, text=self.t["log_header"],
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color=COLOR_MUTED
        )
        self.lbl_log_header.pack(side="left")

        self.btn_clear = ctk.CTkButton(
            log_header, text=self.t["clear"], width=80, height=26,
            fg_color="transparent", border_width=1,
            border_color=COLOR_BORDER, text_color=COLOR_TEXT_DIM,
            hover_color=COLOR_CARD_HOVER, corner_radius=8,
            command=self._clear_log
        )
        self.btn_clear.pack(side="right")

        self.log_box = ctk.CTkTextbox(
            log_card, fg_color="#0a0d14", text_color=COLOR_TEXT,
            font=ctk.CTkFont(family="Consolas", size=12),
            corner_radius=10, wrap="word",
            border_width=1, border_color=COLOR_BORDER
        )
        self.log_box.pack(fill="both", expand=True, padx=14, pady=(0, 10))
        self.log_box.configure(state="disabled")

        # Footer con autor
        self.lbl_footer = ctk.CTkLabel(
            main, text=self.t["footer"],
            font=ctk.CTkFont(size=11),
            text_color=COLOR_MUTED
        )
        self.lbl_footer.pack(anchor="e", pady=(4, 0))

    def _on_lang_switch(self, new_lang):
        if new_lang == self.lang:
            return
        self.lang = new_lang
        save_lang(new_lang)
        self.t = TRANSLATIONS[self.lang]
        self._apply_lang()
        self.refresh_activation_status()

    def _apply_lang(self):
        t = self.t
        self.title(t["title"])
        self.lbl_title.configure(text="⚙  " + t["title"])
        self.lbl_subtitle.configure(text=t["subtitle"])
        self.badge.configure(text=t["admin"] if is_admin() else t["no_admin"])
        self.lbl_status_header.configure(text=t["status_header"])
        self.btn_refresh.configure(text=t["refresh"])
        self.lbl_steps_header.configure(text=t["steps_header"])
        self.lbl_log_header.configure(text=t["log_header"])
        self.btn_clear.configure(text=t["clear"])
        self.lbl_footer.configure(text=t["footer"])
        for card, tk, sk in self.cards:
            card.update_text(t[tk], t[sk])
        self.lang_switch.set_state(self.lang)

    def refresh_activation_status(self):
        def task():
            info = detect_activation_status()
            self.after(0, lambda: self._update_status_ui(info))
        threading.Thread(target=task, daemon=True).start()

    def _update_status_ui(self, info):
        t = self.t
        kind = info["status_kind"]

        if kind == "legal":
            self.lbl_status_main.configure(
                text=t["activated_legal"], text_color=COLOR_SUCCESS
            )
            legal_text = t["legal"]
            legal_short = t["legal_short"]
        elif kind == "not_legal_active":
            self.lbl_status_main.configure(
                text=t["activated_not_legal"], text_color=COLOR_GRAY_OK_TEXT
            )
            legal_text = t["hwid_not_legal"]
            legal_short = t["not_legal_short"]
        else:
            self.lbl_status_main.configure(
                text=t["not_activated"], text_color=COLOR_DANGER
            )
            legal_text = t["not_legal"]
            legal_short = t["not_legal_short"]

        ch = info["channel"]
        key = info["partial_key"]

        self.pill_channel.configure(text=f"{t['channel']}: {ch}")
        self.pill_key.configure(text=f"{t['key']}: {key}")

        if kind == "legal":
            self.pill_legal.configure(
                text=legal_text, fg_color=COLOR_SUCCESS, text_color="#052e16"
            )
        elif kind == "not_legal_active":
            self.pill_legal.configure(
                text=legal_text, fg_color=COLOR_GRAY_OK, text_color="#ffffff"
            )
        else:
            self.pill_legal.configure(
                text=legal_text, fg_color=COLOR_DANGER, text_color="#ffffff"
            )

        self._log(
            f"{t['status_header'].title()}: "
            f"{'OK' if info['activated'] else 'NO'} | "
            f"{t['channel']}: {ch} | {t['key']}: {key} | {legal_short}",
            "ok" if kind == "legal" else ("info" if kind == "not_legal_active" else "err")
        )

    def _log(self, msg, level="info"):
        prefix = {"info": "•", "ok": "✓", "warn": "!", "err": "✗"}[level]
        self.log_box.configure(state="normal")
        self.log_box.insert("end", f"{prefix}  {msg}\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")

    def _clear_log(self):
        self.log_box.configure(state="normal")
        self.log_box.delete("1.0", "end")
        self.log_box.configure(state="disabled")

    def _run_task(self, label, func):
        t = self.t
        if self._busy:
            self._log(t["task_running"], "warn")
            return
        if not is_admin():
            self._log(t["need_admin"], "err")
            if messagebox.askyesno(t["perm_title"], t["restart_admin_q"]):
                relaunch_as_admin()
            return

        self._busy = True
        self.progress.set(0)
        self._log(label, "info")

        def worker():
            try:
                func()
            except Exception as e:
                self._log(t["error"].format(e), "err")
            finally:
                self._busy = False
                self.progress.set(1)

        threading.Thread(target=worker, daemon=True).start()

    def _run_mas(self, switch, log_label, confirm_text):
        t = self.t
        if not messagebox.askyesno(t["confirm"], confirm_text):
            return
        def task():
            script = obtener_mas_script()
            if not script:
                self._log(t["mas_missing"], "err")
                return
            self._log(log_label, "info")
            tmp_script = os.path.join(
                os.environ.get("TEMP", "C:\\Windows\\Temp"), "MAS_AIO.cmd"
            )
            try:
                shutil.copy2(script, tmp_script)
            except Exception as e:
                self._log(t["mas_fail"].format(str(e)), "err")
                return
            self._log(t["mas_wait"], "info")
            cmd = f'start "" /wait cmd.exe /c ""{tmp_script}" {switch}"'
            try:
                subprocess.run(cmd, shell=True, check=False)
            except Exception as e:
                self._log(t["mas_fail"].format(str(e)), "err")
                return
            self._log(t["mas_opened"], "ok")
            self.refresh_activation_status()
        self._run_task("→ " + log_label, task)

    def step_restore(self):
        t = self.t
        def task():
            self._log(t["restore_enabling"], "info")
            run_cmd('powershell -NoProfile -Command "Enable-ComputerRestore -Drive C:\\"')
            self._log(t["restore_creating"], "info")
            code, out = run_cmd(
                'powershell -NoProfile -Command "Checkpoint-Computer '
                '-Description \'Antes de actualizar a Windows Pro\' '
                '-RestorePointType MODIFY_SETTINGS"'
            )
            if code == 0:
                self._log(t["restore_ok"], "ok")
            else:
                self._log(t["restore_fail"].format(out.strip()[:200]), "err")
        self._run_task("→ " + t["step1_title"], task)

    def step_check(self):
        t = self.t
        def task():
            self._log(t["check_edition"], "info")
            code, out = run_cmd(
                'powershell -NoProfile -Command "(Get-CimInstance Win32_OperatingSystem).Caption"'
            )
            self._log(t["edition"].format(out.strip()), "ok")
            self._log(t["check_targets"], "info")
            code, out = run_cmd("DISM /online /Get-TargetEditions")
            if "Professional" in out:
                self._log(t["can_upgrade"], "ok")
            else:
                self._log(t["cannot_upgrade"], "warn")
        self._run_task("→ " + t["step2_title"], task)

    def step_upgrade(self):
        t = self.t
        if not messagebox.askyesno(t["confirm"], t["upgrade_q"]):
            return
        def task():
            self._log(t["prep_services"], "info")
            run_cmd('sc config LicenseManager start= auto & net start LicenseManager')
            run_cmd('sc config wuauserv start= auto & net start wuauserv')
            self._log(t["launching_changepk"], "info")
            self._log(t["changepk_warn"], "warn")
            run_cmd('changepk.exe /productkey VK7JG-NPHTM-C97JM-9MPGT-3V66T')
            self._log(t["upgrade_done"], "ok")
        self._run_task("→ " + t["step3_title"], task)

    def step_kms(self):
        t = self.t
        if not messagebox.askyesno(t["confirm"], t["kms_q"]):
            return
        def task():
            self._log(t["apply_key"], "info")
            run_cmd(
                'cscript //nologo C:\\Windows\\System32\\slmgr.vbs /ipk '
                'W269N-WFGWX-YVC9B-4J6C9-T83GX'
            )
            self._log(t["config_kms"], "info")
            run_cmd(
                'cscript //nologo C:\\Windows\\System32\\slmgr.vbs /skms kms8.msguides.com'
            )
            self._log(t["request_act"], "info")
            code, out = run_cmd(
                'cscript //nologo C:\\Windows\\System32\\slmgr.vbs /ato'
            )
            self._log(out.strip()[:400], "ok" if code == 0 else "warn")
            self._log(t["updating_status"], "info")
            self.refresh_activation_status()
        self._run_task("→ " + t["step4_title"], task)

    def step_hwid(self):
        t = self.t
        self._run_mas("/HWID", t["launching_mas"], t["hwid_q"])

    def step_status(self):
        t = self.t
        def task():
            info = detect_activation_status()
            self.after(0, lambda: self._update_status_ui(info))
            self._log(t["status_full"], "info")
            for line in info["raw"].splitlines():
                if line.strip():
                    self._log("   " + line.strip(), "info")
        self._run_task("→ " + t["step6_title"], task)

    def step_office(self):
        t = self.t
        self._run_mas("/Ohook", t["launching_ohook"], t["office_q"])


if __name__ == "__main__":
    try:
        obtener_icono()
    except Exception:
        pass

    if not is_admin():
        lang = load_lang()
        t = TRANSLATIONS[lang]
        if messagebox.askyesno(
            t["perm_title"],
            f"{t['need_admin']}\n{t['restart_admin_q']}"
        ):
            relaunch_as_admin()

    app = App()
    app.mainloop()