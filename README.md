# pairwise-account-switch-isolation

## 领域

应用开发

## 主题

账号切换数据隔离与令牌绑定

## 说明

数据按账号分区、令牌按会话绑定、缓存键按账号前缀。

## 目录

- `full/__init__.py`
- `full/acctswitch.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_acctswitch.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
