# AGENTS.md

# Application Pages 

Each page is an individual ``.apx` file.

Pages are defined by a page layout. **Regions**,**page items**, **buttons**, **dynamic actions** and **processes**

## File naming convention

page file naming follows the format pxxxxx followed by the page alias    for example p00031-customer-details. Filenames  with page number less than 100 will be prefixed with p000xx.

Page 999 and higher are system generated pages for apex features and not part of the custom application.

## Component Patterns 

The below identifies pages   with validated apexlang components. These should be used only as examples. Attributes and values will vary by specific business requirements and DDL objects. 


### Standard page layout
Load skill apexlang-standard-page-layout
p00001-home.apx
## Card
### Breadcrumb region example
Load skill apexlang-breadcrumb-region
p00001-home.apx

### Cards region example
Load skill apexlang-cards-region-sql 
page00001-home

