from mcp.server import Server
from mcp.types import Tool, TextContent
import mcp.server.stdio
import requests
import json

server = Server("my-notes-mcp-server")
NOTES_API = "http://localhost:5000"

@server.list_tools()
async def list_tools():
    return [
        Tool(
            name="create_note",
            description="创建新笔记",
            inputSchema={
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "笔记标题"
                    },
                    "content": {
                        "type": "string",
                        "description": "笔记内容"
                    },
                    "tags": {
                        "type": "string",
                        "description": "笔记标签（可选）"
                    }
                },
                "required": ["title"]
            }
        ),
        Tool(
            name="list_notes",
            description="获取所有笔记列表",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_note",
            description="获取指定笔记的详细信息",
            inputSchema={
                "type": "object",
                "properties": {
                    "note_id": {
                        "type": "number",
                        "description": "笔记ID"
                    }
                },
                "required": ["note_id"]
            }
        ),
        Tool(
            name="update_note",
            description="更新指定笔记的内容",
            inputSchema={
                "type": "object",
                "properties": {
                    "note_id": {
                        "type": "number",
                        "description": "笔记ID"
                    },
                    "title": {
                        "type": "string",
                        "description": "新的标题（可选）"
                    },
                    "content": {
                        "type": "string",
                        "description": "新的内容（可选）"
                    },
                    "tags": {
                        "type": "string",
                        "description": "新的标签（可选）"
                    }
                },
                "required": ["note_id"]
            }
        ),
        Tool(
            name="delete_note",
            description="删除指定笔记",
            inputSchema={
                "type": "object",
                "properties": {
                    "note_id": {
                        "type": "number",
                        "description": "笔记ID"
                    }
                },
                "required": ["note_id"]
            }
        ),
        Tool(
            name="search_notes",
            description="搜索笔记",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "搜索关键词"
                    }
                },
                "required": ["query"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict):
    try:
        if name == "create_note":
            response = requests.post(f"{NOTES_API}/api/notes", json=arguments)
            result = response.json()
            
            if result.get('success'):
                return [TextContent(
                    type="text",
                    text=f"✅ 笔记创建成功！\n📝 笔记ID: {result['note_id']}\n📄 标题: {arguments['title']}"
                )]
            else:
                return [TextContent(type="text", text=f"❌ 创建失败: {result.get('error', '未知错误')}")]
        
        elif name == "list_notes":
            response = requests.get(f"{NOTES_API}/api/notes")
            result = response.json()
            
            if result.get('success'):
                notes = result['notes']
                if not notes:
                    return [TextContent(type="text", text="📭 暂无笔记")]
                
                text = "📚 笔记列表：\n\n"
                for note in notes:
                    text += f"ID: {note['id']}\n"
                    text += f"标题: {note['title']}\n"
                    text += f"创建时间: {note['created_at']}\n"
                    if note['tags']:
                        text += f"标签: {note['tags']}\n"
                    text += "-" * 40 + "\n"
                
                return [TextContent(type="text", text=text)]
            else:
                return [TextContent(type="text", text=f"❌ 获取失败: {result.get('error', '未知错误')}")]
        
        elif name == "get_note":
            note_id = arguments['note_id']
            response = requests.get(f"{NOTES_API}/api/notes/{note_id}")
            result = response.json()
            
            if result.get('success'):
                note = result['note']
                text = f"📝 笔记详情：\n\n"
                text += f"ID: {note['id']}\n"
                text += f"标题: {note['title']}\n"
                text += f"内容: {note['content']}\n"
                if note['tags']:
                    text += f"标签: {note['tags']}\n"
                text += f"创建时间: {note['created_at']}\n"
                text += f"更新时间: {note['updated_at']}\n"
                
                return [TextContent(type="text", text=text)]
            else:
                return [TextContent(type="text", text=f"❌ 获取失败: {result.get('error', '未知错误')}")]
        
        elif name == "update_note":
            note_id = arguments.pop('note_id')
            response = requests.put(f"{NOTES_API}/api/notes/{note_id}", json=arguments)
            result = response.json()
            
            if result.get('success'):
                return [TextContent(type="text", text=f"✅ 笔记更新成功！\n📝 笔记ID: {note_id}")]
            else:
                return [TextContent(type="text", text=f"❌ 更新失败: {result.get('error', '未知错误')}")]
        
        elif name == "delete_note":
            note_id = arguments['note_id']
            response = requests.delete(f"{NOTES_API}/api/notes/{note_id}")
            result = response.json()
            
            if result.get('success'):
                return [TextContent(type="text", text=f"✅ 笔记删除成功！\n📝 笔记ID: {note_id}")]
            else:
                return [TextContent(type="text", text=f"❌ 删除失败: {result.get('error', '未知错误')}")]
        
        elif name == "search_notes":
            query = arguments['query']
            response = requests.get(f"{NOTES_API}/api/search?q={query}")
            result = response.json()
            
            if result.get('success'):
                notes = result['notes']
                if not notes:
                    return [TextContent(type="text", text=f"🔍 没有找到包含 '{query}' 的笔记")]
                
                text = f"🔍 搜索结果（关键词：{query}）：\n\n"
                for note in notes:
                    text += f"ID: {note['id']}\n"
                    text += f"标题: {note['title']}\n"
                    text += f"创建时间: {note['created_at']}\n"
                    text += "-" * 40 + "\n"
                
                return [TextContent(type="text", text=text)]
            else:
                return [TextContent(type="text", text=f"❌ 搜索失败: {result.get('error', '未知错误')}")]
        
        else:
            return [TextContent(type="text", text=f"❌ 未知的工具: {name}")]
            
    except requests.exceptions.ConnectionError:
        return [TextContent(
            type="text",
            text="❌ 无法连接到笔记服务，请确保笔记应用正在运行（http://localhost:5000）"
        )]
    except Exception as e:
        return [TextContent(type="text", text=f"❌ 发生错误: {str(e)}")]

async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
