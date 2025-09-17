# Common Tools Manager User Guide

[中文版本](README_CN.md)

## Introduction

The Common Tools Manager is a command-line tool based on Python and SQLite3 designed to manage frequently used tools and their usage records. It can:

1. Store tool information (name, path, description, version, usage count, last used time)
2. Record working directories
3. Save command history
4. Quickly access recently used tools and directories

## Project Structure

```
常用tools/
├── tool_manager/              # Tools manager package
│   ├── __init__.py           # Package initialization file
│   ├── __main__.py           # Package main entry
│   ├── db_manager.py         # Database management module
│   ├── command_executor.py   # Command execution module
│   ├── display.py            # Display module
│   └── main.py               # Main program module
├── templates/                # Web interface templates
│   ├── index.html           # Home page
│   ├── tools.html           # Tools management page
│   ├── directories.html     # Directories management page
│   └── commands.html        # Commands management page
├── static/                   # Web static resources
│   ├── css/                 # CSS style files
│   │   └── style.css       # Custom styles
│   └── js/                  # JavaScript files
│       ├── tools.js        # Tools management script
│       ├── directories.js   # Directories management script
│       └── commands.js     # Commands management script
├── run_tool_manager.py       # Command-line startup script
├── web_app.py                # Web application main file
├── start_tool_manager.bat    # Command-line startup batch file
├── start_web_app.bat         # Web interface startup batch file
├── tool_manager.py           # Original version tools manager
└── tool_manager_simple.py    # Simplified version tools manager
```

## Database Structure

The tools manager uses an SQLite3 database to store the following information:

1. **tools table** - Stores tool information:
   - id: Tool ID
   - name: Tool name
   - path: Tool path
   - description: Tool description
   - version: Tool version
   - usage_count: Usage count
   - last_used: Last used time

2. **directories table** - Stores directory information:
   - id: Directory ID
   - path: Directory path
   - description: Directory description

3. **commands table** - Stores command history:
   - id: Command ID
   - tool_id: Tool ID (foreign key)
   - directory_id: Directory ID (foreign key)
   - command: Command content
   - executed_at: Execution time

## Module Descriptions

### db_manager.py
Responsible for database operations, including:
- Initializing database tables
- CRUD operations for tools, directories, and commands
- Search and sorting functions

### command_executor.py
Responsible for command execution functionality:
- Executing commands in specified directories
- Capturing command output and errors
- Handling directory switching

### display.py
Responsible for display functionality:
- Displaying tool lists
- Displaying directory lists
- Displaying command history

### main.py
Main program logic:
- User interaction flow
- Tool selection processing
- Directory selection processing
- Command execution flow

## Usage

### Command-Line Interface

#### Starting the Tool

Run in command line:

```bash
python run_tool_manager.py
```

Or double-click [start_tool_manager.bat](file:///d:/project/python/%E5%B8%B8%E7%94%A8tools/start_tool_manager.bat) on Windows

#### Main Features

1. **View Recently Used Tools**
   - Automatically displays the 10 most recently used tools upon startup
   - Sorted by usage count and last used time

2. **Select Tools**
   - Enter tool number to select directly
   - Enter keywords to search tools fuzzily

3. **Select Working Directory**
   - Displays recently used directories for the tool
   - Enter directory number to select
   - Enter a new directory path to create and use a new directory

4. **Execute Commands**
   - Displays recently executed commands in that directory
   - Enter a new command to execute
   - Press Enter to use the tool's default path as the command

### Web Interface

#### Starting the Web Interface

Run in command line:

```bash
python web_app.py
```

Or double-click [start_web_app.bat](file:///d:/project/python/%E5%B8%B8%E7%94%A8tools/start_web_app.bat) on Windows

After starting, access in browser: http://127.0.0.1:5000

#### Web Interface Features

1. **Home Page** - Provides system overview and navigation
2. **Tools Management** - Add, edit, delete tool information
3. **Directories Management** - Manage common working directories
4. **Commands Management** - View and clean command history

### Example Operation Flow

1. Run the program
2. View the tool list and enter the number to select a tool (e.g., enter "1" to select the first tool)
3. View the directory list, enter the number to select a directory or enter a new path
4. View command history, enter a new command or press Enter to use the default command
5. Confirm to execute the command

## Default Tools

On first run, the program will automatically add the following example tools:

- Python (python)
- Git (git)
- Dir (dir) - Windows directory listing command
- Echo (echo) - Display message command

## Adding New Tools

You can add new tools by directly editing the database or adding code in the program:

```python
db_manager.add_tool("Tool Name", "Tool Path", "Tool Description", "Version")
```

## Notes

1. Tool paths can be full paths or commands in the system PATH
2. Directory paths must exist, or the program will ask whether to create them
3. Commands will be executed in the specified directory
4. All operations will be recorded in the database for quick access next time

## Database File

The program will create a `tools.db` file in the same directory to store all data.
If you need to reset the data, you can delete this file, and the program will automatically recreate it.