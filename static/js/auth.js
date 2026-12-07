
document.addEventListener('DOMContentLoaded', function() {

    const accessToken = localStorage.getItem('access_token');
    const username = localStorage.getItem('username');

    // Display the actual logged-in username
    document.querySelectorAll('.auth-username').forEach(element => {
       element.textContent = username || localStorage.getItem('username') || 'User';
    });

    // Show Login only when logged out
    document.querySelectorAll('.login-link').forEach(element => {
        element.style.display = accessToken ? 'none' : '';
    });

    // Show username only when logged in
    document.querySelectorAll('.auth-user').forEach(element => {
        element.style.display = accessToken ? '' : 'none';
    });

    // Show Logout only when logged in
    document.querySelectorAll('.logout-link').forEach(element => {
        element.style.display = accessToken ? '' : 'none';
    });

    // Logout functionality
    document.querySelectorAll('.logout-link').forEach(button => {
        button.addEventListener('click', function(event) {
            event.preventDefault();

            localStorage.removeItem('access_token');
            localStorage.removeItem('refresh_token');
            localStorage.removeItem('username');

            window.location.href = '/';
        });
    });

});
