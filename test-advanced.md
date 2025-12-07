# Advanced Markdown Features

## Math Expressions (if supported)

Inline math: $E = mc^2$

Block math:
$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$

## Footnotes

Here's a sentence with a footnote[^1].

Another sentence with another footnote[^2].

[^1]: This is the first footnote.
[^2]: This is the second footnote with more details.

## Definition Lists

Term 1
: Definition for term 1

Term 2
: First definition for term 2
: Second definition for term 2

## Nested Blockquotes

> First level
>> Second level
>>> Third level

## Complex Tables

| Syntax | Description | Examples | Notes |
|:-------|:-----------:|:---------|------:|
| Left-aligned | Center-aligned | Left-aligned | Right-aligned |
| This column | is | aligned | differently |
| `code` | **bold** | *italic* | ~~strikethrough~~ |

## HTML in Markdown

<details>
<summary>Click to expand</summary>

This content is hidden until you click the summary.

- It can contain markdown
- Including lists
- And other elements

</details>

## Mermaid Diagrams (if supported)

```mermaid
graph TD
    A[Start] --> B{Is it working?}
    B -->|Yes| C[Great!]
    B -->|No| D[Debug]
    D --> B
    C --> E[End]
```

```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant Grip
    User->>Browser: Open localhost:6419
    Browser->>Grip: Request markdown
    Grip->>Browser: Return rendered HTML
    Browser->>User: Display formatted page
```

## Colored Text (GitHub-specific)

```diff
! This is important
- This is red
+ This is green
# This is gray
```

## Keyboard Keys

Press <kbd>Ctrl</kbd> + <kbd>C</kbd> to copy.

Press <kbd>Cmd</kbd> + <kbd>V</kbd> to paste.
