#!/usr/bin/env python3
"""Türkçe metindeki yapay zekâ izlerini işaretler. Kullanım: python3 check.py dosya.txt  (ya da: ... | python3 check.py)

Kalıplar SKILL.md'den okunur, yenisini yalnızca oraya eklersin."""
import pathlib
import re
import sys

SKILL = pathlib.Path(__file__).with_name("SKILL.md")


def lower(s):
    """Türkçe küçük harf. Python'un lower()'ı İ'yi i̇'ye çevirir (uzunluk bozulur), I'yı ı yapmaz."""
    return s.replace("İ", "i").replace("I", "ı").lower()


def patterns(skill=SKILL):
    out = []
    for line in skill.read_text(encoding="utf-8").splitlines():
        if line.startswith(("- Kalıplar:", "- Çeviri İngilizce:")):
            out += re.findall(r'["“]([^"”]+)["”]', line)
        elif line.startswith("- Sözcükler:"):
            out += [w.split(" (")[0].strip(" .") for w in line.split(":", 1)[1].split(",")]
    return out


def check(text):
    """Döndürür [(kalıp, konum)], konuma göre sıralı. Eşleşme sözcük başında aranır, ek alabilir (kesintisizce, optimize edin)."""
    low = lower(text)
    hits = [(p, m.start()) for p in patterns() for m in re.finditer(r"(?<!\w)" + re.escape(lower(p)), low)]
    hits += [("uzun tire", m.start()) for m in re.finditer("[—–]", text)]
    return sorted(hits, key=lambda h: h[1])


if __name__ == "__main__":
    text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else sys.stdin.read()
    hits = check(text)
    for pattern, pos in hits:
        line = text.count("\n", 0, pos) + 1
        print(f"satır {line}: {pattern}")
    print(f"{len(hits)} bulgu" if hits else "Yapay zekâ izi bulunamadı")
    sys.exit(1 if hits else 0)
