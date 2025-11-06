document.addEventListener('DOMContentLoaded', function() {
    const faqItems = document.querySelectorAll('.faq-item');

    faqItems.forEach(item => {
        const button = item.querySelector('.faq-question');
        const answer = item.querySelector('.faq-answer');

        button.addEventListener('click', function() {
            const isOpen = item.classList.contains('open');

            if (isOpen) {
                answer.style.maxHeight = '0';
                item.classList.remove('open');
            } else {
                answer.style.maxHeight = answer.scrollHeight + 'px';
                item.classList.add('open');
            }
        });
    });
});
