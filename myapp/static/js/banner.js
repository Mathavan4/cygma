// static/myapp/js/banner.js
document.addEventListener('DOMContentLoaded', function () {
  const slider = document.getElementById('banner-slider');
  if (!slider) return;

  const slides = slider.querySelectorAll('.banner-slide');
  const prevBtn = document.getElementById('banner-prev');
  const nextBtn = document.getElementById('banner-next');
  const indicators = document.getElementById('banner-indicators');
  let current = 0;
  const total = slides.length;
  const AUTOPLAY_MS = 2000; // time between slides
  let autoplayTimer = null;

function showSlide(idx) {
  if (idx < 0) idx = total - 1;
  if (idx >= total) idx = 0;
  slider.style.transform = `translateX(-${idx * 100}%)`; // 🔥 slide effect
  if (indicators) {
    indicators.querySelectorAll('.indicator').forEach((dot, i) => {
      dot.classList.toggle('active', i === idx);
    });
  }
  current = idx;
}


  function nextSlide() { showSlide(current + 1); }
  function prevSlide() { showSlide(current - 1); }

  // attach buttons
  if (nextBtn) nextBtn.addEventListener('click', function () { stopAutoplay(); nextSlide(); });
  if (prevBtn) prevBtn.addEventListener('click', function () { stopAutoplay(); prevSlide(); });

  // indicators click
  if (indicators) {
    indicators.addEventListener('click', function (e) {
      if (e.target && e.target.classList.contains('indicator')) {
        const idx = parseInt(e.target.dataset.index, 10);
        if (!isNaN(idx)) { stopAutoplay(); showSlide(idx); }
      }
    });
  }

  // autoplay
  function startAutoplay() {
    if (autoplayTimer) return;
    autoplayTimer = setInterval(nextSlide, AUTOPLAY_MS);
  }
  function stopAutoplay() {
    if (autoplayTimer) { clearInterval(autoplayTimer); autoplayTimer = null; }
  }

  // pause on hover (optional)
  slider.addEventListener('mouseenter', stopAutoplay);
  slider.addEventListener('mouseleave', startAutoplay);

  // init
  showSlide(0);
  if (total > 1) startAutoplay();
});
