document.addEventListener('DOMContentLoaded', function() {
    const images = document.querySelectorAll('.image-card');
    let lastScrollTop = 0;

    function checkImages() {
        const st = window.pageYOffset || document.documentElement.scrollTop;
        const scrollingDown = st > lastScrollTop; // scroll direction
        lastScrollTop = st <= 0 ? 0 : st; // for mobile

        images.forEach(img => {
            const rect = img.getBoundingClientRect();
            const triggerPoint = window.innerHeight * 0.9;

            // If image is above viewport, remove zoom class (so it can trigger again)
            if (rect.top > window.innerHeight) {
                img.classList.remove('zoom-in');
            }

            // If scrolling down and image enters trigger zone
            if (scrollingDown && rect.top < triggerPoint) {
                img.classList.add('zoom-in');
            }
        });
    }

    window.addEventListener('scroll', checkImages);
    checkImages(); // initial check in case some images are visible
});