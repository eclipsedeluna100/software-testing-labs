(function () {
  const VALID_USER = "admin";
  const VALID_PASS = "secret123";

  const form = document.getElementById("login-form");
  if (!form) return;

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    const username = document.getElementById("username").value.trim();
    const password = document.getElementById("password").value;
    const errorEl = document.getElementById("error-msg");

    if (username === VALID_USER && password === VALID_PASS) {
      sessionStorage.setItem("authUser", username);
      window.location.href = "dashboard.html";
      return;
    }

    errorEl.textContent = "Неверный логин или пароль";
    errorEl.hidden = false;
  });
})();
