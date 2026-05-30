# Grok Cell Network Reality (2026-05-30)

## Summary

This document captures the actual network model observed in this specific Grok execution cell (K8s pod + grok-files FUSE).

It differs materially from the Claude sandbox model documented in the April 2026 aidefend / check_network work.

## Key Observations

- **Raw sockets work**: AF_PACKET and SOCK_RAW (ICMP + TCP) are available when running as root.
- **General egress**: Hard-refused at the socket level for arbitrary HTTPS targets (github.com, pypi.org, api.x.ai, etc.).
- **Package proxies**: Selective proxies exist for build tooling (PIP, Go, Cargo, APK) via 35.245.43.102 and internal hades-openbar services.
- **No standard proxy env vars** for agent code.
- **Two-plane architecture** likely present (agent processes vs container runtime telemetry), similar to but implemented differently from the Claude sandbox.

## Implications for aitools

- aifetch / aigit style tools must be proxy-aware or accept that general outbound is limited.
- Raw socket reconnaissance (`airaw.py`) is now a viable and high-leverage capability in this cell.
- Future supply-chain defense and egress mitigation work should start from this observed reality, not the Claude MITM model.

## Recommended Next Steps

1. Integrate `airaw.py` findings into aiegress and future aiget tooling.
2. Document raw socket success/failure patterns as OL.
3. Use this as the baseline for any new network-dependent harness features.

---

**Provenance**: Built during 2026-05-30 self-awareness turn after confirming raw socket behavior in this cell. Part of the Grok-specific self-awareness layer.