/* Localize the two book-rail labels added by book-layout.js. */
(() => {
  const isRussian = () =>
    (document.documentElement.lang || "").toLowerCase().startsWith("ru") ||
    window.location.pathname.startsWith("/sovereign-engineering-platform/ru/") ||
    window.location.pathname === "/ru/" ||
    window.location.pathname.startsWith("/ru/");
  const replacements = new Map([
    ["CHAPTERS", "РАЗДЕЛЫ"],
    ["IN THIS CHAPTER", "В ЭТОМ РАЗДЕЛЕ"]
  ]);
  const apply = () => {
    if (!isRussian()) return;
    document.querySelectorAll("body *").forEach((node) => {
      if (node.children.length !== 0) return;
      const value = (node.textContent || "").trim();
      const translated = replacements.get(value);
      if (translated) node.textContent = translated;
    });
  };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", apply, { once: true });
  } else {
    apply();
  }
  new MutationObserver(apply).observe(document.documentElement, {
    childList: true,
    subtree: true
  });
})();
