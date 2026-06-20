def save_report(filename, report_data):
    file = open(filename, "w")

    if len(report_data) == 0:
        print("Warning: empty report")

    for line in report_data:
        file.write(line)

    file.close()

    return len(line)


report = [
    "Sales: 100\n",
    "Profit: 25\n"
]

print(save_report("report.txt", report))
