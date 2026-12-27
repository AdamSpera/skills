---
name: diagrams
description: Draws, edits, and reviews technical diagrams and explanatory GIFs. Use when the user asks for a diagram, flowchart, topology, packet layout, visual comparison, or animation of how something works.
metadata:
  source: https://github.com/AdamSpera/skills/tree/main/skills/diagrams
  install: npx -y skills@latest add AdamSpera/skills --skill diagrams -g -y
  related: AdamSpera/skills/ui, AdamSpera/skills/writing, AdamSpera/skills/coding
---

# diagrams

By default, create two distinct static diagrams for each concept. Each should be ready to publish on its own. Follow the user's requested count and format. For edits, work on the chosen version and preserve its style unless asked to change it. For a review, report what you found and how to fix it.

When available, use a UI skill for layout, a writing skill for labels, and a coding skill when writing code.

## Choose what to show

Pick one question the figure should answer for the reader. Cut details that don't help answer it. Keep names, values, and units consistent with the surrounding text. Label sample data and mark unknowns.

When offering alternatives, answer the same question with different layouts and supporting details. For example, show NAT as a packet crossing a router in A and compare the source IP and port before and after translation in B. Keep the facts consistent.

| Reader's question | What to draw |
|---|---|
| Where does it go? | Trace the route and label what travels along it. |
| What changes? | Show the change along the path. For several fields, align before and after values in columns. |
| What's included? | Draw the boundary and show the actual contents on each side. |
| How much space does it take? | Size parts against the same total. Use proportions only when you know the sizes. |
| In what order? | Put events on a shared timeline. |

For example, if an agent loads skills on demand, show the skill description inside the first request and the instructions outside. Label when the agent loads them.

## Draw the figure

- Use familiar symbols. For a simple network, draw recognizable devices with names below. When ports and values compete for space, use simple shapes with names inside.
- Group with space. Draw a box only when the boundary matters. Use white backgrounds and unfilled shapes. Skip tinted panels, shadows, gradients, decorative icons, and dot separators.
- Label things directly. Skip opening questions and takeaway titles. Center a useful calculation below the figure in the accent color. For example, label the links Inbound and Outbound and put `64 − 1 = 63` below the router.
- Use Inter for labels and JetBrains Mono for technical values and code. Check that the fonts load. If necessary, use system equivalents.

| Palette | Text and outlines | Secondary labels and links | Accent |
|---|---|---|---|
| Default | `#151E28` | `#495667` | `#0966B8` |
| Monochrome on request | `#141414` | `#5B5B5B` | `#101010` |

Use the accent for the relationship the reader should follow. Keep it clear without color through line weight, shape, or labels.

## Line things up

- Calculate positions from shared centers, edges, and gaps. Align matching objects across comparisons. Reserve room for the longest value.
- Center labels inside shapes with `text-anchor="middle"` and `dominant-baseline="central"`. Center multiline text as a block. Align row baselines, left-align code, and line up numbers by place value.
- Prefer straight links with angled bends. Use square bends to separate parallel paths. Start with 2 px lines at display size and 3 px for emphasis. Match open arrowheads or wide filled triangles to the symbols.
- In sequences, start with each message above its arrow near the sender. Center it above the arrow if the label crowds the sender.

## Animate only on request

Create an animation only if the user explicitly asks for a GIF or animation. Animate the chosen option. If they ask for motion up front, use the clearest approach and pair the animation with a standalone still unless they ask for the animation alone.

- Show one change at a time. Trace a link to show the active route or move a packet to follow its progress. Keep the camera and labels still. Move text only when its movement explains the process.
- Ease in and out. Allow about 1.45 seconds per link, a little less for short or repeated moves. Hold the result long enough to read.
- Render fixed-size SVG frames and encode the GIF with FFmpeg. Check the loop for jumps or drifting labels. On the web, use the still for reduced motion.

## Before you finish

- Render at the intended size and at phone width for web use. Check centering, spacing, arrow endpoints, overlaps, clipping, and font substitutions. Cut detail before shrinking text. Render again after fixes.
- Trace the flow and check values against the source. Hide the caption. Can you still see the point?
- Unless the user specifies a format, export each still as an editable SVG with a `viewBox` and a short `<desc>`, plus a full-resolution PNG. Keep the images noninteractive.

## Present the diagrams

- Show each image at full width, one below the next. Only combine alternatives into one image if the user asks.
- Give each option a short heading outside the artwork, such as `1A. Packet path` or `1B. Address changes`. Link its PNG and SVG directly below it.
- Lead with the diagrams. Skip the walkthrough of skills, style guides and routine checks in updates and replies. Mention limitations that affect how the user can use the files.
