// Shows the current year in the copyright box
document.getElementById("year").textContent = new Date().getFullYear();

// Contact form: opens the visitor's email app with the message ready to send
document.getElementById("contactForm").addEventListener("submit", function (event) {
  event.preventDefault();
  const name = document.getElementById("name").value.trim();
  const email = document.getElementById("email").value.trim();
  const message = document.getElementById("message").value.trim();
  const subject = encodeURIComponent("Website message from " + name);
  const body = encodeURIComponent(
    "Name: " + name + "\nEmail: " + email + "\n\nMessage:\n" + message
  );
  window.location.href = "mailto:uttomite@gmail.com?subject=" + subject + "&body=" + body;
});

// Skill slideshow: moves one box every 2.5 seconds
const slider = document.getElementById("slider");

function slide(direction) {
  const step = slider.querySelector(".skill-card").offsetWidth + 14;
  const end = slider.scrollWidth - slider.clientWidth - 5;
  if (direction > 0 && slider.scrollLeft >= end) {
    slider.scrollTo({ left: 0, behavior: "smooth" });
  } else if (direction < 0 && slider.scrollLeft <= 5) {
    slider.scrollTo({ left: slider.scrollWidth, behavior: "smooth" });
  } else {
    slider.scrollBy({ left: direction * step, behavior: "smooth" });
  }
}

document.getElementById("next").addEventListener("click", () => slide(1));
document.getElementById("prev").addEventListener("click", () => slide(-1));

// The slideshow pauses while the cursor is on it
setInterval(() => {
  if (!slider.matches(":hover")) slide(1);
}, 2500);