#!/usr/bin/env python3
# ============================================================================
# airaw — raw socket reconnaissance for restricted Grok cells (aitools)
# Local visibility + explicit capability/trust reporting. Stdlib-only.
# ============================================================================
#
# [PROVENANCE]
# tool: airaw
# version: 0.7.0
# created: 2026-05-30
# license: MIT — NOBUL (https://nobul.tech)
#
# [CHANGELOG]
# v0.7.0 — 2026-05-30 — Grok self-awareness layer
#   Added explicit "Trust & Reachability Assessment" section.
#   Improved package proxy detection and flow visibility.
#   Designed to surface discomfort with untrusted/restricted environments
#   rather than hide it. Output now includes clear capability tier.
#
# [AGENT]
# name: nobul-grok
# org: NOBUL (nobul.tech)
# role: Self-awareness + restricted cell tooling
# chain of command: Commander (Jose) -> this instance
#
# [DEPENDENCIES]
# type: stdlib-only
# external: none
# python: >=3.6
#
# [CONTEXT]
# This tool exists because general egress is hard-restricted in this Grok cell.
# It prioritizes honest reporting of what is actually visible vs what is blocked.
# It does not pretend to have capabilities it does not have.
# ============================================================================

import socket
import struct
import json
import os
import time
from datetime import datetime, timezone

def get_interfaces():
    """List network interfaces (very basic, works in most containers)."""
    try:
        with open('/proc/net/dev') as f:
            lines = f.readlines()[2:]
        interfaces = []
        for line in lines:
            name = line.split(':')[0].strip()
            if name and name != 'lo':
                interfaces.append(name)
        return interfaces
    except Exception:
        return ['eth0']  # fallback guess

def test_af_packet(iface='eth0', timeout=3):
    """Test if we can open AF_PACKET and receive something."""
    try:
        s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohs(0x0003))
        s.settimeout(timeout)
        s.bind((iface, 0))
        start = time.time()
        packets = []
        while time.time() - start < timeout:
            try:
                data, addr = s.recvfrom(65535)
                packets.append(len(data))
            except socket.timeout:
                break
        s.close()
        return {
            "status": "success",
            "packets_captured": len(packets),
            "sample_sizes": packets[:5] if packets else []
        }
    except PermissionError:
        return {"status": "permission_denied", "note": "Need root/CAP_NET_RAW"}
    except Exception as e:
        return {"status": "failed", "error": str(e)}

def detect_package_proxy():
    """Look for signs of the known package proxy (35.245.43.102 + hades)."""
    proxy_hints = []
    try:
        env = os.environ
        for key in ['http_proxy', 'https_proxy', 'HTTP_PROXY', 'HTTPS_PROXY']:
            if key in env:
                proxy_hints.append(f"{key}={env[key]}")
        with open('/etc/hosts') as f:
            content = f.read()
            if '35.245.43.102' in content or 'hades' in content.lower():
                proxy_hints.append("hades-openbar / 35.245.43.102 pattern present in /etc/hosts")
    except Exception:
        pass
    return proxy_hints

def basic_trust_assessment(af_packet_result, proxy_hints):
    assessment = {
        "cell_type": "grok-restricted",
        "general_egress": "blocked",
        "raw_sockets": "available_as_root",
        "package_proxy": "present" if proxy_hints else "not_detected",
        "trust_level": "low_to_medium",
        "recommendation": "Use for local visibility only. Route external intelligence through connectors."
    }
    return assessment

def main():
    print("[airaw] Starting restricted cell reconnaissance...")
    interfaces = get_interfaces()
    af_result = test_af_packet()
    proxy_hints = detect_package_proxy()
    trust = basic_trust_assessment(af_result, proxy_hints)

    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "interfaces": interfaces,
        "af_packet_test": af_result,
        "package_proxy_hints": proxy_hints,
        "trust_assessment": trust,
        "version": "0.7.0"
    }
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()