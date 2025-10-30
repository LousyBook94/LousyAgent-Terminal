"""Command execution module for LousyAgent Terminal"""
import subprocess
import sys
import platform
import os


class CommandExecutor:
    def __init__(self):
        self.system = platform.system()
        self.running = True
    
    def execute_command(self, command):
        """Execute a command and return the result"""
        command = command.strip()
        
        if not command:
            return ""
        
        if command.lower() in ['exit', 'quit']:
            self.running = False
            return "Goodbye! 👋"
        
        # Handle clear commands specially
        if command.lower() in ['clear', 'cls']:
            return "CLEAR_COMMAND"
        
        try:
            # Choose the appropriate shell based on system and command
            if self.system == "Windows":
                # Use PowerShell for PowerShell commands, cmd for others
                if command.lower().startswith(('pwsh', 'powershell')):
                    shell = ['powershell', '-Command']
                else:
                    shell = ['cmd', '/c']
            else:
                shell = ['/bin/bash', '-c']
            
            # Execute the command
            result = subprocess.run(
                shell + [command] if self.system == "Windows" and not command.lower().startswith(('pwsh', 'powershell')) else [command],
                capture_output=True,
                text=True,
                timeout=30,
                cwd=os.getcwd()
            )
            
            # Combine stdout and stderr
            output = result.stdout
            if result.stderr:
                if output:
                    output += "\n" + result.stderr
                else:
                    output = result.stderr
            
            return output if output else f"Command executed successfully (exit code: {result.returncode})"
            
        except subprocess.TimeoutExpired:
            return "❌ Command timed out after 30 seconds"
        except Exception as e:
            return f"❌ Error executing command: {str(e)}"
    
    def should_exit(self):
        """Check if terminal should exit"""
        return not self.running