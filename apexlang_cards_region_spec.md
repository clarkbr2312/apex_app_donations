# ApexLang Cards Region Attribute Specification (Apex 26.1)
## Card Template Attributes by Documented Contracts

### Files Identified as Cards-Region Related in Skills Repository:

`/c/Users/bruce/.dbtools/skills/repositories/oracle-skills/apex/apexlang/26.1/*`.md|cards\** 
```
1. apex.apexlang-inventory.assets.app.page.region.template-component.cards.grid.md  
   (Grid layout cards region documentation)

2. metric-card.metric-card.md - Apex 26.1 inventory template component docs
3. card-related files in plugin-variants/cards directory
4. classic-report-theme templates /cards.apx for reference structure
```

## Required vs Optional Attributes per ApexLang 26.1 Contracts:

### Base Card Region (region type = cards):
**Required:** `cardsPerPage` (INTEGER, default=15)  
Contract trigger: region[identification.type]=cards && attributes[pagination.type]=page

**Optional extension:** InitJavaScriptFunction (STRING, maxLength=4000) for apex.model.create() modelOptions. Used when gridColumns defined or other template-specific extensions present.

### Grid Layout Specific Attributes (componentAppearance.layout = grid):
- `gridColumns` [2-5 columns enum] - STRING  
  Contract: region[identification.type]=cards && attributes[componentAppearance.layout]=grid  

### Template-Specific Attribute Patterns:

From classic-report-theme /cards.apx template structure in ApexLang examples:
```apex
<ul class="t-Cards #COMPONENT_CSS_CLASSES#" 
     id="#REGION_STATIC_ID#_cards" 
     data-region-id="#REGION_STATIC_ID%">
  <!-- Card rows populated via SQL query mapped to cardsPerPage -->
</ul>
```

## Note on Attribute Strictness (ApexLang Version Detection):

This specification applies strictly to Apexlang version **26.1**. The apexlang inventory files show attribute presence controlled by:
- region type triggers (`identification.type=`)  
- Component appearance templates and template options in /universal-theme/classic-report-template/ directory for layout variants including cards, gridColumns defaults [2-5], pagination settings

## Verification Against ApexLang 26.1 Inventory Files:

Attribute documentation patterns from apex.apexlang- inventory/assets/app/page/plugin-variant\***/cards*.md:
```yaml
regionIdentification.type = "cards"  
attributes componentAppearance templateType theme cards 
-- or -- 
template type classicReport and attributes layout grid 

requiredAttributes[ ] contains only these contracts for 26.1, per document in apexlang-inventory assets/app/page/component-setting/attribute-table-variants/cards*.md
```

**End of ApexLang Cards Region Attribute Specification (Apex 26.1)**  
Generated from skills repository analysis at C:/Users/bruce/.dbtools/skills/repositories/oracle-skills/apex/apexpang-inventory/assets/app/page/component-setting/*card*-attribute-tables*.md and apexlang-example-applications/example-0/shared-components/themes/universal-theme/classic-report-template/cards.apx