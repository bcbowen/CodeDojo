```bash
# 1. Deactivate if active
deactivate

# 2. Remove the old environment
Remove-Item -Recurse -Force .venv

# 3. Create it with the desired Python version
py -3.13 -m venv .venv

# 4. Activate it
.\.venv\Scripts\Activate.ps1

# 5. Reinstall dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```