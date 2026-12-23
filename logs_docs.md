
# Python Logging – Size-Based and Time-Based Log Rotation

## 1. Overview

This project implements Python logging with two independent log rotation mechanisms:

1. **Size-Based Rotation** – Rotates log files when the configured maximum file size is reached.
2. **Time-Based Rotation** – Rotates log files after a configured time interval.

Both mechanisms can work simultaneously and write the same log messages into two separate files.

The implementation is loosely coupled using `.env` configuration. Clients can enable, disable, and configure either logging mechanism without modifying Python source code.

---

## 2. Project Structure

```text
logging_project/
│
├── .env
├── requirements.txt
├── logger_config.py
├── main.py
├── log_docs.md
│
└── logs/
    ├── size_based.log
    ├── size_based.log.1
    ├── size_based.log.2
    ├── time_based.log
    └── time_based.log.2026-12-22
```

### File Descriptions

| File | Purpose |
|---|---|
| `.env` | Contains logging configuration |
| `requirements.txt` | Contains project dependencies |
| `logger_config.py` | Centralized logging configuration |
| `main.py` | Application entry point and testing code |
| `log_docs.md` | Project documentation |
| `logs/` | Stores generated log files |

---

## 3. Input Files

The following files are required to run the project.

### 3.1 requirements.txt

```text
python-dotenv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3.2 .env

This file contains all configurable logging parameters.

```ini
# General configuration
LOG_LEVEL=DEBUG
LOG_DIRECTORY=logs

LOG_FORMAT=%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s

# Size-based configuration
SIZE_LOG_ENABLED=True
SIZE_LOG_FILENAME=size_based.log
SIZE_LOG_MAX_BYTES=1048576
SIZE_LOG_BACKUP_COUNT=5

# Time-based configuration
TIME_LOG_ENABLED=True
TIME_LOG_FILENAME=time_based.log
TIME_LOG_WHEN=midnight
TIME_LOG_INTERVAL=1
TIME_LOG_BACKUP_COUNT=7
TIME_LOG_UTC=False
```

### Configuration Explanation

| Parameter | Description | Example |
|---|---|---|
| LOG_LEVEL | Minimum logging level | DEBUG |
| LOG_DIRECTORY | Directory for log files | logs |
| LOG_FORMAT | Log message format | Includes filename and line number |
| SIZE_LOG_ENABLED | Enables size-based logging | True / False |
| SIZE_LOG_FILENAME | Size-based log filename | size_based.log |
| SIZE_LOG_MAX_BYTES | Maximum file size in bytes | 1048576 |
| SIZE_LOG_BACKUP_COUNT | Number of size-based backups | 5 |
| TIME_LOG_ENABLED | Enables time-based logging | True / False |
| TIME_LOG_FILENAME | Time-based log filename | time_based.log |
| TIME_LOG_WHEN | Time rotation unit | midnight |
| TIME_LOG_INTERVAL | Rotation interval | 1 |
| TIME_LOG_BACKUP_COUNT | Number of time-based backups | 7 |
| TIME_LOG_UTC | Uses UTC for time rotation | True / False |

**Note:** 1048576 bytes = 1 MB.

---

## 4. Python Source Files

### 4.1 logger_config.py

This file is responsible for:

- Loading `.env` configuration.
- Creating the log directory.
- Initializing the logger.
- Creating the size-based handler.
- Creating the time-based handler.
- Applying the log formatter.
- Returning the configured logger.

The application does not need to know the internal implementation of either handler.

### 4.2 main.py

This is the application entry point.

It imports `get_logger()` from `logger_config.py` and generates test log messages.

Example:

```python
import logging
import time

from logger_config import get_logger

logger = get_logger("MyApplication")


def perform_calculation():

    a = 10
    b = 0

    logger.debug("Debugging information")
    logger.info("Application started")
    logger.warning("Warning information")

    try:
        c = a / b
        logger.info("Calculation completed: %s", c)

    except ZeroDivisionError:
        logger.exception("Division by zero error occurred")

    logger.info("Application finished")


if __name__ == "__main__":

    logger.info("Logging test started")

    for i in range(100):

        logger.info(
            "Testing log rotation - Record number %s", i
        )

        perform_calculation()

        time.sleep(1)

    logger.info("Logging test completed")
```

---

## 5. Output Files

After executing `main.py`, the application creates the `logs` directory automatically.

### 5.1 Size-Based Output

```text
logs/
│
├── size_based.log
├── size_based.log.1
├── size_based.log.2
├── size_based.log.3
└── size_based.log.4
```

**How it works:**

- `size_based.log` is the current active log file.
- When the maximum configured size is reached, the current file is rotated.
- Previous logs are renamed with numbered suffixes.
- Older backups are deleted when the backup limit is exceeded.

Example configuration:

```ini
SIZE_LOG_ENABLED=True
SIZE_LOG_MAX_BYTES=1024
SIZE_LOG_BACKUP_COUNT=3
```

This creates an approximately 1 KB rotation threshold and maintains up to three backup files.

### 5.2 Time-Based Output

```text
logs/
│
├── time_based.log
├── time_based.log.2026-12-20
├── time_based.log.2026-12-21
└── time_based.log.2026-12-22
```

**How it works:**

- `time_based.log` is the current active log file.
- When the configured rotation interval has passed, the next logging event triggers rotation.
- The previous file receives a date-based suffix.
- Older backups are deleted according to the backup count.

Example configuration:

```ini
TIME_LOG_ENABLED=True
TIME_LOG_WHEN=midnight
TIME_LOG_INTERVAL=1
TIME_LOG_BACKUP_COUNT=7
```

This configures daily rotation and retains up to seven backup files.

---

## 6. Log Message Format

The configured log format is:

```ini
LOG_FORMAT=%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s
```

### Attribute Explanation

| Attribute | Description |
|---|---|
| asctime | Date and time |
| name | Logger name |
| levelname | Log severity |
| filename | Python source filename |
| lineno | Source code line number |
| message | Actual log message |

### Sample Output

```text
2026-12-23 18:30:10 - MyApplication - INFO - main.py:25 - Application started

2026-12-23 18:30:11 - MyApplication - WARNING - main.py:28 - Warning information

2026-12-23 18:30:12 - MyApplication - ERROR - main.py:35 - Division by zero error occurred
```

The filename and line number help developers identify exactly where a logging statement was executed.

---

## 7. How to Execute the Project

### Step 1: Open the project directory

```bash
cd logging_project
```

### Step 2: Create a virtual environment (optional)

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Activate on Linux/macOS:

```bash
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure .env

Choose the required logging configuration.

### Step 5: Execute the application

```bash
python main.py
```

### Step 6: Verify generated files

Check the `logs/` directory.

Open both files:

- `logs/size_based.log`
- `logs/time_based.log`

Verify that both contain the same application log messages.

---

## 8. Client Testing Scenarios

The client can test the logging implementation by changing only `.env`.

### Test Case 1: Both Handlers Enabled

```ini
SIZE_LOG_ENABLED=True
TIME_LOG_ENABLED=True
```

Expected result:

- Size-based log file gets created.
- Time-based log file gets created.
- Both receive the same log messages.

### Test Case 2: Only Size-Based Logging

```ini
SIZE_LOG_ENABLED=True
TIME_LOG_ENABLED=False

SIZE_LOG_MAX_BYTES=1024
SIZE_LOG_BACKUP_COUNT=3
```

Expected result:

- `size_based.log` is generated.
- Size-based rotation occurs when the threshold is reached.
- Maximum three backup files are maintained.
- Time-based logging is disabled.

### Test Case 3: Only Time-Based Logging

```ini
SIZE_LOG_ENABLED=False
TIME_LOG_ENABLED=True

TIME_LOG_WHEN=S
TIME_LOG_INTERVAL=10
TIME_LOG_BACKUP_COUNT=5
```

Expected result:

- `time_based.log` is generated.
- Rotation occurs after approximately 10 seconds when a subsequent log event is emitted.
- Maximum five backup files are maintained.
- Size-based logging is disabled.

### Test Case 4: Daily Rotation

```ini
SIZE_LOG_ENABLED=False
TIME_LOG_ENABLED=True

TIME_LOG_WHEN=midnight
TIME_LOG_INTERVAL=1
TIME_LOG_BACKUP_COUNT=7
```

Expected result:

- Time-based log file is generated.
- Rotation is scheduled for midnight.
- Previous log files are retained according to the backup configuration.

---

## 9. Supported Time-Based Rotation Values

| Value | Meaning |
|---|---|
| S | Seconds |
| M | Minutes |
| H | Hours |
| D | Days |
| midnight | Every midnight |
| W0 | Every Monday |
| W1 | Every Tuesday |
| W2 | Every Wednesday |
| W3 | Every Thursday |
| W4 | Every Friday |
| W5 | Every Saturday |
| W6 | Every Sunday |

Examples:

**Rotate every 30 seconds:**

```ini
TIME_LOG_WHEN=S
TIME_LOG_INTERVAL=30
```

**Rotate every 5 minutes:**

```ini
TIME_LOG_WHEN=M
TIME_LOG_INTERVAL=5
```

**Rotate every 2 hours:**

```ini
TIME_LOG_WHEN=H
TIME_LOG_INTERVAL=2
```

---

## 10. Expected Architecture

```text
                  main.py
                     |
                     v
                get_logger()
                     |
                     v
              logger_config.py
                     |
                     v
                  .env file
                     |
               Configuration
                     |
             +-------+-------+
             |               |
             v               v
        Size Handler    Time Handler
             |               |
             v               v
       RotatingFile     TimedRotatingFile
         Handler             Handler
             |               |
             v               v
       size_based.log   time_based.log
```

---

## 11. Important Implementation Notes

1. Both handlers write the same log records into separate files.
2. Both handlers can be independently enabled or disabled.
3. No application code changes are required when switching logging configurations.
4. `RotatingFileHandler` uses file size to determine rotation.
5. `TimedRotatingFileHandler` uses a time interval to determine rotation.
6. Time-based rollover occurs when a log record is emitted after the rollover time, not through an independent background scheduler.
7. Avoid using the same rotating log file from multiple processes.
8. Avoid repeatedly adding handlers to the same logger.
9. Use `logger.exception()` inside exception handlers to include traceback information.
10. Restart the application after modifying `.env` so that the logger reloads its configuration.

**Important:** If the logger has already been initialized, changing `.env` does not automatically reconfigure its handlers. Restart the application before testing a different configuration.

---

## 12. Final Summary

| Component | Responsibility |
|---|---|
| `.env` | External configuration |
| `logger_config.py` | Logger initialization |
| `main.py` | Application execution and testing |
| `RotatingFileHandler` | Size-based rotation |
| `TimedRotatingFileHandler` | Time-based rotation |
| `logs/` | Stores current and rotated log files |
| `log_docs.md` | Documentation and testing reference |

### Main Benefits

- Loosely coupled logging implementation.
- Independent size-based and time-based rotation.
- Configurable through `.env`.
- Reusable across different Python applications.
- Source filename and line number included in logs.
- Client can test different configurations without changing Python code.
- Automatic log directory creation and backup management.

## 13. Conclusion

This implementation provides a reusable logging utility that supports both size-based and time-based log rotation simultaneously, with external configuration and independent testing capabilities.
