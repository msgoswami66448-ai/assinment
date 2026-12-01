AutoFare exercise package.

autofare_utils.py contains calculate_fare() and night_fare().
autofare_trips.ipynb imports the module and performs fare checks, five trip calculations, statistics and JSON saving.
autofare_trips.json contains five trips and calculated fares.
requirements.txt and pip_list.txt are sample records for the requests-only package setup.
venv_check.txt records the expected module test output: 75.

Recreate environment on Windows:
python -m venv autofare_env
autofare_env\Scripts\activate
python -m pip install requests
python -m pip freeze > requirements.txt
python -m pip list > pip_list.txt
python -c "import autofare_utils; print(autofare_utils.calculate_fare(5, 4))" > venv_check.txt

Mac/Linux activation: source autofare_env/bin/activate
The actual venv is not bundled because it is platform-specific.
