#!/usr/bin/env node
// Validates wiki page YAML frontmatter the way Quartz does.
//
// Quartz parses every page's frontmatter with js-yaml, and one malformed block
// aborts `npx quartz build` outright -- taking the GitHub Pages deploy with it
// (see .github/workflows/deploy.yml). js-yaml rejects duplicate mapping keys,
// so an update that appends a second `last_updated:` instead of editing the
// existing one is enough to freeze the published site until the red Actions
// run gets noticed. That happened on 2026-08-19 and went unseen for a week.

import { readFileSync } from "node:fs"
import yaml from "js-yaml"

let failed = 0

for (const file of process.argv.slice(2)) {
  let text
  try {
    text = readFileSync(file, "utf8")
  } catch {
    continue // deleted or renamed in this commit
  }

  const lines = text.split("\n")
  if (lines[0].trim() !== "---") continue // no frontmatter block to check

  const end = lines.findIndex((line, i) => i > 0 && line.trim() === "---")
  if (end === -1) {
    console.error(`${file}: frontmatter opened with '---' but never closed\n`)
    failed++
    continue
  }

  let data
  try {
    data = yaml.load(lines.slice(1, end).join("\n"))
  } catch (err) {
    // Reported verbatim: line numbers are relative to the frontmatter block,
    // matching what the failing `npx quartz build` prints.
    console.error(`${file}: ${err.message}\n`)
    failed++
    continue
  }

  // Quartz takes the displayed "Updated" date from the first of these keys it
  // finds (quartz/plugins/transformers/frontmatter.ts), and `last_updated`
  // comes last. Any of the others silently wins over `last_updated`: the
  // index page carried a stale `updated:` and showed 2026-11-27 for two weeks.
  const shadowing = ["modified", "lastmod", "updated", "last-modified"]
  for (const key of shadowing) {
    if (data && typeof data === "object" && key in data) {
      console.error(`${file}: '${key}:' overrides 'last_updated:' on the site; remove it and use 'last_updated:' only\n`)
      failed++
    }
  }
}

if (failed > 0) {
  console.error(`${failed} frontmatter problem(s) -- fix them before the site is built.`)
  process.exit(1)
}
