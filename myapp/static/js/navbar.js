  const toggleBtn = document.getElementById("navToggle");
  const navList = document.querySelector(".nav-list");

  toggleBtn.addEventListener("click", () => {
    navList.classList.toggle("active");
  });