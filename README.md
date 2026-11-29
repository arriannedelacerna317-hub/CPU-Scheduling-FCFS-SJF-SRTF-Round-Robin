# QuantaSim: CPU Scheduling Simulator

A Python desktop app that simulates **FCFS, SJF, SRTF and Round Robin** CPU scheduling. Enter your processes, run the simulation, and see the Gantt chart, the metrics, and a comparison of all four algorithms.

*Final project for Platform Technologies (Topic 2: CPU Scheduling).*

## Features

- Runs FCFS, SJF (non-preemptive), SRTF (preemptive) and Round Robin from one input
- Gantt chart for each algorithm, with idle time shown
- Per-process Completion Time (CT), Turnaround Time (TAT), Waiting Time (WT) and Response Time (RT), plus averages
- Round Robin quantum trace showing each time slice and the remaining burst time
- Comparison tab with the best value highlighted
- Input validation for duplicate IDs, negative values and non-numbers

## Requirements

- Python 3.7 or newer
- tkinter (included with the Windows and macOS installers)
- No other libraries needed

On Linux, install tkinter with `sudo apt install python3-tk`.

## How to Run

```bash
git clone https://github.com/YOUR-USERNAME/QuantaSim.git
cd QuantaSim
python quantasim.py
```

Or click **Code → Download ZIP**, extract it, open a terminal in the folder, and run `python quantasim.py`.
If `python` is not recognized, use `py quantasim.py`.

## How to Use

1. Enter a process ID, arrival time and burst time, then click **ADD**.
2. Set the Round Robin time quantum.
3. Click **Run Simulation**.
4. Open the FCFS, SJF, SRTF, RR and Compare tabs to see the results.

## How It Works

The program has two parts: a scheduling engine that does the calculations, and an interface that displays the results. Each algorithm returns a timeline of `(process, start, end)` blocks, which is used to draw the Gantt chart.

| Algorithm | How it picks the next process |
|---|---|
| **FCFS** | Earliest arrival first, run to completion |
| **SJF** | Smallest burst time among arrived processes, run to completion |
| **SRTF** | Least remaining time, checked every time unit (can preempt) |
| **Round Robin** | Each process runs for one quantum, then goes to the back of the queue |

**Formulas**

- TAT = CT − AT
- WT = TAT − BT
- RT = first CPU time − AT

Ties are broken by earlier arrival. If no process is ready, the CPU is shown as idle.

## Author

Your Name, Platform Technologies Final Project
