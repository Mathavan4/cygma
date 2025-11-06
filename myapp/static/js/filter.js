document.addEventListener("DOMContentLoaded", function () {
  const toggleBtn = document.getElementById("filterToggle");
  const filterMenu = document.querySelector(".filter-left");

  console.log("JS loaded");

  if (!toggleBtn || !filterMenu) {
    console.log("Filter elements not found!");
    return;
  }

  // Toggle filter open/close when button clicked
  toggleBtn.addEventListener("click", function (e) {
    e.preventDefault();
    console.log("Button clicked!");
    filterMenu.classList.toggle("show");
  });

  // Hide filter when any link is clicked
  filterMenu.querySelectorAll("a").forEach(link => {
    link.addEventListener("click", function () {
      filterMenu.classList.remove("show");
    });
  });

  // Hide filter when clicking anywhere outside of it
  document.addEventListener("click", function (e) {
    const clickedInside = filterMenu.contains(e.target) || toggleBtn.contains(e.target);
    if (!clickedInside && filterMenu.classList.contains("show")) {
      filterMenu.classList.remove("show");
      console.log("Closed by outside click");
    }
  });
});
