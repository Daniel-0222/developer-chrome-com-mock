### 描述

应用无法启动，因为缺少 `seed_data.py` 文件。启动时抛出 `ModuleNotFoundError: No module named 'seed_data'`。

### 复现步骤

1. 克隆仓库
2. 安装依赖 `pip install -r requirements.txt`
3. 运行 `python app.py`

### 期望行为

应用正常启动，数据库自动初始化并填充示例数据，可以在浏览器中访问。

### 实际行为

应用在启动时抛出导入错误崩溃，无法正常运行：
```
ModuleNotFoundError: No module named 'seed_data'
```

### 补充信息

- `app.py` 第 243 行的 `init_db()` 函数引用了 `from seed_data import seed_all`
- `env_support.py` 的 `/env/reset` 端点也引用了该模块
- 这是一个阻塞性问题，不解决此问题则整个应用完全无法使用
