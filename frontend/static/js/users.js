let usersData = [];

async function fetchUsers() {
    try {
        // Always call frontend proxy
        const res = await fetch(`/api/users`);
        usersData = await res.json();
        renderTable(usersData);
    } catch (err) {
        console.error(err);
        document.getElementById('usersBody').innerHTML =
            '<tr><td colspan="3" class="text-center text-red-500">Failed to load users</td></tr>';
    }
}

function renderTable(data) {
    const tbody = document.getElementById('usersBody');
    tbody.innerHTML = '';
    if (data.length === 0) {
        tbody.innerHTML = '<tr><td colspan="3" class="text-center">No users found</td></tr>';
        return;
    }
    data.forEach(user => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td class="border px-4 py-2">${user.id}</td>
            <td class="border px-4 py-2">${user.name}</td>
            <td class="border px-4 py-2">${user.email}</td>
        `;
        tbody.appendChild(tr);
    });
}

// Filter users by ID
document.getElementById('searchInput').addEventListener('input', (e) => {
    const query = e.target.value.trim();
    if (query === '') {
        renderTable(usersData);
        return;
    }
    const filtered = usersData.filter(u => u.id.toString() === query);
    renderTable(filtered);
});

fetchUsers();
