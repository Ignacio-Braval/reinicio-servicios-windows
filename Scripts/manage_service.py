import subprocess
import os
import logging as log

class RemoteFileManager:
    """
    Clase para gestionar la conexión remota a servidores Windows y ejecutar scripts de mantenimiento.
    """

    def __init__(self, server_ip=None, username=None, password=None):
        # Carga los valores desde variables de entorno para evitar credenciales en el código
        self.server_ip = server_ip or os.getenv("WIN_HOST")
        self.username = username or os.getenv("WIN_USERNAME")
        self.password = password or os.getenv("WIN_PASSWORD")
        log.basicConfig(level=log.INFO, format='[%(asctime)s] %(levelname)s: %(message)s')

    def connect_remote_drive(self, drive_letter):
        """
        Conecta una unidad remota al servidor Windows.
        Utiliza credenciales seguras almacenadas en variables de entorno.
        """
        remote_location = f"\\\\{self.server_ip}\\{drive_letter}$"
        # Por seguridad, no mostramos la contraseña en logs
        cmd = f"net use {remote_location} /user:{self.username} *****"
        log.info(f"Connecting to remote drive: {remote_location}")

        result = subprocess.run(
            f"net use {remote_location} /user:{self.username} {self.password}",
            shell=True,
            capture_output=True
        )

        if result.returncode != 0:
            log.error(f"Error connecting to {drive_letter}: {result.stderr.decode()}")
            return None

        log.info(f"Connection established to {remote_location}")
        return remote_location

    def copy_and_execute_commands(self, drive_letter):
        """
        Copia un script PowerShell al servidor remoto y lo ejecuta.
        Ideal para tareas como reinicio de servicios o mantenimiento automatizado.
        """
        remote_location = self.connect_remote_drive(drive_letter)
        if not remote_location:
            return

        # Rutas de ejemplo — ajustar según la estructura del entorno real
        remote_file_path = os.path.join(remote_location, "demo-reinicio\\Comandos.ps1")
        local_file_path = os.path.join(os.getcwd(), "Scripts", "Comandos-demo.ps1")

        try:
            # Copiar el script PowerShell
            copy_cmd = f'copy "{local_file_path}" "{remote_file_path}"'
            log.info("Copying PowerShell script to remote server...")
            result = subprocess.run(copy_cmd, shell=True, capture_output=True, text=True)
            if result.returncode != 0:
                log.error(f"Error copying file: {result.stderr}")
                return
            log.info("Script copied successfully.")

            # Ejecutar el script remoto
            execute_cmd = f'powershell -ExecutionPolicy Bypass -File "{remote_file_path}"'
            log.info(f"Executing PowerShell script on remote server...")
            result = subprocess.run(execute_cmd, shell=True, capture_output=True, text=True, encoding='utf-8')

            if result.returncode != 0:
                log.error(f"Error executing script: {result.stderr}")
            else:
                log.info(f"Script executed successfully:\n{result.stdout}")

        except Exception as e:
            log.error(f"Unexpected error: {e}")

if __name__ == "__main__":
    # Parámetros de ejemplo — los valores reales deben venir de variables de entorno o configuración externa
    server_ip = os.getenv("WIN_HOST", "192.168.0.100")  # Ejemplo genérico
    drive_letter = "D"

    manager = RemoteFileManager(server_ip=server_ip)
    manager.copy_and_execute_commands(drive_letter)
