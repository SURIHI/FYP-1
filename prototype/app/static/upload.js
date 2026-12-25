const form = document.getElementById("upload");
const button = form.querySelector("button");
const statusText = document.getElementById("status");
const MAX_BYTES = 100 * 1024 * 1024;

function show(message, isError) {
  statusText.textContent = message;
  statusText.className = isError ? "error" : "";
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (document.getElementById("file").files[0].size > MAX_BYTES) {
    show("The video is larger than 100 MB.", true);
    return;
  }
  button.disabled = true;
  show("Checking the video. This can take a minute.", false);
  try {
    const response = await fetch("/api/detect", { method: "POST", body: new FormData(form) });
    const body = await response.json().catch(() => ({}));
    if (response.ok) {
      location.href = "/results/" + body.id;
      return;
    }
    show(typeof body.detail === "string" ? body.detail : "Something went wrong. Please try again.", true);
  } catch {
    show("The server could not be reached. Check that it is running.", true);
  }
  button.disabled = false;
});
