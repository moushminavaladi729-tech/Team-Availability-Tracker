async function loadUsers() {
    try {
        const response = await fetch('/api/users');
        if (!response.ok) throw new Error("Failed to load users");

        const users = await response.json();

        const userList = document.getElementById('userList');

        let availableCount = 0;

        userList.innerHTML = '';

        users.forEach(user => {
            const isAvailable = Boolean(user.available);

            if (isAvailable) availableCount++;

            userList.innerHTML += `
                <div class="user">
                    <div>
                        <h3>${user.name}</h3>
                        <p>${user.role}</p>
                    </div>

                    <div>
                        <span class="status ${isAvailable ? 'available' : 'busy'}">
                            ${isAvailable ? '● AVAILABLE' : '● BUSY'}
                        </span>

                        <button onclick="toggleStatus(${user.id}, ${!isAvailable})">
                            ${isAvailable ? 'Set Busy' : 'Set Available'}
                        </button>
                    </div>
                </div>
            `;
        });

        document.getElementById('total').textContent = users.length;
        document.getElementById('available').textContent = availableCount;
        document.getElementById('busy').textContent = users.length - availableCount;

    } catch (error) {
        document.getElementById('userList').textContent =
            'Unable to load team members. Please refresh the page.';
        console.error(error);
    }
}

async function toggleStatus(id, status) {
    try {
        const response = await fetch(`/api/users/${id}`, {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                available: status
            })
        });

        if (!response.ok) throw new Error("Update failed");

        await loadUsers();

    } catch (error) {
        alert("Unable to update availability!");
        console.error(error);
    }
}

loadUsers();