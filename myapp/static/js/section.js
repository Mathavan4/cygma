// Zoom images on scroll once
document.addEventListener('DOMContentLoaded', function() {
  const images = document.querySelectorAll('.image-card');

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('zoom-in');
        obs.unobserve(entry.target); // only zoom once
      }
    });
  }, { threshold: 0.3 }); // trigger when 30% visible

  images.forEach(img => observer.observe(img));
});
