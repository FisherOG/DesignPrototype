---
name: prototype-viewer
description: Turns a link or screenshots of mockups or a flow (Figma, Mobbin, Scrn, images) into a clickable prototype in a black viewer with a numbered Flow view, a Prototype view in a device mockup, block focus, theme switch, and comments that copy in one click. Use it whenever the user drops a design or flow link, even with no other words, asks for a prototype, прототип, кликабельный макет or флоу, or pastes comments copied from such a prototype to have them fixed.
---

# Prototype viewer

The user drops a link, often with nothing else, and expects a clickable prototype back. Do not ask what to do with the link. Build it, publish it, and say in one line what you assumed.

The viewer is finished code in `assets/shell.html`. You write only the screens, and `scripts/build.py` puts them in. Do not rewrite the viewer or restyle it per project: the user knows its controls, and it should feel the same every time. If the user asks for a change to the viewer itself, change a copy of the shell, use it for this prototype, and offer to update the skill.

The user wants the viewer bare: a small "Экран 2" in the corner, the view switch, and a short tool rail. Do not add titles, rulers, hints or decoration to it. Its buttons keep their shape when selected, lighten a little on hover, and send out a wave of light when pressed. Every icon shows its own state: sun or moon for the theme, a check after copying, a cross while a panel or a tool is open. Keep that rule for any control you add. Focus shows nothing but the block itself on a darkened page: no outline, no label, no buttons.

What the viewer already does, so you never build it: Flow and Prototype views, screen numbers, arrows drawn from the links, device frame chosen from the screen size, focus with everything else dimmed, theme switch (only when there are two themes), comments, copying the open ones, keyboard shortcuts.

## 1. Read the source

Take every screen of the flow, not a sample, in its order. Look at each one before you draw it.

| Link | How |
|---|---|
| `figma.com/design/…` | Load the Figma design-to-code guidance and open a session as the Figma tools ask. `get_metadata` on the node gives the frames and their exact sizes. `get_interaction_context` gives the real prototype links and transitions: use them, not guesses. Then `get_design_context` for each frame, `get_variable_defs` for colours and modes (a Dark mode means two themes), and `download_assets` for images and icons. |
| `scrn.gallery/app/{app}?tab=flows&flow={id}` | `get-flow` with the id, then `get-screens` ten ids at a time. `zones` are tappable areas in percent of the image. With an app link and no flow, `list-flows` for that app and take the flow the message points to, or the main one. |
| `mobbin.com/flows/{id}` or `/screens/{id}` | There is no lookup by id. Search with the app name and the flow name, and match the id in `mobbin_url`. If the link shows no names and the search does not find the id, ask for the app name. For `/collections/{id}` use `get_collection_contents`. |
| Any other site | Open it with the browser tools you have and take what you see. |
| Screenshots | Use them in the order given. |

If a source cannot be opened, say so and ask for screenshots. Never fill the gap with invented screens and call them the user's design. If a step is missing between two real screens, add it only when the flow breaks without it, and tell the user which one it is.

## 2. Decide how to build each screen

- **HTML (default).** Rebuild the screen as real HTML and CSS, with the source's exact text, sizes, colours, radii and icons. Only this gives focus and comments on real elements, a working theme switch, and edits later.
- **Image.** Only when the user wants the screenshots as they are, or a screen is a photo or a map that would lose its point. Use the full-size file, lay named transparent blocks over it, and set `"chrome": false` when the image already has a status bar.

Theme: if the source has a dark version, build both from the same variables. If it has one theme, build one. Do not invent a dark theme unless asked.

## 3. Write the screens file

Read `references/example.html` once before the first prototype. It is a complete file with a sheet, two themes, screen logic and a list.

```html
<script type="application/json" id="config">
{"id":"shop-checkout","title":"Checkout","version":1,"size":"393x852","start":"cart",
 "themes":["light","dark"],"theme":"light","fixed":[]}
</script>
<style>
:host{--bg:#fff;--ink:#111;font:16px/1.4 Inter,sans-serif;color:var(--ink)}
:host([data-theme="dark"]){--bg:#111;--ink:#fff}
.screen{background:var(--bg)}
</style>
<template data-screen="cart" data-title="Cart">
  <header data-name="Header" style="padding-top:var(--safe-top)">…</header>
  <div class="scroll">…</div>
  <button data-name="Pay button" data-go="pay">Pay</button>
</template>
```

**Config**
- `id`: comments are stored under it. Never change it between versions, or the user's comments disappear.
- `size`: the exact frame size from the source. It picks the mockup. Tall iPhones, Android phones, tablets and laptops use the photo frames in `assets/frames`; iPhone SE and watch are drawn. Override one screen with `data-size="390x844"`, or force a frame with `"device"`: `island`, `notch`, `punch`, `classic`, `tablet`, `desktop`, `watch`, `none`.
- `chrome`: `false` hides the drawn status bar and home indicator.
- `description`: one or two sentences for the page's search card.

**Screens**
- Order in the file is the screen number. Keep numbers stable: add new screens where they belong in the flow, and tell the user if numbers moved.
- Each screen lives in its own shadow root. All screens share the one `<style>`. `:root`, `html` and `body` do not match there, so put variables on `:host`. Font `<link>` tags go at the top of the file.
- The screen is a flex column. `.scroll` is the part that scrolls. Things outside it stay fixed.
- Leave room with `var(--safe-top)` and `var(--safe-bottom)`. Do not draw a status bar, a home indicator or the island: the viewer does. `data-bar="light|dark|none"` sets the status bar colour when the top of the screen does not match the theme.
- `data-over="cart"` makes the screen a bottom sheet over another screen. The backdrop closes it.
- `data-pos="col,row"` places a screen on the Flow map by hand. Use it only if the automatic layout reads badly. By default the main path runs in one row and each branch gets a row below. Links back or far across the map show only on hover.

**Links**
- `data-go="id"` on anything clickable. `data-via`: `push` (default), `modal`, `fade`, or `reset` to go back to a root screen and clear history. `data-back` goes back. The arrows in Flow come from these, so link everything the source links.
- Controls that change something on the same screen get `data-live` if they are not a button or an input.

**Names**
- Put `data-name` on every block a person would point at: header, card, each button, each field, each list item. Focus and comments use these names, and a comment that says "Pay button" is far easier to fix than one that says "div". Write them in the user's language, and keep them the same between versions, because comments find their place by them.

**Behaviour**
```html
<script>
proto.screen('pay', (root, api) => { /* root.querySelector… */ return { show(){ /* each time it opens */ } } });
</script>
```
`api.go(id, via)`, `api.back()`, `api.state` (shared by all screens), `api.flow` (true for the copy on the Flow map: do not start timers there). Make the main path really work: fields take text, options select, toggles flip.

## 4. Build and check

```bash
python3 <skill>/scripts/build.py screens.html -o index.html
```

It inlines local images, stops on broken links and duplicate ids, and warns about the usual mistakes. Clear the warnings that are real.

Then open the page in a browser and look: the Flow map, every screen next to its source, the main path clicked from start to end, and the other theme. Fix what differs from the source before you show it.

Publish `index.html` as an artifact and give the link. Without an artifact tool, give the file: it works on its own. Keep `screens.html` where the next session can find it, such as the project's files.

Reply in two or three lines: the link, how many screens, and anything you assumed or added.

## 5. Fix pasted comments

The Copy button gives text like this. Comments marked done are already left out.

```
## Screen 3 “Tariff” (plan)
- [46iw] Per minute: make the price larger
  at: div:3>button:2, dark theme
```

1. Find `screens.html` for that prototype. If it is gone, take the published page: everything from the config script to the viewer's module script is the screens file.
2. Fix every comment in it. The name and the text say what is meant. The path is only a hint.
3. Add 1 to `version` and set `fixed` to the ids you fixed this round. The viewer marks them done, so the next copy leaves them out. Leave out any id you did not fix, and say why.
4. Build, check the changed screens, and publish to the same artifact, so the link and the comments stay.
5. Reply with what changed, by screen number.
