# 个人笔记系统 + MCP服务器

一个完整的笔记管理系统，包含Flask后端和MCP服务器，可以通过AI应用进行管理。

## 📁 项目结构

```
my-notes-system/
├── notes_app/              # 笔记应用（Flask后端）
│   ├── templates/         # 前端模板
│   │   └── index.html    # 可视化界面
│   ├── app.py             # Flask应用主文件
│   ├── requirements.txt   # Python依赖
│   └── start.bat          # Windows启动脚本
├── mcp_server/            # MCP服务器
│   ├── server.py          # MCP服务器代码
│   └── requirements.txt   # MCP依赖
├── config/                # 配置文件
│   ├── mcp_config_fixed.json    # MCP配置（推荐）
│   └── MCP_TROUBLESHOOTING.md   # 故障排除指南
├── install.bat            # 一键安装脚本
├── fix_mcp.bat            # MCP连接修复脚本
├── test_api_simple.py     # API测试脚本
└── README.md              # 项目文档
```

## 🚀 快速开始

### 1. 安装依赖

双击运行 `install.bat` 或手动执行：

```bash
# 安装笔记应用依赖
cd notes_app
pip install -r requirements.txt

# 安装MCP服务器依赖
cd ../mcp_server
pip install -r requirements.txt
```

### 2. 启动笔记应用

```bash
cd notes_app
python app.py
```

笔记应用将在 `http://localhost:5000` 运行。

### 3. 配置MCP服务器

将 `config/mcp_config_fixed.json` 中的内容添加到您的AI应用配置中：

**对于 Trae：**
- 打开设置 → MCP
- 添加服务器配置

**对于其他支持MCP的应用：**
- 查找MCP服务器配置选项
- 添加以下配置：

```json
{
  "mcpServers": {
    "my-notes": {
      "command": "E:\\py\\study\\pythonProject\\.venv\\Scripts\\python.exe",
      "args": ["E:\\py\\study\\pythonProject\\my-notes-system\\mcp_server\\server.py"],
      "env": {}
    }
  }
}
```

### 4. 重启AI应用

重启您的AI应用，即可使用笔记功能！

## 🛠️ 功能特性

### 笔记应用功能
- ✅ 创建笔记
- ✅ 查看笔记列表
- ✅ 查看笔记详情
- ✅ 更新笔记
- ✅ 删除笔记
- ✅ 搜索笔记
- ✅ 标签管理
- ✅ 时间戳记录
- ✅ 可视化Web界面

### 可视化界面
访问 `http://localhost:5000` 即可使用美观的Web界面：
- 🎨 现代优雅的设计
- 📱 响应式布局
- 🔍 实时搜索
- ✏️ 模态框编辑
- 💫 流畅动画效果

### MCP服务器工具
1. **create_note** - 创建新笔记
2. **list_notes** - 获取所有笔记列表
3. **get_note** - 获取指定笔记详情
4. **update_note** - 更新笔记内容
5. **delete_note** - 删除笔记
6. **search_notes** - 搜索笔记

## 📝 使用示例

在AI应用中，您可以说：

- "创建一个标题为'学习笔记'，内容为'今天学习了Python'的笔记"
- "显示所有笔记"
- "搜索包含'Python'的笔记"
- "查看ID为1的笔记详情"
- "更新ID为1的笔记，内容改为'今天学习了MCP'"

## 🔧 API接口

笔记应用提供以下REST API接口：

- `GET /api/notes` - 获取所有笔记
- `GET /api/notes/<id>` - 获取指定笔记
- `POST /api/notes` - 创建笔记
- `PUT /api/notes/<id>` - 更新笔记
- `DELETE /api/notes/<id>` - 删除笔记
- `GET /api/search?q=<query>` - 搜索笔记
- `GET /api/health` - 健康检查

## 🗃️ 数据库结构

使用SQLite数据库，包含以下字段：

```sql
CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT,
    tags TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

## 🔒 安全性

- 笔记应用仅运行在本地（localhost:5000）
- 数据库文件存储在本地
- MCP服务器仅连接本地API
- 无需外部网络连接

## 🐛 故障排除

### 问题1: 无法连接到笔记服务
**解决方案：** 确保笔记应用正在运行
```bash
cd notes_app
python app.py
```

### 问题2: MCP服务器无法启动
**解决方案：** 检查Python环境和依赖
```bash
cd mcp_server
pip install -r requirements.txt
```

### 问题3: AI应用无法识别MCP服务器
**解决方案：** 
1. 检查配置文件路径是否正确
2. 确保使用绝对路径
3. 重启AI应用

## 📦 技术栈

- **后端框架**: Flask 3.0.0
- **数据库**: SQLite
- **MCP SDK**: mcp 1.1.2
- **HTTP客户端**: requests 2.31.0
- **跨域支持**: flask-cors 4.0.0

## 🎯 未来扩展

- [ ] 添加用户认证
- [ ] 支持Markdown渲染
- [ ] 添加笔记分类功能
- [ ] 支持附件上传
- [ ] 添加笔记导出功能
- [ ] 支持多用户
- [ ] 添加Web前端界面

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

**享受您的个人笔记系统！** 📝✨
