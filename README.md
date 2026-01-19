# Zoom meeting automate

This is a tool that join zoom meeting automaticaly using selenium.

## Features

Automaticaly open chrome browser using selenium and detect the microphone and if mic is mute then automaticaly click on mic for unmute. The next step is automaticaly fill username and then click on join button.

## Requirenment 

- python-3.12.7
- Dependencies listed in `requirenment.txt`

## Usage

First clone the Repository using 

```bash
git clone https://github.com/Dineshkumarbarupal/Automatic-join-zoom-meeting.git
cd zoom meeting auto join
```

Create and Activate Virtual Environment

```bash
python -m venv venv
```

windows
```bash
venv\Scripts\activate
```

## Install Dependencies 

```bash
pip -r requirenment.txt
```

## Run the project
```bash
python main.py
```