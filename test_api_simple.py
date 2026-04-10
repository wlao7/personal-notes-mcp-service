import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_notes_api():
    print("测试笔记API...")
    print("-" * 50)
    
    print("\n1. 测试健康检查...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"服务状态: {response.json()}")
    except Exception as e:
        print(f"服务未启动: {e}")
        return
    
    print("\n2. 测试创建笔记...")
    note_data = {
        "title": "测试笔记",
        "content": "这是一个测试笔记的内容",
        "tags": "测试,API"
    }
    response = requests.post(f"{BASE_URL}/notes", json=note_data)
    result = response.json()
    print(f"创建结果: {result}")
    
    if not result.get('success'):
        print("创建失败，停止测试")
        return
    
    note_id = result['note_id']
    
    print("\n3. 测试获取笔记列表...")
    response = requests.get(f"{BASE_URL}/notes")
    result = response.json()
    print(f"笔记数量: {len(result['notes'])}")
    
    print(f"\n4. 测试获取笔记详情 (ID: {note_id})...")
    response = requests.get(f"{BASE_URL}/notes/{note_id}")
    result = response.json()
    if result.get('success'):
        note = result['note']
        print(f"笔记标题: {note['title']}")
        print(f"笔记内容: {note['content']}")
        print(f"笔记标签: {note['tags']}")
    
    print(f"\n5. 测试更新笔记 (ID: {note_id})...")
    update_data = {
        "content": "更新后的内容",
        "tags": "测试,API,更新"
    }
    response = requests.put(f"{BASE_URL}/notes/{note_id}", json=update_data)
    result = response.json()
    print(f"更新结果: {result}")
    
    print("\n6. 测试搜索笔记...")
    response = requests.get(f"{BASE_URL}/search?q=测试")
    result = response.json()
    print(f"搜索结果数量: {len(result['notes'])}")
    
    print(f"\n7. 测试删除笔记 (ID: {note_id})...")
    response = requests.delete(f"{BASE_URL}/notes/{note_id}")
    result = response.json()
    print(f"删除结果: {result}")
    
    print("\n" + "-" * 50)
    print("所有测试完成！")

if __name__ == "__main__":
    test_notes_api()
