
const commentForm = document.getElementById('commentForm');

if (commentForm) {
    commentForm.addEventListener('submit', async function(event) {
        event.preventDefault();

        const postId = commentForm.dataset.postId;
        const body = document.getElementById('commentBody').value.trim();
        const message = document.getElementById('commentMessage');

        const accessToken = localStorage.getItem('access_token');

        // Check login
        if (!accessToken) {
            message.innerHTML = `
                <div class="alert alert-warning">
                    Please <a href="/login/">login</a> before submitting a comment.
                </div>
            `;
            return;
        }

        // Check empty comment
        if (!body) {
            message.innerHTML = `
                <div class="alert alert-danger">
                    Please write a comment first.
                </div>
            `;
            return;
        }

        try {
            const response = await fetch(`/api/v1/posts/${postId}/comments/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${accessToken}`
                },
                body: JSON.stringify({
                    body: body
                })
            });

            const data = await response.json();

            if (response.ok) {
                message.innerHTML = `
                    <div class="alert alert-success">
                        Comment submitted successfully! It will appear after admin approval.
                    </div>
                `;

                commentForm.reset();

            } else if (response.status === 401) {
                message.innerHTML = `
                    <div class="alert alert-warning">
                        Your login session has expired. Please login again.
                    </div>
                `;
            } else {
                message.innerHTML = `
                    <div class="alert alert-danger">
                        ${data.detail || JSON.stringify(data)}
                    </div>
                `;
            }

        } catch (error) {
            message.innerHTML = `
                <div class="alert alert-danger">
                    Something went wrong. Please try again.
                </div>
            `;
        }
    });
}
