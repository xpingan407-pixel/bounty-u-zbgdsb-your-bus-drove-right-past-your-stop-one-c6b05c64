import os
os.makedirs("/output", exist_ok=True)  # sandbox root
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("You waved, I saw you — but my windscreen timetable said 8:04 and my dashboard clock said 8:06, and I am a bus that trusts the dashboard, so I kept the engine warm and left you standing there with your hand still up.")