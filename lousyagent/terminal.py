"""Main terminal module for LousyAgent Terminal"""
import sys
from rich.console import Console
from rich.prompt import Prompt
from .ui import UI
from .command_executor import CommandExecutor
from .prompt import get_prompt_style
from .utils import clear_screen


class LousyAgentTerminal:
    def __init__(self, console=None):
        """Initialize the terminal"""
        self.console = console or Console()
        self.ui = UI(self.console)
        self.executor = CommandExecutor()
        self.running = True
        
        # Start resize monitoring
        self.ui.start_resize_monitoring()
    
    def run(self):
        """Main terminal loop"""
        self.ui.display_welcome_badge()
        
        while self.running:
            try:
                # Get user input with custom prompt (no colon)
                prompt_style = get_prompt_style()
                self.console.print(prompt_style, end="")
                command = input().strip()
                
                if command:
                    # Store command for resize redraw
                    self.ui.store_command_for_resize(command)
                    
                    # Execute command and get output
                    output = self.executor.execute_command(command)
                    
                    # Handle clear commands
                    if output == "CLEAR_COMMAND":
                        clear_screen()
                        self.ui.clear_stored_panels()  # Clear stored panels on fresh start
                        self.ui.display_welcome_badge()
                    elif output:
                        self.ui.display_output(output, command)
                    
                    # Check if we should exit
                    if self.executor.should_exit():
                        self.running = False
                        break
                        
            except KeyboardInterrupt:
                self.console.print("\n[yellow]Use 'exit' or 'quit' to close the terminal[/yellow]")
            except EOFError:
                break
        
        # Stop resize monitoring and show goodbye
        self.ui.stop_resize_monitoring()
        self.ui.display_goodbye()