# CI/CD 模版

## 📁 项目结构

```
cicdtemplate/
├── project_a/              # 项目 A（示例：数学运算）
│   ├── __init__.py
│   └── func.py             # add 函数
├── project_b/              # 项目 B（示例：日志功能）
│   ├── __init__.py
│   └── func.py             # log 函数
├── tests/                  # 单元测试
│   ├── test_project_a/
│   │   └── test_func.py
│   └── test_project_b/
│       └── test_func.py
├── .gitlab-ci.yml          # GitLab CI/CD 配置
├── .pre-commit-config.yaml # Pre-commit 钩子配置
├── .gitlint                # GitLint 提交信息检查配置
├── .flake8                 # Flake8 配置
├── .bandit.yml             # Bandit 配置
├── .gitignore              # Git 忽略配置
├── pytest.ini              # Pytest 配置
├── pyproject.toml          # 项目配置文件
├── setup.py                # 安装配置
├── requirements.txt        # 项目依赖
├── quick_start.sh          # 快速启动脚本
└── README.md               # 项目说明（本文件）
```

## 🔄 CI/CD Pipeline

GitLab CI/CD 流水线包含 **4 个阶段**，基于 **NVIDIA PyTorch Docker 镜像** (`nvcr.io/nvidia/pytorch:25.10-py3`)：

```
┌─────────────────────┐
│   1. install        │  安装依赖
│                     │  • 升级 pip
│                     │  • 安装 requirements.txt
│                     │  • 生成缓存
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   2. static-        │  静态代码分析
│      analysis       │  • Flake8（代码风格）✓ 必须通过
│                     │  • Black（代码格式）⚠ 允许失败
│                     │  • Pylint（静态分析）⚠ 允许失败
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   3. test           │  单元测试（并行执行）
│                     │  • project_a 测试 + 覆盖率
│                     │  • project_b 测试 + 覆盖率
│                     │  • 全部测试 + 总覆盖率
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   4. deploy         │  构建和部署
│                     │  • 构建 Python 包
│                     │  • 生成 wheel 和 sdist
│                     │  • 保存到 artifacts
└─────────────────────┘  （仅在 master 分支）
```

## 🪝 Pre-commit 钩子

Pre-commit 在 `git commit` 前自动执行以下检查，确保代码质量：

### 📝 Git 提交检查

- **GitLint**: 检查 Git 提交信息格式（Conventional Commits 规范）

### 🧹 代码清理

- **autoflake**: 自动删除未使用的导入和变量

### 🎨 代码格式化

- **Black**: 自动格式化 Python 代码（120字符行宽）
- **isort**: 自动排序和组织 import 语句

### 🔍 代码质量检查

- **Flake8**: PEP8 风格检查
- **xenon**: 代码复杂度检查（圈复杂度分析）
- **mypy**: 静态类型检查

### 🔒 安全检查

- **Bandit**: 安全漏洞扫描（SQL注入、硬编码密码等）
- **detect-private-key**: 防止提交私钥

### 使用方法

```bash
# 安装钩子
pre-commit install

# 手动运行所有检查
pre-commit run --all-files

# 跳过检查（不推荐）
git commit -m "message" --no-verify
```

## 运行测试

```bash
# 运行所有测试
pytest

# 运行特定项目测试
pytest tests/test_project_a/
pytest tests/test_project_b/

# 生成覆盖率报告
pytest --cov=. --cov-report=html

# 查看覆盖率报告
open coverage_html_report/index.html  # Mac
xdg-open coverage_html_report/index.html  # Linux
```

## ⚙️ 配置文件说明

| 文件                        | 说明                                            |
| --------------------------- | ----------------------------------------------- |
| `.gitlab-ci.yml`          | GitLab CI/CD 流水线配置（4阶段流水线）          |
| `.pre-commit-config.yaml` | Pre-commit 钩子配置                             |
| `.gitlint`                | GitLint 提交信息检查配置                        |
| `.flake8`                 | Flake8 代码风格规则                             |
| `.bandit.yml`             | Bandit 安全检查配置                             |
| `.gitignore`              | Git 忽略文件配置                                |
| `pytest.ini`              | Pytest 测试配置                                 |
| `pyproject.toml`          | 现代 Python 项目配置（Black、isort、pytest 等） |
| `setup.py`                | Python 包安装配置                               |
| `requirements.txt`        | Python 依赖列表                                 |

## 💡 最佳实践

### 提交前检查清单

- [ ] 代码通过 `pre-commit run --all-files`
- [ ] 所有测试通过 `pytest`
- [ ] 测试覆盖率 > 80%
- [ ] 更新了相关文档
- [ ] CI/CD 流水线全部通过

## 🔧 扩展功能

### 添加新模块

1. 在项目根目录创建新模块目录：

   ```bash
   mkdir project_c
   touch project_c/__init__.py
   touch project_c/func.py
   ```
2. 在 `tests/` 下创建对应的测试目录：

   ```bash
   mkdir tests/test_project_c
   touch tests/test_project_c/__init__.py
   touch tests/test_project_c/test_func.py
   ```
3. 编写单元测试
4. 更新 `.gitlab-ci.yml` 添加新的测试作业：

   ```yaml
   test:project_c:
     stage: test
     script:
       - pip install --upgrade pip
       - pip install -r requirements.txt
       - python -m pytest tests/test_project_c/ -v --cov=project_c
   ```

## 发版

```bash
git tag v1.0.0
git push origin v1.0.0
```


## 📚 资源链接

**官方文档**：

- [GitLab CI/CD 文档](https://docs.gitlab.com/ee/ci/)
- [Pre-commit 官方文档](https://pre-commit.com/)
- [Pytest 文档](https://docs.pytest.org/)
- [Black 文档](https://black.readthedocs.io/)
- [Flake8 文档](https://flake8.pycqa.org/)
