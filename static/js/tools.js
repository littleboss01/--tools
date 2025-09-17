// 工具管理JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // 加载工具列表
    loadTools();
    
    // 绑定表单提交事件
    document.getElementById('addToolForm').addEventListener('submit', function(e) {
        e.preventDefault();
        addTool();
    });
});

// 加载工具列表
function loadTools() {
    fetch('/api/tools')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const tbody = document.querySelector('#toolsTable tbody');
                tbody.innerHTML = '';
                
                data.data.forEach(tool => {
                    const row = document.createElement('tr');
                    row.innerHTML = `
                        <td>${tool.id}</td>
                        <td>${tool.name}</td>
                        <td>${tool.path}</td>
                        <td>${tool.version || ''}</td>
                        <td>${tool.description || ''}</td>
                        <td>${tool.usage_count}</td>
                        <td>${tool.last_used || '从未使用'}</td>
                        <td>
                            <button class="btn btn-sm btn-primary" onclick="editTool(${tool.id})">编辑</button>
                            <button class="btn btn-sm btn-danger" onclick="deleteTool(${tool.id})">删除</button>
                        </td>
                    `;
                    tbody.appendChild(row);
                });
            } else {
                alert('加载工具列表失败: ' + data.error);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('加载工具列表时发生错误');
        });
}

// 添加工具
function addTool() {
    const name = document.getElementById('toolName').value;
    const path = document.getElementById('toolPath').value;
    const version = document.getElementById('toolVersion').value;
    const description = document.getElementById('toolDescription').value;
    
    if (!name || !path) {
        alert('工具名称和路径不能为空');
        return;
    }
    
    fetch('/api/tools', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            name: name,
            path: path,
            version: version,
            description: description
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('工具添加成功');
            // 清空表单
            document.getElementById('addToolForm').reset();
            // 重新加载工具列表
            loadTools();
        } else {
            alert('添加工具失败: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('添加工具时发生错误');
    });
}

// 编辑工具
function editTool(toolId) {
    alert('编辑工具功能待实现，工具ID: ' + toolId);
}

// 删除工具
function deleteTool(toolId) {
    if (confirm('确定要删除这个工具吗？')) {
        fetch('/api/tools/' + toolId, {
            method: 'DELETE'
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('工具删除成功');
                loadTools();
            } else {
                alert('删除工具失败: ' + data.error);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('删除工具时发生错误');
        });
    }
}