function setupLoginForm() {
    const form = document.getElementById('login-form');
    const errorBox = document.getElementById('error-box');
    if (!form) return;

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        errorBox.style.display = 'none';

        const username = document.getElementById('username').value.trim();
        const password = document.getElementById('password').value;

        try {
            const result = await apiFetch('/auth/login/', {
                method: 'POST',
                body: { username, password },
            });
            saveSession(result.username, result.token);
            window.location.href = 'index.html';
        } catch (err) {
            errorBox.textContent = err.message;
            errorBox.style.display = 'block';
        }
    });
}

function setupRegisterForm() {
    const form = document.getElementById('register-form');
    const errorBox = document.getElementById('error-box');
    if (!form) return;

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        errorBox.style.display = 'none';

        const username = document.getElementById('username').value.trim();
        const email = document.getElementById('email').value.trim();
        const password = document.getElementById('password').value;

        try {
            const result = await apiFetch('/auth/register/', {
                method: 'POST',
                body: { username, email, password },
            });
            saveSession(result.username, result.token);
            window.location.href = 'index.html';
        } catch (err) {
            errorBox.textContent = err.message;
            errorBox.style.display = 'block';
        }
    });
}

document.addEventListener('DOMContentLoaded', () => {
    renderNav();
    setupLoginForm();
    setupRegisterForm();
});
