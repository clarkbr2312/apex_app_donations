---
name: apex_components
description: Generate or edit Oracle APEXlang (.apx) snippets, pages, regions, and page items. Always use this skill before generating any APEXlang code in chat or modifying any .apx file.
---

# APEXlang Reference Contracts

## 1. Base Contracts (Read Based on What You Are Creating or Editing)
Before generating or editing an `.apx` file, call `skill_view` to read **only** the base contract(s) matching the element(s) you are working on:

* **Working on any Page Item (`pageItem`):**
  * `references/apex.item.md`
  * `references/items._common.md`

## 2. Component-Specific Contracts (Read on Demand)
In addition to the base contracts above, read the specific file(s) matching the component requested via `skill_view`:

| Component Type | Additional Contract(s) to Read via `skill_view` |
| :--- | :--- |
| **Text Field** | 1. Always: `references/items.item.md`, \(base page item contract\)`; 2. ALWAYS first before generating any APXLANG code: read the component-specific file (e.g., `text-field._example.md`) for correct patterns/styles — this prevents syntax errors on generated fragments.



---

## APEX Development Workflow & Approval Notes
- When `skills.write_approval` is enabled, Hermes prompts before writing `.apx`, `.yml`, `config.yaml`, or `applications.json` files; running with `--yolo` disables approval prompts for that run.
- Confirm patch success when the tool result reports `verified: true` (disk hash confirmed) and includes the modified `.apx` path.