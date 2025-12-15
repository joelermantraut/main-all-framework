# PySide / PyQt UI Architecture

Modular and scalable UI architecture for PySide6 / PyQt, using QSS-based theming, widget builders, and clear separation of concerns.

Project Structure
```
.
├── main.py
├── theme.qss.template
├── ui/
│   ├── base_window.py
│   ├── builder.py
│   ├── views/
│   │   └── example_window.py
│   ├── widgets/
│   │   ├── paste_line_edit.py
│   │   └── shadow_button.py
│   └── styles/
│       ├── loader.py
│       └── palettes/
│           ├── dark.json
│           └── light.json
```

## File Overview
### main.py

Application entry point.
Initializes QApplication, loads the QSS theme, and shows the main window.

### theme.qss.template

Global QSS stylesheet template.
Uses placeholders (e.g. {BG}, {PRIMARY}) that are replaced at runtime using a color palette.

## ui/
### base_window.py

Minimal base class for all windows.
Provides shared window-level behavior (icon, identity).

### builder.py

Widget factory / UI builder.
Creates widgets with fonts, signals, and behavior, without defining visual styles.

### views/example_window.py

Concrete window implementation.
Defines layout and composition using the WidgetBuilder.

### ui/widgets/
### paste_line_edit.py

Custom QLineEdit that pastes clipboard content on right-click.

### shadow_button.py

Custom QPushButton with a reusable drop-shadow effect.

### ui/styles/
### loader.py

Loads and preprocesses the QSS template.
Replaces placeholders using a selected color palette.

### palettes

Theme definitions (colors only).
Each file represents a complete visual theme (e.g. dark, light).

## Styling Approach

- QSS defines all base visuals
- JSON palettes define colors
- Python handles behavior and dynamic states only
- Theme switching is done by loading a different palette