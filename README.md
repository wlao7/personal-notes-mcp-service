# 个人笔记系统 + MCP服务器

一个完整的笔记管理系统，包含Flask后端和MCP服务器，可以通过AI应用进行管理。

[![GitHub stars](https://img.shields.io/github/stars/wlao7/personal-notes-mcp-service.svg)](https://github.com/wlao7/personal-notes-mcp-service/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/wlao7/personal-notes-mcp-service.svg)](https://github.com/wlao7/personal-notes-mcp-service/network)
[![GitHub license](https://img.shields.io/github/license/wlao7/personal-notes-mcp-service.svg)](https://github.com/wlao7/personal-notes-mcp-service/blob/main/LICENSE)

## 📋 目录

- [项目简介](#项目简介)
- [功能特性](#功能特性)
- [技术栈](#技术栈)
- [项目结构](#项目结构)
- [快速开始](#快速开始)
- [使用指南](#使用指南)
- [API文档](#api文档)
- [配置说明](#配置说明)
- [开发指南](#开发指南)
- [部署](#部署)
- [常见问题](#常见问题)
- [贡献指南](#贡献指南)
- [许可证](#许可证)

## 🌟 项目简介

这是一个现代化的个人笔记管理系统，集成了MCP（Model Context Protocol）服务器，允许AI应用直接管理和操作笔记。系统采用Flask作为后端框架，SQLite作为数据库，提供美观的Web界面和完整的RESTful API。

**主要特点：**
- 🎯 简洁优雅的用户界面
- 🔗 MCP协议集成，支持AI应用管理
- 📱 响应式设计，支持多设备访问
- 🔍 强大的搜索功能
- 🏷️ 灵活的标签系统
- 💾 轻量级SQLite数据库
- 🚀 快速部署，开箱即用

## ✨ 功能特性

### 笔记管理
- ✅ 创建笔记 - 支持标题、内容、标签
- ✅ 查看笔记列表 - 分页展示，按时间排序
- ✅ 查看笔记详情 - 完整内容展示
- ✅ 更新笔记 - 编辑标题、内容、标签
- ✅ 删除笔记 - 支持单条删除
- ✅ 搜索笔记 - 标题和内容搜索
- ✅ 标签管理 - 灵活的标签系统
- ✅ 时间戳记录 - 创建和更新时间

### 可视化界面
- 🎨 现代优雅的UI设计
- 📱 完全响应式布局
- 🔍 实时搜索功能
- ✏️ 模态框编辑体验
- 💫 流畅的动画效果
- 🌙 支持深色模式（计划中）

### MCP服务器集成
- 🤖 AI应用直接管理笔记
- 🔌 标准MCP协议支持
- 🛠️ 完整的CRUD工具集
- 📡 RESTful API接口

## 🔧 技术栈

### 后端
- **Flask 3.0.0** - 轻量级Web框架
- **SQLite** - 嵌入式数据库
- **MCP SDK 1.1.2** - Model Context Protocol
- **Python 3.9+** - 编程语言

### 前端
- **HTML5** - 结构化标记
- **CSS3** - 样式设计
- **JavaScript ES6+** - 交互逻辑
- **Fetch API** - 异步请求

### 开发工具
- **Git** - 版本控制
- **GitHub** - 代码托管
- **SSH** - 安全连接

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
├── CONTRIBUTING.md       # 贡献指南
└── install.bat          # 安装脚本
```

## 🚀 快速开始

### 前置要求

- Python 3.9 或更高版本
- pip 包管理器
- Git（可选，用于克隆项目）

### 安装步骤

#### 方式1：克隆项目（推荐）

```bash
# 克隆项目
git clone git@github.com:wlao7/personal-notes-mcp-service.git

# 进入项目目录
cd personal-notes-mcp-service

# 安装依赖
pip install -r notes_app/requirements.txt
pip install -r mcp_server/requirements.txt
```

#### 方式2：下载ZIP

1. 访问 [GitHub仓库](https://github.com/wlao7/personal-notes-mcp-service)
2. 点击 "Code" → "Download ZIP"
3. 解压到本地目录
4. 安装依赖

### 启动应用

```bash
# 启动Flask应用
cd notes_app
python app.py
```

应用将在 `http://localhost:5000` 运行。

### 配置MCP服务器

将以下配置添加到您的AI应用（如Trae）的MCP设置中：

```json
{
  "mcpServers": {
    "my-notes": {
      "command": "你的Python路径\\python.exe",
      "args": ["项目路径\\mcp_server\\server.py"],
      "env": {}
    }
  }
}
```

**详细配置请参考：** [config/MCP_TROUBLESHOOTING.md](config/MCP_TROUBLESHOOTING.md)

## 📖 使用指南

### Web界面使用

1. **访问界面**
   - 打开浏览器访问 `http://localhost:5000`
   - 您将看到笔记列表页面

2. **创建笔记**
   - 点击右上角 "新建笔记" 按钮
   - 填写标题、内容、标签
   - 点击 "保存"

3. **编辑笔记**
   - 点击笔记卡片上的 "编辑" 按钮
   - 修改内容后点击 "保存"

4. **删除笔记**
   - 点击笔记卡片上的 "删除" 按钮
   - 确认删除操作

5. **搜索笔记**
   - 在搜索框中输入关键词
   - 实时显示匹配结果

### MCP工具使用

通过AI应用使用以下工具：

**创建笔记：**
```
创建一个新笔记，标题为"学习计划"，内容为"每天学习2小时"
```

**查看笔记：**
```
显示所有笔记列表
```

**搜索笔记：**
```
搜索包含"学习"的笔记
```

**更新笔记：**
```
更新ID为1的笔记，标题改为"学习计划更新版"
```

**删除笔记：**
```
删除ID为1的笔记
```

## 📚 API文档

### 基础URL
```
http://localhost:5000/api
```

### 端点列表

#### 获取所有笔记
```http
GET /api/notes
```

**响应示例：**
```json
{
  "success": true,
  "notes": [
    {
      "id": 1,
      "title": "笔记标题",
      "content": "笔记内容",
      "tags": "标签1,标签2",
      "created_at": "2026-04-11 10:00:00",
      "updated_at": "2026-04-11 10:00:00"
    }
  ]
}
```

#### 创建笔记
```http
POST /api/notes
Content-Type: application/json

{
  "title": "笔记标题",
  "content": "笔记内容",
  "tags": "标签1,标签2"
}
```

#### 获取单个笔记
```http
GET /api/notes/{id}
```

#### 更新笔记
```http
PUT /api/notes/{id}
Content-Type: application/json

{
  "title": "更新后的标题",
  "content": "更新后的内容",
  "tags": "新标签"
}
```

#### 删除笔记
```http
DELETE /api/notes/{id}
```

#### 搜索笔记
```http
GET /api/notes/search?q=关键词
```

## ⚙️ 配置说明

### Flask配置

在 `notes_app/app.py` 中可以修改以下配置：

```python
app.config['DATABASE'] = 'notes.db'  # 数据库文件路径
app.config['SECRET_KEY'] = 'your-secret-key'  # 密钥（生产环境需修改）
```

### MCP配置

MCP服务器配置文件位于 `config/mcp_config_fixed.json`：

```json
{
  "mcpServers": {
    "my-notes": {
      "command": "Python路径",
      "args": ["服务器脚本路径"],
      "env": {}
    }
  }
}
```

### 数据库配置

系统使用SQLite数据库，首次运行会自动创建 `notes.db` 文件。

**数据库表结构：**
```sql
CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT,
    tags TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 👨‍💻 开发指南

详细的开发指南请参考：[CONTRIBUTING.md](CONTRIBUTING.md)

### 开发环境设置

```bash
# 克隆项目
git clone git@github.com:wlao7/personal-notes-mcp-service.git
cd personal-notes-mcp-service

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -r notes_app/requirements.txt
pip install -r mcp_server/requirements.txt
```

### 代码规范

- 遵循 PEP 8 Python代码规范
- 使用有意义的变量和函数名
- 添加必要的注释和文档字符串
- 保持代码简洁清晰

### Git提交规范

```bash
feat: 添加新功能
fix: 修复bug
docs: 文档更新
style: 代码格式调整
refactor: 代码重构
perf: 性能优化
test: 测试相关
```

## 🚢 部署

### 本地部署

```bash
cd notes_app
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
EXPOSE 5000
CMD ["python", "app.py"]
```

## ❓ 常见问题

### 1. MCP连接失败

**问题：** AI应用无法连接到MCP服务器

**解决方案：**
- 检查Python路径是否正确
- 确认MCP服务器脚本路径正确
- 查看详细故障排除：[config/MCP_TROUBLESHOOTING.md](config/MCP_TROUBLESHOOTING.md)

### 2. 数据库错误

**问题：** 数据库文件损坏或无法创建

**解决方案：**
```bash
# 删除数据库文件重新创建
rm notes.db
python app.py
```

### 3. 端口被占用

**问题：** 5000端口已被占用

**解决方案：**
```python
# 修改 app.py 中的端口
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # 改为其他端口
```

### 4. 依赖安装失败

**问题：** pip安装依赖失败

**解决方案：**
```bash
# 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 如何贡献

1. Fork本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: 添加某个功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建Pull Request

### 贡献类型

- 🐛 报告bug
- 💡 提出新功能建议
- 📝 改进文档
- 🔧 提交代码改进
- 🌟 给项目加星

详细贡献指南：[CONTRIBUTING.md](CONTRIBUTING.md)

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

感谢以下技术和项目：
- [Flask](https://flask.palletsprojects.com/) - Web框架
- [MCP](https://modelcontextprotocol.io/) - Model Context Protocol
- [SQLite](https://www.sqlite.org/) - 数据库引擎

## 📞 联系方式

- **GitHub**: [@wlao7](https://github.com/wlao7)
- **项目地址**: https://github.com/wlao7/personal-notes-mcp-service
- **问题反馈**: [GitHub Issues](https://github.com/wlao7/personal-notes-mcp-service/issues)

## 🗺️ 项目路线图

### v1.1.0 (计划中)
- [ ] 用户认证系统
- [ ] 笔记分类功能
- [ ] Markdown支持
- [ ] 笔记导出功能

### v1.2.0 (计划中)
- [ ] 云端同步
- [ ] 移动端适配
- [ ] 深色模式
- [ ] 快捷键支持

### v2.0.0 (未来)
- [ ] 协作功能
- [ ] 插件系统
- [ ] API密钥管理
- [ ] 数据分析

---

**如果这个项目对您有帮助，请给一个 ⭐️ Star！**

最后更新：2026-04-11
