
const loginForm = document.getElementById('loginForm');

if (loginForm) {
    loginForm.addEventListener('submit', async function(event) {
        event.preventDefault();

        const username = document.getElementById('username').value.trim();
        const password = document.getElementById('password').value;
        const message = document.getElementById('message');

        message.innerHTML = '';

        try {
            const response = await fetch('/api/v1/token/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    username: username,
                    password: password
                })
            });

            const data = await response.json();

            if (response.ok) {

                // Save JWT tokens
                localStorage.setItem('access_token', data.access);
                localStorage.setItem('refresh_token', data.refresh);

                // Save actual username
                localStorage.setItem('username', username);

                message.innerHTML = `
                    <div class="alert alert-success">
                        Login successful! Welcome ${username}.
                    </div>
                `;

                setTimeout(() => {
                    window.location.href = '/';
                }, 1000);

            } else {
                message.innerHTML = `
                    <div class="alert alert-danger">
                        Invalid username or password.
                    </div>
                `;
            }

        } catch (error) {
            console.error(error);

            message.innerHTML = `
                <div class="alert alert-danger">
                    Something went wrong. Please try again.
                </div>
            `;
        }
    });
}
