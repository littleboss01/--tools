// 目录管理JavaScript

// 当前编辑的目录ID
let currentEditDirectoryId = null;

document.addEventListener('DOMContentLoaded', function() {
    // 加载目录列表
    loadDirectories();
    
    // 绑定表单提交事件
    document.getElementById('addDirectoryForm').addEventListener('submit', function(e) {
        e.preventDefault();
        if (currentEditDirectoryId) {
            updateDirectory();
        } else {
            addDirectory();
        }
    });
    
    // 绑定选择路径按钮事件
    document.getElementById('selectPathBtn').addEventListener('click', function() {
        selectDirectoryPath();
    });
});

// 加载目录列表
function loadDirectories() {
    fetch('/api/directories')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const tbody = document.querySelector('#directoriesTable tbody');
                tbody.innerHTML = '';
                
                if (data.data.length === 0) {
                    const row = document.createElement('tr');
                    row.innerHTML = `
                        <td colspan="4" class="text-center">暂无目录数据</td>
                    `;
                    tbody.appendChild(row);
                } else {
                    data.data.forEach(directory => {
                        const row = document.createElement('tr');
                        row.innerHTML = `
                            <td>${directory.id}</td>
                            <td>${directory.path}</td>
                            <td>${directory.description || ''}</td>
                            <td>
                                <button class="btn btn-sm btn-primary" onclick="editDirectory(${directory.id})">编辑</button>
                                <button class="btn btn-sm btn-danger" onclick="deleteDirectory(${directory.id})">删除</button>
                            </td>
                        `;
                        tbody.appendChild(row);
                    });
                }
            } else {
                alert('加载目录列表失败: ' + data.error);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('加载目录列表时发生错误');
        });
}

// 选择目录路径
function selectDirectoryPath() {
    // 调用后端API选择目录
    fetch('/api/select-directory', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            document.getElementById('directoryPath').value = data.path;
        } else {
            alert('选择目录失败: ' + (data.message || data.error));
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('选择目录时发生错误: ' + error.message);
    });
}

// 添加目录
function addDirectory() {
    const path = document.getElementById('directoryPath').value;
    const description = document.getElementById('directoryDescription').value;
    
    if (!path) {
        alert('目录路径不能为空');
        return;
    }
    
    fetch('/api/directories', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            path: path,
            description: description
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('目录添加成功');
            // 清空表单
            document.getElementById('addDirectoryForm').reset();
            // 重新加载目录列表
            loadDirectories();
        } else {
            alert('添加目录失败: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('添加目录时发生错误');
    });
}

// 编辑目录
function editDirectory(directoryId) {
    // 获取目录详情
    fetch('/api/directories/' + directoryId)
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const directory = data.data;
                
                // 填充表单
                document.getElementById('directoryPath').value = directory.path;
                document.getElementById('directoryDescription').value = directory.description || '';
                
                // 设置当前编辑的目录ID
                currentEditDirectoryId = directoryId;
                
                // 更改按钮文本
                const submitButton = document.querySelector('#addDirectoryForm button[type="submit"]');
                submitButton.textContent = '更新';
                submitButton.classList.remove('btn-primary');
                submitButton.classList.add('btn-success');
                
                // 滚动到表单顶部
                document.querySelector('#addDirectoryForm').scrollIntoView({ behavior: 'smooth' });
            } else {
                alert('获取目录信息失败: ' + data.error);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('获取目录信息时发生错误');
        });
}

// 更新目录
function updateDirectory() {
    const path = document.getElementById('directoryPath').value;
    const description = document.getElementById('directoryDescription').value;
    
    if (!path) {
        alert('目录路径不能为空');
        return;
    }
    
    fetch('/api/directories/' + currentEditDirectoryId, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            path: path,
            description: description
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('目录更新成功');
            // 重置表单
            resetDirectoryForm();
            // 重新加载目录列表
            loadDirectories();
        } else {
            alert('更新目录失败: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('更新目录时发生错误');
    });
}

// 重置目录表单
function resetDirectoryForm() {
    // 清空表单
    document.getElementById('addDirectoryForm').reset();
    
    // 重置编辑状态
    currentEditDirectoryId = null;
    
    // 恢复按钮文本
    const submitButton = document.querySelector('#addDirectoryForm button[type="submit"]');
    submitButton.textContent = '添加';
    submitButton.classList.remove('btn-success');
    submitButton.classList.add('btn-primary');
}

// 删除目录
function deleteDirectory(directoryId) {
    if (confirm('确定要删除这个目录吗？')) {
        fetch('/api/directories/' + directoryId, {
            method: 'DELETE'
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('目录删除成功');
                loadDirectories();
                
                // 如果正在编辑被删除的目录，重置表单
                if (currentEditDirectoryId === directoryId) {
                    resetDirectoryForm();
                }
            } else {
                alert('删除目录失败: ' + data.error);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('删除目录时发生错误');
        });
    }
}