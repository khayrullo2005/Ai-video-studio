const tg = window.Telegram?.WebApp;
if (tg) { tg.ready(); tg.expand(); }
let mode = "text";
document.querySelectorAll(".tab").forEach(btn => btn.addEventListener("click", () => {
  document.querySelectorAll(".tab").forEach(x => x.classList.remove("active"));
  btn.classList.add("active"); mode = btn.dataset.mode;
  document.getElementById("prompt").classList.toggle("hidden", mode === "image");
  document.getElementById("promptLabel").classList.toggle("hidden", mode === "image");
  document.getElementById("imageField").classList.toggle("hidden", mode !== "image");
}));
document.getElementById("generate").addEventListener("click", async () => {
  const button = document.getElementById("generate"), result = document.getElementById("result");
  button.disabled = true; button.textContent = "⏳ Tekshirilmoqda...";
  result.classList.remove("hidden");
  try {
    const res = await fetch("/api/generate", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({
      mode, prompt:document.getElementById("prompt").value,
      image_url:document.getElementById("imageUrl").value,
      duration:Number(document.getElementById("duration").value),
      aspect_ratio:document.getElementById("ratio").value
    })});
    const data = await res.json();
    result.textContent = data.message || data.detail || "So‘rov qabul qilindi.";
  } catch(e) { result.textContent = "Server bilan aloqa yo‘q. Keyinroq urinib ko‘ring."; }
  finally { button.disabled = false; button.textContent = "✦ Video yaratish"; }
});
