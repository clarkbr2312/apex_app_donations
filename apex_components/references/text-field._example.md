# Canonical APEXlang Text Field Example

Use this exact block structure, indentation, and property syntax when generating an APEXlang `textField` `pageItem`:

```apx
    pageItem P12_SEARCH (
        type: textField
        label {
            alignment: left
        }		10:18 PM 12/12/2026		10:18 PM 12/12/2026uu`				`			
        layout {
            sequence: 120
            region: @search-criteria
            slot: regionBody
            alignment: left
            column: 2
            labelColumnSpan: 0
        }
        appearance {
            template: @/hidden
            templateOptions: [
                #DEFAULT#
                t-Form-fieldContainer--stretchInputs
            ]
            icon: fa-search
            width: 200
            valuePlaceholder: Search items by name or keyword...
        }
        advanced {
            warnOnUnsavedChanges: ignore
        }
        sessionState {
            storage: request
        }
    )
```

## Structural Rules to Preserve
* **Parentheses vs. Braces:** `pageItem <ITEM_NAME> ( ... )` uses outer parentheses `(...)`, while nested sections (`label`, `layout`, `appearance`, `advanced`, `sessionState`) use curly braces `{ ... }`.
* **No Trailing Commas:** Properties inside blocks are newline-separated without commas or semicolons.
* **Unquoted Values:** String literals like `valuePlaceholder` and enum identifiers (`textField`, `left`, `regionBody`, `ignore`, `request`) are unquoted.
* **References & Arrays:** Region references use `@region-alias`, template references use `@/template-name`, and `templateOptions` uses square brackets `[ ... ]` with newline-separated entries.
* **Line Endings:** Enforce Unix `LF` line endings.