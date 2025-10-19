# Product Requirements Document: MieLight - Screen Ambient Light

## 1. Introduction

### 1.1. Vision
To create a simple, elegant, and lightweight desktop application that transforms a computer screen into a versatile light source. It can serve as a fill light for photography/videography, a customizable ambient light to create a specific mood, or a tool for screen color testing.

### 1.2. Target Audience
*   **Content Creators:** YouTubers, streamers, and photographers who need a quick and adjustable light source.
*   **Designers & Developers:** Professionals who need to test or view colors on a full screen.
*   **General Users:** Anyone looking to create ambient lighting for their workspace or room for relaxation or focus.

## 2. Functional Requirements

### 2.1. Core Functionality
*   **FR1: Full-Screen Color Display:** The application's main window shall be a borderless canvas that can fill the entire screen.
*   **FR2: Background Color Customization:** The background color of the canvas must be user-configurable.

### 2.2. User Interface (UI)
*   **FR3: Top Toolbar:** A minimal, auto-hiding toolbar shall be present at the top of the screen. It should appear on mouse-over of the top screen area and hide otherwise.
*   **FR4: Color Palette Button:** The toolbar shall contain a "Color Palette" icon button.
*   **FR5: Color Picker Widget:**
    *   Clicking the "Color Palette" button shall display a color picker widget/dialog.
    *   The color picker must allow color selection via an RGB input fields (0-255 for each channel).
    *   The color picker should provide a visual color wheel or color square for intuitive selection.
    *   The canvas color should update in real-time as the user adjusts the color in the picker.
    *   The color picker widget shall be dismissed (hidden) when the user clicks anywhere on the main canvas outside of the picker itself.
*   **FR6: Exit Button:** The toolbar shall contain an "Exit" button to close the application. Pressing the `Esc` key should also close the application.

## 3. Non-Functional Requirements

*   **NFR1: Performance:** The application must be lightweight and have a low memory and CPU footprint.
*   **NFR2: Usability:** The interface should be intuitive and require no learning curve.
*   **NFR3: Extensibility:** The codebase must be modular and well-documented to allow for easy addition of new features in the future.
*   **NFR4: Cross-Platform Compatibility:** The application should be compatible with Windows, macOS, and Linux.

## 4. System Design & Architecture

To ensure maintainability and scalability, the application should follow a clear, modular architecture.

### 4.1. Recommended Technology Stack
*   **Programming Language:** Python 3.x
*   **GUI Framework:** PyQt6 or PySide6 (due to their robust features and cross-platform support). Tkinter is a simpler alternative if minimal dependencies are desired.

### 4.2. Proposed Project Structure

```
MieLight/
├── PRD.md                 # This document
├── README.md              # Project overview and setup instructions
├── requirements.txt       # Python dependencies (e.g., PyQt6)
├── main.py                # Application entry point
│
├── app/
│   ├── __init__.py
│   ├── main_window.py     # Defines the main application window (the canvas)
│   ├── toolbar.py         # Defines the toolbar and its buttons
│   ├── color_picker.py    # Defines the color picker widget
│   └── state_manager.py   # Manages global state (e.g., current color)
│
├── assets/
│   └── icons/
│       ├── palette.svg    # Icon for the color palette button
│       └── exit.svg       # Icon for the exit button
│
└── tests/
    ├── __init__.py
    └── test_main_window.py # Example test file
```

### 4.3. Component Breakdown
*   **`main.py`**: Initializes the application, creates the main window, and starts the event loop.
*   **`main_window.py`**:
    *   Inherits from the GUI framework's main window class.
    *   Sets up a borderless, full-screen window.
    *   Manages the main canvas widget whose background color will change.
    *   Instantiates and manages the `Toolbar`.
    *   Handles the logic for showing/hiding the `ColorPicker`.
    *   Listens for color change events from the `StateManager`.
*   **`toolbar.py`**:
    *   A widget that contains buttons for "Color Palette" and "Exit".
    *   Emits signals when buttons are clicked.
    *   Handles its own auto-hiding behavior.
*   **`color_picker.py`**:
    *   A dialog or widget containing color selection controls (RGB inputs, color wheel).
    *   When a color is selected, it updates the color in the `StateManager`.
*   **`state_manager.py`**:
    *   A simple class (potentially a singleton or passed by reference) to hold the application's state.
    *   Holds the `current_color`.
    *   Uses a signal/slot mechanism or observer pattern to notify other components (like `MainWindow`) when the color changes.

## 5. User Stories

*   **As a user, I want** to launch the application and see a full-screen colored background so that I can use my monitor as a light source.
*   **As a user, I want** to move my mouse to the top of the screen to reveal a toolbar so that I can access application controls.
*   **As a user, I want** to click a palette icon on the toolbar to open a color picker so that I can change the screen color.
*   **As a user, I want** to see the screen color change instantly as I select a new color in the picker.
*   **As a user, I want** the color picker to disappear when I click outside of it so that I have an unobstructed view of the color.
*   **As a user, I want** to be able to close the application easily by pressing the `Esc` key or clicking an exit button.

## 6. Future Roadmap (Potential Enhancements)

*   **Brightness Control:** Add a slider to control the brightness of the color.
*   **Color Presets:** Allow users to save their favorite colors to a palette for quick access.
*   **Color Temperature (Kelvin) Slider:** For more professional lighting adjustments.
*   **Animated Effects:** Gentle color transitions, cycling through a set of colors, etc.
*   **Screen Sync:** An option to sample a part of the screen and set the canvas color to the average color, creating an ambient bias lighting effect (similar to Philips Ambilight).
*   **Multi-Monitor Support:** Allow the user to select which monitor to use for the light.