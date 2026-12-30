# Prototype Viewer

[English](README.md)

Скилл для Claude. Отправьте ссылку на макет или флоу и получите кликабельный прототип в чистом чёрном вьюере.

![Flow](docs/flow.png)

![Prototype](docs/prototype.png)

## Что умеет

- **Flow и Prototype.** Вся карта с номерами экранов и стрелками или проход по одному экрану.
- **Мокапы устройств.** Рамка подбирается по размеру экрана: iPhone, Android, планшет или ноутбук.
- **Фокус.** Выберите блок, и всё остальное затемнится.
- **Переключатель темы.** Появляется, если в дизайне есть светлая и тёмная темы.
- **Комментарии.** Оставляйте их на прототипе и копируйте открытые одним нажатием, чтобы вставить в чат с нейросетью. Сделанные не копируются.

На выходе один HTML-файл.

## Установка

### Приложение Claude

1. Скачайте [prototype-viewer.zip](https://github.com/FisherOG/DesignPrototype/raw/main/dist/prototype-viewer.zip).
2. В Claude откройте **Plugins → Add → Upload plugin** и выберите файл. Если в боковом меню вместо этого **Customize**, откройте **Customize → Skills → + → Create skill → Upload a skill**.

В **Settings → Capabilities** должно быть включено выполнение кода.

### Claude Code

```
/plugin marketplace add FisherOG/DesignPrototype
/plugin install prototype-viewer@prototype-viewer-skill
```

Обновить: `/plugin marketplace update prototype-viewer-skill`.

### Другие агенты (Codex, Cursor и прочие)

```bash
npx skills add FisherOG/DesignPrototype
```

## Как пользоваться

Отправьте просто ссылку или попросите словами:

```
https://www.figma.com/design/…
Сделай прототип из этих скриншотов
```

| Источник | Что нужно |
|---|---|
| Figma, Mobbin, Scrn | Подключённый в Claude коннектор |
| Скриншоты | Ничего |
| Любой другой сайт | Инструменты браузера |

Чтобы внести правки, нажмите во вьюере кнопку копирования и вставьте комментарии в чат.

Для сборки прототипа нужен Python 3, без дополнительных пакетов.

## Горячие клавиши

| Клавиша | Действие |
|---|---|
| `F` / `P` | Flow / Prototype |
| `S` | Фокус |
| `C` | Комментарий |
| `Shift` + `C` | Скопировать открытые комментарии |
| `L` | Список комментариев |
| `T` | Тема |
| `←` `→` | Предыдущий / следующий экран |
| `Esc` | Закрыть |

## Лицензия

[MIT](LICENSE). Рамки устройств взяты из [@bookklik/device-mockup-studio](https://www.npmjs.com/package/@bookklik/device-mockup-studio), тоже MIT: [лицензия](skills/prototype-viewer/assets/frames/LICENSE.txt).
