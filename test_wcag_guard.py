from wcag_guard import audit_html

def test_passing_html():
    html = '<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Swansea Clinic</title></head><body><img src="hero.png" alt="Clinic entrance"></body></html>'
    res = audit_html(html)
    assert res["passed"] is True
    assert res["score"] == 100

def test_missing_alt_and_lang():
    res = audit_html("<html><body><img src='x.png'></body></html>")
    assert res["passed"] is False
    assert any(i["rule"] == "WCAG 1.1.1" for i in res["issues"])
