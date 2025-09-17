// 工具管理JavaScript

// 当前编辑的工具ID
let currentEditToolId = null;

document.addEventListener('DOMContentLoaded', function() {
    // 加载工具列表
    loadTools();
    
    // 绑定表单提交事件
    document.getElementById('addToolForm').addEventListener('submit', function(e) {
        e.preventDefault();
        if (currentEditToolId) {
            updateTool();
        } else {
            addTool();
        }
    });
    
    // 绑定选择路径按钮事件
    document.getElementById('selectPathBtn').addEventListener('click', function() {
        selectToolPath();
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

// 选择工具路径
function selectToolPath() {
    // 调用后端API选择文件
    fetch('/api/select-file', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            document.getElementById('toolPath').value = data.path;
        } else {
            alert('选择文件失败: ' + (data.message || data.error));
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('选择文件时发生错误: ' + error.message);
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
    // 获取工具详情
    fetch('/api/tools/' + toolId)
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const tool = data.data;
                
                // 填充表单
                document.getElementById('toolName').value = tool.name;
                document.getElementById('toolPath').value = tool.path;
                document.getElementById('toolVersion').value = tool.version || '';
                document.getElementById('toolDescription').value = tool.description || '';
                
                // 设置当前编辑的工具ID
                currentEditToolId = toolId;
                
                // 更改按钮文本
                const submitButton = document.querySelector('#addToolForm button[type="submit"]');
                submitButton.textContent = '更新';
                submitButton.classList.remove('btn-primary');
                submitButton.classList.add('btn-success');
                
                // 滚动到表单顶部
                document.querySelector('#addToolForm').scrollIntoView({ behavior: 'smooth' });
            } else {
                alert('获取工具信息失败: ' + data.error);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('获取工具信息时发生错误');
        });
}

// 更新工具
function updateTool() {
    const name = document.getElementById('toolName').value;
    const path = document.getElementById('toolPath').value;
    const version = document.getElementById('toolVersion').value;
    const description = document.getElementById('toolDescription').value;
    
    if (!name || !path) {
        alert('工具名称和路径不能为空');
        return;
    }
    
    fetch('/api/tools/' + currentEditToolId, {
        method: 'PUT',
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
            alert('工具更新成功');
            // 重置表单
            resetToolForm();
            // 重新加载工具列表
            loadTools();
        } else {
            alert('更新工具失败: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('更新工具时发生错误');
    });
}

// 重置工具表单
function resetToolForm() {
    // 清空表单
    document.getElementById('addToolForm').reset();
    
    // 重置编辑状态
    currentEditToolId = null;
    
    // 恢复按钮文本
    const submitButton = document.querySelector('#addToolForm button[type="submit"]');
    submitButton.textContent = '添加';
    submitButton.classList.remove('btn-success');
    submitButton.classList.add('btn-primary');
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
                
                // 如果正在编辑被删除的工具，重置表单
                if (currentEditToolId === toolId) {
                    resetToolForm();
                }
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