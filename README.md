# AutoDL_WEB_API

A Python module for managing AutoDL instances via the AutoDL Open API.

## Requirements

- Python 3
- Install dependencies:

```bash
pip install requests
```

## Configuration

The module reads the AutoDL API token from the `AUTODL_TOKEN` environment variable. Set it before use:

**macOS / Linux**

```bash
export AUTODL_TOKEN="your_token"
```

**Windows (cmd)**

```cmd
set AUTODL_TOKEN=your_token
```

**Windows (PowerShell)**

```powershell
$env:AUTODL_TOKEN="your_token"
```

## Quick Start

```python
from base import *

# List all instances
for instance in list_instances():
    print(format_instance_info(instance))

# Look up an instance uuid by name, then start / stop it
uuid = get_instance_uuid()["instance-name"]
start_instance(uuid)
stop_instance(uuid)
```

## API

- Base URL: `https://www.autodl.com/api/v1/sub_user`
- Authentication: pass `AUTODL_TOKEN` in the `Authorization` request header

## Functions

| Function | Description |
| --- | --- |
| `list_instances(retry=-1)` | Get all instances; retries automatically on non-200 responses |
| `get_instance(uuid, retry=-1)` | Find an instance by uuid |
| `get_instance_uuid(retry=-1)` | Return a `{instance name: uuid}` mapping |
| `get_instance_info(uuid, retry=-1)` | Get instance info by uuid; returns `not_found` status if missing |
| `format_instance_info(info)` | Format instance info as a readable string |
| `start_instance(uuid, non_gpu=False, retry=-1)` | Start an instance; returns `0` on success, `-1` on failure |
| `stop_instance(uuid, retry=-1)` | Stop an instance; returns `0` on success, `-1` on failure |

> `retry=-1` means retry indefinitely; pass a positive integer to limit retries.
