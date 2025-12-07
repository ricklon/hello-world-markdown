#!/usr/bin/env python3
"""
Process to Markdown Generator

Reads running processes from the system and generates a markdown page
with process information including PID, name, CPU%, memory usage, and status.
"""

import psutil
from datetime import datetime


def get_process_info():
    """Retrieve information about all running processes."""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent', 'status']):
        try:
            pinfo = proc.info
            processes.append({
                'pid': pinfo['pid'],
                'name': pinfo['name'],
                'cpu_percent': pinfo['cpu_percent'],
                'memory_percent': pinfo['memory_percent'],
                'status': pinfo['status']
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return processes


def generate_markdown(processes, output_file='PROCESSES.md'):
    """Generate a markdown file from process information."""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# System Processes\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"**Total Processes:** {len(processes)}\n\n")

        f.write("## Process List\n\n")
        f.write("| PID | Name | CPU % | Memory % | Status |\n")
        f.write("|-----|------|-------|----------|--------|\n")

        sorted_processes = sorted(processes, key=lambda x: x['memory_percent'] or 0, reverse=True)

        for proc in sorted_processes:
            pid = proc['pid']
            name = proc['name'] or 'N/A'
            cpu = f"{proc['cpu_percent']:.1f}" if proc['cpu_percent'] is not None else 'N/A'
            mem = f"{proc['memory_percent']:.2f}" if proc['memory_percent'] is not None else 'N/A'
            status = proc['status'] or 'N/A'

            f.write(f"| {pid} | {name} | {cpu} | {mem} | {status} |\n")

        f.write(f"\n## System Summary\n\n")
        f.write(f"- **CPU Count:** {psutil.cpu_count()} cores\n")
        f.write(f"- **Total Memory:** {psutil.virtual_memory().total / (1024**3):.2f} GB\n")
        f.write(f"- **Available Memory:** {psutil.virtual_memory().available / (1024**3):.2f} GB\n")
        f.write(f"- **Memory Usage:** {psutil.virtual_memory().percent}%\n")
        f.write(f"- **CPU Usage:** {psutil.cpu_percent(interval=1)}%\n")

    print(f"Markdown file generated: {output_file}")


def main():
    """Main function to generate process markdown."""
    print("Reading process information...")
    processes = get_process_info()
    print(f"Found {len(processes)} processes")

    generate_markdown(processes)
    print("Done!")


if __name__ == "__main__":
    main()
