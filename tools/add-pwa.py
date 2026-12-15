"""Re-apply the install (PWA) additions to index.html.
Run after copying a new index.html from the claude.ai app:
    python3 tools/add-pwa.py
Safe to run twice: it skips if the additions are already there."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
p = root / "index.html"
s = p.read_text(encoding="utf-8")
MARK = "<!-- pwa:start -->"
if MARK in s:
    print("already added"); sys.exit(0)
head = """<!-- pwa:start -->
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#121A2B">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Numbering Our Days">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<!-- pwa:end -->
"""
body = """<!-- pwa:start -->
<script>
if ('serviceWorker' in navigator) {
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('sw.js').catch(function () {});
  });
}
</script>
<!-- pwa:end -->
"""
assert s.count("</head>") >= 1 and s.count("</body>") >= 1
s = s.replace("</head>", head + "</head>", 1)
i = s.rfind("</body>")
s = s[:i] + body + s[i:]
p.write_text(s, encoding="utf-8")
print("added")
