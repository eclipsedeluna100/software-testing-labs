(function () {
  const form = document.getElementById("contact-form");
  const successEl = document.getElementById("success-message");

  const ERRORS = {
    name: "Поле «Имя» обязательно для заполнения",
    email: "Поле «Email» обязательно для заполнения",
    emailFormat: "Введите корректный email (например, user@example.com)",
    message: "Поле «Сообщение» обязательно для заполнения",
    messageMin: "Сообщение должно содержать не менее 10 символов",
    agree: "Необходимо согласие на обработку данных",
    phone: "Некорректный формат телефона",
  };

  function clearErrors() {
    ["name", "email", "phone", "message", "agree"].forEach((field) => {
      const el = document.getElementById("error-" + field);
      if (el) el.textContent = "";
    });
    form.querySelectorAll(".invalid").forEach((el) => el.classList.remove("invalid"));
  }

  function setError(fieldId, message) {
    const errorEl = document.getElementById("error-" + fieldId);
    const inputEl = document.getElementById(fieldId);
    if (errorEl) errorEl.textContent = message;
    if (inputEl && inputEl.classList) inputEl.classList.add("invalid");
  }

  function validate() {
    clearErrors();
    let valid = true;

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const phone = document.getElementById("phone").value.trim();
    const message = document.getElementById("message").value.trim();
    const agree = document.getElementById("agree").checked;

    if (!name) {
      setError("name", ERRORS.name);
      valid = false;
    }

    if (!email) {
      setError("email", ERRORS.email);
      valid = false;
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setError("email", ERRORS.emailFormat);
      valid = false;
    }

    if (phone && !/^[\d\s+()-]{7,20}$/.test(phone)) {
      setError("phone", ERRORS.phone);
      valid = false;
    }

    if (!message) {
      setError("message", ERRORS.message);
      valid = false;
    } else if (message.length < 10) {
      setError("message", ERRORS.messageMin);
      valid = false;
    }

    if (!agree) {
      setError("agree", ERRORS.agree);
      valid = false;
    }

    return valid;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    successEl.hidden = true;

    if (!validate()) return;

    form.hidden = true;
    successEl.hidden = false;
  });
})();
