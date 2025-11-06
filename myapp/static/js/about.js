// Smooth zoom-in animation on scroll - triggers every time

function animateBoxes() {
    const boxes = document.querySelectorAll('.desc-box');

    boxes.forEach(box => {
        const boxTop = box.getBoundingClientRect().top;
        const windowHeight = window.innerHeight;

        if (boxTop < windowHeight - 50) { // offset for smooth entry
            box.classList.add('zoom-in');
        } else {
            box.classList.remove('zoom-in'); // remove class when scrolled out
        }
    });
}

// Initial check
window.addEventListener('DOMContentLoaded', animateBoxes);
// Scroll check
window.addEventListener('scroll', animateBoxes);
