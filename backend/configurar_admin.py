"""Configura las credenciales locales sin guardarlas en el repositorio."""
import getpass
import json
import os
import secrets
import stat
import tempfile
import warnings
from pathlib import Path

from werkzeug.security import generate_password_hash

AUTH_FILE = Path.home() / '.gymsparta-local-auth.json'
ADMIN_USERNAME = 'Nevis Jayer'
REQUIRED_KEYS = ('ADMIN_USERNAME', 'ADMIN_PASSWORD_HASH', 'SECRET_KEY')


def load_local_settings():
    if not AUTH_FILE.is_file():
        raise SystemExit('Primero ejecuta: python configurar_admin.py')
    if stat.S_IMODE(AUTH_FILE.stat().st_mode) & 0o077:
        raise SystemExit('La configuración debe ser privada. Ejecuta chmod 600 ~/.gymsparta-local-auth.json')
    try:
        data = json.loads(AUTH_FILE.read_text())
        settings = {key: data[key] for key in REQUIRED_KEYS}
    except (OSError, ValueError, KeyError, TypeError):
        raise SystemExit('Configuración inválida. Vuelve a ejecutar python configurar_admin.py') from None
    if not all(isinstance(value, str) and value for value in settings.values()):
        raise SystemExit('Configuración inválida. Vuelve a ejecutar python configurar_admin.py')
    return settings


def configure():
    # Si la terminal no permite entrada oculta, no solicitar la contraseña en claro.
    warnings.simplefilter('error', getpass.GetPassWarning)
    print(f'Usuario: {ADMIN_USERNAME}')
    try:
        password = getpass.getpass('Nueva contraseña (mínimo 16 caracteres): ')
        confirm = getpass.getpass('Confirmar contraseña: ')
    except getpass.GetPassWarning:
        raise SystemExit('Usa una terminal interactiva que permita ocultar la contraseña.') from None
    if len(password) < 16 or not password.strip() or password != confirm:
        raise SystemExit('Contraseña demasiado corta o confirmación diferente. No se guardó ningún cambio.')
    settings = {
        'ADMIN_USERNAME': ADMIN_USERNAME,
        'ADMIN_PASSWORD_HASH': generate_password_hash(password),
        # Rotar la clave de sesión invalida las sesiones locales anteriores.
        'SECRET_KEY': secrets.token_hex(32),
    }
    # El archivo temporal se crea con permisos privados y se reemplaza de forma atómica.
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', dir=AUTH_FILE.parent, prefix='.gymsparta-auth-', delete=False) as file:
            tmp_path = Path(file.name)
            os.fchmod(file.fileno(), 0o600)
            json.dump(settings, file)
            file.flush()
            os.fsync(file.fileno())
        os.replace(tmp_path, AUTH_FILE)
    finally:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink()
    print('Credenciales locales configuradas. Inicia el backend con python run.py.')


if __name__ == '__main__':
    configure()
