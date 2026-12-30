const menuToggle = document.getElementById("menuToggle");
if (menuToggle) {
  menuToggle.addEventListener("click", () => {
    document.querySelector(".topbar").classList.toggle("open");
  });
}

// Prevent selecting a past application deadline.
const deadline = document.querySelector('input[name="deadline"]');
if (deadline) {
  const today = new Date();
  const localToday = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
    .toISOString().split("T")[0];
  deadline.min = localToday;
}
