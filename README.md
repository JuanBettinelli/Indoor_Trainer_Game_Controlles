# Indoor Trainer

A local, cross-platform browser app for structured ERG workouts and game control with cycling sensors. It runs on Windows, macOS, and Linux and does not require Coach Leo, a cloud account, or a paid service.

## Features

- Ten included 60-minute workouts: Recovery, GA1, FatMax, GA2, Sweet Spot, Threshold, Over-Unders, VO2max, Anaerobic, and Cadence.
- Live target and measured power, cadence, heart rate, section timer, workout timer, and rolling chart.
- Smart-trainer ERG control and FIT plus raw JSONL recording.
- Power-meter, cadence-sensor, speed-sensor, and heart-rate-sensor support.
- Zwift Play, Zwift Click, and Zwift Ride handlebar support.
- Game-control profiles combining controller buttons with power, cadence, and heart-rate rules.
- Optional Dolphin/Mario Kart launcher.

## Requirements

- Python 3.11, 3.12, or 3.13.
- A Bluetooth-capable computer.
- A browser.
- For controlled workouts: a Bluetooth FTMS-compatible smart trainer.

Close Zwift, Garmin Express, vendor apps, and other software using the same Bluetooth devices before starting a workout.

## Windows installation

### 1. Install Python

Download Python from [python.org](https://www.python.org/downloads/windows/). During installation enable **Add Python to PATH** and **Install launcher for all users**.

### 2. Download the app

Either clone the repository:

```powershell
git clone https://github.com/JuanBettinelli/Indoor_Trainer_Game_Controlles.git
cd Indoor_Trainer_Game_Controlles
```

Or download **Code → Download ZIP** from GitHub and extract the ZIP.

### 3. Install dependencies

Open PowerShell in the extracted folder and run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\setup_windows.ps1
```

The setup creates a virtual environment and an **Indoor Trainer** desktop shortcut.

### 4. Start the app

Double-click the **Indoor Trainer** desktop shortcut. It starts without a terminal window and opens the browser automatically.

If the shortcut is missing, double-click `Create_Desktop_Shortcut.bat`. For troubleshooting, use `Start_Indoor_Trainer.bat`; it keeps a terminal window open and shows errors. The quiet launcher writes failures to `indoor_trainer_launcher.log`.

## macOS installation

### 1. Install Python

Install a native Python 3.11–3.13. On Apple Silicon, the Homebrew version is suitable:

```sh
brew install python@3.13
```

### 2. Download and set up

```sh
git clone https://github.com/JuanBettinelli/Indoor_Trainer_Game_Controlles.git
cd Indoor_Trainer_Game_Controlles
chmod +x setup_unix.sh start_indoor_trainer.sh
./setup_unix.sh
```

### 3. Start

```sh
./start_indoor_trainer.sh
```

macOS may ask for Bluetooth and Accessibility permission. Bluetooth is needed for sensors; Accessibility is needed when controller or sensor rules send keyboard inputs to a game.

## Linux installation

Install Python, venv support, and Bluetooth/BlueZ. For Debian or Ubuntu:

```sh
sudo apt update
sudo apt install python3 python3-venv python3-dev bluez
git clone https://github.com/JuanBettinelli/Indoor_Trainer_Game_Controlles.git
cd Indoor_Trainer_Game_Controlles
chmod +x setup_unix.sh start_indoor_trainer.sh
./setup_unix.sh
./start_indoor_trainer.sh
```

## First use

1. Wake the trainer and sensors.
2. Open **Indoor trainer**.
3. Select **Scan for new devices**.
4. Add each device under the suggested category.
5. Select a workout and check the FTP value.
6. Select **Turn Bluetooth on** to verify live power, cadence, and heart rate.
7. Select **Start workout**.
8. At the end, select **Finish and save**. Use **Exit** to stop the app itself.

Device identifiers are computer-specific. Scan again after moving the installation to another computer instead of copying `devices.json`.

## Controllers and game profiles

Controller mappings and sensor rules are stored together as game-control profiles. Edit the fields in the browser and select **Save and activate**.

Zwift Play profiles expose all six digital controls per side, both signed left/right directions of the orange analog paddle, and the separate inward brake press. The decoder follows the documented [Zwift Play protocol](https://www.makinolo.com/blog/2023/10/08/connecting-to-zwift-play-controllers/). Steering engages at 70% and releases below 50%; brake force is normalized from the transmitted 0–200 range to 0–100 and uses the same hysteresis.

For Zwift Ride, wake both handlebar sides and save only the controller suggested as **Zwift Ride handlebars**. The left controller relays both sides. The mapping includes all 16 digital controls plus positive and negative directions for both orange analog paddles. Analog controls engage at an absolute value of 50 and release below 30 to prevent key chatter. **Copy Zwift Play mapping to Zwift Ride** converts the active Play layout to all corresponding Ride fields; save the profile afterwards. The decoder follows the documented [Zwift Ride protocol](https://www.makinolo.com/blog/2024/07/26/zwift-ride-protocol/).

During ERG workouts, Zwift Click Plus/Minus and Zwift Ride shift paddles adjust the current target in 5 W steps. Controller vibration provides interval countdown and transition feedback.

## Mario Kart and Dolphin

This feature is optional. Install [Dolphin](https://dolphin-emu.org/) and keep your legally obtained ROM locally in `ROMs/`.

1. Copy `examples/game_launcher_config.example.json` to `game_launcher_config.json`.
2. Adjust `rom_path`.
3. On Windows, set `executable` to the full path of `Dolphin.exe`.
4. Configure Dolphin's emulated Classic Controller. The optional reference image is `assets/dolphin-classic-controller-layout.png` when present locally.
5. Use the **Mario Kart** button in the browser.

ROMs and the local launcher configuration are excluded from Git.

## Updating

For a Git installation:

```sh
git pull
```

Run the platform setup script again only when `requirements.txt` changes or the environment is missing.

When updating an older version that still tracked `game_control_profiles.json`, first copy that file somewhere safe. If `git pull` reports a modify/delete conflict, keep your local copy, complete the pull, and place the file back in the repository root. The current version ignores it as local user data.

## Local files

These are intentionally not committed:

- `devices.json` — computer-specific Bluetooth devices
- `game_control_profiles.json` — user mappings and sensor rules
- `game_launcher_config.json` — local emulator and ROM paths
- `ROMs/` — local game files
- `recordings/` — FIT and raw workout recordings
- `.venv/` — local Python environment

Defaults and templates are under `examples/`. Included workouts are under `workouts/`.

## Repository structure

```text
web/                       Browser interface
workouts/                  Included structured workouts
tests/                     Automated tests
examples/                  Configuration examples
assets/                    Optional images and reference media
app.py                     Local web server entry point
app_backend.py             Browser API and session management
workout_worker.py          Browser workout process
workout_runtime.py         Trainer, sensors, controllers, and ERG runtime
device_monitor.py          Bluetooth preflight process
device_setup.py            Bluetooth scanning and classification
```

## Development and tests

After setup:

```sh
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m pytest
```

On Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest
```

The GitHub workflow runs the test suite on Windows, macOS, and Linux.

## Troubleshooting

- **Trainer not found:** Wake it by pedalling and close every other Bluetooth app.
- **Wrong or changed device ID:** Delete the saved device in the browser and scan again.
- **Windows shortcut does nothing:** Run `Start_Indoor_Trainer.bat` and inspect the displayed error or `indoor_trainer_launcher.log`.
- **Port 8766 is already in use:** Close the previous Indoor Trainer process or use the app's **Exit** button.
- **No game key input on macOS:** Grant Accessibility permission to the Python executable or terminal used to start the app.
- **Zwift Ride is visible but cannot connect:** Update and wake it in Zwift Companion, then fully close Zwift before retrying.
