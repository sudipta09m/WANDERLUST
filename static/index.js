
// HAMBURGER MENU TOGGLE
function toggleMenu() {
    const navLinks = document.getElementById("navLinks");
    const menuButton = document.querySelector(".menu-icon");
    const isExpanded = menuButton.getAttribute("aria-expanded") === "true";

    navLinks.classList.toggle("show", !isExpanded);
    menuButton.setAttribute("aria-expanded", String(!isExpanded));
}
