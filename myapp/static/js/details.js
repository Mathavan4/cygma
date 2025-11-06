// Handle filter click
document.querySelectorAll('.filter-text').forEach(el => {
    el.addEventListener('click', function () {
        // Remove active from all
        document.querySelectorAll('.filter-text').forEach(i => i.classList.remove('active'));
        // Add active to clicked
        this.classList.add('active');

        const filterId = this.dataset.id;

        // Fetch images from gallery view using query param
        fetch(`/gallery/?filter_id=${filterId}`)
            .then(response => response.json())
            .then(data => {
                const panel = document.getElementById('right-panel');
                panel.innerHTML = '';

                data.images.forEach(img => {
                    const div = document.createElement('div');
                    div.className = 'image-card';
                    div.innerHTML = `
                        <img src="${img.url}" alt="${img.caption}">
                        <p>${img.caption}</p>
                    `;
                    panel.appendChild(div);
                });

                // Animate images on load
                animateImages();
            });
    });
});

// ---------------- Scroll zoom-in effect ----------------

// Check if element is in viewport
function isInViewport(el) {
    const rect = el.getBoundingClientRect();
    return rect.top < window.innerHeight && rect.bottom > 0;
}

// Add 'visible' class to images in viewport
function animateImages() {
    document.querySelectorAll('.image-card img').forEach(img => {
        if (isInViewport(img)) {
            img.classList.add('visible');
        }
    });
}

// Run on scroll and on load
window.addEventListener('scroll', animateImages);
window.addEventListener('load', animateImages);
