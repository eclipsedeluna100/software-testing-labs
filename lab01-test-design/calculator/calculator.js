(function () {
  const display = document.getElementById("display");
  const keys = document.getElementById("calc-keys");

  let firstOperand = null;
  let operator = null;
  let waitingForSecondOperand = false;
  let hasError = false;

  function updateDisplay(value) {
    display.textContent = value;
    display.classList.toggle("error", value === "Ошибка");
  }

  function formatResult(num) {
    if (!Number.isFinite(num)) return "Ошибка";
    const rounded = Math.round(num * 1e10) / 1e10;
    return String(rounded);
  }

  function reset() {
    firstOperand = null;
    operator = null;
    waitingForSecondOperand = false;
    hasError = false;
    updateDisplay("0");
  }

  function clearEntry() {
    if (hasError) {
      reset();
      return;
    }
    const text = display.textContent;
    if (text.length <= 1 || (text.length === 2 && text.startsWith("-"))) {
      updateDisplay("0");
    } else {
      updateDisplay(text.slice(0, -1));
    }
  }

  function inputDigit(digit) {
    if (hasError) reset();

    if (waitingForSecondOperand) {
      updateDisplay(digit);
      waitingForSecondOperand = false;
      return;
    }

    const current = display.textContent;
    if (current === "0") {
      updateDisplay(digit);
    } else {
      updateDisplay(current + digit);
    }
  }

  function inputDecimal() {
    if (hasError) reset();

    if (waitingForSecondOperand) {
      updateDisplay("0.");
      waitingForSecondOperand = false;
      return;
    }

    const current = display.textContent;
    if (!current.includes(".")) {
      updateDisplay(current + ".");
    }
  }

  function handleOperator(nextOperator) {
    if (hasError) return;

    const inputValue = parseFloat(display.textContent);

    if (operator && waitingForSecondOperand) {
      operator = nextOperator;
      return;
    }

    if (firstOperand === null) {
      firstOperand = inputValue;
    } else if (operator) {
      const result = calculate(firstOperand, inputValue, operator);
      if (result === "Ошибка") {
        hasError = true;
        firstOperand = null;
        operator = null;
        waitingForSecondOperand = false;
        updateDisplay("Ошибка");
        return;
      }
      firstOperand = result;
      updateDisplay(formatResult(result));
    }

    waitingForSecondOperand = true;
    operator = nextOperator;
  }

  function calculate(a, b, op) {
    switch (op) {
      case "+":
        return a + b;
      case "-":
        return a - b;
      case "*":
        return a * b;
      case "/":
        if (b === 0) return "Ошибка";
        return a / b;
      default:
        return b;
    }
  }

  function performEquals() {
    if (hasError || operator === null || waitingForSecondOperand) return;

    const inputValue = parseFloat(display.textContent);
    const result = calculate(firstOperand, inputValue, operator);

    if (result === "Ошибка") {
      hasError = true;
      firstOperand = null;
      operator = null;
      waitingForSecondOperand = false;
      updateDisplay("Ошибка");
      return;
    }

    updateDisplay(formatResult(result));
    firstOperand = null;
    operator = null;
    waitingForSecondOperand = false;
  }

  keys.addEventListener("click", function (e) {
    const button = e.target.closest("button");
    if (!button) return;

    const action = button.dataset.action;
    const value = button.dataset.value;

    switch (action) {
      case "digit":
        inputDigit(value);
        break;
      case "decimal":
        inputDecimal();
        break;
      case "operator":
        handleOperator(value);
        break;
      case "equals":
        performEquals();
        break;
      case "clear":
        reset();
        break;
      case "clear-entry":
        clearEntry();
        break;
    }
  });
})();
