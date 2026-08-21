"""Core Agent class for task execution"""

import os
import subprocess
import asyncio
from typing import Any, Dict, List, Optional
from pathlib import Path
import json
from datetime import datetime


class AIAgent:
    """AI Agent that can execute tasks with file management and script execution"""

    def __init__(self, name: str = "TaskExecutor", workspace: str = "./workspace"):
        """
        Initialize the AI Agent
        
        Args:
            name: Name of the agent
            workspace: Working directory for the agent
        """
        self.name = name
        self.workspace = Path(workspace)
        self.workspace.mkdir(parents=True, exist_ok=True)
        self.task_history: List[Dict[str, Any]] = []
        self.current_task: Optional[Dict[str, Any]] = None

    def log_task(self, task: Dict[str, Any], status: str, result: Any = None):
        """Log task execution"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "task_name": task.get("name", "Unknown"),
            "status": status,
            "result": result
        }
        self.task_history.append(log_entry)
        print(f"[{self.name}] {status}: {task.get('name', 'Unknown')}")

    # ==================== FILE MANAGEMENT ====================
    
    def read_file(self, file_path: str) -> Optional[str]:
        """
        Read a file
        
        Args:
            file_path: Path to the file
            
        Returns:
            File contents or None if error
        """
        try:
            full_path = self.workspace / file_path
            if not full_path.exists():
                print(f"❌ File not found: {file_path}")
                return None
            
            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"✅ File read: {file_path}")
            return content
        except Exception as e:
            print(f"❌ Error reading file: {e}")
            return None

    def write_file(self, file_path: str, content: str, overwrite: bool = False) -> bool:
        """
        Write to a file
        
        Args:
            file_path: Path to the file
            content: Content to write
            overwrite: Whether to overwrite existing file
            
        Returns:
            Success status
        """
        try:
            full_path = self.workspace / file_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            
            if full_path.exists() and not overwrite:
                print(f"❌ File already exists: {file_path}")
                return False
            
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ File written: {file_path}")
            return True
        except Exception as e:
            print(f"❌ Error writing file: {e}")
            return False

    def delete_file(self, file_path: str) -> bool:
        """
        Delete a file
        
        Args:
            file_path: Path to the file
            
        Returns:
            Success status
        """
        try:
            full_path = self.workspace / file_path
            if not full_path.exists():
                print(f"❌ File not found: {file_path}")
                return False
            
            full_path.unlink()
            print(f"✅ File deleted: {file_path}")
            return True
        except Exception as e:
            print(f"❌ Error deleting file: {e}")
            return False

    def list_files(self, directory: str = ".") -> List[str]:
        """
        List files in a directory
        
        Args:
            directory: Directory path
            
        Returns:
            List of file paths
        """
        try:
            full_path = self.workspace / directory
            if not full_path.exists():
                print(f"❌ Directory not found: {directory}")
                return []
            
            files = [str(p.relative_to(self.workspace)) for p in full_path.rglob("*") if p.is_file()]
            print(f"✅ Listed {len(files)} files in {directory}")
            return files
        except Exception as e:
            print(f"❌ Error listing files: {e}")
            return []

    # ==================== SCRIPT & APPLICATION EXECUTION ====================
    
    def run_script(self, script_path: str, args: Optional[List[str]] = None, 
                   timeout: int = 30) -> Dict[str, Any]:
        """
        Run a script file
        
        Args:
            script_path: Path to the script
            args: Arguments to pass to the script
            timeout: Timeout in seconds
            
        Returns:
            Execution result
        """
        try:
            full_path = self.workspace / script_path
            if not full_path.exists():
                return {
                    "success": False,
                    "error": f"Script not found: {script_path}",
                    "output": None,
                    "exit_code": -1
                }
            
            command = ["python", str(full_path)] if script_path.endswith(".py") else [str(full_path)]
            if args:
                command.extend(args)
            
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=self.workspace
            )
            
            success = result.returncode == 0
            print(f"{'✅' if success else '❌'} Script executed: {script_path}")
            
            return {
                "success": success,
                "output": result.stdout,
                "error": result.stderr,
                "exit_code": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": f"Script timeout after {timeout}s",
                "output": None,
                "exit_code": -1
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "output": None,
                "exit_code": -1
            }

    def execute_command(self, command: str, timeout: int = 30) -> Dict[str, Any]:
        """
        Execute a shell command
        
        Args:
            command: Command to execute
            timeout: Timeout in seconds
            
        Returns:
            Execution result
        """
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=timeout,
                cwd=self.workspace
            )
            
            success = result.returncode == 0
            print(f"{'✅' if success else '❌'} Command executed: {command[:50]}...")
            
            return {
                "success": success,
                "output": result.stdout,
                "error": result.stderr,
                "exit_code": result.returncode,
                "command": command
            }
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": f"Command timeout after {timeout}s",
                "output": None,
                "exit_code": -1,
                "command": command
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "output": None,
                "exit_code": -1,
                "command": command
            }

    # ==================== TASK EXECUTION ====================
    
    def execute_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a task
        
        Args:
            task: Task definition with 'name', 'type', and 'params'
            
        Returns:
            Task result
        """
        self.current_task = task
        task_type = task.get("type", "unknown")
        
        try:
            if task_type == "read_file":
                content = self.read_file(task["params"]["path"])
                result = {"content": content}
                self.log_task(task, "SUCCESS", result)
                return result
            
            elif task_type == "write_file":
                success = self.write_file(
                    task["params"]["path"],
                    task["params"]["content"],
                    task["params"].get("overwrite", False)
                )
                result = {"success": success}
                self.log_task(task, "SUCCESS" if success else "FAILED", result)
                return result
            
            elif task_type == "delete_file":
                success = self.delete_file(task["params"]["path"])
                result = {"success": success}
                self.log_task(task, "SUCCESS" if success else "FAILED", result)
                return result
            
            elif task_type == "list_files":
                files = self.list_files(task["params"].get("directory", "."))
                result = {"files": files}
                self.log_task(task, "SUCCESS", result)
                return result
            
            elif task_type == "run_script":
                result = self.run_script(
                    task["params"]["path"],
                    task["params"].get("args"),
                    task["params"].get("timeout", 30)
                )
                self.log_task(task, "SUCCESS" if result["success"] else "FAILED", result)
                return result
            
            elif task_type == "execute_command":
                result = self.execute_command(
                    task["params"]["command"],
                    task["params"].get("timeout", 30)
                )
                self.log_task(task, "SUCCESS" if result["success"] else "FAILED", result)
                return result
            
            else:
                error = f"Unknown task type: {task_type}"
                self.log_task(task, "FAILED", error)
                return {"success": False, "error": error}
        
        except Exception as e:
            error = str(e)
            self.log_task(task, "ERROR", error)
            return {"success": False, "error": error}

    def execute_task_batch(self, tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Execute multiple tasks sequentially
        
        Args:
            tasks: List of task definitions
            
        Returns:
            List of results
        """
        results = []
        for task in tasks:
            result = self.execute_task(task)
            results.append(result)
        return results

    def get_task_history(self) -> List[Dict[str, Any]]:
        """Get the task execution history"""
        return self.task_history

    def clear_task_history(self):
        """Clear the task execution history"""
        self.task_history = []
