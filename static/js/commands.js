// 命令管理JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // 加载命令列表
    loadCommands();
});

// 加载命令列表
function loadCommands() {
    fetch('/api/commands')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const tbody = document.querySelector('#commandsTable tbody');
                tbody.innerHTML = '';
                
                if (data.data.length === 0) {
                    const row = document.createElement('tr');
                    row.innerHTML = `
                        <td colspan="6" class="text-center">暂无命令数据</td>
                    `;
                    tbody.appendChild(row);
                } else {
                    data.data.forEach(command => {
                        const row = document.createElement('tr');
                        row.innerHTML = `
                            <td>${command.id}</td>
                            <td>${command.tool_name}</td>
                            <td>${command.directory_path}</td>
                            <td>${command.command}</td>
                            <td>${command.executed_at || ''}</td>
                            <td>
                                <button class="btn btn-sm btn-danger" onclick="deleteCommand(${command.id})">删除</button>
                            </td>
                        `;
                        tbody.appendChild(row);
                    });
                }
            } else {
                alert('加载命令列表失败: ' + data.error);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('加载命令列表时发生错误');
        });
}

// 删除命令
function deleteCommand(commandId) {
    if (confirm('确定要删除这个命令记录吗？')) {
        fetch('/api/commands/' + commandId, {
            method: 'DELETE'
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('命令记录删除成功');
                loadCommands();
            } else {
                alert('删除命令记录失败: ' + data.error);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            alert('删除命令记录时发生错误');
        });
    }
}