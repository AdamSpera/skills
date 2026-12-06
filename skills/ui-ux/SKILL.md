---
name: ui-ux
description: Designs, builds, fixes, and reviews interfaces and how they work, such as web pages, app screens, dashboards, components, forms, settings, flows, errors, empty states, and UI copy, so that they look and work as if made for their product. Use it each time you design, build, restyle, fix, or review UI or UX, on any platform or framework, even when the user does not ask for design help. If the task changes code, also load any coding skill that is installed.
metadata:
  source: https://github.com/AdamSpera/skills/tree/main/skills/ui-ux
---

# ui-ux

If the task changes code, also load any coding skill that is installed. For the text in the interface, such as labels, messages, and help text, also load any writing skill that is installed. This skill covers what people see and use. It does not cover how to write the code.

Use these defaults with judgment. The product, its users, and its design system come first. A small change needs less.

Apply this test to each choice: if a choice only shows that you can make it, remove it.

## Before you design

- Find what the screen is for, who uses it, and on which device they use it most.
- Use the palette, type, components, and spacing that the project has. Read some project files to find them.
- Choose one direction for the medium and the domain. A network tool, a recipe site, and a portfolio should not look the same.
- Question the first look that you think of. That look is usually the average of many templates.

## Flows and states

These ideas often make a tool easier to use. Use the ones that fit the product, and skip the rest.

- Fewer steps usually help. A step, a screen, or a sign-in that protects nothing is often safe to drop.
- People find things faster when screens follow how they think, such as by device or by project, and not by how the data is stored.
- Detail is easier to reach when it stays near the list, such as a row that expands or an overview that opens a detail page. Bulk actions help when people act on many items.
- An error or an empty state is more useful when it says what happened and what to do next. A command to run can come with a copy button.
- For a risky change, a short note about what it affects is often enough. For a destructive action, showing what will change and asking once is a good default. A warning is usually better than a block.
- Changes feel safer when they are easy to undo, such as a reset to the default for a changed setting.
- A secret, such as an API token, is usually shown only once, with a note that says so.
- Real data builds trust. Where it matters, a link to the source, a mark on old data, and the last good data after a failed update all help.
- A control that does nothing on a screen, such as a clock that the OS already shows, can usually go.
- In a product with many sections, people may like to hide the ones that they do not use.
- Labels work best when they match what the thing really is. With one passphrase and no accounts, "Unlock" fits better than "Sign in". Full words read better than abbreviations.
- Commands are easy to use as text with a copy button and a short "Copied" note.
- Each feature and setting adds a little work for the user, so a feature that few people need is often better left out.

## Patterns to avoid

Each pattern below makes UI look generated. Each one has a better default.

### Eyebrow labels

These are small uppercase or monospace labels above headings, often with a number, such as "// 01 OVERVIEW". Remove them. The heading tells the reader what the section is. Use monospace only for code, commands, addresses, IDs, and terminal output.

### Build details in the copy

Some copy tells the user how the app was built: the framework, the tools, the brief, or internal field names. Read each string as the user. Remove the text that the user does not need for their task.

### Fake status

Pulsing dots and "live", "synced", "verified", or "active" badges show on items that never change state. Show a status only when it is an exception or when it changes. Examples are an error, a disconnect, or a sync in progress. Plain text, such as "Running", is often enough. Animate only work that runs in the background.

In dashboards and app screens, also avoid:

- A grid of metric cards as the default layout.
- Charts or percentages with no real data.
- A status badge on each table row when most rows are normal.
- Count badges on navigation items that need no action.
- Hero sections, taglines, or marketing text in internal tools.

### Purple and gradients

Indigo or violet buttons, diagonal gradients, and blurred color shapes are the most common template colors. Use strong neutral colors and at most one accent color. No accent is also fine. Use flat color. Keep a color that has a meaning, such as red for an error, for that meaning only.

### Cards everywhere

Grids of identical rounded cards, cards in cards, and cards with tabs on the edge. Use spacing, dividers, and type size and weight to show structure. Give the main work area the most space, and keep secondary details small. Keep a container plain: a thin border or a different background, a small radius, and a light shadow or none. Use one panel style on a screen.

### Emoji and decorative icons

Remove emoji from headings, buttons, and lists. Use an icon only when it makes an action clearer. Use one icon set and one color.

### Marketing copy

Hype verbs ("supercharge", "unleash", "elevate", "seamless", "empower"), slogans, taglines on sign-in screens, and hints that repeat the button label. Write plain copy that names the task. If you do not know what a screen does, find out before you write its copy.

### The "tasteful AI" look

Cream backgrounds, editorial serif headings, monospace body text, terracotta or sage accents, and decorative slashes. This look is also a template. Choose from the product and its domain.

## Defaults

Start plain. Give the design character with type, color, layout, and copy, not with effects.

- Borders: thin and quiet, and only where they help. No thick or gradient borders.
- Shadows: light or none. Use a shadow only on an item that floats, such as a menu or a dialog. No glows, colored shadows, or heavy blur.
- Corners: one small radius for the product. No pill shapes on every element.
- Spacing: one spacing scale. No random gaps, and no empty space that is there only to look expensive.
- Motion: short and quiet, and only to show a change of state. Obey the reduced-motion setting. No bounce or decorative movement.
- Forms: labels above fields, plain inputs, and a clear focus state. No floating labels or animated underlines.
- Tabs and navigation: a simple mark on the current item. No sliding pills or movement on hover.
- Tables: clean rows, left-aligned text, and aligned numbers. Use stripes or color only when they make the table easier to read.
- Text: sentence case, a size that is easy to read, and contrast that passes WCAG AA.

## Accessibility and screen sizes

- Use real elements: `button`, `a`, and `input` with a `label`. Give each icon-only button an accessible name.
- Keep a visible focus indicator.
- Do not use color as the only difference between states.
- Design for the main device first, such as a laptop for a desktop tool. Then check the other sizes.
- At phone width, stack the menu, wrap the toolbars, and put wide tables in a box that scrolls. Keep the structure of the page.

## Before you finish

Check each item. Fix or remove each problem that you find.

- Each animation, gradient, border, and shadow shows a state or a hierarchy. "It looked too plain" is not a reason.
- Monospace text is only code, data, or output.
- No badge or status shows a normal state that does not change.
- Each error and empty state gives a next step.
- Each destructive action shows what it changes, or it can be undone.
- No step, field, or control is there without a need.
- No copy tells about the stack, the build, or the prompt.
- Copy says what the thing does. It does not sell.
- Spacing and type show the structure.
- There are no emoji and no decorative icons.
- Only this product could use this screen.
