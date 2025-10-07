import os
import paramiko
import logging as log
import sys
sys.stdout.reconfigure(encoding='utf-8')

class RemoteServiceManager:
    def __init__(self, server_ip=None, search_directory=None, username=None, password=None):
        self.server_ip = server_ip or os.getenv("WIN_HOST")
        self.search_directory = "reinicio-servicios-windows"
        self.username = username or os.getenv("WIN_USERNAME")
        self.password = password or os.getenv("WIN_PASSWORD")
        log.basicConfig(level=log.INFO)
    
    def connect_ssh(self):
        # Establece la conexión SSH con el servidor remoto
        try:
            log.info(f"Connecting to {self.server_ip} via SSH...")
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(self.server_ip, username=self.username, password=self.password)
            log.info("SSH connection established successfully.")
            return ssh
        except paramiko.AuthenticationException:
            log.error("SSH authentication failed.")
        except Exception as e:
            log.error(f"SSH connection error: {e}")
        return None

    def execute_ssh_command(self, ssh, command):
        # Ejecuta un comando en la máquina remota
        try:
            log.info(f"Executing command on {self.server_ip}: {command}")
            stdin, stdout, stderr = ssh.exec_command(command)
            output = stdout.read().decode('utf-8', errors='replace')
            error = stderr.read().decode('utf-8', errors='replace')
            
            if error:
                log.error(f"Error executing command: {error}")
                return None
            log.info(f"Command output: {output}")
            return output
        except Exception as e:
            log.error(f"Error executing SSH command: {e}")
            return None

    def manage_service(self, ssh, service_name):
        # Detener y reiniciar el servicio en la máquina remota usando SSH
        stop_cmd = f"powershell Stop-Service -Name '{service_name}' -ErrorAction Stop"
        start_cmd = f"powershell Start-Service -Name '{service_name}' -ErrorAction Stop"
        
        # Detener el servicio
        log.info(f"Stopping service '{service_name}'...")
        self.execute_ssh_command(ssh, stop_cmd)

        # Iniciar el servicio
        log.info(f"Starting service '{service_name}'...")
        self.execute_ssh_command(ssh, start_cmd)

    def search_services(self, ssh, prefix):
        # Busca los servicios que comienzan con el prefijo proporcionado
        search_cmd = f"powershell Get-Service | Where-Object {{$_.DisplayName -like '{prefix}*'}} | Select-Object -Property DisplayName,Status"
        log.info(f"Searching for services starting with '{prefix}'...")
        services = self.execute_ssh_command(ssh, search_cmd)
        if services:
            log.info(f"Services found:\n{services}")
        else:
            log.info("No services found starting with that prefix.")

    def run(self):
        # Conectar por SSH y gestionar servicios
        ssh = self.connect_ssh()
        if ssh:
            # Buscar servicios que comienzan por "Servicio"
            self.search_services(ssh, "Servicio")
            
            # Administrar el servicio"
            self.manage_service(ssh, "Indicar nombre del servicio a reiniciar")
            
            # Cerrar la conexión SSH
            ssh.close()
        else:
            log.error("Failed to establish SSH connection.")

# Crear una instancia y ejecutar el script
manager = RemoteServiceManager()
manager.run()
