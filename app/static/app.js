const MAX_FILE_BYTES = 20 * 1024 * 1024;
const ALLOWED_EXTENSIONS = new Set(["jpg", "jpeg", "png"]);
const ALLOWED_TYPES = new Set(["image/jpeg", "image/jpg", "image/png"]);

const elements = {
  dropzone: document.getElementById("dropzone"),
  fileInput: document.getElementById("file-input"),
  status: document.getElementById("status-message"),
  error: document.getElementById("error-message"),
  previewPanel: document.getElementById("preview-panel"),
  previewImage: document.getElementById("preview-image"),
  filename: document.getElementById("filename-value"),
  resolution: document.getElementById("resolution-value"),
  size: document.getElementById("size-value"),
  format: document.getElementById("format-value"),
  orientation: document.getElementById("orientation-value"),
};

let currentPreviewUrl = null;
let latestRequest = 0;

function formatBytes(bytes) {
  if (bytes < 1024) return `${bytes} B`;
  const units = ["KiB", "MiB", "GiB"];
  let value = bytes / 1024;
  let unitIndex = 0;
  while (value >= 1024 && unitIndex < units.length - 1) {
    value /= 1024;
    unitIndex += 1;
  }
  return `${new Intl.NumberFormat("tr-TR", { maximumFractionDigits: 1 }).format(value)} ${units[unitIndex]}`;
}

function clearPreview() {
  if (currentPreviewUrl) URL.revokeObjectURL(currentPreviewUrl);
  currentPreviewUrl = null;
  elements.previewImage.removeAttribute("src");
  elements.previewPanel.hidden = true;
  elements.filename.textContent = "—";
  elements.resolution.textContent = "—";
  elements.size.textContent = "—";
  elements.format.textContent = "—";
  elements.orientation.textContent = "—";
}

function showError(message) {
  elements.error.textContent = message;
  elements.error.hidden = false;
  elements.status.textContent = "Görsel yüklenemedi.";
  elements.status.classList.remove("is-loading");
}

function validateFileBeforeUpload(file) {
  const extension = file.name.split(".").pop()?.toLowerCase() || "";
  if (!ALLOWED_EXTENSIONS.has(extension)) {
    return "Yalnızca JPEG veya PNG dosyaları seçebilirsiniz.";
  }
  if (file.type && !ALLOWED_TYPES.has(file.type.toLowerCase())) {
    return "Dosya türü JPEG veya PNG olmalı.";
  }
  if (file.size === 0) {
    return "Dosya boş. Başka bir görüntü seçin.";
  }
  if (file.size > MAX_FILE_BYTES) {
    return "Dosya boyutu 20 MiB sınırını aşıyor.";
  }
  return null;
}

async function uploadFile(file) {
  if (!file) return;

  const requestId = ++latestRequest;
  clearPreview();
  elements.error.hidden = true;
  const localError = validateFileBeforeUpload(file);
  if (localError) {
    showError(localError);
    return;
  }

  elements.status.textContent = "Görüntü doğrulanıyor…";
  elements.status.classList.add("is-loading");

  try {
    const response = await fetch("/api/upload", {
      method: "POST",
      headers: {
        "Content-Type": file.type || "application/octet-stream",
        "X-File-Name": encodeURIComponent(file.name),
      },
      body: file,
    });
    const result = await response.json().catch(() => ({}));
    if (requestId !== latestRequest) return;
    if (!response.ok) {
      showError(result.detail || "Görüntü doğrulanamadı. Başka bir JPEG veya PNG seçin.");
      return;
    }

    currentPreviewUrl = URL.createObjectURL(file);
    elements.previewImage.src = currentPreviewUrl;
    elements.filename.textContent = result.filename;
    elements.resolution.textContent = `${result.width} × ${result.height} px`;
    elements.size.textContent = formatBytes(result.size_bytes);
    elements.format.textContent = result.format;
    elements.orientation.textContent = result.orientation_applied ? "EXIF uygulandı" : "Varsayılan";
    elements.previewPanel.hidden = false;
    elements.status.textContent = "Görsel doğrulandı ve önizlemeye hazır.";
    elements.status.classList.remove("is-loading");
  } catch {
    if (requestId !== latestRequest) return;
    showError("Sunucuya bağlanılamadı. Uygulamanın çalıştığını kontrol edip yeniden deneyin.");
  }
}

elements.fileInput.addEventListener("change", (event) => {
  const file = event.target.files?.[0];
  event.target.value = "";
  uploadFile(file);
});

elements.dropzone.addEventListener("keydown", (event) => {
  if (event.key === "Enter" || event.key === " ") {
    event.preventDefault();
    elements.fileInput.click();
  }
});

elements.dropzone.addEventListener("dragover", (event) => {
  event.preventDefault();
  elements.dropzone.classList.add("is-dragging");
});

elements.dropzone.addEventListener("dragleave", (event) => {
  if (!elements.dropzone.contains(event.relatedTarget)) {
    elements.dropzone.classList.remove("is-dragging");
  }
});

elements.dropzone.addEventListener("drop", (event) => {
  event.preventDefault();
  elements.dropzone.classList.remove("is-dragging");
  uploadFile(event.dataTransfer?.files?.[0]);
});

window.addEventListener("beforeunload", () => {
  if (currentPreviewUrl) URL.revokeObjectURL(currentPreviewUrl);
});
