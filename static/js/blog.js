// Blog plugin JavaScript functionality
document.addEventListener('DOMContentLoaded', function() {
    console.log('Blog plugin loaded');
    
    // Add click handlers for post cards
    const postCards = document.querySelectorAll('.post-card');
    postCards.forEach(card => {
        // Only add click handler if we're on the list view (has a "Read More" link)
        const readMoreLink = card.querySelector('.post-link');
        if (readMoreLink) {
            card.addEventListener('click', function(e) {
                // Don't trigger if clicking on the link itself
                if (e.target.tagName === 'A') return;
                
                window.location.href = readMoreLink.href;
            });
            
            // Add hover effect
            card.style.cursor = 'pointer';
        }
    });
});
