// Copy the project list from the portfolio site, so the profile and the site never disagree.
// Usage: node sync_projects.mjs ../ratneshwarpandey12220865.github.io/index.html && python build_assets.py
import { readFileSync, writeFileSync } from "node:fs";
import vm from "node:vm";

const page = readFileSync(process.argv[2], "utf8");
const start = page.indexOf("var PROJECTS = [") + "var PROJECTS = ".length;
const end = page.indexOf("\n  ];", start) + "\n  ]".length;
const projects = vm.runInNewContext(`(${page.slice(start, end)})`);
writeFileSync(new URL("projects.json", import.meta.url), JSON.stringify(projects, null, 1) + "\n");
console.log(projects.length, "projects");
