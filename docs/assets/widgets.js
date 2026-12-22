/* "Try it" controls. Every picture shown was compiled from the edited example.
 * Without scripts the controls stay hidden and the default picture remains. */
(() => {
  function setUp(box) {
    const controls = box.querySelector(".try-controls");
    if (!controls || box.dataset.ready) return;
    box.dataset.ready = "1";
    const range = controls.querySelector("input[type=range]");
    const blank = controls.querySelector("input[type=checkbox]");
    const image = box.querySelector("img");
    const steps = range.dataset.steps.split(",");
    const update = () => {
      const width = steps[range.value];
      const stacked = blank.checked || Number(width) >= 50;
      const why = blank.checked ? "The empty line starts a new paragraph, so" : `At 0.${width}`;
      controls.querySelector("output").textContent = `0.${width}\\textwidth`;
      range.setAttribute("aria-valuetext", `0.${width} of the text width`);
      range.disabled = blank.checked;
      image.src = box.dataset.slider + (blank.checked ? "blank" : "w" + width) + ".png";
      image.alt = "Compiled result: " + (stacked ? "the second panel is below the first" : "two panels in one row");
      box.querySelector(".try-verdict").textContent =
        `${why} the two panels ${stacked ? "stack on two rows." : "share one row."}`;
    };
    range.addEventListener("input", update);
    blank.addEventListener("change", update);
    controls.hidden = false;
  }
  // The shared reader lets Previous/Next run under the margin column too.
  // Keep them as wide as the text. The hub edition styles its own reader.
  function alignPager() {
    const shadow = document.querySelector("econ-reader")?.shadowRoot;
    if (!shadow || shadow.querySelector("#course-pager") ||
        document.querySelector("script[data-textbook]")) return;
    const style = document.createElement("style");
    style.id = "course-pager";
    style.textContent =
      "@media(min-width:1100px){:host(:not(.ec-landing)) .pager{max-width:var(--measure,660px)}}";
    shadow.append(style);
  }
  const run = () => {
    alignPager();
    document.querySelectorAll(".try[data-slider]").forEach(setUp);
  };
  run();
  // The shared reader may move the article after this script runs.
  addEventListener("load", run);
})();
