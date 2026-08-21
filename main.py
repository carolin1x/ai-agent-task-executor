"""Main entry point for the AI Agent"""

import json
from agent.core import AIAgent


def main():
    """Main function to demonstrate agent capabilities"""
    
    # Initialize the agent
    agent = AIAgent(name="TaskExecutor", workspace="./workspace")
    
    print("="*60)
    print(f"🤖 {agent.name} - AI Task Executor")
    print("="*60)
    
    # Example tasks
    tasks = [
        {
            "name": "Create README",
            "type": "write_file",
            "params": {
                "path": "README.md",
                "content": """# AI Agent Task Executor

A powerful AI agent for executing tasks with file management, script execution, and command processing.

## Features
- 📁 File Management (read, write, delete, list)
- 🔧 Script Execution (Python scripts)
- 💻 Command Execution (shell commands)
- 📋 Task Batching
- 📊 Task History Tracking

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the agent:
```bash
python main.py
```

## Usage

See examples in `main.py` for different task types.
""",
                "overwrite": True
            }
        },
        {
            "name": "Create example script",
            "type": "write_file",
            "params": {
                "path": "scripts/hello.py",
                "content": """#!/usr/bin/env python3
\"\"\"Example script\"\"\"

def main():
    print("Hello from AI Agent!")
    print("This is an example script.")

if __name__ == "__main__":
    main()
""",
                "overwrite": True
            }
        },
        {
            "name": "List workspace files",
            "type": "list_files",
            "params": {
                "directory": "."
            }
        }
    ]
    
    # Execute tasks
    print("\n📋 Executing tasks...\n")
    results = agent.execute_task_batch(tasks)
    
    # Display results
    print("\n" + "="*60)
    print("📊 TASK RESULTS")
    print("="*60)
    for i, result in enumerate(results, 1):
        print(f"\nTask {i}:")
        print(json.dumps(result, indent=2))
    
    # Display task history
    print("\n" + "="*60)
    print("📜 TASK HISTORY")
    print("="*60)
    history = agent.get_task_history()
    for entry in history:
        print(f"[{entry['timestamp']}] {entry['status']}: {entry['task_name']}")
    
    print("\n" + "="*60)
    print("✅ Agent execution completed!")
    print("="*60)


if __name__ == "__main__":
    main()
