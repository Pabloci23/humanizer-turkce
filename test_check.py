import pathlib
import re

from check import check, lower, patterns


def test_yapay_zeka_izlerini_bulur():
    bulgu = {p for p, _ in check("Bu, kesintisiz bir deneyim — ve dikkat çekmek gerekir ki işe yarıyor.")}
    assert {"kesintisiz", "uzun tire", "dikkat çekmek gerekir ki"} <= bulgu


def test_temiz_metin():
    assert check("Merhaba, ağ altyapımızı güncelledik. Bir aksaklık olursa bize yazın.") == []


def test_buyuk_harf_ve_ekler():
    assert check("KESİNTİSİZ ÇÖZÜM") and check("Kesintisizce çalışır.")
    assert lower("İIıi") == "iııi"


def test_sozcuk_ortasi_eslesmez():
    assert [p for p, _ in check("Kapsamlı değil, kısa bir not.")] == ["kapsamlı"]
    assert not check("Bunu sağlamak için aradım.")


def test_su_anki_zaman_ve_kivrik_tirnak(tmp_path):
    assert check("Bu önemli bir rol oynuyor.") and check("Sorunu adresliyoruz.")
    f = tmp_path / "SKILL.md"
    f.write_text("- Kalıplar: “yeni kalıp”, \"öteki\"\n", encoding="utf-8")
    assert patterns(f) == ["yeni kalıp", "öteki"]


def test_skill_okunur():
    assert "kesintisiz" in patterns() and "optimize" in patterns() and "dikkat çekmek gerekir ki" in patterns()


def test_ornekler():
    """ornekler.md: her Önce satırında iz bulunur, her Sonra satırı temizdir."""
    metin = pathlib.Path(__file__).with_name("ornekler.md").read_text(encoding="utf-8")
    onceler = re.findall(r"\*\*Önce:\*\* (.+)", metin)
    sonralar = re.findall(r"\*\*Sonra:\*\* (.+)", metin)
    assert len(onceler) == len(sonralar) == 3
    assert all(check(t) for t in onceler)
    assert not any(check(t) for t in sonralar), [check(t) for t in sonralar]


if __name__ == "__main__":
    test_yapay_zeka_izlerini_bulur(); test_temiz_metin(); test_buyuk_harf_ve_ekler()
    test_sozcuk_ortasi_eslesmez(); test_su_anki_zaman_ve_kivrik_tirnak(pathlib.Path(__import__('tempfile').mkdtemp())); test_skill_okunur(); test_ornekler()
    print("ok")
