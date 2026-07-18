const callBtn = document.getElementById("callBtn");
const status = document.getElementById("status");
const phoneInput = document.getElementById("phoneInput");
const connecting = document.getElementById("connecting");

function setConnecting(on) {
  connecting.classList.toggle("hidden", !on);
}

function setStatus(message, isError = false) {
  status.textContent = message;
  status.classList.toggle("error", isError);
}

callBtn.addEventListener("click", async () => {
  const phone = phoneInput.value.trim();
  if (!phone) {
    setStatus("Please enter a phone number.", true);
    return;
  }

  setConnecting(true);
  setStatus("Calling... Please wait.");

  try {
    const response = await fetch("/trigger_call", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ phone })
    });
    const result = await response.json();
    if (result.success) {
      setStatus(result.message);
    } else {
      setStatus(result.message || "Unable to trigger call.", true);
    }
  } catch (error) {
    setStatus("Network error while triggering call.", true);
  }

  setTimeout(() => {
    setConnecting(false);
  }, 1200);
});
