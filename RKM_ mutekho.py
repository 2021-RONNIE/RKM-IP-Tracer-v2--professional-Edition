import requests
import tkinter as tk
from tkinter import messagebox, filedialog
import webbrowser
from datetime import datetime

# ---------------- GLOBAL VARIABLES ---------------- #

last_result = ""
last_coordinates = ""

# ---------------- FUNCTIONS ---------------- #

def fetch_ipinfo(target):
    try:
        url = f"https://ipinfo.io/{target}/json"
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return None

        data = response.json()

        return {k: v if v else "Unknown" for k, v in data.items()}

    except Exception as e:
        print("Network error:", e)
        return None


def find_location():
    global last_result, last_coordinates

    target = entry.get().strip()

    if not target:
        messagebox.showwarning("Input Error", "Please enter an IP address")
        return

    data = fetch_ipinfo(target)

    if not data:
        messagebox.showerror("Error", "Unable to retrieve IP information")
        return

    ip = data.get("ip", "Unknown")
    city = data.get("city", "Unknown")
    region = data.get("region", "Unknown")
    country = data.get("country", "Unknown")
    loc = data.get("loc", "Unknown")
    org = data.get("org", "Unknown")
    timezone = data.get("timezone", "Unknown")

    vpn_status = "Likely Residential ISP"
    if isinstance(org, str) and ("hosting" in org.lower() or "vpn" in org.lower()):
        vpn_status = "Possible VPN / Hosting Network"

    last_coordinates = loc

    result = (
        f"IP Address: {ip}\n"
        f"City: {city}\n"
        f"Region: {region}\n"
        f"Country: {country}\n"
        f"Coordinates: {loc}\n"
        f"Organization / ISP: {org}\n"
        f"Timezone: {timezone}\n"
        f"Network Type: {vpn_status}"
    )

    last_result = result
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, result)


def open_map():
    if not last_coordinates:
        messagebox.showwarning("No Data", "Run a search first")
        return

    try:
        lat, lon = last_coordinates.split(",")
        webbrowser.open(f"https://www.google.com/maps?q={lat},{lon}")
    except:
        messagebox.showerror("Error", "Invalid coordinates")


def export_report():
    if not last_result:
        messagebox.showwarning("No Data", "Nothing to export")
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if not file:
        return

    try:
        with open(file, "w") as f:
            f.write("RKM IP TRACER FORENSIC REPORT\n")
            f.write("----------------------------------\n")
            f.write(f"Generated: {datetime.now()}\n\n")
            f.write(last_result)

        messagebox.showinfo("Saved", "Report exported successfully")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def clear_entry():
    entry.delete(0, tk.END)
    result_box.delete("1.0", tk.END)


def show_about():
    messagebox.showinfo(
        "About",
        "RKM IP Tracer v2\n"
        "Digital Forensics Tool\n\n"
        "Developer: RONALD MUTEKHO\n"
        "MSc DFIS – NFSU (India)\n"
        "Jinja Campus, Uganda"
    )


def exit_app():
    if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
        root.destroy()


def scroll_marquee():
    global marquee_text
    marquee_text = marquee_text[1:] + marquee_text[0]
    marquee_label.config(text=marquee_text)
    root.after(200, scroll_marquee)


# ---------------- MAIN GUI ---------------- #

def main():
    global root, entry, result_box, marquee_label, marquee_text

    root = tk.Tk()
    root.title("RKM IP Tracer v2 – Professional Edition")
    root.geometry("650x500")
    root.configure(bg="#0d1117")

    # Title
    tk.Label(
        root,
        text="RKM IP TRACER v2",
        font=("Courier", 18, "bold"),
        fg="#00ff9c",
        bg="#0d1117"
    ).pack(pady=10)

    # Entry
    entry = tk.Entry(
        root,
        width=45,
        font=("Courier", 12),
        bg="#161b22",
        fg="#00ff9c",
        insertbackground="#00ff9c"
    )
    entry.pack(pady=5)

    # Buttons
    frame = tk.Frame(root, bg="#0d1117")
    frame.pack(pady=10)

    tk.Button(frame, text="Trace IP", width=12, bg="#238636", fg="white", command=find_location).grid(row=0, column=0, padx=5)
    tk.Button(frame, text="Google Map", width=12, bg="#1f6feb", fg="white", command=open_map).grid(row=0, column=1, padx=5)
    tk.Button(frame, text="Export", width=12, bg="#8957e5", fg="white", command=export_report).grid(row=0, column=2, padx=5)

    tk.Button(frame, text="Clear", width=10, bg="#f2cc60", fg="black", command=clear_entry).grid(row=1, column=0, pady=5)
    tk.Button(frame, text="About", width=10, bg="#6e7681", fg="white", command=show_about).grid(row=1, column=1, pady=5)
    tk.Button(frame, text="Exit", width=10, bg="#da3633", fg="white", command=exit_app).grid(row=1, column=2, pady=5)

    # Result box
    result_box = tk.Text(
        root,
        height=15,
        width=75,
        bg="#010409",
        fg="#00ff9c",
        font=("Courier", 11)
    )
    result_box.pack(pady=10)

    # Marquee
    marquee_text = "   BY RONALD MUTEKHO MSC.DFIS NFSU(I)-JINJA CAMPUS   "
    marquee_label = tk.Label(
        root,
        text=marquee_text,
        font=("Courier", 12, "bold"),
        fg="cyan",
        bg="#010409"
    )
    marquee_label.pack(fill="x", pady=5)

    scroll_marquee()

    root.mainloop()


# ---------------- RUN ---------------- #

if __name__ == "__main__":
    main()