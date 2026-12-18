# AutoDL_WEB_API

通过 AutoDL 开放 API 管理 AutoDL 实例的 Python 模块。

## 环境要求

- Python 3
- 安装依赖：

```bash
pip install requests
```

## 配置

模块通过环境变量 `AUTODL_TOKEN` 读取 AutoDL API Token，使用前请先设置：

**macOS / Linux**

```bash
export AUTODL_TOKEN="你的_token"
```

**Windows (cmd)**

```cmd
set AUTODL_TOKEN=你的_token
```

**Windows (PowerShell)**

```powershell
$env:AUTODL_TOKEN="你的_token"
```

## 快速开始

```python
from base import *

# 查看所有实例
for instance in list_instances():
    print(format_instance_info(instance))

# 按名称找到实例 uuid 后开机 / 关机
uuid = get_instance_uuid()["实例名"]
start_instance(uuid)
stop_instance(uuid)
```

## API 说明

- 基础地址：`https://www.autodl.com/api/v1/sub_user`
- 鉴权方式：在请求头 `Authorization` 中携带 

## 函数说明

| 函数 | 说明 |
| --- | --- |
| `list_instances(retry=-1)` | 获取所有实例列表，非 200 响应时自动重试 |
| `get_instance(uuid, retry=-1)` | 按 uuid 查找实例 |
| `get_instance_uuid(retry=-1)` | 返回 `{实例名: uuid}` 映射 |
| `get_instance_info(uuid, retry=-1)` | 按 uuid 获取实例信息，找不到时返回 `not_found` 状态 |
| `format_instance_info(info)` | 格式化实例信息为可读字符串 |
| `start_instance(uuid, non_gpu=False, retry=-1)` | 启动实例，成功返回 `0`，失败返回 `-1` |
| `stop_instance(uuid, retry=-1)` | 关闭实例，成功返回 `0`，失败返回 `-1` |

> `retry=-1` 表示无限重试，传正整数则限制重试次数。
