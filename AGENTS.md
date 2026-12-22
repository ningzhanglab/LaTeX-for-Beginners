# Course maintenance

## Published design: template only (required)

These rules come from the owner and apply to every page this repository publishes.

1. **Use only the Econ101 template.** Do not publish a page design or layout that the template does not have. That covers layout, colors, type, spacing, navigation, sidebar, buttons, icons and footers. Add no page-level CSS, theme or style overrides.
2. **Small components may be used freely.** Choose and combine any component from the template's library, such as Think first, Common mistake, Definition, Warning, Data table, Quiz, Two versions or Three places. Change only what is inside a component, and keep to the limits in the template's `SPEC.md`.
3. **Use the template's logo.** The header logo and the browser tab icon come from the template. Do not add another logo or redraw it.
4. **Fit the content to the template.** If something does not fit, rewrite or split the content. If it still does not fit, stop and ask the owner.
5. **Keep teaching activities**, and present them with the template's components.
6. **Page order and sidebar groups come from `paths` in `econ101.catalog.json`.** Update it when you add or move a page.

`python econ101.py` checks every page against the template and stops when it finds an element, class or style that the template does not have. Do not weaken that check or edit the archive in `design-system/`. The template, its library and `SPEC.md` are in that archive; design changes are made only in [econ101.net](https://github.com/ningzhanglab/econ101.net). See [the standalone build](ECON101.md).
