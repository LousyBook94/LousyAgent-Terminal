"""UI components for LousyAgent Terminal"""
import platform
import threading
import time
import shutil
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.text import Text
from rich import box


class UI:
    def __init__(self, console=None):
        self.console = console or Console()
        self.stored_panels = []  # Store panel data as tuples: (content, title_text, style, box, padding)
        self.last_terminal_size = shutil.get_terminal_size()
        self.resize_lock = threading.Lock()
        self.resize_thread = None
        self.current_prompt_active = False  # Track if we're currently waiting for input
        
    def start_resize_monitoring(self):
        """Start monitoring for terminal resize events"""
        def monitor_resize():
            """Poll for terminal size changes"""
            while True:
                try:
                    current_size = shutil.get_terminal_size()
                    with self.resize_lock:
                        if current_size != self.last_terminal_size:
                            self.last_terminal_size = current_size
                            # Always redraw on resize to fix layout
                            self.redraw_all_panels()
                    time.sleep(0.5)  # Slow down to avoid too frequent redraws
                except:
                    time.sleep(1.0)  # Slow down on errors
        
        if self.resize_thread is None or not self.resize_thread.is_alive():
            self.resize_thread = threading.Thread(target=monitor_resize, daemon=True)
            self.resize_thread.start()
    
    def stop_resize_monitoring(self):
        """Stop the resize monitoring thread"""
        # Note: Daemon threads will be terminated when main program exits
        pass
    
    def redraw_all_panels(self):
        """Redraw all stored panels to fit the new terminal size"""
        try:
            # Import and use the same clear screen function that works
            from .utils import clear_screen
            
            # Clear screen completely (same way as cls command)
            clear_screen()
            
            # Rebuild and print each stored panel from its data
            for panel_data in self.stored_panels:
                content, title, border_style, box_type, padding, subtitle = panel_data
                
                # Handle command input panels specially
                if content == "COMMAND_INPUT":
                    # Print the command input (title is a markup string)
                    self.console.print(title)
                    self.console.print()  # Add spacing like original
                else:
                    # Handle regular output panels
                    panel = Panel(
                        content,
                        title=title,
                        border_style=border_style,
                        box=box_type,
                        padding=padding,
                        subtitle=subtitle
                    )
                    self.console.print(panel)
                    self.console.print()
            
            # Always restore the current prompt line after redraw
            from .prompt import get_prompt_style
            prompt_style = get_prompt_style()
            # Print the prompt (consistent with terminal.py)
            self.console.print(f"\n{prompt_style}", end="")
            
        except Exception as e:
            self.console.print(f"[red]Resize error: {e}[/red]")
    
    def store_panel(self, panel_data):
        """Store panel data for redrawing on resize"""
        with self.resize_lock:
            self.stored_panels.append(panel_data)
    
    def store_command_for_resize(self, command):
        """Store command input for redraw during resize"""
        from .prompt import get_prompt_style
        prompt_style = get_prompt_style()
        # Store as markup string for proper rendering during resize (prompt already has space)
        command_line = f"{prompt_style}{command}"
        self.store_panel(("COMMAND_INPUT", command_line, None, None, None, None))
    
    def clear_stored_panels(self):
        """Clear stored panels (e.g., when starting fresh)"""
        with self.resize_lock:
            self.stored_panels.clear()
    
    def display_welcome_badge(self):
        """Display a beautiful welcome badge"""
        badge_text = Text()
        badge_text.append("🔹 ", style="bold blue")
        badge_text.append("LOUSYAGENT TERMINAL", style="bold white")
        badge_text.append(" 🔹", style="bold blue")
        
        subtitle = Text()
        subtitle.append(f"Platform: {platform.system()}", style="dim")
        subtitle.append(" | ", style="dim")
        subtitle.append("Type 'exit' or 'quit' to close", style="dim")
        
        welcome_panel = Panel(
            badge_text,
            subtitle=subtitle,
            border_style="blue",
            box=box.DOUBLE,
            padding=(1, 2)
        )
        
        self.console.print(welcome_panel)
        self.console.print()
        # Store panel data as tuple: (content, title, border_style, box, padding, subtitle)
        self.store_panel((badge_text, None, "blue", box.DOUBLE, (1, 2), subtitle))
    
    def display_output(self, output, command):
        """Display command output in a styled panel"""
        if not output.strip():
            return
        
        # Create clean text output without syntax highlighting
        output_text = Text(output.strip())
        
        # Create panel with command info
        command_info = Text()
        command_info.append("➤ ", style="bold yellow")
        command_info.append(command, style="bold white")
        
        output_panel = Panel(
            output_text,
            title=command_info,
            border_style="green",
            box=box.DOUBLE,
            padding=(1, 2)
        )
        
        self.console.print(output_panel)
        # Store output panel for redraw
        self.store_panel((output_text, command_info, "green", box.DOUBLE, (1, 2), None))
    
    def display_goodbye(self):
        """Display goodbye message"""
        goodbye_panel = Panel(
            Text("Thanks for using LousyAgent Terminal! 🚀", style="bold green"),
            border_style="blue",
            box=box.DOUBLE,
            padding=(1, 2)
        )
        self.console.print(goodbye_panel)
        # Store panel data as tuple: (content, title, border_style, box, padding, subtitle)
        self.store_panel((Text("Thanks for using LousyAgent Terminal! 🚀", style="bold green"), None, "blue", box.DOUBLE, (1, 2), None))
    
    def clear_and_show_welcome(self):
        """Clear screen and display welcome badge"""
        from .utils import clear_screen
        clear_screen()
        self.clear_stored_panels()  # Clear stored panels first
        self.display_welcome_badge()