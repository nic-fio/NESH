#!/usr/bin/env python3
# Copyright (c) 2026 Nicola Fiorillo
# SPDX-License-Identifier: GPL-2.0-or-later
"""Builds licence.html from LICENSE.md: a short summary in plain language, the
full text of the GNU General Public License version 2 with a link to its
official source, and the earlier licences of the project (their texts are
published by build.sh in licences/).
Usage: licence-page.py LICENSE.md > licence.html
The licence text is shown as it is, preformatted."""
import html, sys

# --- what changes from one project to the other
NAME = "NESH"
SITE = "https://nic-fio.github.io/NESH"
REPO = "https://github.com/nic-fio/NESH"
# (versions, licence, file published in licences/)
EARLIER = [
    ("0.3.0 and earlier", "PolyForm Noncommercial License 1.0.0", "LICENSE-PolyForm-Noncommercial-1.0.0.txt"),
    ("0.3.0", "NESH Freeware Licence", "LICENSE-0.3.0.txt"),
    ("0.1.0 to 0.2.1", "Apache License 2.0 with the Commons Clause", "LICENSE-0.2.1-and-earlier.txt"),
]
OFFICIAL = "https://www.gnu.org/licenses/old-licenses/gpl-2.0.html"


def licence_page(md):
    e = html.escape
    earlier = "".join('<li>%s: %s — <a href="licences/%s">%s</a></li>' % (e(v), e(l), e(f), e(f))
                      for v, l, f in EARLIER)
    return """<h1>Licence</h1>
<section class="summary">
<p>Copyright (c) 2026 Nicola Fiorillo (https://nicfio.it)</p>
<p><strong>%(name)s is free software</strong>: you can redistribute it and/or modify it under the terms of the
GNU General Public License, version 2 or (at your option) any later version (GPL-2.0-or-later). It comes with no
warranty.</p>
<p>The source code is on GitHub: <a href="%(repo)s">%(repo)s</a>.</p>
</section>
<p>The text of version 2 of the GNU General Public License is reproduced in full below, unchanged. Official source:
<a href="%(official)s">%(official)s</a>.</p>
<pre class="text">%(text)s</pre>
<h2 id="earlier-licences">Earlier licences</h2>
<p>The GNU General Public License applies from version 0.3.1 on. Whoever has a copy of
version 0.3.0 or of an earlier version may use it under the licences it was received with.</p>
<ul>%(earlier)s</ul>""" % dict(name=e(NAME), repo=REPO, official=OFFICIAL, text=e(md), earlier=earlier)


def page(title, description, path, content):
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s/%s">
<style>
body{margin:0;background:#f4f6fa;color:#111827;font:16px/1.65 Cantarell,"Segoe UI",Roboto,Arial,sans-serif}
main{max-width:760px;margin:0 auto;padding:48px 24px 64px;background:#fff;box-shadow:0 1px 30px rgba(15,23,42,.08)}
nav{max-width:760px;margin:0 auto;padding:18px 24px;font-size:15px}
a{color:#0050c0;overflow-wrap:anywhere}
h1{font-size:32px;line-height:1.15;margin:0 0 18px;color:#0a2a6b}
h2{font-size:22px;margin:34px 0 10px;color:#0a2a6b}
h3{font-size:18px;margin:26px 0 8px;color:#0a2a6b}
ol,ul{padding-left:1.4em}li{margin:6px 0}
.summary{background:#eef4ff;border-left:4px solid #0050c0;border-radius:6px;padding:4px 18px;margin:0 0 22px}
.text{border-top:1px solid #e3e8ef;margin-top:22px;padding-top:18px;font:13px/1.5 "DejaVu Sans Mono",Consolas,monospace;white-space:pre-wrap}
@media (max-width:640px){main{padding:32px 16px 48px}nav{padding:14px 16px}h1{font-size:26px}}
@media print{body{background:#fff}main{box-shadow:none}nav{display:none}}
</style>
</head>
<body>
<nav><a href="./">&larr; %s</a></nav>
<main>
%s
</main>
</body>
</html>""" % (html.escape(title), html.escape(description), SITE, path, html.escape(NAME), content)


md = open(sys.argv[1]).read()
print(page("%s licence: GPL-2.0-or-later" % NAME,
           "The licence of %s: the GNU General Public License, version 2 or any later version." % NAME,
           "licence.html", licence_page(md)))
