#!/usr/bin/env python3
"""Run a command under a memory and time limit, on macOS or Linux.

usage: guard.py <max GB> <max seconds> <log file> -- <command> [args...]

The command's output goes to the log file. One line goes to standard output: how it ended, how long it took, and
its peak resident memory. Past either limit the command's own process group is killed, and nothing else is.

Exit status: the command's own; 137 past the memory limit; 124 past the time limit; 2 for wrong usage.
Memory is sampled five times a second, so a very fast allocation can overshoot the limit. A child that starts its own
process group is not counted and not killed.
"""
import os
import signal
import subprocess
import sys
import time


def group_gb(pgid):
    out = subprocess.run(["ps", "-axo", "pgid=,rss="], capture_output=True, text=True).stdout
    rows = (line.split() for line in out.splitlines())
    return sum(int(r[1]) for r in rows if len(r) == 2 and int(r[0]) == pgid) / 1048576


def kill_group(p):
    try:
        os.killpg(p.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    p.wait()


def main(argv):
    try:
        max_gb, max_s, log = float(argv[0]), float(argv[1]), argv[2]
        if argv[3] != "--" or not argv[4:]:
            raise ValueError
    except (IndexError, ValueError):
        print(__doc__, file=sys.stderr)
        return 2
    start, peak, why = time.time(), 0.0, None
    with open(log, "w") as f:
        p = subprocess.Popen(argv[4:], stdout=f, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            while p.poll() is None:
                gb = group_gb(p.pid)
                peak = max(peak, gb)
                if gb > max_gb:
                    why = "MEMORY"
                elif time.time() - start > max_s:
                    why = "TIME"
                if why:
                    kill_group(p)
                    break
                time.sleep(0.2)
        except BaseException:  # an interrupt must not leave the command running
            kill_group(p)
            raise
    print(f"{why or 'exit ' + str(p.returncode)}\t{time.time() - start:.0f}s\tpeak {peak:.1f} GB")
    if why:
        return 137 if why == "MEMORY" else 124
    return p.returncode if p.returncode >= 0 else 128 - p.returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
