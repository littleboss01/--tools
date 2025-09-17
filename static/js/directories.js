// 目录管理JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // 加载目录列表
    loadDirectories();
    
    // 绑定表单提交事件
    document.getElementById('addDirectoryForm').addEventListener('submit', function(e) {
        e.preventDefault();
        addDirectory();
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
    alert('编辑目录功能待实现，目录ID: ' + directoryId);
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