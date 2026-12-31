(() => {
  "use strict";

  const itemSelector = "li.md-nav__item";

  function directChild(element, selector) {
    return Array.from(element.children).find((child) => child.matches(selector)) || null;
  }

  function ownAnchor(item) {
    const direct = directChild(item, "a.md-nav__link[href]");
    if (direct) return direct;
    const container = directChild(item, ".md-nav__container");
    return container ? container.querySelector(":scope > a.md-nav__link[href]") : null;
  }

  function itemLabel(item) {
    const source = ownAnchor(item) ||
      directChild(item, "label.md-nav__link, span.md-nav__link") ||
      directChild(item, ".md-nav__container");
    const text = source && (source.querySelector(".md-ellipsis") || source).textContent;
    return (text || "").replace(/\s+/g, " ").trim();
  }

  function itemLink(item) {
    const source = ownAnchor(item);
    if (source) return source;
    const nav = directChild(item, "nav.md-nav");
    const nested = nav && nav.querySelector("a.md-nav__link[href]");
    if (nested) return nested;
    return item.querySelector("a.md-nav__link[href]");
  }

  function childList(item) {
    const nav = directChild(item, "nav.md-nav");
    return nav ? (nav.querySelector(":scope > ul.md-nav__list") || nav.querySelector("ul.md-nav__list")) : null;
  }

  function isCurrent(item) {
    const ownLink = ownAnchor(item);
    const isActiveLink = Boolean(ownLink && ownLink.matches("a.md-nav__link--active, a[aria-current='page']"));
    return isActiveLink || (item.classList.contains("md-nav__item--active") && !childList(item));
  }

  function makeAnchor(item, active) {
    const source = itemLink(item);
    const anchor = document.createElement("a");
    anchor.className = "sep-book-link";
    anchor.textContent = itemLabel(item) || "Untitled section";
    if (source) anchor.href = source.href;
    if (active) {
      anchor.classList.add("is-active");
      anchor.setAttribute("aria-current", "page");
    }
    return anchor;
  }

  function renderTree(sourceList) {
    const list = document.createElement("ul");
    list.className = "sep-book-list";
    Array.from(sourceList.children)
      .filter((child) => child.matches(itemSelector))
      .forEach((sourceItem) => {
        const current = isCurrent(sourceItem);
        const nestedSource = childList(sourceItem);
        const hasCurrent = current || Boolean(nestedSource && nestedSource.querySelector("a.md-nav__link--active, a[aria-current='page']"));
        const item = document.createElement("li");
        if (current) item.classList.add("is-active");
        else if (hasCurrent) item.classList.add("has-active");

        const sourceLink = ownAnchor(sourceItem);
        if (sourceLink) {
          item.appendChild(makeAnchor(sourceItem, current));
        } else {
          const label = document.createElement("span");
          label.className = "sep-book-label";
          label.textContent = itemLabel(sourceItem) || "Section";
          item.appendChild(label);
        }

        if (nestedSource && nestedSource.children.length) item.appendChild(renderTree(nestedSource));
        list.appendChild(item);
      });
    return list;
  }

  function createPanel(className, title) {
    const panel = document.createElement("details");
    panel.className = "sep-book-panel " + className;
    const summary = document.createElement("summary");
    summary.className = "sep-book-panel__summary";
    summary.textContent = title;
    const heading = document.createElement("div");
    heading.className = "sep-book-panel__heading";
    heading.textContent = title;
    const body = document.createElement("div");
    body.className = "sep-book-panel__body";
    panel.append(summary, heading, body);
    return { panel, body };
  }

  function initialise() {
    const mainInner = document.querySelector(".md-main__inner");
    const primary = document.querySelector(".md-sidebar--primary");
    const secondary = document.querySelector(".md-sidebar--secondary");
    const content = document.querySelector(".md-content");
    const sourceNav = primary && primary.querySelector(".md-nav--primary");
    const rootList = sourceNav && sourceNav.querySelector(":scope > ul.md-nav__list");

    if (!mainInner || !primary || !content || !sourceNav || !rootList || mainInner.dataset.sepBookReady) return;

    const rootItems = Array.from(rootList.children).filter((child) => child.matches(itemSelector));
    if (!rootItems.length) return;

    const activeLink = sourceNav.querySelector("a.md-nav__link--active, a[aria-current='page']");
    let selectedRoot = activeLink && activeLink.closest(itemSelector);
    while (selectedRoot && selectedRoot.parentElement !== rootList) {
      selectedRoot = selectedRoot.parentElement && selectedRoot.parentElement.closest(itemSelector);
    }

    if (!selectedRoot) {
      selectedRoot = rootItems.find((item) => {
        const link = ownAnchor(item);
        return link && new URL(link.href, window.location.href).pathname === window.location.pathname;
      }) || rootItems[0];
    }

    const book = document.createElement("div");
    book.className = "sep-book-shell";
    book.setAttribute("aria-label", "Sovereign Engineering Platform reader");

    const chapters = createPanel("sep-book-chapters", "Chapters");
    const chapterList = document.createElement("ul");
    chapterList.className = "sep-book-list sep-book-chapter-list";
    rootItems.forEach((sourceItem) => {
      const current = sourceItem === selectedRoot;
      const item = document.createElement("li");
      if (current) item.classList.add("is-active");
      item.appendChild(makeAnchor(sourceItem, current));
      chapterList.appendChild(item);
    });
    chapters.body.appendChild(chapterList);

    const section = createPanel("sep-book-section", "In this chapter");
    const selectedTitle = itemLabel(selectedRoot);
    const context = document.createElement("div");
    context.className = "sep-book-context";
    context.textContent = selectedTitle || "Current chapter";
    section.body.appendChild(context);

    const selectedChildren = childList(selectedRoot);
    if (selectedChildren && selectedChildren.children.length) {
      section.body.appendChild(renderTree(selectedChildren));
    } else {
      const empty = document.createElement("p");
      empty.className = "sep-book-empty";
      empty.textContent = "This chapter has no additional pages.";
      section.body.appendChild(empty);
    }

    const reader = document.createElement("section");
    reader.className = "sep-book-reader";
    reader.setAttribute("aria-label", "Document");
    reader.appendChild(content);

    // The desktop grid intentionally reserves a variable gutter between
    // the chapter rail and the active chapter contents panel.
    const gutter = document.createElement("div");
    gutter.className = "sep-book-gutter";
    gutter.setAttribute("aria-hidden", "true");

    book.append(chapters.panel, gutter, section.panel, reader);
    mainInner.prepend(book);
    primary.hidden = true;
    if (secondary) secondary.hidden = true;
    const tabs = document.querySelector(".md-tabs");
    if (tabs) tabs.hidden = true;

    const panels = [chapters.panel, section.panel];
    const mobile = window.matchMedia("(max-width: 64em)");
    const syncPanelState = () => panels.forEach((panel) => { panel.open = !mobile.matches; });
    syncPanelState();
    if (mobile.addEventListener) mobile.addEventListener("change", syncPanelState);
    else mobile.addListener(syncPanelState);

    book.addEventListener("click", (event) => {
      if (!mobile.matches) return;
      if (event.target.closest("a[href]")) panels.forEach((panel) => { panel.open = false; });
    });

    mainInner.dataset.sepBookReady = "true";
    document.documentElement.classList.add("sep-book-reader-active");
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialise, { once: true });
  } else {
    initialise();
  }
})();
