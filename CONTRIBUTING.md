# 项目开发指南

本文档提供了项目改进和维护的详细指南，帮助您更好地管理和扩展个人笔记系统。

## 📋 目录

- [项目结构](#项目结构)
- [开发环境设置](#开发环境设置)
- [改进项目指南](#改进项目指南)
- [功能扩展建议](#功能扩展建议)
- [代码规范](#代码规范)
- [Git提交规范](#git提交规范)
- [测试指南](#测试指南)
- [部署流程](#部署流程)

## 📁 项目结构

```
personal-notes-mcp-service/
├── notes_app/              # Flask笔记应用
│   ├── templates/         # HTML模板
│   │   └── index.html    # 主页面
│   ├── app.py            # Flask应用主文件
│   ├── requirements.txt  # Python依赖
│   └── start.bat        # Windows启动脚本
├── mcp_server/            # MCP服务器
│   ├── server.py         # MCP服务器代码
│   └── requirements.txt  # MCP依赖
├── config/                # 配置文件
│   ├── mcp_config_fixed.json  # MCP配置
│   └── MCP_TROUBLESHOOTING.md # 故障排除指南
├── .gitignore            # Git忽略文件
├── README.md             # 项目说明
└── install.bat          # 安装脚本
```

## 🛠️ 开发环境设置

### 1. 克隆项目

```bash
git clone git@github.com:wlao7/personal-notes-mcp-service.git
cd personal-notes-mcp-service
```

### 2. 安装依赖

```bash
# 安装Flask应用依赖
cd notes_app
pip install -r requirements.txt

# 安装MCP服务器依赖
cd ../mcp_server
pip install -r requirements.txt
```

### 3. 运行项目

```bash
# 启动Flask应用
cd notes_app
python app.py

# 访问 http://localhost:5000
```

## 🚀 改进项目指南

### 与AI协作的最佳方式

#### 1. 提供清晰的上下文

**方式A：提供项目路径**
```
我的项目在 E:\py\study\pythonProject\personal-notes-mcp-service
请帮我查看并改进...
```

**方式B：描述项目概况**
```
这是一个个人笔记系统，包含Flask后端和MCP服务器
项目地址：https://github.com/wlao7/personal-notes-mcp-service
```

#### 2. 明确改进需求

**功能增强示例：**
```
- 添加用户登录功能
- 支持笔记分类
- 添加搜索功能
- 支持Markdown格式
- 添加笔记导出功能
```

**性能优化示例：**
```
- 优化数据库查询
- 添加缓存机制
- 改进前端性能
```

**界面改进示例：**
```
- 改进UI设计
- 添加深色模式
- 优化移动端适配
```

#### 3. 提供问题详情

**问题报告模板：**
```
当前问题：用户无法删除笔记
期望结果：实现笔记删除功能
技术栈：Flask + SQLite
相关文件：notes_app/app.py
```

#### 4. 分步骤提出需求

```
第一步：先实现基本功能
第二步：添加错误处理
第三步：优化用户体验
```

## 💡 功能扩展建议

### 功能层面

**用户管理：**
- 用户注册和登录
- 用户权限管理
- 个人资料设置

**笔记功能：**
- 笔记分类和标签
- 富文本编辑器
- Markdown支持
- 笔记搜索和过滤
- 笔记导出（PDF、Markdown）
- 笔记分享功能
- 笔记版本历史

**数据管理：**
- 数据备份和恢复
- 数据导入导出
- 云端同步

### 技术层面

**后端优化：**
- 数据库迁移系统
- RESTful API完善
- 单元测试覆盖
- 日志系统
- 错误处理机制
- 性能监控

**前端优化：**
- 响应式设计
- 深色模式
- 快捷键支持
- 实时保存
- 离线支持
- PWA功能

**安全增强：**
- 用户认证
- 数据加密
- CSRF保护
- XSS防护
- SQL注入防护

## 📝 代码规范

### Python代码规范

**命名规范：**
```python
# 函数名：小写+下划线
def create_note():
    pass

# 类名：驼峰命名
class NoteManager:
    pass

# 常量：大写+下划线
MAX_NOTES = 100
```

**注释规范：**
```python
def get_note(note_id):
    """
    获取指定ID的笔记
    
    Args:
        note_id (int): 笔记ID
    
    Returns:
        dict: 笔记数据
    """
    pass
```

### HTML/CSS规范

**HTML结构：**
```html
<!-- 使用语义化标签 -->
<article class="note-card">
    <header class="note-header">
        <h2 class="note-title">标题</h2>
    </header>
    <section class="note-content">
        内容
    </section>
</article>
```

**CSS命名：**
```css
/* 使用BEM命名法 */
.note-card { }
.note-card__title { }
.note-card--featured { }
```

## 🔄 Git提交规范

### 提交信息格式

```bash
<type>(<scope>): <subject>

<body>

<footer>
```

### 提交类型

- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 代码重构
- `perf`: 性能优化
- `test`: 测试相关
- `chore`: 构建/工具链相关

### 提交示例

```bash
# 功能添加
git commit -m "feat: 添加用户登录功能"

# 修复bug
git commit -m "fix: 修复笔记删除时的数据库错误"

# 文档更新
git commit -m "docs: 更新README安装说明"

# 性能优化
git commit -m "perf: 优化笔记列表查询性能"

# 重构
git commit -m "refactor: 重构笔记API接口"
```

## 🧪 测试指南

### 单元测试

**创建测试文件：**
```python
# tests/test_notes.py
import unittest
import sys
sys.path.append('..')
from notes_app.app import app

class NotesTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
    
    def test_get_notes(self):
        response = self.app.get('/api/notes')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
```

**运行测试：**
```bash
python -m pytest tests/
```

### 集成测试

**API测试：**
```python
def test_create_note():
    response = client.post('/api/notes', 
        json={'title': '测试笔记', 'content': '测试内容'})
    assert response.status_code == 201
```

## 🚢 部署流程

### 开发环境部署

```bash
# 1. 拉取最新代码
git pull origin main

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行应用
python app.py
```

### 生产环境部署

**使用Gunicorn：**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

**使用Docker：**
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## 📊 持续改进流程

### 改进流程图

```
需求分析 → 设计方案 → 代码实现 → 测试验证 → 文档更新 → Git提交 → 部署上线
```

### 版本管理

**语义化版本号：**
```
主版本号.次版本号.修订号

例如：
1.0.0 - 初始版本
1.1.0 - 添加新功能
1.1.1 - 修复bug
2.0.0 - 重大更新
```

## 🔧 常见问题解决

### 数据库问题

**数据库锁定：**
```python
# 使用上下文管理器
with sqlite3.connect('notes.db') as conn:
    # 数据库操作
    pass
```

### 性能问题

**查询优化：**
```python
# 添加索引
CREATE INDEX idx_notes_created ON notes(created_at);

# 使用分页
notes = db.execute(
    'SELECT * FROM notes ORDER BY created_at DESC LIMIT ? OFFSET ?',
    (limit, offset)
).fetchall()
```

## 📚 相关资源

### 技术文档

- [Flask官方文档](https://flask.palletsprojects.com/)
- [MCP协议文档](https://modelcontextprotocol.io/)
- [SQLite文档](https://www.sqlite.org/docs.html)
- [Git官方文档](https://git-scm.com/doc)

### 学习资源

- [Flask教程](https://flask.palletsprojects.com/en/2.3.x/tutorial/)
- [Python最佳实践](https://docs.python-guide.org/)
- [RESTful API设计指南](https://restfulapi.net/)

## 🤝 贡献指南

### 如何贡献

1. Fork本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: 添加某个功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建Pull Request

### 代码审查

- 确保代码符合规范
- 添加必要的测试
- 更新相关文档
- 通过所有测试用例

## 📞 获取帮助

### 问题反馈

**GitHub Issues：**
https://github.com/wlao7/personal-notes-mcp-service/issues

**问题模板：**
```
**问题描述：**
[清晰描述遇到的问题]

**复现步骤：**
1. 步骤一
2. 步骤二
3. 步骤三

**期望结果：**
[描述期望的行为]

**实际结果：**
[描述实际发生的情况]

**环境信息：**
- 操作系统：Windows 10
- Python版本：3.9
- Flask版本：3.0.0
```

## 📈 项目路线图

### 短期目标（1-2周）

- [ ] 添加用户登录功能
- [ ] 实现笔记分类
- [ ] 添加搜索功能
- [ ] 优化UI界面

### 中期目标（1-2月）

- [ ] 支持Markdown编辑
- [ ] 添加笔记导出功能
- [ ] 实现数据备份
- [ ] 添加单元测试

### 长期目标（3-6月）

- [ ] 云端同步功能
- [ ] 移动端适配
- [ ] 协作功能
- [ ] 插件系统

---

**持续改进，让项目变得更好！** 🚀

最后更新：2026-04-11
