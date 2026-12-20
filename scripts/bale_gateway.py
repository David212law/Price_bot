#!/usr/bin/env python3
"""Disabled compatibility stub; the Bale agent was archived on 2026-12-20.

This module performs no polling, network access, credential lookup, command
execution, or message delivery. The original implementation is preserved at
archive/disabled_agents/bale/bale_gateway.py.
"""
import sys


def split_report(text, max_chars=3000):
    """Retain the legacy report-chunk helper for dormant control-center tests."""
    remaining = text or "پاسخی تولید نشد."
    chunks = []
    while remaining:
        if len(remaining) <= max_chars:
            chunks.append(remaining)
            break
        cut = remaining.rfind("\n", 0, max_chars)
        if cut < max_chars // 2:
            cut = max_chars
        chunks.append(remaining[:cut])
        remaining = remaining[cut:].lstrip("\n")
    return chunks


def main():
    raise SystemExit(
        "Bale agent is disabled and archived. No polling or network action is allowed."
    )


if __name__ == "__main__":
    main()
