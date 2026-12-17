"""HW1: inspect this process through Python's OS interface and Linux procfs."""

import os


def main():
    print(f"PID: {os.getpid()}")
    print(f"Parent PID: {os.getppid()}")

    print("Environment:")
    for name, value in sorted(os.environ.items()):
        print(f"  {name}={value}")

    print("Open file descriptors:")
    try:
        descriptors = os.listdir("/proc/self/fd")
    except FileNotFoundError:
        print("  /proc/self/fd is unavailable. Run this script on Linux with procfs mounted.")
        return 1

    for descriptor in sorted(descriptors, key=int):
        try:
            destination = os.readlink(f"/proc/self/fd/{descriptor}")
        except FileNotFoundError:
            # listdir's own directory descriptor can close before the readlink.
            print(f"  {descriptor} (closed before inspection)")
        else:
            print(f"  {descriptor} -> {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
