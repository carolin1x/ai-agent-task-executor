"""Examples of different task types"""

from agent.core import AIAgent
import json


def example_file_operations():
    """Example: File operations"""
    print("\n" + "="*60)
    print("FILE OPERATIONS EXAMPLES")
    print("="*60)
    
    agent = AIAgent(name="FileAgent", workspace="./workspace")
    
    tasks = [
        {
            "name": "Write sample data",
            "type": "write_file",
            "params": {
                "path": "data/sample.json",
                "content": json.dumps({"name": "AI Agent", "version": "0.1.0"}, indent=2),
                "overwrite": True
            }
        },
        {
            "name": "Read sample data",
            "type": "read_file",
            "params": {
                "path": "data/sample.json"
            }
        },
        {
            "name": "List files",
            "type": "list_files",
            "params": {
                "directory": "data"
            }
        }
    ]
    
    results = agent.execute_task_batch(tasks)
    for result in results:
        print(json.dumps(result, indent=2))


def example_script_execution():
    """Example: Script execution"""
    print("\n" + "="*60)
    print("SCRIPT EXECUTION EXAMPLES")
    print("="*60)
    
    agent = AIAgent(name="ScriptAgent", workspace="./workspace")
    
    # Create a sample script
    script_content = '''#!/usr/bin/env python3
import sys
import json

data = {"message": "Hello from script", "args": sys.argv[1:]}
print(json.dumps(data, indent=2))
'''
    
    tasks = [
        {
            "name": "Create script",
            "type": "write_file",
            "params": {
                "path": "scripts/example.py",
                "content": script_content,
                "overwrite": True
            }
        },
        {
            "name": "Run script",
            "type": "run_script",
            "params": {
                "path": "scripts/example.py",
                "args": ["arg1", "arg2"],
                "timeout": 10
            }
        }
    ]
    
    results = agent.execute_task_batch(tasks)
    for result in results:
        print(json.dumps(result, indent=2))


def example_command_execution():
    """Example: Command execution"""
    print("\n" + "="*60)
    print("COMMAND EXECUTION EXAMPLES")
    print("="*60)
    
    agent = AIAgent(name="CommandAgent", workspace="./workspace")
    
    tasks = [
        {
            "name": "Check Python version",
            "type": "execute_command",
            "params": {
                "command": "python --version",
                "timeout": 10
            }
        },
        {
            "name": "List workspace",
            "type": "execute_command",
            "params": {
                "command": "ls -la",
                "timeout": 10
            }
        }
    ]
    
    results = agent.execute_task_batch(tasks)
    for result in results:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    example_file_operations()
    example_script_execution()
    example_command_execution()
    
    print("\n" + "="*60)
    print("✅ All examples completed!")
    print("="*60)
