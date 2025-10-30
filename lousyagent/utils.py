"""Utility functions for LousyAgent Terminal"""
import os
import sys
import platform


def clear_screen():
    """Clear the terminal screen completely and reset all state"""
    system = platform.system()
    
    # Clear the actual terminal first
    if system == "Windows":
        os.system('cls')
    else:
        os.system('clear')
    
    # Flush stdout to ensure the clear command takes effect
    sys.stdout.flush()


def get_system_info():
    """Get basic system information"""
    return {
        'system': platform.system(),
        'platform': platform.platform(),
        'architecture': platform.architecture()[0]
    }