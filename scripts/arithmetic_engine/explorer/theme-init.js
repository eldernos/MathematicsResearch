try {
  const theme = localStorage.getItem("explorer-theme");
  if (theme === "light" || theme === "dark") document.documentElement.dataset.theme = theme;
} catch {
  // The default follows the operating system when storage is unavailable.
}
