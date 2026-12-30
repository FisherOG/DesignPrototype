# Prototype Viewer

[Русская версия](README.ru.md)

A skill for Claude. Send a link to a mockup or a flow, and get back a clickable prototype in a clean black viewer.

![Flow view](docs/flow.png)

![Prototype view](docs/prototype.png)

## What it does

- **Flow and Prototype views.** See the whole map with numbered screens and arrows, or click through one screen at a time.
- **Device mockups.** The frame is chosen from the screen size: iPhone, Android, tablet or laptop.
- **Focus.** Pick a block, and everything else goes dark.
- **Theme switch.** It appears when the design has both a light and a dark theme.
- **Comments.** Leave them on the prototype and copy the open ones in one click, ready to paste into an AI chat. Comments marked done are left out.

The result is a single HTML file. The viewer's own labels are in Russian.

## Install

### Claude app

1. Download [prototype-viewer.zip](https://github.com/FisherOG/DesignPrototype/raw/main/dist/prototype-viewer.zip).
2. In Claude, open **Plugins → Add → Upload plugin** and choose the file. If your sidebar shows **Customize** instead, open **Customize → Skills → + → Create skill → Upload a skill**.

Code execution must be turned on in **Settings → Capabilities**.

### Claude Code

```
/plugin marketplace add FisherOG/DesignPrototype
/plugin install prototype-viewer@prototype-viewer-skill
```

To update later, run `/plugin marketplace update prototype-viewer-skill`.

### Other agents (Codex, Cursor and more)

```bash
npx skills add FisherOG/DesignPrototype
```

## Use

Send a link on its own, or ask in words:

```
https://www.figma.com/design/…
Make a prototype from these screenshots
```

| Source | What you need |
|---|---|
| Figma, Mobbin, Scrn | The matching connector, turned on in Claude |
| Screenshots | Nothing |
| Any other site | Browser tools |

To get fixes, press the copy button in the viewer and paste the comments into the chat.

Building a prototype needs Python 3, with no extra packages.

## Shortcuts

| Key | Action |
|---|---|
| `F` / `P` | Flow / Prototype |
| `S` | Focus |
| `C` | Comment |
| `Shift` + `C` | Copy open comments |
| `L` | Comment list |
| `T` | Theme |
| `←` `→` | Previous / next screen |
| `Esc` | Close |

## License

[MIT](LICENSE). Device frames come from [@bookklik/device-mockup-studio](https://www.npmjs.com/package/@bookklik/device-mockup-studio), also MIT: [license](skills/prototype-viewer/assets/frames/LICENSE.txt).
