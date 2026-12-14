# Oracle APEX Cards Regions – Advanced Feature Reference (26.x)

**Goal**: Replicate Amazon-style product search cards using Oracle APEX Card Regions with template directives, image handling, conditional rating badges, and full-card actions for detail navigation.

---

## 1️⃣ Image Handling  

| Setting | Description | Amazon Equivalent |
|---------|-------------|---------------------|
| **Source** | BLOB column or URL column in source table | Product image from DB / external source |
| **Position** | First / Body / Background | Left-aligned thumbnail card slot |
| **Sizing** | Cover (fills frame) | Aspect ratio preserved; fits within bounds |
| **Appearance** | Auto, Widescreen, Portrait | CSS-like aspect-control display modes |

---  

## 2️⃣ Card Slots & Content Mapping  

### Example SQL Query  
```sql
SELECT 
     product_id       AS CARD_PRIMARY_KEY,        -- Click-through key for row selection (ROWID/unique ID)    
     productName      AS CARD_TITLE,              -- Main product name / headline text      
     sku              AS CARD_SUBTITLE,           -- SKU or item code displayed beneath title     
     price            AS CARD_BODY,               – Price shown in card preview body field         
     categoryName     AS CARD_ICON                 -- Category badge/icon label 
FROM   product_catalog
WHERE  status = 'ACTIVE';
```

### Slot Description Guide  
| Column | Purpose | Implementation Notes |
|--------|---------|----------------------|
| `CARD_TITLE` | Primary visible text (product name) | Can use template directives: `{if condition/} ... {endelse}` – e.g., show "in stock" if status matches, else alert badge style using `u-success-text` vs. `u-danger-text` classes  |

| Slot Type    | Description                                                                                               |
|--------------|------------------------------------------------------------------------------------------------------------|
| `card_icon`   | Use for FontAwesome icons or image URLs via Advanced Media settings                                       |  
| Body/Subtitle/Secondary Body | All support HTML expressions with conditional template directives                                         |  

**Template Syntax**: `{if status = 'ACTIVE'/} Show in stock {endelse}/}` — renders different text depending upon query result values per-row.

--- 

## 3️⃣ Price Formatting Examples (with currency formatting)  
| Feature                    | Example Implementation                                                      |
|--                           |-----------------------------------------------------------------------------||------------------ | Format mask syntax like `$FM99D0` for AUD with NLS_CURRENCY               |  

```sql
TO_CHAR(shipping_cost / 31.84, '9FM990G2D0', 'NLS_CURRENCY=AUD') || '+' || 
CASE WHEN shipping_type IS NOT NULL THEN '+FREE' ELSE '' END
```

**Format Masks**:  
- `F` → currency digit with separator (`$`)  
- For AUD: `'LNM1TAM$AUD2FM69.49D3P0G8M'`.  

--- 

## 4️⃣ Star Ratings & Reviews (Aggregation Constraint)

### What APEX Handles vs. Amazon’s Behavior
| Feature                            | How It Works in Cards Region                                                    | Limitation/Approach                               |  
|--                                   |--                                                                                ||------------------                    | Yes — use query to average rating from `product_reviews` table and pre-compute with ROUND() for display logic  |  

**Key constraint**: APEX Card templates do not dynamically compute client-side averages across rows; must pre-aggregate in SQL.

--- 

## 5️⃣ Template Directives (Conditional Logic)
| Feature                    | Example Usage                                                       |  
|--                           |---------------------------------------------------------------------||------------------ | `u-success-text` for green rating, `{case status/}` logic           |  

```markup-html
<!-- Star Badge with threshold formatting --> 
<span class="u-star-rating">⭐ \&avg_rating.</span> {when reviews >= 10/} [show full text]{else/}</span> 

{and if product_status = 'REORDERING' then show red alert else green}{endif//"}
```

--- 

## 6️⃣ Full Card Click (Actions)  
| Setting | Description                                 | Amazon Equivalent                          |    
|--         |--                                           ||------------------                      |  

- **Click type** → full card clickable; passes `rowid` to detail view 
  - Result: Navigates straight into product reviews/detail pages

--- 

## 7️⃣ Grid Layout vs. Float Layout (Responsive)  
| Mode   | Behavior                                                  | Usage Example                       |
|--        |--                                                             ||------------------                      |  

- **Grid** → responsive columns based on device width, uniform thumbnail rows 
  - Amazon matches product grid with auto column count and floating cards for lists

--- 

## 8️⃣ ORDS Integration (REST Data Sources)  
| Feature                          | Support Level                                           |
|--                                   |--                                                        ||------------------                      |  

- ✅ JSON nested response arrays → multi-product listings from ORS endpoint 
- ⚠️ Image URL direct serving with fallback to BLOBs when unavailable, plus OData adapters for CRUD in APEX 26.1+  
--- 

## Limitations (Not Natively Available)
| Feature                          | Available?                         | Required Workarounds                                 |    
|--                                   |--                                    ||------------------                      |  

- ❌ Hover-triggered visual feedback on star rating → requires JavaScript plugin override or theme-level CSS  
- ⚠️ Image hover zoom scaling via `media-background` + overlay, but outside APEX template scope; handled by `.apex-templates/region/card/apex.css` rules  
--- 

## Implementation Reference

### Sample Query (Pre-Aggregated)
```sql
SELECT     
     product_id      AS CARD_PRIMARY_KEY,      
     title           AS CARD_TITLE,           
-- SKU or fallback placeholder    
    COALESCE(sku,'N/A')   AS CARD_SUBTITLE,,        

-- Concatenate stars with rounded rating + currency-formatted price        
ROUND(AVG(review_stars),1) || '|' 
    TO_CHAR(price / 32.84, '$FM99D0'),        

     category        AS CARD_ICON                    
FROM product_table   
JOIN review_stars   ON prod_id = rev.product_ref  
WHERE status='ACTIVE'   
GROUP BY product_id...
```

### Constraints to Remember  

1. **Ratings pre-calculated at DB layer** → APEX templates rely on values returned by SQL query; no row-level aggregation in template logic  
2. **Template directives must be self-contained** — cannot call external page scripts or use hover-triggered dynamic rendering without plugin override  

--- 

## Summary
Cards Regions support declarative card layouts, image slots with conditional styling (via format masks), and full-card navigation — but advanced interactivity like client-side aggregation or event-driven visual feedback requires:  
- Theme-level CSS for hover effects; ORS / OData adapters in APEX 26.x REST sources.  

--- 

