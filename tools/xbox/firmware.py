"""Run an isolated firmware probe and retain only safe, verifiable milestones."""
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Boot:
    flash: Path
    mcpx: Path
    eeprom: Path
    hdd: Path
    steps: int = 40_000_000
    expanded: bool = False

    def command(self, probe, images):
        mode = "--reset-nv2a-128" if self.expanded else "--reset-nv2a"
        return [probe, mode, self.flash, self.mcpx, str(self.steps),
                self.eeprom, self.hdd, *images]


# The reset probe returns zero for a normal emulation stop, including a fault.
# Never store arbitrary output, register contents or private firmware paths.
SUMMARY = re.compile(r"Xbox reset retired=(\d+) ([a-z0-9 -]+?) ((?:\w+=\S+\s*)+)")
NUMERIC = {"linear_pc", "ram_bytes", "limit", "kernel_entry", "dvd_packets", "dvd_opcode",
           "dvd_sectors", "dvd_lba", "dvd_unknown", "ata_reads", "ata_writes",
           "port", "address", "vector", "error", "opcode"}


def observe(disc, output, boot):
    match = SUMMARY.fullmatch(output.strip())
    if not match:
        raise ValueError("unrecognized firmware summary")
    fields = {}
    for pair in match[3].split():
        key, value = pair.split("=", 1)
        # SMBus diagnostics can repeat 'address' after a bus fault.
        if key in NUMERIC:
            fields.setdefault(key, int(value))
        elif key == "pic_boot" and value in {"waiting", "partial", "verified", "expired", "rejected", "inactive"}:
            fields[key] = value
    reason = match[2]
    if reason != "bus fault":
        fields.pop("address", None)
    expected_ram = (128 if boot.expanded else 64) * 1024**2
    if (fields.get("limit") != boot.steps or fields.get("ram_bytes") != expected_ram or
            int(match[1]) > boot.steps or "linear_pc" not in fields or
            any(value < 0 for value in fields.values() if isinstance(value, int))):
        raise ValueError("inconsistent firmware summary")
    fields.update(retired=int(match[1]), stop=reason)
    disc["firmware"] = fields
    disc["boot"] = "firmware attempted"
    milestone = "reset probe"
    if fields.get("pic_boot") == "verified":
        milestone = "PIC boot verified"
    if fields.get("ata_reads"):
        milestone = "HDD read"
    if fields.get("dvd_packets"):
        milestone = "DVD packet issued"
        if fields.get("dvd_sectors"):
            milestone = "DVD sector read"
    fields["milestone"] = milestone
    blocker = f"{reason} at PC 0x{fields['linear_pc']:08X}"
    for key in ("address", "port", "vector", "opcode"):
        if key in fields:
            blocker += f" ({key} 0x{fields[key]:X})"
    disc["blocker"] = blocker


def attempt(probe, images, disc, boot):
    try:
        result = subprocess.run(boot.command(probe, images), capture_output=True,
                                text=True, timeout=900)
    except subprocess.TimeoutExpired:
        disc.update(boot="timeout", blocker="firmware timeout")
        return
    except (OSError, UnicodeError):
        disc.update(boot="probe failed", blocker="firmware probe I/O failure")
        return
    disc["firmware_exit"] = result.returncode
    if result.returncode:
        disc.update(boot="probe failed", blocker=f"firmware probe exit {result.returncode}")
        return
    try:
        observe(disc, result.stdout, boot)
    except ValueError:
        disc.update(boot="probe failed", blocker="invalid firmware summary")
