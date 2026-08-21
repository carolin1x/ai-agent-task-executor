# 🤖 AI Agent Task Executor

A powerful, flexible AI agent for executing tasks with file management, script execution, and command processing capabilities.

## ✨ Features

- 📁 **File Management**: Read, write, delete, and list files
- 🔧 **Script Execution**: Run Python scripts with timeout protection
- 💻 **Command Execution**: Execute shell commands safely
- 📋 **Task Batching**: Execute multiple tasks sequentially
- 📊 **Task History**: Track all executed tasks with timestamps
- ⚙️ **Configuration**: YAML-based configuration system
- 🛡️ **Error Handling**: Comprehensive error handling and logging

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/carolin1x/ai-agent-task-executor.git
cd ai-agent-task-executor

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Run the example
python main.py
```

## 📖 Documentation

### Task Types

#### 1. Read File
```python
task = {
    "name": "Read config",
    "type": "read_file",
    "params": {
        "path": "config.txt"
    }
}
```

#### 2. Write File
```python
task = {
    "name": "Create file",
    "type": "write_file",
    "params": {
        "path": "output.txt",
        "content": "Hello World",
        "overwrite": False
    }
}
```

#### 3. Delete File
```python
task = {
    "name": "Delete file",
    "type": "delete_file",
    "params": {
        "path": "temp.txt"
    }
}
```

#### 4. List Files
```python
task = {
    "name": "List directory",
    "type": "list_files",
    "params": {
        "directory": "./src"
    }
}
```

#### 5. Run Script
```python
task = {
    "name": "Run script",
    "type": "run_script",
    "params": {
        "path": "scripts/process.py",
        "args": ["--input", "data.json"],
        "timeout": 30
    }
}
```

#### 6. Execute Command
```python
task = {
    "name": "Run command",
    "type": "execute_command",
    "params": {
        "command": "ls -la",
        "timeout": 10
    }
}
```

### Python API

```python
from agent.core import AIAgent

# Create agent instance
agent = AIAgent(name="MyAgent", workspace="./my_workspace")

# Execute single task
result = agent.execute_task({
    "name": "My Task",
    "type": "write_file",
    "params": {"path": "test.txt", "content": "Hello"}
})

# Execute multiple tasks
tasks = [...]
results = agent.execute_task_batch(tasks)

# Get task history
history = agent.get_task_history()
for entry in history:
    print(f"{entry['timestamp']}: {entry['status']} - {entry['task_name']}")
```

## 🏗️ Project Structure

```
ai-agent-task-executor/
├── agent/
│   ├── __init__.py          # Package initialization
│   └── core.py              # Core AIAgent class
├── scripts/                 # Example scripts
├── workspace/               # Default workspace directory
├── main.py                  # Example usage
├── config.yaml              # Configuration file
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## ⚙️ Configuration

Edit `config.yaml` to customize:
- Agent name and workspace
- Timeouts and retry limits
- Allowed file extensions
- Allowed script languages
- Restricted commands
- Logging settings

## 🔒 Security

- Timeout protection on all operations
- Restricted command execution
- File size limits
- Error handling and validation
- Workspace isolation

## 📝 Logging

All task executions are logged with:
- Timestamp
- Task name
- Execution status
- Result/Error information

Access logs via:
```python
history = agent.get_task_history()
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - feel free to use this project for any purpose.

## 📧 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Made with ❤️ by AI Agent Task Executor Team**
