// Same behavior as the original Base44 contact forms: they show a thank-you
// message and send nothing anywhere. See MIGRATION.md ("Forms").
document.querySelectorAll("form").forEach(function (form) {
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    alert("Thank you for your message. We will get back to you soon!");
  });
});
