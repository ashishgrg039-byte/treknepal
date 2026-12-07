
const reviewForm = document.getElementById('reviewForm');

if (reviewForm) {
    reviewForm.addEventListener('submit', async function(event) {
        event.preventDefault();

        const trekId = reviewForm.dataset.trekId;
        const rating = document.getElementById('rating').value;
        const comment = document.getElementById('reviewComment').value;
        const message = document.getElementById('reviewMessage');

        const accessToken = localStorage.getItem('access_token');

        if (!accessToken) {
            message.innerHTML = `
                <div class="alert alert-warning">
                    Please <a href="/login/">login</a> before submitting a review.
                </div>
            `;
            return;
        }

        try {
            const response = await fetch(
                `/api/v1/treks/${trekId}/reviews/`,
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': `Bearer ${accessToken}`
                    },
                    body: JSON.stringify({
                        rating: Number(rating),
                        comment: comment
                    })
                }
            );

            const data = await response.json();

            if (response.ok) {
                message.innerHTML = `
                    <div class="alert alert-success">
                        Review submitted successfully!
                    </div>
                `;

                reviewForm.reset();

                setTimeout(() => {
                    window.location.reload();
                }, 1200);

            } else if (response.status === 401) {
                message.innerHTML = `
                    <div class="alert alert-warning">
                        Your login session has expired. Please login again.
                    </div>
                `;
            } else {
                   message.innerHTML = `
        <div class="alert alert-danger">
            <strong>Error ${response.status}</strong>
            <pre style="white-space: pre-wrap; margin-top: 10px;">${JSON.stringify(data, null, 2)}</pre>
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
