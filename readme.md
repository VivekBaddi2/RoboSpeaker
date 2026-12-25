# 🔊 RoboSpeaker

RoboSpeaker is a simple Python text-to-speech application that converts written text into spoken words. It uses the `pyttsx3` library to generate speech offline.

## ✨ Features

- Converts text into speech.
- Works offline.
- Allows users to select from available system voices.
- Customizable speech rate.
- Adjustable speech volume.
- Simple interactive command-line interface.

## 🛠️ Technologies Used

- **Python 3**
- **pyttsx3** – Text-to-speech conversion.
- **eSpeak NG** – Speech engine for Linux.

## 📋 Prerequisites

Make sure you have Python installed.

For Linux users, install eSpeak NG:

```bash
sudo apt install espeak-ng
```

## 🚀 Installation

**1. Clone the repository**

```bash
git clone https://github.com/VivekBaddi2/RoboSpeaker.git

cd RoboSpeaker
```

**2. Create a virtual environment**

```bash
python3 -m venv .venv
```

**3. Activate the virtual environment**

```bash
source .venv/bin/activate
```

**4. Install dependencies**

```bash
pip install pyttsx3
```

## ▶️ Usage

Run the application:

```bash
python3 main.py
```

Enter the text you want RoboSpeaker to speak.

To exit the application, type:

```text
q
```

## ⚙️ Customization

You can customize the speech settings in the Python script:

```python
speechEngine.setProperty('rate', 170)
speechEngine.setProperty('volume', 1.0)
```

- **Rate:** Controls how fast the text is spoken.
- **Volume:** Controls speech volume (0.0 to 1.0).
- **Voice:** Select from the voices available on your system.

## 📦 Dependencies

The project uses:

```text
pyttsx3
```

## 👨‍💻 Author

**Vivek Baddi**

Created as a Python learning project to explore text-to-speech conversion and Python libraries.

---

⭐ If you find this project interesting, feel free to explore or improve it!