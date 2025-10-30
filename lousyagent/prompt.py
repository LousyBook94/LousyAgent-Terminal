"""Prompt styling utilities for LousyAgent Terminal"""
import platform


def get_prompt_style():
    """Get the appropriate prompt style based on system"""
    system = platform.system()
    if system == "Windows":
        return "[bold cyan]> [/bold cyan]"
    else:
        return "[bold green]> [/bold green]"


def get_command_prompt():
    """Get a complete command prompt with system info"""
    prompt_style = get_prompt_style()
    system = platform.system()
    
    if system == "Windows":
        return f"\n{prompt_style}"
    else:
        return f"\n{prompt_style}"