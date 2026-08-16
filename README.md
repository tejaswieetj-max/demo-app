# DA-3 · Budget Tracker Demo

Minimal EC2 demo for a usage-based billing budget tracker.

- Compares usage against budget limits
- Shows daily usage pattern
- Ranks abnormal spikes by severity

## Run

```bash
pip install -r requirements.txt
python app.py
```

Open `http://localhost:8080`

## EC2

1. Launch t2.micro, open port 8080
2. `pip3 install -r requirements.txt && python3 app.py`
3. Visit `http://<public-ip>:8080`

Simulated data only — demo for DA-3.
