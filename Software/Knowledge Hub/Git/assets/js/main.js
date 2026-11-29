const root = document.body.dataset.root || "";
const guideRoot = document.body.dataset.guideRoot || (root + "github-beyond-the-basics/");
const page = document.body.dataset.page || "home";

const navItems = [
  ["Home", root + "index.html", "home"],
  ["Guides", root + "guides.html", "guides"],
  ["Topics", root + "topics.html", "topics"],
  ["About", root + "about.html", "about"]
];

const header = document.getElementById("site-header");
if (header) {
  header.innerHTML = `
    <header class="site-header">
      <div class="container header-inner">
        <a class="brand" href="${root}index.html"><span class="brand-mark">G</span><span>Git Knowledge Hub</span></a>
        <button class="mobile-menu-button" type="button" aria-expanded="false" aria-controls="global-nav">Menu <span>☰</span></button>
        <nav class="global-nav" id="global-nav" aria-label="Main navigation">
          ${navItems.map(([label, href, key]) => `<a href="${href}" ${page === key ? 'aria-current="page"' : ""}>${label}</a>`).join("")}
          <a class="nav-github" href="https://github.com/mf-devsup" target="_blank" rel="noreferrer">GitHub ↗</a>
        </nav>
      </div>
    </header>`;
  const menuButton = header.querySelector(".mobile-menu-button");
  const nav = header.querySelector(".global-nav");
  menuButton.addEventListener("click", () => {
    const expanded = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!expanded));
    nav.classList.toggle("is-open", !expanded);
  });
}

const chapterData = [
  ["01-introduction", "Introduction — GitHub as a Development Platform", "Implemented and drafted"],
  ["02-repository-architecture", "Repository Architecture and Organization", "To be documented"],
  ["03-issues-and-templates", "GitHub Issues and Issue Templates", "Implemented and tested"],
  ["04-yaml-fundamentals", "YAML Fundamentals", "Implemented and tested"],
  ["05-github-projects", "GitHub Projects and Project Management", "Implemented and tested"],
  ["06-github-actions", "GitHub Actions Fundamentals", "Implemented and tested"],
  ["07-automatic-id-assignment", "Building an Automatic ID Assignment Workflow", "Implemented; scope limitation documented"],
  ["08-github-api", "Understanding the GitHub API", "Researched / to be expanded"],
  ["09-github-pages", "GitHub Pages and Documentation Websites", "Planned"],
  ["10-troubleshooting", "Troubleshooting and Common Mistakes", "To be expanded"],
  ["11-advanced-features", "Further Possibilities and Advanced Features", "Future possibilities"]
];

const catalogue = document.getElementById("chapter-catalogue");
if (catalogue) {
  catalogue.innerHTML = chapterData.map(([slug, title, status], index) => `
    <a class="chapter-row" href="chapters/${slug}.html">
      <span class="chapter-index">${String(index + 1).padStart(2, "0")}</span>
      <span class="chapter-row-title">${title}</span>
      <span class="chapter-row-status">${status}</span>
      <span class="chapter-arrow">→</span>
    </a>`).join("");
}

const sidebar = document.getElementById("guide-sidebar");
if (sidebar) {
  const currentFile = location.pathname.split("/").pop().replace(".html", "");
  sidebar.innerHTML = `
    <div class="sidebar-heading">ON THIS PAGE</div>
    <a class="sidebar-guide-link" href="${guideRoot}index.html">← Guide overview</a>
    <div class="sidebar-heading sidebar-heading-spaced">CHAPTERS</div>
    ${chapterData.map(([slug, title], index) => `<a class="sidebar-link ${slug === currentFile ? "active" : ""}" href="${guideRoot}chapters/${slug}.html"><span>${String(index + 1).padStart(2, "0")}</span>${title.replace(/^.*?— /, "")}</a>`).join("")}`;
}

if (page === "chapter") {
  const currentFile = location.pathname.split("/").pop().replace(".html", "");
  const currentIndex = chapterData.findIndex(([slug]) => slug === currentFile);
  const prev = document.querySelector("[data-prev]");
  const next = document.querySelector("[data-next]");
  if (prev) {
    if (currentIndex > 0) prev.href = `./${chapterData[currentIndex - 1][0]}.html`;
    else { prev.href = "../index.html"; prev.textContent = "← Guide overview"; }
  }
  if (next) {
    if (currentIndex < chapterData.length - 1) next.href = `./${chapterData[currentIndex + 1][0]}.html`;
    else { next.href = "../index.html"; next.textContent = "Back to guide overview →"; }
  }
}

const footer = document.getElementById("site-footer");
if (footer) {
  footer.innerHTML = `
    <footer class="site-footer">
      <div class="container footer-inner">
        <div><a class="brand brand-footer" href="${root}index.html"><span class="brand-mark">G</span><span>Git Knowledge Hub</span></a><p>Building. Exploring. Learning.</p></div>
        <div class="footer-meta"><span>Part of MF-devsup · Software</span><span>Practical knowledge, documented as we learn.</span></div>
      </div>
    </footer>`;
}
