#!/usr/bin/env python3
"""Main entry point for LousyAgent Terminal Application"""

import sys
import traceback
from pathlib import Path

# Add the current directory to Python path for imports
sys.path.insert(0, str(Path(__file__).parent))

from lousyagent import LousyAgentTerminal


def main():
    """Main application entry point"""
    try:
        print("🚀 Starting LousyAgent Terminal...")
        
        # Initialize and run the terminal
        terminal = LousyAgentTerminal()
        terminal.run()
        
    except KeyboardInterrupt:
        print("\n👋 Terminal interrupted by user. Goodbye!")
        return 0
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("\n📦 Make sure all dependencies are installed:")
        print("   pip install rich")
        return 1
    except Exception as e:
        print(f"💥 Unexpected error: {e}")
        print("\n📝 Full traceback:")
        traceback.print_exc()
        return 1
    
    print("👋 Thanks for using LousyAgent Terminal!")
    return 0


if __name__ == "__main__":
    """Entry point when running directly"""
    sys.exit(main())