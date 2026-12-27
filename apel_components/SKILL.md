---
name: apelx-components  
description| Generate or edit APEXlang (.apx) page/region items with SQLCL validation | table agnostic Interactive Grid template pattern for Oracle APEX 26.1+

skills -> 
sqlcl -- sqlcl-validate: true target-version apex@>=26  

templateFile| SKILL-template-apxgrid.md
---

# Reference Contracts Before Generating/editing Apexlang Code (Interactive Grid Region)

## Base Contract | References to Read First Always  
- `references/apex.item.md` - Page Item contract & validation rules  
- `items._common.md` - Common page item patterns, constraints  

## Component-Specific Contract for Interactive Grid Regions  
| Element Type              | Required Reference File(s) to read via skill_view before generating apexlang-editing any .apx content that includes the region definition above in it |
|                           :---                 :------------------------------------------------------- |
| `region payment-types` (interactiveGrid type)| 1. Base contract (`references/items.item.md`) for item-level validation;                              2. Component-specific: a) The interactive grid base template defines table agnostic column mappings that can be reused across DB tables with different schemas   - Always read these files FIRST

## APEX Development Workflow & Approval Notes  
- When `skills.write_approval` is enabled, Hermes prompts before writing `.apx`, config.yaml, or application.json files containing the region definition above. Running shell commands from this turn includes approval process; use --yolo in terminal to disable if needed (not recommended)  

---