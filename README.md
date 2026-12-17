# HW1 · Process inspection

CISC 3320 Operating Systems

Use Python 3.10 or newer. No third-party packages are required. Run on Linux with `/proc` mounted.

```sh
env -i PATH="$PATH" COURSE=CISC3320 python3 process_inspector.py
```

The script prints its PID, its parent's PID, its environment, and the open
descriptors visible in `/proc/self/fd`. The sample command supplies a small
environment so it is safe to copy the output into a report.
