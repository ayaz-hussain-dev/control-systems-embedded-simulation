import csv, json
from pathlib import Path

def save_result(result, output_dir):
    output = Path(output_dir)
    figures = output / "figures"
    output.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    csv_path = output / "timeseries.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["time_s", "setpoint", "output", "measured_output", "control",
                         "proportional", "integral", "derivative"])
        writer.writerows(zip(result.time, result.setpoint, result.output,
                             result.measured_output, result.control,
                             result.proportional, result.integral, result.derivative))
    summary_path = output / "run_summary.json"
    summary_path.write_text(json.dumps(result.summary(), indent=2), encoding="utf-8")
    paths = {"csv": csv_path, "summary": summary_path}
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return paths
    response = figures / "response.png"
    plt.figure()
    plt.plot(result.time, result.setpoint, label="Setpoint")
    plt.plot(result.time, result.output, label="Plant output")
    plt.plot(result.time, result.measured_output, label="Sensor reading", alpha=0.45)
    plt.xlabel("Time (s)"); plt.ylabel("Output"); plt.title("Closed-loop response")
    plt.legend(); plt.tight_layout(); plt.savefig(response, dpi=150); plt.close()
    control = figures / "control_signal.png"
    plt.figure(); plt.plot(result.time, result.control)
    plt.xlabel("Time (s)"); plt.ylabel("Control input"); plt.title("Actuator command")
    plt.tight_layout(); plt.savefig(control, dpi=150); plt.close()
    paths.update(response_plot=response, control_plot=control)
    return paths
