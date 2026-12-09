# IronMan_HandTracking
A Shitty Python sidequest to enable Iron-Man-Like hand tracking for my Mac

## Entirely 100% Human Made Slop ##

### Setting it Up ###
- Clone the repository with the link https://github.com/tinysecurity/IronMan_HandTracking.git into your own local directory
- Make sure Python is installed, if not, install it.
- Create a Python Virtual Environment in your Terminal. You don't *need* to but it keeps package management with pip simple
	- Mac/Linux: ``` python(3) -m venv .venv ``` (the 3 is optional if you use your system version of python)
	- Windows: ``` python -m venv .venv ```
- Activate the Virtual Environment
	- Mac/Linux: ``` source .venv/bin/activate ```
	- Windows: ``` .venv\Scripts\activate.bat ``` for Cmd Prompt or ``` .venv\Scripts\Activate.ps1 ``` on Powershell
- You will have the name of your virtual environment in parentheses next your terminal username after its been activated.
- Change directory into this repo. 
- Install the dependencies with pip using ``` pip install -r requirements.txt ``` with some variation on OS.

### Run It and Enjoy ###
- Once all the requirements and dependencies are installed you can run it
- Run with ``` python(3) hand_track_starter.py ``` Again - the 3 may be necessary or optional based on your installation of python.
- You may need to enable system access for running a program that accesses webcam and mouse/keyboard the first time you run it. Allow or enable a rule exception for this app.
