import sys
import platform
import datetime

print("Test script ran successfully!")
print(f"Time: {datetime.datetime.now()}")
print(f"Python version: {sys.version.split()[0]}")
print(f"Platform: {platform.system()} {platform.release()}")
print("If you can see this, the download-and-run pipeline works.")
