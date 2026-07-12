from knowledge.hardware_registry import HardwareRegistry

registry = HardwareRegistry()

print()

print("Total Hardware")

print(len(registry.get_all_hardware()))

print()

print("=" * 70)

print("HIGH MEMORY HARDWARE")

print("=" * 70)

hardware = registry.get_high_memory_hardware(40)

for name, info in hardware.items():

    print()

    print(name)

    print(info)