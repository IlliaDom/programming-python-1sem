from exporters import Exporter

NAME = "Ivan Petrenko"
GROUP = "PZ-11"

print(f"{NAME}, {GROUP}")

try:
    Exporter()
except TypeError as error:
    print("error:", error)
